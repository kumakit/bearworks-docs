# 24ビットから64ビットへ。IBMは古いプログラムをどう引き継いだのか？

月次の給与計算は今まで通り動いています。一方、在庫集計は取引履歴が増え、もっと広いメモリ領域を使いたくなりました。次のコンピュータでアドレスの範囲を広げるとき、給与計算まで同時に作り直す必要があるのでしょうか。

[前回のMVSの記事](ibm-mvs.md)では、1つのOSが仕事ごとにアドレス空間を設け、同じ仮想アドレスを別々の場所に対応づける仕組みを見ました。今回は、**一つの空間の中で、プログラムが指定できる範囲**がどう広がったかを見ていきます。

## 1. 24ビットでは、どこまで指定できるか

System/370の24ビットのアドレスは、0から始まる2の24乗通りの位置を指定できます。1アドレスが1バイトを指すので、範囲の大きさは**16 MiB**です。MVSではこれをアドレス空間ごとに持てましたが、その中にはOSの共通領域も含まれます。1つのジョブが使える領域は、アドレス空間全体より小さくなります。[1]

アドレスの範囲と実機の主記憶容量は別々に決まります。たとえば主記憶を増設すると、より多くのページを同時に置けます。24ビットで指定できる番号の範囲を広げるには、アーキテクチャの拡張が必要です。[1]

## 2. 31ビット、64ビットへ広げる

IBMはSystem/370-XAで**31ビット**のアドレス指定を導入しました。範囲は**2 GiB**に広がり、従来の16 MiBの境界は「ライン」と呼ばれるようになります。2000年に発表されたz/Architectureでは**64ビット**が加わり、指定できる範囲は理論上**16 EiB**になりました。z/OSの資料では2 GiBの境界を「バー」と呼び、上側の記憶域を「バーより上」と表現します。[1][2]

<figure class="system-diagram">
  <div class="system-diagram__row">
    <strong>24ビット指定</strong><br>
    0 から 16 MiB の手前まで
  </div>
  <div class="system-diagram__row">
    <strong>31ビット指定</strong><br>
    0 から 2 GiB の手前まで
  </div>
  <div class="system-diagram__row">
    <strong>64ビット指定</strong><br>
    指定範囲は理論上 16 EiB
  </div>
  <figcaption>図1　アドレス指定の幅と、番号で表せる範囲。実際に割り当てられる記憶域はOSの構成などで決まる。図は縮尺なし。[1][2]</figcaption>
</figure>

## 3. 古いプログラムを動かすために、モードを残す

IBMは、プログラムの実行時にどの幅でアドレスを解釈するかを指定する**アドレッシングモード（AMODE）**を用意しました。条件を満たす既存の給与プログラムは24ビットの扱いのまま動かし、新たに対応した在庫処理では31ビットや64ビットの範囲を利用できます。モードをまたいでデータを渡す場合も、たとえば24ビットの処理に渡すデータは、その処理が届く位置に置く必要があります。[2][3]

これは、[System/360](ibm-system-360.md)で命令の仕様を共通にした話とつながります。ここで引き継いだのは、既存プログラムがアドレスを解釈する規則です。次回の[LPARとz/VM](ibm-lpar-zvm.md)では、視点を実機全体に広げ、1台を複数の実行環境に分ける方法を取り上げます。

[連載の目次へ戻る](ibm-mainframe-series.md)

## 参考資料

1. IBM、[A brief history of virtual storage and 64-bit addressability](https://www.ibm.com/docs/en/zos-basic-skills?topic=storage-brief-history-virtual-64-bit-addressability)。System/370、System/370-XA、z/Architectureのアドレス範囲。
2. IBM、[What is the 64-bit address space?](https://www.ibm.com/docs/en/zos/2.5.0?topic=u6bas-what-is-64-bit-address-space)。アドレッシングモードとアドレス空間の境界。
3. IBM、[Storage and its addressability](https://www.ibm.com/docs/en/cobol-zos/6.4.0?topic=data-storage-its-addressability)。COBOLプログラムのアドレス指定と、異なるモード間でのデータ受け渡し。
