# ChatGPTと対話型AI ── 言葉を続けるモデルから、指示に応えるモデルへ

[前回の記事](llm-history-scaling.md)では、モデルの規模や学習データの増加によって、言語モデルの能力が広がってきた流れを見ました。

しかし、大量の文章を学習したモデルが、必ずしも人間の依頼に沿って応答するとは限りません。そこで重要になったのが、人間が望む応答の例や評価を使った学習です。

## 1. 文章を続けることと、指示に従うことは違う

GPT-3は、入力された文章の次に現れるトークンを予測するように学習した言語モデルです。しかし、人間が「この文章を3行で要約して」と依頼したとき、モデルが意図を理解して、そのとおりに応答するとは限りません。

2022年、OpenAIの研究者は、GPT-3を人間からのフィードバックで追加学習したInstructGPTの研究を発表しました。[1][2]

特定の評価用プロンプトでは、13億パラメータのInstructGPTの応答が、1750億パラメータのGPT-3の応答より人間に好まれました。[2] この結果は小さいモデルがあらゆる場面で高性能という意味ではありません。モデルの規模とは別に、どう応答するよう学習させるかも重要だということです。

## 2. 人間の評価をどう学習に利用するのか？

InstructGPTの研究で用いられた学習方法は、大きく三つの段階に分かれます。[2]

<figure class="system-diagram">
  <div class="system-diagram__row"><strong>事前学習済みのGPT-3</strong><br>文章を予測する知識と能力</div>
  <span class="system-diagram__arrow" aria-hidden="true">↓</span>
  <div class="system-diagram__row"><strong>① SFT（教師あり微調整）</strong><br>人間による応答例を学習</div>
  <span class="system-diagram__arrow" aria-hidden="true">↓ SFT済みモデルで応答候補を生成</span>
  <div class="system-diagram__row"><strong>② 報酬モデルの学習</strong><br>人間による応答の順位付けを学習</div>
  <span class="system-diagram__arrow" aria-hidden="true">↓</span>
  <div class="system-diagram__row"><strong>③ 強化学習（RL）</strong><br>報酬モデルの評価を利用して応答を調整</div>
  <span class="system-diagram__arrow" aria-hidden="true">↓</span>
  <div class="system-diagram__row"><strong>指示に応える言語モデル</strong></div>
  <figcaption>図1　InstructGPTの学習方法を簡略化した概念図。①で得たモデルを使って候補を生成し、②で評価を学び、③で言語モデルを調整する。[2]</figcaption>
</figure>

まず、望ましい応答を人間が書き、モデルに学習させます。次に、複数の候補を人間が比較し、その選好を予測する報酬モデルを学習させます。

最後に、報酬モデルから得られる評価を使い、PPO（Proximal Policy Optimization）という強化学習アルゴリズムで言語モデルを微調整します。

人間からのフィードバックを利用する強化学習は、RLHF（Reinforcement Learning from Human Feedback）と呼ばれます。PPOはこの研究で採用された手法ですが、現在のすべての言語モデルが同じ学習方法を使うという意味ではありません。

## 3. 2022年11月30日、ChatGPTが登場する

2022年11月30日、OpenAIはChatGPTを研究プレビューとして公開しました。当初のモデルはGPT-3.5系列をもとに、InstructGPTに近い手法で対話用に追加学習されたものです。人間のトレーナーは利用者役とアシスタント役の両方を演じ、会話の学習例を提供しました。[3]

これは、一度だけ文章を生成するのではなく、利用者が質問を追加したり、回答の修正を依頼したりする利用方法へ発展させたものです。

<figure class="system-diagram">
  <div class="system-diagram__column"><strong>利用者</strong><br>「SQLを初心者向けに説明して」</div>
  <div class="system-diagram__column"><strong>チャットアプリ</strong><br>会話の画面と入力管理</div>
  <div class="system-diagram__row">↓　指示や必要な会話履歴をモデルへ渡す　↓</div>
  <div class="system-diagram__row"><strong>基盤の言語モデル</strong><br>入力を条件に応答を生成</div>
  <span class="system-diagram__arrow" aria-hidden="true">↓</span>
  <div class="system-diagram__row"><strong>アプリが回答を表示</strong><br>「SQLは、DBに問い合わせるための言語です」</div>
  <div class="system-diagram__row">利用者が「具体例も」と追加質問し、会話を続ける</div>
  <figcaption>図2　対話型AIの利用イメージ。アプリが扱う会話情報と、応答を生成する言語モデルを区別している。実際の製品の内部構成そのものではない。</figcaption>
</figure>

ChatGPTというアプリケーションと、応答を生成する基盤のLLMは同じものではありません。チャット画面や会話の管理を利用者に提供する仕組みと、入力に応じて言葉を生成する仕組みが組み合わさっています。

## 4. 2023年、対話型AIは複数の企業へ広がる

Transformerを発表したGoogleは、対話型AIの製品開発も進めます。2023年3月、LaMDAを基盤とする試験的なサービスBardへのアクセスを段階的に開始しました。[4]

同年3月、AnthropicもAIアシスタントClaudeを発表し、安全で役に立つAIへの研究を背景に、対話画面やAPIを通じた提供を進めました。[5] 12月にはGoogleがGeminiを発表し、BardにGemini Proを組み込んだほか、画像や音声なども扱うモデルへ展開しました。[6]

Transformerから始まった技術の流れは、Googleだけでなく異なる企業の研究や製品開発へ広がり、各社が異なる学習方法・安全性・提供形態を模索するようになりました。

## 5. 自然な対話ができても、正しいとは限らない

2022年の発表時点で、OpenAIはもっともらしい誤答や、不適切な要求への対処などに限界があることも説明しています。[3]

事実と異なる内容をもっともらしく生成する現象は、ハルシネーション（幻覚）と呼ばれます。人間が望ましいと評価する応答を学習しても、事実の正しさや安全性が常に保証されるわけではありません。

対話型AIが広げたのは、専門的なプログラムを作らなくても、自然な言葉でモデルの能力を利用する方法です。次回は、こうしたモデルを手元の環境でも利用できるようにしていった[オープンなモデルの歴史](llm-history-open-models.md)を見ていきます。

[連載目次](llm-history-series.md)

## 参考資料

1. OpenAI（2022年）、[Aligning language models to follow instructions](https://openai.com/index/instruction-following/)。GPT-3と指示に従うモデルの違い。
2. Long Ouyangほか（2022年）、[Training language models to follow instructions with human feedback](https://arxiv.org/abs/2203.02155)。InstructGPTの学習手順、報酬モデル、PPO、人間による評価。
3. OpenAI（2022年11月30日）、[Introducing ChatGPT](https://openai.com/index/chatgpt/)。当初のChatGPTの公開、対話学習、限界。
4. Google（2023年3月21日）、[Try Bard and share your feedback](https://blog.google/innovation-and-ai/products/try-bard/)。LaMDAを基盤としたBardの提供開始。
5. Anthropic（2023年3月14日）、[Introducing Claude](https://www.anthropic.com/news/introducing-claude)。Claudeの発表と提供形態。
6. Google（2023年12月）、[Introducing Gemini](https://blog.google/innovation-and-ai/technology/ai/google-gemini-ai/)。Geminiの発表とBardへの導入。
