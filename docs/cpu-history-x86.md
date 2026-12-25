# 8086・IBM PCとx86の普及 ── 一つのCPUがPCの共通基盤になった理由

[前回の記事](cpu-history-8080-z80.md)では、8ビットCPUがパソコンへと利用の範囲を広げた流れを見ました。

次に登場するのは、現在のWindows PCや多くのサーバーにもつながるx86です。なぜ、Intelのプロセッサーは長い時代にわたって使われ続けてきたのでしょうか。

## 1. 8086と8088は、何が違ったのか？

Intelは1978年に8086、翌1979年に8088を発表しました。[1][2]

8086は16ビットのデータを扱う設計のCPUです。8088は8086と基本的な命令体系や16ビットの内部構造を共有しながら、外部データバスを8ビットにした製品でした。

<figure class="system-diagram">
  <div class="system-diagram__column"><strong>Intel 8086</strong><br>16ビットの内部構造</div>
  <div class="system-diagram__column"><strong>Intel 8088</strong><br>16ビットの内部構造</div>
  <span aria-hidden="true">↓</span>
  <span aria-hidden="true">↓</span>
  <div class="system-diagram__column">外部データバス<br>16ビット</div>
  <div class="system-diagram__column">外部データバス<br>8ビット</div>
  <div class="system-diagram__column">一度に16ビット分のデータを転送可能</div>
  <div class="system-diagram__column">8ビットの周辺部品を活用</div>
  <figcaption>図1　CPUの内部で扱うデータの幅と、外部とのデータ転送の幅は別のもの。実際の転送回数はアクセス対象などにもよる。</figcaption>
</figure>

8088の利点は、比較的安価な8ビットの周辺部品を組み合わせて、コンピュータ全体のコストを抑えられることでした。[2]

8086より新しいから高性能、という単純な関係ではありません。CPUの内部構造だけではなく、メモリや周辺回路まで含めた製品設計が重要だったのです。

## 2. 1981年、IBM PCに8088が採用された

1981年8月、IBMはIBM Personal Computer（IBM PC）を発売しました。初代IBM PCに採用されたのは8086ではなく、8088です。OSはMicrosoftが提供したPC DOSでした。[3]

IBMはこの製品で、他社製の部品やソフトウェアを採用するだけでなく、回路図などを掲載した技術資料も公開しました。周辺機器やソフトウェアを開発する企業が、その仕様を参照できる環境が生まれたのです。

## 3. IBM互換機が、PC市場を広げる

1983年にはCompaq Portableが登場しました。CompaqはMicrosoftからMS-DOSのライセンスを取得し、IBMのBIOSと同等の働きをするソフトウェアを独自に実装しました。BIOSは、コンピュータの起動や基本的な入出力の制御を担当するソフトウェアです。[4]

<figure class="system-diagram">
  <div class="system-diagram__row"><strong>利用者の業務アプリケーション</strong><br>文書作成・表計算など</div>
  <span class="system-diagram__arrow" aria-hidden="true">↓</span>
  <div class="system-diagram__column"><strong>IBM PC</strong><br>PC DOS・IBMのBIOS<br>8088と周辺回路</div>
  <div class="system-diagram__column"><strong>IBM PC互換機</strong><br>MS-DOS・互換BIOS<br>対応CPUと周辺回路</div>
  <figcaption>図2　異なるメーカーのPCでも、アプリケーションが期待する命令・OS・入出力の仕様を満たすことで同じソフトウェアを利用できる構成が増えた。</figcaption>
</figure>

ここで、IntelはCPUを、MicrosoftはOSを提供し、それ以外の企業もPC本体や周辺機器を製造できる市場が形成されていきます。

利用者は同じソフトウェアを使いながら機種を選びやすくなり、ソフトウェア開発者も多くのPCを対象に製品を作れるようになりました。

## 4. x86は、なぜ残ったのか？

x86とは、8086に始まる命令セットアーキテクチャ（ISA）の系譜です。ISAとは、ソフトウェアから見たCPUの命令や動作の約束です。後の80286、80386などもこの系譜の上で発展しました。[5]

新しいCPUでも既存の命令を利用できることは、過去のソフトウェア資産を生かすうえで有利です。

ただし、同じx86のCPUであればどんな古いアプリもそのまま動くわけではありません。CPUの動作モード、OSの機能、BIOSや周辺機器、追加命令への対応といった条件も必要です。

以前の記事で扱ったIBM System/360にも、共通の命令体系を利用することで異なる機種でもソフトウェアを使いやすくする発想がありました。PCでは、その共通性が複数のメーカーによる市場の発展にもつながりました。

次回は、米国のCPU産業が拡大する時代、日本の企業がどのような技術に取り組んだのか、[日本の半導体産業](cpu-history-japan-semiconductor.md)を取り上げます。

[連載目次](cpu-history-series.md)

## 参考資料

1. Intel、[The Beginning of a Legend: The 8086](https://timeline.intel.com/1978/the-beginning-of-a-legend%3A-the-8086)。8086の発表とx86の系譜。
2. Intel、[The 8088 Processor](https://timeline.intel.com/1979/the-8088-processor)。8088の内部構造、8ビット周辺部品との接続、IBM PC採用。
3. IBM、[The IBM PC](https://www.ibm.com/history/personal-computer)。1981年のIBM PC発表、8088とMicrosoftのOS、技術資料の公開。
4. Computer History Museum、[Timeline of Computer History: 1983](https://www.computerhistory.org/timeline/1983/)。Compaq PortableのMS-DOS採用とBIOS互換の実装。
5. Intel、[What is x86 Architecture?](https://www.intel.com/content/www/us/en/newsroom/tech101/client-computing/x86-architecture-foundation-of-modern-computing.html)。x86と命令セットアーキテクチャの考え方。
