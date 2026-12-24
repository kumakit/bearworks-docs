# 在庫を減らした途中で止まったら？

[前回の記事](db2-order-locks.md)では、残り1個の商品に二つの注文が届き、先にロックを取った注文Aが在庫を確保しました。今度は、Aが商品P01の在庫を1個から0個に減らし、注文明細も登録したところで、**コミットの前にデータベースが停止した**とします。再起動したとき、注文Aと在庫はどうなるのでしょうか。

## 1. データを書き出す前に、変更の記録を残す

注文Aでは、在庫を減らす更新と、注文明細を追加する更新を、一つのトランザクションで行います。更新したページは、メモリ上で変更されたあと、異なるタイミングでディスクへ書き出されることがあります。ここでは、障害時に在庫ページだけが書き出され、注文明細のページは書き出されていなかったとします。ディスク上には「在庫0個、注文Aの明細なし」という、処理途中の状態が残ります。[1]

**先行書き込みログ（WAL）**では、変更したデータページをディスクへ書き出す前に、その変更を復旧できるログを永続化します。コミットの成功を返す前には、コミットの記録までログを永続化します。これにより、データページの書き出しが途中でも、どの更新が行われ、どこまで確定したかをログから判断できます。[1][2]

## 2. ARIESは、再適用してから未確定の更新を取り消す

IBMのC. Mohanらが1992年に発表した**ARIES**は、WALを使うデータベースの復旧方式です。再起動時は**分析 → REDO（再適用）→ UNDO（取り消し）**の順に進みます。注文Aの二つの更新ログは永続化済みで、コミット記録は書かれる前に停止したものとします。図中のLSNは、ログ上の順序を示す番号の例です。[1]

<figure class="system-diagram">
  <div class="system-diagram__column"><strong>障害前のログ</strong></div>
  <div class="system-diagram__column"><strong>再起動後</strong></div>
  <div class="system-diagram__column">
    <strong>LSN 10</strong><br>
    Aが在庫を更新<br>
    1個 → 0個
  </div>
  <div class="system-diagram__column">
    <strong>① 分析</strong><br>
    Aは未確定
  </div>
  <span aria-hidden="true">↓</span>
  <span aria-hidden="true">↓</span>
  <div class="system-diagram__column">
    <strong>LSN 20</strong><br>
    Aの明細を追加
  </div>
  <div class="system-diagram__column">
    <strong>② REDO</strong><br>
    在庫は反映済<br>
    明細を再適用
  </div>
  <span aria-hidden="true">↓</span>
  <span aria-hidden="true">↓</span>
  <div class="system-diagram__column">
    <strong>障害で停止</strong><br>
    コミット前
  </div>
  <div class="system-diagram__column">
    <strong>③ UNDO</strong><br>
    Aの明細を削除<br>
    在庫を1個に
  </div>
  <div class="system-diagram__row">
    <strong>復旧後</strong><br>
    注文Aの明細なし ／ 在庫1個
  </div>
  <figcaption>図1　左列の更新ログが残った状態で停止し、再起動後に右列の手順を上から実行する。在庫ページだけが先にディスクへ書き出された例。[1]</figcaption>
</figure>

1. **分析**では、ログを確認し、停止時点で未確定だったトランザクションや、ディスクに反映されていない可能性があるページを調べます。この例では注文Aが未確定です。[1]
2. **REDO**では、ログに記録された更新を順に確認し、ページのLSNを使って反映済みかを判定します。在庫ページにはLSN 10の更新が反映済みなので、その更新は飛ばします。明細ページに欠けているLSN 20の更新は再適用します。ARIESは、未確定だったAの更新もここで再現し、取り消しを始める前に、停止までの更新の履歴を反映した状態を組み立てます。[1]
3. **UNDO**では、未確定のAの変更を逆順に取り消します。明細を削除して、在庫を1個に戻します。この取り消し自体も**補償ログ（CLR）**に記録するため、復旧中にまた停止しても、次の再起動で取り消しの進み具合を追えます。[1][3]

## 3. コミット直後に止まった場合は、注文を残す

同じ注文Aでも、**コミット記録が永続化されたあと**に停止した場合は、復旧結果が変わります。ディスクにまだ反映されていない更新はREDOで再適用し、確定したAの更新は残します。復旧後は「注文Aの明細あり、在庫0個」です。データページがいつ書き出されたかに関わらず、確定済みの注文と在庫の変更をそろえて復旧します。[1][2]

前回のロックは、実行中に複数の注文が同じ在庫を奪い合う場面を扱いました。今回のログは、停止を挟んでどの変更を残すかを判断するために使います。では、注文が確定した直後に停止し、利用者の画面には応答が届かなかったらどうでしょうか。次回の「[注文は成立したのに、応答が届かなかったら？](order-retry-idempotency.md)」では、同じ注文を送り直したときの二重登録を防ぐ仕組みを考えます。

## 参考資料

1. C. Mohanほか（1992年）、[ARIES: A Transaction Recovery Method Supporting Fine-Granularity Locking and Partial Rollbacks Using Write-Ahead Logging](https://www.cs.cmu.edu/~15849g/readings/mohan92.pdf)。ARIESの原論文。WAL、分析・REDO・UNDO、更新履歴の再現、補償ログ。
2. IBM、[Commit in DB2 LUW database](https://www.ibm.com/support/pages/commit-db2-luw-database)。コミット時にログを永続化する順序と、障害後の復旧。
3. IBM、[Typical unit of recovery log records](https://www.ibm.com/docs/en/db2-for-zos/13.0.0?topic=records-typical-unit-recovery-log)。Db2 for z/OSの更新ログ、確定、ロールバック時の補償記録。
