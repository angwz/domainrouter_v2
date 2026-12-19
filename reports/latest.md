# 规则更新说明

- 生成时间（UTC）：2026-12-19T01:00:02+00:00
- generation：`14fe0da67cad72bd`
- 结果：有变化，已更新发布文件

## 宽泛规则

本次过滤上游规则 0 条，新发布的宽泛规则 0 条。完整清单见 [broad-rules.md](broad-rules.md)。

## 来源

共 211 个：正常 211 个，失败 0 个（使用旧副本）。

## 规则变化

| 文件 | 条目 | 新增 | 删除 |
| --- | --- | --- | --- |
| `clash-domain/Proxy.yaml` | 29954 → 29989 | 37 | 2 |

<details>
<summary><code>clash-domain/Proxy.yaml</code></summary>

新增（37）：

```text
+.adfox.ru
+.admetrica.ru
+.adsadvisor.io
+.adsgram.ai
+.app-ads-services.com
+.app-analytics-services-att.com
+.apptracer.ru
+.clarity.ms
+.cxhub.ru
+.doubleclick.com
+.doubleclick.ne.jp
+.fout.jp
+.gmossp-sp.jp
+.googleads-cn.com
+.googleads.com
+.i-mobile.co.jp
+.impact-ad.jp
+.microad.co.jp
+.microad.jp
+.mobilism.org
+.msads.net
+.myadx.net
+.nelreports.net
+.samsungadhub.com
+.samsungads.com
+.serving-sys.com
+.trace-flow.ru
+.vk-analytics.ru
+.webvisor.com
+.webvisor.org
+.yads.tech
+.yandex-metrica.ru
+.yandexmetrica.com
+.yango-ads.com
browser-intake-datadoghq.com
openai.qualtrics.com
report.ap.yandex-net.ru
```

删除（2）：

```text
+.clickserver.googleads.com
scholar.google.cn
```

</details>

## 优化统计

| 规则组 | 输入 | 输出 | 重复 | 被覆盖 | 合并 |
| --- | --- | --- | --- | --- | --- |
| Direct | 3782 | 2571 | 346 | 22 | 859 |
| NS | 9 | 8 | 1 | 0 | 0 |
| AI | 3054 | 1302 | 1692 | 30 | 47 |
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
| America | 2518 | 1702 | 631 | 179 | 8 |
| ChinaMedia | 10012 | 7279 | 2227 | 426 | 117 |
| OneDrive | 911 | 514 | 359 | 35 | 6 |
| Microsoft | 1511 | 770 | 611 | 123 | 14 |
| Media | 13904 | 12601 | 1004 | 262 | 55 |
| Proxy | 69075 | 30147 | 32787 | 6038 | 104 |
| China | 502623 | 123419 | 337589 | 72 | 41544 |

## 会触发 DNS 解析的手写内联规则

按原样保留（未加 no-resolve）：
- `GEOIP,CN: DIRECT`
