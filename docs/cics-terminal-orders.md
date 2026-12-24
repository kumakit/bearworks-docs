# CICSは、端末からの注文をどう処理したのか？

[前の連載の最終回](ibm-zos-connect.md)では、Web画面からCICS上のCOBOLプログラムを呼び出し、在庫を照会しました。今度は、同じ画面に「注文する」操作を加える場面を考えます。商品番号と数量を送ったとき、それを受け付け、正しい業務プログラムを動かし、結果を返すのはどの部分でしょうか。

この問いを、Webが登場する前の端末に戻って考えると、**CICS（Customer Information Control System）**の役割が見えてきます。

## 1. 夜間バッチと端末処理は、いつ結果が返るかが違う

電話注文を受ける会社を例にします。夜間バッチでは、日中の注文を入力データとしてためておき、夜にまとめて処理します。注文の成立や在庫不足は、バッチの結果を確認する段階で分かります。受け付ける時間と処理する時間を分けられるので、日次集計のようにまとまったデータを処理する仕事に向いています。

端末処理では、担当者が商品番号と数量を入力し、送信した時点で中央のシステムに処理を依頼します。システムはその注文を処理し、受付結果や入力エラーを端末へ返します。結果を見ながら数量を直すなど、担当者が次の操作をその場で決められます。[1][2]

<figure class="system-diagram">
  <div class="system-diagram__column">
    <strong>夜間バッチ</strong><br>
    注文をためる
  </div>
  <div class="system-diagram__column">
    <strong>端末処理</strong><br>
    注文を1件送信
  </div>
  <span aria-hidden="true">↓</span>
  <span aria-hidden="true">↓</span>
  <div class="system-diagram__column">
    夜に一括処理
  </div>
  <div class="system-diagram__column">
    送信時に処理
  </div>
  <span aria-hidden="true">↓</span>
  <span aria-hidden="true">↓</span>
  <div class="system-diagram__column">
    処理後に確認
  </div>
  <div class="system-diagram__column">
    端末で確認
  </div>
  <figcaption>図1　注文をいつ処理し、担当者がいつ結果を知るか。夜間にまとめる方式と、送信に応じて処理する方式の例。</figcaption>
</figure>

IBMのCICSは、公益事業の顧客データを端末から扱う取り組みを背景に発展しました。IBMは1968年に公益事業向けのPUCICSを公開し、用途が広がるなかで1969年にCICSを製品としてリリースしました。下で使う注文処理は、その仕組みを説明する架空の例です。[1]

## 2. 端末から届いた注文を、CICSが業務プログラムにつなぐ

典型的な端末アプリケーションでは、まず端末に入力画面を出します。担当者が商品番号と数量を埋めて送信すると、CICSはその要求に対応する**トランザクションID（TRANSID）**を基に、どのプログラムから処理を始めるかを決めます。ここでは注文登録用のIDを仮に `ORDR` とします。端末の操作とIDの対応は、画面やアプリケーションの設計で決まります。[2][3]

CICSは送られた要求に対して**タスク**を作り、登録された先頭のプログラムを実行します。プログラムは画面の入力を受け取り、商品の確認や注文の登録といった業務処理を行います。画面入力を項目として読み取ったり、結果を端末に表示したりするには、CICSの画面入出力機能であるBMSを使えます。[2][3][4]

<figure class="system-diagram">
  <div class="system-diagram__row">
    <strong>端末の注文画面</strong><br>
    商品番号と数量を送信<br>
    受付結果を表示
  </div>
  <span class="system-diagram__arrow" aria-hidden="true">↕</span>
  <div class="system-diagram__row">
    <strong>CICS</strong><br>
    TRANSIDから処理を選ぶ<br>
    タスクを作りプログラムを実行
  </div>
  <span class="system-diagram__arrow" aria-hidden="true">↕</span>
  <div class="system-diagram__row">
    <strong>業務プログラム</strong><br>
    商品と数量を確認<br>
    注文を登録し、結果を返す
  </div>
  <figcaption>図2　注文の要求は端末からCICSを経由して業務プログラムに届き、処理結果は端末へ戻る。端末アプリケーションの構成例。[2][3][4]</figcaption>
</figure>

たとえば、ある注文のタスクがファイル読み込みを待っている間、CICSは別の端末から届いた注文のタスクを進められます。注文の可否を判断する規則は業務プログラムにあり、要求の受け付け、タスクの実行、端末への入出力にはCICSの共通機能が使われます。[2]

## 3. 端末で注文できるようになると、何が次の課題になるか

端末から注文を受け付けられると、複数の担当者が同じ商品の在庫を同時に扱います。最新の在庫数をどこで管理するか。注文の登録と在庫の引き当てをどう整合させるか。画面に表示する結果を決めるには、その裏側で共有するデータと、更新を確定する単位も設計する必要があります。

前の連載の最終回で扱った在庫照会も、画面から業務機能を呼び出して結果を返す点は同じです。次回の「[System RとDb2は、データの扱いをどう変えたのか？](system-r-db2.md)」では、商品・注文・在庫を表に分け、業務プログラムが必要な情報をSQLで取り出す仕組みを見ていきます。

## 参考資料

1. IBM Redbooks（2011年）、[CICS Transaction Server from Start to Finish](https://www.redbooks.ibm.com/redbooks/pdfs/sg247952.pdf#page=36)、SG24-7952。夜間などの一括処理から端末処理へ移った背景、PUCICSとCICSの経緯。
2. IBM、[How a CICS transaction flows](https://www.ibm.com/docs/en/zos-basic-skills?topic=cics-how-transaction-flows)。端末からの要求、TRANSID、タスクの実行。
3. IBM、[How CICS runs transactions, tasks, and programs](https://www.ibm.com/docs/en/cics-ts/6.x?topic=development-transactions-in-cics)。トランザクション定義、タスク、業務プログラムの関係。
4. IBM、[Component reference: Basic mapping support](https://www.ibm.com/docs/en/cics-ts/6.x?topic=components-basic-mapping-support)。画面入力の解釈と端末への出力。
