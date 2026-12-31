# 规则更新说明

- 生成时间（UTC）：2026-12-31T02:06:47+00:00
- generation：`6eda17579d7d3e78`
- 结果：有变化，已更新发布文件

## 宽泛规则

本次过滤上游规则 0 条，新发布的宽泛规则 0 条。完整清单见 [broad-rules.md](broad-rules.md)。

## 来源

共 217 个：正常 216 个，失败 1 个（使用旧副本）。

| 来源 | 连续失败 | 原因 |
| --- | --- | --- |
| https://raw.githubusercontent.com/MetaCubeX/meta-rules-dat/meta/geo/geosite/adobe.yaml | 13 次 | 条目数从 260 骤降到 129，疑似上游异常 |

## 规则变化

| 文件 | 条目 | 新增 | 删除 |
| --- | --- | --- | --- |
| `clash-domain/AI.yaml` | 1144 → 1145 | 1 | 0 |
| `clash-domain/America.yaml` | 2081 → 2082 | 1 | 0 |
| `clash-domain/Bilibili.yaml` | 1163 → 1164 | 1 | 0 |
| `clash-domain/China.yaml` | 113125 → 113140 | 15 | 0 |
| `clash-domain/ChinaMedia.yaml` | 5707 → 5711 | 4 | 0 |
| `clash-domain/Direct.yaml` | 2171 → 2178 | 7 | 0 |
| `clash-domain/Google.yaml` | 898 → 899 | 1 | 0 |
| `clash-domain/HK.yaml` | 1026 → 1028 | 2 | 0 |
| `clash-domain/Microsoft.yaml` | 761 → 763 | 2 | 0 |
| `clash-domain/OneDrive.yaml` | 523 → 523 | 2 | 2 |
| `clash-domain/Proxy.yaml` | 30090 → 30096 | 6 | 0 |
| `clash-domain/Singapore.yaml` | 394 → 395 | 1 | 0 |
| `clash-domain/Tencent.yaml` | 2597 → 2599 | 2 | 0 |

<details>
<summary><code>clash-domain/AI.yaml</code></summary>

新增（1）：

```text
+.google.ai
```

</details>

<details>
<summary><code>clash-domain/America.yaml</code></summary>

新增（1）：

```text
+.azurecr.cn
```

</details>

<details>
<summary><code>clash-domain/Bilibili.yaml</code></summary>

新增（1）：

```text
+.doubao.link
```

</details>

<details>
<summary><code>clash-domain/China.yaml</code></summary>

新增（15）：

```text
+.allsaints.group
+.allsaints.site
+.allsaints.tv
+.allsaintsm.com
+.asofme.com
+.asofone.com
+.asofone.xyz
+.baiduyijian.com
+.cddyjy.com
+.cgsan.com
+.cysuo.com
+.doubao.link
+.kdgalaxy.com
+.qianwenaiapi.com
+.tencentcloudmaas.com
```

</details>

<details>
<summary><code>clash-domain/ChinaMedia.yaml</code></summary>

新增（4）：

```text
+.aipage.cn
+.baiduyijian.com
+.cysuo.com
+.starrails.com
```

</details>

<details>
<summary><code>clash-domain/Direct.yaml</code></summary>

新增（7）：

```text
+.chat.baidu.com
+.doubao.link
+.minimax.cn
+.modelscope.cn
+.qianwenaiapi.com
+.siliconflow.cn
+.yiyan.baidu.com
```

</details>

<details>
<summary><code>clash-domain/Google.yaml</code></summary>

新增（1）：

```text
+.google.ai
```

</details>

<details>
<summary><code>clash-domain/HK.yaml</code></summary>

新增（2）：

```text
+.azurecr.io
+.int-azure-api.net
```

</details>

<details>
<summary><code>clash-domain/Microsoft.yaml</code></summary>

新增（2）：

```text
+.azurecr.io
+.int-azure-api.net
```

</details>

<details>
<summary><code>clash-domain/OneDrive.yaml</code></summary>

新增（2）：

```text
+.tr.abir.ga
+.tracker.2550505.my
```

删除（2）：

```text
+.edgev.duckdns.org
tr.abir.ga
```

</details>

<details>
<summary><code>clash-domain/Proxy.yaml</code></summary>

新增（6）：

```text
+.int-azure-api.net
+.nano.org
+.starrails.com
+.utopia.cool
+.vneshtbank.ru
+.windows-ppe.net
```

</details>

<details>
<summary><code>clash-domain/Singapore.yaml</code></summary>

新增（1）：

```text
+.nano.org
```

</details>

<details>
<summary><code>clash-domain/Tencent.yaml</code></summary>

新增（2）：

```text
+.tencentcloudmaas.com
+.tencentmaas.com
```

</details>

## 优化统计

| 规则组 | 输入 | 输出 | 重复 | 被覆盖 | 合并 |
| --- | --- | --- | --- | --- | --- |
| Direct | 3989 | 2766 | 358 | 22 | 859 |
| NS | 9 | 8 | 1 | 0 | 0 |
| AI | 3099 | 1324 | 1714 | 31 | 47 |
| TikTok | 79 | 61 | 12 | 6 | 0 |
| Bilibili | 1534 | 1180 | 310 | 40 | 8 |
| Tencent | 3378 | 2652 | 558 | 167 | 0 |
| Netflix | 146 | 146 | 0 | 0 | 0 |
| YouTube | 383 | 205 | 171 | 2 | 10 |
| Google | 8383 | 7608 | 612 | 103 | 85 |
| Telegram | 104 | 62 | 33 | 0 | 9 |
| Japan | 537 | 308 | 195 | 33 | 0 |
| HK | 1667 | 1099 | 498 | 36 | 68 |
| Apple | 3469 | 1591 | 1426 | 293 | 2 |
| Singapore | 566 | 399 | 167 | 0 | 0 |
| America | 2939 | 2086 | 668 | 179 | 8 |
| ChinaMedia | 10234 | 7456 | 2249 | 449 | 117 |
| OneDrive | 915 | 535 | 240 | 47 | 150 |
| Microsoft | 1467 | 770 | 617 | 73 | 14 |
| Media | 13902 | 12601 | 1004 | 260 | 55 |
| Proxy | 69264 | 30254 | 32771 | 6136 | 104 |
| China | 501067 | 125809 | 333117 | 618 | 41523 |

## 会触发 DNS 解析的手写内联规则

按原样保留（未加 no-resolve）：
- `GEOIP,CN: DIRECT`
