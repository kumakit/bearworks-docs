# watsonxと量子コンピュータ ── IBMは企業AIで何を売り、次に何を目指すのか？

[連載目次](ibm-ai-history-series.md) / [前回：WatsonとDeepQA](ibm-ai-history-watson.md)

2026年12月時点のIBMを見ると、巨大な汎用コンピュータを販売していた時代とは異なる姿が見えてきます。企業向けソフトウェアとコンサルティングを中心に事業を展開し、生成AIを業務へ組み込む一方、量子コンピュータという次の計算技術にも投資しています。

## 1. Watsonからwatsonxへ

2011年のWatsonは、質問に対して答えを選び出すシステムでした。その後IBMは医療などへの応用にも取り組みましたが、2022年にはWatson Health事業の一部を構成していた医療データ・分析資産をFrancisco Partnersへ売却しました。買い手はこれをもとにMerativeを発足させています。[1] Watsonの技術全体やIBMのAI事業そのものを売却したわけではありません。

2023年に登場したwatsonxは、企業でAIを開発し、データを活用し、運用を管理するためのプラットフォームです。[2]

- **watsonx.ai**：基盤モデルや機械学習の開発・調整・運用。
- **watsonx.data**：分析やAIで使用するデータの基盤。
- **watsonx.governance**：AIの評価・監視やガバナンスの支援。

IBMは自社の基盤モデルGraniteも開発し、公開モデルにはApache 2.0ライセンスを採用しています。[3] 企業はモデルを用途に応じて選び、調整し、自社環境などで利用できます。またwatsonx Orchestrateでは、複数のAIエージェントや業務システムを連携させる仕組みを提供しています。[4]

<figure class="system-diagram">
  <div class="system-diagram__row"><strong>例：社内問い合わせ・申請処理</strong></div>
  <div class="system-diagram__arrow">↓ watsonx Orchestrate：エージェント・業務連携 ↓</div>
  <div class="system-diagram__column"><strong>watsonx.ai</strong><br>モデル・回答生成</div>
  <div class="system-diagram__column"><strong>watsonx.data</strong><br>業務データの利用</div>
  <div class="system-diagram__row"><strong>watsonx.governance など</strong><br>評価・監視・ポリシー管理</div>
  <figcaption>図1：watsonxを使った企業AIの役割分担の例。製品の必須構成や配線図ではありません。</figcaption>
</figure>

モデル単体の性能だけでなく、既存システムとの接続や利用状況の統制までを提供することが、企業向けAIの特徴です。

## 2. 収益を生む事業の規模

IBMの2026年第3四半期（7〜9月）決算では、全体の売上高は171億ドルでした。うちソフトウェアは78億ドル、コンサルティングは53億ドルです。[5]

これらは各事業の売上高であり、AI単独の売上ではありません。ソフトウェアには従来からの製品も含まれ、コンサルティングもAI以外の案件を含みます。それでも企業向けのソフトウェアとサービスがIBMの収益基盤を構成していることが分かります。

## 3. 次の計算技術への投資

IBMは2026年、今後5年間に量子コンピューティングへ100億ドル超を投資する計画を公表しました。2029年には大規模な誤り耐性量子コンピュータStarlingの実現を目指しています。[6] 量子ビットの誤りを訂正しながら、大規模な量子計算を安定して行えるようにすることが課題です。

さらに12月10日の発表では、今後10年以内に年間300億ドルの量子事業収益の可能性があると示しました。[7] これは会社の将来見通しであり、現在の売上実績や実現が確定した金額ではありません。

<figure class="system-diagram">
  <div class="system-diagram__column"><strong>企業向けAI・既存事業</strong><br>ソフトウェア・コンサルティング</div>
  <div class="system-diagram__column"><strong>量子コンピュータ</strong><br>研究・誤り訂正・開発</div>
  <div class="system-diagram__arrow">↓ 異なる時間軸 ↓</div>
  <div class="system-diagram__column">既存業務の改善と収益化</div>
  <div class="system-diagram__column">将来の実用化・市場の開拓</div>
  <figcaption>図2：現在の事業基盤と将来の技術投資。AIだけが量子投資の財源であることを示すものではありません。</figcaption>
</figure>

AIと量子コンピュータは別の技術です。生成AIの多くは古典的な計算機上でニューラルネットワークを動かします。量子コンピュータは量子状態を操作して特定の計算を行うもので、あらゆる計算やAIを自動的に高速化するものではありません。

## 4. 連載のまとめ

データベース、データ分析、Deep Blue、Watson、そしてwatsonx。IBMは時代ごとに、企業のデータをどう処理し、意思決定に役立てるかという課題に取り組んできました。

現在は企業AIを既存の収益基盤に組み込みつつ、量子を将来の市場へ育てようとしていると捉えられます。技術の先進性と、実際に業務で使われて利益を生むことは同じではありません。この二つの時間軸を区別することが、IBMの技術史を理解する上で重要です。

## 参考資料

1. Francisco Partners (2022), [医療データ・分析資産の買収完了とMerative発足](https://www.franciscopartners.com/media/Merative)
2. IBM (2023), [watsonx提供開始](https://newsroom.ibm.com/IBM-watsonx-capabilities-are-now-available-to-help-meet-enterprises-AI-for-business-needs)
3. IBM (2024), [Granite 3.0の発表](https://newsroom.ibm.com/2024-10-21-ibm-introduces-granite-3-0-high-performing-ai-models-built-for-business)
4. IBM, [watsonx Orchestrate製品資料](https://www.ibm.com/products/watsonx-orchestrate)
5. IBM (2026-10-21), [第3四半期決算](https://newsroom.ibm.com/2026-10-21-IBM-RELEASES-THIRD-QUARTER-RESULTS)
6. IBM (2026-06-02), [量子コンピュータに100億ドル超の投資計画](https://newsroom.ibm.com/2026-06-02-ibm-commits-more-than-10-billion-to-quantum-computing%2C-funding-its-roadmap-from-todays-leading-systems-to-the-worlds-first-fault-tolerant-quantum-computers)
7. IBM (2026-12-10), [量子事業の将来的な収益可能性](https://newsroom.ibm.com/2026-12-10-ibm-showcases-scale-of-its-quantum-business-projects-annual-revenue-potential-of-30-billion-within-a-decade)
