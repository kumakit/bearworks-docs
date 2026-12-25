# IBM PCはなぜ、IBMだけの製品ではなくなったのか？ ── PC互換機市場の誕生

[連載目次](pc-history-series.md)

今、仕事用のパソコンを買い替えるとき、メーカーが変わっても使い慣れた業務ソフトを引き継げることがあります。メーカーごとに別のコンピュータを覚える必要がないという環境は、どのように生まれたのでしょうか。

大きな転機は1981年のIBM PCでした。興味深いのは、IBMの製品が普及するにつれて、IBM以外のメーカーにも大きな市場が生まれたことです。

## 1. 巨大企業IBMが、短期間でPCを開発した

1981年8月12日、IBMはPersonal Computer 5150を発表しました。当時すでに他社製のパソコンが市場に存在しており、IBMが初めてパソコンを発明したわけではありません。[1][2]

大型コンピュータで実績のあるIBMにとって、変化の速いPC市場で従来と同じように何年もかけて製品を開発するのは不利でした。そこでフロリダ州ボカラトンの開発チームには約1年という短い期間で製品を送り出す課題が与えられました。

チームは既存のIBM製品の設計を再利用するとともに、Intelの8088など、市販の部品を採用しました。OSの一つであるPC DOSもMicrosoftから供給を受けました。販売面でもIBM自身の営業網に加え、SearsやComputerLandなどの流通経路を活用しています。[1][2]

<figure class="system-diagram">
  <div class="system-diagram__column"><strong>部品も自社で開発する場合</strong><br>CPU・周辺回路・OSを設計<br>統合して製品化</div>
  <div class="system-diagram__column"><strong>IBM PCの開発方式</strong><br>市販のCPU・既存設計・外部OSを利用<br>統合して短期間で製品化</div>
  <div class="system-diagram__row"><strong>1981年　IBM PC 5150</strong><br>各社の技術を組み合わせる製品設計</div>
  <figcaption>図1　開発方針の違いを示す概念図。IBMが従来の全製品で全構成部品を自社開発していたという意味ではありません。</figcaption>
</figure>

## 2. 技術文書の公開は何を変えたのか？

IBMはPCの設計情報を記載した技術資料も公開しました。1981年版のTechnical Referenceにはハードウェアの設計や回路、インターフェース、ROM BIOSの情報が含まれています。[1][3]

BIOS（Basic Input/Output System）は電源投入時の初期化や基本的な入出力機能などを担うプログラムです。IBMはそのコードも技術資料に掲載しました。ただし、コードが閲覧できることと、著作権者の許諾なしにそのまま複製・販売できることは別です。

資料の公開は、周辺機器メーカーやソフトウェア会社がPCに対応した製品を開発する助けになりました。同時に、第三者が同様の動作をするPCを設計する際の情報源にもなったのです。

## 3. IBMブランドとIBM PC互換性は別の価値になった

企業の利用者にとって重要なのは、PC本体だけではありません。表計算や会計ソフト、蓄積したデータ、周辺機器、使い方を習得するために費やした時間も大切です。

互換機メーカーが同じソフトを動かせるようにすると、顧客はこれらを活かしながら別のメーカーのPCを選べる可能性が生まれます。

もちろん、実際の互換性には対応するOSや周辺機器、メモリ容量、BIOSの動作などの条件があります。同じCPUであればすべてのソフトが動く、という話ではありません。

<figure class="system-diagram">
  <div class="system-diagram__row"><strong>対応する業務ソフト・データ・周辺機器</strong><br>利用者が維持したい資産</div>
  <span class="system-diagram__arrow" aria-hidden="true">↓</span>
  <div class="system-diagram__column"><strong>IBM製PC</strong><br>IBM PC向けの仕様</div>
  <div class="system-diagram__column"><strong>他社の互換機</strong><br>互換性を持つ独自実装</div>
  <div class="system-diagram__row"><strong>価格・性能・保守・使いやすさで選択</strong></div>
  <figcaption>図2　仕様を共有する機種が増えると、利用者は資産を保ちながらメーカーを選びやすくなる。</figcaption>
</figure>

これは、製品の普及とメーカーの独占が必ずしも同じ方向に進むわけではないことを示します。IBM自身もPC市場を大きく開拓しましたが、他社の互換機も増え、1987年にはIBMがPS/2を投入し、その上位機種などでは従来と異なる独自の拡張バス（MCA）を採用しました。[4]

PCの基盤を作ったIBMが、基盤を利用する競争相手と向き合うようになったのです。

## 4. 規格が作った市場、その中でのメーカーの競争

以前の[CPU技術史](cpu-history-x86.md)ではIBM PCがx86の普及に果たした役割を見ました。今回は同じ歴史をメーカーの立場から見ています。

互換性が広がると、PCを購入する意味は特定企業のコンピュータを導入することから、共通の利用環境を備えた製品を選ぶことへと変わります。

そこで次に登場するのが、IBMと互換性を持つPCの設計・販売で成長したCompaqとDellです。

## 参考資料

1. IBM, [The IBM PC](https://www.ibm.com/history/personal-computer)：開発期間、既存技術の活用、8088、技術資料公開。
2. IBM (1981), [Product Announcement — The IBM Personal Computer](https://www.minuszerodegrees.net/5150/doco/IBM%20Product%20Announcement%20-%20IBM%20PC%205150.pdf)：当時の製品発表資料の保存コピー。
3. Smithsonian Institution, [Documentation, IBM PC Technical Reference](https://www.si.edu/object/documentation-ibm-pc-technical-reference%3Anmah_1813465)：1981年の実物資料と収録内容。
4. IBM, [The PS/2](https://www.ibm.com/history/ps-2)：独自バスを採用した後継機。

[次回：CompaqとDellはどうやって成長したのか？](pc-history-compaq-dell.md)
