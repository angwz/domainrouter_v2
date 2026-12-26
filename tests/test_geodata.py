"""V2Ray geosite.dat / geoip.dat 编码、语义等价性、校验和与发布生命周期测试。"""

from __future__ import annotations

import hashlib
import re
import shutil
from dataclasses import replace
from datetime import UTC, datetime
from pathlib import Path

import pytest

from domainrouter_v2.build import build, country_sources, unique_sources
from domainrouter_v2.config import Config, ConfigError, load_config, parse_config
from domainrouter_v2.diagnostics import Code
from domainrouter_v2.geodata import (
    GEOIP_PATH,
    GEOIP_SHA_PATH,
    GEOSITE_PATH,
    GEOSITE_SHA_PATH,
    DomainType,
    compact_country,
    condition_to_v2ray_domain,
    domain_pattern_to_v2ray,
    encode_geoip,
    encode_geosite,
    parse_geoip,
    parse_geosite,
)
from domainrouter_v2.model.domain import DomainPattern
from domainrouter_v2.model.ip import Network, merge_networks, parse_network
from domainrouter_v2.model.rule import Leaf
from domainrouter_v2.parse.document import parse_profile
from domainrouter_v2.publish import stage_release
from domainrouter_v2.report import make_report
from domainrouter_v2.sources.fetch import fetch_all
from domainrouter_v2.sources.snapshot import StateStore
from domainrouter_v2.verify.reference import native_domain_match

EXAMPLE = Path(__file__).parents[1] / "examples" / "minimal"
NOW = datetime(2026, 12, 26, tzinfo=UTC)


def _v2ray_match(dtype: DomainType, value: str, host: str) -> bool:
    if dtype is DomainType.FULL:
        return host == value
    if dtype is DomainType.ROOT_DOMAIN:
        return host == value or host.endswith("." + value)
    if dtype is DomainType.PLAIN:
        return value in host
    return re.search(value, host) is not None


@pytest.mark.parametrize(
    ("pattern", "expected_type"),
    [
        ("api.example.net", DomainType.FULL),
        ("+.example.com", DomainType.ROOT_DOMAIN),
        (".cdn.example.org", DomainType.REGEX),
        ("*.cdn.example.org", DomainType.REGEX),
        ("a.*.example.org", DomainType.REGEX),
        (".*.*.example.org", DomainType.REGEX),
        ("+.*.example.org", DomainType.REGEX),
    ],
)
def test_domain_pattern_equivalence(pattern: str, expected_type: DomainType) -> None:
    dtype, value = domain_pattern_to_v2ray(DomainPattern.parse_native(pattern))
    assert dtype is expected_type
    hosts = [
        "example.com",
        "a.example.com",
        "a.b.example.com",
        "notexample.com",
        "api.example.net",
        "x.api.example.net",
        "cdn.example.org",
        "a.cdn.example.org",
        "a.b.cdn.example.org",
        "a.x.example.org",
        "a.x.y.example.org",
        "x.y.example.org",
        "x.y.z.example.org",
        "example.org",
    ]
    for host in hosts:
        assert _v2ray_match(dtype, value, host) == native_domain_match(pattern, host), (
            f"pattern={pattern!r} mapped=({dtype.name}, {value!r}) host={host!r}"
        )


def test_condition_to_v2ray_domain() -> None:
    assert condition_to_v2ray_domain(Leaf("DOMAIN-KEYWORD", "nodeseek")) == (
        DomainType.PLAIN,
        "nodeseek",
    )
    assert condition_to_v2ray_domain(Leaf("DOMAIN-REGEX", r"^foo\d+\.bar$")) == (
        DomainType.REGEX,
        r"^foo\d+\.bar$",
    )
    wc = condition_to_v2ray_domain(Leaf("DOMAIN-WILDCARD", "*.api?.example.com"))
    assert wc is not None and wc[0] is DomainType.REGEX
    assert re.search(wc[1], "v1.api2.example.com") is not None
    assert re.search(wc[1], "a.b.api2.example.com") is None
    assert condition_to_v2ray_domain(Leaf("DST-PORT", "9993")) is None


def test_protobuf_roundtrip_and_determinism() -> None:
    gs_in = {
        "beta": [(DomainType.FULL, "b.example.com"), (DomainType.PLAIN, "keyword")],
        "alpha": [(DomainType.ROOT_DOMAIN, "example.org"), (DomainType.REGEX, r"^a\.b$")],
    }
    raw1 = encode_geosite(gs_in)
    raw2 = encode_geosite(gs_in)
    assert raw1 == raw2
    parsed_gs = parse_geosite(raw1)
    assert list(parsed_gs) == ["ALPHA", "BETA"]
    assert set(parsed_gs["ALPHA"]) == set(gs_in["alpha"])
    assert set(parsed_gs["BETA"]) == set(gs_in["beta"])

    ip_in = {
        "direct": [
            parse_network("192.0.2.0/25").network,
            parse_network("192.0.2.128/25").network,
            parse_network("2001:db8::/32").network,
            parse_network("0.0.0.0/0").network,
        ]
    }
    ip_raw = encode_geoip(ip_in)
    parsed_ip = parse_geoip(ip_raw)
    assert [str(n) for n in parsed_ip["DIRECT"]] == ["0.0.0.0/0", "2001:db8::/32"]


def _nets(*texts: str) -> list[Network]:
    return [parse_network(text).network for text in texts]


def test_compact_country_drops_unroutable_fragments_without_expanding() -> None:
    routable = _nets("1.0.0.0/8", "2.0.1.0/24", "2001:db8:1::/48", "2600::/24")
    fragments = _nets("3.0.0.0/25", "9.9.9.9/32", "2001:db8:2::/49", "2606:4700:4700::1111/128")
    kept = compact_country([*fragments, *routable])
    assert kept == merge_networks(routable)
    assert compact_country([]) == []


def test_compact_country_judges_fragments_after_merging() -> None:
    # 两个 /25 合并后是可路由的 /24，不能因为上游写得零碎就丢掉
    assert compact_country(_nets("5.5.5.0/25", "5.5.5.128/25")) == _nets("5.5.5.0/24")


def _fetch_countries(config: Config) -> None:
    """用伪造传输为 ``[Rules]`` 中的 GEOIP 代码写入快照。"""

    def transport(url: str, headers: dict[str, str]) -> tuple[int, dict[str, str], bytes]:
        assert url.endswith("/geo/geoip/cn.list")
        return 200, {}, b"1.0.1.0/24\n1.0.2.0/23\n240e::/20\n"

    profile = parse_profile(config.rules.read_text(encoding="utf-8"), "my.wei").profile
    refs = list(country_sources(profile).values())
    outcomes = fetch_all(refs, StateStore.open(config.state), config.fetch, transport)
    assert outcomes and all(o.ok for o in outcomes), [o.message for o in outcomes]


def test_country_sources_only_apply_to_geodata() -> None:
    text = """\
[A]
a.com

[Rules]
A: DIRECT
GEOIP,JP: Proxy,no-resolve
GEOIP,jp: Proxy
GEOIP,LAN: DIRECT
MATCH: Proxy
"""
    profile = parse_profile(text, "my.wei").profile
    assert list(country_sources(profile)) == ["JP"]
    assert unique_sources(profile) == []
    assert [ref.url.rsplit("/", 1)[1] for _, ref in unique_sources(profile, countries=True)] == [
        "jp.list"
    ]


def test_build_and_publish_geodata_lifecycle(tmp_path: Path) -> None:
    root = tmp_path / "project"
    shutil.copytree(EXAMPLE, root, ignore=shutil.ignore_patterns("dist", ".cache"))
    base_cfg = load_config(root / "config" / "domainrouter_v2.toml")
    geo_cfg = replace(base_cfg, geodata=True)

    # 国家清单和其他来源一样：没有快照就拒绝构建，不会悄悄发布缺少标签的文件
    missing = build(geo_cfg, write=False)
    assert Code.SNAPSHOT_MISSING in {d.code for d in missing.diagnostics} and not missing.files
    _fetch_countries(geo_cfg)

    first = build(geo_cfg, write=False)
    second = build(geo_cfg, write=False)
    assert first.ok and first.files == second.files

    for path in (GEOSITE_PATH, GEOSITE_SHA_PATH, GEOIP_PATH, GEOIP_SHA_PATH):
        assert path in first.files

    # 核验 .sha256sum 格式与摘要
    gs_sha_line = first.files[GEOSITE_SHA_PATH].decode("utf-8")
    assert gs_sha_line == f"{hashlib.sha256(first.files[GEOSITE_PATH]).hexdigest()}  geosite.dat\n"
    ip_sha_line = first.files[GEOIP_SHA_PATH].decode("utf-8")
    assert ip_sha_line == f"{hashlib.sha256(first.files[GEOIP_PATH]).hexdigest()}  geoip.dat\n"

    # 核验内容与内置 PRIVATE
    sites = parse_geosite(first.files[GEOSITE_PATH])
    assert "STREAMING" in sites and "PRIVATE" in sites
    assert (DomainType.ROOT_DOMAIN, "example.com") in sites["STREAMING"]
    ips = parse_geoip(first.files[GEOIP_PATH])
    assert "STREAMING" in ips and "PRIVATE" in ips
    assert "192.0.2.0/24" in {str(n) for n in ips["STREAMING"]}
    assert "10.0.0.0/8" in {str(n) for n in ips["PRIVATE"]}
    assert "fc00::/7" in {str(n) for n in ips["PRIVATE"]}
    assert [str(n) for n in ips["GEOIP-CN"]] == ["1.0.1.0/24", "1.0.2.0/23", "240e::/20"]
    assert "`geoip-cn`" in first.files["README.md"].decode("utf-8")

    # 发布、无变化跳过、关闭 geodata 后清理旧文件
    release = tmp_path / "release"
    assert stage_release(release, first.files, make_report(geo_cfg, first, None, NOW))
    assert (release / GEOSITE_PATH).read_bytes() == first.files[GEOSITE_PATH]
    assert not make_report(geo_cfg, first, release, NOW).changed

    plain = build(base_cfg, write=False)
    report = make_report(base_cfg, plain, release, NOW)
    assert report.changed
    assert stage_release(release, plain.files, report)
    assert not (release / "v2ray").exists()


def test_invalid_geodata_config(tmp_path: Path) -> None:
    data = {
        "schema_version": 1,
        "project_root": "..",
        "output": {
            "base_url": "https://raw.githubusercontent.com/o/domainrouter_v2/release",
            "geodata": "yes",
        },
    }
    with pytest.raises(ConfigError):
        parse_config(data, tmp_path / "config" / "domainrouter_v2.toml")
