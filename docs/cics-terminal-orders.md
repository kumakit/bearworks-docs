# 見込みは50本だった ── CICSが、窓口の裏側を支えるまで

この記事の内容は、[12ページのコミック](cics-terminal-orders-comic.md)でも読めます。

1989年7月、IBMのあるソフトウェアが有料製品としての発売から20周年の節目を迎えました。企業の窓口などに並ぶ端末と中央のコンピュータの間に入り、大勢のやり取りをさばく「CICS（キックス、シーアイシーエス）」です。当時の業界誌によると、当初に見込まれていた需要は、ライセンス（ソフトを使う契約）の数でわずか50本でした[1]。

ところが同じ記事によると、1989年には世界のライセンス数が約3万本に達し、IBMの上位500の顧客のうち489がCICSを利用していました[1]。限られた需要しか見込まれていなかった製品が、主要企業の業務を支える定番になっていたのです。

[前回](ibm-zos-connect.md)は、昔からの業務を新しい画面につなぐ話でした。今回からは、その業務を内側で支えてきたソフトの成り立ちを見ていきます。50本と見込まれたCICSは、なぜこれほど多くの企業で使われるようになったのでしょうか。出発点は、1960年代の米国で、公益事業の窓口が抱えていた困り事でした。

## 電話の向こうの相手を、待たせられない

1960年代の米国では、電力やガスなど公益事業の会社が、事業の広がりとともに増えていく顧客の情報を扱いかねていました[2]。社内では同じ情報が重複し、データの置き場も増える一方でした[2]。しかも、仕事をためておき、長い時間をかけて順番に処理する当時の方式では、窓口での対応にすぐ使えません[2]。

一方、窓口の現場には、電話の相手の記録を画面や端末で確かめ、支払いや契約の変更をその場で反映したいという要求がありました[3]。

<figure class="history-figure history-figure--pair">
<div class="hf-panel hf-panel--emu">
<p class="hf-title">ためて、まとめて処理</p>
<div class="hf-layers">
<p class="hf-soft">変更を受け付ける</p>
<p class="hf-soft">↓ 記録をためておく</p>
<p class="hf-soft">↓ 決まった時間に、<wbr>まとめて更新</p>
<p class="hf-soft">↓ <strong>後で結果が分かる</strong></p>
</div>
</div>
<div class="hf-panel hf-panel--new">
<p class="hf-title">端末から、その場で処理</p>
<div class="hf-layers">
<p class="hf-hard">変更を受け付ける</p>
<p class="hf-hard">↓ 端末から送る</p>
<p class="hf-hard">↓ プログラムが<wbr>記録を調べ、更新</p>
<p class="hf-hard hf-hard--base">↓ <strong>その場で結果が返る</strong></p>
</div>
</div>
<figcaption>図1：答えが返る時。典型的な流れを簡単にした比較で、[2][3]を基に筆者作成。</figcaption>
</figure>

<figure markdown="span">
  ![机の上にタイプライターの形をした装置が載った端末の白黒写真](images/cics/ibm-2741-terminal.jpg){ width="420" loading=lazy }
  <figcaption>タイプライターの形をしたIBMの端末「2741」。画面はなく、文字は紙に印字される。1972年の説明書の写真。写真：IBM Systems Development Division（<a href="https://commons.wikimedia.org/wiki/File:IBM_2741_Communication_Terminal.tif">Wikimedia Commons</a>、パブリックドメイン）</figcaption>
</figure>

どうすれば、窓口の端末から中央の記録をその場で確かめ、書き換えられるようになるのでしょうか。各社はそれぞれ端末から使う仕組みを自前で作ろうとしましたが、費用も人手も大きくかかっていました[2]。

この状況に目を留めたのが、バージニア州の電力会社を担当していたIBMの技術者ベン・リギンス（Ben Riggins）です[2]。似た仕組みが会社ごとに別々に作られていることに気付いたリギンスは、それらを共通の仕組みにまとめることを考えました[2]。先ほどの業界誌は、この着想を1964年のこととしています[1]。開発には、ジェリー・ヒューズ（Jerry Hughes）らのチームがあたりました[2]。

## 会社ごとに作っていた土台を、一つにまとめる

<figure markdown="span">
  ![操作盤の付いた大型コンピュータの前に男性が座り、後ろで二人の男性が見ている白黒写真](images/cics/ibm-system-360-usda-1966.jpg){ loading=lazy }
  <figcaption>System/360の操作盤に向かう米農務長官オービル・フリーマン（着席）。端末ではなく、中央の大型機の側の写真。農務省の計算センターで、1966年4月撮影。写真：U.S. Department of Agriculture（<a href="https://commons.wikimedia.org/wiki/File:IBM_System_360_at_USDA.jpg">Wikimedia Commons</a>、パブリックドメイン）</figcaption>
</figure>

離れた端末から中央の大型機へ問い合わせる仕組みには、有名な先例がありました。航空会社の予約システム「SABRE（セーバー）」です。1960年代半ばには、予約にかかる時間を平均90分から数秒に縮めていました[6]。公益事業の会社も、航空会社のこうしたやり方に関心を持っていました[2]。

ただ、そうした仕組みを会社ごとに一から作る負担は軽くありません[2]。そこでIBMは1968年4月、まず公益事業向けの版を「公益事業顧客情報管理システム（PUCICS）」の名で無料公開しました[2]。各社が別々に作ろうとしていた土台を、共通のソフトとして用意したのです。

すると、ほかの業種からも求める声が寄せられました[2][4]。翌1969年7月8日、IBMは名前から「公益事業」を外した「顧客情報管理システム」、すなわちCICSを有料の製品として送り出します[2][4]。最初の版は月600ドルでした[2][5]。端末からその場で記録を扱う仕組みが、自前で一から作らなくても手に入るようになったのです。

では、あちこちの端末から次々に届く問い合わせを、CICSはどのようにさばいていたのでしょうか。

## だれかが待つ間に、次の人の仕事を進める

<figure markdown="span">
  ![黒板の前で、印字式の端末のキーボードを打つ人の手](images/cics/teletype-model-33-1978.jpg){ loading=lazy }
  <figcaption>当時の印字式の端末の一例、「テレタイプ モデル33 ASR」。1978年撮影。写真の端末がどこにつながっていたかは不明。写真：Bubba73（Jud McCranie）（<a href="https://commons.wikimedia.org/wiki/File:ASR_33.jpg">Wikimedia Commons</a>、<a href="https://creativecommons.org/licenses/by-sa/3.0/deed.ja">CC BY-SA 3.0</a>、縮小して掲載）</figcaption>
</figure>

CICSは、OS（コンピュータ全体を管理する基本ソフト）の上で動く「仕切り役」です。端末から取引の種類を示す短い文字列（取引コード）が届くと、CICSは表を調べてどの業務のプログラムを動かすかを決め、「タスク」と呼ばれる一つの仕事として処理を始めます[7]。

業務のプログラムには、ディスクから記録を読み込む間など、待つだけの時間があります[7][8]。ある仕事が待っているとき、CICSはすぐ進められる別の仕事へ順番を渡し、待ちが終わった仕事は再び順番の候補へと戻します[7][8]。次に動かす仕事は、優先順位も見て選びます[7][8]。待ち時間をほかの人の仕事に回すことで、1台で大勢の相手ができるのです。

<figure class="history-figure">
<div class="hf-panel hf-panel--new">
<p class="hf-title">待っている間に、<wbr>次の人の仕事を</p>
<table class="hf-years hf-years--parts"><thead><tr><th scope="col">順</th><th scope="col">注文A</th><th scope="col">注文B</th></tr></thead><tbody><tr><th scope="row">1</th><td><strong>処理する</strong></td><td>順番を待つ</td></tr><tr><th scope="row">2</th><td>ディスクから<wbr>読み込む間、<wbr>待つ</td><td><strong>処理する</strong></td></tr><tr><th scope="row">3</th><td>読み込みが<wbr>終わり、<wbr>順番を待つ</td><td><strong>処理を<wbr>終える</strong></td></tr><tr><th scope="row">4</th><td><strong>続きを<wbr>処理する</strong></td><td>（完了）</td></tr></tbody></table>
<p class="hf-point">太字が、そのとき<wbr>CPUを使っている仕事</p>
</div>
<figcaption>図2：待っている間に、次の人の仕事を進める。[7][8]を基に筆者作成。順番の一例で、いつも交互に進むわけではない。</figcaption>
</figure>

初期のCICSは、この切り替えをきわめて小さな記憶容量の中でこなしていました。1969年の版が想定していた規模は、つながる端末が50台、業務のプログラムが100本ほどでした[2]。CICS自身が使うメモリー（作業用の記憶場所）は約15,000〜35,000バイトです[2]。今のスマートフォンで撮る写真1枚よりも、はるかに小さい量でした。

多くの仕事は、一つのメモリーの領域を分け合って動きました[9]。のちに英国の開発拠点で働くアンディ・クラスナー（Andy Krasun）は、業務のプログラムを互いに協力して動くように作る必要があったと振り返っています[9]。例えば、一つの仕事が処理を長く独占しないようにする工夫です。プログラムの誤りがほかの仕事に響くおそれもありました。CICS自身が管理に使うメモリーを保護する機能が加わったのは、1992年の版です[2]。

そのCICSは1970年代半ば、大きな節目を迎えます。米国で育った製品の開発が、海を渡ることになったのです。

## 英国の研究開発拠点が、三つの候補から選ぶ

1974年、CICSの開発は英国ハーズリーにあるIBMの研究開発拠点へ移り、ハーズリーが世界中のCICSに責任を持つようになりました[1][2]。

なぜ英国の拠点が、米国で生まれた製品を引き受けることになったのでしょうか。ハーズリーで働いたクラスナーは2006年の講演で、個人の見方だと断ったうえで当時の経緯をこう振り返っています[9]。ハーズリーではそれまで担当していたプログラム言語「PL/I」（プログラムを書くための言葉）に代わる仕事を探しており、次の担当として三つの候補が挙がっていました[9]。

並んでいたのは、「データの辞書」と「CICS」、それにコンピュータの利用時間を細かく分けて使う「小さな時分割システム」の三つです[9]。その中からCICSを選んだのが、マルコム・ビーバー（Malcolm Beaver）だったとクラスナーは振り返ります[9]。ビーバーには以前、英国の銀行で広く使われた端末の仕組みを作った経験がありました[9]。

こうして引き受けたCICSに、ハーズリーの開発陣は何を加えたのでしょうか。

## 書きやすさと回復力を高め、業種を越えて広がる

1976年の版では、業務のプログラムからCICSの機能を呼び出す方法に、`EXEC CICS` で始まるコマンド（短い命令文）を使う書き方が加わりました[9][10]。さらに、仕事が途中で異常終了したとき、ほかの仕事を止めずに、回復の対象となるデータの変更を自動で取り消せるようになりました。もとからあった回復の仕組みが、いっそう強まったのです[9][10][11]。

1970年代には銀行や保険、証券といった金融の現場へも導入が広がりました[2]。小切手の決済や顧客の記録の更新、注文の処理など、日々の取引をその場でこなす業務です[2]。端末の向こうにいる相手を待たせないという仕事は、公益事業に限らず多くの業種に共通していたのです。

開発の体制も大きくなりました。1989年の業界誌によると、ハーズリーでCICSの開発に直接あたる人は、1974年の162人から、1989年には410人に増えています[1]。

<figure class="history-figure">
<div class="hf-panel hf-panel--new">
<p class="hf-title">CICSの誕生と広がり</p>
<table class="hf-years hf-years--parts"><thead><tr><th scope="col">時期</th><th scope="col">できごと</th></tr></thead><tbody><tr><th scope="row">1960年代<wbr>半ば</th><td>公益事業の<wbr>窓口の困り事から、<wbr>共通の仕組みを<wbr>考える</td></tr><tr><th scope="row">1968年<wbr>4月</th><td>公益事業向けの版を<wbr>無料で提供</td></tr><tr><th scope="row">1969年<wbr>7月</th><td><strong>CICSを<wbr>有料の製品として<wbr>提供</strong></td></tr><tr><th scope="row">1974年</th><td>開発が<wbr>英国ハーズリーへ<wbr>移る</td></tr><tr><th scope="row">1976年</th><td>EXEC CICSの<wbr>書き方が加わる</td></tr><tr><th scope="row">1989年</th><td><strong>世界で約3万本</strong><wbr>と報じられる</td></tr></tbody></table>
</div>
<figcaption>図3：CICSの誕生と広がり。[1][2][4][10]を基に筆者作成。約3万本は、使う契約（ライセンス）の数。</figcaption>
</figure>

## 残り1個の商品に、二人が注文したら

ここで説明のために、ある架空の例を取り上げます。在庫が残り1個となった商品に、二人が別々の端末からほぼ同時に注文する場面を想像してみてください。何の制御もなければ、どちらの仕事も「在庫あり」と判断して、注文を通しかねません。CICSには早くから、一方の仕事が更新のために記録を読み出すと、その更新が終わるまで、もう一方の仕事を待たせる機能もありました[8][11]。それでも、増え続けるデータを整理して蓄え、さまざまな条件で探し出すのは、CICSとは別の、データを専門に扱うソフトの役目です。

大勢の人が同時に端末を使えるのは、だれかの仕事が待っている間に別の人の仕事を進める「仕切り役」が裏側にいるからです。CICSは、その仕切り役をどの会社でも使える共通の製品にしました。では、データを扱う側のソフトはどのように生まれたのでしょうか。次回の[データベースの記事](system-r-db2.md)でたどります。

[連載の目次へ戻る](ibm-mainframe-series.md)

## 参考資料

1. CBR Staff Writer（1989年7月9日）、[20 Years On, IBM Is Still Getting a Kick out of CICS](https://www.techmonitor.ai/technology/20_years_on_ibm_is_still_getting_a_kick_out_of_cics)、*Tech Monitor*掲載。当初の見込み、1989年の本数、開発の人数。
2. IBM Redbooks（2011年12月）、[CICS Transaction Server from Start to Finish](https://www.redbooks.ibm.com/redbooks/pdfs/sg247952.pdf#page=34)、SG24-7952-00、14〜18ページ。CICSの誕生、初期の規模、ハーズリーへの移管。
3. IBMの記事の転載、[The Significance of CICS](https://iainhouston.com/CICS_Significance/)、Iain Houstonのサイト。[Castelleの博士論文](https://knowledge.uchicago.edu/record/140/files/Castelle_uchicago_0330D_14118.pdf#page=111)、シカゴ大学、100ページ。公益事業の窓口の要求。
4. Nick Garrod、Glenn Schneck（2019年1月25日）、[CICS Celebrates Its Golden Anniversary in 2019](https://blog.share.org/Article/cics-celebrates-its-golden-anniversary-in-2019)、SHARE。製品として出た日。
5. IBM Software Group、[CICS Introduction](https://public.dhe.ibm.com/software/htp/cics/PDF/cics_introduction.pdf#page=7)、7枚目。最初の版の料金。
6. IBM、[Sabre](https://www.ibm.com/history/sabre)。航空会社の予約システム。
7. IBM Documentation、[How a CICS transaction flows](https://www.ibm.com/docs/en/zos-basic-skills?topic=cics-how-transaction-flows)。取引コードからプログラムが動くまで。
8. IBM（1972年）、CICSの解説書、Logic Manual（LY20-0714-2）とApplication Programmer's Reference Manual（SH20-1047-4）。仕事の切り替えと、同じ記録の更新の制御。
9. Andy Krasun（2006年10月）、[The first 35+ years of Hursley software 1958-1993](https://apsg.bcs.org/materials/presentations/20061026krasun.pdf)、BCSでの講演資料、2、22、23、25枚目。ハーズリーへの移管の回想と、プログラムの作り方。
10. [2]と同じ書籍、[1.9.2節](https://www.redbooks.ibm.com/redbooks/pdfs/sg247952.pdf#page=37)、17ページ。1976年の版の機能。
11. IBM（1977年2月）、[CICS/VS Introduction to Program Logic](https://bitsavers.org/pdf/ibm/370/CICS_VS/SC33-0067-0_CICS_VS_Intro_To_Pgm_Logic_Feb77.pdf)、SC33-0067-0、18、32、62、103、130ページ。同じ記録の更新の制御と、異常終了した仕事の変更の取り消し。
