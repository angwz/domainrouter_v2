# 进度

> 项目的唯一状态记录。区分「已实现」与「已验证」，过期内容直接覆盖，不保留流水账。

## 现在

- **阶段**：v2.0.0 已发布（2026-11-09）。仓库 [angwz/domainrouter_v2](https://github.com/angwz/domainrouter_v2) 公开；每日流程已启用，`release` 与 `state` 分支由工作流维护。
- **接入**：subconverter 已于 2026-11-18 切换到 `release` 分支的地址（`raw.githubusercontent.com/angwz/domainrouter_v2/release`）；v1 仓库保持原样，作为回滚入口。
- **进行中**：my.wei 可视化编辑器。第 1 阶段（无损编辑模块 `edit.py`）已完成；下一步是网页最小版本，需要开启 GitHub Pages。

## 能力一览

| 能力 | 位置 | 已实现 | 已验证 |
| --- | --- | :---: | --- |
| 域名模式、包含判定、网段合并 | `model/` | ✓ | 穷举交叉校验与属性测试 |
| 规则行转换、类型注册表、来源格式与自动识别 | `parse/`、`registry.py` | ✓ | 单元测试；真实 210 个来源 0 失败 0 跳过 |
| my.wei 解析 | `parse/document.py`、`parse/freeline.py` | ✓ | 单元测试；v1 my.wei 0 错误 |
| 优化与规划 | `optimize/`、`planner.py` | ✓ | 属性测试；真实数据语义层与内核层 0 不一致 |
| 宽泛规则判定、上游过滤、清单 | `breadth.py`、`data/` | ✓ | 案例测试；真实数据过滤 0 条、列出 554 条 |
| 来源标注与合并溯源 | `provenance.py`、`annotate.py` | ✓ | 单元与属性测试；真实数据 0 条输入无法溯源 |
| MRS 发布 | `mrs.py` | ✓ | 内核层对照 YAML 与 MRS：0 不一致，38 个文件条目数一致；两次编译逐字节相同 |
| release 分支取用指引 | `catalog.py` | ✓ | 端到端测试；发布的 YAML 可被本项目作为上游读回；subconverter 实际取用正常 |
| V2Ray geodata（含国家标签） | `geodata.py` | ✓ | 往返与生命周期测试；honk beta.8 实际加载，与 Clash 规则逐条比对 |
| my.wei 无损编辑 | `edit.py` | ✓ | 案例与属性测试；真实 my.wei 上增删改、重排只触及目标行，空操作逐字节往返 |
| 来源获取、快照、Happy Eyeballs | `sources/` | ✓ | 伪造传输测试；真实网络 |
| 构建、输出、更新说明、发布暂存 | `build.py`、`emit.py`、`report.py`、`publish.py` | ✓ | 端到端测试；两次构建逐字节一致 |
| 验证（语义层、内核层）、explain | `verify/`、`explain.py`、`tools/kernel-adapter/` | ✓ | Mihomo v1.19.33 实测 |
| 工具锁与准备 | `tools.py`、`tools.lock.json` | ✓ | 下载并校验 SHA-256 |
| 每日工作流、CI | `.github/workflows/`、`scripts/` | ✓ | 本地演练 6 个场景；GitHub 上试运行与首次发布成功 |
| 文档、开源资料、安装包 | `README.md`、`docs/` 等 | ✓ | 链接检查；wheel 在仓库外安装运行 |

## 最近一次验证

2026-12-27（已推送并发布：`main` `06bf8e1` → `release` `b67430a`）

- `geoip.dat` 新增国家标签 `geoip-{cloudflare,jp,ca,us,hk,cn}`，约 18 万条，文件由 0.3 MB 增至 2.9 MB；原有 17 个标签逐条未变。
- `fetch` 215 个来源 0 失败；`build` 0 错误 0 警告；离线测试 486 通过；`ruff`、`mypy --strict` 通过；内核层 50,004 个请求 0 不一致。
- honk beta.8：18 个国家样本全部命中预期策略组；113 条用例与 Clash 规则逐条比对，112 条一致，唯一差异为有意设计的 STUN。
- 路由器实测（真实连接）：日本、美国、加拿大、香港、Cloudflare 的裸 IP（含 IPv6）走对应地区；OKX 走新加坡，GitLab 走美国，Netflix 走日本。热重载 2 秒，可用内存由 720 MB 降到约 660 MB。

2026-12-26（已推送并发布：`main` `ba4106e` → `release` `ab519ed`）

- my.wei：法国 OVH 主机的 IPv4、IPv6 网段由 `[Direct]` 移到 `[HK]`。`explain` 与线上 `geoip.dat` 均显示命中 HK；离线测试 483 通过，内核层 50,004 个请求 0 不一致；GitHub CI 与每日流程成功。路由器已手动更新：honk 上法国 IPv4、IPv6 的真实连接均命中 `geoip` 规则并经 `hk_line` 转发。
- my.wei：移除 blackmatrix7 的 `Cloudflare.list`、`CloudGlobal.list`、`Netflix.list`，Direct 加入 `azure@cn`。原因：honk 使用的 `geoip.dat` 无法携带 `no-resolve`，这些列表中的云厂商网段会先于后面的域名规则命中。
- `fetch` 209 个来源 0 失败；`build` 0 错误 0 警告；`pytest -m "not kernel"` 483 通过；`ruff`、`mypy --strict` 通过。
- `verify`：语义层 21 个合集 0 不一致；内核层（Mihomo v1.19.33）50,004 个请求 0 不一致，57 个 provider 条目数一致。首次因可用内存不足（系统可见 781 MB）在链接 `kernel-adapter` 时失败，内存增至约 1.8 GB 后通过。
- 按 honk 的匹配方式模拟（域名在法国解析，策略组取默认首选）：新加坡出口不符 116/178 → 3/178，美国 73/194 → 9/194。尚未用真实连接验证。

2026-11-18

- subconverter 实际部署：改用 `release` 分支的 `rulesets.toml` 与 `groups.toml` 后，订阅正常工作（维护者确认）。

2026-11-09

- 本地（Windows 10 x64 · Python 3.13.18）：`pytest` 472 通过（含 kernel 标记）；`ruff`、`mypy --strict` 通过；`scripts/rehearse-daily.sh` 6 个场景通过。
- GitHub CI：ubuntu-24.04 与 windows-2025 × Python 3.13/3.14 测试、内核层测试、安装包检查全部通过。
- GitHub 每日流程：210 个来源 0 失败；内核层 50,004 个请求 0 不一致，59 个 provider 条目数一致；首次发布写入 `release` 与 `state`。
- 真实 profile 的构建耗时与体积见 [performance](../design/performance.md)。

## 已知问题

- subconverter 行为依据 fork 源码（`a33d49e`）模拟；实际部署已可用，但部署版本与该提交是否一致未核对。
- 宽泛关键词表需随使用补充；DOMAIN-REGEX 是否匹配一切用 Python `re` 近似判断。
- 演练脚本曾有一次在场景 4 中途退出且无输出，之后未能复现；脚本已改为失败时打印日志末尾。
- `rulesets.toml` 本地构建为 64 条，正好达到 subconverter 外部配置的 64 条上限，再增加合集或分区会超出。
- 上游 `blackmatrix7/ios_rule_script` 已于 2026-10-27 后归档停更，my.wei 仍引用其中 96 个列表，需逐步替换。

## 下一步

0. 评估把 honk 纳入自动验证：现有内核层只覆盖 Mihomo，而规则行为以 honk 为准（IP 规则没有 `no-resolve`）。可用 `honk-core --mock-ebpf` 与路由追踪接口离线比对。
1. 可视化编辑器第 2 阶段：网页最小版本与 GitHub Pages 部署；my.wei 改动后立即触发发布。
2. 之后：设计私有输入；AI 建议。
