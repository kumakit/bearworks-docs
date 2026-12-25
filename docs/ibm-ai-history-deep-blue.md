# Deep Blueはなぜチェス世界王者に勝てたのか？ ── IBMの探索と並列処理

[IBMのAI・データ分析史：目次](ibm-ai-history-series.md) / [前回：Arthur Samuelとチェッカーズ](ibm-ai-history-early-games.md)

1997年5月、IBMのチェス専用コンピュータDeep Blueが、当時の世界王者Garry Kasparov（ガルリ・カスパロフ）に勝利しました。

その強さには、計算速度だけでなく探索と評価の設計が重要でした。

## 1. 大学での研究からIBMへ

1980年代、カーネギーメロン大学のFeng-hsiung Hsu（許峰雄）らはチェス用の専用機ChipTestを開発しました。1987年の北米コンピュータチェス選手権で優勝します。[1]

この研究を発展させたのがDeep Thoughtです。HsuとMurray Campbellは1989年にIBM Researchに入り、Joe Hoaneらも加わって開発を継続しました。この系譜から生まれたチェス専用機がDeep Blueです。

## 2. 二度の対戦：1996年と1997年

Deep Blueは1996年2月、米国フィラデルフィアでカスパロフと6局の試合を行いました。初戦はDeep Blueが勝ちましたが、試合全体ではカスパロフが4対2で勝っています。[1]

翌年5月、ニューヨークで改良版Deep Blueが再戦しました。今度は2勝1敗3引き分け、3.5対2.5でDeep Blueが勝ち、通常の大会用持ち時間の条件で現役世界王者に試合全体で勝利した初のコンピュータとなりました。[1]

この間、開発チームは専用チップを改良し、数を増やす一方、チェスの評価関数を重点的に設計・調整しました。[2]

## 3. 探索と枝刈り：全部を調べる必要はない

チェスでは次に指せる手に続き、相手の返し手、その次の手と、可能な局面が急速に増えていきます。一つの試合のすべての展開を最後まで計算することは現実的ではありません。

Deep Blueはゲーム木を探索し、相手も最善の手を指すと仮定した上で候補を比較します。αβ（アルファベータ）枝刈りなどを利用して、すでに調べた情報から最善手の選択に影響しないと判断できる枝の探索を省きます。[3]

<figure class="system-diagram">
  <div class="system-diagram__row"><strong>現在の局面：自分が選べる手はAまたはB</strong></div>
  <div class="system-diagram__column">
    <strong>手A</strong><br>
    相手の返し手を調べる<br>
    +4、+2<br>
    最も不利な場合：+2
  </div>
  <div class="system-diagram__column">
    <strong>手B</strong><br>
    相手の返し手1：−1<br>
    返し手2：調査を省略<br>
    Aより不利と確定
  </div>
  <div class="system-diagram__row"><strong>手Aを選択</strong></div>
  <figcaption>図1：αβ枝刈りの簡略例。相手が最善の返し手を選ぶと想定した場合、手Bの残りを調べずに済みます。</figcaption>
</figure>

さらに、駒の価値や配置、キングの安全性などを評価関数で数値化し、探索を打ち切った局面でも判断できるようにしました。また、重要な展開は特に深く読むなど、探索の深さも工夫しています。[2]

## 4. 480個の専用チップで計算する

1997年のシステムについて開発者が発表した論文によれば、Deep Blueは30ノードのIBM RS/6000 SPと480個のチェス用チップで構成されていました。[2]

汎用CPUはゲーム木の上位を探索し、残りのCPUや専用チップに細かな探索を割り当てます。専用チップにはチェスの合法手を生成し、局面を評価するための回路が組み込まれています。[2][3][4]

<figure class="system-diagram">
  <div class="system-diagram__row"><strong>主CPU：ゲーム木の上位を探索・作業を分配</strong></div>
  <div class="system-diagram__arrow">↓</div>
  <div class="system-diagram__column">
    <strong>他のCPU（ワーカー）</strong><br>
    割り当てられた局面を探索
  </div>
  <div class="system-diagram__column">
    <strong>各ワーカーに接続された専用チップ</strong><br>
    さらに深い探索と局面評価
  </div>
  <div class="system-diagram__row">結果を集約して指し手を決定</div>
  <figcaption>図2：Deep Blueのハイブリッド並列探索（概念図）。各CPUとチップで処理を分担します。</figcaption>
</figure>

この構成では、局面により処理速度は異なるものの、1秒間に2億局面近くを探索できる場合がありました。[2] 重要なのは速度に加えて、専用ハードウェア、効率的な探索、精巧な評価方法が組み合わされたことです。

## 5. 現代のLLMと何が違うのか

Deep Blueは、大量の文章から学習して言語を生成するLLMとは異なります。チェスという明確なルールの下で探索を行い、設計・調整された評価方法と過去の棋譜データベースなどを活用して指し手を決めます。[2]

一方、現代の大規模言語モデルは大量の文章などから数値パラメータを学習し、それを使って出力を生成します。問題の定義も技術の構成も異なります。

そのため、世界王者に勝ったことは人間の知能全体を超えたという意味ではありません。ただし、複雑な問題を多数の計算に分け、高速に評価する方法は、ゲームを超えて産業にもつながる重要な考え方でした。

次回は、IBMが1990年代から研究を進めたデータマイニングを取り上げます。

## 参考資料

1. IBM History, [Deep Blue](https://www.ibm.com/history/deep-blue)
2. Murray Campbell, A. Joseph Hoane Jr., Feng-hsiung Hsu (2002), [Deep Blue](https://research.ibm.com/publications/deep-blue), Artificial Intelligence 134, 57–83. [論文全文](https://citeseerx.ist.psu.edu/document?doi=ad2c1efffcd7c3b7106e507396bdaa5fe00fa597&repid=rep1&type=pdf)
3. Feng-hsiung Hsu et al. (1995), [Deep Blue system overview](https://research.ibm.com/publications/deep-blue-system-overview)
4. Feng-hsiung Hsu (1999), [IBM’s Deep Blue chess grandmaster chips](https://research.ibm.com/publications/ibms-deep-blue-chess-grandmaster-chips)

次の記事：[IBMとデータマイニング](ibm-ai-history-data-mining.md)
