# GoogleのTransformer誕生

[LLM技術史・目次](llm-history-series.md) ｜ [前回：Transformer以前の技術](llm-history-before-transformer.md)

2017年、Googleの研究者らが発表した論文「Attention Is All You Need」は、現代の大規模言語モデル（LLM）の出発点の一つです。そこで提案されたニューラルネットワークの構造がTransformerです。[1]

出発点はチャットではなく機械翻訳でした。

## 1. 文章を順番に読む必要はあるのか？

RNN（再帰型ニューラルネットワーク）は、前の位置で計算した状態を次の位置へ渡すため、順序上の依存関係があります。

翻訳時に原文のどこを参照するかを学習するAttention（注意機構）は、2014年に公開された研究でも使われていました。[2] Transformerの新しさはAttentionを発明したことではなく、RNNや畳み込みによる系列方向の処理に頼らず、Attentionを中心に構成したことでした。

<figure class="system-diagram">
  <div class="system-diagram__column"><strong>RNN</strong><br>位置ごとの状態を順に引き継ぐ</div>
  <div class="system-diagram__column"><strong>Transformer</strong><br>位置ごとの情報を並列に参照</div>
  <div class="system-diagram__column">私 → 本 → を → 読む</div>
  <div class="system-diagram__column">私・本・を・読む<br>各位置の組み合わせを計算</div>
  <figcaption>図1　一つの方向のRNNと、エンコーダの自己注意における系列方向の計算の違い。実際のネットワークには複数の層がある。</figcaption>
</figure>

## 2. 自己注意とは何か？

Self-Attention（自己注意）とは、一つの系列の中で各位置の情報を参照し合い、文脈を反映した表現を作る仕組みです。

例えば「雨が降ったので傘を持った」の「傘」が「雨」を強く参照すれば、文脈を反映できます。実際の重みを測定した例ではありません。

Transformerでは、各トークン（文章を分割した単位）のベクトルを学習可能な変換で次の三つに変えます。[1]

- **Query（Q）**：どのような情報を参照するかを表すベクトル。
- **Key（K）**：参照される側との適合度を計算するためのベクトル。
- **Value（V）**：参照した位置から取り込む情報のベクトル。

<figure class="system-diagram">
  <div class="system-diagram__column"><strong>Q：「傘」のQuery</strong><br>参照の基準</div>
  <div class="system-diagram__column"><strong>K：各位置のKey</strong><br>比較される特徴</div>
  <div class="system-diagram__row">QとKの内積 → スケーリング → Softmaxで重みを計算</div>
  <span class="system-diagram__arrow" aria-hidden="true">↓</span>
  <div class="system-diagram__row"><strong>各位置のValue</strong><br>重み付きで合成</div>
  <span class="system-diagram__arrow" aria-hidden="true">↓</span>
  <div class="system-diagram__row">文脈を反映した「傘」の表現</div>
  <figcaption>図2　一つの位置について自己注意を計算する概念図。Q、K、Vは自然言語の質問や答えではなく、数値ベクトルである。</figcaption>
</figure>

一つの重み付けだけでなく、異なる変換を用いて複数のAttentionを並行して計算するMulti-Head Attentionも組み込まれています。

## 3. 翻訳モデルの全体像

原論文のTransformerには二つの部分があります。

- **エンコーダ**：原文のトークン同士を参照し、文脈を表現する。
- **デコーダ**：生成済みの翻訳文とエンコーダの出力を参照し、次のトークンを予測する。

デコーダの自己注意には、未来のトークンを参照しないように制限がかけられます。また、Attention以外にも各位置の表現を変換するニューラルネットワークなどが使われます。

RNNのように順序を引き継ぐ構造ではないため、語順は別途与える必要があります。原論文では正弦波・余弦波による位置符号化を、入力の埋め込みベクトルに加えました。[1]

## 4. なぜ大規模な学習に向いていたのか？

Transformerでは、各層で複数のトークンについて並列計算を進めやすくなります。GPUなどの並列計算装置を活用でき、学習の高速化につながりました。原論文では英独・英仏翻訳で当時の優れた結果を得ています。[1][3]

ただし、通常の全位置間の自己注意では、系列長をnとすると位置の組み合わせがn²あります。系列が長くなるほど注意計算の負担が増えるため、あらゆる条件でRNNより効率的というわけではありません。

学習の並列化と、生成時の並列化も別の問題です。原論文のデコーダは学習時には正解文を利用して位置ごとの計算を並行できますが、翻訳の生成時には次のトークンを順番に決定します。

この研究はChatGPTを作ったものではなく、後の言語モデルにも利用される構造を提案したものです。

[次回：BERTとGPT](llm-history-bert-gpt.md)では、同じTransformerから異なるタイプの言語モデルがどのように発展したのかを見ていきます。

## 参考資料

1. Vaswani et al. (2017), [Attention Is All You Need](https://proceedings.neurips.cc/paper_files/paper/2017/file/3f5ee243547dee91fbd053c1c4a845aa-Paper.pdf), NeurIPS 2017 — 特に3節のモデル構造、4節の計算量、6節の翻訳実験。
2. Bahdanau, Cho, Bengio (2014), [Neural Machine Translation by Jointly Learning to Align and Translate](https://arxiv.org/abs/1409.0473) — Transformer以前のAttentionを用いた機械翻訳の研究。
3. Google Research (2017), [Transformer: A Novel Neural Network Architecture for Language Understanding](https://research.google/blog/transformer-a-novel-neural-network-architecture-for-language-understanding/) — 開発当時の研究紹介。
