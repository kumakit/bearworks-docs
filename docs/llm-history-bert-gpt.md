# BERTとGPTへの分岐 ── 同じTransformerから理解と生成へ

[連載目次](llm-history-series.md) / [前回：Transformer](llm-history-transformer.md) / [次回：モデルの大規模化](llm-history-scaling.md)

2017年に発表されたTransformerは、もともと文章を別の言語に翻訳するため、入力文を読み取るエンコーダと、出力文を作るデコーダを組み合わせた構造でした。翌2018年には、これらの部品を別々に活用する代表的なモデルが登場します。6月にOpenAIが発表したGPT（後のGPT-1）と、10月にGoogleの研究者が発表したBERTです。

両者は同じTransformerを出発点にしています。しかし、どの情報を参照し、何を予測するよう学習させるかが異なります。[1][2][3]

## 1. BERT：前後の文脈から言葉を捉える

BERTはTransformerのエンコーダを積み重ねたモデルです。入力された文の前後両方を参照しながら、各トークン（単語やその断片）の意味を表現するよう学習します。

例えば「雨が降ったので、［MASK］をさした」という文があれば、「雨」という前の情報だけでなく、「をさした」という後ろの情報も利用して、隠されたトークンを推測します。これがMasked Language Model（MLM）です。学習時に一部のトークンを予測対象として選び、正解と照らし合わせます。初代BERTでは文の組み合わせが実際に連続するかを判定するNext Sentence Predictionも用いられました。

BERTが得意とするのは、与えられた情報を読み取り、文脈に応じた特徴を抽出することです。例えば、質問と文書を入力し、回答に該当する文書中の範囲を選ぶといった用途が考えられます。

## 2. GPT：続きの言葉を予測する

一方、GPTはTransformerのデコーダを基にした構造を採用しました。翻訳用のエンコーダとの接続は持たず、入力されたトークン列だけを使います。各位置からは後続の位置が見えないようにして、次のトークンを予測します。これを因果的言語モデル（Causal Language Model）と呼びます。

「雨が降ったので、」までを入力すれば、例えば次に「傘」が続く確率を計算します。その中から選んだトークンを入力に追加し、再び次を予測すれば、文章を順次生成できます。

<figure class="system-diagram">
  <div class="system-diagram__column"><strong>BERT</strong><br>雨が降ったので、［MASK］をさした<br>前後の文脈 → 隠された部分を予測</div>
  <div class="system-diagram__column"><strong>GPT</strong><br>雨が降ったので、<br>それまでの文脈 → 次の部分を予測</div>
  <div class="system-diagram__arrow">↓</div>
  <div class="system-diagram__column">隠された部分の候補：傘</div>
  <div class="system-diagram__column">続きの候補：傘<br>さらに続きを予測</div>
  <figcaption>図1：BERTとGPTの学習目標の違い。読みやすさのため単語単位で表した概念図です。</figcaption>
</figure>

実際のGPTの学習では、文全体を与えて複数の位置の次トークン予測を並列計算できます。次々にトークンを作るのは主に生成時の動作です。

## 3. 共通していた発想：事前学習と微調整

初代GPTの研究は、実は文章生成だけを目的としたものではありません。論文の題名も言語理解の改善を掲げています。分類、質問応答などを対象に、正解ラベルの少ない学習課題でも、大量の文章から先に知識を獲得しておけば性能を向上させられるかを調べました。

BERTも同じく、大量の文章で事前学習（Pre-training）を行い、目的に合わせた少量のラベル付きデータでモデルを微調整（Fine-tuning）するという考え方を採用しました。

<figure class="system-diagram">
  <div class="system-diagram__row"><strong>大量の文章：人手で付けた正解ラベルが不要</strong></div>
  <div class="system-diagram__arrow">↓ 事前学習 ↓</div>
  <div class="system-diagram__column"><strong>BERT</strong><br>穴埋め予測など</div>
  <div class="system-diagram__column"><strong>GPT</strong><br>次トークン予測</div>
  <div class="system-diagram__arrow">↓ 課題別のラベル付きデータによる微調整 ↓</div>
  <div class="system-diagram__column">分類・抜粋型の質問応答など</div>
  <div class="system-diagram__column">分類・選択式の質問応答など</div>
  <figcaption>図2：2018年の両モデルに共通する事前学習と微調整の流れ。学習目標は異なりますが、学習済みモデルを再利用する点は共通します。</figcaption>
</figure>

このため「BERTは理解専用、GPTは生成専用」と厳密に分けるのは正確ではありません。設計上の得意分野はありますが、GPTも言語理解に活用でき、BERTの仕組みも別の構成で生成に応用できます。初代BERTは通常のGPTのような左から右への文章生成を主目的とはしていません。

## 4. 次の時代への分岐

従来は分類や質問応答など、用途ごとにモデルを用意して学習することが一般的でした。両者は大量のテキストで共通のモデルを作り、必要な用途へ展開する可能性を示しました。その後GPTの系統では、モデルと学習データを大規模にすると何が起こるのか、という研究が重要になっていきます。

## 参考資料

1. Vaswani et al. (2017), [Attention Is All You Need](https://arxiv.org/abs/1706.03762)
2. Radford et al. (2018), [Improving Language Understanding by Generative Pre-Training](https://cdn.openai.com/research-covers/language-unsupervised/language_understanding_paper.pdf) / [OpenAIの発表（2018年6月11日）](https://openai.com/index/language-unsupervised/)
3. Devlin et al. (2018), [BERT: Pre-training of Deep Bidirectional Transformers for Language Understanding](https://arxiv.org/abs/1810.04805) / [Google Researchの発表](https://research.google/blog/open-sourcing-bert-state-of-the-art-pre-training-for-natural-language-processing/)
