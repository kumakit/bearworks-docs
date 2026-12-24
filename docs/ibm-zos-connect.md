# 既存のCOBOL業務を、Web APIからどう使うのか？

倉庫向けのWeb画面で、商品番号を入力したら最新の在庫数が出るようにしたいとします。在庫を照会する業務ロジックは、すでにz/OS上のCOBOLプログラムにあります。新しい画面から、既存の計算や照会の規則をどう利用できるでしょうか。

[Linux on IBM Zの記事](ibm-linux-on-z.md)では、既存業務を担うz/OSと、新しいサービスを担うLinuxが同じ基盤で動く構成を見ました。今回は、**新しい画面と既存業務をつなぐ取り決め**に焦点を当てます。

## 1. Web画面に渡す情報を決める

画面に必要なのは、たとえば「商品番号を渡すと、引き当て可能な数量が返る」という操作です。そこで、商品番号の形式、数量の単位、該当商品がないときの応答をAPIの仕様にします。この例では、読み取り専用の `GET /inventory/{itemId}` という操作を想定します。

IBMの**z/OS Connect**は、CICSやIMSなどで提供されるz/OS上の機能をREST APIとして公開できます。**CICS**は、この例では既存のCOBOLプログラムを実行する業務処理環境です。Web側はAPIの仕様に従ってリクエストを送り、COBOL側は従来の形式でデータを受け取ります。[1][2]

## 2. HTTPの要求を、既存プログラムが受け取れる形式へ変換する

z/OS ConnectのAPIプロバイダーは、受け付けた操作を呼び出す先に対応づけ、HTTPのパラメーターなどから既存プログラムが使う入力形式へ変換します。この例では、商品番号をCOBOL側の入力項目に渡し、CICSで在庫照会を実行します。返された数量などの項目はAPIのJSON応答に対応づけ、呼び出し元へ返します。[1][2]

<figure class="system-diagram">
  <div class="system-diagram__row">
    <strong>社内Webアプリ</strong><br>
    商品番号を指定<br>
    在庫数を画面に表示
  </div>
  <span class="system-diagram__arrow" aria-hidden="true">↕</span>
  <div class="system-diagram__row">
    <strong>z/OS Connect</strong><br>
    要求を業務入力に変換<br>
    結果をJSONで返す
  </div>
  <span class="system-diagram__arrow" aria-hidden="true">↕</span>
  <div class="system-diagram__row">
    <strong>CICS上のCOBOLプログラム</strong><br>
    既存の在庫照会を実行
  </div>
  <figcaption>図1　Webアプリから既存の在庫照会を呼び出す構成例。二方向の矢印は要求と応答を示す。[1][2]</figcaption>
</figure>

## 3. 業務の意味を保てるか、応答で確かめる

連携の検証では、普段の在庫照会とAPIに同じ商品番号を渡し、結果を照合します。「在庫が0」と「商品が存在しない」を別の応答で表せているか、基幹側に接続できないときに在庫0として表示しないかも確認します。こうして、通信が成功したかに加え、画面で使う情報の意味が既存業務と一致しているかを確かめます。

[第1回のSystem/360](ibm-system-360.md)では、機種を替えても同じ業務プログラムを使うために、プログラムが見る命令の仕様をそろえました。ここでは、既存の在庫照会を使い続けながら、新しい画面向けにAPIの仕様を定めます。変更する箇所を画面と接続部分に絞ることで、長く使ってきた業務の規則を次の利用環境に引き継げます。

次の連載の第1回「[CICSは、端末からの注文をどう処理したのか？](cics-terminal-orders.md)」では、同じCICSを、端末で注文を受け付ける仕組みから見ていきます。

[連載の目次へ戻る](ibm-mainframe-series.md)

## 参考資料

1. IBM、[What is IBM z/OS Connect?](https://www.ibm.com/docs/en/zos-connect/3.0.0?topic=overview-what-is-zos-connect)。z/OS上の業務機能をREST APIから利用する仕組み。
2. IBM、[What are z/OS Connect API providers?](https://www.ibm.com/docs/en/zos-connect/3.0.0?topic=connect-what-are-zos-api-providers)。要求のルーティングとCOBOLなどのデータ形式への変換。
