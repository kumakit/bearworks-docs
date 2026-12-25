# CognosとSPSS：企業の意思決定を支援する分析ソフトウェア

[IBM AI・データ分析史の目次](ibm-ai-history-series.md) ｜ [前回：大規模並列計算とデータマイニング](ibm-ai-history-data-mining.md)

企業でデータを活用するには、情報を蓄積するだけでなく、必要な人が必要な形で分析を行えることが大切です。IBMは2008年にCognos、2009年にSPSSを買収しました。どちらもデータ分析の製品を持つ企業ですが、得意とする仕事には違いがあります。

## 1. IBMが買収した二つの企業

IBMの決算資料によると、買収完了日と対価は次のとおりです。[1]

| 買収企業 | 完了日 | 買収対価 |
| --- | --- | --- |
| Cognos | 2008年1月31日 | 50億2,100万ドル |
| SPSS | 2009年10月2日 | 11億7,700万ドル |

CognosはBI（ビジネスインテリジェンス）や業績管理の製品を、SPSSは統計や予測分析の製品を提供していました。

IBMはデータ管理や情報統合などを含む事業を持っており、Cognosの買収ではそれらの情報を企業の業績管理に役立てる方針を説明しました。SPSSの買収についても、企業向け分析の能力を強化するものとしています。[1]

## 2. Cognosが支える日々の経営判断

企業は各地の店舗の売上、予算、在庫などを継続的に確認します。しかし、部門ごとに集計方法や指標の定義が異なると、同じ売上を比較することすら難しくなります。

BIツールを使うことで、データの集計・可視化、定期的なレポートの作成、数値を確認するダッシュボードの共有などができます。現在のCognos Analyticsも、これらの機能を提供しています。[2]

<figure class="system-diagram">
  <div class="system-diagram__column"><strong>基幹システム</strong><br>販売・購買・会計の取引記録</div>
  <div class="system-diagram__column"><strong>予算・計画の情報</strong><br>部門別・月別の目標数値</div>
  <div class="system-diagram__row">データを統合し、指標の定義をそろえる</div>
  <span class="system-diagram__arrow" aria-hidden="true">↓</span>
  <div class="system-diagram__row"><strong>BIツール</strong><br>売上実績・予算との差・推移を確認</div>
  <figcaption>図1　BIで各種の業務データを可視化する概念図。データ統合や品質管理はBIツールだけで完結するとは限らない。</figcaption>
</figure>

例えば支店別の売上を見て、予算未達の支店がどこかを確認します。経営者や担当者が同じ指標を参照できれば、対応すべき事業課題を議論しやすくなります。

## 3. SPSSは社会科学の統計分析から始まった

SPSSという名前はStatistical Package for the Social Sciencesに由来します。1960年代、スタンフォード大学の研究者が社会科学の研究と教育に使う統計分析プログラムをまとめ、1968年に初版を公開しました。[3]

メインフレームからPCへと利用環境が広がる中で、統計ソフトウェアは大学だけでなく企業での分析にも使われるようになりました。

現在のIBM SPSSはStatistics、Modelerなどからなる製品群です。[4] 例えばデータの分布、平均値の差や相関、回帰モデルなどを調べる統計分析や、予測モデルの作成に利用されます。

<figure class="system-diagram">
  <div class="system-diagram__row">販売実績・顧客属性・価格などのデータ</div>
  <span class="system-diagram__arrow" aria-hidden="true">↓</span>
  <div class="system-diagram__column"><strong>BIの利用例</strong><br>今月の売上と予算を比較</div>
  <div class="system-diagram__column"><strong>統計・予測分析の利用例</strong><br>売上と価格・季節などとの関係や将来の需要を推定</div>
  <div class="system-diagram__column">事業の状態を把握する</div>
  <div class="system-diagram__column">次の対応を検討するための根拠</div>
  <figcaption>図2　BIと統計・予測分析の利用場面を整理した概念図。製品の機能が厳密に分かれているわけではない。</figcaption>
</figure>

統計分析の結果は、仮説を検討するための材料になります。例えば販売価格と売上の関係を回帰分析しても、その結果だけで価格の変更が売上の原因だと判断できるわけではありません。予測の精度も別のデータで確かめる必要があります。

## 4. 分析は生成AIに置き換わるのか？

現在、IBMの製品群にはCognos Analytics、SPSSに加え、AIやデータ管理のためのwatsonxも並んでいます。[5]

企業の利用者には、正確な集計や指標の確認、統計的な推定、文書や文章の生成など、さまざまな要求があります。生成AIだけで全てを代替するというより、目的に応じて機能を組み合わせることにも価値があります。

次回は、IBMが自然言語による質問応答に取り組んだWatsonについて見ていきます。

[次回：IBM Watson](ibm-ai-history-watson.md)

## 参考資料

1. IBM、[2010年年次報告書（SEC Form 10-K添付資料）](https://www.sec.gov/Archives/edgar/data/51143/000104746911001117/a2201254zex-13.htm) — CognosとSPSSの買収日、対価、目的。
2. IBM、[Cognos Analyticsの機能](https://www.ibm.com/products/cognos-analytics/features) — BI、レポート、ダッシュボード。
3. IBM Community (2018)、[SPSS: 50 Years of Innovation](https://community.ibm.com/community/user/blogs/douglas-stauber/2018/04/05/spss-50-years-of-innovation) — SPSSの初版と発展史。
4. IBM、[IBM SPSS](https://www.ibm.com/jp-ja/products/spss) — 製品群と統計・予測分析の役割。
5. IBM、[IBM製品](https://www.ibm.com/jp-ja/products) — Cognos Analytics、SPSS、watsonxの製品群。
