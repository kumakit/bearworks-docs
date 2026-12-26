# <span class="icon-with-blob animate-wave"><svg xmlns="http://www.w3.org/2000/svg" width="24" height="24" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2" stroke-linecap="round" stroke-linejoin="round" class="lucide lucide-database" style="color: #3B82F6;"><path d="M3 5V19A9 3 0 0 0 21 19V5"/><path d="M3 5A9 3 0 0 0 21 5A9 3 0 0 0 3 5"/><path d="M21 12A9 3 0 0 0 3 12"/><path d="M3 12A9 3 0 0 0 21 12"/></svg><span class="blob blob-blue blob-sm"></span></span> Data Science Docs

データサイエンスや統計学の学習記録、実務の中で得た気づきを書き留めている**個人用のナレッジベース**です。最初から完璧な記事を目指すのではなく、日々の学びや試行錯誤の過程を気軽にストックすることを大切にしています。

なお、一般向けの制作物やまとまったコンテンツは [Bearworks Hub (bearworks.uk)](https://bearworks.uk/) で公開しています。

---

## 技術史 {#tech-history}

メインフレームやデータベース、CPU、OS、PC、AI・LLM、シリコンバレーの産業史まで、全11連載（本編81回＋コミック版3本）の目次をまとめています。

- [**IBMメインフレームの技術史（全19回・コミック版3本）**](ibm-mainframe-series.md): System/360の互換性、仮想記憶・仮想マシン、COBOLとWeb API連携（第1部・全10回）から、CICS・Db2・障害復旧・非同期連携・クラウドへの継承（第2部・全9回）まで。
- [**日本のメインフレーム技術史（全7回）**](japan-mainframe-series.md): 国産大型機FONTAC、富士通・日立のIBM互換Mシリーズ、アムダール、NECのACOS、オープン化、AI時代の基幹システム刷新まで。
- [**データベース技術史（全7回）**](db-history-series.md): 関係データモデルの誕生からSystem R・Db2、Oracle・SQL Server、PostgreSQL、MySQL、クラウドDB・分散SQL、BigQueryまで。
- [**電卓からCPUへ（全6回）**](cpu-history-series.md): シャープ・カシオの電卓競争、ビジコンとIntel、嶋正利とIntel 4004、8080・Z80、x86とIBM PC、日本の半導体産業のその後まで。
- [**LLMの技術史（全7回）**](llm-history-series.md): Transformer以前の自然言語処理からTransformer誕生、BERTとGPT、GPT-3、ChatGPT、Llama・Qwenなどの公開モデル、推論モデルとAIエージェントまで。
- [**PayPalとシリコンバレー（全5回）**](paypal-history-series.md): X.comとConfinityの合併、PayPalの成長とeBay買収、Peter ThielとPalantir、YouTube・LinkedInを生んだ人材ネットワークの産業史。
- [**IBMのAI・データ分析史（全6回）**](ibm-ai-history-series.md): 初期ゲームAIとDeep Blue、大規模並列計算・データマイニング、Cognos・SPSS、Watson、watsonxと量子コンピュータまで。
- [**PCメーカー盛衰史（全7回）**](pc-history-series.md): IBM PCと互換機、Compaq・Dell、Wintel、日本のノートPCとThinkPad、Lenovoへの売却、日本のPC事業再編、現在のPC市場まで。
- [**UNIXからLinuxへ（全7回）**](unix-history-series.md): MulticsとUNIXの誕生、C言語と設計思想、BSDと商用UNIX、GNU、Linuxカーネル、ディストリビューション、Android・クラウド・コンテナまで。
- [**AppleのOS再生史（全6回）**](apple-os-history-series.md): 初代MacintoshとClassic Mac OS、Coplandの行き詰まり、BeOS vs NeXTSTEP、Mac OS X、iPhone・iPadへの継承、Windows NTとの比較まで。
- [**日本のTRON技術史（全4回）**](tron-history-series.md): 坂村健とTRONプロジェクト、BTRONの挑戦、ITRONと組み込み機器、T-Kernel・IoT・国際標準まで。

## 統計学 {#statistics}

統計検定の試験対策を中心に、基礎理論から分析現場での注意点までを整理しています。

- [**積分って、いつ使うの？ お風呂の水から電力量・統計まで**](integrals-in-everyday-life.md)
    - 水量や電力量の面積から、問い合わせの期待件数や統計の期待値まで、「小さく分けて足す」積分の考え方を身近な例で紹介します。

- [**統計検定2級 学習用まとめ**](statistics_l2.md)
    - 2級の全体像、t分布、記述統計の要点、確率分布シミュレーターへのリンク。
- **記述統計**
    - [**1変数記述統計**](univariate-descriptive-statistics.md): 平均値・中央値・分散・四分位数・歪度など、ひとつの変数を要約する基礎指標。
    - [**2変数記述統計**](bivariate-descriptive-statistics.md): 散布図、共分散、相関係数、クロス集計表、単回帰分析など、変数間の関係を捉える手法。
- **分析の落とし穴**
    - [**切断効果（データ選択による相関の変化）**](truncation-effect.md): データの切り出し方によって、本来ある相関が消えたり反転したりする現象の実例と解説。
    - [**シンプソンのパラドックス（集計構成比による相関・割合の逆転）**](simpsons-paradox.md): 全体では負の相関なのにグループ別では正になるなど、交絡要因によって結論が逆転する現象の実例と解説。
    - [**有意差が出たのに効果は2%？ ― F値・p値・効果量を混同する分析の落とし穴**](anova-significance-effect-size-pitfall.md): 一元配置分散分析で有意差（p<0.05）が出ても効果量η²が2%にとどまる架空例をもとに、平方和の分解とF値・p値・効果量の違い、実務での判断軸を解説します。

## データサイエンス {#data-science}

- [**統計検定 DS発展 勉強メモ**](ds_dev.md)
    - データサイエンス発展（DS発展）のシラバスに沿った学習ノート（AI利活用、数理基礎、Pythonプログラミング、データハンドリングなど）。
- [**Kaggleから学ぶランダムフォレスト**](random-forest-from-kaggle.md)
    - 手書き数字の予測をきっかけに、決定木100本の仕組み・ロジスティック回帰との比較・業務での使いどころを理解する。コードで再現可能。
- [**多項ロジスティック回帰の判断を可視化する**](multinomial-logistic-regression-from-kaggle.md)
    - 数字0・1・9の「重み」をヒートマップで比較。線形モデルが何を見て分類するか、実行できるコードと一緒に学ぶ。
- [**機械学習はどこで間違えるのか？**](machine-learning-error-analysis.md)
    - 正解率だけでは見えない誤答の偏りを、手書き数字の実画像・混同行列・2つのモデルの違いから分析する。
- [**AIが「自信のない予測」だけ、人に確認してもらうことはできる？**](uncertain-predictions-human-review.md)
    - 予測スコアのしきい値を変え、自動判定の誤答と人の確認件数がどう変わるかを実際のデータで検証する。
- [**CNNはどう画像を読む？（図解）**](cnn-digit-visual-guide.md)
    - 3×3フィルターの畳み込み、MaxPooling、28×28画像から予測までの流れを図で追い、KaggleのCNN 99.132%を振り返る。
- [**CNNの学習済みフィルターと特徴マップを可視化する**](cnn-learned-filters-feature-maps.md)
    - 実際に小型CNNを学習し、フィルターの学習前後・数字の特徴マップ・反応しなかったチャネルを観察する。

## 実務への応用 {#practice}

- [**独立と排反（問い合わせ・障害分析）**](independence-mutual-exclusivity-in-operations.md)
    - 問い合わせ件数の二重計上防止や、システム障害の共通原因リスク評価など、実務に役立つ考え方とチェックリスト。
