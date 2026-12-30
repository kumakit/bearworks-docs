# 空いていた8ビットは、もう使われていた ── 24ビットから31ビット、64ビットへ。古いプログラムを動かしたまま広げるまで

この記事の内容は、[12ページのコミック](ibm-addressing-modes-comic.md)でも読めます。

「後悔している決定はありますか」。2007年9月、聞き取りでそう問われたフレデリック・ブルックス（Frederick P. Brooks Jr.）は、2つの決定を挙げました[1]。IBMの大型コンピュータの系列[System/360](ibm-system-360.md)で、設計と開発を率いた一人です。

<figure markdown="span">
  ![眼鏡をかけたスーツ姿の年配の男性が、演台のそばで身ぶりを交えて話している](images/ibm-addressing/fred-brooks-2007.jpg){ loading=lazy }
  <figcaption>フレデリック・ブルックス。聞き取りから約2か月後の2007年11月、ベルリンでの講演。写真：sd&amp;m（<a href="https://commons.wikimedia.org/wiki/File:Fred_Brooks.jpg">Wikimedia Commons</a>、<a href="https://creativecommons.org/licenses/by-sa/3.0/deed.ja">CC BY-SA 3.0</a>、上下を切り抜き、縮小して掲載）</figcaption>
</figure>

1つ目は、周辺機器とデータをやり取りする「入出力の制御」で、番地の大きさを抑えたことです[1]。番地とは、メモリの中の場所を示す番号のこと。いずれ足りなくなると分かっていましたが、先々に備える費用をまかなう方法が見つからなかったといいます[1]。

もう1つは、プログラムの別の部分へ移るときに、戻り先の番地を残しておく命令です。番地を入れる欄の一部に別の情報も入れたため、のちに番地を広げるときの妨げになりました。こちらは単なる見落としだった、とブルックスは振り返っています[1]。

どちらも、番地を広げる日に関わる話でした。System/360の設計者たちは、その日にどこまで備え、何を見落としたのでしょうか。

## 当時としては、十分に広い部屋だった

System/360の番地は24ビットです[2]。ビットは0か1を表す1桁のことで、24桁あれば約1,677万通りの番号を作れます。1つの番号が1バイト（文字1つほどのデータ）を指すので、番地で表せる範囲は16 MiBになります[2][4]。

これは、当時としては広い範囲でした。最初の機種群で最大のModel 75でも、積めるメモリは1 MiBまでです[4]。番地で表せる範囲と、実際に積むメモリの量は別のもので、範囲のほうにはまだ大きな余裕がありました。

<figure markdown="span">
  ![上から見下ろした計算機室。操作盤のある大きな中央処理装置を、背の高い装置が囲む](images/ibm-addressing/waterloo-system-360-75-1968.jpg){ loading=lazy }
  <figcaption>System/360 Model 75を置いた計算機室。手前の札に「Central Processing Unit（中央処理装置）」とある。カナダのウォータールー大学、1968年。写真：University of Waterloo, Central Photographic、同大学アーカイブズ所蔵（<a href="https://commons.wikimedia.org/wiki/File:Waterloo-IBM-System-360model75.jpg">Wikimedia Commons</a>、パブリックドメイン、フィルムの縁を切り落として掲載）</figcaption>
</figure>

広げる備えもありました。番地の計算には、CPU（計算装置）の中にある「レジスタ」という小さな記憶場所を使います。このレジスタは、はじめから32ビットの幅がありました。設計に携わったリチャード・ケース（Richard P. Case）とアンドリス・パデグス（Andris Padegs）は1978年の論文で、番地の計算の仕組みは、いずれ必要になる拡張を見込んだものだったと説明しています[3]。

備えのない部分もありました。急ぎの用件で処理に割って入る「割り込み」の仕組みと、入出力を指示する形式です。2人は、ここに広げる余地がないことを1962年には知っていたと書いています。それでも、目先の費用と性能への影響を重く見ました[3]。

番地の計算には備えがあった。それなのに、いざ広げようとすると苦労することになります。

## 残りの8ビットには、もう役目があった

32ビットの欄に24ビットの番地を入れると、先頭の8ビットが残ります。番地としては使わない場所です。ところが、この8ビットは空き地ではありませんでした。

ブルックスが見落としと呼んだ命令が、その一例です。戻り先の番地を24ビットに入れ、残りの8ビットには、命令の長さを示す符号や、直前の計算や比較の結果を示す「条件コード」などを収めます[7][12]。この使い方は、IBMがSystem/360の命令の仕様として定めていたものです[7]。

ソフトウェアも、この場所を使いました。コンピュータ全体を管理する基本ソフトであるOSや、コンパイラ（人が書いたプログラムを機械の命令に翻訳するソフト）が作ったプログラムです。余ったビットに、処理を制御するための情報を入れていました[3][4]。

<figure class="history-figure">
<div class="hf-panel hf-panel--new">
<p class="hf-title">32ビットの欄に、<wbr>24ビットの番地を入れると</p>
<div class="hf-bits hf-bits--scale" aria-hidden="true"><p>8ビット</p><p>24ビット</p></div>
<div class="hf-bitrow"><p class="hf-label">番地の<wbr>計算では</p><div class="hf-bits"><p class="hf-bit--free">使わない</p><p class="hf-bit--addr">番地</p></div></div>
<div class="hf-bitrow"><p class="hf-label">戻り先を残す<wbr>命令では</p><div class="hf-bits"><p class="hf-bit--used"><strong>命令長<wbr>コード、<wbr>条件<wbr>コード<wbr>など</strong></p><p class="hf-bit--addr">戻り先の番地</p></div></div>
<div class="hf-bitrow"><p class="hf-label">OSなどの<wbr>ソフトウェアでは</p><div class="hf-bits"><p class="hf-bit--used"><strong>制御の<wbr>ための<wbr>情報</strong></p><p class="hf-bit--addr">番地</p></div></div>
<p class="hf-point">番地としては空いていても、<wbr>別の役目があった</p>
</div>
<figcaption>図1：番地に使わない8ビットの使われ方。[3][5][7][12]を基に筆者作成。戻り先を残す命令では、ほかにプログラムマスク（計算の異常を通知するかどうかの設定）も入る。左が先頭（上位）のビット。ソフトウェアの使い方は代表的な形で、入れる情報はプログラムによって異なる。</figcaption>
</figure>

番地の計算では先頭の8ビットが無視されるので、別の情報が入っていても困りません[5]。制御のための情報を、番地と同じ欄に収められる利点もあります。困るのは、この8ビットを番地として使おうとしたときです。

## 仕事ごとに部屋を用意しても、手狭になる

その日は、予想より早く近づいてきました。技術の進歩で値段が下がり、メモリの容量は1960年代の見通しより速く増えていきます。後継の系列であるSystem/370を計画するころには、24ビットの番地をいずれ広げなければならないことが、はっきりしていました[4]。

ただ、広げる作業は当初の想定より難しいものでした。OSも、コンパイラが作ったプログラムも、先頭の8ビットを別の目的に使っています。番地として使うには、大幅な手直しが必要だったのです[3][4]。

一方、プログラムの側から見た範囲も窮屈になっていきます。[前回の記事](ibm-mvs.md)で取り上げたOS「MVS」は、プログラムが使える番地の範囲である「アドレス空間」を、仕事ごとに用意しました。いわば、仕事ごとに1部屋を割り当てる方式です。ただし、1部屋の広さは16 MiBです。その中には、どの部屋からも参照できる共通の部分や、OSが使う部分もあり、丸ごと1つの仕事に使えるわけではありません[8]。

OSも業務のプログラムも、年を追って大きくなりました。大きなソフトウェアを別の部屋に分ける工夫も加わりましたが、それでも足りません[5]。部屋の数を増やすだけでなく、1部屋を広げる必要が出てきました。

## 32ではなく、31を選んだ理由

欄が32ビットあるのなら、番地も32ビットにすればよさそうです。実際、System/360のModel 67は、プログラムから見える番地に32ビットを使えました[4]。しかし、System/370で仮想記憶（実際より広いメモリがあるように見せる仕組み）を使うOSは、それまでのOSを発展させたもので、32ビットの番地には対応できませんでした[4]。

IBMは1981年10月、「370-XA」と呼ぶ新しい仕様を発表します[9]。1983年に提供されたこの仕様で採用したのは、32ビットではなく31ビットの番地でした[5][8]。

なぜ1ビット少ないのか。パデグスは1983年の論文で、欄の先頭の1ビットを、制御のために残したと説明しています[5]。32ビットなら範囲は4 GiBになり、31ビットの2倍です。それでも、制御用のビットが扱いにくくなる不便には見合わないと判断しました[5]。

もう1つの課題は、古いプログラムとの共存でした。System/370では、番地の計算で先頭の8ビットを無視していました。そこをいつも0にしておくよう、プログラムに守らせる仕組みもなく、何が入っているか分かりません[5]。そのまま31ビットの番地として読めば、別の場所を指してしまうおそれがあります。

そこで370-XAは、24ビットと31ビットの2つの読み方を用意し、切り替えて使うことにしました。この読み方を「アドレッシングモード」と呼びます。いまどちらで読んでいるかは、CPUが実行の状態を記録する場所（PSW）の1ビットで示します[5][12]。

切り替える方法の一つが、専用の分岐命令です。行き先の番地を入れた欄の先頭1ビットに、行き先での読み方を書いておきます[5][12]。残しておいた1ビットが、ここで役に立ちます。

<figure class="history-figure history-figure--pair">
<div class="hf-panel hf-panel--new">
<p class="hf-title">いまの読み方は、<wbr>CPUの記録が決める</p>
<div class="hf-bitrow"><p class="hf-label">24ビットで読むとき</p><div class="hf-bits hf-bits--mode"><p class="hf-bit--used"><strong>0</strong></p><p class="hf-bit--addr">次に実行する命令の番地</p></div></div>
<div class="hf-bitrow"><p class="hf-label">31ビットで読むとき</p><div class="hf-bits hf-bits--mode"><p class="hf-bit--used"><strong>1</strong></p><p class="hf-bit--addr">次に実行する命令の番地</p></div></div>
<p class="hf-text">先頭の1ビットが、<wbr>読み方の印になる</p>
<p class="hf-note">370-XAのCPUの記録（PSW）の<wbr>右半分を示した。<wbr>データの番地が、<wbr>自分で読み方を<wbr>決めるわけではない</p>
</div>
<div class="hf-panel hf-panel--emu">
<p class="hf-title">呼び出すときに、<wbr>切り替える</p>
<div class="hf-item"><div class="hf-pic"><img src="../images/ibm-mvs-figures/stock.webp" width="412" height="337" alt="" loading="lazy"></div><p class="hf-label">在庫集計（31ビット）</p><div class="hf-arrow" aria-hidden="true"></div></div>
<div class="hf-item"><p class="hf-core">分岐命令で<wbr>「24」に切り替え</p><div class="hf-arrow" aria-hidden="true"></div></div>
<div class="hf-item"><div class="hf-pic"><img src="../images/ibm-mvs-figures/payroll.webp" width="376" height="362" alt="" loading="lazy"></div><p class="hf-label">給与計算（24ビット）</p><div class="hf-arrow" aria-hidden="true"></div></div>
<div class="hf-item"><p class="hf-core">「31」に戻して<wbr>在庫集計へ帰る</p></div>
</div>
<figcaption>図2：1ビットを、読み方の切り替えに使う。[5][12]を基に筆者作成。呼び出しの流れは仮の例。行きはBASSMという命令で戻り先と元の読み方を保存し、帰りはBSMという命令で元に戻る。両方のプログラムが切り替えに対応している場合を示した。絵はAIで生成したイメージで、実物の再現ではない。</figcaption>
</figure>

呼び出し方と戻り方を整えれば、24ビットのプログラムと31ビットのプログラムを組み合わせて使えます。すべてを一度に書き換えなくても、少しずつ新しい読み方へ移れるようになりました[5][12]。1部屋の広さは2 GiBと、それまでの128倍になりました[8]。

## 古い住人に渡す荷物は、手の届く棚に

共存には、気をつけることもありました。仮の例で考えてみます。同じ部屋の中で、給与計算は従来どおり24ビットで動き、在庫集計は31ビットに対応して、広い範囲にデータを置いているとします。行き来するときに読み方を切り替える用意も、整えてあります。

在庫集計が給与計算を呼び出し、データの置き場所を番地で伝えるとしましょう。そのデータが16 MiB以上の位置にあると、給与計算は正しく読めません。24ビットでは、そこの番地を表せないからです。

このため、24ビットのプログラムが直接読むデータも、それを伝えるための番地の一覧も、16 MiB未満の範囲に置く必要があります[11][12]。この境目は「ライン」と呼ばれるようになりました[10]。

古いプログラムは、古い読み方のまま動き続けます。その代わり、荷物を手の届く棚に置いて渡すという、新しい気配りが必要になりました。プログラムがどの読み方に対応するかを示す「AMODE」という属性は、今も使われています[11]。

## 次の限界には、早めに手を打つ

2 GiBに広がった範囲にも、やがて限界が見えてきます。

まず、機械に積むメモリです。1990年代の仕様「ESA/390」では、主記憶（CPUが直接読み書きするメモリ）の上限は2 GiBでした。それを超える分は「拡張記憶」という別の記憶で補っていましたが、プログラムが主記憶と同じように直接読み書きできるものではありません[6]。1部屋の広さも、2 GiBのままです。

設計者たちの論文によると、IBMは1996年の初めに、64ビットへの拡張が必要だと判断しました[6]。遠くない将来、より大きな主記憶とアドレス空間が必要になると見たためです。他社にはすでに64ビットの製品があり、IBMが先頭を走っていたわけではありません[6]。新しい仕様「z/Architecture」の発表は、2000年10月でした[6]。

<figure markdown="span">
  ![「IBM」と「System z9」の文字がある、黒い大きな箱形のコンピュータの正面](images/ibm-addressing/ibm-system-z9-2007.jpg){ width="420" loading=lazy }
  <figcaption>64ビットの番地を使えるIBMの大型機、System z9。2000年の発表時の機種ではなく、後の世代にあたる。2007年7月撮影。写真：Richard Hilber（<a href="https://commons.wikimedia.org/wiki/File:IBM_System_Z9_(type_2094_front).jpg">Wikimedia Commons</a>、パブリックドメイン、縮小して掲載）</figcaption>
</figure>

実は1980年代後半にも、既存の2種類のレジスタを組み合わせて、48ビットの番地を作る案がありました。処理を切り替えるときに、保存しておく情報を増やさずに済む利点があります。しかし、レジスタの片方を本来の役目に使う場面では、2 GiBを超える場所に手が届きません。他社の64ビットにも及ばず、この案は見送られました[6]。

64ビット化で最も重んじたのは、業務のプログラムをそのまま動かせることでした[6]。24、31、64ビットの読み方が並び、古いプログラムは古い読み方で動きます[8]。一方、機械を直接管理するOSの中核は、新しい仕様に合わせた変更が必要でした[6]。

<figure class="history-figure">
<div class="hf-panel hf-panel--new">
<p class="hf-title">1つの部屋（アドレス空間）を、<wbr>上へ広げる</p>
<div class="hf-tower">
<p class="hf-mark">16 EiB</p>
<div class="hf-floor hf-floor--64"><p class="hf-label">64ビットで届く範囲</p><p class="hf-text">z/OSでは、<wbr>主にデータを置く場所</p></div>
<p class="hf-mark hf-mark--thin">4 GiB</p>
<div class="hf-floor hf-floor--gap"><p class="hf-text">ふつうの利用者用の<wbr>領域とは、<wbr>分けられた範囲</p></div>
<p class="hf-mark hf-mark--line">2 GiB<strong>「バー」</strong></p>
<div class="hf-floor hf-floor--31"><div class="hf-pic"><img src="../images/ibm-mvs-figures/stock.webp" width="412" height="337" alt="" loading="lazy"></div><p class="hf-label">31ビットで届く範囲</p></div>
<p class="hf-mark hf-mark--line">16 MiB<strong>「ライン」</strong></p>
<div class="hf-floor hf-floor--24"><div class="hf-pic"><img src="../images/ibm-mvs-figures/payroll.webp" width="376" height="362" alt="" loading="lazy"></div><p class="hf-label">24ビットで届く範囲</p></div>
<p class="hf-mark">0</p>
</div>
<p class="hf-point">古い範囲を下に残し、<wbr>その上に継ぎ足した</p>
</div>
<figcaption>図3：ラインとバー。[8][10]を基に筆者作成。高さは実際の比率と異なる。31ビットと64ビットの読み方では、それより下の範囲にも届く。ここでは2 GiBの境目をバーと呼ぶ。2 GiBから4 GiBまでの範囲をバーと呼ぶ資料もある。番地の範囲であり、積めるメモリの量ではない。絵はAIで生成したイメージで、実物の再現ではない。</figcaption>
</figure>

2 GiBの境目は「バー」と呼ばれます[10]。MVSの流れをくむOS「z/OS」の資料では、バーより上はデータを置く場所と説明されています[10]。64ビットで表せる範囲は16 EiBに及びますが、これは番地の上での広さです。それだけのメモリを積めるという意味ではありません。

## 空けておくだけでは、余地にならない

IBMの設計者たちは、先を見ていなかったわけではありません。番地の計算に使うレジスタには、はじめから32ビットの幅がありました[3]。

それでも簡単に広げられなかったのは、残りの8ビットに、命令の仕様やソフトウェアの中で別の役目があり、そこがいつも0とは限らなかったためです[3][5][7]。番地としては空いていても、ほかの目的にはもう使われていました。

しかも、その役目の一部はIBM自身が決めたものでした。ある目的には使っていない場所が、別の目的には欠かせなくなる。似たことは、身近な仕事でも起こります。

表計算の管理表に「将来用」の列を空けておいたら、いつの間にか誰かのメモで埋まっていた。業務システムの予備の欄に、部署ごとの目印が入っていた。いざ本来の目的で使おうとすると、まず中身を調べるところから始めなければなりません。

将来の余地を残すには、場所を空けておくことに加えて、そこに何を入れてよいかを決め、守られているかを確かめる仕組みも要るのではないでしょうか。

ここまで見てきたのは、1つのOSの中で、部屋を分け、広げる話でした。次は、1台の機械そのものを複数の区画に分けます。続きは[LPARとz/VMの記事](ibm-lpar-zvm.md)でたどります。

[連載の目次へ戻る](ibm-mainframe-series.md)

## 参考資料

1. Computer History Museum（2007年9月16日）、[Oral History of Fred Brooks](https://archive.computerhistory.org/resources/access/text/2012/11/102658255-05-01-acc.pdf#page=25)、X4146.2008、24〜26、35ページ。本人の回想。
2. G. M. Amdahl、G. A. Blaauw、F. P. Brooks Jr.（1964年）、[Architecture of the IBM System/360](https://cpb-us-w2.wpmucdn.com/sites.gatech.edu/dist/8/175/files/2015/08/IBM-360.pdf)、IBM Journal of Research and Development 8巻2号、87〜101ページ。設計者の論文。
3. R. P. Case、A. Padegs（1978年）、[Architecture of the IBM System/370](https://doi.org/10.1145/359327.359337)、Communications of the ACM 21巻1号、73〜96ページ。再録版の830〜831ページを参照。
4. A. Padegs（1981年）、[System/360 and Beyond](https://www.ece.ucdavis.edu/~vojin/CLASSES/EEC272/S2005/Papers/Padegs-IBM360-sep81.pdf)、IBM Journal of Research and Development 25巻5号、377〜390ページ（主に378、380、384ページを参照）。
5. A. Padegs（1983年）、[System/370 Extended Architecture: Design Considerations](https://static.aminer.org/pdf/PDF/000/342/960/trace_recovery_in_multi_processing_systems_architectural_considerations.pdf)、IBM Journal of Research and Development 27巻3号、198〜205ページ（31ビットの選択は201〜202ページ）。
6. K. E. Plambeckほか（2002年）、[Development and attributes of z/Architecture](https://www.cl.cam.ac.uk/teaching/0607/CompArch/ibm-z-plambeck.pdf)、IBM Journal of Research and Development 46巻4/5号、367〜379ページ（主に367〜371ページを参照）。
7. IBM（1970年11月）、[IBM System/360 Principles of Operation](https://vtda.org/docs/computing/IBM/Mainframe/Hardware/System/GA22-6821-8_System360PrinciplesOperation_Nov70.pdf#page=80)、GA22-6821-8、66ページ。
8. IBM、[Introduction to the New Mainframe: z/OS Basics](https://public.dhe.ibm.com/systems/z/z_coursematerials/zosintro/zTextbook.pdf)、第3章、84〜85、96〜101ページ。
9. IBM、[VM 50th Anniversary](https://www.ibm.com/support/pages/zvm/history/50th/)。1981年10月の発表の紹介。
10. IBM、[What is the 64-bit address space?](https://www.ibm.com/docs/en/zos/2.5.0?topic=u6bas-what-is-64-bit-address-space)。ラインとバーの説明。
11. IBM、[Storage and its addressability](https://www.ibm.com/docs/en/cobol-zos/6.4.0?topic=data-storage-its-addressability)。COBOLプログラムのAMODEと、データの置き場所。
12. IBM、[z/OS V1R11.0 MVS Assembler Services Guide](https://publibfp.boulder.ibm.com/epubs/pdf/iea2a690.pdf#page=93)、第5章、5-3〜5-5、5-20〜5-25ページ。
