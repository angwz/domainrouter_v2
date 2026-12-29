# 维护者意见

维护者对项目提出的每条意见及其处理结果，按时间排列，供维护者回顾、供后续接手的代理了解哪些方向已经讨论过。

- 每条意见用一句话概括其要求与动机，不摘录原话。
- 新意见追加在末尾，编号连续；处理有进展时只更新「状态」与「落点」。
- 已形成正式决定的，细节以 [decisions/](../decisions/) 为准。

**状态** ✅ 已完成 · 🔄 进行中 · 🕓 已规划 · ➖ 不采纳

## 立项（2026-11-08）

| # | 意见 | 状态 | 落点 |
| ---: | --- | :---: | --- |
| 1 | 每天自动生成三类规则集是核心功能；Web 与 AI 暂缓 | ✅ | [每日自动更新](../guide/daily-automation.md) |
| 2 | 上游每天跟随变化，来源锁只作记录，不冻结内容 | ✅ | [0001](../decisions/0001-deviations-from-spec-1.5.md) #4 |
| 3 | 合并与精简是项目重心，以 Mihomo 的匹配效率为最终目标 | ✅ | [merge-cases §1](../rules/merge-cases.md)、[性能](../design/performance.md) |
| 4 | MRS 不是重点，先输出 YAML | 🕓 | [0001](../decisions/0001-deviations-from-spec-1.5.md) #1，放置方式见 #22 |
| 5 | 不为假想需求增加产物：不生成 base 与 external-config | ✅ | [0001](../decisions/0001-deviations-from-spec-1.5.md) #2 |
| 6 | 用案例文档覆盖合并的各种边界情况，并以测试保证 | ✅ | [merge-cases](../rules/merge-cases.md) |
| 7 | 来源格式只按官方文档转换；没有官方文档的格式不支持 | ✅ | [0001](../decisions/0001-deviations-from-spec-1.5.md) #6 |
| 8 | 上游的策略字段与参数一律剥离，策略只由 groups.toml 决定 | ✅ | [0001](../decisions/0001-deviations-from-spec-1.5.md) #7 |
| 9 | 无法安全转换的规则在每次更新说明中逐条说明 | ✅ | `reports/latest.md` |
| 10 | 设计参考现代项目与官方资料，而非沿用 v1 实现 | ✅ | [0001](../decisions/0001-deviations-from-spec-1.5.md) |
| 11 | 规则放在哪个分组即代表意图，不做广告类提醒；修改建议留给日后的 AI 功能 | ✅ | [0001](../decisions/0001-deviations-from-spec-1.5.md) |
| 12 | 手写规则按原样保留，包括刻意不带 `no-resolve` 的 `GEOIP,CN` | ✅ | [0001](../decisions/0001-deviations-from-spec-1.5.md) #8 |
| 13 | 工程质量的长期标准：克制的呈现、清晰的模块、文档与代码同步、小步交付并自查 | ✅ | [CLAUDE.md](../../CLAUDE.md) |
| 14 | 来源失效时沿用上次的副本，长期失效只需提醒 | ✅ | [0001](../decisions/0001-deviations-from-spec-1.5.md) #5 |
| 15 | 规则集数量随 my.wei 变化，不设上限，能少则少 | ✅ | [merge-cases §9](../rules/merge-cases.md) |
| 16 | 开工前是否需要先在 GitHub 建仓库 | ➖ | 远端操作统一放到首次发布时 |

## 首次交付之后（2026-11-09）

| # | 意见 | 状态 | 落点 |
| ---: | --- | :---: | --- |
| 17 | 过滤 `ads`、`0.0.0.0/0` 这类范围过宽的上游规则，词表要有公开依据；品牌关键词等宽泛规则单独列清单提醒 | ✅ | [0002](../decisions/0002-filter-broad-upstream-rules.md)、[broad-rules](../rules/broad-rules.md) |
| 18 | v1 发布已恢复；subconverter 的 64 条上限不影响实际使用 | ✅ | [v1 迁移](../history/v1-migration.md) |
| 19 | 规则文件头应像 v1 一样简洁；domain 条目按 `+.` 层级 → 通配 → 精确主机名排列 | ✅ | [merge-cases §10](../rules/merge-cases.md#10-规则文件的排列与文件头) |
| 20 | 排列与注释首先服务于人工阅读，后续会持续调整合并与排序的呈现 | ✅ | 长期偏好 |
| 21 | 每条规则用同行注释标出来源，以及它合并、覆盖了哪些上游规则，便于审查合并算法 | ✅ | [merge-cases §10](../rules/merge-cases.md#10-规则文件的排列与文件头)、`explain --rule` |
| 22 | 将来的 MRS 放在哪里：与 YAML 同目录、同名，扩展名 `.mrs`；只做 domain 与 ipcidr；不含注释 | 🕓 | 实施 MRS 时执行 |
| 23 | 维护一份意见记录，便于双方回顾 | ✅ | 本文件 |
| 24 | 意见记录不引用原话，统一写成中性总结 | ✅ | 本文件 |
| 25 | 文档兼顾人与 AI 代理的阅读体验，可自由重组目录与段落 | ✅ | [文档地图](../README.md) |
| 26 | 准备首次发布到 GitHub | ✅ | [每日自动更新 · 首次启用](../guide/daily-automation.md#首次启用) |
| 27 | 许可证选定 GPL-3.0 | ✅ | [LICENSE](../../LICENSE)（`GPL-3.0-or-later`） |
| 28 | my.wei 中的服务器网段暂时公开；之后寻找既不公开、又能参与生成规则的办法 | 🕓 | 待设计 |
| 29 | 创建 GitHub 仓库；描述、主题等每一项元数据都认真填写，并先经维护者确认 | ✅ | [angwz/domainrouter_v2](https://github.com/angwz/domainrouter_v2) |
| 30 | 版本号体现「第二代」：以 2 开头，首个公开版本为 2.0.0 | ✅ | `pyproject.toml`、[CHANGELOG](../../CHANGELOG.md) |
| 31 | 许可证确定为 `GPL-3.0-or-later`；保留提交中的 Claude 共同作者署名；试运行通过后创建正式版本 v2.0.0 | ✅ | [v2.0.0](https://github.com/angwz/domainrouter_v2/releases/tag/v2.0.0) |
| 32 | 打开每日发布 | ✅ | `PUBLISH_ENABLED=true` |
| 33 | 尽量不在 GitHub 上制造杂物：由代理决定 Dependabot、版本附件与 v1 仓库的处理方式 | ✅ | Dependabot 只保留提醒；Release 不附加构件；v1 待切换订阅后归档 |
| 34 | 仓库主要自用：他人可以查看与提意见，但个性化规则不进入本仓库的发布；需要自用版本请 fork | ✅ | [CONTRIBUTING](../../CONTRIBUTING.md#这是一个自用仓库)、PR 仅限协作者 |
| 35 | v1 仓库保持原样，不归档、不改动 | ✅ | — |
| 36 | 发布的规则允许任何人自取；为访客提供取用地址与用法的简单指引 | ✅ | release 分支 README（自动生成）、主页「直接取用规则」 |
| 37 | 每日更新改为北京时间 06:00 | ✅ | [每日自动更新 · 时间](../guide/daily-automation.md#时间) |
| 38 | 访客的用法各不相同：只挑部分规则集、把这里当作上游收集、节点地区较少；取用指引应照顾这些情形，措辞更得体 | ✅ | release 分支 README（三种取用方式） |
| 39 | 实现 MRS 发布 | ✅ | [0003](../decisions/0003-publish-mrs.md) |
| 40 | 可视化编辑 my.wei：纯静态网页（GitHub Pages）经 GitHub API 读写，保存后立即构建发布，电脑与手机都要好用；私有输入暂缓 | 🔄 | 第 1 阶段 `edit.py` 已完成，网页待做 |
| 41 | 开启 GitHub Pages 部署编辑器，并让 my.wei 改动后立即发布 | 🕓 | 尚未确认，随编辑器一起暂停 |
| 42 | 可视化编辑器暂停实现，保存必要的状态以便日后继续 | ✅ | 进度记录 |
| 43 | 不必考虑维护者的 subconverter 是否支持 MRS：MRS 与 YAML 一样提供全套物料（含规则集清单），并在文档中同等说明 | ✅ | `rulesets-mrs.toml`、release 分支 README、[subconverter](../guide/subconverter.md) |
| 44 | 一套 my.wei 同时供 Clash 与 honk 使用，不分别维护；移除混入云厂商网段的上游列表，Azure 中国版改为直连 | ✅ | my.wei 已发布；honk 上以真实连接验证各业务组出口 |
| 45 | 规则行为以 honk 为准，Clash 作为旧方案保持兼容；honk 试用稳定后全面迁移 | 🔄 | 方向已记入 progress；现有验证只覆盖 Mihomo，尚无 honk 的自动验证 |
| 46 | 法国 OVH 主机的 IPv4 与 IPv6 网段由直连改走香港专线 | ✅ | my.wei 已从 `[Direct]` 移到 `[HK]` 并发布，honk 上真实连接验证通过 |
| 47 | Clash 中按国家匹配 IP 的规则也要在 honk 上生效 | ✅ | `geoip.dat` 收录 `geoip-xx` 国家标签（[决定 0004](../decisions/0004-country-tags-in-geoip.md)），已发布并在路由器上以真实连接验证 |
| 48 | 新购的法兰克福服务器在国家库中被误标为加拿大，需直连 | ✅ | my.wei 的 `[Direct]` 加入该网段；自有服务器一律显式列出，不依赖国家库 |
| 49 | 停用的德国旧服务器不再保留直连规则 | ✅ | my.wei 的 `[Direct]` 已移除该网段 |
| 50 | Google Cloud 单独走美国，Google 其余服务与 YouTube 的线路不变 | ✅ | 控制台与管理接口写入 `[AI]`，该分组先于 `[Google]` 匹配 |
| 51 | eBay 走美国 | ✅ | my.wei 的 `[America]` 引用两份 eBay 上游清单 |
| 52 | 射手网(伪) 直连时连接被重置 | ✅ | 多地实测后将 `assrt.net` 加入 `[HK]` |
| 53 | 退租的美国旧服务器不再保留直连规则 | ✅ | my.wei 的 `[Direct]` 已移除其 IPv4 与 IPv6 网段 |
| 54 | 家中需能打开、注册并使用 Deezer 官网 | ✅ | 香港出口被 Deezer 判为未开放；`deezer.com` 与 `dzcdn.net` 写入 `[America]`，先于 `[Media]` 匹配 |
