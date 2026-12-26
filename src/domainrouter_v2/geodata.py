"""V2Ray 二进制规则库（geosite.dat / geoip.dat）纯 Python 确定性编码器。

遵循 V2Ray ``routercommon/common.proto`` 线格式，兼容 honk、dae、Xray 与 sing-box 等内核：
- ``GeoSiteList`` → repeated ``GeoSite``（字段 1）→ ``country_code``（大写，字段 1）
  + repeated ``Domain``（字段 2）；
  ``Domain``：``type``（0=Plain/keyword、1=Regex、2=RootDomain/suffix、3=Full，字段 1）
  + ``value``（字段 2）。
- ``GeoIPList`` → repeated ``GeoIP``（字段 1）→ ``country_code``（大写，字段 1）
  + repeated ``CIDR``（字段 2）；
  ``CIDR``：``ip``（4 或 16 字节大端序，字段 1）+ ``prefix``（varint，字段 2）。

不引入任何第三方 protobuf 依赖；同一 Plan 两次编码逐字节相同，并同步写出供 honk 校验的
``.sha256sum`` 文件（首字段为小写十六进制 SHA-256，双空格接文件名）。
"""

from __future__ import annotations

import hashlib
import re
from collections.abc import Iterable, Mapping
from enum import IntEnum

from domainrouter_v2.model.domain import DomainPattern
from domainrouter_v2.model.ip import Network, merge_networks, parse_network
from domainrouter_v2.model.rule import Condition, Leaf
from domainrouter_v2.planner import Plan

GEODATA_DIR = "v2ray"
GEOSITE_PATH = f"{GEODATA_DIR}/geosite.dat"
GEOSITE_SHA_PATH = f"{GEODATA_DIR}/geosite.dat.sha256sum"
GEOIP_PATH = f"{GEODATA_DIR}/geoip.dat"
GEOIP_SHA_PATH = f"{GEODATA_DIR}/geoip.dat.sha256sum"
GEODATA_FILES = (GEOSITE_PATH, GEOSITE_SHA_PATH, GEOIP_PATH, GEOIP_SHA_PATH)

# 国家标签：``[Rules]`` 中的 ``GEOIP,JP`` 发布为 ``GEOIP-JP``，前缀用来避免与同名合集（如 HK）冲突。
# 清单与 Mihomo 默认的 GeoIP 数据库出自同一上游，两端的国家判定一致。
_COUNTRY_SOURCE = (
    "https://raw.githubusercontent.com/MetaCubeX/meta-rules-dat/refs/heads/meta/geo/geoip/"
)
_COUNTRY_MAX_PREFIX = {4: 24, 6: 48}

# 内置 RFC/IANA 私网与本地域名集合：仅当用户未自定义同名 [Private] 合集时自动注入，
# 供 honk / dae 的 ``dip(geoip: private)`` 与 ``domain(geosite: private)`` 规则开箱即用。
_BUILTIN_PRIVATE_SUFFIXES = (
    "corp",
    "direct",
    "example",
    "home.arpa",
    "internal",
    "intranet",
    "invalid",
    "lan",
    "local",
    "localdomain",
    "localhost",
    "test",
)
_BUILTIN_PRIVATE_CIDRS = (
    "0.0.0.0/8",
    "10.0.0.0/8",
    "100.64.0.0/10",
    "127.0.0.0/8",
    "169.254.0.0/16",
    "172.16.0.0/12",
    "192.0.0.0/24",
    "192.0.2.0/24",
    "192.88.99.0/24",
    "192.168.0.0/16",
    "198.18.0.0/15",
    "198.51.100.0/24",
    "203.0.113.0/24",
    "224.0.0.0/4",
    "240.0.0.0/4",
    "255.255.255.255/32",
    "::/128",
    "::1/128",
    "fc00::/7",
    "fe80::/10",
    "ff00::/8",
)


class DomainType(IntEnum):
    """V2Ray ``Domain.Type`` 枚举值。"""

    PLAIN = 0
    REGEX = 1
    ROOT_DOMAIN = 2
    FULL = 3


def domain_pattern_to_v2ray(pattern: DomainPattern) -> tuple[DomainType, str]:
    """把规范化的 Mihomo ``DomainPattern`` 无损映射为 V2Ray ``Domain`` 条目。

    - 精确主机名 → ``FULL``
    - ``+.example.com`` → ``ROOT_DOMAIN``（自身及任意层子域）
    - 仅子域（``.example.com``）或含标签通配符 ``*`` → 严格锚定的 ``REGEX``
    """
    if pattern.max_labels == pattern.min_labels and len(pattern.literals) == pattern.min_labels:
        return DomainType.FULL, pattern.to_native()
    if pattern.max_labels is None and len(pattern.literals) == pattern.min_labels:
        return DomainType.ROOT_DOMAIN, pattern.to_native().removeprefix("+.")
    return DomainType.REGEX, _pattern_to_regex(pattern)


def _pattern_to_regex(pattern: DomainPattern) -> str:
    """将含通配符或仅子域约束的 ``DomainPattern`` 转为等价的整串锚定正则。"""
    lits = dict(pattern.literals)
    fixed_len = pattern.fixed_length
    extra = pattern.min_labels - fixed_len
    fixed = r"\.".join(
        re.escape(lits[pos]) if pos in lits else r"[^.]+" for pos in reversed(range(fixed_len))
    )
    if pattern.max_labels is None:
        if extra == 0:
            prefix = r"(?:[^.]+\.)*"
        elif extra == 1:
            prefix = r"(?:[^.]+\.)+"
        else:
            prefix = rf"(?:[^.]+\.){{{extra},}}"
        return f"^{prefix}{fixed}$"
    if extra == 0:
        return f"^{fixed}$"
    if extra == 1:
        return rf"^[^.]+\.{fixed}$"
    return rf"^(?:[^.]+\.){{{extra}}}{fixed}$"


def _wildcard_to_regex(text: str) -> str:
    """把 Mihomo ``DOMAIN-WILDCARD`` 转为等价的整串锚定正则。"""
    parts: list[str] = ["^"]
    idx = 0
    if text.startswith("+."):
        parts.append(r"(?:[^.]+\.)*")
        idx = 2
    while idx < len(text):
        ch = text[idx]
        if ch == "*":
            parts.append(r"[^.]*")
        elif ch == "?":
            parts.append(r"[^.]")
        elif ch == "+":
            parts.append(r".*")
        else:
            parts.append(re.escape(ch))
        idx += 1
    parts.append("$")
    return "".join(parts)


def condition_to_v2ray_domain(condition: Condition) -> tuple[DomainType, str] | None:
    """提取 classical 分区中可无损表达为 V2Ray 域名规则的叶子条件，其余返回 None。"""
    if not isinstance(condition, Leaf):
        return None
    if condition.type == "DOMAIN-KEYWORD":
        return DomainType.PLAIN, condition.payload
    if condition.type == "DOMAIN-REGEX":
        return DomainType.REGEX, condition.payload
    if condition.type == "DOMAIN-WILDCARD":
        return DomainType.REGEX, _wildcard_to_regex(condition.payload)
    return None


def _encode_varint(value: int) -> bytes:
    if value < 0:
        raise ValueError(f"protobuf varint 不能为负：{value}")
    out = bytearray()
    while True:
        chunk = value & 0x7F
        value >>= 7
        if value:
            out.append(chunk | 0x80)
        else:
            out.append(chunk)
            return bytes(out)


def _field_varint(field_number: int, value: int) -> bytes:
    if value == 0:
        return b""
    return _encode_varint((field_number << 3) | 0) + _encode_varint(value)


def _field_bytes(field_number: int, payload: bytes) -> bytes:
    if not payload:
        return b""
    return _encode_varint((field_number << 3) | 2) + _encode_varint(len(payload)) + payload


def encode_geosite(entries: dict[str, list[tuple[DomainType, str]]]) -> bytes:
    """编码 ``GeoSiteList``；按大写 tag 与规范排序确定性输出。"""
    chunks: list[bytes] = []
    for code in sorted(entries):
        tag = code.upper()
        domains = sorted(set(entries[code]))
        if not domains:
            continue
        site = bytearray()
        site.extend(_field_bytes(1, tag.encode("utf-8")))
        for dtype, value in domains:
            msg = _field_varint(1, int(dtype)) + _field_bytes(2, value.encode("utf-8"))
            site.extend(_field_bytes(2, msg))
        chunks.append(_field_bytes(1, bytes(site)))
    return b"".join(chunks)


def encode_geoip(entries: dict[str, list[Network]]) -> bytes:
    """编码 ``GeoIPList``；按大写 tag 与合并后的最小 CIDR 集合确定性输出。"""
    chunks: list[bytes] = []
    for code in sorted(entries):
        tag = code.upper()
        nets = merge_networks(entries[code])
        if not nets:
            continue
        geo = bytearray()
        geo.extend(_field_bytes(1, tag.encode("utf-8")))
        for net in nets:
            ip_bytes = net.address.to_bytes(4 if net.version == 4 else 16, "big")
            cidr = _field_bytes(1, ip_bytes) + _field_varint(2, net.prefix)
            geo.extend(_field_bytes(2, cidr))
        chunks.append(_field_bytes(1, bytes(geo)))
    return b"".join(chunks)


def _sha256sum_line(filename: str, data: bytes) -> bytes:
    digest = hashlib.sha256(data).hexdigest()
    return f"{digest}  {filename}\n".encode()


def country_url(code: str) -> str:
    """国家（或 ``CLOUDFLARE`` 等组织）代码对应的上游网段清单。"""
    return f"{_COUNTRY_SOURCE}{code.lower()}.list"


def country_tag(code: str) -> str:
    return f"GEOIP-{code.upper()}"


def compact_country(networks: Iterable[Network]) -> list[Network]:
    """去掉比公网最小可路由单位（IPv4 /24、IPv6 /48）更零碎的网段。

    全量美国清单约 25 万条，近半是地理数据库对同一路由段的细分，会让路由器的内核表与下载体积
    成倍增大。舍弃只缩小、不扩大匹配范围：这些地址由后续规则处理，不会被归入别的国家。
    用固定上限而不用「覆盖率达标即止」：后者的门槛会随每日数据跳变，且 IPv6 的地址数被少数
    超大块主导，不反映实际使用的网段。
    """
    return [
        net
        for net in merge_networks(list(networks))
        if net.prefix <= _COUNTRY_MAX_PREFIX[net.version]
    ]


def build_geodata(
    plan: Plan, countries: Mapping[str, Iterable[Network]] | None = None
) -> dict[str, bytes]:
    """把已优化的 ``Plan`` 编成 ``v2ray/geosite.dat``、``v2ray/geoip.dat`` 及其校验文件。

    countries：``[Rules]`` 中 ``GEOIP`` 代码 → 该国家的全部网段。
    """
    geosite_entries: dict[str, list[tuple[DomainType, str]]] = {}
    geoip_entries: dict[str, list[Network]] = {}

    for artifact in plan.artifacts.values():
        tag = artifact.stem.upper()
        domains = [domain_pattern_to_v2ray(p) for p in artifact.domains]
        for cond in artifact.conditions:
            mapped = condition_to_v2ray_domain(cond)
            if mapped is not None:
                domains.append(mapped)
        if domains:
            geosite_entries.setdefault(tag, []).extend(domains)
        if artifact.networks:
            geoip_entries.setdefault(tag, []).extend(artifact.networks)
    for code, networks in (countries or {}).items():
        geoip_entries.setdefault(country_tag(code), []).extend(compact_country(networks))

    if "PRIVATE" not in geosite_entries:
        geosite_entries["PRIVATE"] = [
            (DomainType.ROOT_DOMAIN, suffix) for suffix in _BUILTIN_PRIVATE_SUFFIXES
        ]
    if "PRIVATE" not in geoip_entries:
        geoip_entries["PRIVATE"] = [parse_network(c).network for c in _BUILTIN_PRIVATE_CIDRS]

    geosite_bytes = encode_geosite(geosite_entries)
    geoip_bytes = encode_geoip(geoip_entries)
    return {
        GEOSITE_PATH: geosite_bytes,
        GEOSITE_SHA_PATH: _sha256sum_line("geosite.dat", geosite_bytes),
        GEOIP_PATH: geoip_bytes,
        GEOIP_SHA_PATH: _sha256sum_line("geoip.dat", geoip_bytes),
    }


def _decode_varint(buf: bytes, pos: int) -> tuple[int, int]:
    val = shift = 0
    while pos < len(buf):
        byte = buf[pos]
        pos += 1
        val |= (byte & 0x7F) << shift
        if not (byte & 0x80):
            return val, pos
        shift += 7
    raise ValueError("protobuf varint 截断")


def _iter_fields(buf: bytes) -> list[tuple[int, int, int | bytes]]:
    fields: list[tuple[int, int, int | bytes]] = []
    pos = 0
    while pos < len(buf):
        key, pos = _decode_varint(buf, pos)
        field_no, wire_type = key >> 3, key & 7
        if wire_type == 0:
            val, pos = _decode_varint(buf, pos)
            fields.append((field_no, wire_type, val))
        elif wire_type == 2:
            length, pos = _decode_varint(buf, pos)
            end = pos + length
            if end > len(buf):
                raise ValueError("protobuf length-delimited 字段截断")
            fields.append((field_no, wire_type, buf[pos:end]))
            pos = end
        else:
            raise ValueError(f"不支持的 protobuf wire_type：{wire_type}")
    return fields


def parse_geosite(data: bytes) -> dict[str, list[tuple[DomainType, str]]]:
    """解析 ``GeoSiteList`` 字节串，主要用于往返测试与核验。"""
    out: dict[str, list[tuple[DomainType, str]]] = {}
    for fno, _, val in _iter_fields(data):
        if fno != 1 or not isinstance(val, bytes):
            continue
        code = ""
        domains: list[tuple[DomainType, str]] = []
        for sfno, _, sval in _iter_fields(val):
            if sfno == 1 and isinstance(sval, bytes):
                code = sval.decode("utf-8")
            elif sfno == 2 and isinstance(sval, bytes):
                dtype = DomainType.PLAIN
                text = ""
                for dfno, _, dval in _iter_fields(sval):
                    if dfno == 1 and isinstance(dval, int):
                        dtype = DomainType(dval)
                    elif dfno == 2 and isinstance(dval, bytes):
                        text = dval.decode("utf-8")
                domains.append((dtype, text))
        if code:
            out[code] = domains
    return out


def parse_geoip(data: bytes) -> dict[str, list[Network]]:
    """解析 ``GeoIPList`` 字节串，主要用于往返测试与核验。"""
    out: dict[str, list[Network]] = {}
    for fno, _, val in _iter_fields(data):
        if fno != 1 or not isinstance(val, bytes):
            continue
        code = ""
        nets: list[Network] = []
        for sfno, _, sval in _iter_fields(val):
            if sfno == 1 and isinstance(sval, bytes):
                code = sval.decode("utf-8")
            elif sfno == 2 and isinstance(sval, bytes):
                ip_raw = b""
                prefix = 0
                for cfno, _, cval in _iter_fields(sval):
                    if cfno == 1 and isinstance(cval, bytes):
                        ip_raw = cval
                    elif cfno == 2 and isinstance(cval, int):
                        prefix = cval
                if len(ip_raw) in (4, 16):
                    version = 4 if len(ip_raw) == 4 else 6
                    nets.append(Network(version, int.from_bytes(ip_raw, "big"), prefix))
        if code:
            out[code] = nets
    return out
