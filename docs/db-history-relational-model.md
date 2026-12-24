# なぜ関係データベースが生まれたのか？ ── 階層型・ネットワーク型からCoddの関係モデルへ

[日本のメインフレームの技術史](japan-mainframe-series.md)では、企業が大量の情報を扱うための計算機や、その上で動作するソフトウェアの発展をたどりました。

今回は、情報の保存・取得方法の歴史をたどります。現在よく使う関係データベースは、最初から存在していたわけではありません。

## 1. 企業の情報を、木の構造で管理する

IBMのIMS（Information Management System）の開発は、アポロ計画における宇宙船の大量の部品情報を管理する取り組みから始まりました。1966年に共同開発が始まり、1968年には実際にシステムが稼働しています。[1]

IMSの特徴の一つは、データを**階層構造**で表すことです。

例えば、顧客、注文、その注文明細という順に、親となるレコードの下に子となるレコードを配置することができます。ここでは顧客C01が商品P01を1個注文したものとしましょう。

<figure class="system-diagram">
  <div class="system-diagram__row"><strong>顧客</strong><br>C01（顧客A）</div>
  <span class="system-diagram__arrow" aria-hidden="true">↓</span>
  <div class="system-diagram__row"><strong>注文</strong><br>1001</div>
  <span aria-hidden="true">↓</span>
  <span aria-hidden="true">↓</span>
  <div class="system-diagram__column"><strong>注文明細</strong><br>P01 × 1個</div>
  <div class="system-diagram__column">その他の明細<br>（存在する場合）</div>
  <figcaption>図1　顧客を起点に、注文と注文明細を順にたどる階層構造の例。</figcaption>
</figure>

この構造では、顧客ごとの注文履歴を取り出すための経路が明確です。決まった経路で大量の情報を読み出す用途に適しています。

ただし、業務の要求が変化したらどうなるでしょうか。例えば商品P01を購入した顧客を、顧客番号の分からない状態から調べたい場合です。上の単純な階層構造だけでは、商品を起点とする効率的な検索経路がありません。追加の索引や別途設計した経路が必要になる場合があります。

## 2. ネットワーク型では、複数の経路をたどる

データ間のつながりは、必ずしも木の構造だけで表せるわけではありません。顧客は複数の商品を購入し、同じ商品は複数の顧客から注文されます。

そこで、レコードを複数の関係で結びつける**ネットワーク型データベース**が登場しました。

Charles Bachmanが開発に携わったIntegrated Data Store（IDS）は、その代表例です。CODASYLのData Base Task Group（DBTG）は、1971年にデータベースの仕様を報告書としてまとめました。[2][3]

CODASYLのモデルでは、所有者（owner）とメンバー（member）という役割を持つレコードを組み合わせ、複数の関連を定義します。商品から注文明細をたどる経路と、注文から注文明細をたどる経路をそれぞれ用意することもできます。

Bachmanは1973年のチューリング賞講演『The Programmer as Navigator』で、プログラマーがデータ空間を進み、目的の情報への経路を選択するという考え方を説明しました。[3]

こうした方式は、処理に適した経路が分かっていれば効率よくデータにアクセスできます。

しかし、さまざまな利用者が保存済みのデータから新しい情報を取り出そうとすると、取得経路の指定や維持が負担になります。データ構造の変更が、その経路を前提としたプログラムに影響することもあります。

## 3. 1970年、Coddがデータを見る視点を変える

IBMの研究者Edgar F. Coddは、1970年に『A Relational Model of Data for Large Shared Data Banks』という論文を発表しました。[4]

Coddはデータの保存方法やアクセス経路を利用者が意識しなくて済むよう、数学の**関係（relation）**に着目しました。

ここでいう関係は、レコード同士をつなぐ物理的なリンクのことではありません。例えば注文番号、顧客番号、商品番号などの値の組を集めた集合としてデータを表現します。

現代の関係データベースで使う表に近い形式で、先ほどの情報を表してみましょう。

**顧客**

| 顧客番号 | 顧客名 |
| --- | --- |
| C01 | 顧客A |

**注文**

| 注文番号 | 顧客番号 |
| --- | --- |
| 1001 | C01 |

**注文明細**

| 注文番号 | 明細番号 | 商品番号 | 数量 |
| --- | --- | --- | ---: |
| 1001 | 1 | P01 | 1 |

顧客番号、注文番号などは、レコードを識別したり、別の表の情報を参照したりするときに使います。注文明細は、注文番号と明細番号の組で一意に識別できます。

この表には、顧客から注文へ進む手順や、商品から顧客へ戻る経路は書かれていません。

しかし、項目の値が一致するという条件で表を結びつければ、商品P01を注文した顧客を取り出すことができます。

<figure class="system-diagram">
  <div class="system-diagram__column"><strong>ナビゲーション型の発想</strong><br>どの経路をたどるか</div>
  <div class="system-diagram__column"><strong>関係モデルの発想</strong><br>どの値を条件に組み合わせるか</div>
  <span aria-hidden="true">↓</span>
  <span aria-hidden="true">↓</span>
  <div class="system-diagram__column">定義された関連を順にたどり<br>注文から顧客へ到達</div>
  <div class="system-diagram__column">商品番号P01の明細を選ぶ<br>注文番号・顧客番号で結びつける</div>
  <div class="system-diagram__row"><strong>得られる情報：P01を購入した顧客A</strong></div>
  <figcaption>図2　同じ問い合わせを、レコード間の経路と、表の値の関係という異なる考え方で表現した概念図。</figcaption>
</figure>

## 4. 「何を知りたいか」と「どう取得するか」を分ける

例えば、データ量の増加に対応するために索引を追加したり、物理的な保存場所を変更したりしても、利用者が問い合わせる内容は基本的に変えずに済みます。Coddは、こうしたデータの表現方法からプログラムを独立させることを重視しました。[4]

ただし、表の項目をなくしたり意味を変えたりすれば、アプリケーションへの影響を考える必要があります。

また、関係モデルでも、複数の表を結びつける処理には時間や計算資源が必要です。高速に処理するためには、データベース側で適切な取得方法を選ぶ仕組みが重要になります。

階層型やネットワーク型にも長所があり、IMSは企業で使われ続けています。[1] 関係モデルは、変化する利用要求に対応するという課題に異なる解決策を示したのです。

## 5. 理論から、実用的なデータベースへ

Coddが1970年に示したのは関係モデルの理論です。その論文で今日のSQLが完成していたわけではありません。[4][5]

この理論を実際の計算機の上で動かし、使いやすい問い合わせ言語を設計して、実用的な速度で処理することがその後の課題でした。

そこで次回は、「[System RとDb2の誕生](db-history-system-r-db2.md)」へ進みます。IBMの研究者たちが、関係モデルをどのように企業で使える技術へ発展させていったのかを見ていきます。

[データベース技術史の目次へ戻る](db-history-series.md)

## 参考資料

1. IBM、[History of IMS: Beginnings at NASA](https://www.ibm.com/docs/en/zos-basic-skills?topic=itn-history-ims-beginnings-nasa)。アポロ計画とIMSの開発経緯。
2. ACM SIGMOD、[CODASYL Reports](https://www.sigmod.org/publications/anthology/vol6/codasyl.htm)。Data Base Task Groupの1971年4月報告などの書誌情報。
3. Charles W. Bachman（1973年）、[The Programmer as Navigator](https://people.csail.mit.edu/tdanford/6830papers/bachman-programmer-as-navigator.pdf#page=4), *Communications of the ACM*, Vol. 16, No. 11, pp. 653–658。IDS、CODASYL、データのナビゲーションに関するチューリング賞講演。
4. Edgar F. Codd（1970年）、[A Relational Model of Data for Large Shared Data Banks](https://research.ibm.com/publications/a-relational-model-of-data-for-large-shared-data-banks), *Communications of the ACM*, Vol. 13, No. 6, pp. 377–387。関係モデルの提案とデータ独立性の理論。論文本文の[大学公開PDF](https://course.ccs.neu.edu/cs3200sp18s3/ssl/readings/codd.pdf#page=2)も参照。
5. IBM、[The relational database](https://www.ibm.com/history/relational-database)。関係モデルからSQLなどの問い合わせ言語が発展した経緯。
