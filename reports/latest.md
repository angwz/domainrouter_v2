# 规则更新说明

- 生成时间（UTC）：2026-12-29T14:26:40+00:00
- generation：`f7c9be50370d68fe`
- 结果：有变化，已更新发布文件

## 宽泛规则

本次过滤上游规则 0 条，新发布的宽泛规则 0 条。完整清单见 [broad-rules.md](broad-rules.md)。

## 来源

共 217 个：正常 216 个，失败 1 个（使用旧副本）。

| 来源 | 连续失败 | 原因 |
| --- | --- | --- |
| https://raw.githubusercontent.com/MetaCubeX/meta-rules-dat/meta/geo/geosite/adobe.yaml | 11 次 | 条目数从 260 骤降到 129，疑似上游异常 |

## 规则变化

| 文件 | 条目 | 新增 | 删除 |
| --- | --- | --- | --- |
| `clash-domain/AI.yaml` | 1142 → 1144 | 2 | 0 |
| `clash-domain/America.yaml` | 2099 → 2081 | 2 | 20 |
| `clash-domain/Bilibili.yaml` | 1161 → 1163 | 2 | 0 |
| `clash-domain/Google.yaml` | 884 → 898 | 14 | 0 |
| `clash-domain/HK.yaml` | 1046 → 1026 | 0 | 20 |
| `clash-domain/OneDrive.yaml` | 524 → 523 | 2 | 3 |
| `clash-domain/Proxy.yaml` | 30073 → 30090 | 17 | 0 |
| `clash-domain/YouTube.yaml` | 185 → 200 | 15 | 0 |

<details>
<summary><code>clash-domain/AI.yaml</code></summary>

新增（2）：

```text
+.stitch.google.com
stitch.googleapis.com
```

</details>

<details>
<summary><code>clash-domain/America.yaml</code></summary>

新增（2）：

```text
+.deezer.com
+.dzcdn.net
```

删除（20）：

```text
productionresultssa0.blob.core.windows.net
productionresultssa1.blob.core.windows.net
productionresultssa10.blob.core.windows.net
productionresultssa11.blob.core.windows.net
productionresultssa12.blob.core.windows.net
productionresultssa13.blob.core.windows.net
productionresultssa14.blob.core.windows.net
productionresultssa15.blob.core.windows.net
productionresultssa16.blob.core.windows.net
productionresultssa17.blob.core.windows.net
productionresultssa18.blob.core.windows.net
productionresultssa19.blob.core.windows.net
productionresultssa2.blob.core.windows.net
productionresultssa3.blob.core.windows.net
productionresultssa4.blob.core.windows.net
productionresultssa5.blob.core.windows.net
productionresultssa6.blob.core.windows.net
productionresultssa7.blob.core.windows.net
productionresultssa8.blob.core.windows.net
productionresultssa9.blob.core.windows.net
```

</details>

<details>
<summary><code>clash-domain/Bilibili.yaml</code></summary>

新增（2）：

```text
+.capcutapi.com
+.capcutstatic.com
```

</details>

<details>
<summary><code>clash-domain/Google.yaml</code></summary>

新增（14）：

```text
+.youtube.co.it
+.youtube.co.me
+.youtube.co.ni
+.youtube.co.nl
+.youtube.co.rs
+.youtube.com.cy
+.youtube.com.kh
+.youtube.ec
+.youtube.hn
+.youtube.id
+.youtube.li
+.youtubebrandcast.com
+.youtubemusic.com
+.youtubetv.com
```

</details>

<details>
<summary><code>clash-domain/HK.yaml</code></summary>

删除（20）：

```text
productionresultssa0.blob.core.windows.net
productionresultssa1.blob.core.windows.net
productionresultssa10.blob.core.windows.net
productionresultssa11.blob.core.windows.net
productionresultssa12.blob.core.windows.net
productionresultssa13.blob.core.windows.net
productionresultssa14.blob.core.windows.net
productionresultssa15.blob.core.windows.net
productionresultssa16.blob.core.windows.net
productionresultssa17.blob.core.windows.net
productionresultssa18.blob.core.windows.net
productionresultssa19.blob.core.windows.net
productionresultssa2.blob.core.windows.net
productionresultssa3.blob.core.windows.net
productionresultssa4.blob.core.windows.net
productionresultssa5.blob.core.windows.net
productionresultssa6.blob.core.windows.net
productionresultssa7.blob.core.windows.net
productionresultssa8.blob.core.windows.net
productionresultssa9.blob.core.windows.net
```

</details>

<details>
<summary><code>clash-domain/OneDrive.yaml</code></summary>

新增（2）：

```text
+.tr3.ysagin.top
tr.abir.ga
```

删除（3）：

```text
+.tr.abir.ga
+.v2.iperson.xyz
tr3.ysagin.top
```

</details>

<details>
<summary><code>clash-domain/Proxy.yaml</code></summary>

新增（17）：

```text
+.regprivate.ru
+.stel.com
+.v2ex.pro
+.youtube.co.it
+.youtube.co.me
+.youtube.co.ni
+.youtube.co.nl
+.youtube.co.rs
+.youtube.com.cy
+.youtube.com.kh
+.youtube.ec
+.youtube.hn
+.youtube.id
+.youtube.li
+.youtubebrandcast.com
+.youtubemusic.com
+.youtubetv.com
```

</details>

<details>
<summary><code>clash-domain/YouTube.yaml</code></summary>

新增（15）：

```text
+.youtube.co.it
+.youtube.co.me
+.youtube.co.ni
+.youtube.co.nl
+.youtube.co.rs
+.youtube.com.cy
+.youtube.com.kh
+.youtube.ec
+.youtube.hn
+.youtube.id
+.youtube.li
+.youtubebrandcast.com
+.youtubemusic.com
+.youtubetv.com
jnn-pa.googleapis.com
```

</details>

## 优化统计

| 规则组 | 输入 | 输出 | 重复 | 被覆盖 | 合并 |
| --- | --- | --- | --- | --- | --- |
| Direct | 3981 | 2759 | 357 | 22 | 859 |
| NS | 9 | 8 | 1 | 0 | 0 |
| AI | 3095 | 1323 | 1712 | 30 | 47 |
| TikTok | 75 | 61 | 12 | 2 | 0 |
| Bilibili | 1529 | 1179 | 310 | 36 | 8 |
| Tencent | 3376 | 2650 | 558 | 167 | 0 |
| Netflix | 146 | 146 | 0 | 0 | 0 |
| YouTube | 383 | 205 | 171 | 2 | 10 |
| Google | 8382 | 7607 | 612 | 103 | 85 |
| Telegram | 104 | 62 | 33 | 0 | 9 |
| Japan | 537 | 308 | 195 | 33 | 0 |
| HK | 1667 | 1097 | 498 | 38 | 68 |
| Apple | 3469 | 1591 | 1426 | 293 | 2 |
| Singapore | 565 | 398 | 167 | 0 | 0 |
| America | 2936 | 2085 | 668 | 177 | 8 |
| ChinaMedia | 10226 | 7452 | 2247 | 447 | 117 |
| OneDrive | 913 | 535 | 240 | 46 | 148 |
| Microsoft | 1466 | 768 | 616 | 75 | 14 |
| Media | 13902 | 12601 | 1004 | 260 | 55 |
| Proxy | 69253 | 30248 | 32771 | 6131 | 104 |
| China | 501052 | 125794 | 333117 | 618 | 41523 |

## 会触发 DNS 解析的手写内联规则

按原样保留（未加 no-resolve）：
- `GEOIP,CN: DIRECT`
