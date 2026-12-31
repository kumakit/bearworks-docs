# データは無事に引っ越した。なのに、口座が見られない ── 新しくするとき、何を残すのか

2018年4月20日から22日の週末、英国の銀行TSBは、業務の大半と客のデータを、「Proteo4UK（プロテオ・フォー・ユーケー）」という新しいシステムへ移しました[2]。

英国の監督当局の発表によれば、データそのものは無事に新しいシステムへ移っていました[1]。ところが、システムは動き出してすぐに技術的な障害を起こします[1]。ネットやアプリで自分の口座を使えない客が出たうえ、電話もつながりにくくなり、店には長い列ができました[2]。

影響が及んだのは、TSBのすべての店と、520万人の客のかなりの部分にのぼります[1]。銀行がいつもの業務に戻ったのは、同じ年の12月のことです[1][2]。大切なデータは無事に移ったはずなのに、なぜ口座が見られなくなり、これほど長く混乱が続いたのでしょうか。

## 3〜4時間の停止を避けて、試さなかったこと

<figure markdown="span">
  ![赤いれんがの建物の1階に入った銀行の店舗と、通りを歩く人](images/mainframe-to-cloud/tsb-york-2020.jpg){ loading=lazy }
  <figcaption>英国ヨークにあるTSBの店舗。2020年撮影。写真：Mtaylor848（<a href="https://commons.wikimedia.org/wiki/File:TSB,_Parliament_Street,_York_(29th_August_2020).jpg">Wikimedia Commons</a>、<a href="https://creativecommons.org/licenses/by-sa/4.0/deed.ja">CC BY-SA 4.0</a>、縮小して掲載）</figcaption>
</figure>

引っ越しの背景には、この銀行の成り立ちがありました。TSBは2014年にロイズ銀行グループから分かれた銀行で、その後もロイズのシステムを借りて業務を続けていました[2]。翌2015年にスペインの銀行サバデルに買われたことで、サバデルのシステムを英国向けに作り直して移ることになったのです[2]。

一部の機能は前の年にあたる2017年から先に移していましたが、データの大部分は一つの週末にまとめて移しました[2]。監督当局の通知は、その理由を四つ挙げています[2]。少しずつ移すことの難しさ、費用、ロイズが少しずつ移す方法に消極的だという見方、そして客への影響でした[2]。

四つ目の客への影響とは、たとえばこういうことです。商品ごとなどに分けて移すと、客は自分の預金やローンを、まとめて見られなくなります[2]。

新しいシステムは、二つの計算機センターを同時に動かし、客の頼みごとを振り分ける作りになっていました[2]。はじめは本番と同じように二つを同時に動かして、多くの客が使う状態を試すつもりでした[2]。ところが、それをすると、先に移してあったATMなどが3〜4時間ほど止まってしまいます[2]。

客への迷惑を避けるため、この負荷の試験は、片方のセンターだけで行うことになりました[2]。二つのセンターは同じ設定だと考えられていたからです[2]。

しかし動き出してみると、振り分けの設定に誤りがありました[2]。片方のセンターでログインした客の次の操作が、もう片方へ送られることがあったのです[2]。そちらはログインを知らないので、「有効期限が切れました」といった表示が出ました[2]。

二つを同時に動かして試していれば、この誤りは見つかった可能性が高い、と監督当局の通知は書いています[2]。ただし、原因はこれ一つにとどまりません。通知は、設定や処理できる量、プログラムの問題に加え、計画、試験、危険の管理、委託先の管理の不備も挙げています[2]。

元のシステムへ戻る道もありませんでした[2]。契約の事情と、移した後に元のシステムを残しておける時間の短さから、元へ戻すことは実質的にできなかったためです[2]。客への補償は3270万ポンドとなり、二つの監督当局は2022年12月、合わせて4865万ポンドの制裁金を科しました[1]。

これを見ると、新しいシステムへ移すこと自体が危うく映るかもしれません。では、古い仕組みをそのまま使い続けていれば安心なのでしょうか。

## 混乱の犯人にされた、60年前の言語

2020年4月、感染症の広がりで仕事を失う人が急に増えたときのことです。米国ニュージャージー州では、失業保険の申し込みがさばききれなくなりました[3][4]。マーフィー知事は、古い大型機のシステムを挙げ、プログラム言語「COBOL（コボル）」が分かる人の助けを求めました[3][4]。

<figure markdown="span">
  ![中央に列柱の玄関がある、灰色の石造りの州議会議事堂](images/mainframe-to-cloud/new-jersey-state-house.jpg){ loading=lazy }
  <figcaption>米国ニュージャージー州の州議会議事堂。2012年撮影。写真：Niagara（<a href="https://commons.wikimedia.org/wiki/File:New_Jersey_State_House_north_panorama.jpg">Wikimedia Commons</a>、<a href="https://creativecommons.org/licenses/by-sa/3.0/deed.ja">CC BY-SA 3.0</a>、縮小して掲載）</figcaption>
</figure>

COBOLは、その時点で60年ほどの歴史がある言語でした[3]。知事の呼びかけに対し、この言語を扱える何百人もの経験者が助けに名乗り出ています[3]。

ところが、5月12日のNBCニュースの記事によると、COBOLの部分は問題なく動いていました[3]。NBCニュースが調べた時点では、志願した人がシステムの手直しに加わった証拠も見つかりませんでした[3]。州の労働局の広報担当は、呼びかけは一部のシステムの古さを強調するための「たとえ」だったと説明したのです[3]。

広報担当によれば、止まったのは3月半ばの2回と、記事の直前の日曜日の1回でした[3]。原因は、人々が使う表のウェブサイトの、処理できる量にあったようだといいます[3]。同州では6週間で、働く人の5人に1人にあたる93万人が申し込んでいました[3]。

もちろん、これは州側の説明と報道であり、独立した調査の結論ではありません。古いシステムに困り事がなかったわけでもなく、記事は、長年の予算の削減や停滞によって人も手入れも足りなくなっていたと伝えています[3]。したがって、COBOLや大型機がこの混乱にまったく関係なかったと言い切ることはできません。

古い言語を犯人にすると、ほかの場所にある原因を見落とすことがあります。では、申し込みの急増にも強いとされる新しい場所、クラウドは何が違うのでしょうか。

## 「分け合う計算機」を、クラウドはどう変えたのか

クラウドは、ネットワーク越しに計算機を借りて使う仕組みです。1台の計算機を大勢で分け合う考えなら、昔からありました。連載5本目の[VM/370の記事](ibm-vm-370.md)で取り上げた、1972年のVM/370もその一つです。

米国の国立標準技術研究所（NIST）は2011年、クラウドの特徴を五つにまとめました[5]。必要なときに人に頼まず自分で計算機を用意できることと、ネットワーク越しに使えることが最初の二つです[5]。

さらに、大勢の利用者で設備を分け合うこと、必要に応じてすばやく増やしたり減らしたりできること、そして使った量を測れることが続きます[5]。

<figure class="history-figure">
<div class="hf-panel hf-panel--new">
<p class="hf-title">クラウドの、五つの特徴</p>
<table class="hf-years hf-years--parts"><thead><tr><th scope="col">特徴</th><th scope="col">普段の言葉で<wbr>いうと</th></tr></thead><tbody><tr><th scope="row">自分で<wbr>用意</th><td>必要なときに、<wbr>人に頼まず<wbr>計算機を<wbr>用意できる</td></tr><tr><th scope="row">ネット<wbr>ワーク</th><td>ネットワークを<wbr>通じて、<wbr>いろいろな<wbr>端末で使える</td></tr><tr><th scope="row">分け合う</th><td>大勢の<wbr>利用者で<wbr><strong>同じ設備を<wbr>分け合う</strong></td></tr><tr><th scope="row">増減</th><td>混んだら<wbr>すばやく<wbr>増やし、<wbr>すいたら<wbr>減らせる</td></tr><tr><th scope="row">計量</th><td>使った量を<wbr>測れる</td></tr></tbody></table>
</div>
<figcaption>図1：クラウドの、五つの特徴。[5]の定義を、筆者が普段の言葉に言い換えた。</figcaption>
</figure>

分け合うことそのものは、新しくありません。必要なときに自分で借り、すぐに増やし、使った分を測ることまでを、一つのサービスとしてそろえたところに、クラウドの変化があります。

申し込みが急に増えたときには、計算機をすぐに増やせるこの仕組みが大きな助けになり得ます。ただし、それは、動かすシステムのほうが、計算機を増やせばその分だけ多くさばける作りになっている場合の話です。では、動かす場所が変わっても、変わらずに残るものとは何でしょうか。

## 「注文1001」がどこへ引っ越しても残る問い

会社のシステムを見直すとき、全部を一か所に移すか、まったく移さないかの、二つに一つしか道がないわけではありません。ここで架空の例として、「注文1001」という商品の注文を受ける流れを考えてみます。客から注文1001を受ける画面はクラウドに置き、注文と在庫の記録は大型機に残し、会計は別の会社のサービスを使うといった組み合わせも選べるのです。

組み合わせて動かしても、すべてを一つの場所へ移しても、同じ問いが残ります。これまでの連載で一つずつ見てきた問いです。

同じ商品に、注文1001ともう一つの注文が同時に来たら、どうさばくか。処理の途中で止まったら、どこまで戻すか。返事がないとき、客はもう一度ボタンを押してよいか。

複数のシステムをつなぐなら、問いはさらに増えます。二つのシステムの決定を、どうそろえるか。相手が止まっているとき、伝言をどう届けるか。そして、[前回の、食い違いを後から合わせる話](eventual-consistency.md)で見たように、記録がずれたら、どう見つけて直すか。

<figure class="history-figure">
<div class="hf-panel hf-panel--new">
<p class="hf-title">どこで動かしても、<wbr>残る問い</p>
<table class="hf-years hf-years--parts"><thead><tr><th scope="col">注文1001の<wbr>困り事</th><th scope="col">連載で見た<wbr>備え</th></tr></thead><tbody><tr><th scope="row">同時に2件<wbr>届いた</th><td><a style="color:#1a4fa0;text-decoration:underline" href="../db2-order-locks/">鍵をかける</a><wbr>（13本目）</td></tr><tr><th scope="row">途中で<wbr>止まった</th><td><a style="color:#1a4fa0;text-decoration:underline" href="../aries-recovery/">記録から戻す</a><wbr>（14本目）</td></tr><tr><th scope="row">返事が<wbr>来ない</th><td><a style="color:#1a4fa0;text-decoration:underline" href="../order-retry-idempotency/">同じ番号で<wbr>送り直す</a><wbr>（15本目）</td></tr><tr><th scope="row">二つの<wbr>システムに<wbr>またがる</th><td><a style="color:#1a4fa0;text-decoration:underline" href="../distributed-two-phase-commit/">そろって<wbr>決める</a><wbr>（16本目）</td></tr><tr><th scope="row">相手が<wbr>止まって<wbr>いる</th><td><a style="color:#1a4fa0;text-decoration:underline" href="../ibm-mq-messaging/">伝言を<wbr>預ける</a><wbr>（17本目）</td></tr><tr><th scope="row">記録が<wbr>ずれた</th><td><a style="color:#1a4fa0;text-decoration:underline" href="../eventual-consistency/">後から<wbr>合わせる</a><wbr>（18本目）</td></tr></tbody></table>
</div>
<figcaption>図2：どこで動かしても、残る問い。この連載の13〜18本目を基に筆者作成。</figcaption>
</figure>

クラウドのサービスが、こうした仕組みの一部を引き受けてくれることはあります。しかし、どの問いへの備えをどこまでサービス側に頼み、どこからを自分たちで担うのかは、使う側が決めることです。では、移す前に何を確かめておけばよいのでしょうか。

## 引っ越す前に、確かめておきたい四つのこと

システムを引っ越す前に確かめておきたいことを、ここでは四つに絞って整理してみます。一つ目は、データは正しく移るか、そして新しいシステムと古いシステムが出す結果を照らし合わせられるか。二つ目は、本番と同じ形、同じ量で試したか。

三つ目は、だめだったとき、どこまでなら戻れるか。四つ目は、分けて移せるかです。

<figure class="history-figure">
<div class="hf-panel hf-panel--emu">
<p class="hf-title">引っ越す前に、<wbr>確かめること</p>
<table class="hf-years hf-years--parts"><thead><tr><th scope="col">確かめること</th><th scope="col">TSBの例では</th></tr></thead><tbody><tr><th scope="row">データは<wbr>正しく<wbr>移るか</th><td><strong>移し替えは<wbr>成功</strong>。<wbr>直後に<wbr>一部で<wbr>問題も</td></tr><tr><th scope="row">本番と同じ<wbr>形と量で<wbr>試したか</th><td>負荷の試験を<wbr><strong>片方の<wbr>センターだけで<wbr>行った</strong></td></tr><tr><th scope="row">だめなら<wbr>戻れるか</th><td><strong>実質的に<wbr>戻れなかった</strong></td></tr><tr><th scope="row">分けて<wbr>移せるか</th><td>大部分を<wbr><strong>一度に<wbr>移した</strong></td></tr></tbody></table>
</div>
<figcaption>図3：引っ越す前に、確かめること。[1][2]を基に筆者作成。確かめる項目は、筆者が選んだもの。</figcaption>
</figure>

冒頭で見たTSBの引っ越しを、この四つに照らしてみます。一つ目のデータの移し替えそのものは成功しました[1][2]。ただし、移した直後には、ほかの客の明細が見えるなど、データの扱いに関わる問題が約600人に起きています[2]。二つ目では、ネットやアプリの負荷の試験を、片方のセンターだけで行いました[2]。三つ目では戻る道がなく、四つ目では、費用や客への影響などの理由から、ほぼ一度に移す道を選んでいます[2]。

では、少しずつ移せば安全かというと、そうとも言い切れません。移している間は、新旧の両方のシステムを動かし、データをそろえ続けなければならないからです。

どちらの方法にも、難しさがあります。大事なのは、選んだ方法の危険も、省いた手順の危険も、決める人の前に並べることです。TSBに関する監督当局の通知は、片方のセンターだけで試すことの危険が、見つけられも、報告もされていなかったと指摘しました[2]。

客への不便を避けようとした判断でも、その裏の危険が決める人に届かなければ、備えることはできません。

## 1964年に「変えない」と決めたもの

この連載の出発点は、第1回の[System/360の記事](ibm-system-360.md)でたどった、1964年のSystem/360でした。当時IBMは、計算機の機械の中身を機種ごとに変えながら、プログラムから見える取り決めは変えないと決めました[6]。客が、System/360の小さな機種で使っていたプログラムを使い続けながら、大きな機種へ移れるようにするためです。

<figure markdown="span">
  ![たくさんの表示灯とつまみが並ぶ操作盤と、机の形をした装置や青い箱形の装置](images/mainframe-to-cloud/system-360-model-30-museum.jpg){ loading=lazy }
  <figcaption>連載の出発点になったIBM System/360の「Model 30」。米国のコンピュータ歴史博物館の展示。2014年撮影。写真：Alexey Komarov（<a href="https://commons.wikimedia.org/wiki/File:IBM_System-360_Model_30_at_Computer_History_Museum,_Mountain_View.jpg">Wikimedia Commons</a>、<a href="https://creativecommons.org/licenses/by-sa/4.0/deed.ja">CC BY-SA 4.0</a>、縮小して掲載）</figcaption>
</figure>

もっとも、別の機種でも動くための条件や限界はありました。1401など、それより前の機種から移るには、別の仕組みも要りました[6]。それでも、仕組みを新しくするときに「何を変えないか」を先に決めたことが、この計画の要だったといえます。

19本の連載でたどってきたのは、大きな機械が移り変わる歴史ばかりではありません。注文をなくさない、二重に受けない、途中で止まっても戻せるといった、仕事を守るための約束を人が少しずつ作ってきた歴史でもあります。計算機を動かす場所が変わっても、その約束を新しい場所へ引き継ぐかどうかは、移す人が決めることです。

あなたの会社でシステムの引っ越しや作り直しが議題に上ったとき、何を変え、どの約束を残すでしょうか。動かす場所がどこであれ、仕事を守る問いへの答えを用意してから移ることが、いつもの業務を守ります。

[次の連載](japan-mainframe-series.md)では舞台を日本へ移し、日本の会社が大型機に挑んだ歴史をたどります。

[連載の目次へ戻る](ibm-mainframe-series.md)

## 参考資料

1. 英国の金融行為規制機構（FCA）（2022年12月20日）、[TSB fined £48.65m for operational resilience failings](https://www.fca.org.uk/news/press-releases/tsb-fined-48m-operational-resilience-failings)。
2. FCA（2022年12月20日）、[Final Notice: TSB Bank plc](https://www.fca.org.uk/publication/final-notices/tsb-bank-plc-2022.pdf)。引っ越しの経緯は2.1〜2.9項、一度に移した理由と戻れなかった事情は4.48〜4.52項、試験の範囲と設定の誤りは2.14項と4.180〜4.195項、データの移し替えの成功は4.4項、移した直後の問題は4.24項。
3. NBC News（2020年5月12日）、[A 'perfect storm' for chaos: Unemployment system's failures were a long time coming](https://www.nbcnews.com/business/business-news/decade-neglect-has-caught-u-s-unemployment-offices-n1205056)。
4. WHYY（2020年4月9日）、[Why N.J. wants coders fluent in a 60-year-old language in the middle of a pandemic](https://whyy.org/articles/why-n-j-wants-coders-fluent-in-a-60-year-old-language-in-the-middle-of-a-pandemic)。
5. Peter Mell、Timothy Grance（2011年9月）、[The NIST Definition of Cloud Computing](https://nvlpubs.nist.gov/nistpubs/Legacy/SP/nistspecialpublication800-145.pdf)、NIST Special Publication 800-145、2ページ。
6. この連載の1本目、[売れ筋を自ら時代遅れにしたIBM](ibm-system-360.md)と、その参考資料。
