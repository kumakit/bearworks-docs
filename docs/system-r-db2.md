# System RとDb2は、データの扱いをどう変えたのか？

[前回のCICSの記事](cics-terminal-orders.md)では、端末から商品番号と数量を送り、CICSが注文処理のプログラムを実行する流れを見ました。注文したあと、担当者が注文番号を使って内容を確認するとします。画面に出したいのは、**商品名・注文数・現在庫**です。この情報が三つの表に分かれているとき、業務プログラムはどうやって集めればよいでしょうか。

## 1. 商品番号で、商品・注文・在庫の表を結びつける

商品名は「商品」、注文された数量は「注文明細」、現在の数量は「在庫」の表に置きます。ここでは倉庫を一つに絞り、在庫表には商品ごとに1行があるとします。注文番号1001の明細に商品番号P01があれば、同じ商品番号で商品表と在庫表を参照できます。

<figure class="system-diagram">
  <div class="system-diagram__row">
    <strong>注文明細（order_lines）</strong><br>
    注文1001 ／ P01 ／ 注文2個
  </div>
  <span class="system-diagram__arrow" aria-hidden="true">↓</span>
  <div class="system-diagram__row">
    <strong>商品番号P01で照合</strong>
  </div>
  <span aria-hidden="true">↓</span>
  <span aria-hidden="true">↓</span>
  <div class="system-diagram__column">
    <strong>商品</strong><br>
    products<br>
    P01 ／ ノート
  </div>
  <div class="system-diagram__column">
    <strong>在庫</strong><br>
    inventory<br>
    P01 ／ 8個
  </div>
  <figcaption>図1　注文番号1001の明細にあるP01を使って、商品名と現在庫を取り出す例。</figcaption>
</figure>

1970年にIBMのエドガー・F・コッドが発表した関係モデルでは、データを表として表し、行の中の値で表同士を関連づけます。IBMの研究プロジェクト**System R**は、この考え方で実用的な性能のデータベースを作れるかを検証しました。その研究から発展したSQLと問い合わせ最適化の技術は、1983年にMVS向けに出荷された**DB2（現在のDb2）**などの製品につながりました。[1][2]

## 2. SQLで、欲しい行と列を指定する

注文番号1001について、商品名・注文数・現在庫を取得する問い合わせを、現在のSQLの書き方で表すとこうなります。

``` { .sql .technical-diagram }
SELECT p.name,
       o.qty AS ordered_qty,
       i.qty AS stock_qty
FROM order_lines AS o
JOIN products AS p
  ON p.product_id = o.product_id
JOIN inventory AS i
  ON i.product_id = o.product_id
WHERE o.order_id = 1001;
```

- `WHERE` で、注文番号が1001の明細を指定します。
- `JOIN … ON` で、同じ商品番号を持つ行を結びつけます。
- `SELECT` で、画面に必要な列だけを指定します。

図1のデータなら、結果は **ノート・注文2個・現在庫8個** です。ここでの現在庫は照会時点の値です。このSQLは在庫を読み取る処理なので、注文数を在庫から差し引く操作は行いません。

この問い合わせには、どの表を先に読むか、どの索引を使うかという手順を書いていません。求める結果を指定し、その結果を得る手順をデータベースに委ねる書き方を**宣言的**と呼びます。[2][3]

## 3. データベースが検索手順を選ぶ

注文番号に索引がある場合、データベースはその索引を使って明細を絞る手順を候補にできます。索引は、値を手掛かりに該当する行を探すための構造です。表が小さい場合や、多くの行を読む必要がある場合は、表全体を順に読む手順のほうが効率的なこともあります。[3]

<figure class="system-diagram">
  <div class="system-diagram__row">
    <strong>SQLで欲しい結果を指定</strong><br>
    注文1001を指定<br>
    商品名・注文数・現在庫
  </div>
  <span class="system-diagram__arrow" aria-hidden="true">↓</span>
  <div class="system-diagram__row">
    <strong>データベースが候補を比較</strong><br>
    表を読む方法と結合順を見積もる
  </div>
  <span aria-hidden="true">↓</span>
  <span aria-hidden="true">↓</span>
  <div class="system-diagram__column">
    <strong>候補A</strong><br>
    索引で検索
  </div>
  <div class="system-diagram__column">
    <strong>候補B</strong><br>
    表を順に読む
  </div>
  <span aria-hidden="true">↓</span>
  <span aria-hidden="true">↓</span>
  <div class="system-diagram__row">
    <strong>選んだ計画で結果を取得</strong><br>
    ノート・注文2個・現在庫8個
  </div>
  <figcaption>図2　検索手順の候補を比較し、選んだ実行計画でSQLの結果を得る。下段の二つの矢印は、どちらの候補でも同じ結果を求めることを示す。[3]</figcaption>
</figure>

この判断を行うのが**問い合わせオプティマイザー**です。Patricia Selingerらが1979年に発表したSystem Rの論文では、表や索引の統計情報を使って候補のコストを見積もり、どの方法で表を読むか、どの順で表を結合するかを選ぶ仕組みが説明されています。データ量や索引が変われば、同じSQLでも選ばれる手順は変わり得ます。[3]

CICSが注文確認を担当する業務プログラムを呼び出し、そのプログラムがSQLで必要な情報を指定する。データがどこに置かれ、どの順に読まれるかを意識せずに画面を作れるのは、この役割分担があるためです。次回の「[残り1個に、2件の注文が来たら？](db2-order-locks.md)」では、注文が重なったときにデータベースが更新をどう調整するかを見ていきます。

## 参考資料

1. IBM、[The relational database](https://www.ibm.com/history/relational-database)。コッドの関係モデル、SQLの開発、1983年のDB2出荷。
2. M. M. Astrahanほか（1976年）、[System R: Relational Approach to Database Management](https://research.ibm.com/publications/system-r-relational-approach-to-database-management)。System Rの目的と、利用者を内部の記憶構造から切り離す設計。
3. P. G. Selingerほか（1979年）、[Access Path Selection in a Relational Database Management System](https://people.eecs.berkeley.edu/~brewer/cs262/3-selinger79.pdf)。統計情報を使ったコストの見積もり、アクセス方法と結合順の選択。
