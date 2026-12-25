# なぜ日本のビジコンはIntelに開発を依頼したのか？ ── 専用回路から汎用CPUへ

[電卓とCPUの技術史・目次](cpu-history-series.md) ｜ [前回：電卓の進化](cpu-history-calculator.md)

1969年、日本の電卓メーカーが、創業して間もないアメリカの半導体企業に集積回路の開発を依頼しました。その企業がIntelです。発注元は日本企業でしたが、単なる製造委託ではなく、仕様と回路を共同で検討した技術開発でした。

現在はCPUで知られるIntelですが、当時の主力はメモリでした。日本のメーカーが直面していた電卓の開発課題が、Intelの新しい事業にもつながっていきます。

## 1. 電卓メーカーが抱えていた課題

日本計算器販売（後のビジコン）は、自社ブランドだけでなく、他社ブランド向けにも電卓を供給していました。納入先によって仕様が異なると、同じような電卓であっても回路設計をやり直す必要がありました。[1]

例えば、同じ金額計算でも、端数の処理や印字する書式を変えるとします。機種ごとの仕様を専用の回路に作り込む方式では、わずかな違いでもハードウェアの設計が負担になります。

ビジコンの技術者、嶋正利は1968年に、プログラムをROM（読み出し専用メモリ）に記録する方式を使ったプリンタ付き電卓を開発していました。[2]

同じ回路を活用して、プログラムで仕様の違いを吸収するという発想は、Intelに出会う前からビジコン側にもあったのです。

<figure class="system-diagram">
  <div class="system-diagram__column"><strong>従来型の機種別設計</strong></div>
  <div class="system-diagram__column"><strong>プログラムを使う設計</strong></div>
  <div class="system-diagram__column">電卓A用の専用回路</div>
  <div class="system-diagram__column">ROMに電卓A用の命令</div>
  <div class="system-diagram__column">電卓B用の専用回路</div>
  <div class="system-diagram__column">ROMに電卓B用の命令</div>
  <div class="system-diagram__column">仕様に合わせて回路を設計</div>
  <div class="system-diagram__column">共通の処理回路を活用</div>
  <figcaption>図1　専用回路に機能を持たせる方式と、共通回路でプログラムを実行する方式の違いを示す概念図。</figcaption>
</figure>

## 2. 1969年、メモリ企業だったIntelに開発を依頼

Intelは1968年にロバート・ノイスとゴードン・ムーアによって設立されました。半導体メモリを開発し、従来の磁気コアメモリに代わる製品を提供することが当初の目標でした。[3]

1969年、ビジコンは集積度の高い半導体を製造する技術を持つIntelと電卓向けのLSI（大規模集積回路）の共同開発を始めました。[2]

Intelの社史によると、当初の依頼は12種類の専用チップを必要とするものでした。Intelのテッド・ホフはビジコン側との議論を通じて、より単純な4ビットの処理装置を中心に、4種類のチップを使う構成を提案しました。[4]

CPUの役割を担う部分に処理を集約し、そのCPUがROMに記録された命令を実行する方式です。

## 3. 4種類のチップで何を実現したのか？

<figure class="system-diagram">
  <div class="system-diagram__row"><strong>当初の構想：12種類の専用チップ</strong><br>機能ごとの回路を集積</div>
  <span class="system-diagram__arrow" aria-hidden="true">↓ 構成を見直す</span>
  <div class="system-diagram__row"><strong>新しい構想：4種類のチップ（MCS-4）</strong><br>CPU・ROM・RAM・入出力拡張</div>
  <div class="system-diagram__column">共通CPU<br>命令を実行する回路</div>
  <div class="system-diagram__column">製品別のROM<br>動作の手順を定義</div>
  <figcaption>図2　チップの種類を整理し、計算手順をプログラム側に分離した構成の変化。数量は種類を表しています。</figcaption>
</figure>

ここでいう4種類はチップの種類です。電卓一台の部品総数が4個だったという意味ではありません。また、ROMのプログラムは通常の利用者が自由に書き換えるものではありませんでした。

設計を実現するには、限られた性能のCPUでキーボードやプリンタを制御できるようにする必要がありました。ホフ、スタン・メイザー、フェデリコ・ファジン、ビジコンから派遣された嶋正利らが、命令の設計、回路の実装、テストなどに取り組み、1971年3月に4004の開発に成功しました。[2][5]

## 4. 電卓向けの技術を、他の製品にも販売できるようにした

新しいチップは当初の契約ではビジコン向けでした。しかし、電卓の販売競争が激しくなるなか、ビジコンはチップの価格について再交渉を求めました。

Intelの社史によると、1971年5月、Intelは開発費として受け取った6万ドルを返す代わりに、電卓用途を除くチップの販売権を買い戻しました。[4] この時点であらゆる用途の権利を一括して取得した、ということではありません。

1971年秋、ビジコンは4004搭載のプリンタ付き電卓141-PFを発売し、Intelは同年11月に4004を一般向けの製品として発表しました。[1][4]

一社の電卓開発のために始まった技術は、他の機器の設計者も利用できるようになりました。次回は、この4004がCPUとしてどのような機能を備えていたのかを見ていきます。

[次回：Intel 4004の誕生](cpu-history-4004.md)

## 参考資料

1. 情報処理学会 コンピュータ博物館、[Busicom 141-PF](https://museum.ipsj.or.jp/heritage/2011/Busicom_141-PF.html)
2. 情報処理学会 コンピュータ博物館、[Shima Masatoshi](https://museum.ipsj.or.jp/en/pioneer/shima.html) — 開発の経緯と構成。
3. Intel、[Intel Celebrates 30 Years of Innovation](https://www.intel.com/pressroom/archive/releases/1998/CN071898.HTM) — 創業時の事業。
4. Intel、[Announcing a New Era of Integrated Electronics](https://www.intel.com/content/www/us/en/history/virtual-vault/articles/the-intel-4004.html) — 開発契約、構成の変更、権利交渉。
5. Computer History Museum、[Masatoshi Shima](https://computerhistory.org/profile/masatoshi-shima/?alias=bio&person=masatoshi-shima) — 嶋正利と開発チーム。

