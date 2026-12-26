# 新型機に、旧型機のふりをさせたIBM ── ライバルに狙われた1401の顧客を、どう守ったか

この記事の内容は、[12ページのコミック](ibm-1401-comic.md)でも読めます。

1964年1月。IBMが社運を賭けた新製品「System/360」を発表する、およそ3カ月前のことです[5][14]。System/360は、性能の違う機種で同じプログラムを使えるようにした新しい製品系列でした[4][14]（詳しくは[System/360の記事](ibm-system-360.md)）。

当時、その開発を率いていたフレッド・ブルックス（Fred Brooks）は、この月の幹部会議で、計画の根幹を揺るがす提案があったと回想しています[5][6][7]。小型機を担当する事業部の社長ジョン・ハーンストラ（John Haanstra）が、新系列の下位機種に代えて、主力機「IBM 1401」よりはるかに速い後継機「1401-S」を投入すべきだと主張したというのです[5][6][7][9]。

ブルックスによれば、ハーンストラは、互換性のない新型機では1401の市場を競合のハネウェル（Honeywell）に渡してしまうと訴えました[6][7]。

なぜ、発表直前の土壇場で、新系列から外れる案が持ち上がったのでしょうか。

## 主力機1401の顧客が、新系列から取り残される

背景には、IBM 1401という機械が築き上げていた巨大な顧客基盤がありました。1401は1959年に発表され、1971年に引退するまで累計1万2,000台を超える台数が導入された主力機です[1][14]。

カードや磁気テープ、高速プリンターを扱える1401は、多くの企業で給与計算や在庫管理といった日々の業務を支えていました[1]。たとえば毎月の給与計算を1401で行っている会社なら、新しい計算機でも給与を正しく計算し、期日どおりに支払えるようにしなければなりません。プログラムの書き換えや結果の確認だけでも、大仕事になりかねません。

<figure markdown="span">
  ![中央に5つのカード受けがあり、右奥にカードの投入台が斜めに立つ灰色の機械](images/ibm-1401/ibm-1402-card-reader.jpg){ loading=lazy }
  <figcaption>1401につないで使われたカード読み取り・穿孔機、IBM 1402。コンピュータ歴史博物館で撮影。写真：Phil Hollenback（<a href="https://commons.wikimedia.org/wiki/File:IBM_1402_at_CHM.jpg">Wikimedia Commons</a>、<a href="https://creativecommons.org/licenses/by/2.0/">CC BY 2.0</a>、縮小して掲載）</figcaption>
</figure>

ところが、System/360の基本方針は、この既存資産と正面からぶつかるものでした。1961年12月にまとまった新系列の構想では、既存の機種とは命令に互換性を持たせない方針が示されていました[4]。

この方針のままでは、1401向けのプログラムはSystem/360の標準の命令では動きません。もっとも、この構想も、旧機種からの移行を支援する必要性は認めていました[4]。

それでも、1401を使い続ける大勢の顧客をどうやって新系列へ移すのかという問いは残ります。そのすき間を突いたのが、ライバル企業でした。

## ライバルが掲げた「解放者」という切り札

1963年12月、ハネウェルは新型機「H200」を発表しました[5][11]。1401に似た設計を採り入れながら、内部の処理速度を1401より高めた機械でした[5][12]。

ハネウェルが前面に押し出した移行方法は、「Liberator（解放者）」と名づけられていました[12][13]。1401に似せた機械の設計と、1401のプログラムをH200向けに変換する仕組みを組み合わせ、IBMの顧客を自社へ乗り換えさせようとしたのです[12][13]。

実際には、すべてのプログラムが自動で切り替わるわけではなく、変換できない部分には人手による手直しや確認が必要でした[12][13]。それでも、ハネウェルは200件を超える注文を得たと報告しています[5]。

<figure class="history-figure history-figure--pair">
<div class="hf-panel hf-panel--emu">
<p class="hf-title">ハネウェル：<wbr>プログラムを変える</p>
<div class="hf-item"><div class="hf-from"><img src="../images/system-360-figures/older-a.webp" width="436" height="392" alt="" loading="lazy"><img src="../images/system-360-figures/cards.webp" width="525" height="280" alt="" loading="lazy"></div><p class="hf-label">1401の<wbr>機械語プログラム</p><div class="hf-arrow" aria-hidden="true"></div></div>
<div class="hf-frame">
<div class="hf-band"><strong>H200用に<wbr>変換する</strong><span>自動で変換できない部分は<wbr>手直し</span></div>
<div class="hf-item"><div class="hf-machine"><img src="../images/ibm-1401-figures/rival.webp" width="480" height="421" alt="" loading="lazy"></div><p class="hf-label">1401に似せて設計した<wbr>H200</p></div>
</div>
<p class="hf-note">※ 変換した後の動作確認が必要</p>
</div>
<div class="hf-panel hf-panel--new">
<p class="hf-title">IBM：<wbr>機械の側を合わせる</p>
<div class="hf-item"><div class="hf-from"><img src="../images/system-360-figures/older-a.webp" width="436" height="392" alt="" loading="lazy"><img src="../images/system-360-figures/cards.webp" width="525" height="280" alt="" loading="lazy"></div><p class="hf-label">1401の<wbr>機械語プログラム</p><div class="hf-arrow" aria-hidden="true"></div></div>
<div class="hf-frame">
<div class="hf-band"><strong>元のプログラムの<wbr>まま動かす</strong><span>1401の命令の動作を<wbr>再現</span></div>
<div class="hf-item"><div class="hf-machine"><img src="../images/system-360-figures/s360-small.webp" width="172" height="261" alt="" loading="lazy"></div><p class="hf-label">互換機能を付けた<wbr>Model&nbsp;30</p></div>
</div>
<p class="hf-note">※ 対応する装置と、<wbr>動作確認が必要</p>
</div>
<figcaption>図1：1401の顧客を取り合う、代表的な2つの方法。[2][3][12][13]を基に筆者作成。機械とカードの絵はAIで生成したイメージで、実物の再現ではない。</figcaption>
</figure>

1401の顧客をめぐる争奪戦は、System/360の発表を待たずに始まっていました。新系列へ移ってもらうための手がかりがないままでは、主力市場が切り崩されかねません。IBMの社内でも、顧客を引き止めるための2つの答えが正面からぶつかり合います。

## 2つの案の対立と、研究所で育っていた答え

1964年1月の会議でハーンストラが推した1401-Sは、目先の都合だけで出た反対論ではありませんでした。1401の方式はなお有効であり、顧客に無理な変更を強いるべきではないという明確な論拠に立っていたのです[5][8][10]。既存の顧客を守り、ハネウェルの攻勢を食い止めるうえで、筋の通った選択肢でした。この月には、1401-Sの発表に向けた準備も承認されています[5]。

一方で、IBMの研究所では、ハネウェルがH200を発表するより前から別の道が探られていました[5]。当時の社内文書に基づく記録によれば、1963年6月に、開発中の新型機で旧機種1440の命令を動かす案が生まれ、10月には対象が1401へと広がっています[5]。

さらに1963年12月のうちには、1401のすべての命令を動かすための内部手順ができあがり、元の1401より速く処理できる見通しが立っていました[5]。つまり、旧型機を再現する技術はハネウェルとの競争によって初めて生まれたわけではありません。ハネウェルの登場によって、IBMは研究所で育っていた仕組みを顧客の引き止めに使えるかどうか、早く見極める必要に迫られました[5][8][10]。

経営判断が迫る1964年1月の動きについて、ブルックスは自身と技術者たちの作業を回想しています[6][7]。本人によれば、技術者3人が一晩で主要な命令を実行する手順を作り、よく使われる命令の組み合わせで性能を見積もったところ、1401の少なくとも4倍の速さを見込めたといいます[6][7]。

先行していた研究所の取り組みと、ブルックスが語る一晩の検討がどのように結びついていたのかは、確認できる資料が見つかっていません。ただ、IBMは1964年2月初めの会議で1401-Sの中止を決め[5][9][10]、4月7日にSystem/360の発表へと踏み切りました[5][14]。

後継機を別立てで出す案を退け、新型機そのものに旧型機のふりをさせる道を選んだIBM。いったいどのような仕組みで、命令体系の違う2つの機械を1台に同居させたのでしょうか。

## 1台の機械に、2冊の手順書を収める

System/360の下位機種である「Model 30」が採った方法は、エミュレーションと呼ばれます。ある機械の動作を、別の機械の上で再現する仕組みのことです[2]。

<figure markdown="span">
  ![多数の表示灯の下に、9つの丸いつまみと色付きのボタンが並ぶ操作パネル](images/ibm-1401/system-360-model-30-panel.jpg){ width="420" loading=lazy }
  <figcaption>System/360 Model 30の操作パネル。コンピュータ歴史博物館の展示。写真：ArnoldReinhold（<a href="https://commons.wikimedia.org/wiki/File:IBM_System_360-30_front_panel.agr.jpg">Wikimedia Commons</a>、<a href="https://creativecommons.org/licenses/by-sa/4.0/">CC BY-SA 4.0</a>、縮小して掲載）</figcaption>
</figure>

命令の仕様が異なるはずのModel 30で、なぜ1401のプログラムを動かせたのでしょうか。その鍵となったのが、「マイクロプログラム」という内部構造でした[2]。

マイクロプログラムとは、機械が1つの命令を受け取ったとき、内部の計算回路をどの順番で動かすかを記した細かい手順書のことです。Model 30は、この手順書を読み出し専用の記憶装置に収めていました[2]。

そこで技術者たちは、System/360用の手順書に加えて、1401の命令を実行するための手順書をもう1冊ぶん用意しました。手順書を切り替えれば、同じ計算回路の多くを使って、異なる命令を実行できます[2]。

ただし、2つの機械では、データの置き場所を示す方法も違います。そこで、1401が十進数で示す場所を、Model 30が扱う二進数に変換するための表なども用意しました[2]。

<figure class="history-figure">
<div class="hf-panel hf-panel--new">
<p class="hf-title">互換機能を付けた<wbr>Model&nbsp;30</p>
<div class="hf-cols hf-cols--2">
<div class="hf-item"><div class="hf-cards"><img src="../images/system-360-figures/cards.webp" width="525" height="280" alt="" loading="lazy"></div><p class="hf-label">System/360の<wbr>プログラム</p><div class="hf-arrow" aria-hidden="true"></div></div>
<div class="hf-item"><div class="hf-cards"><img src="../images/system-360-figures/cards.webp" width="525" height="280" alt="" loading="lazy"></div><p class="hf-label">1401の<wbr>プログラム</p><div class="hf-arrow" aria-hidden="true"></div></div>
</div>
<div class="hf-frame">
<div class="hf-band"><strong>命令をどう<wbr>実行するかの<wbr>手順書<wbr>（マイクロプログラム）</strong><span>どちらか一方に切り替えて使う</span></div>
<div class="hf-cols hf-cols--2 hf-books">
<div class="hf-item"><div class="hf-book"><img src="../images/ibm-1401-figures/manual-a.webp" width="340" height="286" alt="" loading="lazy"></div><p class="hf-label">System/360用の<wbr>手順書</p></div>
<div class="hf-item"><div class="hf-book"><img src="../images/ibm-1401-figures/manual-b.webp" width="327" height="289" alt="" loading="lazy"></div><p class="hf-label">1401用の<wbr>手順書</p></div>
</div>
<div class="hf-item"><div class="hf-arrow" aria-hidden="true"></div><p class="hf-core">同じ計算回路を、<wbr>違う手順で動かす</p></div>
</div>
<p class="hf-note">※ 1401の<wbr>プログラムを<wbr>動かすときは、<wbr>場所や文字の変換表と、<wbr>一部の追加回路も使う</p>
</div>
<figcaption>図2：Model 30が2種類の命令を使い分ける仕組み。[2]を基に筆者作成。「手順書」は内部の制御をたとえた模式図。カードと冊子の絵はAIで生成したイメージで、実物の再現ではない。</figcaption>
</figure>

一部の入出力命令を除けば、計算回路を変えなくても1401の命令を実行できる設計でした。実際の製品では、処理を速くしたり、周辺装置の転送速度に合わせたりするために、小さな回路も加えています[2]。

Model 30の開発では、ほかの移行方法も比較されていました。1401のプログラムをSystem/360向けに翻訳する方法や、通常のソフトウェアだけで1401の動きをまねる方法です[2]。しかし、どちらも動作が遅いか、人手がかかりすぎるとして採用されませんでした[2]。

なお、旧機種のプログラムを新型機で動かす発想自体は、このとき初めて生まれたものではありません。すでにIBM 1410という機種にも、1401との互換機能が用意されていました[2][15]。ただし、Model 30とは実現の方法が異なります[2][15]。

<figure markdown="span">
  ![磁気テープ装置が置かれた部屋で、スーツ姿の男性がカード読み取り機の前に立つ白黒写真](images/ibm-1401/ibm-1410-postgirot-1965.jpg){ loading=lazy }
  <figcaption>1401との互換機能を先に備えていたIBM 1410のシステム。スウェーデンの郵便振替機関の計算センターで、1965年に撮影。男性が立つのはカード読み取り・穿孔機の1402。写真：Yngve Hellström（<a href="https://commons.wikimedia.org/wiki/File:IBM_1410_and_accessories_in_PostGirot_datacentre_(1).jpg">Wikimedia Commons</a>、<a href="https://creativecommons.org/publicdomain/zero/1.0/">CC0</a>、縮小して掲載）</figcaption>
</figure>

こうして仕組みは整いましたが、互換機能を載せれば顧客は何も気にせず移行できたのでしょうか。

## そのまま動くはずの裏で、残った確認点

現場の移行は、機械を入れ替えてスイッチを切り替えるほど単純ではありませんでした。まず、1401の互換機能はModel 30の標準装備ではなく、有料の追加機能として提供されています[3][16]。

そのうえで、プログラム本体を書き直さずに済む場合でも、周辺の装置や処理の前提には条件がありました。IBMのマニュアルには、対応する装置や必要な記憶容量など、移行にあたって確かめるべき条件がいくつも記されています。ここでは、そのうち3つを見てみましょう[3]。

1つ目は、磁気テープ装置の違いです。1401で使われていた旧型のテープ装置「729」や「7330」は、System/360に直接つなぐことができませんでした[3]。旧機種で使われていた「7トラック」という記録方式のテープを読み込むには、専用の機能を追加する必要がありました[3]。

<figure markdown="span">
  ![上部に2つのリール、下部に青い縦長の窓を持つテープ装置が4台並ぶ](images/ibm-1401/ibm-729-tape-drives.jpg){ loading=lazy }
  <figcaption>System/360には直接つなげなかった磁気テープ装置、IBM 729。コンピュータ歴史博物館の1401の展示室で撮影。写真：ArnoldReinhold（<a href="https://commons.wikimedia.org/wiki/File:IBM_729_tape_drives.agr.jpg">Wikimedia Commons</a>、<a href="https://creativecommons.org/licenses/by-sa/3.0/">CC BY-SA 3.0</a>、縮小して掲載）</figcaption>
</figure>

2つ目は、ディスクに収めたデータの形式です。互換モードでは、ディスクにデータを書き込む形式も、System/360の通常の形式とは異なっていました。同じデータをSystem/360の標準の仕組みで扱うには、記録形式を変換する必要がありました[3]。

3つ目は、プログラムが処理の速さや入出力のタイミングに頼っていないかです。Model 30では、計算の速さに加え、データを読み込む仕組みも変わります。1401での処理時間を前提に書かれたプログラムは、正しく動くかを改めて確かめる必要がありました[3]。

<figure class="history-figure history-figure--checks">
<div class="hf-panel hf-check"><p class="hf-title">プログラム</p><div class="hf-pic"><img src="../images/system-360-figures/cards.webp" width="525" height="280" alt="" loading="lazy"></div><p class="hf-text">対応する命令と<wbr>装置なら、<wbr>そのまま<wbr>動く</p></div>
<div class="hf-panel hf-check"><p class="hf-title">テープ</p><div class="hf-pic"><img src="../images/ibm-1401-figures/tape.webp" width="420" height="232" alt="" loading="lazy"></div><p class="hf-text">旧型の装置は<wbr>つなげない。<wbr>7トラックの<wbr>テープには<wbr>専用機能が<wbr>必要</p></div>
<div class="hf-panel hf-check"><p class="hf-title">ディスク</p><div class="hf-pic"><img src="../images/ibm-1401-figures/disk.webp" width="420" height="356" alt="" loading="lazy"></div><p class="hf-text">標準の仕組みで<wbr>扱うには、<wbr>形式の変換が<wbr>必要</p></div>
<div class="hf-panel hf-check"><p class="hf-title">処理の速さ</p><div class="hf-pic"><img src="../images/system-360-figures/s360-small.webp" width="172" height="261" alt="" loading="lazy"></div><p class="hf-text">処理時間に頼る<wbr>プログラムは、<wbr>動作を再確認</p></div>
<figcaption>図3：引き継げるものと、確認が必要なもの（主な例）。[3]を基に筆者作成。絵はAIで生成したイメージで、実物の再現ではない。</figcaption>
</figure>

互換機能は、あらゆる1401の資産を無条件でそのまま引き継げる万能の仕組みではありませんでした。それでも、条件が合えばプログラムを書き換えずに新型機へ移れます[2][3]。1401の顧客を引き止めるための、現実的な策でした。

では、この仕組みを手にした顧客は、移行のための猶予をどのように使ったのでしょうか。

## 旧機種の再現に、4機種の稼働時間の半分超

IBMの技術者たちは、互換機能の強みと限界を冷静に見つめていました。新しい機械向けに書いたプログラムに比べると、一般に処理の効率は落ちます。それでも、ほとんどの場合、置き換え元の旧機種よりはかなり速く動くと報告しています[2]。

一方で、設計した側の位置づけははっきりしていました。互換機能だけでは移行の解決にならず、ほかの手段と組み合わせて使うべきものだと技術論文に書き残しています[2]。

技術者たちが想定した利点は、厳しい期限に追われずに少しずつ移行できること、新旧のシステムで結果を照らし合わせられること、そして廃止が決まっている業務を無理なく終えられることでした[2]。新しい体系へ渡るための橋として設計されていたのです[2][3]。

ただ、すべての顧客が移行を急いだわけではありません。多数のプログラムを書き直さず、何年も旧機種の再現機能で使い続けた顧客もいました[5]。

1967年11月の顧客調査をもとにしたIBMの推計は、その広がりをはっきりと示しています。Model 30に加え、上位のModel 40、50、65を合わせた4機種の稼働時間のうち、合計の半分を超える時間が、旧機種を再現するモードで使われていました[10]。

この数字は1401向けだけに限ったものではありません[10]。それでも、新型機の上で、過去の資産がどれほど多く動いていたかがうかがえます。

## 買った時間の使い道を、誰が決めるか

古いプログラムをそのまま動かし続けること自体は、決して誤った判断ではありません。書き換えにかかる費用や人手に見合わなければ、互換機能に頼り続ける方が経営として合理的な場面は多くあります。

Model 30の互換機能が顧客に届けたのは、過去の資産を捨てずに新型機へ移るための「時間」でした。

ただし、その時間は無条件に問題を解決してくれるわけではありません。書き換えを先送りし続ければ、新しい機械が本来持つ効率や機能を引き出せないまま、古い前提を抱え続けることにもなります。

古いものを動かし続ける仕組みは、時間を買ってくれます。問われるのは、その時間を何もしない猶予として消費するのか、次の仕組みへ移る準備に充てるのかを、使う側が自分で決めているかどうかです。

IBMは次の世代でも、過去の資産をどう引き継ぐかという問いに向き合うことになります。その先の歩みは、[System/370の記事](ibm-system-370.md)でたどります。

[連載の目次へ戻る](ibm-mainframe-series.md)

## 参考資料

1. IBM, [The IBM 1401](https://www.ibm.com/history/1401)。発表と引退の時期、企業での用途。
2. M. A. McCormack、T. T. Schansman、K. K. Womack（1965年）、[1401 Compatibility Feature on the IBM System/360 Model 30](https://ibm1401.computerhistory.org/ACM1401Sim.html)。IBM技術者による実装の解説（773〜775ページ）。
3. IBM（1964年）、[System/360, Model 30, 1401 Compatibility Feature](https://www.bitsavers.org/pdf/ibm/360/1401_emulator/A24-3255-1_Model30_1401_Compatibility_Apr64.pdf)、A24-3255-1。装置と動作の条件（5〜11ページ）。
4. IBM（1961年）、[Final Report of SPREAD Task Group](https://archive.computerhistory.org/resources/access/text/2011/10/102713231-05-01-acc.pdf)。既存機種との互換性の方針（PDFの11、35ページ）。
5. Emerson W. Pugh、Lyle R. Johnson、John H. Palmer（1991年）、[IBM's 360 and Early 370 Systems](https://mitpress.mit.edu/9780262517201/ibms-360-and-early-370-systems/)、MIT Press。1401対応と1401-S（160〜164ページ）、発表まで（166〜167ページ）。
6. Fred Brooksのメール（2009年3月19日）、[1401 Emulation in 360](https://ibm-1401.info/1401in360.html)。1401復元チームが公開した往復書簡。
7. Computer History Museum（2007年）、[Oral History of Fred Brooks](https://archive.computerhistory.org/resources/access/text/2012/11/102658255-05-01-acc.pdf)、26〜27ページ。
8. Computer History Museum（2009年）、[Oral History of Charles Branscomb](https://archive.computerhistory.org/resources/access/text/2013/05/102702215-05-01-acc.pdf)、38〜40ページ。
9. Bob O. Evans、[The Genesis of the Mainframe](https://www.bitsavers.org/pdf/ibm/360/Evans_-_Genesis_of_the_Mainframe.pdf)、22〜23ページ。
10. [Historical Narrative — The 1960s](https://www.bitsavers.org/pdf/charlesRiverAssoc/US_vs_IBM_Exhibit_14971_part_2_Jul80.pdf)（米国対IBM訴訟の提出資料、1980年）。旧機種の再現機能の利用（306〜311ページ）、1401-S（354〜357ページ）。
11. [Electronics](https://www.bitsavers.org/magazines/Electronics/Electronics_V36_N50_19631213.pdf#page=14)、1963年12月13日号。H200の発表。
12. 1401復元チーム、[IBM 1401の競合機](https://ibm1401.computerhistory.org/1401-Competition.html)。H200の設計と、プログラム変換の実務経験。
13. Honeywell、[Series 200 Summary Description](https://bitsavers.trailing-edge.com/pdf/honeywell/series200/charlie_gibbs/DSI-391_Series_200_Summary_Description.pdf#page=29)、27ページ。変換プログラムの説明。
14. James W. Cortada（2019年）、[Building the System/360 Mainframe Nearly Destroyed IBM](https://spectrum.ieee.org/building-the-system360-mainframe-nearly-destroyed-ibm)、IEEE Spectrum。
15. [Auerbach Standard EDP Reports](https://www.bitsavers.org/pdf/auerbach/Auerbach_Standard_EDP_Reports_196609_Volume_4_IBM.pdf#page=179)（1966年版）。IBM 1410と1401の互換性。
16. Datapro（1974年1月）、[IBM System/360の価格表](https://ftpmirror.your.org/pub/misc/bitsavers/pdf/datapro/datapro_reports_70s-90s/IBM/70C-491-03_7401_IBM_360_22-195.pdf#page=23)。互換機能の価格の記載。
