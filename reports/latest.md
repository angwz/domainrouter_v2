# 规则更新说明

- 生成时间（UTC）：2026-12-22T02:59:08+00:00
- generation：`33900610003689fc`
- 结果：有变化，已更新发布文件

## 宽泛规则

本次过滤上游规则 0 条，新发布的宽泛规则 0 条。完整清单见 [broad-rules.md](broad-rules.md)。

## 来源

共 211 个：正常 211 个，失败 0 个（使用旧副本）。

## 规则变化

| 文件 | 条目 | 新增 | 删除 |
| --- | --- | --- | --- |
| `clash-domain/AI.yaml` | 1131 → 1132 | 1 | 0 |
| `clash-domain/ChinaMedia.yaml` | 5534 → 5556 | 22 | 0 |
| `clash-domain/Direct.yaml` | 1982 → 1989 | 8 | 1 |
| `clash-domain/Proxy.yaml` | 30003 → 30033 | 30 | 0 |

<details>
<summary><code>clash-domain/AI.yaml</code></summary>

新增（1）：

```text
+.kling.ai
```

</details>

<details>
<summary><code>clash-domain/ChinaMedia.yaml</code></summary>

新增（22）：

```text
+.arcane.com
+.bandletale.com
+.competetft.com
+.emea-competitiveops.com
+.hextechmayhem.com
+.playriftbound.com
+.playruneterra.com
+.rdatasrv.net
+.rgmerch.io
+.riot-store.co.kr
+.riotcdn.com
+.riotesports.com
+.riotesportsdata.com
+.riotgames.io
+.riotsports.com
+.songofnunu.com
+.teamfighttactics.com
+.tellstones.com
+.themageseeker.com
+.valorantesports.com
+.wildriftesports.com
riotgamespatcher-a.akamaihd.net
```

</details>

<details>
<summary><code>clash-domain/Direct.yaml</code></summary>

新增（8）：

```text
+.hivoice.cn
+.marvis.qq.com
+.mimo.mi.com
+.mimo.xiaomi.com
+.stepfun.com
+.unisound.com
+.wenxin.baidu.com
+.yunzhisheng.cn
```

删除（1）：

```text
+.yiyan.baidu.com
```

</details>

<details>
<summary><code>clash-domain/Proxy.yaml</code></summary>

新增（30）：

```text
+.arcane.com
+.bandletale.com
+.beastgames.com
+.beastphilanthropy.org
+.competetft.com
+.emea-competitiveops.com
+.feastables.com
+.hextechmayhem.com
+.kling.ai
+.lunchly.com
+.mrbeast.store
+.mrbeastburger.com
+.mrbeastjobs.com
+.playriftbound.com
+.playruneterra.com
+.rdatasrv.net
+.rgmerch.io
+.riot-store.co.kr
+.riotcdn.com
+.riotesports.com
+.riotesportsdata.com
+.riotgames.io
+.riotsports.com
+.songofnunu.com
+.teamfighttactics.com
+.tellstones.com
+.themageseeker.com
+.themostdangerousgames.com
+.valorantesports.com
+.wildriftesports.com
```

</details>

## 优化统计

| 规则组 | 输入 | 输出 | 重复 | 被覆盖 | 合并 |
| --- | --- | --- | --- | --- | --- |
| Direct | 3792 | 2581 | 346 | 22 | 859 |
| NS | 9 | 8 | 1 | 0 | 0 |
| AI | 3072 | 1311 | 1701 | 30 | 47 |
| TikTok | 75 | 61 | 12 | 2 | 0 |
| Bilibili | 1539 | 1177 | 310 | 48 | 8 |
| Tencent | 3376 | 2650 | 558 | 167 | 0 |
| Netflix | 1303 | 1158 | 24 | 0 | 122 |
| YouTube | 368 | 190 | 176 | 2 | 0 |
| Google | 8452 | 7557 | 612 | 223 | 85 |
| Telegram | 103 | 62 | 32 | 0 | 9 |
| Japan | 547 | 308 | 195 | 43 | 0 |
| HK | 4613 | 3779 | 540 | 42 | 286 |
| Apple | 3473 | 1591 | 1428 | 293 | 2 |
| Singapore | 563 | 398 | 165 | 0 | 0 |
| America | 2551 | 1735 | 631 | 179 | 8 |
| ChinaMedia | 10056 | 7301 | 2249 | 426 | 117 |
| OneDrive | 911 | 514 | 359 | 35 | 6 |
| Microsoft | 1511 | 770 | 611 | 123 | 14 |
| Media | 13904 | 12601 | 1004 | 262 | 55 |
| Proxy | 69119 | 30191 | 32787 | 6038 | 104 |
| China | 502623 | 123419 | 337589 | 72 | 41544 |

## 会触发 DNS 解析的手写内联规则

按原样保留（未加 no-resolve）：
- `GEOIP,CN: DIRECT`
