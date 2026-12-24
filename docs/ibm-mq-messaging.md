# 相手のシステムが停止中でも注文を届けるには？ ── IBM MQとメッセージキュー

[前回の記事](distributed-two-phase-commit.md)では、注文と会計のような複数のシステムにまたがる更新を、一緒に確定させる二相コミットを見ました。

今度は、注文そのものは成立していて、その情報を倉庫システムに送る場合を考えます。もし倉庫システムが夜間メンテナンス中だったら、注文の受付まで止めなければならないのでしょうか？

## 1. 相手が応答するまで待つ必要があるのか？

注文番号1001で商品P01を1個購入し、注文データと在庫の更新が確定したとします。次に倉庫へ出荷を依頼します。

注文システムから倉庫システムのAPIを直接呼び出し、処理結果が返るまで待つ方法を**同期連携**と呼びます。

この方法では、倉庫システムが停止している間、注文システムも出荷依頼の処理を完了できません。

そこで、二つのシステムの間にメッセージの保管場所を設けます。

この保管場所が**メッセージキュー（Message Queue）**です。

<figure class="system-diagram">
  <div class="system-diagram__column"><strong>同期連携</strong></div>
  <div class="system-diagram__column"><strong>非同期連携</strong></div>
  <div class="system-diagram__column">注文システム<br>出荷を依頼</div>
  <div class="system-diagram__column">注文システム<br>出荷を依頼</div>
  <span aria-hidden="true">↓</span>
  <span aria-hidden="true">↓</span>
  <div class="system-diagram__column">倉庫システム<br>停止中</div>
  <div class="system-diagram__column">メッセージキュー<br>出荷依頼を保管</div>
  <span aria-hidden="true">↓</span>
  <span aria-hidden="true">↓</span>
  <div class="system-diagram__column">応答が得られない</div>
  <div class="system-diagram__column">倉庫が復旧したら<br>出荷依頼を取得</div>
  <figcaption>図1　倉庫への通信と、実際の出荷依頼処理を時間的に切り離す例。</figcaption>
</figure>

注文システムと倉庫システムが同時に稼働していなくても、メッセージキューに依頼を保管できれば連携を継続できます。ただし、注文受付と出荷完了は同じ意味ではありません。注文画面では、まだ倉庫の処理が済んでいないことを区別する必要があります。

## 2. 1993年に登場したIBM MQSeries

企業システムでは、メインフレームで動く業務と、ほかのコンピュータで動く業務を連携させる必要がありました。

IBMは1993年、**MQSeries**というメッセージング製品を導入しました。現在のIBM MQにつながる製品です。[1]

それぞれ異なる環境で稼働するプログラムが、共通の仕組みを利用してメッセージを交換できることが特徴でした。

例えば、注文処理を担当するメインフレームのCICSから、別のコンピュータで稼働する倉庫システムに、次のような情報を送ることができます。

| 項目 | 内容 |
| --- | --- |
| イベントID | SHIP-001 |
| 注文番号 | 1001 |
| 商品番号 | P01 |
| 数量 | 1 |
| 処理内容 | 出荷依頼 |

これは説明用の例です。IBM MQがこの表の形式を決めているわけではありません。何を伝えるかはシステム間で決めます。

IBM MQには、キューやメッセージの管理を担当する**キューマネージャー（Queue Manager）**があります。異なるキューマネージャーの間でメッセージを送る場合は、通信経路となるチャネルを利用します。

送信先のキューマネージャーが利用できない間、送信側の伝送キューにメッセージを保管できます。[2][3] 相手側が再び利用できる状態になれば、転送を進められる構成です。

## 3. キューマネージャー自身が停止したら？

倉庫システムが停止してもキューに依頼が残るとして、そのキューを管理するコンピュータまで停止した場合はどうなるのでしょうか。

注文や出荷依頼のような重要なメッセージでは、IBM MQの**永続メッセージ（persistent message）**が役立ちます。

永続メッセージは、ログやキューのデータファイルに記録されます。キューマネージャーが障害から再起動したとき、必要に応じて記録を使ってメッセージを回復します。[4]

| メッセージの例 | 永続化の考え方 |
| --- | --- |
| 出荷依頼 | 失われると業務に影響するため、永続化する |
| 画面表示用の一時的な状態通知 | 古い通知が不要な場合、永続化しない設計も考えられる |

[ARIESの記事](aries-recovery.md)でも、障害への備えとしてログが重要でした。メッセージングシステムにも、失っては困る状態を記録するという、よく似た技術上の考え方があります。

ただし、永続メッセージに指定すれば、どんな障害が起きても絶対に失われないという意味ではありません。コミットの成否、保存期間、装置の障害への備えなども考慮する必要があります。

## 4. 受け取った直後に倉庫が停止したら？

倉庫システムが復旧して、キューから出荷依頼SHIP-001を取り出しました。

ところが、倉庫データベースの更新が終わる前に、再びシステムが停止したとします。

メッセージを取り出した時点で完全に削除してしまうと、倉庫側では処理が終わっていないのに、依頼が失われかねません。

IBM MQでは、メッセージの取得を**同期点（sync point）**の管理下で行えます。その処理単位をコミットするまでは、メッセージの削除は確定しません。ロールバックされれば、再び取得できる状態に戻ります。[5]

<figure class="system-diagram">
  <div class="system-diagram__column"><strong>正常時</strong></div>
  <div class="system-diagram__column"><strong>障害時</strong></div>
  <div class="system-diagram__column">SHIP-001を取得</div>
  <div class="system-diagram__column">SHIP-001を取得</div>
  <span aria-hidden="true">↓</span>
  <span aria-hidden="true">↓</span>
  <div class="system-diagram__column">出荷指示を登録<br>処理成功</div>
  <div class="system-diagram__column">処理中に停止</div>
  <span aria-hidden="true">↓</span>
  <span aria-hidden="true">↓</span>
  <div class="system-diagram__column">コミット<br>メッセージを削除</div>
  <div class="system-diagram__column">ロールバック<br>再取得可能になる</div>
  <figcaption>図2　メッセージの取得を同期点で管理する例。左側の出荷指示のDB更新も一緒に確定するには、対応するトランザクション管理が別途必要。</figcaption>
</figure>

メッセージキューの取得と倉庫データベースの更新を一緒にコミットする場合は、前回の二相コミットなどを利用できる構成が必要です。[5]

別々にコミットする方式では、メッセージの削除前に倉庫データが確定することがあります。その場合、再取得した依頼をもう一度処理してしまわないよう、SHIP-001のような識別子を使います。

これは[冪等性の記事](order-retry-idempotency.md)で紹介した二重登録を防ぐ仕組みと同じ考え方です。

!!! note "メッセージが1回届くことと、業務処理が1回だけ行われることは別"
    メッセージの配送が管理されていても、アプリケーションによる再送や障害復旧で、業務上の同じ依頼を再び処理する状況は起こり得ます。倉庫側でも、イベントIDなどによって同じ出荷依頼を識別することが重要です。

## 5. 確実に届けることと、すぐに処理することを分ける

IBM MQが提供してきた考え方は、相手のシステムがいつ動くか分からなくても、メッセージを保管し、後から処理できるようにすることです。

| 連携方法 | 考え方 |
| --- | --- |
| 同期連携 | 相手の応答を待ち、すぐに結果を得る |
| 非同期連携 | 依頼をいったん預け、相手が処理できるときに進める |

例えば注文時には在庫の確定を待つ必要があっても、その後の倉庫への出荷依頼まで待つ必要はないかもしれません。

現代の企業システムでも、注文受付、会計、倉庫、メール通知などをすべて直接つないで同期させるのではなく、どこまで同時に処理する必要があるかを考えることが重要です。

一方、非同期連携では注文システムの確定と倉庫システムの処理完了との間に時間差が生まれます。注文が確定したのに、送信処理の直前にシステムが停止したらどうすればよいのでしょうか。

次回の「[複数システムのデータはどう整合性を保つのか？](eventual-consistency.md)」では、この問題を解決するための仕組みを考えます。

## 参考資料

1. IBM Redbooks（2014年）、[Universal Messaging with IBM MQ V8](https://www.redbooks.ibm.com/redbooks.nsf/5193609f3941e9cf85256bc300724cfc/0a310d5c671919f385257cec0040e98e)。1993年のMQSeries導入、異なるプラットフォーム間のメッセージングという製品の背景。
2. IBM、[Basic concepts and key terms](https://www.ibm.com/docs/en/ibm-mq/9.4.x?topic=ps-basic-concepts-key-terms)。キューマネージャー、キュー、チャネルの基本的な仕組み。
3. IBM、[IBM MQ queues](https://www.ibm.com/docs/en/ibm-mq/9.3.x?topic=explorer-mq-queues)。遠隔キューへの送信に使う伝送キュー。
4. IBM、[Message persistence](https://www.ibm.com/docs/en/ibm-mq/9.4.x?topic=messages-message-persistence)。永続メッセージの記録とキューマネージャーの回復。
5. IBM、[Introducing units of work](https://www.ibm.com/docs/en/ibm-mq/9.4.x?topic=scenarios-introducing-units-work)。メッセージの投入・取得、コミット、ロールバック、外部トランザクション管理との関係。
