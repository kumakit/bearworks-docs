# IBMが追う側に回った「1台を分ける」技術 ── LPARとz/VMが、二重に区切るようになるまで

この記事の内容は、[12ページのコミック](ibm-lpar-zvm-comic.md)でも読めます。

1988年2月、IBMは大型コンピュータを複数の区画に分けて使う機能、PR/SM（Processor Resource/Systems Manager）を発表しました[8][10]。当時の業界紙は、この発表をAmdahl（アムダール）社の製品に遅れて並ぶものだと報じています[11]。

この報道は、少し不思議に見えます。IBMは1972年8月2日に、大型コンピュータの系列であるSystem/370向けに、仮想マシン（1台の機械の中に作り出す仮想のコンピュータ）のソフトとしてVM/370を発表していたからです[1]。1台の上で複数のOS（コンピュータ全体を管理する基本ソフト）を動かす仮想マシンそのものでは、[VM/370の記事](ibm-vm-370.md)で触れたとおりIBMが先を歩いていました[1]。

IBMが後になったのは、「VMのような管理ソフトを入れずに、1台の機械を柔軟に区切れる製品」です[7][8]。IBMは仮想マシンの技術をどこまで育てていて、Amdahl社はどんな製品で先を行ったのでしょうか。まず、企業が1台の大型機を分けたかった事情から見ていきます。

## 動き続ける本番機を、試験には貸せない

説明のために、ある企業のシステム部門を仮の例として思い描いてみます。本番の大型機で給与計算を動かしながら、新しいOSを試したいという場面です。もう1台を用意するには費用がかかりますが、OSのような基本ソフトの開発では障害を繰り返すことがあるため、本番の業務とは環境を分ける必要がありました[4]。

業務の合間に本番機を試験へ回せばよい、とも言い切れません。機械を24時間動かす企業には、その空き時間がないからです[4]。さらに、異なるOSを使う複数の業務を1台にまとめたいという事情も重なっていました[4]。

当時のIBM機で選べる方法は、大きく二つです。一つはVM/370のようなソフトを使い、1台を何台ものコンピュータに見せる方法です[1]。もう一つは、303Xや308X、3090といった複数のCPU（計算や処理を担う中枢装置）を積む大型機で、機械を物理的に二つの側へ分ける機能を使うやり方です[4]。

ただし、物理的に二つへ割る機能には、機種と構成の制約がありました[4]。割り方が機械の構成で決まるため、業務の都合に合わせて自在に分け直す使い方には向きません。VMならもっと柔軟に分けられますが、こちらにも弱点がありました。

## 管理ソフトの手間を、機械が引き受ける

VMの弱点は、管理役のプログラムが間に入る手間にありました。VM/370では、普通の命令は機械が直接実行しますが、特権命令（機械の資源や動作の根幹を操作する特別な命令）などは管理役のプログラムが代行します[2]。1回の代行にかかる手間が多かったり、代行が頻繁に起きたりすると、それだけでCPU時間をかなり使うことがありました[2]。

そこでIBMは、代行の一部を機械が担う「アシスト」という仕組みを加えました[2]。さらに、System/370を拡張した設計として1981年10月に発表された370-XA（詳しくは[370-XAの記事](ibm-addressing-modes.md)）では、アシストを発展させ、仮想マシンのための動作モードを機械に備えました[2][3]。SIE（Start Interpretive Execution）という命令で始まるこの仕組みでは、多くの特権命令も機械が実行し、必要なときに管理役へ戻ります[2][4]。

注目したいのは、この技術が使われ始めた時期です。IBM社内では1980年8月までに、SIEを使う新しいVMが、実際の開発に使われていました[3]。開発チームの正式な目的は、主力OSであるMVSの開発を支えることでした[3]。

これを土台にした製品のVM/XA Migration Aidは1981年10月に発表され[3]、1984年2月に出ています[1]。最初の版は、従来のOSのMVS/SPで本番の業務を続けながら、新しいMVS/XAを試す使い方を想定していました[3]。機械で仮想マシンを助ける技術は、早くからIBMの中で育っていました。それでも、VMなしで柔軟に区切る製品は、別の会社が先に出します。

## 先に製品を出したのは、元設計者が興した会社

その会社は、互換機（IBMの大型機向けのソフトを使えるように作られた、他社製の機械）を手がけるAmdahl社です[7]。創業者のジーン・アムダール（Gene Amdahl）は、System/370の前の世代にあたるSystem/360で、コンピュータの基本設計と、内部のデータの流れを決める作業を率いた人物です[9]。アムダールは1970年9月にIBMを離れてAmdahl社を興しましたが、1979年8月には同社を離れていました[9]。

<figure markdown="span">
  ![白髪の年配の男性がマイクを手に話している横顔](images/ibm-lpar/gene-amdahl-2008.jpg){ width="380" loading=lazy }
  <figcaption>ジーン・アムダール。2008年3月撮影。写真：Perry Kivolowitz（Pkivolowitz at English Wikipedia）（<a href="https://commons.wikimedia.org/wiki/File:Amdahl_march_13_2008.jpg">Wikimedia Commons</a>、<a href="https://creativecommons.org/licenses/by/3.0/deed.ja">CC BY 3.0</a>）</figcaption>
</figure>

アムダールが去って5年がたった1984年11月、Amdahl社は大型機580向けのMDF（Multiple Domain Feature）を紹介します[5][7]。「ドメイン」とは、区切った一つ一つの環境のことです[8]。VMを入れずに一つの機械で二つの環境を同時に動かせる機能で[7]、1987年の資料では、通常は最大四つ、機械を物理的に二分した場合は両側合わせて最大八つまで広がっています[8]。

<figure markdown="span">
  ![四角い半導体チップを拡大した写真。周囲の金色の端子へ細い線が何十本も伸びている](images/ibm-lpar/amdahl-5860-chip.jpg){ width="420" loading=lazy }
  <figcaption>Amdahl社の大型機580シリーズの一つ、5860に使われた半導体チップ。MDFの部品を示す写真ではない。写真：Mister rf（<a href="https://commons.wikimedia.org/wiki/File:Amdahl_5860_Computer_Air_Cooled_Logic_processor_die.jpg">Wikimedia Commons</a>、<a href="https://creativecommons.org/licenses/by-sa/4.0/deed.ja">CC BY-SA 4.0</a>、縮小して掲載）</figcaption>
</figure>

翌1985年には、スウェーデンのPrimdataに、欧州で最初のMDF搭載の580が設置されました[6]。1986年には、MDFの設置が100件目に達しています[6]。

IBMがPR/SMを発表する前に、VMなしで区切れる製品はすでに顧客のもとで使われていたことになります。では、IBMは何を出したのでしょうか。

## VMを入れずに、操作卓から直接区切る

話は、冒頭の1988年2月に戻ります。IBMは新しい設計のESA/370などとともに、大型機3090のEモデル向けのPR/SMを発表しました[10]。有償の追加機能で、米国での購入価格は、上位の600Eモデルで20万ドルでした[10]。一般提供は同年8月の予定とされました[10][16]。

<figure markdown="span">
  ![カバーを外した大型コンピュータの内部。青い配線の束と、部品を収めた箱が並ぶ](images/ibm-lpar/cern-ibm-3090-2006.jpg){ loading=lazy }
  <figcaption>カバーを外したIBM 3090の内部。欧州の素粒子物理学の研究機関CERNで使われ、同所の展示施設に置かれたもの。Eモデルかどうかは確認できていない。2006年2月撮影。写真：Rama（<a href="https://commons.wikimedia.org/wiki/File:CERN-IBM-30-90-p1030758.jpg">Wikimedia Commons</a>、<a href="https://creativecommons.org/licenses/by-sa/2.0/fr/deed.ja">CC BY-SA 2.0 FR</a>、縮小して掲載）</figcaption>
</figure>

PR/SMの土台になったのは、IBMがVM向けに育ててきた、複数のOSを高速で動かす支援の技術です[4][11]。使い方は二つありました。一つは、VMが複数の仮想マシンを効率よく動かすために、この支援を使う方法です[4]。もう一つは、VMを入れずに、機械の操作卓（設定や運転を指示する端末）から区画をつくる方法でした。こちらでは、機械に組み込まれた制御の仕組みが区画を管理します[4]。

ここで、1台を分ける三つの方法を整理しておきましょう。一つ目は機械の構成に沿って物理的に二つの側へ割る方法、二つ目はVMという管理ソフトで何台もの仮想マシンに見せる方法です[1][4]。そして三つ目が、VMを入れずに機械の仕組みで論理区画（機械の中で論理的に分けた独立した区画）をつくるPR/SMの方法でした[4]。

PR/SMでは最大四つの論理区画をつくり、物理的に二分した機種では両側合わせて八つまで区切れました[4][8]。業界紙がAmdahl社のMDFに遅れて並ぶものと報じ[11]、別の製品調査資料も、MDFへの対抗と評しました[8]。ただし、IBMが社内でどう判断したのかを示す資料は、今回の調査では見つかっていません。

<figure class="history-figure history-figure--pair">
<div class="hf-panel hf-panel--emu">
<p class="hf-title">VMの道：<wbr>管理役のソフトが<wbr>何台にも見せる</p>
<p class="hf-step">初期のVM/370</p>
<div class="hf-layers">
<div class="hf-lrow"><p>OS</p><p>OS</p><p>OS</p></div>
<p class="hf-soft"><strong>VM（ソフト）</strong><wbr>特権命令などを代行</p>
<p class="hf-hard"><strong>機械</strong><wbr>普通の命令を実行</p>
</div>
<div class="hf-arrow" aria-hidden="true"></div>
<p class="hf-step">SIEを使うVM</p>
<div class="hf-layers">
<div class="hf-lrow"><p>OS</p><p>OS</p><p>OS</p></div>
<p class="hf-soft hf-soft--thin"><strong>VM（ソフト）</strong><wbr>必要なときに引き取る</p>
<p class="hf-hard hf-hard--tall"><strong>機械</strong><wbr>多くの特権命令も実行</p>
</div>
</div>
<div class="hf-panel hf-panel--new">
<p class="hf-title">PR/SMの道：<wbr>VMを入れずに<wbr>機械の機能で区切る</p>
<p class="hf-step">1988年のPR/SM</p>
<div class="hf-layers">
<div class="hf-lrow hf-lrow--lpar"><p><small>区画</small>OS</p><p><small>区画</small>OS</p><p><small>区画</small>VMも<wbr>置ける</p></div>
<p class="hf-hard hf-hard--tall"><strong>機械</strong><wbr>組み込みの仕組み<wbr>（PR/SM）が、<wbr>区画をつくり、<wbr>資源を配る</p>
</div>
<p class="hf-point">VMに代わるものではなく、<wbr>別の道が加わった</p>
</div>
<figcaption>図1：1台を分ける、二つの道。[2][4]を基に筆者作成。左の帯の太さは、機械に任せる範囲が広がったことを示す目安で、CPU時間や処理性能の比率ではない。右は操作卓から区切る場合で、機械に組み込まれた制御用のプログラムが区画を管理する。当時は、VMがPR/SMの支援を使う方法もあった。</figcaption>
</figure>

日本の大型機にも、同じような機能がありました。日立製作所は1991年の論文で、1台の大型機の資源を分割し、複数のOSを動かせる追加機構、PRMFを紹介しています[15]。では、VMは要らなくなったのでしょうか。

## 一つの建物を、フロアと部屋に二重で分ける

VMはなくなりませんでした。PR/SMでつくられる区画はLPAR（Logical Partition）と呼ばれ、それぞれ独立してOSを動かします[12]。一方でVM/370から続くソフトも受け継がれ、2001年2月にはz/VMという名前の最初の版が一般提供されました[1][14]。

二つの技術は、重ねて使えます。この二層の構造は、1つの建物を管理の分かれたフロア（LPAR）に分け、あるフロアの中をさらに部屋（z/VMの仮想マシン）に分ける姿にたとえると分かりやすいでしょう。あるフロアには基幹業務のOSを直接置き、別のフロアには管理者役のz/VMを置いて、その中を多数の部屋に分ける使い方です[12][13]。

Linuxを動かす場合も、区画に直接載せる方法と、z/VMの下で複数動かす方法の両方を選べます[13]。

<figure class="history-figure">
<div class="hf-panel hf-panel--new">
<p class="hf-title">建物は1台の大型機、<wbr>フロアが区画、<wbr>部屋が仮想マシン</p>
<div class="hf-build">
<div class="hf-lpar"><p class="hf-tag">区画（LPAR）A</p><div class="hf-pay"><div class="hf-pic"><img src="../images/ibm-mvs-figures/payroll.webp" width="376" height="362" alt="" loading="lazy"></div><p class="hf-label">給与計算</p></div><p class="hf-os">z/OS</p></div>
<div class="hf-lpar hf-lpar--vm"><p class="hf-tag">区画（LPAR）B</p><div class="hf-vms"><div><p class="hf-label">仮想マシン</p><p class="hf-os">Linux</p></div><div><p class="hf-label">仮想マシン</p><p class="hf-os">Linux</p></div></div><p class="hf-os hf-os--vm">z/VM<wbr>（フロアBの<wbr>管理者）</p></div>
<p class="hf-hard hf-wide"><strong>PR/SM</strong><wbr>機械の資源を<wbr>区画に割り当てる</p>
<p class="hf-hard hf-wide hf-hard--base"><strong>1台の大型機</strong><wbr>CPU・主記憶・入出力</p>
</div>
<p class="hf-point">機械の機能で区切り、<wbr>その中をソフトで<wbr>さらに分ける</p>
</div>
<figcaption>図2：二重の区切り。[4][12][13]を基に筆者作成。使い方の一例で、Linuxは区画に直接載せることもできる。実機全体が止まる障害では、AとBの両方が止まる。給与計算の絵はAIで生成したイメージ。</figcaption>
</figure>

区画には、機械の資源が割り当てられます。割り当て済みの主記憶（データを一時的に置いておくメモリ）は、区画どうしで同時に共有できません[12]。一方のCPUは専用か共有かを選べ、共有分は設定した「重み」に応じて相対的に配分される仕組みです[12]。

たとえば重みが200と100で、両方の区画が忙しければ、CPUを使える時間はおおむね2対1になります[12]。使用量に上限を設けていなければ、片方が使わない分を、もう片方が使うこともできます[12]。

## 別売りの追加機能から、すべてのOSが乗る土台へ

2003年のIBMの大型機z990では、区切らない「ベーシックモード」がなくなり、LPARを使う動作だけに対応するようになりました[13]。前の世代のz900にはあった、LPARを介さない動作の仕方が姿を消したのです[13]。ただし、複数の区画に分ける義務はなく、1区画だけで使うことは今もできます[12]。

<figure markdown="span">
  ![倉庫に置かれた、黒い縦長の箱形コンピュータの正面。左上に「IBM」の文字がある](images/ibm-lpar/ibm-z890-2011.jpg){ width="380" loading=lazy }
  <figcaption>z990と同じく、LPARを使う動作だけに対応したIBM z890。z990の翌年に登場した機種で、本文のz990そのものではない[17]。2011年3月撮影。写真：Patrick Finnegan（<a href="https://commons.wikimedia.org/wiki/File:IBM_z890_Front_closed_(5568653633).jpg">Wikimedia Commons</a>、<a href="https://creativecommons.org/licenses/by/2.0/deed.ja">CC BY 2.0</a>、縮小して掲載）</figcaption>
</figure>

1988年のPR/SMは、必要な顧客が買い足す機能でした[4][10]。15年後のz990では、OSを直接動かす場合も、z/VMを通して動かす場合も、必ずLPARが土台になります[13]。いつ、どんな理由で標準の機能に変わったのかまでは、今回の資料では分かりませんでした。

二つの流れを振り返ってみます。IBMは1972年にVM/370を発表し[1]、仮想マシンの処理の一部を機械に任せる技術を育ててきました[2]。1980年8月までには、SIEを使うVMが社内の開発に使われています[3]。一方、VMなしで柔軟に区切れる製品は、Amdahl社が先に出しました[5][7]。関わりの深い技術を持っていても、製品で先を行けるとは限りません。

<figure class="history-figure">
<div class="hf-panel hf-panel--new">
<p class="hf-title">VMなしで区切る製品は、<wbr>Amdahl社が先だった</p>
<table class="hf-years"><thead><tr><th scope="col">年</th><th scope="col">IBM</th><th scope="col">Amdahl社</th></tr></thead><tbody><tr><th scope="row">1970</th><td></td><td>アムダールが<wbr>IBMを離れて<wbr>創業</td></tr><tr><th scope="row">1972</th><td><strong>VM/370</strong>を<wbr>発表</td><td></td></tr><tr><th scope="row">1980</th><td>SIEを使う<wbr>VMが<wbr>社内で実用に</td><td></td></tr><tr><th scope="row">1981</th><td>370-XAを<wbr>発表</td><td></td></tr><tr><th scope="row">1984</th><td>VM/XA<wbr> Migration<wbr> Aidを提供</td><td><strong>MDF</strong>を紹介</td></tr><tr><th scope="row">1985</th><td></td><td>スウェーデンに<wbr>MDF搭載機を<wbr>設置</td></tr><tr><th scope="row">1986</th><td></td><td>MDFの設置が<wbr>100件目に</td></tr><tr><th scope="row">1988</th><td><strong>PR/SM</strong>を<wbr>発表。<wbr>有償の<wbr>追加機能</td><td></td></tr><tr><th scope="row">2003</th><td><strong>z990</strong>が<wbr>LPARを使う<wbr>動作だけに</td><td><span class="hf-none">（省略）</span></td></tr></tbody></table>
</div>
<figcaption>図3：追加機能が土台になるまで。[1][3][5][6][7][8][9][10][13]を基に筆者作成。年の間隔は実際の長さと異なる。z990でも、1区画だけで使うことはできる。</figcaption>
</figure>

## どれほど区切っても、建物は一つ

区切ることの利点は、障害が起きたときに表れます。ある区画の中でソフトの障害が起きてOSが止まっても、ほかの区画は動き続けられます[4]。給与計算の隣で新しいOSの試験に失敗しても、給与計算の区画まで止まるわけではありません。

それでも、建物は1つです。区画が共有する機械の故障では、すべてのフロアが一度に止まることもあります[4]。

1台が丸ごと止まっても業務を続けるには、別の実機で処理を引き継げるようにしておく必要があります。次回の[Parallel Sysplexの記事](ibm-parallel-sysplex.md)では、複数のOSが実機をまたいで協力する仕組みを見ていきます。

[連載の目次へ戻る](ibm-mainframe-series.md)

## 参考資料

1. IBM、[z/VM History: Timeline](https://www.ibm.com/support/pages/zvm/history/timeline.html)。VM/370、VM/XA Migration Aid、z/VMの年。
2. P. H. Gum（1983年）、[System/370 Extended Architecture: Facilities for Virtual Machines](https://www.ibm.com/support/pages/zvm/history/50th/s370eavm.pdf)、*IBM Journal of Research and Development*、Vol. 27、No. 6、530〜544ページ（参照は530〜531ページ）。代行の手間、アシスト、370-XAの仕組み。
3. Melinda Varian（1997年）、[VM and the VM Community: Past, Present, and Future](https://www.leeandmelindavarian.com/Melinda/25paper.pdf#page=50)、SHARE 89、PDFの50・52〜53ページ。IBM社内のVMの開発とVM/XA Migration Aidの経緯。
4. T. L. Borden、J. P. Hennessy、J. W. Rymarczyk（1989年）、[Multiple operating systems on one processor complex](https://www.bitsavers.org/pdf/ibm/IBM_Systems_Journal/281/ibmsj2801H.pdf)、*IBM Systems Journal*、Vol. 28、No. 1、104〜123ページ。区画が必要になった事情、物理的な分割、PR/SM、障害の範囲。
5. Amdahl社、[Corporate Background 1970–1995](https://www.1000bit.it/ad/bro/amdahl/Amdahl-First-25-Years.pdf#page=7)、PDFの7ページ下部の年表。1984年11月のMDF。
6. Amdahl社の社内報、[Amdahl Update（1990年11月）](https://bitsavers.trailing-edge.com/pdf/amdahl/update/199011_Amdahl_Update.pdf#page=21)、21ページ。MDFの設置の記録。
7. Datapro、[Amdahl 580 Systems（1985年9月）](https://www.bitsavers.org/pdf/amdahl/datapro/70C-035MM-10_8509_Amdahl_580.pdf)。発売当初のMDFの機能。
8. Datapro、[Amdahl 580 Series（1987年7月、1988年7月追補）](https://www.bitsavers.org/pdf/amdahl/datapro/70C-035MM-10_8707_Amdahl_580.pdf)。MDFの区画数とPR/SMへの評価。
9. Mark Smotherman（Clemson大学）、[People Involved with ACS](https://mark.people.clemson.edu/acs_people.html)。ジーン・アムダールの経歴。
10. Tech Monitor（1988年2月15日）、[IBM unveils Enterprise Systems Architecture 16Tb addressing, new 3090E, 4381E models](https://techmonitor.ai/?p=242299)。PR/SMの発表と価格。
11. Tech Monitor（1988年2月18日）、[IBM follows the trail blazed by Amdahl Corp with Processor Resource/System Manager](https://techmonitor.ai/?p=221709)。PR/SMとMDFの関係。
12. IBM、[Introduction to Logical Partitions](https://www.ibm.com/support/pages/introduction-logical-partitions)。LPARの独立性、CPUの共有と重み。
13. IBM Redbooks（2003年）、[IBM eServer zSeries 990 Technical Introduction](https://www.redbooks.ibm.com/redbooks/pdfs/sg246863.pdf)。ベーシックモードの廃止とLinuxの動かし方。
14. IBM、[VM News and VM Site Changes for 2001](https://www.ibm.com/support/pages/zvm/siteinfo/change01.html)。z/VMの一般提供日。
15. 日立評論（1991年2月号）、[大形プロセッサグループHITAC M-680E・M-660Eモデル](https://www.hitachihyoron.com/jp/pdf/1991/02/1991_02_07.pdf)、Vol. 73、No. 2、157〜164ページ。プロセッサ資源分割管理機構。
16. Datapro（1988年5月）、[IBM 3090 Series Product Enhancement](https://bitsavers.trailing-edge.com/pdf/datapro/datapro_reports_70s-90s/IBM/70C-504MK-47_8805_IBM_3090.pdf)。PR/SMの提供予定とMDFとの関係。
17. IBM Redbooks（2004年）、[IBM eServer zSeries 890 Technical Introduction](https://www.redbooks.ibm.com/redbooks/pdfs/sg246310.pdf#page=125)。z890もLPARだけに対応すること（写真の説明）。
