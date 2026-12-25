# IBMはなぜゲームでAIを研究したのか？ ── Arthur Samuelとチェッカーズ

[IBMのAI・データ分析史：目次](ibm-ai-history-series.md)

現在のAIは文章や画像を生成できます。しかし、1950年代の研究者が知りたかったのは、もっと根本的なことでした。人間がすべての手順を教えなくても、コンピュータは経験から判断を改善できるのでしょうか。

IBMの研究者Arthur Samuel（アーサー・サミュエル）は、その実験にボードゲームのチェッカーズを選びました。[2]

## 1. なぜゲームだったのか

チェッカーズは二人で対戦し、盤上の駒を動かして相手の駒を取るゲームです。ルールは明確で、勝敗も判定できます。実験を繰り返し、プログラムの上達を確かめるには都合のよい題材でした。

1952年、サミュエルはIBM 701用のチェッカーズプログラムを作成しました。その後IBM 704に移植し、1955年に学習機能を備えたプログラムを完成させます。1956年にはテレビでも実演しました。[1]

1959年のIBM Journal of Research and Developmentに掲載された論文では、機械が対局を通じてプレーを改善する方法を報告しています。[1]

## 2. 探索：数手先の展開を調べる

ある盤面から行える手を考え、次に相手が行える手を列挙します。さらに自分の手、その次の相手の手と続けると、木の枝のように可能性が広がります。これをゲーム木と呼びます。[3]

相手は自分にとって有利な手を選ぶため、こちらの得点を下げる手を選ぶと考えて、どの手から始めるのが有利かを比較します。

<figure class="system-diagram">
  <div class="system-diagram__row"><strong>現在の盤面：自分はどの手を選ぶ？</strong></div>
  <div class="system-diagram__arrow">↓</div>
  <div class="system-diagram__column">
    <strong>手A</strong><br>
    相手の返し手1：+3<br>
    相手の返し手2：−2<br>
    最も不利な場合：−2
  </div>
  <div class="system-diagram__column">
    <strong>手B</strong><br>
    相手の返し手1：+1<br>
    相手の返し手2：+4<br>
    最も不利な場合：+1
  </div>
  <div class="system-diagram__row"><strong>この例では手Bを選択</strong></div>
  <figcaption>図1：自分と相手の選択を交互に考える探索（ミニマックスの概念図）。点数は説明用です。</figcaption>
</figure>

ただし、すべての可能性を調べるには膨大な計算が必要です。サミュエルのプログラムも限られた計算時間の中で、先の局面を調べる必要がありました。

## 3. 評価関数：盤面の有利さを数値にする

勝敗が決まるまで調べられないときは、その途中の盤面がどの程度有利かを評価します。

例えば、駒の数だけでなく、動かせる駒の多さや盤面の中央をどれだけ支配しているかも判断材料になります。こうした特徴を数値にし、重みを付けて足し合わせるのが評価関数の一例です。

評価の仕方がよければ、先をすべて読めなくてもよりよい手を選べます。しかし、評価する際の重みを人間が決めてしまうと、人間の判断に依存し続けます。

## 4. 機械学習：評価の仕方そのものを変える

サミュエルは1959年の論文で、二つの学習方法を詳しく検討しました。[1]

一つは、以前に現れた盤面と計算済みの評価を記録し、再び同じ盤面に出会ったときに利用する方法です。計算を繰り返さずに済み、その分さらに先を調べることができます。

もう一つは、対局経験から評価関数の係数などを調整する方法です。既知の盤面を覚えるだけでなく、初めて出会う盤面にも役立つ評価方法を学習しようとしました。

<figure class="system-diagram">
  <div class="system-diagram__column">
    <strong>探索</strong><br>
    今の盤面を入力<br>↓<br>候補手を評価<br>↓<br>手を選ぶ
  </div>
  <div class="system-diagram__column">
    <strong>学習</strong><br>
    対局から経験を得る<br>↓<br>評価結果を記録・評価方法を調整<br>↓<br>次の対局に反映
  </div>
  <figcaption>図2：探索は今の手を決める処理、学習は今後の判断を改善する処理です。</figcaption>
</figure>

論文ではプログラムの上達が報告されましたが、最善の係数に到達することや、学習の安定性が保証されたわけではありません。ゲームのルールや評価に使う特徴も、人が与えています。

## 5. ゲームがAI研究にもたらしたもの

ゲームに限れば、明確な目標を設定し、候補を比較することと、経験によって評価を改善することを組み合わせられます。この区別は、現代のAIを理解する上でも重要です。

コンピュータにすべての判断方法をあらかじめ書くのではなく、評価の一部を経験から改善させる。サミュエルの研究は、機械学習の初期の具体例となりました。

次回は、このゲーム木の探索という考え方を大規模な並列計算と専用ハードウェアで追求したIBMのチェス専用機、Deep Blueを見ていきます。

## 参考資料

1. Arthur L. Samuel (1959), [Some Studies in Machine Learning Using the Game of Checkers](https://www.cs.virginia.edu/~evans/greatworks/samuel1959.pdf), IBM Journal of Research and Development, 3(3), 210–229.
2. IBM History, [The games that helped AI evolve](https://www.ibm.com/history/early-games)
3. IBM Developer, [A beginner’s guide to artificial intelligence and machine learning](https://developer.ibm.com/articles/cc-beginner-guide-machine-learning-ai-cognitive/)

次の記事：[Deep Blueはなぜチェス世界王者に勝てたのか？](ibm-ai-history-deep-blue.md)
