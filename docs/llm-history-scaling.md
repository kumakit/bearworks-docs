# GPT-3とモデルの大規模化 ── 大きくするだけで賢くなるのか？

[連載目次](llm-history-series.md) ／ [前回：BERTとGPT](llm-history-bert-gpt.md)

前回は、文章を理解するためのBERTと、次のトークンを予測するGPTの違いを見ました。今回は、GPTを大規模化すると何が変わったのかをたどります。

## 1. 15億から1,750億パラメータへ

OpenAIは2019年にGPT-2を発表し、同年11月には最大規模の15億パラメータ（1.5B）のモデルを公開しました。翌2020年のGPT-3論文では、1,750億パラメータ（175B）のモデルが報告されます。[1][2]

パラメータは、学習によって調整されるニューラルネットワーク内の数値です。データベースのレコード数や登録された知識の件数とは異なります。

モデルを大規模化する狙いは、多様な文章の規則性を扱う能力を高めることにあります。ただし、パラメータの増加に伴って、学習や実行に必要な計算資源、メモリも増えていきます。

## 2. 学習し直さなくても、例を示すだけで使える

従来、特定の分類や翻訳の仕事にモデルを適応させるためには、専用のデータセットを用意して追加学習（ファインチューニング）する方法がありました。

GPT-3の研究で注目されたのは、学習済みモデルに対し、入力する文章の中で仕事の内容を指示する方法です。[2]

例えば、問い合わせを「障害」か「利用方法」に振り分ける場合を考えます。

<figure class="system-diagram">
  <div class="system-diagram__column"><strong>ファインチューニング</strong></div>
  <div class="system-diagram__column"><strong>文脈内学習（in-context learning）</strong></div>
  <div class="system-diagram__column">分類済みの学習データを用意<br>追加の学習を実施</div>
  <div class="system-diagram__column">「ログインできない → 障害」<br>「設定方法を教えて → 利用方法」<br>と入力に例を示す</div>
  <span aria-hidden="true">↓</span>
  <span aria-hidden="true">↓</span>
  <div class="system-diagram__column">モデルの重みを更新<br>分類に適応したモデルを作る</div>
  <div class="system-diagram__column">重みは変更しない<br>例を参照して新しい問い合わせを分類する</div>
  <figcaption>図1　追加学習と文脈内学習の違い。右側の例は説明用で、GPT-3による実測結果ではない。</figcaption>
</figure>

例を示さず指示だけで処理する方法をゼロショット（zero-shot）、少数の例を入力に含める方法をフューショット（few-shot）と呼びます。

文脈内学習はその場の入力に応じた処理であり、モデルの重みを更新する学習ではありません。これによって、一つのモデルを多様な用途に利用する可能性が広がりました。

## 3. スケーリング則と、データ量の重要性

2020年、Kaplanらはモデルの規模、学習データ量、学習に投入する計算量と、言語モデルの予測誤差との関係を調べました。条件の設定された実験では、誤差がこれらの要素に対して一定の傾向で改善することを示しています。こうした経験的な関係を**スケーリング則（scaling laws）**と呼びます。[3]

一方、2022年のHoffmannらの研究は、一定の学習計算量のもとで、モデルの規模だけでなくデータ量も増やすことが有効だと報告しました。[4]

同研究では、280BパラメータのGopherと同程度の学習計算量を使って、70BのChinchillaを学習させました。Chinchillaは約1.4兆トークンで学習し、多数の評価課題でGopherより良い結果を示しました。

<figure class="system-diagram">
  <div class="system-diagram__row"><strong>ほぼ同じ学習計算量</strong></div>
  <span aria-hidden="true">↓</span>
  <span aria-hidden="true">↓</span>
  <div class="system-diagram__column"><strong>Gopher</strong><br>280Bパラメータ<br>学習トークン量は相対的に少ない</div>
  <div class="system-diagram__column"><strong>Chinchilla</strong><br>70Bパラメータ<br>約4倍の学習トークン</div>
  <div class="system-diagram__row">同じ予算でも、モデルとデータへの計算資源の配分が違う</div>
  <figcaption>図2　GopherとChinchillaの比較。Hoffmannらの実験報告をもとに作成。[4]</figcaption>
</figure>

つまり、モデルを大きくするだけでなく、学習データや計算資源とのバランスを設計することも重要なのです。最適な配分は学習条件や実行時のコストによっても変わります。

## 4. 大規模化だけでは解決できないこと

予測誤差の減少や評価課題での得点向上は、あらゆる質問に正答できることを保証しません。GPT-3論文でも、苦手な課題や学習データに由来する評価上の問題が報告されています。[2]

また、次のトークンをうまく予測するモデルと、利用者の意図に従って正確かつ安全に回答するサービスは同じものではありません。

次回の「[ChatGPTの誕生](llm-history-chatgpt.md)」では、大規模な言語モデルを人が指示して使うサービスへと変えた技術を見ていきます。

## 参考資料

1. OpenAI（2019年）、[GPT-2: 1.5B release](https://openai.com/index/gpt-2-1-5b-release/)。
2. Brownほか（2020年）、[Language Models are Few-Shot Learners](https://arxiv.org/abs/2005.14165)。GPT-3、ゼロ・フューショットの定義と評価。
3. Kaplanほか（2020年）、[Scaling Laws for Neural Language Models](https://arxiv.org/abs/2001.08361)。モデル、データ、計算量と予測損失の関係。
4. Hoffmannほか（2022年）、[Training Compute-Optimal Large Language Models](https://arxiv.org/abs/2203.15556)。Chinchillaと計算量の最適な配分に関する実験。
