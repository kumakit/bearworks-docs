# Transformer以前の自然言語処理 ── AIは言葉のつながりをどう学んできたのか？

[LLMの技術史：目次](llm-history-series.md)

2017年のTransformer登場以前から、研究者は「言葉の並びをどう数値として扱い、次の言葉を予測するか」という課題に取り組んできました。

## 1. 単語の出現頻度から次の言葉を予測する

「今日は天気が」という文の続きを予測するとき、「良い」は自然な候補の一つです。大量の文章に現れる頻度から、そのつながりを推定します。

これがn-gram（エヌグラム）言語モデルです。例えば3-gramなら、直前の2単語を条件として次の単語の確率を求めます。このような統計的な言語モデルは、1990年代の機械翻訳などでも重要な役割を担いました。翻訳候補のうち、原文との対応や訳文の自然さを確率で評価するのです。[1][2]

ただし、参照する単語数を増やすほど組み合わせが急増し、学習データにない並びも多くなります。似た意味を持つ単語も、それぞれ別の項目として扱われるという課題がありました。

## 2. 単語をベクトルで表す

2003年、Yoshua Bengioらは、単語を数値の組（ベクトル）として表し、そのベクトルを使って単語の並びの確率をニューラルネットワークで学ぶ方法を発表しました。[2]

2013年にはTomas Mikolovらが、word2vecとして知られる手法を発表します。周囲に現れる単語との関係を使い、単語のベクトル表現を効率よく学習する方法です。[3]

<figure class="system-diagram">
  <div class="system-diagram__column">
    <strong>n-gram</strong><br>
    猫 が 走る：頻度を数える<br>
    犬 が 走る：別に数える
  </div>
  <div class="system-diagram__column">
    <strong>単語のベクトル化</strong><br>
    犬 ↔ 猫：比較的近い位置<br>
    犬 ↔ 石：離れた位置
  </div>
  <figcaption>図1：頻度の集計と、学習した数値表現の違い。位置関係は説明用のイメージです。</figcaption>
</figure>

word2vecは単語の特徴を学習する技術であり、それ自体が会話や長い文章を生成するLLMというわけではありません。基本的に単語ごとに固定のベクトルを持つため、文脈による意味の違いを扱うのは苦手です。

## 3. RNNとLSTM：前に読んだ情報を引き継ぐ

文章では離れた単語同士にも関係があります。「昨日買った本を、電車の中で読んだ」という文では、前半の「本」が後半の「読んだ」とつながっています。

RNN（再帰型ニューラルネットワーク）は、単語を順に読み込むたびに内部状態を更新し、その状態を次の処理に引き継ぎます。直前の数語だけを切り出す代わりに、これまでの情報を持ち運びながら処理するのです。

しかし、単純なRNNでは、遠く離れた情報の関係を学習するのが難しいという問題があります。1997年にSepp HochreiterとJürgen Schmidhuberが発表したLSTMは、内部の記憶とその入出力を調節する仕組みを導入し、長い時間にわたる関係を学習しやすくしました。[4]

## 4. seq2seqとAttention：入力文のどこを参照すべきか

2014年、Ilya Sutskeverらは、LSTMで入力文を読み取るエンコーダと、別のLSTMで翻訳文を生成するデコーダを組み合わせた方式を発表しました。seq2seq（系列から系列への変換）です。[5]

当初の方式では、入力文全体の情報を固定サイズのベクトルに圧縮します。長い文章ではこれが制約になります。

同じ2014年、Dzmitry Bahdanauらが公開した研究（2015年のICLRで発表）は、翻訳の各段階で原文の各位置の情報を重み付けして参照する仕組みを提案しました。初期のニューラル機械翻訳におけるAttentionです。[6]

<figure class="system-diagram">
  <div class="system-diagram__row"><strong>入力文：私は / 昨日 / 本を / 買った</strong></div>
  <div class="system-diagram__column">
    <strong>初期のseq2seq</strong><br>
    文全体を固定サイズのベクトルに圧縮<br>↓<br>翻訳文を順に生成
  </div>
  <div class="system-diagram__column">
    <strong>Attention付きseq2seq</strong><br>
    原文の各位置の情報を保持<br>↓<br>訳語に応じて参照の重みを変える
  </div>
  <div class="system-diagram__arrow">↓</div>
  <div class="system-diagram__row">出力文：I bought a book yesterday.</div>
  <figcaption>図2：固定長ベクトルを使う方式とAttentionを使う方式の比較（概念図）。</figcaption>
</figure>

## 5. Transformerへ引き継がれたもの

次の言葉の確率を求めること、言葉をベクトルで表すこと、離れた単語の関係を学ぶことは、現代のLLMにもつながっています。

一方、これらの時代の多くのシステムは翻訳など個別の用途に合わせて設計・学習されており、現代の大規模な汎用言語モデルとは規模も用途も異なります。

Attentionも当初はRNNと組み合わせて使われていました。次回は、RNNの逐次処理に依存せずAttentionを中心に構成した、2017年のTransformerを見ていきます。

## 参考資料

1. Peter F. Brown et al. (1993), [The Mathematics of Statistical Machine Translation: Parameter Estimation](https://aclanthology.org/J93-2003/)
2. Yoshua Bengio et al. (2003), [A Neural Probabilistic Language Model](https://www.jmlr.org/papers/v3/bengio03a.html)
3. Tomas Mikolov et al. (2013), [Efficient Estimation of Word Representations in Vector Space](https://arxiv.org/abs/1301.3781)
4. Sepp Hochreiter, Jürgen Schmidhuber (1997), [Long Short-Term Memory](https://doi.org/10.1162/neco.1997.9.8.1735)
5. Ilya Sutskever et al. (2014), [Sequence to Sequence Learning with Neural Networks](https://arxiv.org/abs/1409.3215)
6. Dzmitry Bahdanau, Kyunghyun Cho, Yoshua Bengio (2014年プレプリント・2015年会議発表), [Neural Machine Translation by Jointly Learning to Align and Translate](https://arxiv.org/abs/1409.0473)

次の記事：[Transformerは何を変えたのか？](llm-history-transformer.md)
