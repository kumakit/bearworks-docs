# 本命の機能を、後回しにしたIBM ── System/370と仮想記憶、先に買った顧客が払った代償

この記事の内容は、[12ページのコミック](ibm-system-370-comic.md)でも読めます。

1969年の秋、ボブ・エバンス（Bob O. Evans）は、IBMの開発部門（Systems Development Division）の責任者に就く直前に、思いがけない事実を知りました[5][7][8]。次の主力製品「System/370」の最初の機種には、「仮想記憶」という機能を載せない計画になっていたのです[5][7][8]。System/370は、1964年に発表された[System/360](ibm-system-360.md)の後継となる製品系列です[1]。

エバンスは、これを根本的な間違いだと考えました[5]。法廷での本人の証言によると、10月に着任してから1時間以内に開発チームから数人を自ら選び、System/370向けの仮想記憶の計画作りに専念させたといいます[5]。

仮想記憶とは、小さなメモリを大きく見せる仕組みです。後続の機種で採り入れる構想はありましたが、具体的な計画は固まっていませんでした[8]。新任の責任者は、なぜそこまでこだわったのでしょうか。まずは、当時のプログラマーが抱えていた悩みから見ていきます。

## プログラマーは、メモリの「荷造り」に追われていた

1960年代から1970年代初頭にかけて、コンピュータを使ううえでの大きな壁は、主記憶（計算中のプログラムやデータを置くメモリ）の小ささにありました。容量が限られているため、大きなプログラムは丸ごと載せられないことがありました[3][10]。

そこでよく使われたのが、プログラマーがプログラムをいくつもの塊に分け、どの順番で主記憶に出し入れするかを、あらかじめ決めておく方法です[3][10]。いわば、小さな箱に荷物を詰め替える「荷造り」の段取りを、人が考えていたのです。この作業は、プログラマーの大きな負担でした[3][10]。

仮想記憶は、こうした手間の多くを機械とOS（コンピュータ全体を管理する基本ソフト）に任せる仕組みです[3][5][6]。ディスクなどの補助記憶を、あたかも主記憶の一部であるかのように見せかけ、必要なデータの出し入れを自動で行います[3][5][6]。

<figure class="history-figure history-figure--pair">
<div class="hf-panel hf-panel--emu">
<p class="hf-title">人が荷造りする</p>
<div class="hf-item"><div class="hf-book"><img src="../images/ibm-system-370-figures/program.webp" width="480" height="286" alt="" loading="lazy"></div><p class="hf-label">大きなプログラム</p><div class="hf-arrow" aria-hidden="true"></div></div>
<div class="hf-frame">
<div class="hf-band"><strong>分け方と順番を、<wbr>人が決める</strong><span>プログラマーが<wbr>出し入れの手順を組む</span></div>
<div class="hf-item"><div class="hf-machine hf-duo"><img src="../images/ibm-system-370-figures/plan.webp" width="480" height="366" alt="" loading="lazy"></div><div class="hf-arrow" aria-hidden="true"></div></div>
<div class="hf-item"><div class="hf-pic"><img src="../images/ibm-system-370-figures/desk.webp" width="480" height="350" alt="" loading="lazy"></div><p class="hf-label">主記憶（小さな机）</p></div>
</div>
<p class="hf-note">※ プログラムごとに、<wbr>手順を考える</p>
</div>
<div class="hf-panel hf-panel--new">
<p class="hf-title">機械とOSに任せる<wbr>（仮想記憶）</p>
<div class="hf-item"><div class="hf-book"><img src="../images/ibm-system-370-figures/program.webp" width="480" height="286" alt="" loading="lazy"></div><p class="hf-label">大きなプログラム</p><div class="hf-arrow" aria-hidden="true"></div></div>
<div class="hf-frame">
<div class="hf-band"><strong>必要な分だけ、<wbr>自動で運ぶ</strong><span>残りは<wbr>ディスクに置いておく</span></div>
<div class="hf-item"><div class="hf-machine hf-duo"><img src="../images/ibm-system-370-figures/computer.webp" width="480" height="255" alt="" loading="lazy"><img src="../images/ibm-1401-figures/disk.webp" width="420" height="356" alt="" loading="lazy"></div><div class="hf-arrow" aria-hidden="true"></div></div>
<div class="hf-item"><div class="hf-pic"><img src="../images/ibm-system-370-figures/desk.webp" width="480" height="350" alt="" loading="lazy"></div><p class="hf-label">主記憶（小さな机）</p></div>
</div>
<p class="hf-note">※ 机（主記憶）の<wbr>広さは変わらない</p>
</div>
<figcaption>図1：荷造りを、人から機械へ。[3][10]を基に筆者作成。箱はプログラムを分けた塊、机は主記憶をたとえたもの。絵はAIで生成したイメージで、実物の再現ではない。</figcaption>
</figure>

System/370の仮想記憶では、最大16メガバイトもの主記憶があるかのように扱うことができました[3][6][8]。当時の機械が実際に積んでいた主記憶は、その100分の1ほどのこともありました[6]。

<figure markdown="span">
  ![金属の四角いケースに入った部品が、すき間なく並ぶ電子基板](images/ibm-system-370/ibm-monolithic-memory-card.jpg){ loading=lazy }
  <figcaption>IBMの半導体メモリの基板。撮影者の説明では、System/370 Model 145で初めて使われた種類。写真：Mafrmt00（<a href="https://commons.wikimedia.org/wiki/File:IBM_monolithic_memory_card.jpg">Wikimedia Commons</a>、<a href="https://creativecommons.org/licenses/by-sa/4.0/">CC BY-SA 4.0</a>、縮小して掲載）</figcaption>
</figure>

もっとも、実際のメモリ容量そのものが増えるわけではありません。データの置き方や処理の順番への配慮も、引き続き必要でした[11]。それでも、分割と出し入れの手間の多くを、人の手から離せる仕組みでした。

それほど便利な仕組みが、なぜ最初の機種に採用されなかったのでしょうか。理由は1つではありませんでした。

## 計画から外れたのには、社内の事情があった

仮想記憶は、IBMが初めて生み出した技術ではありません。1962年に正式公開された英国マンチェスター大学の「Atlas」が先駆けであり、1960年代にはバローズ（Burroughs）やGE、RCAといった他社にも採用例がありました[10][16]。

IBM自身も、System/360のModel 67という機種で先に仮想記憶を実現していました[5][6][9]。しかし、専用のOSである「TSS」の開発がひどく難航します[5][6][9]。1966年末には計画の中止まで検討され、1967年にようやく提供された後も、1968年2月には今後の開発の約束を取り下げました。顧客の抗議を受けて、翌年4月にこの決定を撤回しています[5][6][9]。

開発の人手には限りがあり、仮想記憶の効果にもはっきりしない点がありました[8]。もっとも、1969年にIBMの研究者セイヤー（Sayre）らが報告した実験では、プログラムの作り方に気を配れば、機械任せの方式でも人が組んだ手順に十分対抗できると示されています[11]。

仮想記憶の必要性を訴えていたのはエバンスだけではありません。現場の技術者は、1967年の段階から社内に提案を続けていました[3]。エバンスが着任する前の1969年6月には、営業部門の幹部だったC・B・ロジャーズ（C. B. Rogers Jr.）が、当時の開発部門の責任者ブランスコム（Branscomb）に対し、仮想記憶は1970年代初めの市場に欠かせず、対応が1973年や1974年になるのでは遅すぎると訴えています[5]。

必要だという声は、社内の複数の部門から上がっていました。残る問題は、時間でした。

## 発表を待つか、先に出すか

エバンスが体制を整えて動き出したものの、1969年の終わりには、1970年半ばに予定されていた最初の発表に仮想記憶を間に合わせるのは難しくなっていました[5]。IBMの技術者だったベイルズ（Bayles）は後年、仮想記憶への対応が遅れたのは、OSを1つに絞るかどうかをめぐる社内の論争のためだったと振り返っています[9]。

エバンスは発表や出荷を遅らせることも考えましたが、仮想記憶などがそろうまでには、さらに2年以上かかると見込んでいました[5]。

なぜIBMは待たずに先に出したのでしょうか。エバンスは法廷で、競争が激しくなるなか、さらに2年以上待つのは難しいと考え、IBMとして先に出すと決めたと証言しています[5]。仮想記憶のない最初の製品を、「バニラ版（vanilla version）」と呼んでいます[5]。一方、後年の回想では、本人は機能がそろうまで待ちたかったが、上司のスパイク・バイツェル（Spike Beitzel）が1970年から1971年の売り上げと利益の計画を理由に、先行発表を強く求めたと記しています[7]。これはエバンスから見た話で、バイツェル側の言い分は確認できていません。

1970年6月30日、IBMはSystem/370の最初の機種となるModel 155とModel 165を発表しました[6][9][15]。仮想記憶を扱うOSの準備はできておらず、この2機種には住所を変換するための装置も載っていませんでした[6][9]。今回確認した1970年6月の発表資料には、将来の仮想記憶対応を約束する記述は見当たりません[15]。翌1971年5月、IBMはTSSを使っていた顧客を集め、仮想記憶への対応計画を説明しています[9]。

1970年の発表に対する市場の反応は、一様ではありませんでした。業界誌エレクトロニクス（Electronics）の1970年7月20日号によると、大きな革新がないと失望する声がありました[14]。同誌は一方で、従来機からの速度の向上を取り上げ、新しいプリンターやディスク装置にも期待を寄せています[14]。

<figure markdown="span">
  ![無数の表示灯とつまみが並ぶSystem/370の操作パネルに、男性が両手を伸ばす白黒写真](images/ibm-system-370/ibm-370-laval-1972.jpg){ loading=lazy }
  <figcaption>カナダのラヴァル大学の計算機室で使われていたSystem/370。1972年9月撮影。機種名は確認できていない。写真：Yves Tessier、ラヴァル大学図書館（<a href="https://commons.wikimedia.org/wiki/File:Ordinateurs_centraux_348-3-003.jpg">Wikimedia Commons</a>、<a href="https://creativecommons.org/licenses/by-sa/4.0/">CC BY-SA 4.0</a>、縮小して掲載）</figcaption>
</figure>

こうしてSystem/370は、仮想記憶のないまま売り出されました。その影響が先に買った顧客に及ぶのは、2年後のことです。

## 2年後の本命発表、先に買った顧客の負担

1972年8月2日、IBMはSystem/370の仮想記憶を発表しました[3][9]。同時に、新機種のModel 158とModel 168、そして仮想記憶に対応する4つのOS（DOS/VS、OS/VS1、OS/VS2、VM/370）も発表しています[3][9]。

IBMの説明によると、同じようなプログラムと機器構成で比べた場合、命令の実行速度は158が155より20〜40％、168が165より10〜30％向上しました[3]。半導体を使った主記憶などの改良により、価格帯は従来機と同じ範囲に収まったといいます[3]。155や165を買ったばかりの顧客にとっては、穏やかではない話でした。

<figure markdown="span">
  ![扉を外したSystem/370 Model 158。右側の筐体の中に、大量の配線が見える](images/ibm-system-370/ibm-370-model-158-kyoto.jpg){ loading=lazy }
  <figcaption>1972年に発表されたSystem/370 Model 158。京都コンピュータ学院の展示で、内部の配線が見える。2024年撮影。写真：Darklanlan（<a href="https://commons.wikimedia.org/wiki/File:IBM_System370_model_158_open.jpg">Wikimedia Commons</a>、<a href="https://creativecommons.org/publicdomain/zero/1.0/">CC0</a>、縮小して掲載）</figcaption>
</figure>

すでに導入されていた155と165で仮想記憶を使うには、大がかりな改造が必要でした。費用は155が20万ドル、165は40万ドルにのぼり、改造後は毎月の保守費も増えました[6][13]。しかも、IBMが改造の対象としたのは購入機だけで、IBMから借りている機械は対象外でした[13]。改造の提供が始まる時期も、155が1973年4月、165は同年12月と、発表からさらに先の日程でした[13]。

<figure class="history-figure history-figure--checks">
<div class="hf-panel hf-check hf-panel--emu"><p class="hf-title">Model<br>155</p><div class="hf-pic"><img src="../images/system-360-figures/s360-large.webp" width="590" height="367" alt="" loading="lazy"></div><p class="hf-text"><strong>20万ドルの<wbr>改造</strong><br>購入機だけが<wbr>対象。<wbr>1973年4月から</p></div>
<div class="hf-panel hf-check hf-panel--emu"><p class="hf-title">Model<br>165</p><div class="hf-pic"><img src="../images/system-360-figures/s360-large.webp" width="590" height="367" alt="" loading="lazy"></div><p class="hf-text"><strong>40万ドルの<wbr>改造</strong><br>購入機だけが<wbr>対象。<wbr>1973年12月から</p></div>
<div class="hf-panel hf-check hf-panel--new"><p class="hf-title">Model<br>135・145</p><div class="hf-pic"><img src="../images/system-360-figures/s360-medium.webp" width="320" height="281" alt="" loading="lazy"></div><p class="hf-text"><strong>無償の<wbr>現地作業</strong><br>変換の仕組みを<wbr>最初から<wbr>備えていた</p></div>
<div class="hf-panel hf-check hf-panel--new"><p class="hf-title">Model<br>158・168</p><div class="hf-pic"><img src="../images/ibm-system-370-figures/computer.webp" width="480" height="255" alt="" loading="lazy"></div><p class="hf-text"><strong>改造は不要</strong><br>1972年に<wbr>発表された<wbr>新機種</p></div>
<figcaption>図2：仮想記憶を使うために必要だったこと。どの機種でも、対応する新しいOSが必要だった。System/370には、Model 195のように仮想記憶に対応しなかった機種もある。[3][6][8][13][18]を基に筆者作成。絵はAIで生成したイメージで、実物の再現ではない。</figcaption>
</figure>

先に買った顧客の不満は、業界誌の紙面にも表れました。データメーション（Datamation）の1973年8月号は、155や165を買った顧客の怒りを報じています[12]。納入から1年もたたないうちに後継機を発表された顧客もいました[12]。

とりわけ不満を強めたのは、従来のOSに新しい機能が加わらなくなり、保守も近く打ち切られるのではないかという不安でした[12]。新しいソフトや周辺機器の多くを使うには仮想記憶への移行が必要で、改造には高額な費用に加え、5〜8日間の運転停止も必要だと同誌は報じています[12]。IBMは当時、無償保守を終える日を発表したわけではないと説明しました[12]。

英国では、155を購入した12の企業・団体が、利用者団体を通じて無償の改造や保守、値引きを求めました[12]。IBMはこれらの共同要求を認めず、その後は顧客ごとの交渉に移っています[12]。

改造を進めるところ、158への買い替えを決めたところ、今の機械とOSを使い続けるところと、顧客の選択は分かれました[12]。実際に改造した例もあります。米国のクレムソン大学は1976年、中古で購入した165に、IBMに依頼して変換装置を取り付けました[17]。

では、高額な改造費を払ってまで後から足すことになった仕組みとは、機械の中で何をしているのでしょうか。

## 住所はそのまま、置き場所だけを変える仕組み

仮想記憶の核心は、プログラムが使う「住所」と、実際の主記憶の「置き場所」を切り離すことにあります。

プログラムの命令やデータを置く仮想記憶は、「ページ」という小さな区画に分かれています。主記憶には、そのうち必要なページを読み込んでおきます。機械は、OSが管理する対応表をもとに、プログラムが指定した住所が主記憶のどこにあたるかを調べます[3][4]。この働きを「動的アドレス変換」と呼びます[4]。

使おうとしたページが主記憶にないと、「ページフォルト」が起きます。OSは必要なページをディスクから読み込み、対応表を更新します。それから機械が、途中で止まった命令をやり直します[3][4][19]。こうしたやり取りを機械とOSが引き受けることで、プログラム側からは最初からすべてのデータが主記憶に並んでいるように見えます[3][4]。

<figure class="history-figure">
<div class="hf-panel hf-panel--new">
<p class="hf-title">「住所2のデータがほしい」<wbr>とプログラムが頼むと</p>
<div class="hf-frame">
<div class="hf-band"><strong>機械が対応表を調べる</strong><span>対応表はOSが管理する</span></div>
<table class="hf-map">
<thead><tr><th scope="col">プログラムの<wbr>住所</th><th scope="col">実際の<wbr>置き場所</th></tr></thead>
<tbody>
<tr><td>住所1</td><td>主記憶の<wbr>3番</td></tr>
<tr><td>住所2</td><td>主記憶の<wbr>1番</td></tr>
<tr><td>住所3</td><td>主記憶に<wbr>ない</td></tr>
</tbody>
</table>
</div>
<div class="hf-cols hf-cols--2 hf-branch">
<div class="hf-item"><div class="hf-arrow" aria-hidden="true"></div><p class="hf-core">主記憶に<wbr>ある</p><div class="hf-pic"><img src="../images/ibm-system-370-figures/desk.webp" width="480" height="350" alt="" loading="lazy"></div><p class="hf-text">主記憶の<wbr>1番を<wbr>読み書きする</p></div>
<div class="hf-item"><div class="hf-arrow" aria-hidden="true"></div><p class="hf-core">主記憶に<wbr>ない</p><div class="hf-pic"><img src="../images/ibm-1401-figures/disk.webp" width="420" height="356" alt="" loading="lazy"></div><p class="hf-text">（住所3の場合）<br>OSが<wbr>ディスクから<wbr>運び、<wbr>対応表を<wbr>書き換える。<br>機械は<wbr>止まった命令を<wbr>やり直す</p></div>
</div>
<p class="hf-note">※ 置き場所が変わっても、<wbr>プログラムが使う住所は<wbr>変わらない</p>
</div>
<figcaption>図3：住所はそのまま、置き場所だけ変わる。[3][4][19]を基に筆者作成。住所と番号は説明のための例。絵はAIで生成したイメージで、実物の再現ではない。</figcaption>
</figure>

ただし、この仕組みにも弱点がありました。1960年代の仮想記憶では、同時に動かす仕事を増やしすぎて、それぞれが繰り返し使うページが主記憶に収まらなくなると、ページの出し入ればかりに追われ、性能が急に落ちることがありました[10]。これは「スラッシング」と呼ばれます。仮想記憶を使えば、個々の処理が速くなるというわけではありません。

なお、4つのOSのうちOS/VS2では、初めは複数の仕事で1つの仮想記憶を分け合っていました[8][13]。のちに、仕事ごとに独立したアドレス空間（住所の範囲）を持てるようになります[8][13]。その設計は、[MVSの記事](ibm-mvs.md)で詳しく扱います。

裏側にこれほど大きな仕組みが加わっても、それまでのプログラムの多くは使い続けられました。なぜでしょうか。

## 動き続けることと、先へ進めることは別だった

System/370は、System/360の命令や動作の決まりを引き継いでいました。たとえばModel 155では、機器の構成が同等なら、System/360向けに作られた利用者プログラムの大半を変更せずに実行できました[2]。ただし、Model 67独自のアドレス変換機能などに依存するプログラムは例外でした[2]。仮想記憶も、プログラムから見える決まりを保ったまま、裏側の置き場所の管理を変えるものでした。

IBMは、既存のアプリケーションの大多数が、ほとんど、あるいはまったく手直しせずに仮想記憶を使えると説明しています[3]。

一方で、同じSystem/370の製品系列であっても、機種によってその後の道のりは大きく異なりました。155と165の後に発表されたModel 145とModel 135には、最初から住所を変換する仕組みが備わっていました[6][8]。そのため、追加の装置を買わなくても、無償の現地作業と新しいOSで仮想記憶に対応できました[6][18]。

<figure markdown="span">
  ![黒い盤面に、赤い表示灯の列、丸いつまみ、色付きのボタンが並ぶ操作パネルの図](images/ibm-system-370/ibm-370-145-console-drawing.png){ width="480" loading=lazy }
  <figcaption>System/370 Model 145の操作パネルを描いた図（写真ではない）。作図：Oliver Obi（<a href="https://commons.wikimedia.org/wiki/File:IBM_370-145.png">Wikimedia Commons</a>、<a href="https://creativecommons.org/licenses/by-sa/3.0/">CC BY-SA 3.0</a>、縮小して掲載）</figcaption>
</figure>

この対比は、「いまあるものが動き続けること」と、「これから出る新しい機能を使えること」は別だと示しています。155や165を先に買った顧客は、既存のプログラムを動かし続けること自体はできました。しかし、仮想記憶を前提にした新しい世代のソフトへ進むには、改造か買い替えかを選ばなければなりませんでした[12][13]。

## あなたなら、待つか、先に出すか

1970年に仮想記憶を待たずに出した判断は、結果として正しかったのでしょうか。エバンスは後年、1970年の不況で、先に売り出したにもかかわらずIBMのコンピュータ販売は計画を大きく下回ったと記しています。結果を見れば、おそらく発表を待つこともできたのだろう、と振り返りました[7]。

もっとも、当時の経営判断としてどちらが正解だったかを後から断定することはできません。競争が激しい市場で主力機の発表を2年以上止めていれば、別の機会を失っていた可能性もあります。

それでも、この出来事が投げかける問いは、いまの製品開発やシステム導入にも重なります。すべての機能がそろうのを待つのか、いま出せるものから先に出すのか。もし先に出す道を選ぶのであれば、足りない機能を後から足す費用と手間を、売り手と買い手のどちらがどう負担するのか。そこまで決めておくことが、先に出すという判断の一部なのだと思います。

1972年8月2日に発表された4つのOSの中に、少し変わったものがありました。1台の機械の中に、何台ものコンピュータがあるように見せる「VM/370」です[3][9]。この話は、[IBM VM/370の記事](ibm-vm-370.md)に続きます。

[連載の目次へ戻る](ibm-mainframe-series.md)

## 参考資料

1. IBM、[The IBM System/370](https://www.ibm.com/history/system-370)。System/370の概要。
2. IBM（1970年）、[A Guide to the IBM System/370 Model 155](https://bitsavers.trailing-edge.com/pdf/ibm/370/systemGuide/GC20-1720-0_370-155_Guide_Nov70.pdf#page=164)、GC20-1720-0、§10:05（印刷7ページ）。System/360からの互換性と制約。
3. IBM News（1972年8月2日）、[Virtual Storage Announcement Special Edition](https://www.ibm.com/support/pages/zvm/history/50th/370inews.pdf)。仮想記憶と新機種の発表を伝える社内報。
4. IBM（1980年、第7版）、[IBM System/370 Principles of Operation](https://bitsavers.trailing-edge.com/pdf/ibm/370/princOps/GA22-7000-6_IBM_System_370_Principles_of_Operation_7th_ed_198003.pdf#page=29)、GA22-7000-6。第3章（3-10〜3-15ページ）。アドレス変換とページの仕組み。
5. [Historical Narrative — The 1960s](https://archive.org/stream/bitsavers_charlesRivit14971part2Jul80_43225678/US_vs_IBM_Exhibit_14971_part_2_Jul80_djvu.txt)（米国対IBM訴訟でIBM側が提出した資料、1980年）、435〜436、913〜918ページ。
6. [同資料の第3部](https://archive.org/stream/bitsavers_charlesRivit14971part3Jul80_31643018/US_vs_IBM_Exhibit_14971_part_3_Jul80_djvu.txt)、960〜965、1046〜1051ページ。
7. Bob O. Evans、[The Genesis of the Mainframe](https://www.bitsavers.org/pdf/ibm/360/Evans_-_Genesis_of_the_Mainframe.pdf#page=30)、30〜33ページ。本人の回想。
8. Emerson W. Pugh、Lyle R. Johnson、John H. Palmer（1991年）、[IBM's 360 and Early 370 Systems](https://mitpress.mit.edu/9780262517201/ibms-360-and-early-370-systems/)、MIT Press、479〜487ページ。
9. Melinda Varian、[VM and the VM Community: Past, Present, and Future](http://www.leeandmelindavarian.com/Melinda/neuvm.pdf)、47〜57ページ。
10. Peter J. Denning（1996年）、[Before Memory Was Virtual](https://denninginstitute.com/pjd/PUBS/bvm.pdf)。
11. Peter J. Denning（1970年）、[Virtual Memory](https://denninginstitute.com/pjd/PUBS/VirtMem_1970.pdf)、Computing Surveys、159〜160ページ。Sayreらの実験の紹介。
12. Angeline Pantages（1973年8月）、[155, 165 Owners Angry with IBM](https://bitsavers.trailing-edge.com/magazines/Datamation/197308.pdf#page=82)、Datamation、76〜86ページ。同号[81ページの英国の関連記事](https://bitsavers.trailing-edge.com/magazines/Datamation/197308.pdf#page=87)も参照。
13. Datapro、IBM System/370の調査報告。[1972年9月版](https://www.bitsavers.org/pdf/datapro/datapro_reports_70s-90s/IBM/70C-491-04_7209_IBM_System_370.pdf#page=30)、[1974年2月版](https://ftpmirror.your.org/pub/misc/bitsavers/pdf/datapro/datapro_reports_70s-90s/IBM/70C-491-04_7402_IBM_System_370.pdf#page=2)。改造の価格と提供時期。
14. Wallace B. Riley（1970年7月20日）、[New IBM series comes on soft](https://www.worldradiohistory.com/Archive-Electronics/70s/70/Electronics-1970-07-20.pdf#page=111)、Electronics、109〜111ページ。
15. IBM、[1970年6月30日付の製品発表資料](https://bitsavers.trailing-edge.com/pdf/ibm/product_announcements/IBM_Product_Announcements_1970.pdf#page=58)（草案を含む）。
16. Computer Conservation Society、[Resurrection 61号](https://www.computerconservationsociety.org/resurrection/res61.htm)。Atlasの正式公開。
17. Clemson大学、[計算機の歴史](https://mark.people.clemson.edu/clemson_computers_history.html)。中古のModel 165に変換装置を付けた記録。
18. IBMの広告、[Datamation 1972年9月号](https://bitsavers.computerhistory.org/magazines/Datamation/197209.pdf#page=23)。Model 135・145の対応方法。
19. IBM（1972年）、[A Guide to the IBM System/370 Model 145](https://www.bitsavers.org/pdf/ibm/370/systemGuide/GC20-1734-2_370-145_Guide_Aug72.pdf#page=73)、GC20-1734-2、§15:10（印刷66〜75ページ）。ページの読み込みと命令のやり直し。
