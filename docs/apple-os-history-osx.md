# Mach・BSD・Darwin ── Mac OS Xは何を作り直したのか？

[連載目次](apple-os-history-series.md) ／ [前回：BeとNeXT](apple-os-history-be-next.md)

AppleはNeXTの技術を得て、長年使われてきたMac OSの土台を入れ替える道を選びました。新しいMac OS Xの外観はもちろん印象的でしたが、その画面の下で何が変わったのかが重要です。

## 1. OSの中核を組み合わせる

Mac OS XのカーネルはXNUと呼ばれます。大きく見ると、Carnegie Mellon大学の研究を起源とするMach、BSD由来の仕組み、AppleのI/O Kitなどが組み合わされています。[1]

MachはCPUの実行時間やメモリの管理、タスクやスレッドの実行、プロセス間のメッセージ通信などを担います。BSD側はファイルやネットワーク、ユーザーや権限、POSIX系のシステムコールなど、UNIXに由来する機能を提供します。I/O Kitはハードウェアを制御するデバイスドライバのための枠組みです。

<figure class="system-diagram">
  <div class="system-diagram__row"><strong>アプリケーション・ライブラリ</strong></div>
  <span class="system-diagram__arrow" aria-hidden="true">↓</span>
  <div class="system-diagram__column"><strong>Mach</strong><br>CPU・メモリ・通信の管理</div>
  <div class="system-diagram__column"><strong>BSD</strong><br>ファイル・ネットワーク・権限</div>
  <div class="system-diagram__row"><strong>I/O Kit・ドライバなど</strong><br>ハードウェアとの接続</div>
  <figcaption>図1　XNUを構成する主な機能の概念図。厳密な実装上の階層関係を示すものではありません。</figcaption>
</figure>

Machにはマイクロカーネルとしての設計がありますが、XNUではBSDやI/O KitとMachが同じカーネルアドレス空間を共有します。したがって、Mac OS Xを純粋なマイクロカーネル方式と説明するのは正確ではありません。[1]

## 2. DarwinはMac OS X全体なのか？

1999年3月、Appleはサーバー向けMac OS X Serverの出荷と、その基盤を公開するDarwinの取り組みを発表しました。[2] 2000年4月にはDarwin 1.0を公開しています。[3]

DarwinはXNUに加えてBSD系のライブラリやコマンドなどを含むオープンソースの基盤です。開発者は公開された部分のコードを調べ、ライセンスに従って変更することができます。

一方、利用者が接するMac OS Xには、Aquaという画面設計、Finder、Dock、グラフィックスやアプリ開発の仕組みも存在します。Darwinを公開したからといって、これらを含むMac OS Xの製品全体がオープンソースになったわけではありません。

<figure class="system-diagram">
  <div class="system-diagram__column"><strong>Mac OS X</strong><br>Aqua・Finder・Dock<br>アプリケーション開発環境</div>
  <div class="system-diagram__column"><strong>Darwinの公開部分</strong><br>ソースを参照・改良できる基盤</div>
  <div class="system-diagram__row"><strong>共通の土台</strong><br>XNU・BSD系ライブラリ・コマンドなど</div>
  <figcaption>図2　Mac OS X製品と、そのオープンソース基盤であるDarwinの関係。</figcaption>
</figure>

## 3. 新しいOSを売るだけでは移行は進まない

2001年3月24日、一般利用者向けMac OS Xが発売されました。[4] 新しい土台はメモリ保護やプリエンプティブマルチタスクを備え、たとえば一つのアプリが処理を独占しても、OSが別の処理にCPUを割り当てられるようになりました。アプリの障害を他へ波及させにくくすることにもつながります。

しかし、新しいOSを導入した結果、利用中の会計ソフトや制作ソフトが使えなくなるのであれば、利用者は移行できません。そこでAppleはMac OS 9.1を基にしたClassic環境を用意し、旧アプリの利用を支援しました。[4]

旧Mac OS用のすべてのアプリやドライバを保証する仕組みではありませんが、旧環境と新環境を併用できる道を設けたことがポイントです。

2001年5月には新しく出荷するMacに、Mac OS 9と並べてMac OS Xをプリインストールすると発表しました。[5]

## 4. 新しい土台を次の製品にも使える

基盤の置き換えはMacを安定させるだけでなく、新しい製品を開発するための技術資産にもなりました。

利用者に見える製品と、その下にあるOSの共通機能を分けて考えることは、企業システムにも通じます。業務画面を刷新しても、認証やデータの管理を再利用できれば、新しいサービスを一から設計する必要はありません。

次回は、このMac OS Xの系譜がiPhone、iPadという別種の製品にどのようにつながったのかを見ていきます。

## 参考資料

1. Apple Developer, [Kernel Architecture Overview](https://developer.apple.com/library/archive/documentation/Darwin/Conceptual/KernelProgramming/Architecture/Architecture.html)。
2. Apple (1999), [Mac OS X Server Embraces Open Source With Launch of Darwin](https://www.mactech.com/1999/03/16/md1-mac-os-x-server-embraces-open-source-with-launch-of-darwin/amp/)（当時の発表の保存転載）。
3. Apple (2000), [Apple Releases Darwin 1.0 Open Source](https://www.apple.com/newsroom/2000/04/05Apple-Releases-Darwin-1-0-Open-Source/)。
4. Apple (2001), [Apple’s Mac OS X to Ship on March 24](https://www.apple.com/newsroom/2001/01/09Apples-Mac-OS-X-to-Ship-on-March-24/)。
5. Apple (2001), [Apple to Pre-Install Mac OS X Ahead of Schedule](https://www.apple.com/newsroom/2001/05/21Apple-to-Pre-Install-Mac-OS-X-Ahead-of-Schedule/)。

[次回：iPhone・iPadに受け継がれた基盤](apple-os-history-mobile.md)
