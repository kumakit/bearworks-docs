# 「配達を保証します」を、なぜ書き換えたのか ── 相手が止まっていても伝言を預かる、IBM MQ

企業のシステムどうしが交わす伝言を途中で預かり、相手へ届けるソフトウェアがあります。IBMの「MQSeries（エムキューシリーズ、今のIBM MQ）」です。開発に加わった技術者のマユール・ラジャ（Mayur Raja）は2023年、発売前の出来事を振り返っています[1]。

ラジャの回想によると、最初の売り文句は「伝言の配達を保証する（guarantees）」になる予定でした[1]。ところが社内の法務部門と話し合った後、この売り文句は「伝言が確実に届くようにする（assures）」へと変わります[1]。最初の売り文句が載った宣伝や販売の資料は、一部を差し替えなければなりませんでした[1]。

ラジャによれば、書き換えの理由は、ディスクや、計算機を置いた拠点の故障までは、MQSeriesの力が及ばないことでした[1]。相手のプログラムが止まっていても伝言を預かる仕組みは、現場の何を楽にし、どこまでを約束できるのでしょうか。一つの売り文句の書き換えを手がかりに、この製品が生まれた経緯と、使う側に求められる備えをたどります。

## 倉庫が止まっている夜に、店の注文も止めるのか

架空の店の計算機と、倉庫の計算機のやり取りで考えてみましょう。店の計算機が注文1001を受け付け、倉庫の計算機へ出荷を頼む場面です。このとき倉庫の計算機が、夜の点検で止まっていたらどうなるでしょうか。

店の計算機から倉庫の計算機へ直接頼む方法では、相手が動いていなければその先へ進めません。倉庫から返事が来るまで店の処理を待たせるか、いったん諦めて後でやり直す手順を組むしかなくなります。倉庫の点検が、店の仕事にもそのまま響きます。

そこで二つの計算機の間に、伝言を預かる場所である「キュー」（待ち行列）を置きます。預かる役目のプログラムは「キューマネージャー」といいます。この記事では「預かり役」と呼びます。店の側の預かり役が動いていて預け入れが無事に済めば、店は出荷を頼む伝言を預けたところで次の仕事に移れます。

<figure class="history-figure">
<div class="hf-panel hf-panel--emu">
<p class="hf-title">直接頼むか、預けるか</p>
<table class="hf-years hf-years--parts"><thead><tr><th scope="col">倉庫が<wbr>止まって<wbr>いるとき</th><th scope="col">直接頼む</th><th scope="col">伝言を<wbr>預ける</th></tr></thead><tbody><tr><th scope="row">店の側</th><td>動き出すまで<wbr>待つか、<wbr>後で<wbr>やり直す</td><td>預けて<wbr><strong>次の仕事へ</strong><wbr>進む</td></tr><tr><th scope="row">伝言</th><td>受け取る<wbr>相手が<wbr>いない</td><td><strong>店の側の<wbr>預かり役が<wbr>持っておく</strong></td></tr><tr><th scope="row">倉庫が<wbr>動き<wbr>出したら</th><td>もう一度<wbr>頼む</td><td>倉庫へ送り、<wbr>取り出して<wbr>出荷を進める</td></tr></tbody></table>
<p class="hf-point">預けても、<wbr>出荷が済んだわけではない</p>
</div>
<figcaption>図1：直接頼むか、預けるか。架空の例で、[2]を基に筆者作成。店の側の預かり役は動いていて、預け入れが済んだ場合。</figcaption>
</figure>

IBMの1995年の入門書は、伝言を受け取るプログラムが、その場で動いている必要はないと説明しています[2]。3時間後でも、3週間後でも、都合のよいときに始めればよいというのです[2]。

もっとも、預けた伝言がいつまでも必ず保管されるという意味ではありません。預かり役が蓄えておける伝言の量にも、伝言ごとに設定する期限にも限りがあるからです。では、伝言を預けるという考えは、どこから来たのでしょうか。

## ウォール街で問われた「後継の製品は、どこにあるのか」

伝言を預かっておく仕組み自体は、MQSeriesが初めてではありませんでした。IBMには以前から、「TCAM（ティーキャム）」という通信用のソフトウェア製品があったからです[4]。この製品を使うと、まだつながっていない端末あての伝言を、大型機の側で待たせておくことができました[4]。

英国のハーズリー研究所の歴史をまとめた2006年の発表資料は、TCAMが証券業界で広く使われていたと述べています[3]。伝言を守るために、ディスクへ書いていたともいいます[3]。しかしIBMはその後、別の通信製品と働きが重なることや開発費を理由に、TCAMへ新しい機能を加えるのをやめることにします[3]。

同じ発表資料によれば、IBMがウォール街の顧客を訪ねた後、「TCAMの後継はどこにあるのか」という問いが上がりました[3]。この問いかけが、後のMQの誕生につながったと資料は伝えています[3]。

ただしこの資料には、発表した人の個人の見解であるとの断り書きが添えられており[3]、冒頭で紹介したラジャの回想にこの話は出てきません。MQSeriesがTCAMの正式な後継製品だったと確かめられたわけでもありません。きっかけの一つを伝える証言として読むのがよいでしょう。では実際の開発は、どのような体制で動き出したのでしょうか。

## 二隻の船の名で始まった開発と、仕様の作り直し

<figure markdown="span">
  ![長い芝生の先に、赤いれんがと白い柱の館が建つ庭](images/ibm-mq/hursley-house.jpg){ loading=lazy }
  <figcaption>英国ハーズリーにあるIBMの研究所の敷地に建つ館。2008年撮影。写真：Peter Facey（<a href="https://commons.wikimedia.org/wiki/File:Lawn_in_front_of_Hursley_House,_IBM_Hursley_Laboratory_-_geograph.org.uk_-_969049.jpg">Wikimedia Commons</a>、<a href="https://creativecommons.org/licenses/by-sa/2.0/deed.ja">CC BY-SA 2.0</a>）</figcaption>
</figure>

ラジャの回想によると、1991年8月、英国のハーズリー研究所で二つの開発チームが作られつつありました[1]。一つは、IBMの大型機で使われるOS（基本ソフト）の「MVS/ESA」向けです[1]。もう一つは、そのほかのいろいろなOSや計算機向けでした[1]。

開発中の呼び名には、二隻の船の名前が選ばれています[1]。MVS/ESA向けは、1805年のトラファルガーの海戦でネルソン提督が乗った船である「ビクトリー」でした[1]。もう一方は、1620年に英国から今の米国へ人々を運んだ船にちなむ「メイフラワー」と名付けられます[1]。

<figure markdown="span">
  ![窓が三段に並ぶ木造の軍艦の船尾と、赤い砲門の扉](images/ibm-mq/hms-victory-stern.jpg){ loading=lazy }
  <figcaption>英国ポーツマスに残る軍艦ビクトリー。大型機向けの開発の呼び名になった。2022年撮影。写真：Bongo50（<a href="https://commons.wikimedia.org/wiki/File:Stern_of_the_HMS_Victory.jpg">Wikimedia Commons</a>、<a href="https://creativecommons.org/licenses/by-sa/4.0/deed.ja">CC BY-SA 4.0</a>、縮小して掲載）</figcaption>
</figure>

はじめは金融業界向けの製品の仕様の下書きがあり、技術者たちは毎日の会議で話し合っていました[1]。始まって数週間後に米国から経験の豊かな設計者が二人加わりました[1]。やがて技術者たちは、どの業種でも使える仕様にしたほうがもうけも大きいと考え、作り直します[1]。

社内にあったプログラムも活かされました。MVS/ESA向けのチームは、データを整理して蓄えるデータベース製品の「DB2」から、障害からの復旧などに使うプログラムを移し、手を入れて使っています[1]。MQSeriesがDB2の上で動くという意味ではありません。

一方、当時の多くの会社ではIBMの製品ではない計算機も使われていました。そこでIBMは、いろいろな計算機向けに似た製品を持っていた米国の会社、システムズ・ストラテジーズ（SSI）と組みます[1][4]。その製品を一緒に改良し、MQSeriesの仲間として売り出す道を選びました[1][4]。

1993年3月30日、IBMとSSIの二社はMQSeriesの製品群を発表します[4]。ラジャの振り返りによれば、最初の版が正式に世に出たのは1993年12月です[1]。ただし、すべての計算機向けが、この月にそろって出荷されたという意味ではありません。では、預かり役は、途中で止まったときに伝言をどう守るのでしょうか。

## 取り出しても確定するまでは「仮」にしておく

ここからは現在の説明書も参考にしながら、預かり役の基本の働きをたどります。注文や出荷の頼みのように、なくしては困る伝言は、電源を切っても消えないように残す「永続メッセージ」に指定します[5]。預かり役は、その指定がある伝言を、記録（ログ）にも書いてディスクに残します[5]。

預け入れが確定していて記録が無事な限り、預かり役が途中で止まっても、動かし直したときに記録から元に戻せます[5]。では、受け取る倉庫のプログラムが伝言を取り出した直後に、出荷の予定を登録する前に止まったらどうなるでしょうか。取り出した瞬間に伝言を消してしまう作りでは、出荷が登録されないまま頼みだけが失われかねません。

そこで受け取る側は、伝言の取り出しを確定するまで「仮」のものにしておけます[6]。倉庫のプログラムが伝言を仮に取り出して出荷の予定を登録している間、ほかの係が同じ伝言を取り出すことはありません。途中で止まって取り消されれば伝言は再び取り出せる状態に戻り、確定すればキューから消えます[6]。

<figure class="history-figure">
<div class="hf-panel hf-panel--new">
<p class="hf-title">確定するまでは、<wbr>仮に取り出す</p>
<table class="hf-years hf-years--parts"><thead><tr><th scope="col">できごと</th><th scope="col">出荷の記録</th><th scope="col">伝言</th></tr></thead><tbody><tr><th scope="row">仮に<wbr>取り出す</th><td>なし</td><td>キューで<wbr><strong>取り出し中</strong></td></tr><tr><th scope="row">出荷を<wbr>登録</th><td>仮の登録</td><td>取り出し中</td></tr><tr><th scope="row">確定の前に<wbr>止まり、<wbr>取り消し</th><td><strong>取り消される</strong></td><td><strong>また<wbr>取り出せる</strong></td></tr><tr><th scope="row">止まらずに<wbr>確定</th><td><strong>残る</strong></td><td><strong>キューから<wbr>消える</strong></td></tr></tbody></table>
</div>
<figcaption>図2：確定するまでは、仮に取り出す。架空の例で、[2][6][7]を基に筆者作成。下の二つの行は、どちらか一方だけが起きる。出荷の登録と伝言の取り出しを、一緒に確定する作りの場合。</figcaption>
</figure>

このとき出荷の登録はデータベース、伝言の取り出しは預かり役の仕事です。二つを一緒に確定するには、[前回の、二つのシステムがそろって決める話](distributed-two-phase-commit.md)で扱った「二相コミット」（双方の準備を確かめてから、そろって確定する方法）のような調整が要ります[7]。対象は倉庫の中にある二つの処理に限られ、店の注文と倉庫の出荷まで丸ごと一緒に確定させるものではありません[2]。

さらに1995年の入門書は、伝言が「一度だけ」届くこともはっきりうたっています[2]。預かり役どうしが伝言を送り合う間に通信が切れても、同じ伝言を重ねて届けないようにする、という意味です。では、これで二重の出荷は起きなくなるのでしょうか。

## どこから先が、使う側の備えになるのか

預かり役が伝言を一度だけ届けても、業務の側にはまだ穴が残ります。倉庫のシステムが、出荷の登録と伝言の取り出しを別々に確定する作りだった場合を考えてみましょう。出荷の登録だけが確定した後にプログラムが止まり、取り出しが取り消されたとします。動かし直したプログラムは、同じ伝言をもう一度取り出し、出荷を二重に登録するおそれがあります。

逆に、取り出しだけが先に確定し、出荷の登録の前に止まるとどうなるでしょうか。今度は、出荷の頼みそのものが失われます。どちらも、伝言が途中で増えたり消えたりしたのではありません。二つの確定の間で止まったことが原因です。

だから倉庫の側では、二つを一緒に確定するか、[受付番号の記事](order-retry-idempotency.md)で見た受付番号のように、もう処理した頼みかどうかを見分ける備えが欠かせません。同じ穴は店の側にもあり、注文を確定した後に伝言を預ける前に止まれば、注文はあるのに倉庫への頼みがない状態になります。店の側でこれをどう防ぐかは、次の記事で扱います。

記憶装置の故障もあります。1995年の入門書は「確実な配達（Assured delivery）」という言葉に注を付けました[2]。電源を切っても消えない記憶装置に伝言が書かれた後は、無事に届くまで保管する。ただし、その記憶装置の信頼性の範囲で、という条件付きです[2]。記録も控えも失うような故障では、預けた伝言も失うことがあるのです。

故障が起きなくても、伝言が相手に渡らない場面はあります。伝言には期限を付けられ、期限が切れた伝言は捨てられます[8]。これは故障ではなく、決めたとおりの動作です。また、宛先が間違っているなどの理由で届けられない伝言は、「デッドレターキュー」という別の場所に移して残せます[9]。

<figure class="history-figure">
<div class="hf-panel hf-panel--new">
<p class="hf-title">守れることと、<wbr>別の備えが要ること</p>
<table class="hf-years hf-years--parts"><thead><tr><th scope="col">起きること</th><th scope="col">伝言は<wbr>どうなるか</th><th scope="col">別に要る<wbr>備え</th></tr></thead><tbody><tr><th scope="row">相手が<wbr>止まって<wbr>いる</th><td><strong>キューで<wbr>待つ</strong></td><td>たまった数を<wbr>見張る</td></tr><tr><th scope="row">預かり役が<wbr>止まった</th><td>永続の<wbr>伝言は<wbr><strong>記録から<wbr>戻る</strong></td><td>早く<wbr>動かし直す</td></tr><tr><th scope="row">記録も<wbr>控えも<wbr>失った</th><td><strong>失うことが<wbr>ある</strong></td><td>離れた<wbr>場所にも<wbr>控えを持つ</td></tr><tr><th scope="row">期限が<wbr>切れた</th><td><strong>捨てられる</strong></td><td>期限と、<wbr>切れたときの<wbr>扱いを<wbr>決める</td></tr><tr><th scope="row">宛先が<wbr>違う</th><td><strong>別の場所に<wbr>移して<wbr>残せる</strong></td><td>人が見て<wbr>直す手順</td></tr><tr><th scope="row">出荷の<wbr>登録だけ<wbr>確定</th><td><strong>もう一度<wbr>取り出せる</strong></td><td>一緒に<wbr>確定するか、<wbr>番号で<wbr>見分ける</td></tr><tr><th scope="row">取り出し<wbr>だけ確定</th><td><strong>消える</strong></td><td>一緒に<wbr>確定する</td></tr></tbody></table>
</div>
<figcaption>図3：守れることと、別の備えが要ること。[2][5][6][8][9]を基に筆者作成。主な場合だけを簡単にまとめた。</figcaption>
</figure>

なお、倉庫の計算機が点検などで止まっているというだけで、伝言がデッドレターキューへ移るわけではありません。宛先の間違いなどでそこへ移された伝言をだれが見て、どう直すのかは、使う側があらかじめ決めておく必要があります。

## 「預けたこと」と「相手の仕事が終わったこと」は違う

ラジャの回想では、IBMが一つの売り文句を「配達を保証する」から「確実に届くようにする」へ書き換えた理由は、ディスクや拠点の故障までは力が及ばないことでした[1]。どこまでを引き受けられるのかを言葉で区切る必要は、預かり役を使う店の側にもあります。

店の計算機が伝言を預かり役へ預けたことは、倉庫の出荷作業が終わったことを意味しません。伝言を預ければ、相手が止まっていても店の側は自分の仕事を先へ進められます。しかし注文の画面には「受け付けました」とは出せても、その段階で「出荷ずみ」と表示してはいけないのです。

伝言を預けている間、店の側には注文の記録があり、倉庫の側はまだその注文を知りません。二つのシステムの記録は、しばらく食い違ったままの状態です。この食い違いを認めたうえで後から全体を合わせる考え方は、[次回の、食い違いを後から合わせる話](eventual-consistency.md)で取り上げます。

[連載の目次へ戻る](ibm-mainframe-series.md)

## 参考資料

1. Mayur Raja（2023年）、[A personal trip down the Hursley and MQSeries memory lanes](https://community.ibm.com/community/user/blogs/mayur-raja1/2023/11/29/a-trip-down-memory-lane)、IBM Community。MVS/ESA向けの開発に加わった技術者の回想。売り文句の書き換えと、開発の経緯。
2. IBM（1995年6月、第2版）、[MQSeries: An Introduction to Messaging and Queuing](https://public.dhe.ibm.com/software/mqseries/pdf/horaa101.pdf)、GC33-0805-01、5、15、24、28ページ。
3. Andy Krasun（2006年10月26日）、[The first 35+ years of Hursley software 1958-1993 with some hardware asides, a personal account](https://apsg.bcs.org/materials/presentations/20061026krasun.pdf)、英国コンピューター協会（BCS）での発表資料、2、39ページ。TCAMの後継を求める声についての証言。
4. [SNA Perspective, Volume 14, Number 6](https://bitsavers.org/pdf/ibm/sna/SNA_Perspective/SNA_Perspective_V14N06_Jun1993.pdf)（1993年6月）、3、10ページ。TCAMの働き、IBMとSSIによる発表。
5. IBM、[IBM MQ 10.0: Message persistence](https://www.ibm.com/docs/en/ibm-mq/10.0.x?topic=messages-message-persistence)。
6. IBM、[IBM MQ 9.4: Sync point calls](https://www.ibm.com/docs/en/ibm-mq/9.4.x?topic=overview-sync-point-calls)。取り出しの確定と取り消し。
7. IBM、[IBM MQ 9.4: How consistency is maintained in IBM MQ for z/OS](https://www.ibm.com/docs/en/ibm-mq/9.4.x?topic=zos-how-consistency-is-maintained-in-mq)。
8. IBM、[IBM MQ 9.3: Expired messages on z/OS](https://www.ibm.com/docs/en/ibm-mq/9.3.x?topic=mqmd-expired-messages-zos)。
9. IBM、[IBM MQ 9.3: Dead-letter queue considerations](https://www.ibm.com/docs/en/ibm-mq/9.3.x?topic=troubleshooting-dead-letter-queue-considerations)。
