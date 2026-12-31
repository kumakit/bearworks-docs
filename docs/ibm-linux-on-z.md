# 同じ大型機に、二つのLinux ── 別々に進んだ移植と、一通のメール

この記事の内容は、[12ページのコミック](ibm-linux-on-z-comic.md)でも読めます。

1999年12月16日の朝、リナス・ヴェプスタス（Linas Vepstas）は一通のメールを読みました[1]。送り主は、OS（コンピュータ全体を管理する基本ソフト）であるLinuxの、カーネル（中核）の開発者の一人アラン・コックス（Alan Cox）です[1]。名前は似ていますが、ヴェプスタスはLinuxを作ったリーナス・トーバルズ（Linus Torvalds）とは別の人です。

メールの内容は、IBMからコードが届き、カーネル部分が開発途中の版に入ったという知らせでした[1]。ヴェプスタスは、大型機（メインフレームとも呼ばれる大型コンピュータ）でLinuxを動かそうと、社外の有志と開発に取り組んできました[2]。IBMにも同じような動きがあるという噂は以前から聞いていましたが、そのコードが実際に届いたことになります[1]。

一つの機械の系列に向けて、社外とメーカー内部の双方で同じOSを動かそうとする試みが重なっていました。なぜ同じ大型機に向けた取り組みが、別々に二つも進んでいたのでしょうか。

## 公開された設計図を手に、社外で始まった挑戦

<figure markdown="span">
  ![腹に「IBM Software」と書かれた、ペンギンの置物](images/ibm-linux/tux-ibm-software.jpg){ loading=lazy }
  <figcaption>Linuxのマスコット「Tux（タックス）」の置物。腹にIBM Softwareの文字がある。2019年撮影。写真：Renato.pierri（<a href="https://commons.wikimedia.org/wiki/File:Tux,_the_Linux_penguin_I.jpg">Wikimedia Commons</a>、<a href="https://creativecommons.org/licenses/by-sa/4.0/deed.ja">CC BY-SA 4.0</a>、縮小して掲載）</figcaption>
</figure>

社外の技術者が大型機でLinuxを動かそうとできたのは、このOSがソースコード（設計図にあたるプログラム）を公開していたからです[2]。手元の設計図をもとに進める「移植」とは、別の種類の機械で動くように、機械に接する部分を作って組み立て直す作業を指します[2]。実現にあたっては、カーネルに加えて、コンパイラー（人の書いたコードを機械の命令に直す道具）などや、ライブラリー（アプリが使う共通部品）にもそれぞれ対応しなければなりません[2]。

ヴェプスタスらが1998年に始めた大型機への移植は、「Bigfoot（ビッグフット）」と名付けられました[2]。中心となったヴェプスタスには、かつてIBMで10年働いた経験があります[1]。Bigfootは、S/390（IBMの大型コンピュータの系列名）に加えて、より古いSystem/370の機種でも動くことを目指していました[3]。

1999年夏にはカーネルが起動し、「シェル」（操作の入り口となるソフト）を動かすところまで進んだと、ヴェプスタスは振り返っています[2]。ただし、同年12月上旬の時点でも、シェルを読み込んだ後に異常終了する状態が残っていました[3]。またヴェプスタスの回想では、同年9月から10月ごろ、基本のライブラリーに対応するには、プログラムの中で機能を呼び出す仕組みを大きく設計し直す必要があると分かりました[2]。

設計図が公開されていても、機械に合わせて部品を作り直すのは簡単ではありません。同じころ、ドイツにあるIBMの拠点では、別の移植が進んでいました。

## ドイツの開発拠点で、夜と週末に進んだ別の移植

もう一つの移植が始まった場所は、ドイツのベーブリンゲンにあるIBMの開発拠点です[1][4]。ここではボアス・ベツラー（Boas Betzler）ら少人数が、1998年ごろから作業に着手しています[1][4]。開始時期は資料によって1998年春とも1999年1月とも書かれていますが[1][5]、当初は夜や週末に進める自主的な取り組みでした[4]。

二つの移植は、対象とする機種の範囲が違いました。古い機種まで含めようとしたBigfootに対し、IBMの版は当初、S/390のうち比較的新しい機種（CMOSという半導体を使う第2世代以降）を必要としました[3]。取り組みを始めてから数週間で、技術上の見通しは立ったとされます[6]。

後の開発者らの解説によると、カーネルのうち機種に固有のコードの割合は約2%とされています[6]。これは1999年12月に公開されたコードを測った値ではなく、移植にかかった作業量の割合でもありません。ライブラリーやコンパイラーなどにもそれぞれ対応が要る点は、社外の移植と同じ課題でした[6]。

<figure class="history-figure">
<div class="hf-panel hf-panel--new">
<p class="hf-title">共通の部分と、<wbr>機種に<wbr>合わせる部分</p>
<table class="hf-years hf-years--parts"><thead><tr><th scope="col">段</th><th scope="col">機種が<wbr>違っても<wbr>共通</th><th scope="col">機種に<wbr>合わせて<wbr>作る</th></tr></thead><tbody><tr><th scope="row">アプリ</th><td>多くの<wbr>ソースコード</td><td><strong>機種ごとの<wbr>実行ファイル</strong></td></tr><tr><th scope="row">部品と<wbr>道具</th><td>多くの<wbr>ソースコード</td><td>ライブラリーや<wbr>コンパイラーの<wbr>一部</td></tr><tr><th scope="row">カーネル</th><td>大部分の<wbr>ソースコード</td><td>CPUや<wbr>周辺装置に<wbr>接する部分。<wbr><strong>約2%</strong></td></tr><tr><th scope="row">機械</th><td></td><td><strong>S/390</strong></td></tr></tbody></table>
</div>
<figcaption>図1：移植では、どの段にも機種に合わせる仕事がある。[2][5][6]を基に筆者作成。約2%は、後の解説書が示したカーネルのコードの割合で、1999年の版の実測でも、作業量の割合でもない。</figcaption>
</figure>

ドイツの開発拠点では、このように早い段階から技術の見通しを得ていました[6]。では、なぜ早くから社外の開発者と相談しなかったのでしょうか。

## 主力製品を守る反対の声と、経営陣の合意

背景には、IBMの社内の事情がありました[1]。大型機の主力OSであるOS/390を守りたい技術者からの強い反対があったと、S/390の主任設計者ジェフ・ニック（Jeff Nick）は取材に語っています[1]。事情を知る上級技術者や幹部の一部は対立する部門に情報を広げなかったと、取材記者は書いています[1]。

一方で、経営の合意に向けた動きも社内で進んでいました[7]。IBMの戦略担当者ダン・フライ（Dan Frye）の回想では、1999年春に会長のルイス・ガースナー（Louis Gerstner）へ報告が上がり、9月に経営陣が正式な移植に合意しています[7]。さらにIBMの年表には、同年10月に外部の会議の基調講演で移植に触れたという記述があります[5]。

つまり、12月まで会社を挙げて存在を伏せていた、とは言えません。早くから広く知らせなかった理由も、残された証言からは一つに決められません。では、IBMの移植の発表を、先に取り組んでいたヴェプスタスはどう受け止めたのでしょうか。

## 移植の発表を受けて問われた「開発中の対話」

コックスからヴェプスタスへメールが届いた直後の1999年12月18日、IBMは大型機への移植を対外発表しました[1]。移植に必要な変更点のコードも、この12月に公開されています[5][8]。同じ日、ヴェプスタスは開発者のメーリングリストに投稿を送っています[1]。事前に連絡があれば開発の重複を減らせたはずであり、共同作業には公開されたコードに加えて開発中の対話が要る、という訴えでした[1]。

一方、かつてIBMで働いていたヴェプスタスは、後の取材に対して、IBMの内部の難しい事情への理解も示しています[1]。IBMの社内では、移植の是非をめぐる議論がありました。ヴェプスタスが求めていたのは、開発の途中から社外の技術者とも話し合うことでした[1]。

社外のBigfootは、1999年11月に出た版が当時の最後のものになりました[2]。開発が止まった背景として、ヴェプスタスは二つの事情を挙げています[2]。基本のライブラリーで技術上の壁にぶつかっていたことと、IBMの版があると分かり、続ける意味が薄れたことです[2]。

後にIBMの解説書は、先行したヴェプスタスらの仕事に対する敬意を記しています[8]。一方で、IBMが公開に踏み切った後も、すべてのソフトの中身が公開されたわけではありません。当時、一部の周辺装置をつなぐソフトは、ソースコードが公開されていませんでした[3]。

<figure class="history-figure">
<div class="hf-panel hf-panel--new">
<p class="hf-title">別々に進んだ、<wbr>二つの移植</p>
<table class="hf-years hf-years--parts"><thead><tr><th scope="col">時期</th><th scope="col">社外の<wbr>Bigfoot</th><th scope="col">IBM</th></tr></thead><tbody><tr><th scope="row">1998年<wbr>ごろ</th><td>ヴェプスタス<wbr>らが移植を<wbr>始める</td><td>ドイツの<wbr>開発拠点で<wbr>移植を始める</td></tr><tr><th scope="row">1999年<wbr>春〜夏</th><td>カーネルが<wbr>起動し、<wbr>シェルを試す</td><td>会長に<wbr>報告が<wbr>上がる</td></tr><tr><th scope="row">1999年<wbr>秋</th><td>設計の<wbr>見直しで<wbr>行き詰まる。<wbr>11月に当時の<wbr>最後の版</td><td>9月に<wbr>経営陣が<wbr>合意。<wbr>10月に<wbr>外部の<wbr>会議で<wbr>触れる</td></tr><tr><th scope="row">1999年<wbr>12月</th><td>16日に<wbr>メールが<wbr>届く。<wbr>18日に<wbr>批判を投稿</td><td><strong>18日に<wbr>対外発表。</strong><wbr>12月中に<wbr>コードを公開</td></tr><tr><th scope="row">2000年</th><td>移植は<wbr>事実上<wbr>休止</td><td>5月に<wbr>正式<wbr>サポートを<wbr>発表</td></tr></tbody></table>
</div>
<figcaption>図2：別々に進んだ、二つの移植。[1][2][3][5][7]を基に筆者作成。IBMの開始時期は資料によって異なる。二つは対象の機種と完成の度合いも違った。</figcaption>
</figure>

こうして大型機に載ったLinuxは、何に使えたのでしょうか。

## 1台の中で同時に動いた、4万1400のLinux

大型機にLinuxが載ったことで活きたのが、1台を何台にも見せる「仮想計算機」の技術です。IBMの大型機では1960年代から研究と開発が続き[3]、それを受け持つソフトはVMと呼ばれます。物理的には1台の機械でありながら、切り分けられた仮想の機械の一つずつの中でLinuxを動かすことができます。大型機を分けて使う仕組みは[LPARとz/VMの記事](ibm-lpar-zvm.md)でも解説しています。

この仕組みの規模を試した事例に、技術者デイビッド・ボイス（David Boyes）の試験があります[3]。使えるCPU（計算を担う部品）の時間を全体の最大10%に絞った、1台の大型機の一区画で、4万1400のLinuxが同時に動きました[3]。

ボイスの説明では、これらのLinuxはWebサーバーにアクセスする役、アプリを動かす役、ファイルを共有する役などに分かれていました[9]。一方で、時刻を刻む割り込みを通常の毎秒100回から10回に減らすなど、試験のための調整もしています[3]。数を増やすにつれて応答は遅くなり、ついには新しい仮想計算機に割り当てる資源が尽きましたが、システムは異常停止しなかったといいます[9]。この記録は試験の結果であり、実際の業務で何台動かせるかを示す数字ではありません。

それでも、1台の中に多数のLinuxを収められることは分かりました。やがて、この仕組みを仕事に使おうとする会社が出てきます。

## 70台のサーバーを1台にまとめる企業の計画

2000年に入ると、IBMは大型機のLinuxを事業として支える体制を整えました[3][13]。同年5月17日に正式サポートを発表し[3]、8月には「IFL」（Linuxの処理に用途を絞ったCPU）を発表しています[13]。IFLを足しても、それだけで汎用のCPUで動く既存のIBMソフトの料金が上がることはありませんが[14]、IFLそのものやLinuxのサポートが無料になるわけではありません。

さらに同年12月12日、ガースナーは翌2001年にLinuxへ10億ドルを投じると発表しました[10]。これは大型機に限らない、会社全体のLinuxに関連する投資計画にあたります[10]。

同じ2000年12月には、スウェーデンの通信会社Telia（テリア）が、70台のサーバーを大型機S/390の1台へ集約する計画を進めていると報じられました[10][11]。データは別の記憶装置に置き、1500を超える仮想のLinuxサーバーを動かす計画です[11]。IBMの2000年の年次報告は、Linuxを本番で使う顧客の例にTeliaを挙げています[12]。ただし、70台すべての移行を終えたかどうかは、確かめられませんでした。

<figure class="history-figure history-figure--pair">
<div class="hf-panel hf-panel--emu">
<p class="hf-title">サーバーを<wbr>1台ずつ置く</p>
<div class="hf-layers">
<div class="hf-lrow"><p>Web<wbr>の仕事</p><p>メール<wbr>の仕事</p><p>共有<wbr>ファイル</p></div>
<div class="hf-lrow"><p>OS</p><p>OS</p><p>OS</p></div>
<div class="hf-lrow"><p>機械</p><p>機械</p><p>機械</p></div>
</div>
<p class="hf-point">仕事ごとに<wbr>機械が増える</p>
</div>
<div class="hf-panel hf-panel--new">
<p class="hf-title">1台の中に<wbr>まとめる</p>
<div class="hf-layers">
<div class="hf-lrow"><p>Web<wbr>の仕事</p><p>メール<wbr>の仕事</p><p>共有<wbr>ファイル</p></div>
<div class="hf-lrow"><p>Linux</p><p>Linux</p><p>Linux</p></div>
<p class="hf-soft"><strong>VM</strong><wbr>1台を何台にも<wbr>見せるソフト</p>
<p class="hf-hard hf-hard--base"><strong>大型機<wbr>1台</strong></p>
</div>
<p class="hf-point">仕事ごとに<wbr>Linuxを<wbr>増やす</p>
</div>
<figcaption>図3：小さなサーバーを、1台の中へまとめる。考え方を示す簡略図で、[3][9][11]を基に筆者作成。特定の会社の構成ではない。</figcaption>
</figure>

<figure markdown="span">
  ![扉を開けた大型コンピュータの内部。多数の基板と配線、操作用の画面が見える](images/ibm-linux/ibm-linuxone-internals.jpg){ width="420" loading=lazy }
  <figcaption>後の時代の、Linux向けの大型機「IBM LinuxONE」の内部。2015年ごろ。写真：keyaki（<a href="https://commons.wikimedia.org/wiki/File:IBM_LinuxONE_Imperator_internals_(0).jpg">Wikimedia Commons</a>、<a href="https://creativecommons.org/licenses/by-sa/2.0/deed.ja">CC BY-SA 2.0</a>、縮小して掲載）</figcaption>
</figure>

別々に並んでいた小さなサーバーを、仮想計算機の技術を持つ1台の大型機へまとめる使い方が、こうして仕事の場に入り始めました。

## 載せれば何でも動くとは限らない──基幹業務との共存

大型機でLinuxが動くようになっても、パソコンやふつうのサーバー向けのソフトをそのまま持ち込むことはできません。同じソースコードから作っても、機械の命令が違えば実行ファイルは別物になるためです。パソコンやふつうのサーバー向け（x86-64）の実行ファイルは、大型機の上ではそのままでは動きません[15]。

<figure markdown="span">
  ![黒い大型コンピュータが2台並ぶ。右の1台にはオレンジ色の帯がある](images/ibm-linux/ibm-z13-linuxone.jpg){ loading=lazy }
  <figcaption>左がIBM z13、右がLinux向けのLinuxONE Rockhopper。2017年撮影。写真：Agiorgio（<a href="https://commons.wikimedia.org/wiki/File:IBM_z13_and_LinuxONE_Rockhopper.jpg">Wikimedia Commons</a>、<a href="https://creativecommons.org/licenses/by-sa/4.0/deed.ja">CC BY-SA 4.0</a>、縮小して掲載）</figcaption>
</figure>

今の大型機の系列はIBM Zと呼ばれ、その64ビット版Linuxでは、機種を表す名前に「s390x」が使われます[15]。コンテナ（アプリと必要な部品をまとめた箱）を使う際にも、s390x用のものが要ります[15]。

Linuxが載っても、業務用のOSであるz/OSの役目がなくなったわけではありません。z/OSとLinuxは、1台の大型機の中の別々の区画で並べて動かせます[16]。では、新しい画面をLinuxで作ったとき、z/OSに残る昔からの業務はどう使えばよいのでしょうか。次回の[Web APIの記事](ibm-zos-connect.md)で、その入り口の作り方を見ていきます。

[連載の目次へ戻る](ibm-mainframe-series.md)

## 参考資料

1. Andrew Leonard（2000年9月12日）、[How Big Blue fell for Linux](https://www.salon.com/2000/09/12/chapter_7_part_one/)、*Salon*。関係者への取材と、当時のメール、投稿。
2. Linas Vepstas、[i370-bigfoot](https://github.com/linas/i370-bigfoot)のREADME。Bigfootの開発者による後年の回想。
3. Adam Thornton（2000年）、[Linux on the System/390](https://www.usenix.org/legacy/publications/library/proceedings/als00/2000papers/papers/full_papers/thornton/thornton_html/index.html)、*Proceedings of the 4th Annual Linux Showcase and Conference*、53〜62ページ。二つの移植と、4万1400の試験。
4. IBM（2020年9月11日）、[Q&A: Unleashing the Beast—Bringing Linux to IBM Z](https://newsroom.ibm.com/Bringing-Linux-to-IBM-Z)。開発者のIngo AdlungとBoas Betzlerの回想。
5. IBM（2010年）、[10 Years — Successful Pair z/VSE & Linux on z](https://public.dhe.ibm.com/eserver/zseries/zos/vse/pdf3/techconf2010/boston/zDL01-10Y_Successfull_pair_zVSE_and_Linux_on_z.pdf#page=9)、9ページと13ページ。1999年の年表と、機種に固有のコードの割合。
6. Eilertほか、書籍*Linux on the Mainframe*の抜粋、[3.2 What was done to fit Linux onto the mainframe](https://flylib.com/books/en/2.342.1.31/1/)。移植で変えた部分とその割合。
7. Dan Frye（2020年9月11日）、[Thirteen Months That Changed IBM](https://newsroom.ibm.com/Thirteen-Months-That-Changed-IBM)。経営陣の判断についての回想。
8. IBM Redbooks、[Linux for IBM eServer zSeries and S/390: Distributions](https://www.redbooks.ibm.com/redbooks/pdfs/sg246264.pdf)、SG24-6264、第1章6ページ。先行した開発者への謝意。
9. Daisy Whitney（2000年6月1日）、*Datamation*、[Linux on big iron](https://www.datamation.com/applications/linux-on-big-iron/)。David Boyesによる試験の説明。
10. Joe Wilcox（2000年12月12日）、[IBM to spend $1 billion on Linux in 2001](https://www.linux.co.cr/oem-support/review/2000/1212.html)（CNETの記事の保存版）。投資の発表とTeliaの計画。
11. Computing、[Telia drops Sun servers for IBM S/390](https://www.computing.co.uk/news/1832263/telia-drops-sun-servers-ibm-s-390)。集約の計画の内容。
12. IBM、[2000 Annual Report](https://www.ibm.com/investor/att/pdf/IBM_Annual_Report_2000.pdf#page=32)。Linuxを本番で使う顧客の例。
13. IBM（2010年）、[A Penguin Celebration — Ten Years of Linux on the Mainframe](https://share.confex.com/share/115/webprogram/Handout/Session8154/A%20Penguin%20Celebration%20-%20Ten%20Years%20of%20Linux%20on%20the%20Mainframe%20.pdf#page=14)、14ページ。IFLの発表の時期。
14. IBM、[Integrated Facility for Linux](https://www.ibm.com/products/integrated-facility-for-linux)。IFLの用途とソフトの料金。
15. IBM Redbooks、[Practical Migration from x86 to Linux on IBM Z](https://www.redbooks.ibm.com/redbooks/pdfs/sg248217.pdf#page=238)、SG24-8217。s390x向けのコンテナ。
16. IBM Redbooks、[Virtualization Cookbook for IBM Z Volume 1: IBM z/VM 7.2](https://www.redbooks.ibm.com/redbooks/pdfs/sg248147.pdf#page=72)、SG24-8147。z/OSとLinuxを同じ機械で並べて使う例。
