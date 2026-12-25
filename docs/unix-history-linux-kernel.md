# Linus TorvaldsとLinuxカーネル

[UNIXからLinuxへ・目次](unix-history-series.md) ｜ [前回：GNUとフリーソフトウェア運動](unix-history-gnu.md)

1991年、フィンランドのヘルシンキ大学で学んでいたLinus Torvaldsは、身近なPCで動くOSの開発を始めました。この取り組みが、現在のサーバー、スマートフォン、組み込み機器などでも使われるLinuxカーネルにつながります。

## 1. 1991年の小さなプロジェクト

1991年8月25日、TorvaldsはMINIXという教育用OSの利用者が集まるニュースグループで、自作OSの開発について投稿しました。[1]

対象はIntel 386/486系のPCでした。当時の投稿には、すでにGNUのシェルBashとコンパイラGCCを移植して動かしていたことも記されています。最初期のバージョン0.01のソースコードは、現在もLinuxカーネルの公式サイトの歴史的アーカイブで確認できます。[2]

重要なのは、LinuxがAT&TのUNIXを買って改変した製品ではないことです。Linuxの公式サイトでは、TorvaldsらがUNIXに似たOSを独自に書き起こしたものと説明されています。[3] MINIXも参考になりましたが、元のUNIXのコードを継承するBSDなどとは成立の経緯が異なります。

<figure class="system-diagram">
  <div class="system-diagram__column"><strong>初期BSD</strong><br>UNIXを出発点とした発展</div>
  <div class="system-diagram__column"><strong>Linux</strong><br>UNIXに似た機能を独自に実装</div>
  <div class="system-diagram__row">UNIXの設計思想や操作環境の影響</div>
  <figcaption>図1　コードを継承した歴史と設計思想の影響は異なる。後のBSD系の各OSのコードの実態を示す図ではない。</figcaption>
</figure>

## 2. カーネルとは何をするものか？

Linuxという名前は、厳密にはカーネルを指します。カーネルはOSの中心部分で、アプリケーションがコンピュータの資源を使えるように管理します。

例えばファイルを開くプログラムは、ストレージ装置を直接操作する代わりに、カーネルへ処理を依頼します。多数のアプリケーションが同時に動くときにも、CPUの利用時間やメモリを管理する役割があります。

<figure class="system-diagram">
  <div class="system-diagram__column">ブラウザ</div>
  <div class="system-diagram__column">シェル・各種コマンド</div>
  <div class="system-diagram__row">ライブラリ・システムコールなど<br>カーネルの機能を利用する窓口</div>
  <span class="system-diagram__arrow" aria-hidden="true">↕</span>
  <div class="system-diagram__row"><strong>Linuxカーネル</strong><br>プロセス・メモリ・ファイル・装置などの管理</div>
  <span class="system-diagram__arrow" aria-hidden="true">↕</span>
  <div class="system-diagram__row">CPU・メモリ・ストレージ・ネットワーク装置</div>
  <figcaption>図2　OSの主要な構成とカーネルの役割。実際の入出力経路やすべての機能を示したものではない。</figcaption>
</figure>

Linuxカーネルだけを入手しても、一般的なPCとして使いやすい環境が完成するわけではありません。シェルやコンパイラ、ライブラリ、アプリケーションといった部品も必要です。

## 3. GNUとLinuxが組み合わさった

前回取り上げたGNUプロジェクトでは、すでに開発ツールやさまざまなコマンドが整備されていました。Linuxカーネルにこれらを組み合わせれば、UNIXに似た使い方のできる環境を構築できます。

Linuxは初期の独自ライセンスから1992年にGNU GPLバージョン2へ移行しました。[4] 現在のLinuxカーネル全体もGPLバージョン2で配布され、システムコールを介してカーネルを使用するアプリケーションには、そのことだけを理由としてGPLの条件が及ばないことが明示されています。[5]

GNUのソフトウェアを中心とするLinuxシステムをGNU/Linuxと呼ぶ場合もあります。ただし、Linuxカーネルを使用する環境のすべてがGNUの基本ソフトウェアを採用しているわけではありません。

## 4. インターネットが共同開発を支えた

ソースコードの公開とインターネットを通じた開発者の交流は、個人の取り組みを大きな共同開発へ育てる基盤になりました。

機能や対応装置が増えていくにつれ、問題を報告する人、改善コードを書く人、変更をレビューする人などが関わるようになります。最初に書いた人がすべての機能を作ったのではなく、多くの開発者による継続的な活動です。

こうして成長したカーネルを、多くの利用者が導入・運用できる環境にまとめる役割を担ったのが、Linuxディストリビューションでした。

[次回：Debian・Red Hat・Ubuntu](unix-history-distributions.md)

## 参考資料

1. Linux Foundation、[2021 Annual Report（冒頭に1991年の投稿を収録）](https://project.linuxfoundation.org/hubfs/Reports/2021_LF_Annual_Report_010222.pdf#page=2)
2. Linux Kernel Organization、[Historic kernel archive](https://www.kernel.org/pub/linux/kernel/Historic/)
3. Linux Kernel Organization、[About Linux Kernel](https://kernel.org/linux.html)
4. Linux Foundation、[35 Years of Linux（2026年）](https://www.linuxfoundation.org/hubfs/Research%20Reports/LFResearch_35YearsofLinux_Report_2026.pdf) — 1992年のGPL移行。
5. Linux Kernel Documentation、[Linux kernel licensing rules](https://www.kernel.org/doc/html/latest/process/license-rules.html)
