# 规则更新说明

- 生成时间（UTC）：2026-12-20T12:50:53+00:00
- generation：`266ba59b2b7a0c55`
- 结果：有变化，已更新发布文件

## 宽泛规则

本次过滤上游规则 0 条，新发布的宽泛规则 0 条。完整清单见 [broad-rules.md](broad-rules.md)。

## 来源

共 211 个：正常 211 个，失败 0 个（使用旧副本）。

## 规则变化

| 文件 | 条目 | 新增 | 删除 |
| --- | --- | --- | --- |
| `clash-domain/AI.yaml` | 1123 → 1131 | 8 | 0 |
| `clash-domain/America.yaml` | 1698 → 1731 | 33 | 0 |
| `clash-domain/Proxy.yaml` | 29990 → 30003 | 13 | 0 |
| `clash-ipcidr/Direct-ipcidr.yaml` | 536 → 539 | 3 | 0 |

<details>
<summary><code>clash-domain/AI.yaml</code></summary>

新增（8）：

```text
+.bolt.new
+.lovable.app
+.lovable.dev
+.lovableproject.com
+.suno.ai
+.suno.com
+.v0.app
+.v0.dev
```

</details>

<details>
<summary><code>clash-domain/America.yaml</code></summary>

新增（33）：

```text
+.ai-sdk.dev
+.err.sh
+.hyper.is
+.nextjs.org
+.now.sh
+.shadcn.com
+.skills.sh
+.static.fun
+.title.sh
+.turborepo.dev
+.turborepo.org
+.v0.app
+.v0.com
+.vercel-dns.com
+.vercel-insights.com
+.vercel-status.com
+.vercel-storage.com
+.vercel.app
+.vercel.blog
+.vercel.com
+.vercel.dev
+.vercel.events
+.vercel.live
+.vercel.pub
+.vercel.sh
+.vercel.store
+.zeit-world.co.uk
+.zeit-world.com
+.zeit-world.net
+.zeit-world.org
+.zeit.co
+.zeit.sh
+.zeitworld.com
```

</details>

<details>
<summary><code>clash-domain/Proxy.yaml</code></summary>

新增（13）：

```text
+.bolt.new
+.goq.co.jp
+.goqsystem.com
+.lovable.app
+.lovable.dev
+.lovableproject.com
+.shadcn.com
+.turborepo.dev
+.v0.app
+.v0.com
+.v0.dev
+.vercel-insights.com
+.vercel-storage.com
```

</details>

<details>
<summary><code>clash-ipcidr/Direct-ipcidr.yaml</code></summary>

新增（3）：

```text
149.202.79.0/24
189.24.108.0/24
2001:41d0:1004:374::/64
```

</details>

## 优化统计

| 规则组 | 输入 | 输出 | 重复 | 被覆盖 | 合并 |
| --- | --- | --- | --- | --- | --- |
| Direct | 3785 | 2574 | 346 | 22 | 859 |
| NS | 9 | 8 | 1 | 0 | 0 |
| AI | 3070 | 1310 | 1700 | 30 | 47 |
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
| America | 2551 | 1735 | 631 | 179 | 8 |
| ChinaMedia | 10012 | 7279 | 2227 | 426 | 117 |
| OneDrive | 911 | 514 | 359 | 35 | 6 |
| Microsoft | 1511 | 770 | 611 | 123 | 14 |
| Media | 13904 | 12601 | 1004 | 262 | 55 |
| Proxy | 69089 | 30161 | 32787 | 6038 | 104 |
| China | 502623 | 123419 | 337589 | 72 | 41544 |

## 会触发 DNS 解析的手写内联规则

按原样保留（未加 no-resolve）：
- `GEOIP,CN: DIRECT`
