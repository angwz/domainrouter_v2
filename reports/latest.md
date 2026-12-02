# 规则更新说明

- 生成时间（UTC）：2026-12-02T15:10:04+00:00
- generation：`3aecc6ab4c62e676`
- 结果：有变化，已更新发布文件

## 宽泛规则

本次过滤上游规则 0 条，新发布的宽泛规则 1 条。完整清单见 [broad-rules.md](broad-rules.md)。

| 新发布 | 说明 | 文件 |
| --- | --- | --- |
| `PROCESS-NAME,BackupandSync` | 该程序的全部流量 | `clash-classic/YouTube-classic.yaml` |

## 来源

共 211 个：正常 211 个，失败 0 个（使用旧副本）。

## 规则变化

| 文件 | 条目 | 新增 | 删除 |
| --- | --- | --- | --- |
| `clash-classic/YouTube-classic.yaml` | 1 → 2 | 1 | 0 |
| `clash-domain/Apple.yaml` | 1561 → 1559 | 2 | 4 |
| `clash-domain/ChinaMedia.yaml` | 5513 → 5514 | 1 | 0 |
| `clash-domain/Direct.yaml` | 1980 → 1985 | 5 | 0 |
| `clash-domain/HK.yaml` | 1063 → 1064 | 1 | 0 |
| `clash-domain/Proxy.yaml` | 29918 → 29919 | 1 | 0 |
| `clash-domain/YouTube.yaml` | 180 → 184 | 5 | 1 |

<details>
<summary><code>clash-classic/YouTube-classic.yaml</code></summary>

新增（1）：

```text
PROCESS-NAME,BackupandSync
```

</details>

<details>
<summary><code>clash-domain/Apple.yaml</code></summary>

新增（2）：

```text
+.apple.com.edgekey.net
+.icloud.com.edgekey.net
```

删除（4）：

```text
+.gsp4-cn.ls.apple.com.edgekey.net
+.store.apple.com.edgekey.net
+.www.apple.com.edgekey.net
lookup-api.apple.com.edgekey.net
```

</details>

<details>
<summary><code>clash-domain/ChinaMedia.yaml</code></summary>

新增（1）：

```text
+.alibabacloudsso.com
```

</details>

<details>
<summary><code>clash-domain/Direct.yaml</code></summary>

新增（5）：

```text
+.chatterfly.cn
+.chatterfly.tencent.com
+.chatterflycdn.com
+.giteeusercontent.com
+.workbuddy.host
```

</details>

<details>
<summary><code>clash-domain/HK.yaml</code></summary>

新增（1）：

```text
+.alibabacloudsso.com
```

</details>

<details>
<summary><code>clash-domain/Proxy.yaml</code></summary>

新增（1）：

```text
+.alibabacloudsso.com
```

</details>

<details>
<summary><code>clash-domain/YouTube.yaml</code></summary>

新增（5）：

```text
+.docs.google.com
+.drive.google.com
+.googledrive.com
+.googleusercontent.com
www.googleapis.com
```

删除（1）：

```text
yt3.googleusercontent.com
```

</details>

## 优化统计

| 规则组 | 输入 | 输出 | 重复 | 被覆盖 | 合并 |
| --- | --- | --- | --- | --- | --- |
| Direct | 3787 | 2574 | 348 | 22 | 859 |
| NS | 9 | 8 | 1 | 0 | 0 |
| AI | 2994 | 1284 | 1654 | 26 | 47 |
| TikTok | 75 | 61 | 12 | 2 | 0 |
| Bilibili | 1539 | 1177 | 310 | 48 | 8 |
| Tencent | 3376 | 2650 | 558 | 167 | 0 |
| Netflix | 1303 | 1158 | 24 | 0 | 122 |
| YouTube | 367 | 189 | 176 | 2 | 0 |
| Google | 8695 | 7806 | 612 | 217 | 85 |
| Telegram | 106 | 64 | 32 | 0 | 10 |
| Japan | 547 | 308 | 195 | 43 | 0 |
| HK | 4613 | 3779 | 540 | 42 | 286 |
| Apple | 3473 | 1592 | 1428 | 292 | 2 |
| Singapore | 557 | 392 | 165 | 0 | 0 |
| America | 2514 | 1698 | 631 | 179 | 8 |
| ChinaMedia | 9990 | 7259 | 2225 | 426 | 117 |
| OneDrive | 911 | 514 | 359 | 35 | 6 |
| Microsoft | 1512 | 771 | 611 | 123 | 14 |
| Media | 13903 | 12602 | 1002 | 262 | 55 |
| Proxy | 69516 | 30077 | 32796 | 6541 | 102 |
| China | 506931 | 123435 | 337589 | 72 | 45836 |

## 会触发 DNS 解析的手写内联规则

按原样保留（未加 no-resolve）：
- `GEOIP,CN: DIRECT`
