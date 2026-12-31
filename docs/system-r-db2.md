# 5ページのプログラムを、1行に ── System RからDB2が生まれるまで

この記事の内容は、[12ページのコミック](system-r-db2-comic.md)でも読めます。

1972年、ニューヨーク州にあるIBMのヨークタウンの研究所で、一つの研究会が開かれました[4]。CODASYL（コダシル）という団体が提案した、記録のつながりをたどる方式の専門家だったドン・チェンバリン（Don Chamberlin）は、ここで同じIBMのテッド・コッド（Ted Codd）の話を聞きます[1][4]。コッドが説いていたのは、データを表の形で扱う「関係モデル」という考え方でした[4][5]。

<figure markdown="span">
  ![夕暮れの空の下に弧を描いて伸びる、ガラス張りの低い建物](images/system-r/ibm-yorktown-research.jpg){ loading=lazy }
  <figcaption>講演の舞台となった、ニューヨーク州ヨークタウンハイツにあるIBMの研究所。2008年撮影。写真：Simon Greig（<a href="https://commons.wikimedia.org/wiki/File:IBM_Yorktown_Heights.jpg">Wikimedia Commons</a>、<a href="https://creativecommons.org/licenses/by/2.0/deed.ja">CC BY 2.0</a>、縮小して掲載）</figcaption>
</figure>

1995年に開かれた開発者の同窓会で、チェンバリンは、自分の方式で書けば5ページのプログラムになりそうな複雑な問いを、コッドが1行ほどで書いたと振り返っています[1]。この記事の題は、その回想から取りました。もっとも、5ページは本人が思い描いた分量で、1行もコッドの数学的な書き方を見たときの印象です。実際のプログラムと、SQLの行数を比べたものではありません。2012年の文章では、1行ではなく「数行」と書いています[4]。

それでも、専門家が何ページもの手順を思い浮かべる問いを、なぜごく短く書けたのでしょうか。違いを知るには、当時の現場でデータをどう探していたのかを見る必要があります。

## データへの道順を、人が書いていた時代

[前回のCICSの記事](cics-terminal-orders.md)に続き、今回は企業のデータを蓄えて引き出すデータベースの歩みをたどります。当時広く使われていたデータベースでは、記録から記録へつながりをたどる道順を、人がプログラムに書く必要がありました[1][2]。例えばIBMの主力製品IMS（アイエムエス）は、データを木の枝のような形で持っていました[1][8]。

こうした方式では、記録がどうつながり、どの順でたどれるかを知る必要がありました[2]。中での置き方を知らなくても使えるようにしたいと考えたコッドは、1970年6月に関係モデルの論文を発表しました[5]。

関係モデルでは、データを表の形で整理し、表と表は、商品番号のような共通の値を使って結び付けます[2][3][5]。つながりをたどる道順を書く代わりに、共通の値を手がかりにして必要な情報を引き出すのです。

<figure class="history-figure history-figure--pair">
<div class="hf-panel hf-panel--emu">
<p class="hf-title">道順を書く</p>
<div class="hf-layers">
<p class="hf-soft">注文1001の<wbr>記録を探す</p>
<p class="hf-soft">↓ つながる<wbr>明細へ進む</p>
<p class="hf-soft">↓ 明細から<wbr>商品の記録へ進む</p>
<p class="hf-soft">↓ 商品名と数量を<wbr>取り出す</p>
<p class="hf-soft">↓ 次の明細へ。<wbr>終わるまで繰り返す</p>
</div>
</div>
<div class="hf-panel hf-panel--new">
<p class="hf-title">欲しいものを書く</p>
<div class="hf-layers">
<p class="hf-hard"><strong>商品名と数量が<wbr>欲しい</strong><br>SELECT</p>
<p class="hf-hard"><strong>商品と明細の表を、<wbr>商品番号が<wbr>同じものどうしで<wbr>結ぶ</strong><br>FROM … JOIN … ON</p>
<p class="hf-hard"><strong>注文番号は1001</strong><br>WHERE</p>
<p class="hf-hard hf-hard--base">どうたどるかは<wbr>書かない</p>
</div>
</div>
<figcaption>図1：同じ問いを、道順で書く場合と、欲しいもので書く場合。注文1001の商品名と数量を調べる架空の例で、[1][2]を基に筆者作成。右は現在のSQLの言葉で示した。</figcaption>
</figure>

ただ、この論文を読んだ人が、すぐに理解できたわけではありませんでした。IBMのサンノゼの研究所にいたアーブ・トレイガー（Irv Traiger）は、論文を読んだ当時、自分たちには何のことか分からなかったと振り返っています[1]。チェンバリンたちも、コッドが使う数学の記号や考え方は、広く使ってもらううえで壁になると考えました[4]。

## 数学の記号から、英単語を並べる言葉へ

数学に詳しくない人でも関係モデルを使えるようにするには、どんな書き方がよいのでしょうか。この課題に取り組んだのが、チェンバリンと同僚のレイ・ボイス（Ray Boyce）でした[4]。二人はより多くの人が使える書き方を探し、まずSQUARE（スクエア）という問い合わせ用の言語を考えます[4]。

続いて1973年に二人はカリフォルニア州サンノゼの研究所へ移り、英単語を並べて書くSEQUEL（シークエル）という新しい言語を作りました[1][4]。その成果は1974年5月に発表されます[1][4][6]。

英単語を使うといっても、普段の英文で自由に質問すれば答えが返るわけではありません。二人が練習に使った例の一つである「上司より給料の高い社員を探す」という問いは、1974年の論文では6行で書かれています[4][6]。そこでは欲しい項目、対象の表、条件だけを指定し、データをどうたどるかという手順は書かない仕組みです[6]。

発表の翌月にあたる1974年6月、ともに言語を作ったボイスは亡くなりました[1]。また1977年には、SEQUELという名前が商標の問題でSQL（エスキューエル）へと縮められます[4]。商標の相手は英国の航空機会社だったと思う、とチェンバリンは語っています[1]。

こうして、データへの道順を省き、「何が欲しいか」だけを英単語で短く書き表す言葉が整いました[4][6]。しかし、人が道順を書かないのなら、コンピューターの側が効率のよい探し方を見つけなければなりません。それができなければ、遅くて実際の仕事には使えないからです。

## 探し方の手順は、機械が見積もって選ぶ

関係モデルは机上の理論にとどまらず、実際に使える仕組みとして動かせるのでしょうか。それを確かめるため、サンノゼの研究所では1973年からSystem R（システム・アール）という試作システムの研究が始まりました[3]。研究チームの人数は、多いときでも20人に届かない規模です[1]。

<figure markdown="span">
  ![白衣の男性が、ランプとダイヤルの並ぶコンピューターの操作盤に向かう白黒写真](images/system-r/ibm-system-370-145.jpg){ loading=lazy }
  <figcaption>当時の大型機の一例、IBM System/370 モデル145。スウェーデンの計算センターの写真で、System Rの開発の現場ではない。撮影者は不明（<a href="https://commons.wikimedia.org/wiki/File:IBM_System370_model_145_(1).jpg">Wikimedia Commons</a>、<a href="https://creativecommons.org/publicdomain/zero/1.0/deed.ja">CC0</a>）</figcaption>
</figure>

最初の試作品は一人で使うもので、はじめから捨てて作り直す予定になっていました[2]。計画通りそれを捨てたチームは、1975年から、多くの人が同時に使える版を作ります[2]。障害が起きても、確定した変更は残し、途中だった変更は取り消せるようにしました[2]。

大きな課題の一つは、利用者が「何が欲しいか」だけを書いた問いに対し、どう探すかを機械が決める仕組みでした[2]。System Rは、表の大きさや、本の索引のように値から場所を引く「索引」の情報をもとに、候補ごとに探す手間を見積もります[2]。その中から手間の小さい方法を選んで実行する仕組みを取り入れました[2]。

<figure markdown="span">
  ![眼鏡をかけて笑うパット・セリンジャー](images/system-r/pat-selinger-2014.jpg){ width="320" loading=lazy }
  <figcaption>探し方を見積もって選ぶ方法を、共同研究者とともに論文にまとめたパット・セリンジャー。2014年撮影。写真：Jacek Ambroziak and Sam Madden（<a href="https://commons.wikimedia.org/wiki/File:Pat_Selinger_(2014).jpg">Wikimedia Commons</a>、<a href="https://creativecommons.org/licenses/by-sa/4.0/deed.ja">CC BY-SA 4.0</a>、縮小して掲載）</figcaption>
</figure>

この方法は、研究チームのパット・セリンジャー（Pat Selinger）らが1979年に論文へまとめました[2]。いつも最速の方法を当てられるわけではありませんが、人が道順を書かずに済む土台がここで形になります[2]。

<figure class="history-figure">
<div class="hf-panel hf-panel--new">
<p class="hf-title">同じ問いを、<wbr>どう探すか</p>
<table class="hf-years hf-years--parts"><thead><tr><th scope="col">探し方</th><th scope="col">数件が<wbr>当てはまるとき<wbr>読む量の例</th><th scope="col">向いている<wbr>とき</th></tr></thead><tbody><tr><th scope="row">索引で<wbr>場所を引く</th><td><strong>索引と、<wbr>数件の記録</strong></td><td>当てはまる<wbr>記録が<wbr>少ない</td></tr><tr><th scope="row">表を<wbr>全部読む</th><td>1万件の<wbr>記録すべて</td><td>当てはまる<wbr>記録が<wbr>多い</td></tr></tbody></table>
<p class="hf-point">手間を見積もり、<wbr>小さいほうを選ぶ</p>
</div>
<figcaption>図2：同じ問いを、どう探すか。[2]を基に筆者作成。1万件のうち数件が当てはまる架空の例。表の大きさや索引の情報から見積もるので、実際の手間とずれることもある。</figcaption>
</figure>

同じころ、カリフォルニア大学バークレー校でもINGRES（イングレス）という関係モデルのデータベースが作られ、別の問い合わせ言語で動いていました[1]。IBMのマイク・ブラスゲン（Mike Blasgen）は、1975年に訪ねて実際に動くのを見たと振り返っています[1]。ただ、探し方を機械に任せる仕組みが動き出すと、思わぬ失敗も起きました。

## 同じ社員の給料が、何度も上がってしまう

System Rが選んだ探し方と、データの書き換え方の組み合わせで起きたのが、「ハロウィーン問題」です[1]。1976年か77年のハロウィーンの日に話し合われたため、この名が付きました[1]。きっかけは、「給料が25,000ドル未満の社員を10%昇給させる」という命令でした[1]。

このときSystem Rは、給料の順に並んだ索引をたどりながら給料を書き換える手順を選びました[1]。ところが給料が上がると、その社員の記録は索引の中でまだ調べていない先のほうへ移ってしまいます[1]。そのまま索引をたどり続けたため、昇給した社員が再び対象になり、同じ社員が何度も昇給してしまったのです[1]。例えば、給料が20,000ドルの社員なら、22,000ドル、24,200ドル、26,620ドルと、1回のはずの昇給が3回になり得ます。

System Rは、1977年6月から現場で順に試用されます[1][2]。社内の拠点に加え、航空機エンジンのプラット・アンド・ホイットニー、製薬のアップジョン、航空機のボーイングという社外の3社でも使われました[1][2]。当時の論文は、SQLを初めて使う人でも、最初の一度で、実用になる範囲の書き方を覚えられたと報告しています[2]。

ただし、あらゆる規模の仕事で十分に速いと証明されたわけではありません。データの多くは規模が小さく、同時に使う人数も普段は限られており、多くの表をつなぐ問いでは遅くなることもあったと論文は記しています[2]。

<figure markdown="span">
  ![赤いスイッチの付いた画面と、白と黒のキーが並ぶキーボード](images/system-r/ibm-3278-terminal.jpg){ loading=lazy }
  <figcaption>比較に使われたのは、IBMの3270系列の端末だったという[1]。写真は同じ系列の3278で、博物館の展示品。2016年撮影。写真：Marcin Wichary（<a href="https://commons.wikimedia.org/wiki/File:IBM_3278_terminal.jpg">Wikimedia Commons</a>、<a href="https://creativecommons.org/licenses/by/2.0/deed.ja">CC BY 2.0</a>、縮小して掲載）</figcaption>
</figure>

IBMの社内では、画面の表に例を書き込んで探すQBE（キュービーイー）という試作システムも、別のチームが研究していました[1]。1978年ごろ、研究部門で、System RとQBEの性能を比べる機会が設けられます[1]。並べた端末に同じ問いを入れて同時に実行キーを押し、ストップウォッチで計ったと、当時の関係者は振り返ります[1]。ある問いではQBEの側が止まってしまったとブラッド・ウェイド（Brad Wade）は言い、ブラスゲンはQBEが答えを出した問いもあったと補っています[1]。

客が帰ったあとの部屋には、西部劇にちなむ「OK牧場」の札が貼られました[1]。ただし、この比較で分かるのは、当時の二つの試作品での結果です。SQLとQBEという言葉そのものの優劣や、製品への採用がこの場で決まったとはいえません[1]。のちにQBEの考え方も別のIBM製品に取り入れられていきます[7]。では、研究所で動いたSystem Rは、製品の部門へどう引き継がれたのでしょうか。

## 注目を集める計画の陰で、試作品が選ばれる

カリフォルニア州サンタテレサの開発拠点では当時、IMSの後継も含む大きな計画であるEagle（イーグル）に期待が集まっていました[1]。1977年8月に着任したボブ・ジョールズ（Bob Jolls）が任されたのは、大型機の主力の基本ソフトMVSではなく、VMやDOSという別の基本ソフト向けのデータベースでした[1]。注目がEagleに集まったおかげで、自分たちのペースで考えられたとジョールズは振り返っています[1]。

ジョールズは検討の末、System Rを製品に使うと決めました[1]。もう一度話し合う機会が得られれば上出来だと思っていたブラスゲンは、採用の知らせに驚いたと振り返っています[1]。この仕事は予算や人員の事情でニューヨーク州エンディコットの拠点へ移り、1981年1月に中規模向けの製品であるSQL/DSとして発表されました[1][10]。

担当の仕事が移ったあと、サンタテレサのジョールズたちは、Eagleがうまくいかなかったときの代わりの案である「Plan B」を用意していました[1]。その後Eagleは中止になり、今度はジョールズたちが「いつ出せるのか」と聞かれる側になります[1]。その先にあったのが、大型機向けのデータベース製品DB2です[1]。

もっとも、System RがそのままDB2になったわけではありません。DB2は三つの流れを合わせて作られました[1]。SQLを受け取り探し方を選ぶ部分はSystem Rから、データを出し入れする部分はサンタテレサの開発部門が作っていたものから、障害からの回復などの部分はEagleから来たのです[1]。

<figure class="history-figure history-figure--pair">
<div class="hf-panel hf-panel--emu">
<p class="hf-title">SQL/DS</p>
<div class="hf-layers">
<p class="hf-soft"><strong>System R</strong><br>研究所の試作品</p>
<p class="hf-soft">↓ エンディコットの<wbr>拠点で製品にする</p>
<p class="hf-soft">↓ <strong>1981年1月に発表</strong><br>中規模向け<wbr>（当初はDOS/VSE）</p>
</div>
</div>
<div class="hf-panel hf-panel--new">
<p class="hf-title">DB2</p>
<div class="hf-layers">
<p class="hf-hard"><strong>System R</strong>から<br>SQLを受け取り、<wbr>探し方を選ぶ部分</p>
<p class="hf-hard">＋ <strong>開発部門</strong>から<br>データを<wbr>出し入れする部分</p>
<p class="hf-hard">＋ <strong>Eagle</strong>から<br>障害からの<wbr>回復などの部分</p>
<p class="hf-hard hf-hard--base">↓ <strong>1983年6月に発表</strong><br>大型機のMVS向け</p>
</div>
</div>
<figcaption>図3：試作品から、二つの製品へ。[1][7][10]を基に筆者作成。技術の流れを簡単にしたもので、プログラムの量の割合は示していない。</figcaption>
</figure>

研究所の試作品を実際の製品のどこまで使うかをめぐっては、研究所と開発部門の間で意見も分かれました[1]。三つの流れを合わせた製品は、発表してから広く届くまでにも時間がかかりました。

## 製品発表から広く届くまでの、予想を超えた難しさ

IBMは1983年6月7日にDB2を発表しました[7]。ロジャー・ミラー（Roger Miller）の回想によれば、発表前の1982年11月には6社に、1983年3月ごろには18社に先に渡したといいます[1]。しかし、先に使った顧客からは厳しい言葉も出ました[1]。

難しかったことの一つは、大型機の基本ソフトMVSの上で、限られたメモリーを使って速く動かすことでした[1]。発表時点では1984年7〜9月の一般提供を予定していましたが[7]、同年9月に限られた顧客へ届けたあと、広く提供が始まったのは1985年4月2日になります[1][8]。

新しいDB2が登場したあとも、木の枝のような形でデータを管理する従来の主力製品IMSが役目を終えたわけではありません。1983年のIBMの発表文は、今後もIMSを支え続ける方針を明記し、顧客の業務に合わせてDB2とIMSの両方を一緒に使えると説明しています[7]。

SQLを使う製品は、IBMの外でも生まれていました。のちにオラクルとなる会社は1979年、IBMのSQL/DSやDB2に先駆けて、SQLを使う「Oracle V2」を出しています[9][10]。会社を越えて使われるようになったSQLは、生みの親の当初の期待とは違うところで役立っていきます。

## 専門家の外へ向けた言葉が、思わぬところで役立った

もともとチェンバリンは、プログラミングの専門家ではない人が直接SQLを使うことを期待していました[1]。しかし、実際に大きく役立ったのは別の用途だったと、本人は1995年に振り返っています[1]。プログラムの中に組み込んで使う言葉として、また製品どうしをつなぐ共通の言葉として力を発揮したのです[1]。

利用者がSQLで書くのは「何が欲しいか」で、「どう探すか」はデータベースの側が手間を見積もって選びます[2]。この役割分担を動く試作品で示したことが、研究所の考えを製品へとつなぐ土台の一つになりました。

では、大勢が同時に使うデータベースで、同じ在庫を二人が同時に書き換えようとしたら何が起きるのでしょうか。[次回の、同時に届いた注文の話](db2-order-locks.md)では、データの食い違いを防ぎながら処理を進める仕組みを見ていきます。

[連載の目次へ戻る](ibm-mainframe-series.md)

## 参考資料

1. Paul McJones 編（1997年）、[The 1995 SQL Reunion: People, Projects, and Politics](https://mcjones.org/System_R/SQL_Reunion_95/)、SRC Technical Note 1997-018。1995年に開かれた、System RやDB2の開発者たちの同窓会の記録。講演、ハロウィーン問題、QBEとの比較、製品化の回想。
2. Donald D. Chamberlinほか（1981年10月）、[A History and Evaluation of System R](https://web.stanford.edu/class/cs245/win2020/readings/system-r-history-evaluation.pdf)、*Communications of the ACM*、24巻10号、632〜646ページ。試作の進め方、探し方の選び方、試用の結果。
3. IBM、[The relational database](https://www.ibm.com/history/relational-database)。関係モデルとSystem Rの歴史。
4. Donald D. Chamberlin（2012年）、[Early History of SQL](https://doi.org/10.1109/MAHC.2012.61)、*IEEE Annals of the History of Computing*、34巻4号、78〜82ページ。1972年の研究会、SQUARE、SEQUELの回想。
5. E. F. Codd（1970年6月）、[A Relational Model of Data for Large Shared Data Banks](https://doi.org/10.1145/362384.362685)、*Communications of the ACM*、13巻6号、377〜387ページ。
6. Donald D. Chamberlin、Raymond F. Boyce（1974年5月）、[SEQUEL: A Structured English Query Language](https://doi.org/10.1145/800296.811515)、ACM Workshop on Data Description, Access and Control、249〜264ページ。給料の問いは259ページのQ11。
7. IBM（1983年6月7日）、[DB2の発表文 283-159の転載](https://ruban.de/wp-content/uploads/2024/02/283-159-DB2-1.1.pdf)。発表日、提供の予定、IMSとの関係、QBEの取り込み。
8. Roger Miller（2011年）、[DB2 History](https://www.dbisoftware.com/db2nightshow/20110425-Z01-roger-miller.pdf#page=17)、16〜17ページ。IMSの成り立ちと、DB2の最初の版の提供日。
9. Oracle、[Introduction to Oracle Database](https://docs.oracle.com/html/E25789_01/intro.htm)。1979年の製品。
10. [*Datamation*、1981年9月号](https://bitsavers.computerhistory.org/magazines/Datamation/198109.pdf#page=166)、SQL/DSの製品紹介欄。SQL/DSの発表時期。
