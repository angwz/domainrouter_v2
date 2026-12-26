# 规则更新说明

- 生成时间（UTC）：2026-12-26T10:26:14+00:00
- generation：`f42dbafb88d346ba`
- 结果：有变化，已更新发布文件

## 宽泛规则

本次过滤上游规则 0 条，新发布的宽泛规则 0 条。完整清单见 [broad-rules.md](broad-rules.md)。

## 来源

共 211 个：正常 210 个，失败 1 个（使用旧副本）。

| 来源 | 连续失败 | 原因 |
| --- | --- | --- |
| https://raw.githubusercontent.com/MetaCubeX/meta-rules-dat/meta/geo/geosite/adobe.yaml | 2 次 | 条目数从 260 骤降到 129，疑似上游异常 |

## 规则变化

| 文件 | 条目 | 新增 | 删除 |
| --- | --- | --- | --- |
| `clash-domain/AI.yaml` | 1132 → 1135 | 9 | 6 |
| `clash-domain/America.yaml` | 1730 → 1732 | 2 | 0 |
| `clash-domain/China.yaml` | 113120 → 113125 | 7 | 2 |
| `clash-domain/Google.yaml` | 883 → 884 | 1 | 0 |
| `clash-domain/OneDrive.yaml` | 520 → 522 | 5 | 3 |
| `clash-domain/Proxy.yaml` | 30031 → 30037 | 6 | 0 |

<details>
<summary><code>clash-domain/AI.yaml</code></summary>

新增（9）：

```text
+.ai.dev
+.ai.google.dev
aicode.googleapis.com
aida.googleapis.com
aisandbox-pa.googleapis.com
alkalimakersuiteapplets.pa.clients.google.com
alkalimakersuiteapplets.pa.clients6.google.com
labstailwind.pa.googleapis.com
robinfrontend-pa.googleapis.com
```

删除（6）：

```text
+.aicode.googleapis.com
+.aida.googleapis.com
+.aisandbox-pa.googleapis.com
+.labstailwind.pa.googleapis.com
+.robinfrontend-pa.googleapis.com
ai.google.dev
```

</details>

<details>
<summary><code>clash-domain/America.yaml</code></summary>

新增（2）：

```text
+.vercel-analytics.com
+.vercel.link
```

</details>

<details>
<summary><code>clash-domain/China.yaml</code></summary>

新增（7）：

```text
+.950k835945.cc
+.haobird.site
+.tehd2r.com
+.yinxhu.com
+.yiqiaigc.com
+.zengjt.com
+.zjxingyun.xin
```

删除（2）：

```text
+.a6api.vip
+.leux.net
```

</details>

<details>
<summary><code>clash-domain/Google.yaml</code></summary>

新增（1）：

```text
+.ai.dev
```

</details>

<details>
<summary><code>clash-domain/OneDrive.yaml</code></summary>

新增（5）：

```text
+.tr.abir.ga
+.tracker.kagami.blog
+.tracker.nekomi.cn
+.www.2600.com
tracker.flatuslifir.is
```

删除（3）：

```text
+.tracker.flatuslifir.is
tr.abir.ga
tracker.nekomi.cn
```

</details>

<details>
<summary><code>clash-domain/Proxy.yaml</code></summary>

新增（6）：

```text
+.binancefuture.com
+.delta-dubbing.online
+.reddituploads.com
+.vercel-analytics.com
+.vercel.link
+.welib.gl
```

</details>

## 优化统计

| 规则组 | 输入 | 输出 | 重复 | 被覆盖 | 合并 |
| --- | --- | --- | --- | --- | --- |
| Direct | 3896 | 2674 | 357 | 22 | 859 |
| NS | 9 | 8 | 1 | 0 | 0 |
| AI | 3081 | 1314 | 1708 | 29 | 47 |
| TikTok | 75 | 61 | 12 | 2 | 0 |
| Bilibili | 1527 | 1177 | 310 | 36 | 8 |
| Tencent | 3376 | 2650 | 558 | 167 | 0 |
| Netflix | 1303 | 1158 | 24 | 0 | 122 |
| YouTube | 368 | 190 | 176 | 2 | 0 |
| Google | 8368 | 7593 | 612 | 103 | 85 |
| Telegram | 103 | 62 | 32 | 0 | 9 |
| Japan | 537 | 308 | 195 | 33 | 0 |
| HK | 4610 | 3779 | 541 | 38 | 286 |
| Apple | 3468 | 1591 | 1426 | 292 | 2 |
| Singapore | 565 | 398 | 167 | 0 | 0 |
| America | 2547 | 1736 | 631 | 174 | 8 |
| ChinaMedia | 10226 | 7452 | 2247 | 447 | 117 |
| OneDrive | 916 | 534 | 240 | 47 | 154 |
| Microsoft | 1466 | 768 | 616 | 75 | 14 |
| Media | 13902 | 12601 | 1004 | 260 | 55 |
| Proxy | 69199 | 30195 | 32771 | 6130 | 104 |
| China | 501052 | 125794 | 333117 | 618 | 41523 |

## 会触发 DNS 解析的手写内联规则

按原样保留（未加 no-resolve）：
- `GEOIP,CN: DIRECT`
