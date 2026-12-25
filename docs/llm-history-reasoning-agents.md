# 推論モデルとAIエージェント ── 回答するAIから、仕事を進めるAIへ

[連載目次](llm-history-series.md) ／ [前回：公開モデルとローカルLLM](llm-history-open-models.md)

LLMの普及によって、文章の生成や要約が身近になりました。次の課題は、複雑な問題を解き、必要な情報を自分で調べ、外部のシステムを使って仕事を進めることです。

この変化には、推論モデルの発展と、LLMを組み込んだシステムの進化という二つの方向があります。

## 1. 学習時だけでなく、回答時にも計算を増やす

従来の自己回帰型LLMは、入力された文章をもとに次のトークンを予測し、それを繰り返して回答を生成します。

2022年、Googleの研究チームは、問題を解く途中の手順を例として示す Chain-of-Thought（CoT） prompting によって、算数や論理問題の成績が改善することを報告しました。[1] 重みを更新しなくても、入力の与え方が推論の成績を変えることを示した研究です。

2024年9月、OpenAIはo1-previewを発表しました。o1の系列では強化学習を用い、複雑な問題を解くために回答前の計算を増やす方法に取り組みました。[2]

<figure class="system-diagram">
  <div class="system-diagram__column"><strong>比較的短い推論で回答</strong><br>質問から回答を生成</div>
  <div class="system-diagram__column"><strong>推論に計算を多く割り当てる</strong><br>問題を分解し、候補を検討</div>
  <div class="system-diagram__column">短い待ち時間<br>要約や定型的な作業など</div>
  <div class="system-diagram__column">より多くの計算・時間<br>難しい数学・設計など</div>
  <figcaption>図1　推論時の計算量と用途の違い。いずれも概念的な比較で、すべてのモデルが同じ内部処理を行うわけではありません。</figcaption>
</figure>

2025年1月のDeepSeek-R1の論文では、強化学習などを組み合わせて推論能力を高め、さらにその能力を小規模なQwenやLlama系のモデルへ蒸留したことが報告されています。[3]

Googleも2025年にGemini 2.5を発表し、複雑な問題を解くための推論を重視しました。[8]

回答時に使える計算量を増やすという選択肢は、モデルの規模だけでなく、問題に応じて時間や計算費用を調整する発想にもつながりました。ただし、計算時間を長くすれば常に正しい答えになるわけではありません。

## 2. LLMは情報源や道具とつながる

LLMの重みの中にある知識だけでは、最新の売上データや社内規程を調べることはできません。

2020年には、外部の文章を検索し、その結果を言語生成に取り込むRAG（検索拡張生成）の研究が発表されました。[4] この研究はモデルの微調整も行いましたが、RAG型のシステムでは、運用中の参照資料をモデルの重みとは別に更新できるという利点があります。

また、2022年に発表されたReActでは、言語モデルによる判断と、外部環境に対する操作を交互に行うアプローチが提案されました。[5]

2024年にはAnthropicが、モデルと外部システムの接続を共通化するためのMCP（Model Context Protocol）を公開しています。[6] 2025年12月には、MCPなどをもとにLinux Foundationの下でAgentic AI Foundationが設立されました。[9] MCPは接続の仕様であり、モデル自体を賢くしたりアクセス権を自動的に保証したりするものではありません。

## 3. AIエージェントで何が変わるのか

AIエージェントは、LLMを中心に、道具、実行環境、状態管理などを組み合わせたシステムです。

例えば、売上の減少理由を調べる作業では、会話だけで答えを出すのではなく、データを取得してSQLで集計し、結果を見ながら別の集計方法を選ぶことができます。

<figure class="system-diagram">
  <div class="system-diagram__row"><strong>依頼：売上減少の原因を調査</strong></div>
  <span class="system-diagram__arrow" aria-hidden="true">↓</span>
  <div class="system-diagram__row"><strong>LLM・制御プログラム</strong><br>次の作業を選択</div>
  <span class="system-diagram__arrow" aria-hidden="true">↕ ツール呼び出し・実行結果</span>
  <div class="system-diagram__column">DB・SQL<br>期間別・製品別の集計</div>
  <div class="system-diagram__column">資料検索・計算<br>関連情報を照合</div>
  <span class="system-diagram__arrow" aria-hidden="true">↓ 必要なら再調査</span>
  <div class="system-diagram__row">出典と集計値を示して報告<br>重要な変更操作は人間が承認</div>
  <figcaption>図2　AIエージェントの作業例。外部データの取得や集計の実行は、接続されたツールが担当します。</figcaption>
</figure>

あらかじめ決めた経路を通る業務ワークフローと、モデルが次の行動を動的に選ぶエージェントは、使い分けが必要です。Anthropicも2024年の解説で、単純な構成から始め、必要な場合に複雑なエージェントを利用する方法を紹介しています。[7]

企業システムであれば、入力された指示をそのまま実行させず、権限を絞る、重要な操作を承認制にする、実行ログを残す、SQLの結果と報告内容を照合する、といった仕組みが必要です。例えば2026年10月、IBMはエージェントの識別情報・権限・動作を管理する企業向け機能を発表しています。[10]

## 4. Googleの研究から、多くの企業が取り組む技術へ

2017年にTransformerが発表された後、GoogleのBERT、OpenAIのGPT、Metaやアリババなどの公開モデル、Anthropicの接続技術、DeepSeekの推論モデルなど、さまざまな研究チームが独自に発展させてきました。

技術史を振り返ると、同じ発想が研究論文や公開された実装を通じて別の企業や研究機関に伝わり、その先で新しい使い方が生まれていることが分かります。

最終的にはモデルの性能だけでなく、[データベース](db-history-series.md)、権限管理、検証、業務ルールとの組み合わせが、実際に仕事を任せられるシステムを作るうえで重要になります。

## 参考資料

1. Wei et al. (2022), [Chain-of-Thought Prompting Elicits Reasoning in Large Language Models](https://arxiv.org/abs/2201.11903)。
2. OpenAI (2024), [Learning to reason with LLMs](https://openai.com/index/learning-to-reason-with-llms/)。
3. DeepSeek-AI (2025), [DeepSeek-R1: Incentivizing Reasoning Capability in LLMs via Reinforcement Learning](https://arxiv.org/abs/2501.12948)。
4. Lewis et al. (2020), [Retrieval-Augmented Generation for Knowledge-Intensive NLP Tasks](https://arxiv.org/abs/2005.11401)。
5. Yao et al. (2022), [ReAct: Synergizing Reasoning and Acting in Language Models](https://arxiv.org/abs/2210.03629)。
6. Anthropic (2024), [Introducing the Model Context Protocol](https://www.anthropic.com/news/model-context-protocol)。
7. Anthropic (2024), [Building effective AI agents](https://www.anthropic.com/research/building-effective-agents)。
8. Google (2025), [Gemini 2.5: Our most intelligent AI model](https://blog.google/innovation-and-ai/models-and-research/google-deepmind/gemini-model-thinking-updates-march-2025/)。
9. Linux Foundation (2025), [Announces the Formation of the Agentic AI Foundation](https://www.linuxfoundation.org/press/linux-foundation-announces-the-formation-of-the-agentic-ai-foundation)。
10. IBM (2026), [IBM Introduces Identity and Control for AI Agents](https://newsroom.ibm.com/2026-10-27-ibm-introduces-identity-and-control-for-ai-agents%2C-securing-frontier-intelligence-for-the-enterprise)。
