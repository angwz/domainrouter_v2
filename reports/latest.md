# 规则更新说明

- 生成时间（UTC）：2026-12-29T04:07:09+00:00
- generation：`753daf5b9a59ba4a`
- 结果：有变化，已更新发布文件

## 宽泛规则

本次过滤上游规则 0 条，新发布的宽泛规则 0 条。完整清单见 [broad-rules.md](broad-rules.md)。

## 来源

共 217 个：正常 216 个，失败 1 个（使用旧副本）。

| 来源 | 连续失败 | 原因 |
| --- | --- | --- |
| https://raw.githubusercontent.com/MetaCubeX/meta-rules-dat/meta/geo/geosite/adobe.yaml | 10 次 | 条目数从 260 骤降到 129，疑似上游异常 |

## 规则变化

| 文件 | 条目 | 新增 | 删除 |
| --- | --- | --- | --- |
| `clash-domain/OneDrive.yaml` | 521 → 524 | 7 | 4 |

<details>
<summary><code>clash-domain/OneDrive.yaml</code></summary>

新增（7）：

```text
+.edgev.duckdns.org
+.tr.abir.ga
+.tr.btube3.com
+.v2.iperson.xyz
torrent.tracker.durukanbal.com
tr3.ysagin.top
tracker.dhitechnical.com
```

删除（4）：

```text
+.torrent.tracker.durukanbal.com
+.tr3.ysagin.top
+.tracker.dhitechnical.com
tr.abir.ga
```

</details>

## 优化统计

| 规则组 | 输入 | 输出 | 重复 | 被覆盖 | 合并 |
| --- | --- | --- | --- | --- | --- |
| Direct | 3981 | 2759 | 357 | 22 | 859 |
| NS | 9 | 8 | 1 | 0 | 0 |
| AI | 3088 | 1321 | 1708 | 29 | 47 |
| TikTok | 75 | 61 | 12 | 2 | 0 |
| Bilibili | 1527 | 1177 | 310 | 36 | 8 |
| Tencent | 3376 | 2650 | 558 | 167 | 0 |
| Netflix | 146 | 146 | 0 | 0 | 0 |
| YouTube | 368 | 190 | 176 | 2 | 0 |
| Google | 8368 | 7593 | 612 | 103 | 85 |
| Telegram | 103 | 62 | 32 | 0 | 9 |
| Japan | 537 | 308 | 195 | 33 | 0 |
| HK | 1687 | 1117 | 498 | 38 | 68 |
| Apple | 3468 | 1591 | 1426 | 292 | 2 |
| Singapore | 565 | 398 | 167 | 0 | 0 |
| America | 2954 | 2103 | 668 | 177 | 8 |
| ChinaMedia | 10226 | 7452 | 2247 | 447 | 117 |
| OneDrive | 915 | 536 | 240 | 47 | 148 |
| Microsoft | 1466 | 768 | 616 | 75 | 14 |
| Media | 13902 | 12601 | 1004 | 260 | 55 |
| Proxy | 69235 | 30231 | 32771 | 6130 | 104 |
| China | 501052 | 125794 | 333117 | 618 | 41523 |

## 会触发 DNS 解析的手写内联规则

按原样保留（未加 no-resolve）：
- `GEOIP,CN: DIRECT`
