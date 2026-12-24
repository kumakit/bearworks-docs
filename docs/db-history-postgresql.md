# PostgreSQLはなぜ拡張できるDBになったのか？ ── POSTGRESからOSSへ

前回：[OracleとSQL Server](db-history-oracle-sql-server.md) / 次回：[MySQL](db-history-mysql.md)

OracleやSQL Serverのような商用RDBMSが企業の業務を支える一方で、大学の研究から生まれた別の系譜がありました。それがPostgreSQLです。

PostgreSQLというと、まず「無償で使えるSQLデータベース」という印象があるかもしれません。しかし、当初の研究課題をたどると、より興味深い特徴が見えてきます。**リレーショナルモデルを捨てずに、データベースが扱える対象そのものを増やそうとしたこと**です。

## 1. 1980年代、従来のRDBMSでは扱いにくいデータがあった

リレーショナルデータベースは、受注、顧客、在庫など、企業で扱う業務データの管理に大きな力を発揮しました。数値や日付、文字列を表として整理し、必要な情報を検索・結合できます。

一方、地図の道路や建物の形状、CADの複雑な図形のようなデータはどうでしょうか。例えば道路を多数の座標に分割して表に登録することは可能ですが、二つの道路が交差しているかを調べるには、単純な数値の大小比較だけでは足りません。

1985年、カリフォルニア大学バークレー校のMichael StonebrakerとLawrence Roweは、技術報告『The Design of POSTGRES』でこのような問題を取り上げました。従来開発していたINGRESに大規模な機能を追加することが困難になっていたため、新しいシステムを設計し直すことにしたのです。[1]

その設計には、ユーザーが独自のデータ型、演算子、データへのアクセス方法を追加できるようにすること、複雑なデータを扱いやすくすること、そしてリレーショナルモデル自体の変更はできるだけ抑えることが含まれていました。[1]

<figure class="system-diagram">
  <div class="system-diagram__column">
    <strong>従来型の考え方</strong><br>
    DBに数値・文字列を保存<br>
    ↓<br>
    アプリで図形を復元・計算<br>
    ↓<br>
    結果を表示
  </div>
  <div class="system-diagram__column">
    <strong>POSTGRESの目標</strong><br>
    DBに図形の型を追加<br>
    ↓<br>
    比較・計算・検索方法も追加<br>
    ↓<br>
    DBの検索機構で処理
  </div>
  <figcaption>図1：複雑な情報を扱うための二つの設計アプローチ（概念図）。すべての従来型DBが左の方式だけだったという意味ではありません。</figcaption>
</figure>

## 2. POSTGRESからPostgreSQLへ

1986年に始まったPOSTGRESの実装は、1989年6月には外部の一部ユーザーが利用できる段階に進みました。[2]

ただし、最初からSQLを使っていたわけではありません。INGRESで使われたQUELを受け継いだPostQUELという問い合わせ言語を採用していました。[1][2] 現在の名前からは意外かもしれません。

| 年 | できごと |
| --- | --- |
| 1985年 | POSTGRESの設計報告が公表される |
| 1986年 | バークレー校で実装開始 |
| 1989年 | POSTGRES Version 1が外部ユーザーに公開される |
| 1994年 | Andrew YuとJolly ChenがSQLを実装 |
| 1995年 | Postgres95として公開される |
| 1996年 | PostgreSQLという名称が選ばれる |

出典：[1][2]

大学の研究プロジェクトはVersion 4.2で終了しましたが、コードを使った開発は続きました。Postgres95ではPostQUELからSQLへの移行が行われ、1996年には研究プロジェクトの名前とSQLを組み合わせたPostgreSQLという名称になりました。[2]

この変化によって、独自の問い合わせ言語を覚える必要のあった研究DBが、SQLを使いながら拡張できるDBへと引き継がれていきました。

## 3. 「拡張できる」とは、DBのどの部分を変えられることか

テーブルを自由に増やせることと、DBの仕組みそのものを拡張できることは違います。

PostgreSQLはシステムカタログという内部の管理情報に、テーブルだけでなくデータ型、関数、データへのアクセス方法などの定義を持ちます。DB本体はその情報を利用して動きます。したがって、必要な定義や処理を追加することで、本体のソースコードを毎回変更することなく扱える機能を増やせます。[3]

例えば、受注管理システムを考えてみましょう。

- データ型：配送方法や受注状態を表す型を定義します。
- 関数：注文重量から送料を計算する処理を定義します。
- 演算子：独自のデータ型に対する比較方法などを定義します。
- インデックス：新しい型に適した検索のための仕組みを追加します。

送料計算なら、関数をSQLから呼び出すことで、複数のアプリから同じ処理を利用できます。図形の位置関係を扱うような高度なケースでは、データ型と関数だけでなく検索を効率化する仕組みも重要になります。

もちろん、必ず独自の型や処理を作るべきというわけではありません。単純な業務なら標準のデータ型とSQLで十分であり、DB独自の機能を使うほど、別のDBへの移行やアップグレードの際に検討すべき点は増えます。

## 4. 拡張性と同時に、取引の安全性も大切にする

既存のRDBMSに求められてきたトランザクションの整合性は、PostgreSQLでも重要です。そのための仕組みの一つがMVCC（多版型同時実行制御）です。[4]

例えば、担当者Aが受注金額を10,000円から12,000円に変更している途中に、担当者Bが受注一覧を表示するとします。通常の検索では、Aの変更が確定する前にBが未確定の12,000円を読んでしまうことはありません。

<figure class="system-diagram">
  <div class="system-diagram__column">
    <strong>担当者A：更新中</strong><br>
    受注金額：12,000円<br>
    未コミットの新しい版
  </div>
  <div class="system-diagram__column">
    <strong>担当者B：検索</strong><br>
    受注金額：10,000円<br>
    参照できる確定済みの版
  </div>
  <figcaption>図2：MVCCでは同じ行の複数の版を使い、検索時に参照可能な版を判断します。更新が確定する前に検索が始まる場合を示しています。</figcaption>
</figure>

MVCCによって、通常の参照と更新は互いを待つ必要が少なくなります。[4] ただし、MVCCはPostgreSQLが発明した方式ではありません。また、同一行の更新同士や明示的なロックなど、競合が起きる場面は残ります。実際にどの版が見えるかはトランザクション分離レベルなどにも依存します。

## 5. オープンソースになったことで広がったもの

PostgreSQLは、BSDやMITに近い許諾範囲の広いPostgreSQL Licenseで提供されています。ライセンスの条件を守れば、商用システムにも利用し、変更や再配布もできます。[5]

特定企業が有償製品としてのみ提供する形ではなく、世界の開発者や企業が関わるオープンソースのDBとして進化してきました。一方で、DB本体が無償であることと、クラウドでの稼働、保守、障害対応などが無償であることは別の話です。商用サービスとオープンソースは矛盾しません。

PostgreSQLの歴史から見えてくるのは、DBを単なる決まった機能の集まりではなく、用途に合わせて成長させる基盤として捉えるという設計思想です。関数やデータ型を後から追加する仕組みは、製品の開発者がすべての利用場面を事前に予測しなくてもよいという強みにつながります。

次回は、同じくオープンソースながら、Webアプリケーションの普及と深く結びついたMySQLを取り上げます。

[データベース技術史の目次へ戻る](db-history-series.md)

## 参考資料

1. Michael Stonebraker, Lawrence A. Rowe (1985), [The Design of POSTGRES](https://dsf.berkeley.edu/papers/ERL-M85-95.pdf#page=1), UC Berkeley Technical Report UCB/ERL M85/95. 特に第1・2節。
2. PostgreSQL公式ドキュメント, [A Brief History of PostgreSQL](https://www.postgresql.org/docs/current/history.html)
3. PostgreSQL公式ドキュメント, [How Extensibility Works](https://www.postgresql.org/docs/18/extend-how.html)
4. PostgreSQL公式ドキュメント, [Introduction — Concurrency Control](https://www.postgresql.org/docs/16/mvcc-intro.html)
5. PostgreSQL公式サイト, [PostgreSQL License](https://www.postgresql.org/about/licence/)

次の記事：[MySQL](db-history-mysql.md)
