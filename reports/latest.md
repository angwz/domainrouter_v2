# 规则更新说明

- 生成时间（UTC）：2026-12-06T02:56:00+00:00
- generation：`98700b687c5f9f66`
- 结果：有变化，已更新发布文件

## 宽泛规则

本次过滤上游规则 0 条，新发布的宽泛规则 0 条。完整清单见 [broad-rules.md](broad-rules.md)。

## 来源

共 211 个：正常 211 个，失败 0 个（使用旧副本）。

## 规则变化

| 文件 | 条目 | 新增 | 删除 |
| --- | --- | --- | --- |
| `clash-domain/AI.yaml` | 1109 → 1111 | 2 | 0 |
| `clash-domain/Proxy.yaml` | 29925 → 29927 | 2 | 0 |
| `clash-domain/Singapore.yaml` | 388 → 394 | 6 | 0 |

<details>
<summary><code>clash-domain/AI.yaml</code></summary>

新增（2）：

```text
+.openaimerge.com
+.searchgpt.com
```

</details>

<details>
<summary><code>clash-domain/Proxy.yaml</code></summary>

新增（2）：

```text
+.openaimerge.com
+.searchgpt.com
```

</details>

<details>
<summary><code>clash-domain/Singapore.yaml</code></summary>

新增（6）：

```text
+.bybit.eu
+.bybit.kz
+.bybit.org
+.ffbbbdc6d3c353211fe2ba39c9f744cd.com
+.ffe390afd658c19dcbf707e0597b846d.de
+.wsot2022.com
```

</details>

## 优化统计

| 规则组 | 输入 | 输出 | 重复 | 被覆盖 | 合并 |
| --- | --- | --- | --- | --- | --- |
| Direct | 3787 | 2574 | 348 | 22 | 859 |
| NS | 9 | 8 | 1 | 0 | 0 |
| AI | 3017 | 1289 | 1668 | 30 | 47 |
| TikTok | 75 | 61 | 12 | 2 | 0 |
| Bilibili | 1539 | 1177 | 310 | 48 | 8 |
| Tencent | 3376 | 2650 | 558 | 167 | 0 |
| Netflix | 1303 | 1158 | 24 | 0 | 122 |
| YouTube | 367 | 189 | 176 | 2 | 0 |
| Google | 8568 | 7679 | 612 | 217 | 85 |
| Telegram | 106 | 64 | 32 | 0 | 10 |
| Japan | 547 | 308 | 195 | 43 | 0 |
| HK | 4613 | 3779 | 540 | 42 | 286 |
| Apple | 3473 | 1592 | 1428 | 292 | 2 |
| Singapore | 563 | 398 | 165 | 0 | 0 |
| America | 2514 | 1698 | 631 | 179 | 8 |
| ChinaMedia | 10012 | 7279 | 2227 | 426 | 117 |
| OneDrive | 911 | 514 | 359 | 35 | 6 |
| Microsoft | 1512 | 771 | 611 | 123 | 14 |
| Media | 13903 | 12602 | 1002 | 262 | 55 |
| Proxy | 69520 | 30085 | 32792 | 6541 | 102 |
| China | 502598 | 123422 | 337589 | 72 | 41516 |

## 会触发 DNS 解析的手写内联规则

按原样保留（未加 no-resolve）：
- `GEOIP,CN: DIRECT`
