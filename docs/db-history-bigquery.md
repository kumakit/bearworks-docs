# SQLで何十億行も調べられるのはなぜか？ ── DremelからBigQueryへ

[前回の記事](db-history-cloud-database.md)では、クラウド上でデータベースの運用をサービスとして任せたり、複数のサーバーに処理を分けたりする仕組みを見ました。

最後に取り上げたいのはGoogleのBigQueryです。

これまで見てきたDb2やPostgreSQLなどと同じようにSQLを使うのに、BigQueryはなぜ大量のデータ分析に向いているのでしょうか。

## 1. 注文を登録するDBと、注文の傾向を調べるDB

商品P01の注文1001を受け付ける業務を思い出してください。

注文システムは、一件の注文を登録し、対応する商品在庫を減らす必要があります。多数の利用者が同時に注文しても、短時間で正しく処理することが重要です。

一方、店長やデータ分析担当者から、こんな問いが出てきたとします。

- 昨年は、どの商品が最も売れたのか。
- 地域ごとに売れ方は違うのか。
- 過去5年間の需要はどう変化したのか。

どちらも同じ注文データを扱いますが、必要になる処理の特徴は異なります。

| 観点 | OLTP（業務処理） | OLAP（分析処理） |
| --- | --- | --- |
| 主な目的 | 業務を確実に実行する | データの傾向を調べる |
| 例 | 注文1001を登録する | 昨年の商品別販売数を集計する |
| 典型的な処理 | 少数の行の参照・更新を多数 | 多くの行・必要な列の参照・集計 |
| 設計で重視する点 | 更新の一貫性、応答時間 | 集計の処理量、分析の効率 |

BigQueryは後者を主な用途とするクラウド型のデータウェアハウスです。[1]

もちろん、一般的なRDBMSも分析を行えますし、BigQueryもトランザクションをサポートしています。ただし、用途に合わせて最適化されている部分が違います。

## 2. 2010年、GoogleのDremel

GoogleのSergey Melnikらは2010年、Dremelという大規模データ分析システムに関する論文を発表しました。[2]

当時、膨大なデータを調べるためには、MapReduceなどを使って分散処理を行う方法がありました。Dremelはそこで得られたデータなどに対して、SQLに似た問い合わせで対話的な分析を行える仕組みを示しました。

論文では、主に次の二つを組み合わせることで分析性能を高めています。

- **列指向のデータ配置**：必要な列のデータを効率的に読み出す。
- **階層的な分散処理**：複数の計算機に処理を分担させ、途中結果を集約する。

この技術は後にBigQueryの基盤となりました。2011年の限定プレビューを経て、2012年5月1日、GoogleはBigQueryを広く一般に利用可能にしたと発表しています。[3]

## 3. 行指向と列指向では、データをどう置くのか？

商品別の販売数量を集計するとします。表には注文番号、商品番号、数量、顧客名などが含まれていますが、今回必要なのは商品番号と数量だけです。

```sql
SELECT product_id, SUM(qty) AS total_qty
FROM sales_history
GROUP BY product_id;
```

ここで、表のデータをどのように保存しているかに着目してみましょう。

<figure class="system-diagram">
  <div class="system-diagram__column"><strong>行指向（イメージ）</strong></div>
  <div class="system-diagram__column"><strong>列指向（イメージ）</strong></div>
  <div class="system-diagram__column">1001, P01, 1, 顧客A<br>1002, P02, 2, 顧客B<br>1003, P01, 3, 顧客C</div>
  <div class="system-diagram__column">注文番号：1001, 1002, 1003<br><strong>商品番号：P01, P02, P01</strong><br><strong>数量：1, 2, 3</strong><br>顧客名：A, B, C</div>
  <div class="system-diagram__row"><strong>今回の集計結果：P01は4個、P02は2個</strong></div>
  <figcaption>図1　行指向では一件分の各項目がまとまり、列指向では同じ項目の値がまとまる概念図。列指向では集計に必要な商品番号・数量を主に参照できる。実際のディスク構造や圧縮方式は省略。[1][2]</figcaption>
</figure>

行指向は一件の注文に関わる複数の項目をまとめて取り出すような処理と相性が良い設計です。

列指向では、集計に必要な列を選んで参照しやすく、同じ種類の値をまとめることで圧縮の効果が得られる場合もあります。

BigQueryでは列指向のデータ形式を利用して、分析に必要な列を効率よく読み取ります。[1][2] ただし、索引付きの行指向DBにも効率よく検索する方法がありますし、列指向なら常にすべての問い合わせが速いわけではありません。

## 4. 一つのSQLを、多数の計算機で分担する

商品P01の合計販売数を求める場合、注文データを複数の範囲に分け、それぞれで小計を出してから合計することもできます。

<figure class="system-diagram">
  <div class="system-diagram__row"><strong>SQLで商品別販売数を問い合わせる</strong></div>
  <span class="system-diagram__arrow" aria-hidden="true">↓</span>
  <div class="system-diagram__row"><strong>クエリ実行基盤</strong><br>集計処理を分担する</div>
  <span aria-hidden="true">↓</span><span aria-hidden="true">↓</span>
  <div class="system-diagram__column"><strong>計算機A</strong><br>データの一部を集計<br>P01：300個</div>
  <div class="system-diagram__column"><strong>計算機B</strong><br>別の部分を集計<br>P01：400個</div>
  <span aria-hidden="true">↓</span><span aria-hidden="true">↓</span>
  <div class="system-diagram__row"><strong>小計を統合</strong><br>P01：700個</div>
  <figcaption>図2　複数の計算機で集計を分担し、部分結果をまとめる簡略図。数値は説明用。Dremelの階層的な実行方式を基にしているが、すべてのクエリがこの形で実行されるわけではない。[2]</figcaption>
</figure>

さらにBigQueryでは、データの保存を担うストレージと、SQLを実行する計算資源を分離しています。データ量が増えたときに、保存容量と処理能力を同じ比率で増やす必要がない構造です。[4]

利用者は計算機を一台ずつ準備するのではなく、データを保存してSQLを送ります。裏側ではサービスが計算資源を割り当てます。とはいえ、実行計画や処理量、クエリの費用まで考えなくてよいという意味ではありません。

## 5. 自分の手で試してみる

次のSQLは、説明用に4件の注文をその場で作り、商品別に数量を集計するGoogleSQLの例です。実際の顧客データは使いません。

```sql
WITH sales AS (
  SELECT 1001 AS order_id, 'P01' AS product_id, 1 AS qty
  UNION ALL SELECT 1002, 'P02', 2
  UNION ALL SELECT 1003, 'P01', 3
  UNION ALL SELECT 1004, 'P02', 1
)
SELECT product_id, SUM(qty) AS total_qty
FROM sales
GROUP BY product_id
ORDER BY product_id;
```

結果はP01が4個、P02が3個です。BigQueryのサンドボックスでは、制限された範囲で料金をかけずにSQLを学べます。[5]

この小さな例なら普通のデータベースでも簡単に計算できます。BigQueryの特徴は、同じような集計の発想を、はるかに大規模なデータへ広げられることです。

## 6. データベースの技術史を振り返って

1970年の関係モデルから始まり、データベースは企業の取引を確実に記録し、利用者がSQLで必要な情報を指定できるように進化してきました。

Db2やOracle、SQL Serverが企業の業務を支え、PostgreSQLやMySQLが選択肢を広げ、クラウドの登場でデータベースの利用形態も変わりました。

しかし、すべてのデータベースが一つの最適な形へ進化したわけではありません。何を記録したいのか。どのくらいの速さで応答すべきなのか。大量のデータから何を知りたいのか。

コンピュータとデータベースの発展をたどると、**目的に応じて、データの扱い方そのものを変えてきた歴史**であることが分かります。

次にデータを分析するときには、そのSQLの裏側で、どんなデータ配置や計算の分担が動いているかも想像してみたいと思います。

[データベース技術史の目次へ戻る](db-history-series.md)

## 参考資料

1. Google Cloud、[BigQuery overview](https://docs.cloud.google.com/bigquery/docs/introduction) — 分析向けの列指向ストレージとSQL、トランザクション対応。
2. Sergey Melnikほか（2010年）、[Dremel: Interactive Analysis of Web-Scale Datasets](https://research.google.com/pubs/archive/36632.pdf) — 列指向のデータ配置と階層的な分散実行の原論文。
3. Google（2012年5月1日）、[Google BigQuery brings Big Data analytics to all businesses](https://developers.googleblog.com/google-bigquery-brings-big-data-analytics-to-all-businesses/) — 一般公開の当時の発表。
4. Google Cloud（2017年）、[Separation of storage and compute in BigQuery](https://cloud.google.com/blog/products/bigquery/separation-of-storage-and-compute-in-bigquery) — ストレージとDremelによる計算基盤の分離。
5. Google Cloud、[Try BigQuery using the sandbox](https://docs.cloud.google.com/bigquery/docs/sandbox) — サンドボックスの利用方法と制限。
