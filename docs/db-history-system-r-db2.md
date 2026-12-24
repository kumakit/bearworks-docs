# 研究所のSQLが製品になるまで ── System RからDb2へ

[前回の記事](db-history-relational-model.md)では、1970年にエドガー・F・コッドが提案した関係モデルについて見ました。

データを表で扱い、保管方法を知らなくても必要な情報を取り出せるという発想は、データベースの歴史を変えました。

しかし、理論が優れていることと、毎日多数の取引を処理する企業で使えることは別です。IBMの研究者は、その間にある課題をどのように乗り越えたのでしょうか。

## 1. 関係モデルを実際に動かす

例えば、ある会社で商品P01の売上を毎日確認したいとします。

データの格納場所や検索する順番をプログラム側で詳細に指定する場合、データベースの構成が変わるたびに業務プログラムまで修正が必要になるかもしれません。

関係モデルでは、利用者はどのデータが必要であるかを指定し、実際の検索処理をデータベース側に任せようとします。

しかし、この発想を実用化するにはデータを効率よく検索できるだけでなく、更新処理を安全に行い、障害時に復旧できなければなりません。

IBMの研究チームは1973年に、関係モデルの実用性を調べる**System R**プロジェクトに取り組み始めました。[1]

<figure class="system-diagram">
  <div class="system-diagram__row"><strong>関係モデルの理論</strong><br>データの論理的な構造を操作する</div>
  <span class="system-diagram__arrow" aria-hidden="true">↓</span>
  <div class="system-diagram__row"><strong>System Rでの技術検証</strong></div>
  <div class="system-diagram__column">問い合わせを受け付け<br>効率のよい検索方法を選ぶ</div>
  <div class="system-diagram__column">データの整合性を維持し<br>障害に備える</div>
  <span aria-hidden="true">↓</span>
  <span aria-hidden="true">↓</span>
  <div class="system-diagram__row"><strong>企業で利用できるデータベース製品への道</strong></div>
  <figcaption>図1　関係モデルの実用化には、検索の実行方法とデータを安全に扱う仕組みの両方が必要だった。</figcaption>
</figure>

1976年のSystem Rの設計論文には、格納構造と利用者の操作を切り離すための構想に加え、権限管理、データ整合性の維持、ログと復旧などが記されています。[2]

注目したいのは、著者たちがこの時点で、System Rを製品ではなく、データベースの仕組みを研究するためのシステムとして位置づけていたことです。研究成果がその後の製品開発につながるのであって、最初からDB2という製品を完成させる計画だったわけではありません。

## 2. 「ほしい情報」を伝える言語が生まれた

関係モデルを利用者が操作するためには、データを選んだり組み合わせたりするための言語も必要でした。

1974年、IBMのドナルド・チェンバリンとレイモンド・ボイスは、**SEQUEL（Structured English Query Language）**という問い合わせ言語について論文を発表しました。[3]

難しい数理記号を直接使わなくても、表に対する操作を英語に近い形で記述できるようにしたものです。その後、SEQUELはSQLとなります。[4]

例えば現在のSQLなら、注文の表から商品P01の注文数を集計するとき、次のように書けます。

```sql
SELECT SUM(quantity)
FROM orders
WHERE product_id = 'P01';
```

このコードは現代のSQLを使った説明例であり、1974年の論文に掲載された文を再現したものではありません。

ここで重要なのは、利用者が「何の情報を集計するか」を記述していて、「ディスクをどの順番で読んで集計するか」までは記述していないということです。

そのような問い合わせを効率よく実行する方法は、IBMの研究でも重要な課題でした。興味のある方は、メインフレーム技術史の[System RとDb2のデータ処理](system-r-db2.md)で取り上げた問い合わせ最適化も参照してください。

## 3. 研究成果を発表したIBMと、先に製品を販売した企業

IBMは関係モデルとSQLの発展に大きな役割を果たしました。しかし、最初に研究した企業が、必ずしも最初に製品を販売したわけではありません。

1979年、後のOracleとなるRelational Software社はSQLを実装した商用製品を市場に送り出しました。[4]

それから4年後の1983年、IBMはメインフレームのOSであるMVS向けに**DB2**を出荷します。[1]

<figure class="system-diagram">
  <div class="system-diagram__row"><strong>1970年　コッドが関係モデルを提案</strong></div>
  <span class="system-diagram__arrow" aria-hidden="true">↓</span>
  <div class="system-diagram__row">1973年　System Rの研究<br>1974年　SEQUELの論文<br>1976年　System Rの設計論文</div>
  <span aria-hidden="true">↓</span>
  <span aria-hidden="true">↓</span>
  <div class="system-diagram__column"><strong>1979年</strong><br>Relational Software社の商用SQL製品</div>
  <div class="system-diagram__column"><strong>1983年</strong><br>IBMのDB2がMVS向けに出荷</div>
  <figcaption>図2　関係モデルと問い合わせ言語の研究から、異なる企業による製品化へ。矢印は技術の広がりを表し、同じソフトウェアを流用したという意味ではない。</figcaption>
</figure>

なぜこのような時間差が生まれたのか。発売順だけで判断することはできませんが、研究で仕組みの有効性を実証することと、企業の既存環境で運用できるよう製品として整えることが別の仕事だと考えると、両者の違いが理解しやすくなります。

また、SQLが一社固有の技術にとどまらず、複数の関係データベース製品で利用される標準的な言語へ発展したことにも意味があります。

## 4. 現在のDb2はメインフレーム専用なのか？

現在のIBMでは、Db2は複数のコンピュータ環境に対応する製品群になっています。[5]

| 製品・呼び方 | 主な稼働環境 |
| --- | --- |
| Db2 for z/OS | IBM Zメインフレームのz/OS |
| Db2 for Linux, UNIX and Windows（LUW） | Linux・UNIX・Windows |
| Db2 for i | IBM i |

共通するのはSQLで関係データベースを操作できることです。ただし、各製品のSQLの細かな仕様、管理方法、OSとの連携機能が同一というわけではありません。

中でもDb2 for z/OSは、メインフレーム上で企業の基幹業務を支えるデータベースです。例えば、これまでの連載で見たCICSのような業務処理の仕組みと組み合わせ、注文や決済に関するデータの更新を管理する環境として利用できます。

## 5. データに蓄積された業務知識を守る

長く利用されるデータベースには、データだけが蓄積されているのではありません。企業独自の業務ルール、SQL、運用手順、監査や復旧の知識も積み重なっていきます。

そのため、企業がデータベースの刷新を検討する場合には、処理速度や製品価格だけを比べるのではなく、次のような観点も必要になります。

- 既存のSQLやアプリケーションをどれだけ維持できるか。
- 障害復旧やバックアップ、可用性の要件を満たせるか。
- 管理する担当者が持つ知識をどれだけ生かせるか。

**研究所で生まれた技術が、企業の業務を支える資産へ変わった**。これがSystem RからDb2へとつながる歴史の面白さだと思います。

次回の「[OracleとSQL Server](db-history-oracle-sql-server.md)」では、IBMとは異なる企業が、どのようにSQLを軸としてデータベース市場で事業を広げたのかを見ていきます。

[データベース技術史の目次へ戻る](db-history-series.md)

## 参考資料

1. IBM、[The relational database](https://www.ibm.com/history/relational-database)。System Rの研究開始、技術開発、1983年のMVS向けDB2出荷に関する企業史。
2. M. M. Astrahanほか（1976年）、[System R: Relational approach to database management](https://research.ibm.com/publications/system-r-relational-approach-to-database-management)。研究用システムとしての設計とデータ保護・復旧機能。
3. Donald D. Chamberlin, Raymond F. Boyce（1974年）、[SEQUEL: A structured English query language](https://research.ibm.com/publications/sequel-a-struciured-english-query-language)。表を対象とする問い合わせ言語の論文。
4. Oracle、[History of SQL](https://docs.oracle.com/en/database/oracle/oracle-database/21/sqlrf/History-of-SQL.html)。SEQUELからSQLへの発展、1979年の商用SQL実装に関する製品史。
5. IBM、[What is Db2 for z/OS?](https://www.ibm.com/docs/en/db2-for-zos/13.0.0?topic=getting-started-db2-zos)。Db2製品群の対応環境と、企業の基幹データを管理するDb2 for z/OSの役割。
