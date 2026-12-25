# 大規模並列計算とデータマイニング

[IBM AI・データ分析史の目次](ibm-ai-history-series.md) ｜ [前回：Deep Blue](ibm-ai-history-deep-blue.md)

チェスの勝利から、企業のデータを分析する技術へ。1990年代のIBMでは、大量の候補を効率よく評価する技術と、データに隠れた規則性を発見する研究が進んでいました。

## 1. Deep Blueの経験をチェス以外へ

1997年、IBMのDeep Blueがチェスの世界王者に勝利しました。膨大な局面を処理できた背景には、専用チップ、複数段階の並列処理、探索方法や局面評価の工夫がありました。[1]

IBMは1998年の年次報告書で、この経験を生かした計算技術をDeep Computingと呼び、薬の研究、気象のシミュレーション、小売・保険のデータ分析などへの応用を説明しています。[2] 1999年には複雑な技術・ビジネス上の課題に先端計算を役立てるDeep Computing Instituteを立ち上げました。[3]

共通するのは、大量の候補やデータを分割し、複数の計算資源で処理する考え方です。チェス専用回路や探索アルゴリズムを、そのまま売上分析へ転用したという意味ではありません。

<figure class="system-diagram">
  <div class="system-diagram__column"><strong>チェス</strong><br>膨大な局面から候補手を評価</div>
  <div class="system-diagram__column"><strong>企業の分析</strong><br>膨大な取引から特徴やパターンを評価</div>
  <div class="system-diagram__row">共通する設計の考え方<br>問題の分割、並列処理、不要な候補の削減</div>
  <span class="system-diagram__arrow" aria-hidden="true">↓</span>
  <div class="system-diagram__column">ゲームに適した探索方法</div>
  <div class="system-diagram__column">分析に適したアルゴリズム</div>
  <figcaption>図1　Deep Blueとデータ分析の技術的な共通点。実機や研究プロジェクトの構成図ではない。</figcaption>
</figure>

## 2. データに隠れた規則性を探す

データマイニングは、大量のデータから特徴や関係、繰り返し現れるパターンなどを見つける取り組みです。IBMの研究者たちは1993年に、小売の取引記録からアソシエーションルール（関連規則）を抽出する研究を発表しました。[4]

例えば買い物のレシートを分析します。牛乳やパンが同じ取引に登場する頻度を調べれば、商品同士にどのような関係があるのかを考えるきっかけになります。

1994年、IBM Almaden研究所のAgrawalとSrikantは、Aprioriなどの効率的な探索アルゴリズムを発表しました。[5] ある商品集合が十分な頻度で現れなければ、それを含むより大きな集合も頻出にはなり得ません。この性質を使えば、調べる必要のない組み合わせを減らせます。

## 3. SQLによる集計と何が違うのか？

SQLで、先月の牛乳の販売数や、店舗別の売上合計を調べることができます。集計したい対象や指標は分析者が指定します。

一方、何と何が一緒に買われることが多いかを幅広く探したい場合、可能な商品集合が膨大になるため、探索方法の工夫が重要です。

<figure class="system-diagram">
  <div class="system-diagram__row">同じ販売明細データ</div>
  <span class="system-diagram__arrow" aria-hidden="true">↓</span>
  <div class="system-diagram__column"><strong>定型集計</strong><br>指定した商品・店舗ごとの売上</div>
  <div class="system-diagram__column"><strong>関連規則の探索</strong><br>条件を満たす商品集合を探す</div>
  <div class="system-diagram__column">既に設定した問いに答える</div>
  <div class="system-diagram__column">新しい問いを見つける手掛かり</div>
  <figcaption>図2　定型集計とデータマイニングの目的の違い。SQLでも組み合わせ分析はでき、両者は排他的な技術ではない。</figcaption>
</figure>

仮に100件のレシートのうち、牛乳が20件、パンが30件、両方が12件に含まれているとします。

- 支持度（support）：全体のうち両方を買った12％。
- 信頼度（confidence）：牛乳が含まれる取引のうちパンも含む60％。

これは説明用の架空の数値です。パンの30％の全体購入率と比べると関連を考える手掛かりになりますが、牛乳の購入がパンの購入を引き起こしたと結論づけることはできません。

## 4. 企業活動に分析を取り入れる

基幹システムには、売上だけでなく在庫、会計、購買などの日々の業務記録が蓄積されます。これらを分析し、商品の配置や在庫補充、同時に発生する業務上のトラブルなどを検討することもできます。

記録を保存するだけでなく、意思決定へ生かすことが重要になったのです。次回は、企業の利用者が分析を活用しやすくするソフトウェアに注目します。

[次回：CognosとSPSS](ibm-ai-history-cognos-spss.md)

## 参考資料

1. IBM Research、[Deep Blue](https://research.ibm.com/publications/deep-blue) — 並列計算と探索の設計。
2. IBM、[1998 Annual Report](https://www.ibm.com/annualreport/assets/past-reports/1998-ibm-annual-report.pdf) — Deep Computing構想。
3. IBM History、[Deep Blue](https://www.ibm.com/history/deep-blue) — 1999年のDeep Computing Institute設立。
4. Agrawal, Imieliński, Swami (1993), [Mining Association Rules Between Sets of Items in Large Databases](https://research.ibm.com/publications/mining-association-rules-between-sets-of-items-in-large-databases) — 関連規則の研究。
5. Agrawal, Srikant (1994), [Fast Algorithms for Mining Association Rules](https://www.vldb.org/conf/1994/P487.PDF) — Aprioriの原論文。
