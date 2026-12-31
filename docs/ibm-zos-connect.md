# 人のふりをして、端末を操作したプログラム ── 昔からの業務を、新しい画面につなぐまでの回り道

この記事の内容は、[12ページのコミック](ibm-zos-connect-comic.md)でも読めます。

業務の画面に文字が入力され、実行のキーが送られます。ところが、その画面はどこにも映っていません。キーを送り、返ってきた文字を読み取っているのは、パソコンの上で動くプログラムです[1]。

IBMは1984年、パソコンのプログラムが端末用の業務とやり取りするための仕組みとして、HLLAPI（エイチエル・エルエーピーアイ）を出しました[1]。末尾のAPIとは、プログラム同士がやり取りするための約束のことです。後継のEHLLAPIでは「キーを送る」「画面の欄を文字として写す」といった機能を使い、多くの場合、端末の画面を表示せずに業務を動かしました[1]。

<figure markdown="span">
  ![IBM 3270 PC。画面にIBMのロゴが映り、手前にキーの多いキーボードがある](images/ibm-zos-connect/ibm-3270-pc.jpg){ width="420" loading=lazy }
  <figcaption>大型機の端末としても使えたパソコン「IBM 3270 PC」。2014年撮影。写真：HungryHorace（<a href="https://commons.wikimedia.org/wiki/File:IBM_3270_PC.jpg">Wikimedia Commons</a>、<a href="https://creativecommons.org/licenses/by-sa/3.0/deed.ja">CC BY-SA 3.0</a>、縮小して掲載）</figcaption>
</figure>

この手法は「スクリーン・スクレイピング（screen scraping）」と呼ばれます[1]。プログラムは画面を絵として見るのではなく、端末の代わりをするソフトが持つ表示用のデータを読んでいました[2]。プログラム同士でデータを受け渡したいのに、なぜ人のふりをして端末を操作するような回り道をしたのでしょうか。

## 入り口が、人の見る画面しかなかった業務

背景にあるのは、企業の基幹業務を担う大型機（メインフレーム）の歴史です。1970年代半ばの代表的な端末は黒い画面に緑の文字を出し、IBMの大型機用の端末の系列は3270と呼ばれました[1]。こうした端末用に作られた業務は「グリーンスクリーン」とも呼ばれます[1]。

<figure markdown="span">
  ![IBM 3277 Model 2端末。角の丸い画面の手前にキーボードがある](images/ibm-zos-connect/ibm-3277-terminal.jpg){ loading=lazy }
  <figcaption>IBMの大型機用の端末「IBM 3277 Model 2」。2017年撮影。写真：Spitzak（<a href="https://commons.wikimedia.org/wiki/File:IBM_3277_Model_2_terminal.jpg">Wikimedia Commons</a>、<a href="https://creativecommons.org/licenses/by-sa/4.0/deed.ja">CC BY-SA 4.0</a>、縮小して掲載）</figcaption>
</figure>

大型機では、CICS（キックス、シーアイシーエス。端末などから届く多くの業務の要求をさばくIBMのソフト）の上で、COBOL（コボル。代表的な業務用のプログラム言語）などで書かれたプログラムが処理を担います。[Linuxの記事](ibm-linux-on-z.md)では大型機が新しい環境を取り込む姿を見ましたが、昔からの業務には、人が画面で使う前提で作られ、ほかのプログラムから呼ぶ入り口のないものがありました[1]。

<figure markdown="span">
  ![展示室の机に並ぶ、IBM 3278と3279の端末](images/ibm-zos-connect/ibm-3278-3279.jpg){ loading=lazy }
  <figcaption>3270の系列の端末「IBM 3278」と「IBM 3279」。2016年、博物館で撮影。写真：Museo de Informática（<a href="https://commons.wikimedia.org/wiki/File:IBM_3278_and_3279_terminals.jpg">Wikimedia Commons</a>、<a href="https://creativecommons.org/licenses/by-sa/2.0/deed.ja">CC BY-SA 2.0</a>、縮小して掲載）</figcaption>
</figure>

1980年代半ばには専用の端末の人気が下がり、パソコンで端末の代わりをするソフトが広まります[1]。パソコンのプログラムが、このソフトを通じてキーを送って文字を写し取れば、大型機側のプログラムを直さずに新しい画面とつなぐことができました[1]。手軽に見えたこの方法には、やがて思わぬ弱点が現れます。

## 入力欄が一つ増えると、何が起きるか

人が見るための画面を、プログラム同士の窓口に転用すると何が起きるのでしょうか。IBMの技術者ティモシー・シプルズ（Timothy Sipples）は2005年の資料で、この手法の評判が落ちた流れを振り返っています[1]。

当時の現場では、画面を操作する部分を新しい業務の処理のあちこちに混ぜて書き、多くのパソコンに配っていました[1]。そこへ大型機側の担当者が、業務の都合で入力欄を足すなど画面を変えます[1]。するとパソコン側が動かなくなり、費用のかかる直しを繰り返すことになりました[1]。

説明のための架空の例として、在庫照会の画面を思い浮かべてみてください。パソコン側のプログラムが決まった位置から在庫数を読んでいた場合、上に新しい入力欄が一つ増えただけで表示の位置がずれ、別の値を読んでしまいます。

<figure class="history-figure history-figure--pair">
<div class="hf-panel hf-panel--emu">
<p class="hf-title">作ったときの画面</p>
<pre class="hf-screen">1  在庫照会
2
3  商品番号 A100
4  商品名   ネジ
5  在庫数   <mark>12</mark>
6</pre>
<p class="hf-point">5行目を読む<wbr> → <wbr>在庫は12</p>
</div>
<div class="hf-panel hf-panel--new">
<p class="hf-title">欄を1行足した画面</p>
<pre class="hf-screen">1  在庫照会
2
3  商品番号 A100
4  商品名   ネジ
5  棚番号   <mark>30</mark>
6  在庫数   12</pre>
<p class="hf-point">同じ5行目を読む<wbr> → <wbr>棚番号の30を<wbr>在庫と取り違える</p>
</div>
<figcaption>図1：入力欄が一つ増えると。[1]の説明を基にした架空の例で、筆者作成。決まった位置を読む作りの場合を示す。欄の単位で読む機能や、画面の変化を確かめる作り方もあった[2]。</figcaption>
</figure>

もっとも、画面を読む方法が常に位置だけに頼っていたわけではありません。1987年のIBMの手引き書には、画面の決まった範囲を写す機能のほか、欄の位置や長さを調べて欄の単位で写す機能も載っています[2]。こうした機能があっても、画面の構成が変われば影響を受けることがありました。それでも、この方法は使われ続けます[1]。

## 25の画面を2つに束ねた、現場の工夫

画面を通す方法が使われ続けたのは、元のプログラムに手を加えなくても、複数の画面にわたる煩雑な操作を裏側でまとめられたからです。ここで、大型機に限らず、端末の画面をまとめる工夫の例を見てみましょう。米国の保険会社インディアナ・ファーム・ビューロー（Indiana Farm Bureau）の事例があります[3]。

同社はジャカダ（Jacada）社の技術で、25画面の業務を2画面にまとめたと2003年に報じられました[3]。代理店の人が使う業務で、以前は使い方を覚えるのに数週間かかっていましたが、使う人が覚える画面を減らしました[3]。

シプルズも同じ資料で、ほかに入り口がない業務では、画面を通す方法にも意味があると説いています[1]。たとえばIBMのHATSという製品は、端末の画面を自動でWebページに変え、画面の操作をほかから呼べるサービスにまとめることもできました[1]。

人の見る画面を仲立ちにする限り、画面の変更に影響を受ける懸念は残ります。画面を通らずに、業務の処理そのものを直接呼ぶ道はなかったのでしょうか。

## 画面と業務の中身を、分けてあったか

実は、ブラウザーから業務を呼ぶ道が用意されるより前に、プログラム同士でCICSの業務を呼ぶ仕組みがありました[4][5]。1996年2月のIBMの手引き書には、端末のふりをして画面の業務を操作する方法と、業務のプログラムを直接呼ぶ方法の両方が載っています[4]。

では、どんな業務なら画面を通らずに直接呼べたのでしょうか。同じ1996年に登場したCICS Web Interface（WebブラウザーからCICSのプログラムを呼べるようにした仕組み）の手引き書が、その条件を示しています[5]。手引き書は、画面とのやり取りをする部分と、データを読み書きする業務の部分を、別のプログラムに分けることを勧めていました[5]。

手引き書が紹介する設計では、画面の処理から業務のプログラムを呼び出し、「受け渡し領域」（COMMAREA。プログラム同士でデータをやり取りする領域）を使って値をやり取りします[5]。Webから使う場合は、必要に応じて変換用のプログラムを用意します。ブラウザーから届いた内容を業務に合う形に直し、処理の結果からWebページを作る役目です[5]。

<figure class="history-figure history-figure--pair">
<div class="hf-panel hf-panel--emu">
<p class="hf-title">画面を通る道</p>
<div class="hf-layers">
<p class="hf-soft"><strong>パソコンの<wbr>プログラム</strong></p>
<p class="hf-soft">↓ 端末の代わりを<wbr>するソフト<br>キーを送り、<wbr>画面を読む</p>
<p class="hf-soft">↓ <strong>画面の処理</strong></p>
<p class="hf-hard hf-hard--base">↓ <strong>業務の処理</strong></p>
</div>
</div>
<div class="hf-panel hf-panel--new">
<p class="hf-title">元の端末画面を<wbr>通らない道</p>
<div class="hf-layers">
<p class="hf-hard"><strong>Webブラウザー</strong></p>
<p class="hf-hard">↓ CICS Web Interface<br>必要に応じて<wbr>変換する</p>
<p class="hf-hard">↓ <strong>業務の<wbr>プログラムを<wbr>呼び出す</strong><br>受け渡し領域<wbr>（COMMAREA）で<wbr>値を渡す</p>
<p class="hf-hard hf-hard--base">↓ <strong>業務の処理</strong></p>
</div>
</div>
<figcaption>図2：元の端末画面を通る道と、通らない道。[1][5]を基に筆者作成。一番下は同じ業務の処理。通らない道は、画面の処理と業務の処理を別のプログラムに分けてある場合に使える。</figcaption>
</figure>

ここで、「端末を操作するための約束」と「業務を呼ぶための約束」の違いがはっきりします。HLLAPIのように端末を操作する約束は人が見る画面を相手にしますが[1]、業務のプログラムを呼ぶ約束は、受け渡し領域を使って、業務に必要なデータそのものをやり取りします[5]。画面と業務が分けてあれば、端末からでもWebからでも、業務の部分をいろいろな相手から直接呼べるようになります[5]。

もっとも当時、この仕組みだけでは通信の暗号化がなく、手引き書は社内の網での利用に向くとしていました[5]。また、3270の画面のほうをWebに見せる別の方法も並んで使われています[5][6]。では、違う環境で動くプログラム同士が、やり取りの約束をそろえるには、どうすればよいのでしょうか。

## 外の世界と通じるように、約束の書き方をそろえる

呼ぶ相手が増えるほど、やり取りの約束は、業界で広く使われる書き方にそろえておくほうが楽になります。2003年、CICSにSOAP（XMLという書式でプログラム同士がやり取りする、業界共通の約束）を使う追加機能が出ました[7]。この段階で、CICSの業務は外から呼ばれる側にも、外のサービスを呼ぶ側にもなれました[7]。

IBMは2004年12月にCICSの新しい版（CICS TS V3.1）を発表し、2005年3月に提供を始めて、こうした対応をさらに広げました[7][8]。

さらにIBMは2014年6月にz/OS Connect（ゼットオーエス・コネクト）を出し、2015年12月に機能を広げた版を出しました[9]。z/OSとは、IBMの大型機の業務用のOS（コンピュータ全体を管理する基本ソフト）を指します。

z/OS Connectは、JSON（「名前：値」の組で書く、Webで広く使われる形式）の要求を既存のプログラムが受け取るデータの形に直し、結果をJSONで返します[10]。IBM自身がそれ以前にもいくつかの方法があったと説明していますが、CICSのほか、大型機の別の業務にも共通の入り口を作れる仕組みです[10]。

<figure class="history-figure">
<div class="hf-panel hf-panel--new">
<p class="hf-title">外の名前と、<wbr>中の項目を<wbr>つなぐ</p>
<table class="hf-years hf-years--parts"><thead><tr><th scope="col">意味</th><th scope="col">外から見える<wbr>名前<wbr>（JSON）</th><th scope="col">中の項目<wbr>（COBOL）</th></tr></thead><tbody><tr><th scope="row">商品番号<wbr>（要求）</th><td>itemId</td><td>ITEM-NO<br>英数字8桁</td></tr><tr><th scope="row">在庫数<wbr>（応答）</th><td>stock</td><td>STOCK-QTY<br>数字5桁</td></tr><tr><th scope="row">結果<wbr>（応答）</th><td>status<wbr>（found、<wbr>notFound）</td><td>RET-CODE<wbr>（00、04）</td></tr></tbody></table>
</div>
<figcaption>図3：外の名前と、中の項目をつなぐ。[10]の説明を基にした架空の例で、筆者作成。項目の対応は、あらかじめ定めておく。結果の区分の意味と外への返し方は、この架空の業務で決めた例。</figcaption>
</figure>

ただし、この変換を行うには、外から届くどの名前が既存プログラムのどの項目にあたるかの対応を、あらかじめ決めておく必要があります[10]。道具が書式の違いを吸収してくれても、外から見て使いやすい入り口に整える仕事が消えたわけではありませんでした。

## 外から分かる名前と処理を、人の手で整える

既存の業務プログラムにある項目をそのまま外へ見せても、利用する側にとって分かりやすいとは限りません。オーストラリアの銀行バンクウエスト（Bankwest）の取り組みは、APIを整える現場に残る仕事をよく示しています[11]。

バンクウエストは、CICSの中のLiberty（リバティ）という実行環境で動くJavaプログラムを使い、業務を呼ぶAPIを作りました[11]。関係する既存のプログラムは、PL/Iという言語で書かれています[11]。

同行は2015年7月に最初の部品を本番に置き、9月に、それを使う最初のシステムが現れました[11]。その後、2016年1月に20、同年3月には52の操作を備えるまでになっています[11]。

同行の担当者は、利用する側に分かりやすい名前を付けられるようにすることを勧めています[11]。また、項目の対応付けだけでは十分な結果が得られないこともあり、どこまで妥協し、どんなときに書き直すかを判断する必要があると説明しています[11]。通り道を作る道具が整っても、相手に伝わる名前や振る舞いを決める仕事は人の手に残ります。

## 「在庫0」と「見つからない」を切り分ける

つながった後に残るもう一つの大切な仕事が、返ってくる答えの意味を明確に分けることです。もう一度、説明のための架空の在庫照会の例で考えてみましょう。

新しい画面から在庫を尋ねたとき、「在庫が0である」「商品が見つからない」「照会そのものに失敗した」の三つは、それぞれ別の答えにする必要があります。つながらないときに「在庫0」と見せてしまえば、確認に失敗しただけなのに在庫切れだと誤解させてしまうからです。

人が端末を見ていた頃は画面の反応から状況を察することもできましたが、プログラム同士のやり取りでは、結果の意味まで約束として定めておかなければなりません。この連載の1本目である[System/360の記事](ibm-system-360.md)では、機種が変わっても同じプログラムを使えるように、プログラムが見る命令の約束をそろえた歴史を見ました。対象は違いますが、どこに共通の約束を置けば変化に耐えられるかという考え方を比べると、業務のつなぎ方にも通じる視点が浮かびます。

画面は人のための約束であり、業務を呼ぶAPIはプログラムのための約束です。昔からの業務を新しい画面から無理なく使えるかどうかは、画面の処理と業務の処理が分けてあったか、そして返す答えの意味まで決めてあるかに左右されます。

大型機の歩みをたどった第1部は、ここで終わりです。第2部の最初の[CICSの記事](cics-terminal-orders.md)では、多くの端末から同時に届く要求を、大型機の中でどうさばいてきたのかを見ていきます。

[連載の目次へ戻る](ibm-mainframe-series.md)

## 参考資料

1. Timothy F. Sipples（2004年3月初出、2005年4月改訂）、[Terminal Termination Technologies](https://public.dhe.ibm.com/software/webserver/hostintegration/library/TerminalTerminationTechnologiesApril2005.pdf)、*IBM Technology Digest*、1〜5ページ。端末の歴史と、画面を操作する方法の評判の移り変わり。
2. IBM（1987年12月、第3版）、[IBM PC 3270 Emulation Program, Entry Level Version 1.21 Programmer's Guide](https://vtda.org/docs/computing/IBM/Micro/PC3270/74X9879_PC3270Emulation1.21API-ProgrammersGuide_1987.pdf)、74X9879。キーを送る機能と、画面や欄を写す機能。
3. Pimm Fox（2003年11月3日）、[Squeegee IT Grows Up](https://www.computerworld.com/article/1325454/squeegee-it-grows-up.html)、*Computerworld*。保険会社の事例。
4. IBM（1996年2月初版）、[CICS/ESA Server Support for CICS Clients](https://public.dhe.ibm.com/software/ts/cics/library/books/os390/dfhlti00.pdf)、SC33-1591-00。ほかのプログラムからCICSの業務を使う二つの方法。
5. IBM（1996年11月初版）、[CICS for MVS/ESA CICS Web Interface Guide](https://public.dhe.ibm.com/software/ts/cics/library/books/os390/dfhltl01.pdf)、SC33-1892-01。画面と業務の分離、変換、当時の制約。
6. Enterprise Systems（1999年3月1日）、[CICS Support of the Internet](https://esj.com/articles/1999/03/01/cics-support-of-the-internet.aspx)。CICSの業務をWebから使う、いくつかの方法。
7. IBM Redbooks（2006年10月）、[Migration Considerations for CICS Using CICS CM, CICS PA, and CICS IA](https://www.redbooks.ibm.com/redbooks/pdfs/sg247294.pdf#page=196)、SG24-7294-00、178〜180ページ。SOAPへの対応の経緯と、呼ばれる側・呼ぶ側の両方への対応。
8. Steve Zemblowski（2005年）、[CICS Transaction Server V3.1 Migrating from CICS V1.3](https://public.dhe.ibm.com/software/htp/cics/PDF/cics_ts_v1.3.pdf#page=2)、IBM、2ページ。V3.1の提供開始日。発表の時期は[別のIBMの資料](https://public.dhe.ibm.com/software/htp/cics/pdf/CICS_TS_V3_Bus_Value_07Apr05.pdf)による。
9. Maciej Zrobek（2016年5月16日）、[Enabling mainframe assets for API economy with z/OS Connect EE](https://www.slideshare.net/slideshow/enabling-mainframe-assets-for-api-economy-with-zos-connect-ee/77072973)、IBM Polska、スライド12〜18。二つの版の提供時期と違い。
10. Don Bagwell、David Follis（2015年1月13日）、[WebSphere Liberty z/OS Connect](https://www.ibm.com/support/pages/system/files/inline-files/WP102439_-_CHARTS_-_zOS_Connect_Presentation.pdf)、IBM、スライド4〜6、19〜20。JSONと既存のデータの形の変換。
11. Rob Crowley（2016年）、[How Bankwest Delivers Business Value through Modern RESTful APIs with Java in CICS Liberty](https://www.slideshare.net/slideshow/how-bankwest-delivers-business-value-through-modern-restful-apis-with-java-in-cics-liberty-80046282/80046282)、IBM InterConnect 2016、スライド10、23〜24、29〜33。銀行の担当者による発表。
