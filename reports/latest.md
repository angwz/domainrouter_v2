# 规则更新说明

- 生成时间（UTC）：2027-01-02T02:23:50+00:00
- generation：`498c5f6c019090b5`
- 结果：有变化，已更新发布文件

## ⚠️ 可能已失效的来源

以下来源已连续失败 7 天以上，仍在使用上次成功的内容。如果不再需要，请从 my.wei 中删除。

- https://raw.githubusercontent.com/MetaCubeX/meta-rules-dat/meta/geo/geosite/adobe.yaml（失败 8 天：条目数从 260 骤降到 129，疑似上游异常）

## 宽泛规则

本次过滤上游规则 0 条，新发布的宽泛规则 0 条。完整清单见 [broad-rules.md](broad-rules.md)。

## 来源

共 217 个：正常 216 个，失败 1 个（使用旧副本）。

| 来源 | 连续失败 | 原因 |
| --- | --- | --- |
| https://raw.githubusercontent.com/MetaCubeX/meta-rules-dat/meta/geo/geosite/adobe.yaml | 15 次 | 条目数从 260 骤降到 129，疑似上游异常 |

## 规则变化

| 文件 | 条目 | 新增 | 删除 |
| --- | --- | --- | --- |
| `clash-domain/China.yaml` | 113140 → 113187 | 47 | 0 |
| `clash-domain/ChinaMedia.yaml` | 5713 → 5741 | 32 | 4 |
| `clash-domain/Direct.yaml` | 2180 → 2192 | 12 | 0 |
| `clash-domain/OneDrive.yaml` | 524 → 525 | 3 | 2 |
| `clash-domain/Tencent.yaml` | 2599 → 2600 | 1 | 0 |

<details>
<summary><code>clash-domain/China.yaml</code></summary>

新增（47）：

```text
+.5dinc.com
+.advantagex.co
+.agentos-worker.net
+.attrifytech.com
+.bidmatrixdsp.com
+.bigdataxy.com
+.catarc.tech
+.chiffonmai.cloud
+.compass-fit.jp
+.dwz0.cc
+.eodeliver.com
+.ezijing.com
+.hainanyuanyu.com
+.healthlinkiot.com
+.heytapvideomode.com
+.huazan.com
+.iflypix.com
+.kantai8.com
+.kdfpy.com
+.kingdeect.com
+.kingdeepay.com
+.leisudata.com
+.microad.jp
+.microad.net
+.mingluji.com
+.miniscloud.com
+.moyincloud.com
+.nassch.com
+.nihaocdn.com
+.packyapi.com
+.qingyxr.com
+.roai.cloud
+.rtnsvc.com
+.shangou.com
+.spsspro.com
+.tec-do.com
+.tianheshiye.com
+.wkfm.net
+.xfb365.com
+.xianyu.com
+.xiaopeng.link
+.xunfeihealthcare.com
+.yonsuite.com
+.yundeeiot.com
+.yunmu.plus
+.yxtv.online
+.zmoyun.com
```

</details>

<details>
<summary><code>clash-domain/ChinaMedia.yaml</code></summary>

新增（32）：

```text
+.caiwennews.com
+.cb.com.cn
+.cbjai.com.cn
+.cbndata.com
+.cbnet.com.cn
+.cbnweek.com
+.cnfin.com
+.cnii.com.cn
+.cnledw.com
+.dramx.com
+.dtcj.com
+.hstong.com
+.hyhudong.com
+.jhnews.com.cn
+.jinhua.com.cn
+.lmtw.com
+.manjuu.com
+.mengya.com
+.mipay.net
+.mixiaojin.com
+.mt.cn
+.nfncb.cn
+.nfnews.com
+.nfzmy.com
+.qiandai.com
+.rmlt.com.cn
+.sumg.com.cn
+.trendforce.cn
+.weiyangx.com
+.whb.cn
+.xiaomiauto.com
+.yemacaijing.com
```

删除（4）：

```text
live.plus.jinhua.com.cn
live2.plus.jinhua.com.cn
stream.jinhua.com.cn
stream2.jinhua.com.cn
```

</details>

<details>
<summary><code>clash-domain/Direct.yaml</code></summary>

新增（12）：

```text
+.abchina.com.cn
+.aibank.com
+.citicaibank.cn
+.crbank.com.cn
+.hsbank.com.cn
+.jsbchina.cn
+.nbcb.com.cn
+.oafimg.cn
+.openatom.cn
+.openeuler.org
+.openloongarch.cn
+.suzhoubank.com
```

</details>

<details>
<summary><code>clash-domain/OneDrive.yaml</code></summary>

新增（3）：

```text
+.tracker.enitin.xyz
+.tracker.swarm.vrma.dev
tracker.iperson.xyz
```

删除（2）：

```text
+.tr.btube3.com
+.tracker.iperson.xyz
```

</details>

<details>
<summary><code>clash-domain/Tencent.yaml</code></summary>

新增（1）：

```text
+.tencentmeeting.cn
```

</details>

## 优化统计

| 规则组 | 输入 | 输出 | 重复 | 被覆盖 | 合并 |
| --- | --- | --- | --- | --- | --- |
| Direct | 4008 | 2780 | 363 | 22 | 859 |
| NS | 9 | 8 | 1 | 0 | 0 |
| AI | 3100 | 1324 | 1715 | 31 | 47 |
| TikTok | 79 | 61 | 12 | 6 | 0 |
| Bilibili | 1534 | 1180 | 310 | 40 | 8 |
| Tencent | 3384 | 2653 | 563 | 167 | 0 |
| Netflix | 146 | 146 | 0 | 0 | 0 |
| YouTube | 383 | 205 | 171 | 2 | 10 |
| Google | 8420 | 7645 | 612 | 103 | 85 |
| Telegram | 104 | 62 | 33 | 0 | 9 |
| Japan | 537 | 308 | 195 | 33 | 0 |
| HK | 1668 | 1100 | 498 | 36 | 68 |
| Apple | 3469 | 1591 | 1426 | 293 | 2 |
| Singapore | 566 | 399 | 167 | 0 | 0 |
| America | 2940 | 2087 | 668 | 179 | 8 |
| ChinaMedia | 10269 | 7486 | 2250 | 453 | 117 |
| OneDrive | 914 | 537 | 240 | 45 | 148 |
| Microsoft | 1467 | 770 | 617 | 73 | 14 |
| Media | 13903 | 12602 | 1004 | 260 | 55 |
| Proxy | 69271 | 30261 | 32771 | 6136 | 104 |
| China | 501117 | 125856 | 333117 | 618 | 41526 |

## 会触发 DNS 解析的手写内联规则

按原样保留（未加 no-resolve）：
- `GEOIP,CN: DIRECT`
