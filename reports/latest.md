# 规则更新说明

- 生成时间（UTC）：2026-12-16T09:42:05+00:00
- generation：`5ea0c4c216bfcc36`
- 结果：有变化，已更新发布文件

## 宽泛规则

本次过滤上游规则 0 条，新发布的宽泛规则 0 条。完整清单见 [broad-rules.md](broad-rules.md)。

## 来源

共 211 个：正常 211 个，失败 0 个（使用旧副本）。

## 规则变化

| 文件 | 条目 | 新增 | 删除 |
| --- | --- | --- | --- |
| `clash-domain/AI.yaml` | 1121 → 1122 | 1 | 0 |
| `clash-domain/Google.yaml` | 880 → 883 | 3 | 0 |
| `clash-domain/Proxy.yaml` | 29942 → 29952 | 10 | 0 |
| `clash-domain/YouTube.yaml` | 184 → 185 | 1 | 0 |

<details>
<summary><code>clash-domain/AI.yaml</code></summary>

新增（1）：

```text
+.undetectable.ai
```

</details>

<details>
<summary><code>clash-domain/Google.yaml</code></summary>

新增（3）：

```text
+.doubleclick.ne.jp
+.g.ai
+.youtube-3rd-party.com
```

</details>

<details>
<summary><code>clash-domain/Proxy.yaml</code></summary>

新增（10）：

```text
+.alfabank.sale
+.t-static-wv.ru
+.tb.ru
+.timeweb.org
+.tw1.ru
+.tw1.su
+.twc1.net
+.undetectable.ai
+.webtm.ru
+.youtube-3rd-party.com
```

</details>

<details>
<summary><code>clash-domain/YouTube.yaml</code></summary>

新增（1）：

```text
+.youtube-3rd-party.com
```

</details>

## 优化统计

| 规则组 | 输入 | 输出 | 重复 | 被覆盖 | 合并 |
| --- | --- | --- | --- | --- | --- |
| Direct | 3782 | 2569 | 348 | 22 | 859 |
| NS | 9 | 8 | 1 | 0 | 0 |
| AI | 3048 | 1299 | 1689 | 30 | 47 |
| TikTok | 75 | 61 | 12 | 2 | 0 |
| Bilibili | 1539 | 1177 | 310 | 48 | 8 |
| Tencent | 3376 | 2650 | 558 | 167 | 0 |
| Netflix | 1303 | 1158 | 24 | 0 | 122 |
| YouTube | 368 | 190 | 176 | 2 | 0 |
| Google | 8470 | 7575 | 612 | 223 | 85 |
| Telegram | 106 | 63 | 33 | 0 | 10 |
| Japan | 547 | 308 | 195 | 43 | 0 |
| HK | 4613 | 3779 | 540 | 42 | 286 |
| Apple | 3473 | 1592 | 1428 | 292 | 2 |
| Singapore | 563 | 398 | 165 | 0 | 0 |
| America | 2518 | 1702 | 631 | 179 | 8 |
| ChinaMedia | 10012 | 7279 | 2227 | 426 | 117 |
| OneDrive | 911 | 514 | 359 | 35 | 6 |
| Microsoft | 1512 | 771 | 611 | 123 | 14 |
| Media | 13906 | 12602 | 1005 | 262 | 55 |
| Proxy | 69543 | 30110 | 32785 | 6544 | 106 |
| China | 502627 | 123419 | 337589 | 72 | 41548 |

## 会触发 DNS 解析的手写内联规则

按原样保留（未加 no-resolve）：
- `GEOIP,CN: DIRECT`
