# OracleとSQL Serverは、企業のDBをどう広げたのか？

[前回の記事](db-history-system-r-db2.md)では、IBMのSystem RからDb2へと、リレーショナルデータベース（RDB）が企業の実際の業務で使われるようになった流れを見ました。

一方、企業のコンピュータ環境はメインフレームだけにとどまらず、さまざまなメーカーのコンピュータ、UNIXサーバー、そしてPCへと広がっていきました。

その中で、OracleとMicrosoft SQL Serverは、どうやって企業にデータベースを利用する機会を広げていったのでしょうか。

## 1. Oracle：SQLを使うデータベースを商用製品に

1977年、Larry Ellison、Bob Miner、Ed OatesはSoftware Development Laboratories（SDL）を設立しました。その後、社名はRelational Software, Inc.（RSI）となり、Oracleへとつながります。

1979年には、RSIがOracle V2を発売します。Oracle自身の公式技術文書では、SQLを採用した商用RDBMSとして最初の製品だったと説明しています。[1]

ポイントは、1977年の会社設立と1979年の製品発売は別の出来事であること、そしてSQLの理論・研究がIBMで進められたことと、商用製品として早く市場に登場したことも別であることです。

研究から生まれた技術が、異なる企業によって独自の製品として実現され始めたのです。

## 2. Oracleが広げた、ハードウェアの選択肢

Oracleにとって、もう一つの重要な転機は1983年のOracle Version 3です。C言語を使用して開発することで、異なる種類のコンピュータへの移植性を高めました。[1]

企業から見ると、これは次のような選択肢を意味します。

<figure class="system-diagram">
  <div class="system-diagram__row"><strong>共通する業務</strong><br>注文受付・在庫照会・会計処理</div>
  <span class="system-diagram__arrow" aria-hidden="true">↓</span>
  <div class="system-diagram__row"><strong>Oracle Database</strong><br>表とSQLを使ってデータを処理</div>
  <span aria-hidden="true">↓</span>
  <span aria-hidden="true">↓</span>
  <div class="system-diagram__column"><strong>コンピュータ環境A</strong><br>既存の大型機</div>
  <div class="system-diagram__column"><strong>コンピュータ環境B</strong><br>別メーカーのコンピュータ</div>
  <figcaption>図1　同じDB製品が複数の機種・OSへ移植されることで、企業はハードウェアの選択と業務データベースの選択を分けて考えやすくなる。対応環境やライセンス、移行条件の確認は必要。</figcaption>
</figure>

一つのメーカーのコンピュータを選ぶことが、そのメーカーのデータベースを選ぶことと必ずしも同義ではなくなります。

さらに、1985年のVersion 5ではクライアント／サーバー型の利用や分散データベースに対応し、1992年のOracle7ではPL/SQLによるストアドプロシージャやトリガーを導入しました。[1]

クライアント／サーバー方式では、利用者が操作する端末と、データを集中管理するサーバーの役割を分けられます。端末側にすべてのデータを置かなくても、複数の担当者が共通のDBを使って業務を行う構成が可能になります。

## 3. SQL Server：PCとWindowsの世界から広がった

Microsoft SQL Serverの出発点は、Windowsではありません。1989年に登場したSQL Server 1.0は、Microsoft、Sybase、Ashton-Tateが協力して開発したOS/2向けの製品でした。[2]

1993年にはWindows NT上で初めてSQL Serverが出荷され、1995年のSQL Server 6.0ではWindows NTを前提にした設計が進みます。[2][3]

この歴史は、PCの世界で広がったMicrosoft製品と、企業が共通のデータを管理するためのサーバー技術が結びついた流れとして見ることができます。

<figure class="system-diagram">
  <div class="system-diagram__column"><strong>営業部門のPC</strong><br>注文番号1001を登録</div>
  <div class="system-diagram__column"><strong>経理部門のPC</strong><br>注文番号1001を照会</div>
  <span aria-hidden="true">↓</span>
  <span aria-hidden="true">↑</span>
  <div class="system-diagram__row"><strong>SQL Server</strong><br>注文データと会計情報を管理</div>
  <span class="system-diagram__arrow" aria-hidden="true">↓</span>
  <div class="system-diagram__row"><strong>集計・分析・帳票</strong><br>業務データを経営にも利用</div>
  <figcaption>図2　企業のPCから共通のデータベースを利用する構成例。データの登録・参照・分析は、サーバーへの接続を通じて行う。</figcaption>
</figure>

SQL Serverが扱う範囲は、データの保存だけにはとどまりませんでした。SQL Server 2005では、データの取り込みや変換、分析、帳票作成などを支えるサービスが拡充されています。[2]

また、DBを管理するSQL Server Management Studioのような運用ツールも利用できます。[3]

データベースを選ぶことは、ハードウェアやDB本体の機能だけでなく、業務システムの開発、運用、分析まで含めた製品の組み合わせを選ぶことでもあるのです。

なお、SQL Serverは現在もWindows専用と考える必要はありません。SQL Server 2017以降ではLinuxにも対応しています。[4] 歴史的にWindowsとの結びつきが強かったことと、現在選べる実行環境の範囲は区別する必要があります。

## 4. 同じSQLを使えるなら、DBも自由に交換できる？

ここまでの三つのDBは、いずれもリレーショナルモデルとSQLを基礎としています。

例えば、今回の連載に登場する注文番号1001の情報を取得する場合、次のような基本的な問い合わせはOracle、SQL Server、Db2のいずれでも考えられます。

```sql
SELECT order_id, product_id, quantity
FROM orders
WHERE order_id = 1001;
```

同じ業務データを表として整理し、同じ考え方で問い合わせできるのは、共通の技術基盤のおかげです。しかし、DB製品を入れ替えたときに、業務プログラムが無変更で動くとは限りません。

| 機能 | 移行時に確認したいこと |
| --- | --- |
| 表とデータ型 | 文字列、日時、数値の扱いは一致するか |
| SQLの方言 | 関数や文法の違いで結果は変わらないか |
| DB内の処理 | OracleのPL/SQLとSQL ServerのT-SQLなど、製品固有のコードをどう置き換えるか |
| 運用・保守 | バックアップ、復旧、監視の方法や支援体制は適切か |

例えばMicrosoftは、OracleからSQL Serverへ移行するためのSQL Server Migration Assistant（SSMA）を提供しています。公式の移行ガイドでは、既存DBの評価、オブジェクトの変換、データ移行などを別々の工程として扱っています。[5]

SQLの共通化は製品の選択肢を広げましたが、すべての製品の内部動作と周辺機能が同じになるわけではありません。

## 5. 企業がDBを選ぶということ

IBM Db2、Oracle、SQL Serverを、企業のIT環境との関係から整理すると次のようになります。

| 製品 | 歴史的な展開の特徴 |
| --- | --- |
| IBM Db2 | IBMのRDB研究を背景に、メインフレームを含む企業システムで展開 |
| Oracle | SQLの商用化を早く進め、複数のコンピュータ環境へ展開 |
| SQL Server | PC・Windowsサーバーの発展、業務開発および分析ツールとともに展開 |

これは優劣の順位ではなく、各製品の発展を理解するための見方です。それぞれの製品が対応する環境や機能には重なりがあります。

企業のデータベース選定は、性能だけで決まるものではありません。既存資産、社員が持つ技術、保守体制、ライセンス条件、次のシステムへの移行可能性などが関係します。

では、特定のベンダーに依存せずにリレーショナルデータベースを開発し、利用する道はなかったのでしょうか。次回は、研究から発展し、オープンソースの世界へ広がった[PostgreSQL](db-history-postgresql.md)を取り上げます。

[データベース技術史の目次へ戻る](db-history-series.md)

## 参考資料

1. Oracle、[Introduction to Oracle Database — Brief History of Oracle Database](https://docs.oracle.com/en/database/oracle/oracle-database/21/cncpt/introduction-to-oracle-database.html)。1977年創業、1979年のOracle V2、Version 3の移植性、Version 5、Oracle7の機能。
2. Microsoft TechNet Academy（2008年）、[An Introduction to SQL Server 2008](https://download.microsoft.com/download/9/a/1/9a1bd19d-f612-4444-8c25-0fa3978dda2a/NOV08/Academy_Lecture1_081104.pdf#page=4)。OS/2向けSQL Server 1.0の共同開発、Windows NTへの展開、SQL Server 2005の分析系サービス。
3. Microsoft SQL Server Team（2018年）、[SQL Server 2019: Celebrating 25 years of SQL Server Database Engine and the path forward](https://www.microsoft.com/en-us/sql-server/blog/2018/09/26/sql-server-2019-celebrating-25-years-of-sql-server-database-engine-and-the-path-forward/)。Windows NT向け初の出荷年（1993年）および管理ツール。
4. Microsoft Learn、[What is SQL Server on Linux?](https://learn.microsoft.com/en-us/sql/linux/sql-server-linux-overview?view=sql-server-2017)。SQL Server 2017以降のLinux対応。
5. Microsoft Learn、[Oracle から SQL Server に: 移行ガイド](https://learn.microsoft.com/ja-jp/sql/sql-server/migrate/guides/oracle-to-sql-server?view=sql-server-ver17)。移行の評価、変換、データ転送と検証。
