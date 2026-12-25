# Watsonはなぜクイズ王に勝てたのか？ ── DeepQAと自然言語処理

[連載目次](ibm-ai-history-series.md) / [前回：CognosとSPSS](ibm-ai-history-cognos-spss.md) / [次回：watsonxと量子コンピュータ](ibm-ai-history-watsonx-quantum.md)

2011年2月、IBMの研究チームが開発したWatsonは、米国のクイズ番組Jeopardy!で歴代の強豪、ケン・ジェニングスとブラッド・ラッターに勝利しました。[1] 1997年にチェスの世界王者を破ったDeep Blueに続き、IBMが取り組んだ新たな人工知能の挑戦でした。

チェスは盤面と合法手が明確に定まっています。しかしクイズでは、自然言語で表現された曖昧な問いを読み解き、膨大な知識から答えを選ばなければなりません。Watsonはこの課題をどう解いたのでしょうか。

## 1. 質問を分析し、答えの候補を作る

Watsonの核となるのはDeepQAという質問応答技術です。研究チームは自然言語処理、情報検索、機械学習などを組み合わせ、正しい答えを根拠とともに選び出す仕組みを作りました。[2][3]

例えば「この日本の都市は、八王子市と同じく東京都にあり、多摩動物公園がある」という説明から、「日野市」を回答する問題を考えます。まず質問が都市名を求めていることを解析します。続いて、用意された辞書や文書などを検索し、地名の候補を複数作ります。

それぞれの候補について関連文書を探し、地理的な条件が合うか、動物園との関係があるかなど、複数の観点から根拠を評価します。これは実際の出題ではなく、仕組みを理解するための例です。

<figure class="system-diagram">
  <div class="system-diagram__row"><strong>自然言語の質問</strong><br>東京都・多摩動物公園の所在地は？</div>
  <div class="system-diagram__arrow">↓ 質問の解析・候補の生成 ↓</div>
  <div class="system-diagram__column"><strong>候補：日野市</strong><br>所在地の情報と照合</div>
  <div class="system-diagram__column"><strong>候補：八王子市</strong><br>東京都だが所在地が一致しない</div>
  <div class="system-diagram__arrow">↓ 複数の評価結果を統合 ↓</div>
  <div class="system-diagram__row"><strong>候補の順位と信頼度</strong><br>もっとも有力な答えを選ぶ</div>
  <figcaption>図1：DeepQAの質問応答を簡略化した模式図。実際にはより多くの候補、根拠、評価手法を使用します。</figcaption>
</figure>

## 2. 答えるか、答えないか

Jeopardy!では誤答すると得点を失います。いくら素早く回答できても、候補の正しさに十分な確信がなければ答えを控える方が有利な場合があります。

DeepQAは候補ごとに異なる評価手法の結果を機械学習によって統合し、答えの正しさに関する信頼度を推定します。ゲームでは、その推定値と得点状況などを組み合わせて、回答するかを判断しました。[3]

<figure class="system-diagram">
  <div class="system-diagram__row"><strong>最上位候補と推定信頼度</strong></div>
  <div class="system-diagram__arrow">↓ 状況に応じた判断基準と比較 ↓</div>
  <div class="system-diagram__column"><strong>十分な信頼度</strong><br>回答を試みる</div>
  <div class="system-diagram__column"><strong>不十分な信頼度</strong><br>回答を控える</div>
  <figcaption>図2：信頼度を意思決定に利用する発想。信頼度が高くても、正しさが保証されるわけではありません。</figcaption>
</figure>

この考え方は企業の業務システムにも通じます。自動判断が難しいデータだけ人間に確認を求める仕組みは、処理件数と誤判定リスクの両方を考える上で役立ちます。

## 3. Deep Blueとも、現代のLLMとも違う

Deep Blueは主にチェスの可能な手を探索し、局面を評価するシステムでした。一方、Watsonは自然言語から答えの候補を作り、関連する情報と照合して選びます。どちらも大量の計算を行いますが、解くべき問題と評価する対象が異なります。

また、2011年のWatsonは、現在の大規模言語モデル（LLM）と同じ仕組みではありません。LLMでは大量の文章などで学習したニューラルネットワークが、例えば次のトークンを予測しながら文章を生成する方式が広く使われています。DeepQAでは、候補生成と複数の根拠評価を組み合わせる処理が中心です。

現代のLLMと外部検索を組み合わせても根拠の検証は必要です。Watsonの歴史から見えるのは、知識を探すこと、回答を選ぶこと、回答の信頼度を評価することは別々の技術課題だという点です。

IBMはその後、Watsonの名を冠した技術を医療や企業の業務支援に展開しました。しかしクイズでの成功は、異なるデータや判断基準を持つ業務で同様の結果が得られる保証にはなりません。次回は、その後の事業の変化と生成AI時代への展開を見ていきます。

## 参考資料

1. IBM History, [Watson, Jeopardy! champion](https://www.ibm.com/history/watson-jeopardy)
2. Ferrucci et al. (2010), [Building Watson: An Overview of the DeepQA Project](https://research.ibm.com/publications/building-watson-an-overview-of-the-deepqa-project), AI Magazine.
3. Ferrucci (2012), [Introduction to “This is Watson”](https://research.ibm.com/publications/introduction-to-this-is-watson), IBM Journal of Research and Development.
