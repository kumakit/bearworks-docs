# 遅いCPUで、1台の限界を超える ── Parallel Sysplexが、複数の大型機に同じデータを扱わせるまで

この記事の内容は、[12ページのコミック](ibm-parallel-sysplex-comic.md)でも読めます。

1994年4月6日、IBMは複数の大型コンピュータ（大型機）を束ねて動かす仕組み、Parallel Sysplex（パラレル・シスプレックス）を発表しました[5]。新しい大型機の9672、共有の装置カップリング・ファシリティ（Coupling Facility）、それらをつなぐ高速のリンク、ソフトの拡張からなります[7]。

目を引いたのは、新機種9672に載ったCPU（計算や制御を担う中核部品）単体の速さです。速さの目安であるMIPS（1秒に何百万個の命令を実行できるかを示す値で、業務や測り方で変わる）の資料では、当時の上位機9021-711がCPU1個で約63、初代の9672は約15でした[13]。別の資料では63と13.8で[9]、どちらで見ても、おおよそ4分の1です。IBMの設計者の論文も、初代9672のCPUを以前の世代の大型機3090に相当すると位置づけています[4]。

1個あたりの力が以前の世代並みにとどまる新機種で、どうやって大きな仕事をこなすのでしょうか。話は、IBMがなぜ遅いCPUを選んだのかから始まります。

## 安く作れる半導体への移行と、1台に詰め込む限界

従来の上位機にはバイポーラー（従来の上位機を支えてきた方式の半導体）が使われていましたが、9672ではCMOS（費用を抑えられる別方式の半導体）へ切り替わりました[1]。IBMは費用を下げるためにCMOSへ移り、必要な処理の量は複数のシステムを組み合わせて満たす方針をとったのです[1]。

もっとも、複数のシステムを組み合わせる理由はCMOSの遅さばかりではありません。コンピュータの速さには「1件が終わるまでの時間」と「全体でさばける量」の二つがあり、この記事で扱う「力」は主に後者の処理量を指します。当時は、取引の量が1台で出せる力を超える顧客も出ていました[2][5]。

<figure markdown="span">
  ![扉を開けた大型コンピュータの中身と、扉を閉じた筐体を並べた白黒写真](images/ibm-sysplex/ibm-9021.jpg){ loading=lazy }
  <figcaption>従来方式の上位機、IBM 9021の一部。詳しい型番は確認できていない。写真：Göteborgs stadsmuseum（<a href="https://commons.wikimedia.org/wiki/File:IBM_9021_(1).jpg">Wikimedia Commons</a>、<a href="https://creativecommons.org/licenses/by/4.0/deed.ja">CC BY 4.0</a>）</figcaption>
</figure>

処理量を増やすだけなら、1台の大型機の中にCPUを何個も足せばよさそうに見えます。ところが1台の中でCPUを増やしても、CPUどうしの調整の手間のため、増やした分だけは力が伸びません[9]。例えば、同じ速さのCPUを10個積んだ9021-9X2は全体で484.5MIPS、1個あたりに直すと約48MIPSで、1個だけのときの約63より下がります[9]。

つまり「1台の中にCPUを増やすこと」には効率の壁がありました。そこで、独立した大型機や、[LPARの記事](ibm-lpar-zvm.md)で扱ったように1台の大型機を論理的に分けた区画で、それぞれOS（コンピュータ全体を管理する基本ソフト）を動かします。その一つひとつを「システム」と数え、「システムどうしをつなぐこと」で力を伸ばす道へ進みます。では、システムの数を増やせば、すぐに大きな仕事が片づくのでしょうか。

## 残り1個の在庫を、2台で同時に売らない難しさ

複数のシステムに仕事を分ける方法の一つは、担当するデータをあらかじめ分けておくことです。では、どのシステムからも同じデータを読み書きできるようにするには、どうすればよいのでしょうか。それには、二つの問題を解く必要があります。説明のための架空の例として、残り1個になった商品の在庫データを2台のシステムで扱う場面を考えてみましょう。

一つ目は、同時に更新して中身が食い違う問題です。2台が同時に「在庫は1個」と読み取って販売を進め、それぞれ0個に書き換えてしまえば、1個しかない商品を二人に売る手違いが起きます。そこで、売れるかどうかを判断する前にロック（更新の順番を整理する鍵）を取り、最新の在庫を確かめます。在庫を減らして更新を確定するまで、もう一方には待ってもらいます。

二つ目は、各システムが持つキャッシュ（手元のメモにあたるデータの控え）が古くなることです。片方がロックを取って在庫を0個に減らしても、もう片方の手元のメモに「在庫は1個」という古い控えが残っていれば、それを見て誤って売ってしまいます。誰かが更新したら、ほかのシステムの手元のメモも古いと分かる仕組みが欠かせません。

IBMのデータベース（整理されたデータの集まり）を管理するソフトであるIMSには、2つのシステムが同じデータを扱う方式が1981年から備わっていました[3]。しかし、元IBMフェロー（最高位の技術職）のマイク・スワンソン（Mike Swanson）は、この方式はロックの確認をシステム間のメッセージのやり取りで行っていたため、2台を超えて増やすのは難しいと見られていたと振り返ります[5]。台数が増えるほど膨らむ「聞いて回る手間」を、どう減らせばよいのでしょうか。

## 聞いて回らず、共有の装置で一か所に確かめる

この課題に対するIBMの答えが、共有の装置であるカップリング・ファシリティでした[7]。システムどうしが互いに通信して聞いて回る代わりに、全員が高速のリンクでこの装置へつながり、一か所で状態を確かめる方式に改めたのです[7]。

<figure class="history-figure history-figure--pair">
<div class="hf-panel hf-panel--emu">
<p class="hf-title">従来：<wbr>たがいに聞いて<wbr>確かめる</p>
<div class="hf-layers">
<div class="hf-lrow hf-lrow--2"><p>システムA</p><p>システムB</p></div>
<p class="hf-soft">↔ <strong>ロックの確認</strong><wbr>AとBが<wbr>通信でやり取り</p>
<p class="hf-hard hf-hard--base"><strong>共有ディスク</strong><wbr>データの保存先</p>
</div>
<p class="hf-point">2台を超えて<wbr>増やすのは<wbr>難しいと<wbr>見られていた</p>
</div>
<div class="hf-panel hf-panel--new">
<p class="hf-title">Parallel Sysplex：<wbr>一か所で<wbr>確かめる</p>
<div class="hf-layers">
<div class="hf-lrow"><p>システム<wbr>A</p><p>システム<wbr>B</p><p>システム<wbr>C</p></div>
<p class="hf-hard hf-hard--tall">↕ <strong>カップリング・<wbr>ファシリティ</strong><wbr>ロック、<wbr>キャッシュ、<wbr>リスト</p>
<p class="hf-hard hf-hard--base"><strong>共有ディスク</strong><wbr>データの保存先</p>
</div>
<p class="hf-point">最大32のシステムを<wbr>つなげる</p>
</div>
<figcaption>図1：聞いて回るか、一か所で確かめるか。[1][3][5][6]を基に筆者作成。左はIMSで2つのシステムが同じデータを扱う方式。右でも、各システムは共有ディスクを直接読み書きし、ロックの取り合いが起きたときはシステムどうしの話し合いが残る。カップリング・ファシリティは一つにまとめて示したが、複数を使う構成もある。</figcaption>
</figure>

業務データを長く保存する場所は、各システムから読み書きできる共有ディスク（共通の記憶装置）です[6]。カップリング・ファシリティは、更新の順番を整理する鍵の「ロック」、手元の控えが新しいかを管理する「キャッシュ」、共有の仕事の列などを扱う「リスト」という3種類の仕組みを受け持ちます[1]。使い方によっては、更新したデータそのものもここに置き、後から共有ディスクへ書き出します[1][2]。

先ほどの架空の在庫の例で見ると、あるシステムがロックを取って在庫を更新すると、カップリング・ファシリティの仕組みにより、ほかのシステムの手元にある古い控えに「使えない」という印が付きます[1]。その際、相手のソフトの処理に割り込まずに、つなぐ部分の専用の仕組みが印を書き換えるのが特徴です[1]。印が付いた側は手元のメモが古いと分かるため、最新の在庫を読み直して食い違いを防げます。残りが0個なら売らない、と判断するのは業務のソフトの役目です。

<figure class="history-figure">
<div class="hf-panel hf-panel--new">
<p class="hf-title">残り1個を、<wbr>二重に売らない</p>
<table class="hf-years hf-years--steps"><thead><tr><th scope="col">順番</th><th scope="col">システムA</th><th scope="col">共有の<wbr>装置</th><th scope="col">システムB</th></tr></thead><tbody><tr><th scope="row">はじめ</th><td>控え：<wbr><strong>在庫1</strong></td><td>両方の<wbr>控えを<wbr>登録</td><td>控え：<wbr><strong>在庫1</strong></td></tr><tr><th scope="row">1</th><td>ロックを<wbr>取り、<wbr>在庫1を<wbr>確かめる</td><td>Aの<wbr>ロックを<wbr>記録</td><td>ロックを<wbr>待つ</td></tr><tr><th scope="row">2</th><td>在庫を<wbr><strong>0に更新</strong></td><td>Bの控えに<wbr>無効の印</td><td>古い控えは<wbr>使えない</td></tr><tr><th scope="row">3</th><td>確定し、<wbr>ロックを<wbr>返す</td><td>Bの<wbr>ロックを<wbr>記録</td><td>ロックを<wbr>取り、<wbr>最新の<wbr><strong>在庫0</strong>を<wbr>確かめる。<wbr>売らない</td></tr></tbody></table>
</div>
<figcaption>図2：残り1個の在庫を、2台で扱うとき。[1]を基に筆者作成。共有の装置はカップリング・ファシリティ。考え方を示す架空の例で、細かな順番はデータベースによって異なる。売らないと判断するのは業務のソフト。</figcaption>
</figure>

さらに、返事の待ち方にも割り切りがありました。カップリング・ファシリティへの短い問い合わせでは、OSが別の仕事に切り替えるより、その場で返事を待つほうが手間が少なく、反対に時間のかかる要求では、返事が来るまでCPUが別の仕事を進められる方式も使います[1]。ロックの取り合いが起きたときにはシステムどうしの話し合いが残りますが[1]、確認を一か所に集めた効果は数字にどう表れたのでしょうか。

## 16システムへ増やし、7.4倍の処理量を引き出す

効果は実測のデータに表れています。IBMの設計者は1997年の論文で、すべてのシステムが同じデータを使える条件のもと、9672でCICS（端末などから届く仕事をさばくソフト）とIMSを使う取引処理を測りました。2システムから16システムへ増やすと、1秒あたりの取引の件数は7.4倍になりました[2]。理想の8倍との差は、追加した1システムあたり平均で約0.5%です[2]。

一方、共有に伴う負担の多くは、1つのシステムから2つでの共有に移る段階で生じます[2]。同じ論文は、別に調べた4つの本番環境で、システムを連携させる処理が全体の処理能力の約10%を使うと見積もりました[2]。

もっとも、複数のシステムを使うには、データをシステムごとに分けて担当させる方式という別の道もありました[2]。担当の中で終わる仕事に向く反面、担当をまたぐ仕事や偏りが課題になります[2]。IBM自身も別のデータベース製品ではこの分ける方式を使っており[2]、スワンソンは、社内外で共有が必要かどうか大きな議論があったと振り返っています[5]。

議論を経て共有の仕組みを打ち出したIBMですが、発表の日にすべてがそろったわけではありません。

## 1994年の発表から、使えるデータがそろうまで

歴史をさかのぼると、[MVSの記事](ibm-mvs.md)で扱った大型機向けOSの流れのなかで、1990年にシステムどうしが通信できる基本のSysplexが出ていました[8]。その土台の上に1994年4月6日のParallel Sysplex発表があり[5]、最大32のシステムをつなげる枠組みが示されます[1]。1台の大型機を分け、それぞれの区画で動くOSを別々のシステムとして参加させることもできます[12]。

ただし、データベースごとの対応は後から順に進みました。多数のシステムでデータを共有する機能は、IMSのデータベースが1995年の第2四半期、同じくデータベース管理ソフトのDB2が同年の第4四半期、CICSで使うVSAMというファイルが1996年の第4四半期に一般提供されました[6]。発表から時間をかけて、共有できるデータの種類が広がっていきました。

<figure markdown="span">
  ![黒い箱形の大型コンピュータ。正面に赤い縦の帯がある](images/ibm-sysplex/ibm-s390-g4-1998.jpg){ width="420" loading=lazy }
  <figcaption>CMOSの第4世代、IBM S/390 Parallel Enterprise Server G4。1998年撮影。写真：Gerd Eichmann（<a href="https://commons.wikimedia.org/wiki/File:IBM_S-390_Parallel_Enterprise_Server-02-1998-gje.jpg">Wikimedia Commons</a>、<a href="https://creativecommons.org/licenses/by-sa/4.0/deed.ja">CC BY-SA 4.0</a>、縮小して掲載）</figcaption>
</figure>

機械の世代交代も段階的でした。IBMは1994年4月に従来方式による最上位の大型機9X2も発表しており[7]、従来の大型機の一部もカップリング・ファシリティにつなげました[1]。そして1997年6月、第4世代（G4）でCMOSのCPUが従来の上位機種9021-711に並び、製品の移行を終えました[4][7]。

<figure class="history-figure">
<div class="hf-panel hf-panel--new">
<p class="hf-title">仕組みが先に出て、<wbr>CPUとデータの対応が<wbr>追いかけた</p>
<table class="hf-years hf-years--steps"><thead><tr><th scope="col">年</th><th scope="col">つなぐ<wbr>仕組み</th><th scope="col">CPU</th><th scope="col">データ共有<wbr>への対応</th></tr></thead><tbody><tr><th scope="row">1990</th><td>基本の<wbr>Sysplex</td><td></td><td></td></tr><tr><th scope="row">1994</th><td><strong>Parallel<wbr> Sysplex</strong></td><td>初代CMOS<wbr>（G1）と、<wbr>従来方式の<wbr>9X2</td><td></td></tr><tr><th scope="row">1995</th><td></td><td>第2世代<wbr>（G2）</td><td>IMS、<wbr>DB2</td></tr><tr><th scope="row">1996</th><td></td><td>第3世代<wbr>（G3）</td><td>VSAM</td></tr><tr><th scope="row">1997</th><td></td><td><strong>第4世代<wbr>（G4）</strong>が<wbr>従来機に<wbr>並ぶ</td><td></td></tr></tbody></table>
</div>
<figcaption>図3：遅いCPUが追いつくまで。[4][6][7][8]を基に筆者作成。G4の「並ぶ」は、9021-711とのCPU1個どうしの比較。「データ共有への対応」は、多数のシステムで共有する機能が一般提供された時期。IMSには、1994年より前から2つのシステムで共有する方式があった。</figcaption>
</figure>

こうしてハードとソフトが段階的にそろうなか、顧客はこの仕組みをどう使ったのでしょうか。事例を見ると、処理量の拡大とは異なる動機も見えてきます。

## つないだ理由は、処理の量とは限らない

実例の一つに、英国の金融機関アビー・ナショナル（Abbey National）が1996年に計画を始めた取り組みがあります[10]。同社は約5.5km離れた二つのデータセンターを対象に、IBMの大型機3090やアムダール（Amdahl）社の大型機5995を、IBMの大型機ES/9021へ置き換えました[10]。

この導入では運用の柔軟さとソフトの料金の削減が利点とされました[10]。ただ、当時はまだソフトの制約があり、機能を十分には使えていなかったとされています[10]。

仕組みが複雑なこともあり、導入の進み方はやや遅かったとされます[5]。一方で、複数の機械の能力を合算してソフトの料金を計算できる制度もありました[6][11]。料金の優遇を受けるため、必要最小限の機能だけを連携させた顧客もいました[5]。

## 1台を外しても残りが動く運用と、その先へ

複数のシステムが同じデータを扱える仕組みは、業務を止めない運用にも道を開きました。1つのシステムを保守で外すとき、新しい仕事を残りのシステムへ回して動き続けられるからです[12]。

もちろん、つなぐだけで無条件に止まらなくなるわけではありません。故障のときは途中だった仕事の回復が別に要りますし、残る側の余力や、カップリング・ファシリティの予備も必要になります[12]。すべての装置が同じ建物にあれば建物ごとの災害には備えられないため、離れた場所にまたがる構成は、災害への備えとして別に用意される仕組みです[12]。

台数を増やしても、同じデータを使う者どうしの確認に手間がかかれば、全体の処理量は思うように伸びません。Parallel Sysplexは、その確認を速くする共有の装置を置くことで、台数を力に変えようとしました。次回の[Linuxの記事](ibm-linux-on-z.md)では、IBMの外で生まれたOSが大型機に載るまでを見ていきます。

[連載の目次へ戻る](ibm-mainframe-series.md)

## 参考資料

1. J. M. Nick、B. B. Moore、J.-Y. Chung、N. S. Bowen（1997年）、[S/390 cluster technology: Parallel Sysplex](https://www.bitsavers.org/pdf/ibm/IBM_Systems_Journal/362/nick.pdf)、*IBM Systems Journal*、Vol. 36、No. 2、172〜201ページ。設計の目的とカップリング・ファシリティの仕組み。
2. G. M. King、D. M. Dias、P. S. Yu（1997年）、[Cluster architectures and S/390 Parallel Sysplex scalability](https://www.bitsavers.org/pdf/ibm/IBM_Systems_Journal/362/king.pdf)、同号、221〜241ページ。データを分ける方式との比較と、システムを増やしたときの測定（235〜238ページ）。
3. N. S. Bowen、D. A. Elko、J. F. Isenberg、G. W. Wang（1997年）、[A locking facility for parallel systems](https://www.bitsavers.org/pdf/ibm/IBM_Systems_Journal/362/bowen.pdf)、同号、202〜220ページ。IMSのデータ共有の歴史。
4. G. S. Rao、T. A. Gregg、C. A. Price、C. L. Rao、S. J. Repka（1997年）、[IBM S/390 Parallel Enterprise Servers G3 and G4](https://www.bitsavers.org/pdf/ibm/IBM_Journal_of_Research_and_Development/414/rao.pdf)、*IBM Journal of Research and Development*、Vol. 41、No. 4/5、397〜404ページ。CMOSの世代と従来機の比較（表1）。
5. Peter Enrico（2024年）、[Parallel Sysplex and Data Sharing turn 30! A Retrospective and Lessons Learned](https://www.epstrategies.com/library/content/Enrico.Parallel.30th.2024.pdf#page=19)。マイク・スワンソンの回想と、導入の実情。
6. IBM Redbooks、[OS/390 Parallel Sysplex Configuration, Volume 1: Overview](https://www.redbooks.ibm.com/redbooks/pdfs/sg245637.pdf#page=45)、SG24-5637-00、2000年8月、11ページと21〜22ページ。料金の制度と、データベースごとの提供時期。
7. IBM、[A Brief History of the IBM ES/9000, System/390 and zSeries](https://www.computermuseum.org.uk/fixed_pages/sys390.pdf)（The Centre for Computing Historyの掲載）、2〜3ページ。1994年の発表と1997年の移行完了。
8. David Raften（2007年）、[Avoiding Perplexation about Sysplex: It’s as Easy as A, B, CF!](https://public.dhe.ibm.com/s390/zos/racf/pdf/NY_Metro_2007_04_24_Sysplex_Overview.pdf#page=16)、16ページ。1990年の基本のSysplex。
9. Cheryl Watson（1998年）、[TUNING Letter 1998, No. 6](https://s3-us-west-1.amazonaws.com/watsonwalker/ww/wp-content/uploads/2016/02/23214919/tl9806.pdf#page=16)、16〜18ページ。9021と初代9672の性能値。
10. Computing（1998年6月9日）、[Abbey National goes the distance with Sysplex](https://www.computing.co.uk/news/1842640/abbey-national-goes-distance-sysplex)。導入の事例。
11. Sean Hallahan（1999年5月4日）、*Computing*、[Parallel Sysplex – tales from the mainframe](https://www.computing.co.uk/analysis/1817886/parallel-sysplex-tales-mainframe)。料金制度と利用の実情。
12. Availability Digest（2008年4月）、[Parallel Sysplex – Fault Tolerance from IBM](https://www.availabilitydigest.com/public_articles/0304/ibm_sysplex.pdf)。停止時の動きと災害への備え。
13. Roy Longbottom（2017年7月）、[Computer Speed Claims 1980 to 1996](https://www.researchgate.net/publication/318793086_Computer_Speed_Claims_1980_to_1996)のIBM機種の一覧。9021-711と初代9672の性能の参考値。
