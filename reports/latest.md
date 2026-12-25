# 规则更新说明

- 生成时间（UTC）：2026-12-25T02:04:22+00:00
- generation：`281c33c45f851421`
- 结果：有变化，已更新发布文件

## 宽泛规则

本次过滤上游规则 0 条，新发布的宽泛规则 6 条。完整清单见 [broad-rules.md](broad-rules.md)。

| 新发布 | 说明 | 文件 |
| --- | --- | --- |
| `+.sina` | 覆盖公共后缀 .sina 下的域名 | `clash-domain/ChinaMedia.yaml` |
| `+.weibo` | 覆盖公共后缀 .weibo 下的域名 | `clash-domain/ChinaMedia.yaml` |
| `+.xn--9krt00a` | 覆盖公共后缀 .xn--9krt00a 下的域名 | `clash-domain/ChinaMedia.yaml` |
| `+.citic` | 覆盖公共后缀 .citic 下的域名 | `clash-domain/Direct.yaml` |
| `+.icbc` | 覆盖公共后缀 .icbc 下的域名 | `clash-domain/Direct.yaml` |
| `+.xn--fiq64b` | 覆盖公共后缀 .xn--fiq64b 下的域名 | `clash-domain/Direct.yaml` |

## 来源

共 211 个：正常 210 个，失败 1 个（使用旧副本）。

| 来源 | 连续失败 | 原因 |
| --- | --- | --- |
| https://raw.githubusercontent.com/MetaCubeX/meta-rules-dat/meta/geo/geosite/adobe.yaml | 1 次 | 条目数从 260 骤降到 129，疑似上游异常 |

## 规则变化

| 文件 | 条目 | 新增 | 删除 |
| --- | --- | --- | --- |
| `clash-domain/America.yaml` | 1731 → 1730 | 0 | 1 |
| `clash-domain/China.yaml` | 110750 → 113120 | 2378 | 8 |
| `clash-domain/ChinaMedia.yaml` | 5556 → 5707 | 151 | 0 |
| `clash-domain/Direct.yaml` | 1989 → 2082 | 93 | 0 |
| `clash-domain/Microsoft.yaml` | 763 → 761 | 0 | 2 |
| `clash-domain/OneDrive.yaml` | 502 → 520 | 95 | 77 |
| `clash-domain/Proxy.yaml` | 30034 → 30031 | 2 | 5 |
| `clash-ipcidr/AI-ipcidr.yaml` | 167 → 167 | 3 | 3 |
| `clash-ipcidr/Google-ipcidr.yaml` | 6663 → 6698 | 140 | 105 |

<details>
<summary><code>clash-domain/America.yaml</code></summary>

删除（1）：

```text
+.zed.dev
```

</details>

<details>
<summary><code>clash-domain/China.yaml</code></summary>

新增（2378）：

```text
+.000dn.com
+.002lzj.com
+.003store.com
+.021elikeme.com
+.027dir.com
+.02kdid.com
+.033.com
+.03917003.com
+.04805545.com
+.06362.com
+.0755rc.com
+.0760man.com
+.0941.org
+.09517260.com
+.0x5.me
+.1000su.com
+.100669.com
+.1008691.com
+.100te.com
+.100tone.com
+.107788.com
+.1133.cc
+.1188.com
+.11h5.com
+.12291.com
+.12322app.com
+.123cha.com
+.123hala.com
+.123lm.com
+.1254225.com
+.12zayb.com
+.1335273.com
+.1377.com
+.14590562.com
+.1503.net
+.153532.com
+.15tianqi.com
+.15tqj.com
+.165tchuang.com
+.16688.store
+.170yy.com
+.172.com
+.17227877.com
+.17gouwuba.com
+.188api.com
+.18927710.com
+.19869.com
+.198game.com
+.1haosuo.com
+.1l1.cc
+.1lan.tv
+.1look.tv
+.1mpi.com
+.1o057bolbb.com
+.1o26.com
+.1panel.dev
+.1qwe3r.com
+.1rtb.com
+.1rtb.net
+.1x3x.com
+.1yes9.com
+.1ytao.com
+.200218.com
+.2005net.net
+.20091222.com
+.202m.com
+.20wx.com
+.210189.com
+.21kk.cc
+.21kyj.com
+.21vbc.com
+.21vbluecloud.com
+.21vbluecloud.net
+.228tuchuang.com
+.22ppt.com
+.233wo.com
+.2345.cc
+.2345at.com
+.23kmm.com
+.2481e.com
+.2529.com
+.25662zubo23739.com
+.258zw.com
+.25kf.com
+.25ku.com
+.264788.xyz
+.26531313.com
+.29wjns.com
+.2google.com
+.2te.com
+.301pk.com
+.324.com
+.32414.com
+.3336637.com
+.3336639.com
+.3336653.com
+.3336657.com
+.3336670.com
+.3336672.com
+.3336673.com
+.3336691.com
+.3337706.com
+.3337723.com
+.3337729.com
+.3337735.com
+.3337736.com
+.3337738.com
+.3337739.com
+.3337751.com
+.3337765.com
+.3337780.com
+.3337781.com
+.3337783.com
+.3337785.com
+.3338808.com
+.3338863.com
+.3338877.com
+.333wan.com
+.33442805.com
+.336.com
+.3393.com
+.34619481.com
+.35kds.com
+.3600.com
+.360ads.com
+.360kaixin.com
+.360luxiang.com
+.360pethome.com
+.36500.com
+.36dm.club
+.3721zh.com
+.373979.cc
+.3798.com
+.37cs.com
+.37kx1.com
+.37rk0rihje.com
+.37see.com
+.37wan.com
+.3975.com
+.39mob.com
+.3cfood.com
+.3dwwwgame.com
+.3gmimo.com
+.3gu.com
+.3p8801.co
+.4009997658.com
+.41563901.com
+.426g.com
+.43645202.com
+.477zw3.com
+.480image.com
+.49wanwan.com
+.4h44.com
+.4kzn.cc
+.4xvr.net
+.50union.com
+.50zera.com
+.51240.com
+.518ad.com
+.519397.com
+.51ads.com
+.51google.com
+.51gpt.com
+.51jqs.com
+.51kaowang.com
+.51la.net
+.51link.com
+.51taifu.com
+.51y5.net
+.51yipei.com
+.51zmt.top
+.5251.net
+.5293.com
+.529650.xyz
+.52xiyou.com
+.5399.com
+.54684661.com
+.54kefu.net
+.55.la
+.55726zubo56686.com
+.565882.com
+.57573zubo36833.com
+.588yw.com
+.58tg.com
+.595image.com
+.5enhjla7z.com
+.5etv.com
+.5hffr1p22j.com
+.5hte21mz.com
+.5j.com
+.5pub.com
+.5wapp.com
+.60601826.com
+.60608787.com
+.6071.com
+.609999.xyz
+.61165.com
+.612.com
+.61677.com
+.644446.com
```
……其余 2178 条见 changes.json

删除（8）：

```text
+.androidgo.duapp.com
+.cm.fancyapi.com
+.ex.puata.info
+.full
+.noxagile.duapp.com
+.tongji.linezing.com
+.uat1.bfsspadserver.8le8le.com
sohucao.duapp.com
```

</details>

<details>
<summary><code>clash-domain/ChinaMedia.yaml</code></summary>

新增（151）：

```text
+.17roco.com
+.97973.com
+.aki-game.com
+.aki-game2.com
+.anticheatexpert.com
+.arknights.com
+.arknights.com.cn
+.askdiandian.com
+.battlecare.net
+.bcfmglobal.com
+.brawlstars.cn
+.codm.com
+.diandianlife.top
+.ffbuddy.com
+.gamebonfire.com
+.gameitop.com
+.gameloop.com
+.gcloudcs.com
+.gcloudcstest.com
+.gcloudcstestonly.com
+.gclouddolphin.com
+.gcloudsdk.com
+.gcloudsvcs.com
+.goto-game.com
+.goto-game.mobi
+.goto-game.net.cn
+.goto-game.org
+.gotolink.net
+.gouhuo.qq.com
+.gtgres.com
+.happyhlddz.com
+.haydaypop.cn
+.hdyxgame.com
+.hgto.cc
+.hkgcloudcs.com
+.hycdn.cn
+.hycdn.com
+.hypergryph.cn
+.hypergryph.com
+.hypergryph.com.cn
+.hypergryph.net
+.ihappystudio.cn
+.ihappystudio.com
+.krcom.cn
+.kurobbs.com
+.kurogame.com
+.kurogame.xyz
+.kurogames-ads.com
+.kurogames.com
+.labycore.cn
+.ludosuperstar.cn
+.ludoworld.net
+.mahjongai.net
+.mahjongcup.cn
+.mahjongcup.com
+.mahjongcup.net
+.metalrevolution.com
+.midasbuy.com
+.mszdld.cn
+.mszdld.com
+.mszdld.net
+.nagcloudcs.com
+.nextstudios.com
+.nextworkshop.net
+.octavedge.com
+.picself.cn
+.proximabeta.com
+.pubghelper.com
+.pubgno1.cn
+.pubgtool.com
+.qqgameapp.com
+.realcybertron.com
+.redelight.cn
+.rmwxgame.com
+.rnote.com
+.ro.com
+.roblox.cn
+.roblox.qq.com
+.robloxdev.cn
+.roco.qq.com
+.sccreator.cn
+.sccreators.cn
+.scescdn.cn
+.scid.cn
+.scsentry.cn
+.sina
+.sina.cn
+.sina.com
+.sina.com.cn
+.sina.net
+.sinaapp.com
+.sinaedge.com
+.sinaimg.cn
+.sinaimg.com
+.sinajs.cn
+.sinajs.com
+.skland.com
+.skland.net
+.skydweller.cn
+.supercellcommunity.cn
+.supercellsupport.cn
+.syxlgame.com
+.t.cn
+.tapapks.com
+.tapimg.com
+.tapimg.net
+.taptap.cn
+.taptap.com
+.taptapdada.com
+.tcfmglobal.com
+.tencent-gcloud.com
+.tencentstart.com
+.texasholdemcup.cn
+.texasholdemcup.com
+.texasholdemcup.net
+.timibase.com
+.videoself.cn
+.videoxiaoyouxi.com
+.wbimg.cn
+.wbimg.com
+.wcbygame.com
+.wcdn.cn
+.wegame.com
+.wegame.com.cn
+.wegameplus.com
+.weibo
+.weibo.cn
+.weibo.com
+.weibo.com.cn
+.weibocdn.com
+.weibopay.com
+.werepository.com.cn
+.wutheringwaves.cn
+.xd.cn
+.xd.com
+.xdcdn.net
+.xhaiwai.com
+.xhscdn.com
+.xhscdn.net
+.xhslink.com
+.xhsrcdn.com
+.xiaohongshu.com
+.xindong.com
+.xn--9krt00a
+.xn--owtw8cc49ajfl.cn
+.yxdmgame.com
+.yximg.cn
+.yxwsgame.com
+.yzyxgame.com
+.zcjbgame.com
+.zhuoyuegame.com
```

</details>

<details>
<summary><code>clash-domain/Direct.yaml</code></summary>

新增（93）：

```text
+.51changxie.com
+.51jianxie.cn
+.8008205555.cn
+.8008205555.com
+.91changxie.com
+.95588.com
+.95588.com.cn
+.bank-of-china.com
+.bankofchina.com
+.boc.cn
+.bocamchina.com
+.bocaviation.com
+.boccfc.cc
+.boccfc.cn
+.bocfullertonbank.com
+.bocgi.com
+.bocgins.com
+.bocichina.cn
+.bocichina.com
+.bocichina.com.cn
+.bocifunds.cn
+.bocifunds.com
+.bocifunds.com.cn
+.bocigroup.com
+.bocim.com
+.bocservices.com.cn
+.ccb-life.com.cn
+.ccb.cn
+.ccb.com
+.ccb.com.cn
+.ccbcos.com
+.ccbfund.cn
+.ccbfund.com
+.ccbfund.com.cn
+.ccbfutures.cn
+.ccbfutures.com
+.ccbleasing.com
+.ccblife-test.com.cn
+.ccbtrust.com.cn
+.ccbxt.com
+.cfc108.com
+.changxie.com
+.chinaamc.com
+.chinauos.com
+.cignacmb-ipmi.com
+.cignacmb.com
+.cignacmbamc.com
+.citic
+.citic-prudential.com.cn
+.citicbank.com
+.citiccapital.com
+.citiciam.com
+.citicifh.com
+.citicprufunds.com.cn
+.citicsf.com
+.clsa.com
+.cmb-leasing.com
+.cmbchina.biz
+.cmbchina.cn
+.cmbchina.com
+.cmbimg.cn
+.cmbimg.com
+.cmbt.cn
+.cmbuat.com
+.cmburl.cn
+.cmf.biz
+.cmf.ltd
+.cmfchina.com
+.cmfunds.cn
+.csc108.com
+.dccnet.com.cn
+.deepin.cn
+.deepin.com
+.deepin.org.cn
+.ecitic.com
+.icbc
+.icbc.com.cn
+.icbccs.com.cn
+.icbccstz.com.cn
+.icbcina.com
+.icbcmanila.com.cn
+.icbcstandard.com
+.icbcstandardbank.com
+.icbcstandardresources.com
+.icbcstandardsecurities.com
+.joying.com
+.linglong.space
+.linyaps.org.cn
+.sndu.cn
+.test-cignacmb.com
+.uniontech.cn
+.uniontech.com
+.xn--fiq64b
```

</details>

<details>
<summary><code>clash-domain/Microsoft.yaml</code></summary>

删除（2）：

```text
+.onedrive
+.onedriveupdater
```

</details>

<details>
<summary><code>clash-domain/OneDrive.yaml</code></summary>

新增（95）：

```text
+.1337.abcvg.info
+.1drv.ms
+.admin.52ywp.com
+.bittorrent-tracker.e-n-c-r-y-p-t.net
+.bt1.archive.org
+.bt2.archive.org
+.discover.curiousfacts.blog
+.edgev.duckdns.org
+.evan.im
+.exodus.desync.com
+.kolankoalastree.newtrackon.co.nz
+.mail.segso.net
+.martin-gebhardt.eu
+.ns575949.ip-51-222-82.net
+.nyaa.tracker.wf
+.onedrive.co
+.onedrive.co.uk
+.onedrive.eu
+.onedrive.net
+.onedrive.org
+.open.ftorrent.com
+.open.stealth.si
+.open.tracker.cl
+.open.tracker.ink
+.opentor.org
+.p4p.arenabg.com
+.retracker.hotplug.ru
+.retracker01-msk-virt.corbina.net
+.seedpeer.net
+.stairs.lat
+.static.nyap2p.com
+.su-data.com
+.t.overflow.biz
+.t1.hloli.org
+.t1.torrentstream.org
+.torrent.tracker.durukanbal.com
+.torrentsmd.com
+.tr.abiir.top
+.tr.nyacat.pw
+.tr3.ysagin.top
+.tr4ck3r.duckdns.org
+.track3r.site
+.tracker.23794.top
+.tracker.7471.top
+.tracker.aburaya.live
+.tracker.bittor.pw
+.tracker.bluefrog.pw
+.tracker.bunk.im
+.tracker.cn.nyaa.net
+.tracker.corpscorp.online
+.tracker.dhitechnical.com
+.tracker.ducks.party
+.tracker.edkj.club
+.tracker.evergarden.uk
+.tracker.fastpeer.top
+.tracker.filemail.com
+.tracker.flatuslifir.is
+.tracker.fnix.net
+.tracker.foreverpirates.co
+.tracker.gcrenwp.top
+.tracker.gmi.gd
+.tracker.ilibr.org
+.tracker.internetwarriors.net
+.tracker.ixuexi.click
+.tracker.jdx3.org
+.tracker.kuroy.me
+.tracker.nyaa.vc
+.tracker.openface.co
+.tracker.opentrackr.com
+.tracker.openwebtorrent.com
+.tracker.playground.ru
+.tracker.pmman.tech
+.tracker.qingwapt.org
+.tracker.qu.ax
+.tracker.renfei.net
+.tracker.skynetcloud.site
+.tracker.skyts.net
+.tracker.startwork.cv
+.tracker.t-rb.org
+.tracker.theoks.net
+.tracker.torrents.observer
+.tracker.transfur.org
+.tracker.tryhackx.org
+.tracker.vectahosting.eu
+.tracker.wildkat.net
+.tracker.willy.pro
+.tracker.yume-hatsuyuki.moe
+.tracker1.520.jp
+.www.wareztorrent.com
dht.ftorrent.com
dht.libtorrent.org
dht.transmissionbt.com
dht.wifi.pps.univ-paris-diderot.fr
router.bt.ouinet.work
router.utorrent.com
```

删除（77）：

```text
+.onedrive
+.onedriveupdater
+.sharepoint.cn
1337.abcvg.info
admin.52ywp.com
bittorrent-tracker.e-n-c-r-y-p-t.net
bt1.archive.org
bt2.archive.org
evan.im
exodus.desync.com
kolankoalastree.newtrackon.co.nz
mail.segso.net
martin-gebhardt.eu
ns575949.ip-51-222-82.net
nyaa.tracker.wf
open.ftorrent.com
open.stealth.si
open.tracker.cl
open.tracker.ink
opentor.org
p4p.arenabg.com
retracker.hotplug.ru
retracker01-msk-virt.corbina.net
seedpeer.net
su-data.com
t.overflow.biz
t1.hloli.org
torrent.tracker.durukanbal.com
torrentsmd.com
tr.abiir.top
tr.nyacat.pw
tr3.ysagin.top
tr4ck3r.duckdns.org
track3r.site
tracker.23794.top
tracker.7471.top
tracker.aburaya.live
tracker.bittor.pw
tracker.bluefrog.pw
tracker.bunk.im
tracker.cn.nyaa.net
tracker.corpscorp.online
tracker.dhitechnical.com
tracker.ducks.party
tracker.edkj.club
tracker.evergarden.uk
tracker.filemail.com
tracker.flatuslifir.is
tracker.fnix.net
tracker.foreverpirates.co
tracker.gcrenwp.top
tracker.gmi.gd
tracker.ilibr.org
tracker.internetwarriors.net
tracker.ixuexi.click
tracker.kuroy.me
tracker.nyaa.vc
tracker.opentrackr.com
tracker.openwebtorrent.com
tracker.playground.ru
tracker.pmman.tech
tracker.qingwapt.org
tracker.qu.ax
tracker.renfei.net
tracker.skynetcloud.site
tracker.skyts.net
tracker.startwork.cv
tracker.su-data.com
tracker.t-rb.org
tracker.theoks.net
tracker.torrents.observer
tracker.transfur.org
tracker.tryhackx.org
tracker.wildkat.net
tracker.yume-hatsuyuki.moe
tracker1.520.jp
www.wareztorrent.com
```

</details>

<details>
<summary><code>clash-domain/Proxy.yaml</code></summary>

新增（2）：

```text
+.speedtest.hk.chinamobile.com
+.speedtestbb.hk.chinamobile.com
```

删除（5）：

```text
+.265.com
+.apps5.oingo.com
+.gvt2-cn.com
+.hk.chinamobile.com
+.qiao-cn.com
```

</details>

<details>
<summary><code>clash-ipcidr/AI-ipcidr.yaml</code></summary>

新增（3）：

```text
2a03:2887:ff05::/48
2a03:2887:ff06::/47
2a03:2887:ff40::/46
```

删除（3）：

```text
2a03:2887:ff04::/46
2a03:2887:ff41::/48
2a03:2887:ff42::/47
```

</details>

<details>
<summary><code>clash-ipcidr/Google-ipcidr.yaml</code></summary>

新增（140）：

```text
136.60.104.0/27
136.60.104.128/25
136.60.104.32/32
136.60.104.34/31
136.60.104.36/30
136.60.104.40/29
136.60.104.48/28
136.60.104.64/26
136.60.105.0/24
136.60.106.0/23
136.60.108.0/22
140.232.159.0/24
140.232.66.0/23
155.55.196.0/22
193.235.78.0/24
2604:ca00:f016::/48
2605:a601:1000::/42
2605:a601:1040::/43
2605:a601:1060::/46
2605:a601:1064:8000::/50
2605:a601:1064::/49
2605:a601:1064:c000::/51
2605:a601:1064:e000::/54
2605:a601:1064:e400::/56
2605:a601:1064:e501::/64
2605:a601:1064:e502::/63
2605:a601:1064:e504::/62
2605:a601:1064:e508::/61
2605:a601:1064:e510::/60
2605:a601:1064:e520::/59
2605:a601:1064:e540::/58
2605:a601:1064:e580::/57
2605:a601:1064:e600::/55
2605:a601:1064:e800::/53
2605:a601:1064:f000::/52
2605:a601:1065::/48
2605:a601:1066::/47
2605:a601:1068::/45
2605:a601:1070::/44
2605:a601:1080::/41
2605:a601:1100::/40
2605:a601:8010::/48
2605:a601:8011:4000::/53
2605:a601:8011:4800::/54
2605:a601:8011:4c00::/55
2605:a601:8011:4e01::/64
2605:a601:8011:4e02::/63
2605:a601:8011:4e04::/62
2605:a601:8011:4e08::/61
2605:a601:8011:4e10::/60
2605:a601:8011:4e20::/59
2605:a601:8011:4e40::/58
2605:a601:8011:4e80::/57
2605:a601:8011:4f00::/56
2605:a601:8011:5000::/52
2605:a601:8011:6000::/51
2605:a601:8011:8000::/49
2605:a601:8011::/50
2605:a601:8012::/47
2605:a601:8014::/46
2605:a601:806c::/47
2605:a601:8100::/42
2605:a601:8140::/43
2605:a601:8160:8000::/56
2605:a601:8160:8101::/64
2605:a601:8160:8102::/63
2605:a601:8160:8104::/62
2605:a601:8160:8108::/61
2605:a601:8160:8110::/60
2605:a601:8160:8120::/59
2605:a601:8160:8140::/58
2605:a601:8160:8180::/57
2605:a601:8160:8200::/55
2605:a601:8160:8400::/54
2605:a601:8160:8800::/53
2605:a601:8160:9000::/52
2605:a601:8160::/49
2605:a601:8160:a000::/51
2605:a601:8160:c000::/50
2605:a601:8161::/48
2605:a601:8162::/47
2605:a601:8164::/46
2605:a601:8168::/45
2605:a601:8170::/44
2605:a601:9a34:4000::/53
2605:a601:9a34:4800::/55
2605:a601:9a34:4a01::/64
2605:a601:9a34:4a02::/63
2605:a601:9a34:4a04::/62
2605:a601:9a34:4a08::/61
2605:a601:9a34:4a10::/60
2605:a601:9a34:4a20::/59
2605:a601:9a34:4a40::/58
2605:a601:9a34:4a80::/57
2605:a601:9a34:4b00::/56
2605:a601:9a34:4c00::/54
2605:a601:9a34:5000::/52
2605:a601:9a34:6000::/51
2605:a601:9a34:8000::/49
2605:a601:9a34::/50
2605:a601:a080::/42
2605:a601:a320::/45
2605:a601:a558::/46
2605:a601:a9c9:8000::/50
2605:a601:a9c9::/49
2605:a601:a9c9:c000::/51
2605:a601:a9c9:e000::/53
2605:a601:a9c9:e800::/54
2605:a601:a9c9:ec00::/55
2605:a601:a9c9:ee00::/56
2605:a601:a9c9:ef01::/64
2605:a601:a9c9:ef02::/63
2605:a601:a9c9:ef04::/62
2605:a601:a9c9:ef08::/61
2605:a601:a9c9:ef10::/60
2605:a601:a9c9:ef20::/59
2605:a601:a9c9:ef40::/58
2605:a601:a9c9:ef80::/57
2605:a601:a9c9:f000::/52
2605:a601:aa0e:2000::/52
2605:a601:aa0e:3000::/54
2605:a601:aa0e:3400::/55
2605:a601:aa0e:3600::/56
2605:a601:aa0e:3701::/64
2605:a601:aa0e:3702::/63
2605:a601:aa0e:3704::/62
2605:a601:aa0e:3708::/61
2605:a601:aa0e:3710::/60
2605:a601:aa0e:3720::/59
2605:a601:aa0e:3740::/58
2605:a601:aa0e:3780::/57
2605:a601:aa0e:3800::/53
2605:a601:aa0e:4000::/50
2605:a601:aa0e:8000::/49
2605:a601:aa0e::/51
2605:a601:aa90::/46
2a04:2284:100::/40
2a04:2284:1200::/40
2a04:2284:200::/40
2a05:e580:2000::/40
```

删除（105）：

```text
136.60.104.0/21
193.235.78.0/23
2400:e4c0:2::/64
2602:f3e4:42::/48
2604:ca00:f016::/47
2605:a601:1000::/39
2605:a601:8010::/45
2605:a601:806c:4000::/51
2605:a601:806c:6000::/52
2605:a601:806c:7000::/53
2605:a601:806c:7800::/55
2605:a601:806c:7a00::/56
2605:a601:806c:7b01::/64
2605:a601:806c:7b02::/63
2605:a601:806c:7b04::/62
2605:a601:806c:7b08::/61
2605:a601:806c:7b10::/60
2605:a601:806c:7b20::/59
2605:a601:806c:7b40::/58
2605:a601:806c:7b80::/57
2605:a601:806c:7c00::/54
2605:a601:806c:8000::/49
2605:a601:806c::/50
2605:a601:806d::/48
2605:a601:8100::/41
2605:a601:9a34::/48
2605:a601:a080::/45
2605:a601:a088::/47
2605:a601:a08a::/48
2605:a601:a08b:4000::/53
2605:a601:a08b:4800::/56
2605:a601:a08b:4901::/64
2605:a601:a08b:4902::/63
2605:a601:a08b:4904::/62
2605:a601:a08b:4908::/61
2605:a601:a08b:4910::/60
2605:a601:a08b:4920::/59
2605:a601:a08b:4940::/58
2605:a601:a08b:4980::/57
2605:a601:a08b:4a00::/55
2605:a601:a08b:4c00::/54
2605:a601:a08b:5000::/52
2605:a601:a08b:6000::/51
2605:a601:a08b:8000::/49
2605:a601:a08b::/50
2605:a601:a08c::/46
2605:a601:a090::/44
2605:a601:a0a0::/43
2605:a601:a320::/48
2605:a601:a321:1000::/52
2605:a601:a321:2000::/51
2605:a601:a321:4000::/50
2605:a601:a321:8000::/49
2605:a601:a321:800::/56
2605:a601:a321:901::/64
2605:a601:a321:902::/63
2605:a601:a321:904::/62
2605:a601:a321:908::/61
2605:a601:a321:910::/60
2605:a601:a321:920::/59
2605:a601:a321:940::/58
2605:a601:a321:980::/57
2605:a601:a321::/53
2605:a601:a321:a00::/55
2605:a601:a321:c00::/54
2605:a601:a322::/47
2605:a601:a324::/46
2605:a601:a558::/48
2605:a601:a559:2000::/56
2605:a601:a559:2101::/64
2605:a601:a559:2102::/63
2605:a601:a559:2104::/62
2605:a601:a559:2108::/61
2605:a601:a559:2110::/60
2605:a601:a559:2120::/59
2605:a601:a559:2140::/58
2605:a601:a559:2180::/57
2605:a601:a559:2200::/55
2605:a601:a559:2400::/54
2605:a601:a559:2800::/53
2605:a601:a559:3000::/52
2605:a601:a559:4000::/50
2605:a601:a559:8000::/49
2605:a601:a559::/51
2605:a601:a55a::/47
2605:a601:a9c9::/48
2605:a601:aa0e::/48
2605:a601:aa90:1000::/52
2605:a601:aa90:2000::/51
2605:a601:aa90:4000::/50
2605:a601:aa90:8000::/49
2605:a601:aa90:800::/54
2605:a601:aa90::/53
2605:a601:aa90:c00::/56
2605:a601:aa90:d01::/64
2605:a601:aa90:d02::/63
2605:a601:aa90:d04::/62
2605:a601:aa90:d08::/61
2605:a601:aa90:d10::/60
2605:a601:aa90:d20::/59
2605:a601:aa90:d40::/58
2605:a601:aa90:d80::/57
2605:a601:aa90:e00::/55
2605:a601:aa91::/48
2605:a601:aa92::/47
```

</details>

## 优化统计

| 规则组 | 输入 | 输出 | 重复 | 被覆盖 | 合并 |
| --- | --- | --- | --- | --- | --- |
| Direct | 3896 | 2674 | 357 | 22 | 859 |
| NS | 9 | 8 | 1 | 0 | 0 |
| AI | 3072 | 1311 | 1702 | 29 | 47 |
| TikTok | 75 | 61 | 12 | 2 | 0 |
| Bilibili | 1527 | 1177 | 310 | 36 | 8 |
| Tencent | 3376 | 2650 | 558 | 167 | 0 |
| Netflix | 1303 | 1158 | 24 | 0 | 122 |
| YouTube | 368 | 190 | 176 | 2 | 0 |
| Google | 8367 | 7592 | 612 | 103 | 85 |
| Telegram | 103 | 62 | 32 | 0 | 9 |
| Japan | 537 | 308 | 195 | 33 | 0 |
| HK | 4609 | 3779 | 540 | 38 | 286 |
| Apple | 3468 | 1591 | 1426 | 292 | 2 |
| Singapore | 563 | 398 | 165 | 0 | 0 |
| America | 2545 | 1734 | 631 | 174 | 8 |
| ChinaMedia | 10226 | 7452 | 2247 | 447 | 117 |
| OneDrive | 912 | 532 | 240 | 46 | 152 |
| Microsoft | 1466 | 768 | 616 | 75 | 14 |
| Media | 13902 | 12601 | 1004 | 260 | 55 |
| Proxy | 69193 | 30189 | 32771 | 6130 | 104 |
| China | 501114 | 125789 | 333184 | 618 | 41523 |

## 会触发 DNS 解析的手写内联规则

按原样保留（未加 no-resolve）：
- `GEOIP,CN: DIRECT`
