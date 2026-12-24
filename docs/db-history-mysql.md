# MySQLはなぜWebサービスを支えるDBになったのか？

[前回のPostgreSQLの記事](db-history-postgresql.md)では、研究を起点としたオープンソースDBの発展を見ました。

一方、1990年代にはインターネットの普及とともに、Webサイトが情報を表示するだけのものから、商品を注文したり、記事を投稿したりするサービスへと変わりました。ここで存在感を高めたDBがMySQLです。

背景には、アプリケーションの開発環境そのものの変化がありました。

## 1. MySQLは1995年に登場した

MySQLの最初のバージョンが公開されたのは1995年5月です。[1]

その開発は、既存のデータをSQLで操作するために、軽量なDBであるmSQLと自分たちのデータアクセス処理を組み合わせようとしたことから始まりました。開発者が必要とする性能や柔軟性を得られなかったため、新しいSQLインターフェースを開発し、mSQLを利用したプログラムを移行しやすいようにAPIも似た形にしたと、公式マニュアルに記されています。[2]

つまり、最初からWeb専用DBを目指したというより、実際のデータ処理から生まれたDBでした。その登場時期が、ちょうどWebの普及と重なったのです。

2000年にはGNU GPLが採用されました。[1] ライセンスの条件に従ってソフトウェアを利用し、ソースコードを調べ、改変できる仕組みは、多くの開発者にDBを試す機会を与えました。

## 2. LAMPという組み合わせがWeb開発を身近にした

MySQLを語るうえで欠かせないのが、LAMPと呼ばれるソフトウェアの構成です。[3]

| 構成 | 役割 |
| --- | --- |
| Linux | サーバーを動かすOS |
| Apache | ブラウザからの要求を受けるWebサーバー |
| MySQL | 商品、注文、ユーザーなどのデータを管理するDB |
| PHP・Perl・Pythonなど | データを使ってページを生成するプログラム |

例えば、ネットショップで商品一覧を表示する処理は、次のような流れになります。

<figure class="system-diagram">
  <div class="system-diagram__row"><strong>ブラウザ</strong><br>商品一覧を要求</div>
  <span class="system-diagram__arrow" aria-hidden="true">↕</span>
  <div class="system-diagram__row"><strong>Apache</strong><br>HTTPの要求・応答</div>
  <span class="system-diagram__arrow" aria-hidden="true">↕</span>
  <div class="system-diagram__row"><strong>PHPなどのアプリケーション</strong><br>検索条件を組み立て、HTMLを生成</div>
  <span class="system-diagram__arrow" aria-hidden="true">↕</span>
  <div class="system-diagram__row"><strong>MySQL</strong><br>SQLで商品データを検索</div>
  <div class="system-diagram__row">Linux上でサーバー側の各ソフトウェアを実行</div>
  <figcaption>図1　LAMP構成を使って動的なWebページを生成するイメージ。実際にはApacheとアプリケーションの連携方法やサーバーの台数は構成によって異なる。</figcaption>
</figure>

これらのソフトウェアを組み合わせると、大規模な専用機を購入しなくても、身近な環境でDBを持つWebサービスを作り始められます。開発・運用の費用がなくなるわけではありませんが、最初の導入のハードルが下がります。

性能だけでなく、情報を探しやすく、既存技術と組み合わせやすいことも重要でした。

## 3. 同じMySQLでもデータを保存する仕組みが違う

MySQLの特徴の一つに、ストレージエンジンを切り替えられる設計があります。ストレージエンジンとは、SQLを受け取ったDBサーバーの内部で、テーブルの読み書きやデータの保存、ロックなどを担う仕組みです。

かつて広く使われたMyISAMと、現在の一般的な選択肢であるInnoDBを比べてみます。[4]

| | MyISAM | InnoDB |
| --- | --- | --- |
| トランザクション | 非対応 | 対応 |
| 主なロックの単位 | テーブル | 行 |
| 外部キー制約 | 非対応 | 対応 |
| 適した用途の例 | 読み取り中心の処理 | 注文・在庫更新などを含む一般的な処理 |

MyISAMは読み取りの多い用途でも使われました。ただし、テーブル単位のロックは、多数の利用者が同時に書き込む場面では制約になります。InnoDBは行単位のロックや、複数のデータの版を管理するMVCCなどによって、読み書きが混在する処理にも対応します。

これは「MyISAMは高速でInnoDBは低速」という単純な比較ではありません。検索条件、更新の割合、インデックス、同時アクセス数などによって、処理性能は変わります。

## 4. 商品を見るだけのサービスから、注文を受け付けるサービスへ

ネットショップで商品を検索するだけなら、主な処理はSELECTです。しかし、実際に商品を注文すると、注文レコードの登録と在庫数の更新が関係します。

どちらか一方だけが成功してしまうと、注文があるのに在庫が減っていない、といった矛盾につながります。

<figure class="system-diagram">
  <div class="system-diagram__column"><strong>商品を見る</strong><br>読み取り中心</div>
  <div class="system-diagram__column"><strong>注文を確定する</strong><br>複数の更新を一体化</div>
  <div class="system-diagram__column">SELECT<br>商品・在庫を表示</div>
  <div class="system-diagram__column">トランザクション開始<br>注文登録＋在庫更新</div>
  <span aria-hidden="true">↓</span>
  <span aria-hidden="true">↓</span>
  <div class="system-diagram__column">商品ページを表示</div>
  <div class="system-diagram__column">両方成功 → COMMIT<br>失敗 → ROLLBACK</div>
  <figcaption>図2　同じWebサービスでも、閲覧と注文確定では求められるデータ管理が異なる。注文処理の図はDB内部だけで完結する取引の概念図。</figcaption>
</figure>

注文と在庫がともにInnoDBのテーブルであり、アプリケーションが明示的に一つのトランザクションとして処理すれば、更新をまとめて確定したり、途中の失敗に対して取り消したりできます。ただし、売り越しを防ぐための在庫確認やロック、障害時の二重注文を防ぐ仕組みなどは適切な設計が必要です。DBのトランザクションだけで、外部の決済サービスまで一括して取り消せるわけでもありません。

MySQL 5.5では新しく作成するテーブルの標準ストレージエンジンがMyISAMからInnoDBへ変更されました。[5] これはトランザクションがこの時初めて使えるようになったという意味ではなく、以前から利用できた機能が標準の選択になったということです。既存のMyISAMテーブルがアップグレードだけで自動変換されるわけでもありません。

## 5. オープンソースDBと商用DBの境界

MySQL ABは2008年にSun Microsystemsに買収され、そのSunをOracleが2010年に買収しました。[1] 商用DBの代表的な製品を持つOracleが、オープンソースで広がったMySQLも扱うことになったのは興味深い点です。

オープンソースと商用ビジネスは必ずしも対立するものではありません。自分で導入できるDBを提供しながら、企業向けのサポートや商用ライセンスを提供するという形も存在します。また、DBがオープンソースだからといって、自動的にバックアップや障害対応、セキュリティ管理が不要になるわけではありません。

次回の「[クラウドデータベース](db-history-cloud-database.md)」では、さらにDBの設置や運用の部分までサービスとして提供されるようになった過程を見ていきます。

[データベース技術史の目次へ戻る](db-history-series.md)

## 参考資料

1. Oracle MySQL Blog、[MySQL enters a new decade!](https://blogs.oracle.com/mysql/mysql-enters-a-new-decade) — 1995年の初版、GPL採用、企業買収などの開発史。
2. MySQL Reference Manual、[History of MySQL](https://dev.mysql.com/doc/refman/26.7/en/history.html) — 開発の起点となったmSQLとの関係。
3. IBM、[LAMPスタックとは](https://www.ibm.com/jp-ja/think/topics/lamp-stack) — Web開発における各ソフトウェアの役割。
4. MySQL 8.4 Reference Manual、[Alternative Storage Engines](https://dev.mysql.com/doc/refman/8.4/en/storage-engines.html) — ストレージエンジンの構造、機能の違い。
5. MySQL Worklog、[WL#5349: Change default storage engine to InnoDB](https://dev.mysql.com/worklog/task/?id=5349) — MySQL 5.5における既定エンジン変更の設計記録。
