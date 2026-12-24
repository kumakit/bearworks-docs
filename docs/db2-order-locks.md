# 残り1個に、2件の注文が来たら？

[前回のSystem RとDb2の記事](system-r-db2.md)では、商品・注文明細・在庫の表をSQLで結び、注文内容と現在庫を照会しました。今度は、商品P01の残りが1個になったところに、端末から注文Aと注文Bが届いたとします。どちらも1個を希望しています。2人の画面に「在庫あり」と表示されていたとして、どちらの注文を成立させるのでしょうか。

## 1. 「残り1個」と読めても、まだ引き当ては済んでいない

AとBが続けて照会し、両方が在庫1個という同じ値を受け取ったとします。その値だけを根拠に、それぞれのプログラムが注文を登録して在庫欄に0を書けば、2件の注文が成立したのに在庫欄は0のままです。残った数字だけを見ても、同じ商品を2件に割り当てたことは分かりません。

そこで、注文を確定する処理では、**在庫の確認、在庫の減算、注文明細の登録**を一つのトランザクションとして扱います。その中で、在庫を確認する前に対象行の**排他ロック**を取得し、処理を確定するまで保持します。1970年代のSystem Rの設計論文でも、複数の利用者が同じデータを扱うためのロックが論じられていました。[1][2]

## 2. 注文AとBを、同じ時間軸で追う

ここでは、Db2で商品P01の在庫行をロックする構成を考えます。AもBも引き当て処理に入るときに同じ行の排他ロックを要求し、Aが先に取得したとします。図は、Bがタイムアウトせずに待てた場合の流れです。[2][3]

<figure class="system-diagram">
  <div class="system-diagram__row">
    <strong>開始時点の在庫は1個</strong>
  </div>
  <div class="system-diagram__column"><strong>注文A</strong></div>
  <div class="system-diagram__column"><strong>注文B</strong></div>
  <div class="system-diagram__row"><strong>① 引き当てを開始</strong></div>
  <div class="system-diagram__column">ロックを取得<br>在庫1個を確認</div>
  <div class="system-diagram__column">ロックを要求<br>待機</div>
  <div class="system-diagram__row"><strong>② Aが更新</strong></div>
  <div class="system-diagram__column">在庫を0個に<br>注文Aを登録</div>
  <div class="system-diagram__column">引き続き待つ</div>
  <div class="system-diagram__row"><strong>③ Aがコミット</strong></div>
  <div class="system-diagram__column">両方を確定<br>ロックを解放</div>
  <div class="system-diagram__column">ロックを取得<br>在庫0個を確認</div>
  <div class="system-diagram__row"><strong>④ 受付結果を返す</strong></div>
  <div class="system-diagram__column">注文成立</div>
  <div class="system-diagram__column">在庫不足<br>登録せず終了</div>
  <figcaption>図1　左右が同じ時点の動き。上から下へ進む。Aが変更を確定してから、Bは在庫を確認する。[2][3][4]</figcaption>
</figure>

**ロック**は、Aの処理中にBが引き当ての判断へ進むことを防ぎます。**コミット**は、Aの注文明細と在庫0個を一緒に確定させ、この例で保持していた在庫行のロックを解放します。Bは画面に表示されていた「残り1個」を使い回さず、ロックを取得した後で在庫行を読みます。そこで0個と分かるため、注文を登録せずに処理を終えてロックを解放します。[2][3][4]

## 3. Aが途中で失敗したら、在庫はどうなるか

Aが在庫を0個に書き換えたあと、注文明細の登録に失敗したとします。まだコミットしていなければ、**ロールバック**でそのトランザクションの変更を取り消します。Aが取っていた在庫行のロックが解放されると、待っていたBは在庫1個を確認でき、その1個を引き当てられます。[4]

[CICS](cics-terminal-orders.md)上の業務プログラムでは、CICSとDb2の確定を**同期点（シンクポイント）**でそろえます。注文成立の応答は、注文と在庫の変更が確定してから返す設計にします。この流れで次に気になるのは、明示的に取り消す前にシステムそのものが止まったときです。再起動後にどの更新を残し、どの更新を取り消すかを判断するために、データベースは更新の記録を残します。次回の「[在庫を減らした途中で止まったら？](aries-recovery.md)」では、そのログを使って在庫と注文をどう復旧するかを取り上げます。[4][5]

## 参考資料

1. M. M. Astrahanほか（1976年）、[System R: Relational Approach to Database Management](https://dsf.berkeley.edu/cs286/papers/systemr-tods1976.pdf)。System Rの同時実行制御、ロックと復旧。
2. IBM、[Locks acquired for SQL statements](https://www.ibm.com/docs/en/db2-for-zos/13.0.0?topic=types-locks-acquired-sql-statements)。Db2の排他ロックと、検索時に取得したロックを保持する方法。
3. IBM、[Lock contention, suspension, deadlock, and timeout](https://www.ibm.com/docs/en/db2-for-zos/13.0.0?topic=locks-lock-contention-suspension-deadlock-timeout)。競合した処理が待機し、再開する条件。
4. IBM、[Locking, commit, and rollback](https://www.ibm.com/docs/en/db2-for-zos/13.0.0?topic=recovery-locking-commit-rollback)。ロック、変更の確定と取り消し。
5. IBM、[Commit processing](https://www.ibm.com/docs/en/cics-ts/6.x?topic=applications-commit-processing)。CICSとDb2で確定のタイミングをそろえる同期点。
