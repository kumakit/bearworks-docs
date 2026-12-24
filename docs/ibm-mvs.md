# MVSは、1つのOSで複数の仕事をどう動かしたのか？

月末、給与計算と在庫集計を同じコンピュータに任せます。どちらも、集計途中のデータをメモリに置きます。もし2つのプログラムが同じ番号のメモリアドレスを使ったら、互いの集計結果を上書きしてしまうのでしょうか。

[System/370](ibm-system-370.md)の記事では、プログラムが使う仮想アドレスを、実際の主記憶の位置に変換する仕組みを紹介しました。[VM/370](ibm-vm-370.md)の記事では、1台の実機に複数の仮想マシンを作り、それぞれでOSを起動しました。今回は、**1つのOSの中で、仕事ごとに仮想アドレスの割り当てを分ける**仕組みを見ていきます。

## 1. 複数の仕事に、それぞれのアドレス空間を用意する

給与計算と在庫集計を、それぞれ独立した**バッチジョブ**として実行するとします。バッチジョブは、必要なプログラムや入力データなどを指定し、処理をまとめてOSに任せる仕事の単位です。

System/370向けのOS/VS2 Release 1では、複数のジョブが一つの仮想アドレス範囲を分け合っていました。1974年に登場したOS/VS2 Release 2、通称**MVS（Multiple Virtual Storage）**では、個々のバッチジョブにそれぞれの**アドレス空間**を用意しました。アドレス空間とは、プログラムが命令やデータを参照するときに使う、仮想アドレスの範囲です。[1][2]

当時のMVSでは、24ビットのアドレスで、アドレス空間ごとに16 MiBの範囲を表せました。その範囲にはOSが使う共通領域も含まれます。また、16 MiBはアドレスで表せる範囲の大きさです。ジョブがすぐに読み書きできる主記憶の量は、実機の構成や、現在どのページが主記憶にあるかで変わります。[1][2]

## 2. 同じ仮想アドレスが、別々の場所を指す

図では、給与計算と在庫集計の両方が、専用領域にある仮想アドレス `0x200000` を使うとします。MVSはアドレス空間ごとの変換表を管理します。CPUの**動的アドレス変換（DAT）**は、実行中の空間に対応する表を参照します。給与計算を実行中なら給与計算のページへ、在庫集計を実行中なら在庫集計のページへ変換されます。[1][3]

<figure class="system-diagram">
  <div class="system-diagram__column">
    <strong>給与計算</strong><br>
    アドレス空間A<br>
    仮想アドレス<br>
    0x200000
  </div>
  <div class="system-diagram__column">
    <strong>在庫集計</strong><br>
    アドレス空間B<br>
    仮想アドレス<br>
    0x200000
  </div>
  <span aria-hidden="true">↓</span>
  <span aria-hidden="true">↓</span>
  <div class="system-diagram__row">
    <strong>動的アドレス変換（DAT）</strong><br>
    空間ごとの変換表を参照
  </div>
  <span aria-hidden="true">↓</span>
  <span aria-hidden="true">↓</span>
  <div class="system-diagram__column">
    <strong>主記憶<br>ページA</strong><br>
    給与データ
  </div>
  <div class="system-diagram__column">
    <strong>主記憶<br>ページB</strong><br>
    在庫データ
  </div>
  <figcaption>図1　同じ仮想アドレスでも、空間が異なれば別の主記憶ページを指せる。2つの作業用ページが主記憶にある場合の概念図。[1][3]</figcaption>
</figure>

このように、各ジョブが使う**専用領域**は、別のアドレス空間の専用領域と分けられます。一方、OSのコードや管理情報の一部は**共通領域**に置かれます。OSが必要とするページを複数の空間から参照できる構成なので、ジョブごとにOSを起動する必要はありません。[1][3]

## 3. メモリを分け、CPUや入出力を共有する

MVSは、実行できる仕事にCPUを割り当てます。たとえば給与計算が勤怠データの読み込みを待っている間、実行可能になっている在庫集計を進められます。入出力が完了すれば、給与計算も再び実行の対象になります。MVSの資源管理機能は、運用側が設定した目標を踏まえ、ジョブ間の資源配分を調整します。[1][4]

別々のアドレス空間を使っていても、実機のCPU、主記憶、ディスクの処理能力は共有します。月末に両方を実行するなら、メモリ上の作業データを分けることに加え、給与計算が締め時刻に間に合うよう、実行順や優先度も調整することになります。[1]

前回のVM/370で分けた単位は、**OSを起動できる仮想マシン**でした。今回のMVSで分けた単位は、**1つのOSが管理する仕事のアドレス空間**です。この2つは組み合わせられます。VM/370の仮想マシンの中でMVSを起動し、そのMVSが給与計算と在庫集計にそれぞれのアドレス空間を用意する、という構成です。[1][5]

続編の[24ビットから64ビットへの拡張](ibm-addressing-modes.md)では、一つのアドレス空間で指定できる範囲を、既存のプログラムを引き継ぎながらどう広げたかを見ていきます。

[連載の目次へ戻る](ibm-mainframe-series.md)

## 参考資料

1. IBM（1973年11月）、[OS/VS2 Planning Guide for Release 2](https://bitsavers.trailing-edge.com/pdf/ibm/370/OS_VS2/Release_2_1973/GC28-0667-1_OS_VS2_Planning_Guide_for_Release_2_Nov73.pdf#page=13)、GC28-0667-1。Release 1との違い、複数の仮想アドレス空間、資源管理。
2. IBM Redbooks（2005年）、[The Business Value of DB2 UDB for z/OS](https://www.redbooks.ibm.com/redbooks/pdfs/sg246763.pdf#page=33)、SG24-6763。OS/VS2 MVSの登場時期とアドレス空間の変遷。
3. IBM Redbooks、[ABCs of z/OS System Programming Volume 10](https://www.redbooks.ibm.com/redbooks/pdfs/sg246990.pdf)。第1章の動的アドレス変換と、専用領域・共通領域の説明。
4. IBM、[How the system starts and manages batch jobs](https://www.ibm.com/docs/en/zos-basic-skills?topic=zc-processing-work-zos-how-system-starts-manages-batch-jobs)。後継のz/OSにおけるバッチジョブとアドレス空間の関係。
5. L. H. Seawright、R. A. MacKinnon（1979年）、[VM/370 — A study of multiplicity and usefulness](https://www.ibm.com/support/pages/zvm/history/50th/vm370use.pdf)。VM/370上のゲストOSと、仮想マシン内のMVS。
