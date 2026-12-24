# Linuxは、どうやってIBMのメインフレームで動くようになったのか？

給与計算はz/OSで運用し、新しい社内WebアプリはLinuxで作るとします。両方のOSを同じIBM Zに置けるとしたら、どの仕組みで動き、別のサーバーで使っていたアプリはどこまで持ってこられるでしょうか。

[前回の記事](ibm-parallel-sysplex.md)では、複数のz/OSが同じデータを扱う仕組みを見ました。今回は、[LPARとz/VM](ibm-lpar-zvm.md)の構成に戻り、**異なるOSを同じ実機で運用する**例を取り上げます。

## 1. LinuxをIBMのプロセッサに合わせて移植する

IBMのメインフレーム向けにLinuxが移植され、2000年前後にはメインフレーム上でのLinuxの利用が広がり始めました。ここでの移植は、Linuxのカーネルや実行に必要なソフトウェアを、そのプロセッサと周辺装置で動くように対応させることです。現在の64ビットIBM Z向けのLinuxソフトウェアでは、アーキテクチャ名として**s390x**が使われます。[1][2]

[IBM 1401](ibm-1401-emulation.md)の事例では、旧機種の命令の動作を新しい実機で再現しました。Linux on IBM Zでは、IBM Zの命令を使うようにビルドされたLinuxが動きます。x86-64向けの実行ファイルだけを持ってきても、そのままIBM ZのCPUで実行することはできません。[2]

## 2. z/OSとLinuxを別々の環境で起動する

Linuxは対応するLPARで直接起動でき、z/VM上のゲストとして動かすこともできます。下図は、左のLPARでz/OSの既存業務を動かし、右のLPARではz/VMを使ってLinuxのサービスを動かす構成です。両方を同じ実機に置いても、アプリが相手の業務機能を使うときは、ネットワークなどを介した連携の仕組みが必要です。[1][3]

<figure class="system-diagram">
  <div class="system-diagram__column">
    <strong>業務用LPAR</strong><br>
    z/OS<br>
    給与計算など
  </div>
  <div class="system-diagram__column">
    <strong>Web用LPAR</strong><br>
    z/VM<br>Linuxゲスト<br>
    Webアプリ
  </div>
  <span aria-hidden="true">↕</span>
  <span aria-hidden="true">↕</span>
  <div class="system-diagram__row">
    <strong>PR/SM</strong><br>
    二つのLPARに資源を配分
  </div>
  <span class="system-diagram__arrow" aria-hidden="true">↕</span>
  <div class="system-diagram__row">
    <strong>IBM Z 1台</strong><br>
    プロセッサ・メモリ・入出力
  </div>
  <figcaption>図1　z/OSとLinuxを同じIBM Zで動かす構成例。右側のLinuxは、z/VMが作るゲストで動作する。[1][3]</figcaption>
</figure>

## 3. 持ち運べるものと、移行時に確認するもの

ソースコードが共通でも、そのアプリが使う実行環境やライブラリにs390x版が必要です。コンテナを使う場合も、s390x用のイメージを選ぶかビルドします。ネイティブライブラリを呼ぶアプリなら、そのライブラリの対応も確認します。実行環境をそろえたら、同じ入力に対して同じ業務上の結果が出るか、移行先で検証します。[2]

Linux側で画面を用意すると、次に「既存の給与計算や在庫照会にどうアクセスするか」という問いが出てきます。最終回の[z/OS ConnectとREST API](ibm-zos-connect.md)では、既存の業務処理を新しいWebアプリから呼び出す例を取り上げます。

[連載の目次へ戻る](ibm-mainframe-series.md)

## 参考資料

1. IBM Developer、[The latest on open source software for IBM Z and LinuxONE](https://developer.ibm.com/blogs/the-latest-on-open-source-software-for-ibm-z-and-linuxone/)。メインフレームへのLinuxの移植と実行環境。
2. IBM Redbooks、[Practical Migration from x86 to Linux on IBM Z](https://www.redbooks.ibm.com/redbooks/pdfs/sg248217.pdf#page=238)。s390x向けコンテナイメージと移行。
3. IBM Redbooks、[Virtualization Cookbook for IBM Z Volume 1: IBM z/VM 7.2](https://www.redbooks.ibm.com/redbooks/pdfs/sg248147.pdf#page=51)。LPARとz/VM上のLinuxゲスト。
