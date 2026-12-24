# クラウド時代、DBの運用はどう変わったのか？ ── マネージドDBと分散SQL

[前回の記事](db-history-mysql.md)では、MySQLが広く使われ、Webアプリケーションがリレーショナルデータベース（RDB）を活用する時代を見ました。

今度は、商品P01を1個注文するWebサイトを運営すると考えます。データベースそのものを作るのはもちろん、サーバの故障やバックアップにも備える必要があります。

クラウドの登場によって、この仕事はどのように変わったのでしょうか。

## 1. 2009年、DBをサービスとして使う時代へ

これまで企業が自らデータベースを運用する場合、サーバを用意し、OSとデータベースを導入し、障害時の復旧手順を構築する必要がありました。クラウド上の仮想マシンでDBを動かす場合でも、これらの管理の一部は利用者に残ります。

2009年10月、AWSは**Amazon RDS（Relational Database Service）**を発表しました。最初はMySQL 5.1を提供し、利用者はAPIなどを通じてDB環境を作成し、自動バックアップやスナップショットを利用できました。[1]

このように、DBを動かす基盤の管理をサービス提供者に委ねられる方式を、**マネージドデータベース（Managed Database）**と呼びます。

<figure class="system-diagram">
  <div class="system-diagram__column"><strong>自分でDBを運用</strong></div>
  <div class="system-diagram__column"><strong>マネージドDBを利用</strong></div>
  <div class="system-diagram__column">利用者<br>業務データ・SQL・アプリ</div>
  <div class="system-diagram__column">利用者<br>業務データ・SQL・アプリ</div>
  <span aria-hidden="true">↓</span>
  <span aria-hidden="true">↓</span>
  <div class="system-diagram__column">利用者<br>DB・OSの保守、バックアップ、障害対応</div>
  <div class="system-diagram__column">提供事業者<br>DB・OSの保守などをサービスとして提供</div>
  <figcaption>図1　マネージドDBで変わる運用の分担。実際の管理範囲や設定項目は、製品と契約によって異なる。[1][2]</figcaption>
</figure>

管理を委ねられるといっても、バックアップの保存期間、アクセス権限、データの設計やSQLの性能改善などは、利用者も考えなければなりません。バックアップが作られていることだけで安心せず、必要な時点に復旧できるかも確認することが重要です。[2]

## 2. サーバが停止しても注文を続けられるか？

一台のDBサーバに障害が発生した場合を考えます。

ファイルやバックアップからDBを復旧させるだけでは、復旧まで注文を停止する必要があるかもしれません。一方、Amazon RDSでは、対応するエンジンと構成を選ぶことで、異なるアベイラビリティゾーン（障害を分離することを考慮した拠点）に待機系を設け、障害時に接続先を切り替える仕組みを利用できます。[2]

これは**フェイルオーバー（障害時の切り替え）**と呼ばれます。

重要なのは、常に通信が成功するという意味ではないことです。切り替え中にエラーが発生したり、アプリケーションからは注文が確定したかどうか分からなかったりする場面も想定します。

前の連載で登場した[再送と二重登録を防ぐ技術](order-retry-idempotency.md)は、クラウド上でも引き続き重要です。

## 3. 分散SQLは、別の問題を解決する

RDSのようなサービスによって、DBの管理が効率化されました。しかし、さらにデータが増え、一つのデータベースの書き込み処理能力だけでは対応しにくくなったらどうするのでしょうか。

データを複数のサーバに分けて保存する**分割（シャーディング）**と、障害に備えて同じデータの複製を持つ**レプリケーション**は、異なる目的の技術です。

2012年、Googleは社内で開発した分散データベース**Spanner**について論文を発表しました。データを複数の領域に分けて複製しながら、離れた拠点にまたがるトランザクションでも整合性を保つという設計でした。[3]

<figure class="system-diagram">
  <div class="system-diagram__row"><strong>一つのDBトランザクション</strong><br>注文1001を登録、P01の在庫を減らす</div>
  <span class="system-diagram__arrow" aria-hidden="true">↓</span>
  <div class="system-diagram__row"><strong>分散DBの調整</strong><br>両方の更新に対する確定を調整</div>
  <span aria-hidden="true">↓</span>
  <span aria-hidden="true">↓</span>
  <div class="system-diagram__column"><strong>データ領域A</strong><br>注文（複製あり）</div>
  <div class="system-diagram__column"><strong>データ領域B</strong><br>在庫（複製あり）</div>
  <figcaption>図2　注文と在庫が別々の領域にある分散DBの概念図。実際の領域分割はキーの設計や設定によって変わる。[3][4]</figcaption>
</figure>

書き込みの確定に複数の複製が関わるため、コピーを並べるだけではなく、それらの間で更新順序を調整する必要があります。

Spannerは、同じデータ領域の複製間で合意するPaxosと、複数領域にまたがる確定を調整する[二相コミット](distributed-two-phase-commit.md)などを用いています。[3][4]

また、TrueTimeという時刻情報の仕組みによって、時刻の不確実性を考慮しています。外部整合性を提供する場合は、あるトランザクションが終了してから次のトランザクションが始まったなら、その現実の時間順序に矛盾しないように処理結果を確定させます。[3][4]

2017年にはCloud Spannerが一般提供され、この設計に基づくDBをクラウドのサービスとして使えるようになりました。[5]

## 4. 運用の方式と、DBの内部構造は別

| 観点 | マネージドDB | 分散SQL |
| --- | --- | --- |
| 主な問い | DB基盤を誰が保守するか | 複数のサーバでデータや処理をどう分担するか |
| 主な利点 | 基盤の運用を委ねられる | データを分割し、処理資源を増やしやすくする |
| 残る課題 | データの管理、復旧計画、権限 | 分散した更新の調整、通信遅延、分割方法 |

この二つは対立する方式ではなく、別々の観点です。マネージドサービスの中で従来型のRDBを使うことも、分散SQLのDBをサービスとして使うこともできます。

データを分けて処理を分散する場合にも、同じ在庫に注文が集中すれば競合は起こります。分散SQLだからといって、以前の連載で取り上げたトランザクション設計や[非同期連携](eventual-consistency.md)の問題がすべて解消するわけではありません。

ここまで、オンライン注文のような、一件ずつの更新を確実に処理するDBを中心に見てきました。しかし、企業にはもう一つ、「過去数年分の注文をまとめて集計する」という種類の仕事があります。

次回の「[BigQueryとクラウドのデータ分析](db-history-bigquery.md)」では、大量のデータを分析するDBがどのように進化してきたのかを見ていきます。

[データベース技術史の目次へ戻る](db-history-series.md)

## 参考資料

1. AWS（2009年）、[Introducing Amazon RDS – The Amazon Relational Database Service](https://aws.amazon.com/blogs/aws/introducing-rds-the-amazon-relational-database-service/) — RDS発表、MySQL 5.1、バックアップ。
2. AWS、[What is Amazon RDS?](https://docs.aws.amazon.com/AmazonRDS/latest/UserGuide/Welcome.html) — 管理責任の分担、バックアップ、Multi-AZの障害対応。
3. James C. Corbettほか（2012年）、[Spanner: Google’s Globally-Distributed Database](https://www.usenix.org/conference/osdi12/technical-sessions/presentation/corbett) — Spannerの分散トランザクション、TrueTime、複製の設計。
4. Google Cloud、[Life of Spanner Reads & Writes](https://docs.cloud.google.com/spanner/docs/whitepapers/life-of-reads-and-writes) — データ領域、Paxos、複数領域の二相コミット。
5. Google Cloud（2017年）、[Cloud Spanner is now production-ready](https://cloud.google.com/blog/products/gcp/cloud-spanner-is-now-production-ready-let-the-migrations-begin/) — Cloud Spannerの一般提供。
