# UNIXはなぜ生まれたのか？ ── Multicsから小さなOSへ

[UNIXからLinuxへ：目次](unix-history-series.md)

現在、Linuxを使ってファイルを操作したり、サーバーにSSHで接続したりするとき、その背後には1960年代の設計思想が残っています。その出発点の一つが、1969年にベル研究所で生まれたUNIXです。

## 1. 一台のコンピュータをみんなで使いたい

1960年代の大型コンピュータでは、処理内容をあらかじめ用意して一括実行するバッチ処理が広く使われました。その場合、計算が終わるまで結果を待ち、誤りがあれば再提出する必要があります。

タイムシェアリング（時分割処理）は、複数の利用者が端末から一つのコンピュータを対話的に利用できるようにする考え方です。CPUの時間を細かく分け、それぞれの処理に順次割り当てます。

1965年、MIT、ゼネラル・エレクトリック（GE）、ベル研究所によるMulticsの計画が本格的に始まりました。電気や電話のように、必要なときにコンピュータのサービスを利用できる環境を目指したのです。[1]

<figure class="system-diagram">
  <div class="system-diagram__column">
    <strong>バッチ処理</strong><br>
    ジョブA → ジョブB → ジョブC<br>
    結果が返るまで待つ
  </div>
  <div class="system-diagram__column">
    <strong>タイムシェアリング</strong><br>
    A → B → C → A → B → C<br>
    複数の端末と対話的に処理
  </div>
  <figcaption>図1：バッチ処理とタイムシェアリングの概念的な比較。実際のスケジューリング方式はシステムによって異なります。</figcaption>
</figure>

## 2. Multicsの経験からUNIXへ

Multicsは階層型のファイルシステム、利用者間の保護など、数多くの先進的な仕組みを追求しました。一方で開発は大規模になり、ベル研究所は1969年に計画から離脱します。Multics自体はMITや後にGEのコンピュータ事業を継承したHoneywellで開発が続き、商用化されました。[1][2]

ベル研究所のKen Thompson（ケン・トンプソン）とDennis Ritchie（デニス・リッチー）らは、対話的にプログラムを作り、他の研究者と情報を共有できる環境を引き続き求めていました。

1969年、研究所にあったDECの小型コンピュータPDP-7を利用して、新しいOSを開発します。これがUNIXの始まりです。[2][3]

PDP-7は当時の大型コンピュータより使える資源が限られていました。その中でファイルを管理し、プログラムを動かし、開発作業を行える環境を構築していったのです。

## 3. UNIXが備えていた基本機能

UNIXはその後、PDP-11へ移り、1971年に最初のマニュアルが作成されました。[5]1974年の論文では、汎用的な複数利用者向け対話型OSとして次の機能が紹介されています。[4]

- ディレクトリでファイルを階層的に管理する。
- 複数のプロセスを実行できる。
- ファイルや入出力機器を共通した方法で扱う。
- コマンドを解釈するシェルを利用する。

<figure class="system-diagram">
  <div class="system-diagram__row"><strong>端末からコマンドを入力する利用者</strong></div>
  <div class="system-diagram__arrow">↓</div>
  <div class="system-diagram__row"><strong>シェル：コマンドの解釈・プログラム起動</strong></div>
  <div class="system-diagram__column">
    <strong>プロセス</strong><br>仕事を実行する
  </div>
  <div class="system-diagram__column">
    <strong>ファイル</strong><br>データと入出力を扱う
  </div>
  <div class="system-diagram__row">OSの中核（カーネル）が管理</div>
  <figcaption>図2：対話的なUNIXの利用環境（概念図）。</figcaption>
</figure>

## 4. 小さなシステムが広がっていく

UNIXはMulticsと無関係な発明ではありません。対話型の共同利用環境を目指した経験を、別の規模と設計で実現したものです。Multicsの研究が失敗して消滅し、その代わりにUNIXが生まれたという単純な話でもありません。

当初のUNIXは特定のコンピュータ向けでした。別の機種でも利用できれば、同じOSをより多くの場所で使えるようになります。

次回は、UNIXがC言語を取り入れて移植性を高め、小さなコマンドを組み合わせる設計を発展させた過程を見ていきます。

## 参考資料

1. MIT, [Multics History](https://web.mit.edu/multics-history/index.html)
2. Dennis M. Ritchie (1979), [The Evolution of the Unix Time-sharing System](https://www.nokia.com/bell-labs/about/dennis-m-ritchie/hist.html)
3. Computer History Museum, [1969 Timeline of Computer History](https://www.computerhistory.org/timeline/1969/)
4. Dennis M. Ritchie and Ken Thompson (1974), [The UNIX Time-Sharing System](https://www.bell-labs.com/usr/dmr/www/cacm.pdf)

5. Dennis M. Ritchie, [Unix documentation archive](https://www.nokia.com/bell-labs/about/dennis-m-ritchie/)

次の記事：[C言語とUNIXの設計思想](unix-history-portability.md)
