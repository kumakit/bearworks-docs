# Llama・Qwenなどの公開モデル ── AIは自分のコンピュータでも動かせるのか？

[LLMの技術史（目次）](llm-history-series.md)の[前回](llm-history-chatgpt.md)では、ChatGPTによって対話型AIが身近になった流れを見ました。

インターネット上のAIサービスに質問を送る代わりに、モデルそのものを入手して、自分のPCや社内サーバーで動かすこともできます。これもLLMの重要な発展です。

## 1. 2023年、MetaがLLaMAを発表

2023年2月、MetaはLLaMAを発表しました。70億から650億のパラメータを持つモデル群で、パラメータとは、学習によって調整された数値です。研究利用を中心とする非商用ライセンスで、申請に基づき重みを提供しました。[1]

同年7月のLlama 2では、70億から700億パラメータの事前学習済みモデルと対話向けモデルが提供されました。商用利用も一定条件の下で可能になりましたが、独自ライセンスで、大規模サービスの利用条件や用途に関する制限がありました。[2][3]

重要なのは、研究者や開発者がモデルの重みを手に入れ、追加学習や独自の実行環境を試せるようになったことです。Meta以外にも公開モデルはすでに存在していましたが、LLaMAはその普及を後押しした代表的な存在です。

<figure class="system-diagram">
  <div class="system-diagram__column"><strong>外部のAIサービス</strong></div>
  <div class="system-diagram__column"><strong>公開重みの自己運用</strong></div>
  <div class="system-diagram__column">自分のアプリケーション</div>
  <div class="system-diagram__column">自分のアプリケーション</div>
  <span aria-hidden="true">↓</span>
  <span aria-hidden="true">↓</span>
  <div class="system-diagram__column">ネット経由でAPIに送信</div>
  <div class="system-diagram__column">自分のPC・社内サーバーへ</div>
  <span aria-hidden="true">↓</span>
  <span aria-hidden="true">↓</span>
  <div class="system-diagram__column">提供者がモデルを運用</div>
  <div class="system-diagram__column">自分がモデルを運用</div>
  <figcaption>図1　外部APIと自己運用の基本的な違い。公開モデルをクラウド上のAPIから利用することもできます。</figcaption>
</figure>

## 2. Qwen・Gemma・Graniteへ広がる

2024年、公開モデルはさらに広がりました。

- AlibabaのQwen：多言語対応に加え、数学やプログラミングに向けたモデルも展開。2024年のQwen2.5では多くのモデルにApache 2.0を採用しましたが、3Bと72Bには別のライセンスが適用されました。[4]
- GoogleのGemma：2024年2月、Geminiの研究・技術を活用した軽量モデルとして発表されました。利用・配布には独自の利用規約が適用されます。[5]
- IBMのGranite：2024年10月にGranite 3.0を発表し、企業向けのモデルをApache 2.0で提供しました。[6]

用途や性能、ライセンスでモデルを選べるようになりました。

## 3. 重みが公開されていれば、オープンソースなのか？

モデルの重みを取得できることと、開発の全過程を調べられることは同じではありません。

重みだけでも推論（回答の生成）や追加学習ができます。しかし、同等のモデルを一から再現するには、学習に使ったデータの構成や収集・加工手順、学習用コード、設定なども重要です。

2024年にOpen Source Initiative（OSI）が発表したオープンソースAIの定義1.0では、自由な利用・調査・改変・共有が可能な条件に加え、重み、コード、十分なデータ情報を重視しています。[7]

本記事では、モデル全体がこの定義を満たすとは限らないため、「公開モデル」または「公開重み」と呼びます。ライセンスもモデルごとに確認する必要があります。

## 4. なぜ個人のPCでも動かせるようになったのか？

大きな役割を果たしたのが量子化です。重みを表す数値の精度を下げることで、モデルを保存したり計算したりするために必要なメモリを減らす技術です。[8]

<figure class="system-diagram">
  <div class="system-diagram__row"><strong>70億パラメータの重み（概算）</strong></div>
  <span class="system-diagram__arrow" aria-hidden="true">↓</span>
  <div class="system-diagram__column"><strong>16ビット</strong><br>1個あたり2バイト</div>
  <div class="system-diagram__column"><strong>4ビット</strong><br>1個あたり0.5バイト</div>
  <span aria-hidden="true">↓</span>
  <span aria-hidden="true">↓</span>
  <div class="system-diagram__column">約14 GB</div>
  <div class="system-diagram__column">約3.5 GB</div>
  <figcaption>図2　量子化による重みの容量の違い（10進GBの理論値）。実際のファイルや実行時のメモリは追加情報、計算用領域などで増加します。</figcaption>
</figure>

量子化は回答の品質に影響することもあります。入力が長ければ、途中の計算結果を保持するメモリも増えます。速度はCPUやGPUに左右されます。

それでもllama.cppなどの実行ソフトウェアが発達し、対応するモデルを個人のPCなどで使える環境が広がりました。[8]

## 5. 選べるAIへ

たとえば、社内文書の要約はローカルモデルに任せ、難しい分析には外部サービスを使うという構成も考えられます。ローカル実行では文書を外部に送らず処理できる構成を選べますが、アクセス制御や更新、安全な実行環境の管理は自分たちの責任になります。

AIの発展とは、モデルの性能が高まることだけではありません。自分たちに合うモデルを選び、必要な場所で動かせるようになることも、その一部です。

次回は、AIが回答するだけでなく、考えるための計算を増やしたり、外部のツールを使って作業したりするようになった、[推論モデルとAIエージェント](llm-history-reasoning-agents.md)を見ていきます。

## 参考資料

1. Meta, [Introducing LLaMA: A foundational, 65-billion-parameter language model](https://ai.meta.com/blog/large-language-model-LLaMA-meta-ai/)（2023年2月）、Touvron et al., [LLaMA: Open and Efficient Foundation Language Models](https://arxiv.org/abs/2302.13971)（2023年）
2. Touvron et al., [Llama 2: Open Foundation and Fine-Tuned Chat Models](https://arxiv.org/abs/2307.09288)（2023年）
3. Meta, [LLAMA 2 Community License Agreement](https://github.com/Meta-Llama/llama/blob/main/LICENSE)
4. Qwen Team, [Qwen2.5-LLM: Extending the boundary of LLMs](https://qwenlm.github.io/blog/qwen2.5-llm/)（2024年）
5. Google, [Gemma: Google introduces new state-of-the-art open models](https://blog.google/innovation-and-ai/technology/developers-tools/gemma-open-models/)（2024年2月）、[Gemma Terms of Use](https://ai.google.dev/gemma/terms)
6. IBM, [IBM Introduces Granite 3.0: High Performing AI Models Built for Business](https://newsroom.ibm.com/2024-10-21-ibm-introduces-granite-3-0-high-performing-ai-models-built-for-business)（2024年10月）
7. Open Source Initiative, [The Open Source AI Definition – 1.0](https://opensource.org/ai/open-source-ai-definition)（2024年）
8. Frantar et al., [GPTQ: Accurate Post-Training Quantization for Generative Pre-trained Transformers](https://arxiv.org/abs/2210.17323)（2022年）、llama.cpp開発者, [量子化ツールの説明](https://github.com/ggml-org/llama.cpp/blob/master/tools/quantize/README.md)
