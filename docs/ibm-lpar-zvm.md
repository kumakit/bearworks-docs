# LPARとz/VMは、1台のメインフレームをどう分けるのか？

給与計算の本番環境と、開発チームが何度も作り直す検証環境を、同じ実機で動かすとします。本番向けには独立したOS環境を確保したい。一方、検証用には用途に応じて仮想マシンを増減したい。この二つの要望は、どこで実機を分けるかを考えると整理できます。

[前回の記事](ibm-addressing-modes.md)ではプログラムから見えるアドレスの範囲を、[VM/370の記事](ibm-vm-370.md)では制御プログラムが複数の仮想マシンを提供する構成を見ました。現代のIBM Zでは、実機を論理区画に分け、その区画内でも仮想マシンを動かせます。[1]

## 1. PR/SMが、実機を論理区画に分ける

IBM Zに組み込まれた**PR/SM（Processor Resource/Systems Manager）**は、実機を**LPAR（論理区画）**に分け、プロセッサ、メモリ、入出力経路などの資源を割り当てます。それぞれのLPARは、対応するOSを独立して起動できる環境です。たとえば、本番用LPARにz/OSを、検証用LPARにz/VMを起動できます。[1][2]

LPARを作るときは、プロセッサを区画に専用で割り当てるか、他の区画と共有するかも構成できます。役割を分けることと、物理的な処理能力をどこまで専用にするかは別の設計上の判断です。[1][2]

## 2. z/VMが、区画の中で仮想マシンを分ける

**z/VM**は、VM/370から続く仮想化ソフトウェアです。z/VMを起動したLPARの中で、複数のゲストOSを動かせます。たとえば検証用LPARに二つのLinuxゲストを作り、それぞれにテスト環境を用意します。ゲストへのCPU時間やメモリの配分はz/VMが管理します。[1][3]

<figure class="system-diagram">
  <div class="system-diagram__column">
    <strong>本番用LPAR</strong><br>
    z/OS<br>
    給与計算
  </div>
  <div class="system-diagram__column">
    <strong>検証用LPAR</strong><br>
    z/VM<br>
    Linuxゲスト×2
  </div>
  <span aria-hidden="true">↕</span>
  <span aria-hidden="true">↕</span>
  <div class="system-diagram__row">
    <strong>PR/SM</strong><br>
    LPARに実機の資源を配分
  </div>
  <span class="system-diagram__arrow" aria-hidden="true">↕</span>
  <div class="system-diagram__row">
    <strong>IBM Z 1台</strong><br>
    プロセッサ・メモリ・入出力
  </div>
  <figcaption>図1　PR/SMは実機をLPARに分け、右側のz/VMは割り当てられたLPAR内で二つのゲストを管理する。[1]</figcaption>
</figure>

## 3. 分ける単位を、運用の目的に合わせる

本番用LPARと検証用LPARでは、OSの起動や設定変更を別々に進められます。検証側でさらに環境を増やしたいときは、z/VM内でゲストを追加できます。両方のLPARが同じ実機にある構成では、実機全体が停止すると両方に影響します。処理をどこに配置するかを考えるときは、区画の境界に加えて、実機や入出力系統の境界も意識する必要があります。[1][2]

次回の[Parallel Sysplex](ibm-parallel-sysplex.md)では、個別に起動した複数のz/OSが、データを共有して一つの業務を分担する仕組みを見ていきます。

[連載の目次へ戻る](ibm-mainframe-series.md)

## 参考資料

1. IBM Redbooks、[Virtualization Cookbook for IBM Z Volume 1: IBM z/VM 7.2](https://www.redbooks.ibm.com/redbooks/pdfs/sg248147.pdf#page=51)。PR/SMの論理区画とz/VMの二層構成。
2. IBM、[Introduction to Logical Partitions](https://www.ibm.com/support/pages/introduction-logical-partitions)。LPARへの資源割り当てと共有プロセッサ。
3. IBM、[VM 50th Anniversary](https://www.ibm.com/support/pages/zvm/history/50th/index.html)。VM/370からz/VMへの系譜。
