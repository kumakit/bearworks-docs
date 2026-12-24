# 1台のコンピュータで、なぜ複数のOSが動くのか？ ── IBM VM/370と仮想マシン

給料日の処理を止めずに、新しいOSで同じ給与計算を試したい。コンピュータが1台しかないとき、現行OSと新しいOSをどう動かせばよいでしょうか。

[System/360](ibm-system-360.md)では機種間で命令を共通にし、[IBM 1401のエミュレーション](ibm-1401-emulation.md)では旧機種の命令を新しい実機で再現しました。[System/370の仮想記憶](ibm-system-370.md)では、プログラムが指定するアドレスと、データを置く主記憶の位置を分けました。続くVM/370では、OSが使うCPUやメモリ、入出力装置まで仮想化し、1台の実機の上に複数の実行環境を作りました。[1][2]

## 1. 本番を動かしながら、新しいOSを試したい

たとえば、OS/MFTで月次の給与計算を続けながら、移行先のOS/VS1で同じ処理を検証したいとします。新しいOSで起動できても、計算結果や帳票が一致するかは、実際に業務処理を流してみなければ分かりません。そこで、現行OSと新しいOSを同じ実機の上で別々に起動できれば、給与計算を続けながら検証を進められます。

IBMが**1972年8月2日**に発表した**VM/370（Virtual Machine Facility/370）**は、対応するSystem/370で複数の仮想マシンを同時に運用できるようにしました。前身はSystem/360 Model 67で使われたCP-67/CMSです。IBMは発表資料に、OS/MFTやOS/VS1を含む複数のOSの並行運用と、OSの移行支援を用途として挙げています。ここでの給与計算は、その用途を説明するための例です。[1][3]

## 2. 1台の実機を、複数の仮想マシンでどう共有するか

VM/370の**制御プログラム（CP）**は、物理的なSystem/370の上で動き、仮想マシンを作ります。各仮想マシンのOSには、それぞれCPU、メモリ、入出力装置があるように見えます。OSは自分の仮想マシンで起動し、その中のジョブを管理します。実際のCPUをどの仮想マシンに使わせるか、メモリや入出力をどう割り当てるかはCPが管理します。[1][2]

<figure class="system-diagram">
  <div class="system-diagram__column">
    仮想マシンA<br>
    <strong>現行OS</strong><br>
    OS/MFT<br>
    本番処理
  </div>
  <div class="system-diagram__column">
    仮想マシンB<br>
    <strong>新しいOS</strong><br>
    OS/VS1<br>
    移行テスト
  </div>
  <span aria-hidden="true">↕</span>
  <span aria-hidden="true">↕</span>
  <div class="system-diagram__row">
    <strong>VM/370の制御プログラム（CP）</strong><br>
    CPU・メモリ・入出力の管理
  </div>
  <span class="system-diagram__arrow" aria-hidden="true">↕</span>
  <div class="system-diagram__row">
    <strong>物理的なSystem/370 1台</strong><br>
    CPU・主記憶・ディスクなど
  </div>
  <figcaption>図1　現行OSと新しいOSは別々の仮想マシンで動き、CPを通じて1台の実機の資源を共有する。IBMの資料 [1][2] を基に作成。</figcaption>
</figure>

- **CPU**。CPは実行する仮想マシンを切り替え、CPUの時間を配分します。多くのSystem/370命令は実機のCPUで直接実行されます。入出力の開始など、実機の制御に関わる命令はCPが処理を引き受けます。[2]
- **メモリ**。CPは仮想マシンが使うメモリの位置を管理します。仮想マシン内のOSが自分で仮想記憶を管理する構成でも、実機の主記憶の割り当てはCPが担います。[2]
- **入出力**。たとえばCPは、物理ディスクの一部分を仮想マシンにディスクとして見せられます。現行用と検証用に別の領域を割り当てれば、新しいOSを試す側は検証用のデータで作業できます。[2]

両方のOSが動く間も、使えるCPU時間や主記憶は実機の容量に限られます。給与計算の結果を照合できても、処理が締め時刻に間に合うかは別に確かめる必要があります。[2]

## 3. エミュレーション・仮想記憶・仮想マシンは、何を扱うのか

ここまでの記事では、プログラムやOSにどんな実行環境を見せるかを、異なる単位で扱ってきました。

| 仕組み | 何を扱うか | この連載での例 |
| --- | --- | --- |
| [エミュレーション](ibm-1401-emulation.md) | 別の機械の命令や入出力の動作 | System/360 Model 30で1401向けの命令を実行する |
| [仮想記憶](ibm-system-370.md) | プログラムが使うアドレスと主記憶の対応 | System/370で仮想アドレスを変換し、必要なページを主記憶に置く |
| 仮想マシン | OSが起動できる、CPU・メモリ・入出力を備えた実行環境 | VM/370で現行OSと新しいOSを別々に動かす |

これらの仕組みは組み合わせられます。VM/370のCPは仮想マシンにメモリを提供し、その仮想マシンで動くOS/VS1は、内部のプログラムに仮想記憶を提供できます。VM/370では、そうして分けた実行環境を使い、本番の給与計算を続けながら新しいOSで結果や運用手順を確かめられました。[1][2]

続編の[MVSのアドレス空間](ibm-mvs.md)では、1つのOSの中で給与計算と在庫集計がそれぞれのアドレス空間を使う仕組みを紹介します。

[連載の目次へ戻る](ibm-mainframe-series.md)

## 参考資料

1. IBM（1972年8月2日）、[Virtual Machine Facility/370の発表資料](https://www.ibm.com/support/pages/zvm/history/50th/vm370ann.pdf)、P72-91。対応OS、並行運用、OS移行支援。
2. L. H. Seawright、R. A. MacKinnon（1979年）、[VM/370 — A study of multiplicity and usefulness](https://www.ibm.com/support/pages/zvm/history/50th/vm370use.pdf)、IBM Systems Journal 18巻1号。CPの役割、CPU時間の配分、記憶管理、入出力処理。
3. R. J. Creasy（1981年）、[The Origin of the VM/370 Time-sharing System](https://www.ibm.com/support/pages/zvm/history/50th/vm370ori.pdf)。CP/CMSの開発とVM/370への継承。
