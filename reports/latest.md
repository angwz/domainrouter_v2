# 规则更新说明

- 生成时间（UTC）：2026-12-13T09:25:17+00:00
- generation：`a0850624af621c04`
- 结果：有变化，已更新发布文件

## 宽泛规则

本次过滤上游规则 0 条，新发布的宽泛规则 0 条。完整清单见 [broad-rules.md](broad-rules.md)。

## 来源

共 211 个：正常 211 个，失败 0 个（使用旧副本）。

## 规则变化

| 文件 | 条目 | 新增 | 删除 |
| --- | --- | --- | --- |
| `clash-domain/AI.yaml` | 1113 → 1121 | 8 | 0 |
| `clash-domain/America.yaml` | 1694 → 1698 | 4 | 0 |

<details>
<summary><code>clash-domain/AI.yaml</code></summary>

新增（8）：

```text
+.antigravity.google.com
+.qwen.com
aicode.clients.google.com
aicode.clients6.google.com
alkalicore-pa.clients.google.com
alkalimakersuite-pa.clients.google.com
antigravity.static.usercontent.goog
webchannel-alkalimakersuite-pa.clients.google.com
```

</details>

<details>
<summary><code>clash-domain/America.yaml</code></summary>

新增（4）：

```text
+.fsdn.com
+.sf.net
+.sourceforge.com
+.sourceforge.net
```

</details>

## 优化统计

| 规则组 | 输入 | 输出 | 重复 | 被覆盖 | 合并 |
| --- | --- | --- | --- | --- | --- |
| Direct | 3782 | 2569 | 348 | 22 | 859 |
| NS | 9 | 8 | 1 | 0 | 0 |
| AI | 3043 | 1298 | 1685 | 30 | 47 |
| TikTok | 75 | 61 | 12 | 2 | 0 |
| Bilibili | 1539 | 1177 | 310 | 48 | 8 |
| Tencent | 3376 | 2650 | 558 | 167 | 0 |
| Netflix | 1303 | 1158 | 24 | 0 | 122 |
| YouTube | 367 | 189 | 176 | 2 | 0 |
| Google | 8467 | 7572 | 612 | 223 | 85 |
| Telegram | 106 | 63 | 33 | 0 | 10 |
| Japan | 547 | 308 | 195 | 43 | 0 |
| HK | 4613 | 3779 | 540 | 42 | 286 |
| Apple | 3473 | 1592 | 1428 | 292 | 2 |
| Singapore | 563 | 398 | 165 | 0 | 0 |
| America | 2518 | 1702 | 631 | 179 | 8 |
| ChinaMedia | 10012 | 7279 | 2227 | 426 | 117 |
| OneDrive | 911 | 514 | 359 | 35 | 6 |
| Microsoft | 1512 | 771 | 611 | 123 | 14 |
| Media | 13903 | 12602 | 1002 | 262 | 55 |
| Proxy | 69526 | 30099 | 32785 | 6538 | 106 |
| China | 502627 | 123419 | 337589 | 72 | 41548 |

## 会触发 DNS 解析的手写内联规则

按原样保留（未加 no-resolve）：
- `GEOIP,CN: DIRECT`
