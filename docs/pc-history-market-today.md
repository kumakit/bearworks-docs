# Lenovo・HP・Dell・Apple、それぞれの戦略 ── PCメーカーはどこで競争するのか？

[連載目次](pc-history-series.md) ／ [前回：日本メーカーの再編](pc-history-japan-reorganization.md)

IBM PCから始まる互換機の市場は、多数のメーカーが同じソフトウェアを動かせるPCを作ることによって拡大しました。その後もPC市場は存続していますが、企業ごとに製品の設計、販売方法、周辺事業などの違いがあります。

## 1. 2026年のPC市場

Gartnerが2026年10月に発表した速報推計によれば、2026年7〜9月の世界のPC出荷は約5,535万台でした。前年同期から約22%減少しており、同社はメモリなど部品の価格上昇と端末価格への影響を要因に挙げています。[1]

主要メーカーの台数シェアを見てみます。

| メーカー | 世界出荷台数シェア |
| --- | ---: |
| Lenovo | 27.1% |
| HP | 18.7% |
| Dell | 13.7% |
| Apple | 10.5% |
| ASUS | 8.5% |
| その他（Acerを含む） | 21.5% |

Gartnerの2026年7〜9月期速報推計（その他にはAcerを合算）です。対象はWindows、macOS、Chrome OS搭載のデスクトップ・ノートPCで、販売先の流通経路への出荷を集計しています。売上高シェアやメーカーの利益率とは異なり、丸めにより合計が100%にならない場合があります。[1]

## 2. LenovoとHP：規模と事業の組み合わせ

Lenovoは2005年のIBM PC事業買収を皮切りに、企業向けThinkPadや個人向けPCを幅広く展開してきました。PC・スマートデバイスを扱うIntelligent Devices Groupに加え、インフラ関連の事業なども持っています。

2026/27会計年度第2四半期（2026年9月までの3か月）の同社資料は、端末事業の利益を確保するため高価格帯製品を重視していることを説明しています。[2]

一方、HP Inc.はPCに加えてプリンターや消耗品も事業として持っています。

2026年10月期の第4四半期には、PCなどのPersonal Systemsの売上高が約118億ドル、営業利益率が3.0%でした。Printingの売上高は約43億ドルで、営業利益率は19.7%です。[3] PCの販売規模と、会社として利益をどこで得るかは異なることが分かります。

## 3. Dell：PCの販売からAIインフラへ

Dellはかつて直販と受注組み立てで成長しました。企業向け端末に加え、サーバーやストレージなども事業として展開しています。

2026年10月末までの四半期のDellの決算では、インフラ関連のInfrastructure Solutions Group（ISG）の売上高が420億ドル、PCなどのClient Solutions Group（CSG）が129億ドルとなっています。ISGのうちAI向けに最適化されたサーバーの売上高は220億ドルでした。[4]

<figure class="system-diagram">
  <div class="system-diagram__row"><strong>Dellの事業（2026年10月末までの3か月）</strong></div>
  <div class="system-diagram__column"><strong>PCなど：CSG</strong><br>129億ドル</div>
  <div class="system-diagram__column"><strong>インフラ：ISG</strong><br>420億ドル</div>
  <span class="system-diagram__arrow" aria-hidden="true">↓ 同社の決算では異なる事業として報告 ↓</span>
  <div class="system-diagram__row">ISGにはAIサーバー220億ドルを含む</div>
  <figcaption>図1　DellのPC関連事業とインフラ事業の売上規模の比較。2027会計年度第3四半期の決算資料をもとに作成。[4]</figcaption>
</figure>

PC事業が消えたわけではありませんが、データセンターのAI需要が会社の収益構造を変えています。

## 4. AppleとASUS：異なる設計と用途の選択

Appleは2020年にMacをIntel製CPUから自社設計のAppleシリコンへ移行する計画を発表しました。[5] OSとプロセッサ、端末の設計を自社で組み合わせた製品を作る点で、一般的なWindows PCとは異なる戦略です。

ただし、CPUの命令体系の変更にはアプリケーションの移行も伴います。AppleはUniversal 2と、Intel向けアプリを変換して動かすRosetta 2を用意しました。[5] これは[IBM System/360](ibm-system-360.md)で見た、過去のソフトウェア資産をどう守るかという課題にも通じます。

ASUSはPCだけでなくマザーボードなどの部品を展開し、ゲーミングやクリエイター向けなど特徴のある製品を展開しています。2026年の投資家向け資料では、AI PCだけでなくローカルAIを扱う機器やインフラまで事業を広げる方針を示しています。[6]

<figure class="system-diagram">
  <div class="system-diagram__column"><strong>共通仕様を活用するPC</strong><br>複数メーカーでCPU・OS・周辺部品を利用</div>
  <div class="system-diagram__column"><strong>AppleのMac</strong><br>自社設計のSoCとmacOSを統合</div>
  <div class="system-diagram__column">製品構成、価格、サポート、用途別設計で差別化</div>
  <div class="system-diagram__column">電力効率、製品全体の設計、OSとアプリの連携で差別化</div>
  <figcaption>図2　異なる設計・事業戦略の例。各メーカーの製造分担や製品ごとの仕様には違いがあります。</figcaption>
</figure>

## 5. PCメーカーの価値は変わり続ける

IBMがPCを普及させたことで、利用者は多くのメーカーから製品を選べるようになりました。メーカーには、共通の仕様を使いながら独自の価値を提供することが求められます。

世界規模の供給体制、特定用途への特化、法人向けの管理・サポート、消耗品やインフラ事業、CPUとOSの一体設計。選択肢は一つではありません。AIの普及も、全員が同じ競争をするというより、新たにどこで価値を生み出すかを考えさせる変化です。

## 参考資料

1. Gartner（2026年10月12日）, [Worldwide PC shipments, third quarter 2026](https://www.gartner.com/en/newsroom/press-releases/2026-10-12-gartner-says-worldwide-pc-shipments-declined-22-point-4-percent-in-third-quarter-of-2026-as-component-cost-inflation-raised-asps) — 出荷速報推計。
2. Lenovo（2026年）, [2026/27年度 第2四半期 決算説明資料](https://investor.lenovo.com/en/financial/results/presentation_2627_q2.pdf#page=18) — PC事業の戦略。
3. HP Inc.（2026年11月）, [2026年度通期・第4四半期決算](https://investor.hp.com/news-events/news/news-details/2026/HP-Inc--Reports-Fiscal-2026-Full-Year-and-Fourth-Quarter-Results-Announces-Dividend-Increase/default.aspx) — 事業別売上と営業利益率。
4. Dell Technologies（2026年11月24日）, [2027会計年度第3四半期決算](https://investors.delltechnologies.com/sec-filings/all-sec-filings/content/0001571996-26-000050/exhibit991earnings8kq3fy27.htm) — 事業別売上。
5. Apple（2020年6月）, [MacのAppleシリコンへの移行発表](https://www.apple.com/newsroom/2020/06/apple-announces-mac-transition-to-apple-silicon/) — CPU・OSと移行支援。
6. ASUS（2026年）, [第3四半期決算説明資料](https://www.asus.com/event/Investor/Content/attachment_en/2026Q3%20IR.pdf#page=12) — AI関連の事業戦略。

*出荷推計と決算は2026年12月時点で確認した資料です。会計年度・対象範囲は企業によって異なります。*
