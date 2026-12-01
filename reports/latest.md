# 规则更新说明

- 生成时间（UTC）：2026-12-01T10:21:57+00:00
- generation：`db4224dca69a4bcc`
- 结果：有变化，已更新发布文件

## 宽泛规则

本次过滤上游规则 0 条，新发布的宽泛规则 0 条。完整清单见 [broad-rules.md](broad-rules.md)。

## 来源

共 210 个：正常 210 个，失败 0 个（使用旧副本）。

## 规则变化

| 文件 | 条目 | 新增 | 删除 |
| --- | --- | --- | --- |
| `clash-domain/AI.yaml` | 1108 → 1108 | 1 | 1 |
| `clash-domain/Apple.yaml` | 1561 → 1561 | 1 | 1 |
| `clash-domain/Direct.yaml` | 1980 → 1980 | 1 | 1 |
| `clash-domain/Media.yaml` | 11121 → 11121 | 1 | 1 |
| `clash-domain/Microsoft.yaml` | 764 → 764 | 1 | 1 |
| `clash-domain/Proxy.yaml` | 29917 → 29918 | 1 | 0 |
| `clash-domain/Telegram.yaml` | 31 → 32 | 1 | 0 |

<details>
<summary><code>clash-domain/AI.yaml</code></summary>

新增（1）：

```text
7h15.rul353t.1s.m4d3.by.sukk4w.skk.moe
```

删除（1）：

```text
7h15.ru1353t.1s.m4d3.by.5ukk4w.skk.moe
```

</details>

<details>
<summary><code>clash-domain/Apple.yaml</code></summary>

新增（1）：

```text
7h15.rul353t.1s.m4d3.by.sukk4w.skk.moe
```

删除（1）：

```text
7h15.ru1353t.1s.m4d3.by.5ukk4w.skk.moe
```

</details>

<details>
<summary><code>clash-domain/Direct.yaml</code></summary>

新增（1）：

```text
7h15.rul353t.1s.m4d3.by.sukk4w.skk.moe
```

删除（1）：

```text
7h15.ru1353t.1s.m4d3.by.5ukk4w.skk.moe
```

</details>

<details>
<summary><code>clash-domain/Media.yaml</code></summary>

新增（1）：

```text
7h15.rul353t.1s.m4d3.by.sukk4w.skk.moe
```

删除（1）：

```text
7h15.ru1353t.1s.m4d3.by.5ukk4w.skk.moe
```

</details>

<details>
<summary><code>clash-domain/Microsoft.yaml</code></summary>

新增（1）：

```text
7h15.rul353t.1s.m4d3.by.sukk4w.skk.moe
```

删除（1）：

```text
7h15.ru1353t.1s.m4d3.by.5ukk4w.skk.moe
```

</details>

<details>
<summary><code>clash-domain/Proxy.yaml</code></summary>

新增（1）：

```text
+.snkesports.com
```

</details>

<details>
<summary><code>clash-domain/Telegram.yaml</code></summary>

新增（1）：

```text
7h15.rul353t.1s.m4d3.by.sukk4w.skk.moe
```

</details>

## 优化统计

| 规则组 | 输入 | 输出 | 重复 | 被覆盖 | 合并 |
| --- | --- | --- | --- | --- | --- |
| Direct | 3781 | 2569 | 347 | 22 | 859 |
| NS | 9 | 8 | 1 | 0 | 0 |
| AI | 2994 | 1284 | 1654 | 26 | 47 |
| TikTok | 75 | 61 | 12 | 2 | 0 |
| Bilibili | 1539 | 1177 | 310 | 48 | 8 |
| Tencent | 3376 | 2650 | 558 | 167 | 0 |
| Netflix | 1303 | 1158 | 24 | 0 | 122 |
| YouTube | 361 | 184 | 176 | 1 | 0 |
| Google | 8695 | 7806 | 612 | 217 | 85 |
| Telegram | 106 | 64 | 32 | 0 | 10 |
| Japan | 547 | 308 | 195 | 43 | 0 |
| HK | 4612 | 3778 | 540 | 42 | 286 |
| Apple | 3468 | 1594 | 1428 | 285 | 4 |
| Singapore | 557 | 392 | 165 | 0 | 0 |
| America | 2514 | 1698 | 631 | 179 | 8 |
| ChinaMedia | 9989 | 7258 | 2225 | 426 | 117 |
| OneDrive | 911 | 514 | 359 | 35 | 6 |
| Microsoft | 1512 | 771 | 611 | 123 | 14 |
| Media | 13903 | 12602 | 1002 | 262 | 55 |
| Proxy | 69515 | 30076 | 32796 | 6541 | 102 |
| China | 506931 | 123435 | 337589 | 72 | 45836 |

## 会触发 DNS 解析的手写内联规则

按原样保留（未加 no-resolve）：
- `GEOIP,CN: DIRECT`
