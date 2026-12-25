# 日本の半導体産業とその後 ── 技術を生み出すことと、市場を築くこと

[電卓とCPUの技術史（目次）](cpu-history-series.md)では、電卓を起点としてマイクロプロセッサが生まれ、[x86という命令体系が広がるまで](cpu-history-x86.md)を見てきました。

日本の企業も、この技術革新を支えた重要な存在でした。しかし、1980年代に半導体市場で大きな存在感を示した日本企業は、その後、どのような道をたどったのでしょうか。

## 1. 電卓の需要が半導体の製造を後押しした

1969年、シャープは米国企業との技術提携によってMOS-LSIを用いた電卓QT-8Dを開発し、1970年には天理の工場でLSIの量産を開始しました。[1]

また、前の記事で取り上げたビジコンの電卓開発も、Intelと日本の技術者が協力してマイクロプロセッサを生み出すきっかけでした。

電卓を小さく、安く、電池で長く動かすには、半導体の集積度を上げ、安定して大量に生産する必要があります。製品の要求が半導体開発を促し、その半導体がさらに新しい製品を可能にするという関係が生まれたのです。

<figure class="system-diagram">
  <div class="system-diagram__row"><strong>電卓・時計・家電などの需要</strong><br>小型化・価格低下・低消費電力化</div>
  <span class="system-diagram__arrow" aria-hidden="true">↓</span>
  <div class="system-diagram__row">半導体を量産するための技術の蓄積</div>
  <span aria-hidden="true">↓</span>
  <span aria-hidden="true">↓</span>
  <div class="system-diagram__column"><strong>メモリ</strong><br>記憶容量・品質・量産</div>
  <div class="system-diagram__column"><strong>ロジック</strong><br>演算や制御を行う回路</div>
  <figcaption>図1　民生機器の普及が半導体技術の蓄積を後押しした流れ。各分野には独自の研究開発もあり、電卓だけから発展したわけではない。</figcaption>
</figure>

## 2. 1980年代、日本企業がDRAMで強さを発揮

DRAMは、コンピュータが作業中のデータを置くための半導体メモリです。

日本企業は高密度化、品質管理、量産技術を磨き、1980年代には64K・256Kビット世代のDRAMで大きな存在感を示しました。米国のコンピュータメーカーも日本製DRAMを採用しました。[2]

経済産業省の通商白書によれば、世界の半導体売上高に占める日本企業の比率は1988年に50.3%に達しましたが、2019年には約10%となりました。[3] これはDRAMだけの数字ではなく、半導体全体の売上高シェアです。

## 3. なぜ、同じ技術力でCPU市場を制覇できなかったのか

DRAMとCPUでは、競争のあり方が異なります。

標準規格に沿ったメモリを供給する場合、容量、価格、品質、安定供給が重要です。一方CPUでは、ハードウェアの性能に加えて、命令体系との互換性や、対応するOS・開発ツール・アプリケーションも製品の価値を左右します。

<figure class="system-diagram">
  <div class="system-diagram__column"><strong>メモリの競争</strong></div>
  <div class="system-diagram__column"><strong>CPUの競争</strong></div>
  <div class="system-diagram__column">記憶容量、歩留まり<br>価格、供給能力</div>
  <div class="system-diagram__column">性能、電力、価格<br>命令体系の互換性</div>
  <span aria-hidden="true">↓</span>
  <span aria-hidden="true">↓</span>
  <div class="system-diagram__column">標準に合うメモリを<br>多くの製品に供給</div>
  <div class="system-diagram__column">OS・アプリ・開発者と<br>共に利用環境を形成</div>
  <figcaption>図2　それぞれの分野における競争の要点。メモリにも規格や互換性があり、CPUにも製造技術が必要である。</figcaption>
</figure>

1990年代以降の日本企業のシェア低下については、日米半導体協定などの貿易摩擦だけでは説明できません。経産省は、PC普及に伴う市場の変化、ロジックへの事業転換や投資の難しさ、設計と製造を専門企業が分担する産業構造への移行なども要因に挙げています。[4]

韓国・台湾など海外企業の成長も重なりました。半導体を作れることと、その半導体が使われる市場を確保できることは別の問題だったのです。

## 4. 現在も続く日本の強みと、新しい挑戦

市場シェアの低下は、日本の半導体技術がすべて失われたことを意味しません。2026年の経産省資料でも、製造装置や部素材の一部で日本企業が高い競争力を持つ一方、海外への依存や競争激化も指摘されています。[5]

またRapidusは、2025年度に北海道千歳市で2nm世代のGAAトランジスタの試作・動作確認を行い、先行評価用の設計キットを提供したと公表しています。2027年の量産開始は目標であり、試作の成功と商用量産の成功は区別する必要があります。[6]

## 5. 次の舞台はパーソナルコンピュータへ

半導体には、製造、設計、ソフトウェア、製品化などさまざまな競争分野があります。ある分野で優れた技術を持っていても、すべての分野で市場を支配できるとは限りません。

次はPC産業へと視点を移し、標準的なCPUとソフトウェアがどのように結びつき、パーソナルコンピュータの市場が形作られたのかを見ていきます。

*半導体政策およびRapidusの計画は2026年12月に確認した公表資料に基づきます。*

## 参考資料

1. シャープ、[液晶電卓開発物語とその進化](https://jp.sharp/calc/story/)。MOS-LSI採用と半導体量産の経緯。
2. 日本半導体歴史館、[業界動向1980年代](https://www.shmj.or.jp/industry-trends/era1980.html)。DRAMの技術開発、国内外での需要と競争。
3. 経済産業省、[通商白書2023年版、第1節](https://www.meti.go.jp/report/tsuhaku2023/2023honbun/i2110000.html)。日本企業の半導体売上高シェアの推移。
4. 経済産業省、[半導体・デジタル産業戦略（2021年）](https://www.meti.go.jp/press/2021/06/20210604008/20210603008-1.pdf#page=11)。市場・事業構造の変化と日本企業の課題。
5. 経済産業省、[経済産業省における半導体政策の動向（2026年2月）](https://www.kansai.meti.go.jp/3jisedai/semicon/260210/1.pdf#page=12)。製造装置・部素材の強みと課題。
6. Rapidus、[NEDOによる2026年度研究開発計画・予算の承認](https://www.rapidus.inc/news_topics/information/nedo-approves-rapidus-fy2026-plan-and-budget-for-2nm-semiconductor-projects/)。2025年度の試作・開発実績と量産目標。
