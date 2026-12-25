# Debian・Red Hat・Ubuntu：Linuxを使える形にしたディストリビューション

[UNIXからLinuxへ・目次](unix-history-series.md) ｜ [前回：Linus TorvaldsとLinuxカーネル](unix-history-linux-kernel.md)

LinuxカーネルにGNUなどのソフトウェアを組み合わせることで、一つのOS環境を構築できるようになりました。しかし、利用者が自分で部品を探して設定し、更新し続けるのは大変です。

そこで登場したのが、各種ソフトウェアを整理・統合し、導入や更新まで考慮したLinuxディストリビューションです。

## 1. カーネルとディストリビューションは違う

例えばWebサーバーを構築するには、OSの中核であるカーネル以外に、Webサーバーのソフトウェアやライブラリなどが必要です。それらのバージョンが合っているか、インストール方法が分かりやすいかといった問題もあります。

<figure class="system-diagram">
  <div class="system-diagram__column"><strong>Linuxカーネル</strong><br>資源管理・装置の制御</div>
  <div class="system-diagram__column"><strong>その他のソフトウェア</strong><br>コマンド・ライブラリ・アプリ</div>
  <div class="system-diagram__row">ディストリビューションが統合・設定・テスト</div>
  <span class="system-diagram__arrow" aria-hidden="true">↓</span>
  <div class="system-diagram__row">インストーラ・パッケージ管理・更新手段を備えた利用環境</div>
  <figcaption>図1　Linuxディストリビューションの役割。ソフトウェアの選択や提供範囲はディストリビューションによって異なる。</figcaption>
</figure>

同じLinuxカーネルを使っていても、各ディストリビューションはソフトウェア選択、更新方針、サポート期間などが異なります。

## 2. Debian：共同開発のOS

1993年8月16日、Ian MurdockはDebianプロジェクトを始めました。LinuxやGNUの考え方を踏まえて、参加者に開かれた形でディストリビューションを開発することが目標でした。[1]

Debianの発展において重要なのがパッケージ管理です。1995年の段階で、dpkgを用いたソフトウェアのインストールや管理が行われていました。[2]

例えば、アプリケーションを使うためには別のライブラリが必要な場合があります。パッケージ管理システムはこうした依存関係を扱い、インストールや更新を支えます。Debianの成果は、後にUbuntuを含む派生ディストリビューションにも活用されました。

## 3. Red Hat：企業が安心して使うために

Red Hat Linuxは1994年に最初のリリースが登場し、1995年にはRed Hat Softwareが設立されました。[3]

企業で業務システムを動かす場合、新しい機能だけでなく、問題が発生した際に誰が対応するのか、どのくらいの期間更新が提供されるのかも重要です。

Red Hatは2002年に現在のRed Hat Enterprise Linux（RHEL）へつながる企業向けの製品を投入しました。2003年には、比較的新しい技術を早期に取り入れる場としてFedora Projectが登場しました。[4]

オープンソースであることと商用サポートは矛盾しません。ソフトウェアの利用と改良を認めつつ、企業が求める保守、認証、技術支援などのサービスで事業を成立させる方法です。

## 4. Ubuntu：利用しやすさと定期リリース

2004年、Canonicalの支援を受けたUbuntuが登場しました。Debianのソフトウェアを基盤に、インストールしやすさと定期的なリリースを重視しました。最初の正式版Ubuntu 4.10は2004年10月20日に発表されました。[5]

2006年には長期サポート版（LTS）も登場しました。デスクトップユーザーだけでなく、長期間の運用を想定するサーバーなどにとっても更新計画の立てやすさは重要です。

<figure class="system-diagram">
  <div class="system-diagram__row">共通するLinux・各種オープンソースソフトウェア</div>
  <span class="system-diagram__arrow" aria-hidden="true">↓</span>
  <div class="system-diagram__column"><strong>Debian</strong><br>コミュニティ主導</div>
  <div class="system-diagram__column"><strong>Red Hat系</strong><br>RHELの企業向け提供・Fedora</div>
  <div class="system-diagram__column">Debianを基盤とするUbuntu</div>
  <div class="system-diagram__column">開発・企業運用などの用途に応じた選択</div>
  <figcaption>図2　代表的なディストリビューションの関係を整理した概念図。厳密な全派生関係や機能の比較ではない。</figcaption>
</figure>

OSを選ぶことは、カーネルを選ぶだけでなく、更新や保守の方法を選ぶことでもあります。

例えば小規模な自宅サーバーでは、自分で更新・復旧できる環境が重視される一方、企業の基幹システムではサポート期間や認証されたソフトウェアの組み合わせが重要になることがあります。こうした多様な選択が、Linuxの普及を後押ししました。

[次回：Linuxとクラウド](unix-history-cloud.md)

## 参考資料

1. Debian、[A Brief History of Debian：Introduction](https://www.debian.org/doc/manuals/project-history/intro.en.html)
2. Debian、[A Detailed History](https://www-fastly.debian.org/doc/manuals/project-history/detailed.en.html)
3. Red Hat、[Celebrating 30 years of the Linux kernel and GPLv2](https://www.redhat.com/en/blog/celebrating-30-years-linux-kernel-and-gplv2) と [Red Hat History](https://www.redhat.com/en/about/brand/standards/history)
4. Red Hat、[What happened to Red Hat Linux?](https://access.redhat.com/kb/4981)
5. Ubuntu、[Ubuntu 4.10正式版のお知らせ](https://lists.ubuntu.com/archives/ubuntu-announce/2004-October/000003.html) および [Ubuntu公式プロジェクト史](https://ubuntu.com/about)
