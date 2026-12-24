# 注文と会計、片方だけ成功したら？ ── 分散トランザクションと二相コミット

[前回の記事](order-retry-idempotency.md)では、通信障害によって同じ注文が再送されても、在庫を二重に減らさない仕組みを考えました。

今度は、注文と在庫を管理するシステムとは別に、売掛金や取引明細を管理する会計システムが存在する場合を考えます。

注文は成立したのに、会計には記録されていない。企業はこのような不整合をどう防いできたのでしょうか。

## 1. データベースが二つに分かれると、何が難しくなるのか？

商品P01を1個注文し、注文番号1001を発行する例を考えます。商品の価格は1,000円とします。なお、ここでは会計側が注文に対応する取引情報を記録するという簡略化した例です。実際の売上計上時点は契約や出荷等の業務ルールによって異なります。

- **注文管理DB：** 注文1001を登録し、在庫を2個から1個に減らす。
- **会計DB：** 注文1001に対応する1,000円の取引を記録する。

一つのデータベースなら、これらを一つのトランザクションにまとめてコミットできます。しかし、二つのデータベースがそれぞれ独立してコミットする場合、その間に障害が発生する可能性があります。

<figure class="system-diagram">
  <div class="system-diagram__column"><strong>注文管理DB</strong></div>
  <div class="system-diagram__column"><strong>会計DB</strong></div>
  <div class="system-diagram__row">① 注文番号1001・商品P01・1,000円</div>
  <div class="system-diagram__column">注文を登録<br>在庫2 → 1</div>
  <div class="system-diagram__column">会計データを作成</div>
  <span aria-hidden="true">↓</span>
  <span aria-hidden="true">↓</span>
  <div class="system-diagram__column"><strong>コミット成功</strong></div>
  <div class="system-diagram__column"><strong>障害発生</strong><br>未確定の変更を取り消す</div>
  <div class="system-diagram__row">結果：注文と在庫は更新済みだが、会計記録がない</div>
  <figcaption>図1　独立した二つのトランザクションでは、一方の成功によって他方の成功が保証されるわけではない。</figcaption>
</figure>

それぞれのデータベースは、障害時にも確定済みのデータを保護できています。しかし、注文から会計までを一つの業務として見れば、不完全な状態です。

個別のデータベースの正しさから、複数のデータベースをまたいだ業務全体の正しさへと、問題の範囲が広がりました。

## 2. 最初に準備をそろえ、それから確定する

この問題を解決する代表的な方法が、**二相コミット（Two-Phase Commit、2PC）**です。

1978年に出版されたJim Grayの『Notes on Data Base Operating Systems』では、データベースの復旧や分散トランザクションに関する技術が整理され、二相コミットについても論じられています。[1]

二相コミットでは、全体の確定を管理する**コーディネーター**と、実際にデータを更新する**参加者**を設けます。

### 第1段階：準備（Prepare）

まず、コーディネーターが全参加者に、変更を確定できるか問い合わせます。

各参加者は、あとからコミットまたはロールバックできるように必要な情報を永続化し、確定の準備ができたことを通知します。この段階では、まだ最終的なコミットを行いません。

### 第2段階：決定（Commit / Rollback）

全員が準備できた場合、コーディネーターはコミットすることを決定し、その決定を永続的なログに記録してから全員に伝えます。

一方でも準備できない場合は、全体を取り消します。[2]

<figure class="system-diagram">
  <div class="system-diagram__row"><strong>第1段階：準備</strong><br>コーディネーター → 全参加者にPREPARE</div>
  <span aria-hidden="true">↓</span>
  <span aria-hidden="true">↓</span>
  <div class="system-diagram__column"><strong>注文管理DB</strong><br>注文・在庫更新の準備完了<br>YES</div>
  <div class="system-diagram__column"><strong>会計DB</strong><br>会計記録の準備完了<br>YES</div>
  <span aria-hidden="true">↓</span>
  <span aria-hidden="true">↓</span>
  <div class="system-diagram__row"><strong>第2段階：決定</strong><br>全員がYES → コミット決定をログに記録<br>コーディネーター → 全参加者にCOMMIT</div>
  <span aria-hidden="true">↓</span>
  <span aria-hidden="true">↓</span>
  <div class="system-diagram__column">注文1001・在庫1個を確定</div>
  <div class="system-diagram__column">1,000円の会計記録を確定</div>
  <figcaption>図2　二相コミットの正常処理。両方が準備できたことを確認してから、全体の確定を決定する。</figcaption>
</figure>

重要なのは、二つのデータベースに同時に書き込むことではありません。確定するか取り消すかという**一つの決定を共有すること**です。

## 3. 決定を受け取る前に通信が途切れたら？

会計DBが準備完了を通知した直後に、コーディネーターと通信できなくなったとします。

会計DBには、次の二つのどちらが起きたのか判断できません。

| 状況 | 本来行うべき処理 |
| --- | --- |
| コーディネーターがコミットを決定したが、通知が届かなかった | 会計記録を確定する |
| 他の参加者が処理できず、全体のロールバックが決定された | 会計記録を取り消す |

ローカルのデータだけでは区別できません。ここで会計DBが独断でロールバックすると、既にコミットした注文管理DBとの間に不整合が生じるかもしれません。

このように、準備は済んでいるが最終決定が分からない状態を**インダウト（in-doubt）**と呼びます。

通常の復旧では、通信が回復したあとでコーディネーターと情報を照合し、正しい決定に従います。その間、対象データのロックが残り、他の処理が待たされることもあります。[3]

ここは二相コミットの大きなトレードオフです。整合性を守るために、障害が解消するまで処理を完了できなくなる場合があります。

2006年にJim GrayとLeslie Lamportが発表した論文『Consensus on Transaction Commit』でも、古典的な二相コミットではコーディネーターの障害によって処理が停滞する問題が取り上げられています。[4]

## 4. メインフレームでは、この調整を誰が行うのか？

IBMのz/OS環境では、CICSなどのトランザクション管理システムが、複数の復旧可能なリソースの調整を担当できます。

たとえばCICSの業務プログラムが、二相コミットに対応する複数のリソースを更新する構成では、同期点（SYNCPOINT）を使って変更の確定をまとめられます。[2][3]

業務プログラムから見ると、注文を登録して会計データを更新するだけですが、その背後ではトランザクション管理システムが、各参加者への準備要求、決定通知、ログ記録、障害後の復旧を調整しています。

数十年にわたり進化してきたメインフレームには、単に大量の処理を高速に実行するだけではなく、**業務全体でデータの矛盾を防ぐ仕組み**が組み込まれてきたのです。

!!! note "現代のWeb APIなら、どこでも二相コミットできる？"
    独立した外部サービスをHTTPで呼び出せるからといって、そのサービスが二相コミットに参加できるわけではありません。復旧や確定のための仕組みに対応する必要があります。連携先の性質に応じて、別の設計方法を考えることも重要です。

## 5. 次の課題：相手のシステムを待たずに処理できないか？

二相コミットは、注文と会計を一緒に確定したい場合に有用です。しかし、すべての業務で相手のシステムが応答するまで待つ必要があるのでしょうか。

例えば、会計システムがメンテナンスで停止している間も注文を受け付け、復旧後に会計へ確実に情報を届けられれば、サービス全体の使いやすさを高められるかもしれません。

次回の「[相手のシステムが停止中でも注文を届けるには？](ibm-mq-messaging.md)」では、この問題に対してIBM MQなどのメッセージキューがどのような役割を果たすのかを考えます。

## 参考資料

1. Jim Gray（1978年）、[Notes on Data Base Operating Systems](https://web.cs.wpi.edu/~cs3013/a11/Papers/Gray_Database_OS.pdf#page=70), *Operating Systems: An Advanced Course*, pp. 393–481。トランザクション管理、復旧、二相コミットに関する記述。
2. IBM、[What is commit and rollback?](https://www.ibm.com/docs/en/zos-basic-skills?topic=mainframe-what-is-commit-rollback)。z/OSにおける二相コミット、コーディネーターの役割、コミット・ロールバック。
3. IBM、[Resolving indoubt units of work (UOWs)](https://www.ibm.com/docs/en/cics-ts/6.x?topic=interface-resolving-indoubt-uows)。CICSとDb2の間のインダウト状態と復旧時の調整。
4. Jim Gray, Leslie Lamport（2006年）、[Consensus on Transaction Commit](https://s2.smu.edu/~mhd/8330f11/p133-gray.pdf), *ACM Transactions on Database Systems*, Vol. 31, No. 1, pp. 133–160。二相コミットの形式的な性質と、コーディネーター障害時の停滞。
