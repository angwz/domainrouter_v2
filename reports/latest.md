# 规则更新说明

- 生成时间（UTC）：2026-12-27T10:59:52+00:00
- generation：`6227e3ae1e4f14fa`
- 结果：有变化，已更新发布文件

## 宽泛规则

本次过滤上游规则 0 条，新发布的宽泛规则 0 条。完整清单见 [broad-rules.md](broad-rules.md)。

## 来源

共 217 个：正常 216 个，失败 1 个（使用旧副本）。

| 来源 | 连续失败 | 原因 |
| --- | --- | --- |
| https://raw.githubusercontent.com/MetaCubeX/meta-rules-dat/meta/geo/geosite/adobe.yaml | 8 次 | 条目数从 260 骤降到 129，疑似上游异常 |

## 规则变化

| 文件 | 条目 | 新增 | 删除 |
| --- | --- | --- | --- |
| `clash-domain/AI.yaml` | 1135 → 1142 | 7 | 0 |
| `clash-domain/America.yaml` | 1732 → 2099 | 367 | 0 |
| `clash-domain/HK.yaml` | 1045 → 1046 | 1 | 0 |
| `clash-domain/OneDrive.yaml` | 522 → 521 | 2 | 3 |
| `clash-domain/Proxy.yaml` | 30037 → 30073 | 36 | 0 |

<details>
<summary><code>clash-domain/AI.yaml</code></summary>

新增（7）：

```text
+.cloud.google.com
cloudbilling.googleapis.com
cloudconsole-pa.clients6.google.com
cloudresourcemanager.googleapis.com
compute.googleapis.com
iam.googleapis.com
serviceusage.googleapis.com
```

</details>

<details>
<summary><code>clash-domain/America.yaml</code></summary>

新增（367）：

```text
+.21centuryaccess.com
+.4ebaytraders.com
+.about.co.kr
+.achievementanalytics.com
+.adcommerce.cn
+.adcommerce.tv
+.appforebay.cn
+.appsonebay.net
+.asebay.com
+.auction.co.kr
+.automobile.fr
+.baazee.com
+.bidbay.com
+.bidorbuyindia.com
+.billpoint.com
+.billpoint.info
+.billpoint.tv
+.billpointnewzealand.com
+.blogebay.com
+.bookclubcorner.com
+.builtfromebay.com
+.buyitnow.com
+.buyitnow.net
+.buyitnow.org
+.buyitnow.tv
+.buyitnowshop.net
+.cafr.ca
+.carebay.com
+.cargigileads.com
+.cdn-terapeak.com
+.cebay.com
+.collective99.com
+.commerceos.com
+.connectcommerce.cn
+.connectcommerce.com.cn
+.connectcommerce.hk
+.connectcommerce.info
+.connectcommerce.tv
+.connectedcommerce.cn
+.connectedcommerce.com
+.connectedcommerce.tv
+.crececonebay.com
+.creditcardsbay.com
+.cyber-bay.cn
+.cyber-bay.com.cn
+.cyber-bay.info
+.cyber-bay.org
+.dba.dk
+.dealbay.com
+.dealtime.com
+.didce.com
+.douya.org
+.dreamtoplay.com
+.e-bay.com
+.e-bay.it
+.e-bay.net
+.eachpay.com
+.eachpay.net
+.ebahy.com
+.ebay-authenticate.net
+.ebay-confirm.com
+.ebay-course.com
+.ebay-cz.com
+.ebay-delivery.com
+.ebay-discoveries.com
+.ebay-fashion.com
+.ebay-inc.com
+.ebay-inc.net
+.ebay-inc.org
+.ebay-online.com
+.ebay-sales.com
+.ebay-stories.com
+.ebay-us.com
+.ebay-vacation.com
+.ebay.at
+.ebay.be
+.ebay.ca
+.ebay.ch
+.ebay.cn
+.ebay.co.krhe
+.ebay.co.nz
+.ebay.co.uk
+.ebay.co.ve
+.ebay.co.za
+.ebay.com
+.ebay.com.ar
+.ebay.com.au
+.ebay.com.cn
+.ebay.com.ec
+.ebay.com.hk
+.ebay.com.mt
+.ebay.com.my
+.ebay.com.ph
+.ebay.com.sg
+.ebay.de
+.ebay.es
+.ebay.fr
+.ebay.ie
+.ebay.in
+.ebay.it
+.ebay.jp
+.ebay.lt
+.ebay.mn
+.ebay.net.cn
+.ebay.nl
+.ebay.org
+.ebay.org.cn
+.ebay.ph
+.ebay.pk
+.ebay.pl
+.ebay.sg
+.ebay.vn
+.ebay.yn.cn
+.ebay.zj.cn
+.ebay25.com
+.ebay68.com
+.ebaya.com
+.ebayads.com
+.ebayads.net
+.ebayadvertising.cn
+.ebayadvertising.com
+.ebayanunsios.net
+.ebayauction.com
+.ebayaustralia.com
+.ebayauthenticate.com.cn
+.ebaybags.com
+.ebaybank.com
+.ebaybenefits.com
+.ebayboutique.com
+.ebayca.com
+.ebayca.org
+.ebaycafe.com
+.ebaycar.com
+.ebaycareers.com
+.ebaycbt.co.kr
+.ebaycdn.net
+.ebaychina.net
+.ebayclassifieds.cn
+.ebayclassifieds.com
+.ebayclassifieds.com.cn
+.ebayclassifieds.info
+.ebayclassifieds.org
+.ebayclassifieds.tv
+.ebayclassifiedsgroup.com
+.ebayclassifiedsgroup.info
+.ebayclassifiedsgroup.org
+.ebayclassifies.com
+.ebayclub.com
+.ebaycoins.com
+.ebaycom.com
+.ebaycommercenetwork.com
+.ebaycourse.com
+.ebayd.com
+.ebayde.com
+.ebaydesc.cn
+.ebaydesc.com.cn
+.ebaydlassifieds.com
+.ebaydns.cn
+.ebaydts.com
+.ebayedu.com
+.ebayeletro.com
+.ebayenterprise.cn
+.ebayenterprise.com
+.ebayenterprise.com.cn
+.ebayenterprise.info
+.ebayenterprise.net
+.ebayenterprise.tv
+.ebayetc.com
+.ebayexpress.sg
+.ebayfashion.com
+.ebayfashion.net
+.ebayforcharity.org
+.ebayforeclosure.org
+.ebayfrance.com
+.ebayglobalshipping.com
+.ebaygroup.com
+.ebayhabit.com
+.ebayheels.com
+.ebayhots.com
+.ebayimg.com
+.ebayinc.com
+.ebayinc.net
+.ebayinc.org
+.ebayincconnectedcommerce.net
+.ebayinkblog.com
+.ebayinternetsalestax.com
+.ebayit.com
+.ebayjewelry.com
+.ebayjob.com
+.ebaykorea.com
+.ebayla.org
+.ebaylisting.com
+.ebaylocal.net
+.ebaylocationsdevacances.com
+.ebaymag.com
+.ebaymainstreet.com
+.ebaymall.com
+.ebaymarketplace.net
+.ebaymotors.ca
+.ebaymotors.cn
```
……其余 167 条见 changes.json

</details>

<details>
<summary><code>clash-domain/HK.yaml</code></summary>

新增（1）：

```text
+.assrt.net
```

</details>

<details>
<summary><code>clash-domain/OneDrive.yaml</code></summary>

新增（2）：

```text
+.tracker.cyberia.is
tr.abir.ga
```

删除（3）：

```text
+.edgev.duckdns.org
+.tr.abir.ga
+.www.2600.com
```

</details>

<details>
<summary><code>clash-domain/Proxy.yaml</code></summary>

新增（36）：

```text
+.anntw.com
+.asiatimes.com
+.bunshun.jp
+.cdns.com.tw
+.chiangraitimes.com
+.chibanippo.co.jp
+.chugoku-np.co.jp
+.cnews.com.tw
+.diamond.jp
+.globalnewstv.com.tw
+.gunosy.com
+.hokkaido-np.co.jp
+.i-meihua.com
+.j-cast.com
+.jbpress.ismedia.jp
+.kanaloco.jp
+.kobe-np.co.jp
+.kyoto-np.co.jp
+.news.livedoor.com
+.news.ntv.co.jp
+.newsdig.tbs.co.jp
+.newspicks.com
+.nifty.com
+.nishinippon.co.jp
+.okinawatimes.co.jp
+.pinview.com.tw
+.president.jp
+.slownews.com
+.smartnews.com
+.taiwantimes.com.tw
+.taronews.tw
+.thaiexaminer.com
+.thaipbsworld.com
+.thaipublica.org
+.tokyo-np.co.jp
+.txbiz.tv-tokyo.co.jp
```

</details>

## 优化统计

| 规则组 | 输入 | 输出 | 重复 | 被覆盖 | 合并 |
| --- | --- | --- | --- | --- | --- |
| Direct | 3983 | 2761 | 357 | 22 | 859 |
| NS | 9 | 8 | 1 | 0 | 0 |
| AI | 3088 | 1321 | 1708 | 29 | 47 |
| TikTok | 75 | 61 | 12 | 2 | 0 |
| Bilibili | 1527 | 1177 | 310 | 36 | 8 |
| Tencent | 3376 | 2650 | 558 | 167 | 0 |
| Netflix | 146 | 146 | 0 | 0 | 0 |
| YouTube | 368 | 190 | 176 | 2 | 0 |
| Google | 8368 | 7593 | 612 | 103 | 85 |
| Telegram | 103 | 62 | 32 | 0 | 9 |
| Japan | 537 | 308 | 195 | 33 | 0 |
| HK | 1687 | 1117 | 498 | 38 | 68 |
| Apple | 3468 | 1591 | 1426 | 292 | 2 |
| Singapore | 565 | 398 | 167 | 0 | 0 |
| America | 2954 | 2103 | 668 | 177 | 8 |
| ChinaMedia | 10226 | 7452 | 2247 | 447 | 117 |
| OneDrive | 914 | 533 | 240 | 47 | 152 |
| Microsoft | 1466 | 768 | 616 | 75 | 14 |
| Media | 13902 | 12601 | 1004 | 260 | 55 |
| Proxy | 69235 | 30231 | 32771 | 6130 | 104 |
| China | 501052 | 125794 | 333117 | 618 | 41523 |

## 会触发 DNS 解析的手写内联规则

按原样保留（未加 no-resolve）：
- `GEOIP,CN: DIRECT`
