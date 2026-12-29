# 見つかった抜け穴は直す、と約束したIBM ── MVSとアドレス空間、「うっかり」への備えから意図的な侵害への備えへ

この記事の内容は、[12ページのコミック](ibm-mvs-comic.md)でも読めます。

学生に呼ばれた職員が、言われたとおりにEnterキーを押します。すると、大型コンピュータのOS（コンピュータ全体を管理する基本ソフト）が止まってしまいました[4]。

米国のイリノイ大学シカゴサークル校で計算センターの副責任者の一人だったバリー・シュレーガー（Barry Schrager）が、2012年に振り返った出来事です[4]。学生たちは、OSのプログラムの一部を上書きして止める方法を考え出していました。1、2度これを経験したあと、職員は学生と取り決めを結びます。実際に止めなくても、その方法が通用するかどうかを職員が調べて答える、というものでした[4]。

当時のOSには、利用者のプログラムが守りをすり抜けられる「抜け穴」が残っていました[3]。IBMはのちに、許可のないプログラムがメモリの保護やパスワードの確認をすり抜けたり、強い権限を手に入れたりできることを、OSの「保全性」の問題と定めます[1]。この記事でいう抜け穴は、こうした問題のことです。

当時のOSは、利用者のどこまでの行動を想定していたのでしょうか。そしてIBMは、見つかった穴にどう向き合ったのでしょうか。

## 「うっかり」には備えても、悪意までは防ぎ切れない

このとき動いていたのは「OS/MVT」です[4]。IBMの主力の大型コンピュータ[System/360](ibm-system-360.md)向けのOSで、1台のメモリを複数の仕事で分け合って使います[3]。

<figure markdown="span">
  ![スイッチと表示灯の並ぶ大きな操作盤の横で、男性が口元に手を当てて立つ。奥に磁気テープ装置が並ぶ](images/ibm-mvs/laval-system-360-1972.jpg){ loading=lazy }
  <figcaption>当時の大学の計算センターの様子。System/360の操作盤と、奥に並ぶ磁気テープ装置。カナダのラバル大学、1972年9月撮影。写真：Yves Tessier、ラバル大学所蔵（<a href="https://commons.wikimedia.org/wiki/File:Ordinateurs_centraux_348-3-006.jpg">Wikimedia Commons</a>、<a href="https://creativecommons.org/licenses/by-sa/4.0/deed.ja">CC BY-SA 4.0</a>、縮小して掲載）</figcaption>
</figure>

米国の国立標準局（NBS）が1976年にまとめた報告書によると、OS/MVTは、利用者がうっかり起こす誤りからシステムを守る考え方で作られていました[3]。わざと壊そうとする人を防ぎ切ることは、設計の目標に入っていなかったのです[3]。

その考え方は、メモリの守り方に表れています。標準のOS/MVTには、ほかの仕事が使うメモリへの書き込みを防ぐ仕組みがありました。一方、読み取りを防ぐ機能は使っていませんでした[3]。

仮に、給与計算と在庫集計を同じコンピュータで動かしているとします。給与計算のデータがメモリに載っている間は、別のプログラムにその中身を読まれるおそれがありました[3]。独自にOSを改造して、守りを強めた顧客もいます[3]。

## IBMも顧客も、動き始めていた

心配する声は、早くからありました。NBSの報告書は、IBMの利用者団体「SHARE」の委員会が、1964年の時点でデータの安全に懸念を示していたと伝えています[3]。

1972年になると、IBMと顧客の双方に動きが出ます。春には、IBM会長のT・ビンセント・リアソン（T. Vincent Learson）が、約4,000万ドルを投じる安全性の研究・開発計画を公表しました[10]。

同じ年の12月には、SHAREの会合で、シュレーガーらがデータを守る方法を調べ始めます[5]。大学、計算サービス会社、企業、国防関係と、集まった人の立場はさまざまでした。必要なものが違うため、要望のすべてはそろいません。それでも、参加者のなかにOS/MVTの安全性に満足している人はいませんでした。守る機能をOSに組み込むこと、利用者が本人かどうかを確かめることなどでは、意見が一致しています[5]。

## 新規と変更で、200万行近く

そのころIBMでは、新しいOSの開発が進んでいました。「MVS」の名で知られることになる、OS/VS2 Release 2です[2]。

1971年、社内の検討チームがMVSの開発を提案しました[6]。これに加わったアラン・シェア（Allan L. Scherr）が、1974年の出荷まで開発全体を率います[6]。シェアの略歴によれば、300万行を超える既存のプログラムを土台に、新しく書いた行と変更した行は合わせて200万行近くに上りました[6]。

<figure markdown="span">
  ![「370」の表示がある操作盤の前で、男性がタイプライター型の操作卓に向かう](images/ibm-mvs/laval-system-370-1972.jpg){ loading=lazy }
  <figcaption>MVSが対象としたSystem/370の系列の1台。操作卓は、画面ではなく紙に印字する方式だった。ラバル大学、1972年9月撮影。写真：Yves Tessier、ラバル大学所蔵（<a href="https://commons.wikimedia.org/wiki/File:Ordinateurs_centraux_348-1-004.jpg">Wikimedia Commons</a>、<a href="https://creativecommons.org/licenses/by-sa/4.0/deed.ja">CC BY-SA 4.0</a>、縮小して掲載）</figcaption>
</figure>

目的は、安全性を高めることだけではありません。シェアは1973年の論文で、対話しながら使う処理やデータベースなど、性質の違う多くの仕事を同時に動かすことも設計の狙いに挙げています[7]。

IBMは1973年2月にRelease 2を発表し、1974年8月に提供を始めました[11]。VMの歴史をまとめたメリンダ・ヴァリアン（Melinda Varian）は、試作機が足りないなか、[前回の記事](ibm-vm-370.md)で紹介した「CP-67」を改造して作った仮想マシンが、MVSの開発を支えたと評価しています[13]。

## 仕事ごとに、同じ番地を使える部屋を用意する

では、中身は何が変わったのでしょうか。鍵になるのは、[System/370の記事](ibm-system-370.md)で取り上げた「仮想記憶」です。実際より広いメモリがあるように見せる仕組みで、プログラムが使う番地と、データの実際の置き場所を切り離します。

OS/VS2の最初の版（Release 1）は、「SVS」と呼ばれます。SVSが用意した仮想の番地の範囲は、16 MiB分が1つだけでした[2]。複数の仕事は、その中の区画を分け合います。この時点で、ふつうのプログラムがほかの仕事の区画を直接読み書きできないようにする仕組みも備わっていました[12]。

MVSは、この16 MiBの範囲を仕事ごとに用意しました。プログラムが使えるこの番地の範囲を「アドレス空間」と呼びます。その中には、仕事ごとの専用の領域のほかに、OSが使う部分や、どの仕事からも同じ番地で指せる共通の部分もあります[2][7]。

1つの大部屋を仕切って使う方式から、仕事ごとに部屋を持ち、一部だけを共用する方式に変わったわけです。

<figure class="history-figure history-figure--pair">
<div class="hf-panel hf-panel--emu">
<p class="hf-title">SVS<br>1つの大部屋を、<wbr>仕切って使う</p>
<div class="hf-frame hf-room">
<p class="hf-label">16 MiBの番地の範囲（1つだけ）</p>
<div class="hf-cols hf-cols--2 hf-split"><div class="hf-item"><div class="hf-pic"><img src="../images/ibm-mvs-figures/payroll.webp" width="376" height="362" alt="" loading="lazy"></div><p class="hf-label">給与計算</p></div><div class="hf-item"><div class="hf-pic"><img src="../images/ibm-mvs-figures/stock.webp" width="412" height="337" alt="" loading="lazy"></div><p class="hf-label">在庫集計</p></div></div>
<div class="hf-band">OSと共通の部分</div>
</div>
<p class="hf-note">仕切りには保護があり、<wbr>ふつうの仕事は<wbr>隣を読み書きできない</p>
</div>
<div class="hf-panel hf-panel--new">
<p class="hf-title">MVS<br>仕事ごとに、<wbr>部屋を持つ</p>
<div class="hf-cols hf-cols--2">
<div class="hf-frame hf-room"><p class="hf-label">16 MiBの<wbr>範囲</p><div class="hf-item"><div class="hf-pic"><img src="../images/ibm-mvs-figures/payroll.webp" width="376" height="362" alt="" loading="lazy"></div><p class="hf-label">給与計算</p></div></div>
<div class="hf-frame hf-room"><p class="hf-label">16 MiBの<wbr>範囲</p><div class="hf-item"><div class="hf-pic"><img src="../images/ibm-mvs-figures/stock.webp" width="412" height="337" alt="" loading="lazy"></div><p class="hf-label">在庫集計</p></div></div>
</div>
<div class="hf-band hf-shared">OSと共通の部分<span>どの部屋からも、同じものを参照する</span></div>
<p class="hf-note">どちらの部屋でも、<wbr>同じ番地を使える</p>
</div>
<figcaption>図1：1つの範囲を分け合うSVSと、仕事ごとに範囲を持つMVS。[2][7][12]を基に筆者作成。16 MiBには、OSと共通の部分も含まれる。領域の大きさや並び順は、実際とは異なる。絵はAIで生成したイメージで、実物の再現ではない。</figcaption>
</figure>

専用の領域なら、同じ番地を使ってもぶつかりません。たとえば給与計算と在庫集計が、それぞれの専用の領域で、どちらも `0x200000` という番地を使うとします。MVSは仕事ごとに番地の変換表を持っているので、同じ番地でも、実際のメモリでは別々の場所に届きます[9][15]。

<figure class="history-figure">
<div class="hf-panel hf-panel--new">
<p class="hf-title">同じ番地を<wbr>指定しても</p>
<div class="hf-cols hf-cols--2 hf-branch"><div class="hf-item">
<div class="hf-pic"><img src="../images/ibm-mvs-figures/payroll.webp" width="376" height="362" alt="" loading="lazy"></div><p class="hf-label">給与計算</p>
<p class="hf-core">0x200000</p><div class="hf-arrow" aria-hidden="true"></div>
<p class="hf-text hf-table"><strong>給与計算の<wbr>変換表</strong></p><div class="hf-arrow" aria-hidden="true"></div>
</div><div class="hf-item">
<div class="hf-pic"><img src="../images/ibm-mvs-figures/stock.webp" width="412" height="337" alt="" loading="lazy"></div><p class="hf-label">在庫集計</p>
<p class="hf-core">0x200000</p><div class="hf-arrow" aria-hidden="true"></div>
<p class="hf-text hf-table"><strong>在庫集計の<wbr>変換表</strong></p><div class="hf-arrow" aria-hidden="true"></div>
</div></div>
<div class="hf-frame hf-room">
<p class="hf-label">実際のメモリ（みんなで共有）</p>
<div class="hf-cols hf-cols--2 hf-cells"><p class="hf-cell hf-cell--a"><strong>給与の<wbr>データ</strong></p><p class="hf-cell hf-cell--b"><strong>在庫の<wbr>データ</strong></p></div>
</div>
<p class="hf-point">届く場所は<wbr>別々になる</p>
</div>
<figcaption>図2：同じ番地が、別々の場所に届く。[9][15]を基に筆者作成。0x200000がどちらの仕事でも専用の領域にあり、データがメモリに載っている場合の想定例。絵はAIで生成したイメージで、実物の再現ではない。</figcaption>
</figure>

ふつうのプログラムが指定した番地は、自分の部屋の中の番地として扱われます。隣の部屋にある専用の領域を、直接指すことはできません[7]。

ただし、分かれているのは番地の範囲です。CPU（計算装置）や実際のメモリ、ディスクは、引き続きみんなで共有します。また、前回のVM/370がOSごとに仮想の機械を分けたのに対し、MVSは1つのOSの中で仕事ごとに空間を分けます。

## 部屋を分けても、受付がだまされたら

部屋を分ければ、もう安全なのでしょうか。

実は、それぞれの部屋の中にも、利用者が勝手に書き換えてはいけない場所があります。OSのプログラムや管理情報を置く領域です。どの部屋からも番地で指せる場所だからといって、自由に書き換えてよいわけではありません[2]。

利用者のプログラムは、ファイルの読み書きなどをOSに頼みます。このときのOSは、いわば受付係です。仕事によっては、利用者のプログラムより強い権限を持っています。

ここに落とし穴があります。利用者が「結果をこの番地に書いてほしい」と、OSの領域の番地を渡したらどうなるでしょうか。受付係が確かめずに自分の権限で書き込めば、利用者には書き換えられないはずの場所が、受付係の手で書き換えられてしまいます[2]。

<figure class="history-figure history-figure--pair">
<div class="hf-panel hf-panel--emu">
<p class="hf-title">確かめない受付</p>
<div class="hf-item"><div class="hf-pic"><img src="../images/ibm-vm-370-figures/terminal.webp" width="416" height="480" alt="" loading="lazy"></div><p class="hf-label">利用者の<wbr>プログラム</p><p class="hf-text">「この番地に<wbr>書いてください」<br>（実は<wbr>OSの領域の番地）</p><div class="hf-arrow" aria-hidden="true"></div></div>
<div class="hf-item"><div class="hf-pic"><img src="../images/ibm-vm-370-figures/clerk.webp" width="480" height="366" alt="" loading="lazy"></div><p class="hf-label">受付係（OS）</p><p class="hf-text"><strong>自分の強い権限で、<wbr>そのまま書き込む</strong></p><div class="hf-arrow" aria-hidden="true"></div></div>
<div class="hf-item"><div class="hf-pic"><img src="../images/ibm-mvs-figures/cabinet-open.webp" width="463" height="427" alt="" loading="lazy"></div><p class="hf-label">OSの領域</p><p class="hf-point">書き換えられてしまう</p></div>
</div>
<div class="hf-panel hf-panel--new">
<p class="hf-title">確かめる受付</p>
<div class="hf-item"><div class="hf-pic"><img src="../images/ibm-vm-370-figures/terminal.webp" width="416" height="480" alt="" loading="lazy"></div><p class="hf-label">利用者の<wbr>プログラム</p><p class="hf-text">「この番地に<wbr>書いてください」<br>（実は<wbr>OSの領域の番地）</p><div class="hf-arrow" aria-hidden="true"></div></div>
<div class="hf-item"><div class="hf-pic"><img src="../images/ibm-mvs-figures/refuse.webp" width="480" height="417" alt="" loading="lazy"></div><p class="hf-label">受付係（OS）</p><p class="hf-text"><strong>頼んだ側には<wbr>書けない場所なので、<wbr>断る</strong></p><p class="hf-stop">× ここで止まる</p></div>
<div class="hf-item"><div class="hf-pic"><img src="../images/ibm-mvs-figures/cabinet.webp" width="430" height="306" alt="" loading="lazy"></div><p class="hf-label">OSの領域</p><p class="hf-point">守られる</p></div>
</div>
<figcaption>図3：確かめない受付と、確かめる受付。[2]を基に筆者作成。左は、確認を怠った場合に起こりうることを示した。受付係はOSの役割をたとえたもの。絵はAIで生成したイメージで、実物の再現ではない。</figcaption>
</figure>

そこでMVSのOSは、頼まれた範囲の全体について、そのプログラムに読み書きが許されているかを確かめるようにしました。主な方法は、メモリの読み書きを制限する「保護キー」を、OS用のものから、頼んだプログラムが使うものに切り替えることです[2]。こうすれば、利用者のプログラムが自分では書き込めない場所には、受付係を通しても書き込めません。

部屋の壁と、だまされない受付。この2つは別々の対策で、どちらも欠かせませんでした。

## 抜け穴の報告を、正規の不具合として受け付ける

それでも、穴が残っていたらどうするのか。IBMの答えは、1973年3月に出した計画ガイドに書かれています。顧客が新しいOSの導入に備えるための資料です[1]。

IBMはまず、知られている穴はすべて取り除いたと説明しました[1][2]。そのうえで、許可のないプログラムが守りをすり抜ける例を報告すれば、正規の「APAR」として受け付けると記しています[1][2]。

同じ資料の用語集によれば、APARとは、顧客が手を加えていない現行の版にある不具合について、修正を求める報告です。IBMは直したものを顧客に渡し、その後の版にも取り込みます[1][2]。つまり、抜け穴を製品の不具合と認め、修正を引き受けるという意味になります。NBSの報告書も、のちの開発者たちの論文も、これを「見つかった穴を直す約束」と説明しています[3][8]。

<figure markdown="span">
  ![「IBM」と「System 370」の文字がある黒い操作盤に、両手を伸ばして操作している](images/ibm-mvs/laval-system-370-panel-1972.jpg){ loading=lazy }
  <figcaption>System/370の操作盤。設備や運用の管理は、顧客の役割だった。ラバル大学、1972年9月撮影。写真：Yves Tessier、ラバル大学所蔵（<a href="https://commons.wikimedia.org/wiki/File:Ordinateurs_centraux_348-3-001-2_(edit).jpg">Wikimedia Commons</a>、<a href="https://creativecommons.org/licenses/by-sa/4.0/deed.ja">CC BY-SA 4.0</a>、Commonsでゆがみを補正した版を縮小して掲載）</figcaption>
</figure>

何でも引き受けたわけではありません。設備や運用の管理、顧客が自分でOSに加えた変更は、顧客の責任だと明記しています[2]。

SHAREで活動を率いていたシュレーガーは、1974年3月の文書で、Release 2の発表を前向きに受け止めました。IBMがOSの保全性に取り組むと約束したので、自分たちは、誰にどのデータの利用を許すかといった、データを守る仕組みづくりに集中できるという評価です[5]。

## 約束のあとも、穴は見つかった

1974年にMVSの提供が始まったあとも、新しい穴が見つかり、ふさがれていきました[8]。

IBMは1983年の資料で、報告を受け付けて修正してきたと説明しています。同時に、どんなシステムも、完全に守られていると保証することはできないとも認めました[9]。

難しい問題も残りました。穴が見つかったことを広く知らせれば、まだ直していない顧客が狙われかねません。知らせなければ、顧客は危険に気づかないままです。SHAREの1974年の文書は、この問題をまだ解決できていないと書いています[5]。

## 完璧だと言うか、直すと言うか

IBMは、OSの守りに関するこの声明を1973年に初めて出したと説明しています[14]。声明は、対象や条件を変えながら、後継のOSであるz/OSに引き継がれました。現在の声明でも、IBMは、サポートが終わっていない版に問題が報告されれば、指定された動作環境で解決に向けて対応するとしています[14]。

MVSの守りが完全だとは、IBMも保証できませんでした[9]。それでも、何を不具合と認め、見つかったらどうするかは、製品を届ける前に示すことができました[1]。その約束は、実際に見つかった穴を直していくことで裏付けられていきます[8][9]。完璧だと言い切れないものを届ける仕事では、見つかった問題への向き合い方を先に示しておくことが、信頼の土台になるのではないでしょうか。

仕事ごとに用意した16 MiBの部屋も、やがて手狭になります。古いプログラムを動かし続けながら、部屋をどう広げたのか。続きは[24ビットから64ビットへの記事](ibm-addressing-modes.md)でたどります。

[連載の目次へ戻る](ibm-mainframe-series.md)

## 参考資料

1. IBM（1973年3月）、[OS/VS2 Planning Guide for Release 2](https://www.bitsavers.org/pdf/ibm/370/OS_VS2/Release_2_1973/GC28-0667-0_OS_VS2_Planning_Guide_for_Release_2_Mar73.pdf#page=75)、GC28-0667-0、3、75〜77、125ページ。提供前の計画資料。
2. IBM（1973年11月）、[同 第2版](https://bitsavers.trailing-edge.com/pdf/ibm/370/OS_VS2/Release_2_1973/GC28-0667-1_OS_VS2_Planning_Guide_for_Release_2_Nov73.pdf#page=79)、GC28-0667-1、3、13、79〜81、153〜159ページ。
3. 米国国立標準局（1976年4月）、[Security Analysis and Enhancements of Computer Operating Systems](https://nvlpubs.nist.gov/nistpubs/Legacy/IR/nbsir76-1041.pdf#page=37)、NBSIR 76-1041、26〜30ページ。
4. Charles Babbage Institute（2012年）、[An Interview with Barry Schrager](https://purl.umn.edu/132470)、OH 404、2、9〜11ページ。本人の回想。
5. Barry Schrager（1974年3月4日）、SHARE VS/OS Security and Data Management Project: Goals for Data Security。[The Beginning of Data Security](https://www.newera.com/INFO/BSchrager.pdf#page=13)に再録、7〜12ページ。
6. IEEE Computer Society、[Allan L. Scherr](https://history.computer.org/pioneers/scherr.html)。略歴。
7. A. L. Scherr（1973年）、[Functional structure of IBM virtual storage operating systems, Part II: OS/VS2-2 concepts and philosophies](https://www.bitsavers.org/pdf/ibm/IBM_Systems_Journal/124/ibmsj1204E.pdf)、IBM Systems Journal 12巻4号、382〜400ページ。開発責任者の論文。
8. M. A. Auslander、D. C. Larkin、A. L. Scherr（1981年）、[The Evolution of the MVS Operating System](https://www.bitsavers.org/pdf/ibm/IBM_Journal_of_Research_and_Development/255/auslander.pdf#page=7)、IBM Journal of Research and Development 25巻5号、471〜482ページ（穴の発見と修正は477ページ）。
9. IBM（1983年12月）、[Service for Consultants: System Control Programming](https://bitsavers.trailing-edge.com/pdf/ibm/serviceForConsultants/Service_For_Consultants_198312_Complete/17_System_Control_Programming.pdf#page=159)、SCP 5752-VS2.2〜2.3（PDF 159〜160ページ）。
10. Datamation（1974年6月号）、[104ページ](https://bitsavers.org/magazines/Datamation/197406.pdf#page=106)。1972年春の発表に触れた記事。
11. Datapro、IBM System/370。[1974年2月版](https://ftpmirror.your.org/pub/misc/bitsavers/pdf/datapro/datapro_reports_70s-90s/IBM/70C-491-04_7402_IBM_System_370.pdf#page=6)（発表日）、[1975年3月版](https://www.bitsavers.org/pdf/datapro/datapro_reports_70s-90s/IBM/70C-491-04_7503_IBM_System_370.pdf#page=42)（提供開始）。
12. IBM（1974年3月）、[OS/Virtual Storage 2 Single Virtual Storage (SVS) Features Supplement](https://bitsavers.trailing-edge.com/pdf/ibm/370/OS_VS2/Release_1.7_Mar74/GC20-1753-1_OS_Virtual_Storage_2_SVS_Features_Supplement_Mar74.pdf#page=22)、GC20-1753-1、13〜14ページ（1975年7月の改訂を含む）。
13. Melinda Varian（1997年8月版）、[VM and the VM Community: Past, Present, and Future](https://www.leeandmelindavarian.com/Melinda/25paper.pdf#page=29)、27〜28ページ。VMの利用者の立場でまとめた歴史。
14. IBM、[IBM z/OS System Integrity Statement](https://public.dhe.ibm.com/s390/zos/racf/pdf/zOS_System_Integrity_Statement.pdf)。
15. IBM（1978年6月）、[OS/VS2 MVS Overview](https://www.bitsavers.org/pdf/ibm/370/OS_VS2/Release_3.7_1976/GC28-0984-0_OS_VS2_MVS_Overview_Rel_3.7_Jun78.pdf)、GC28-0984-0、第2章。後の版（Release 3.7）の解説。
