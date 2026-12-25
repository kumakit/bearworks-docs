# 初代MacintoshとClassic Mac OS ── 使いやすさを実現したOSの限界

[連載目次](apple-os-history-series.md) / [次回：Copland](apple-os-history-copland.md)

1984年、AppleはMacintoshを発表しました。マウスでアイコンを選び、ウィンドウを開き、情報を操作する。コマンドを覚えなくても使えるという発想は、パーソナルコンピュータの歴史を変えました。[1]

ただし私たちが目にする画面は、OSの仕事の一部にすぎません。複数のアプリケーションを動かす仕組みやメモリを管理する仕組みも、同じく重要です。

## 1. グラフィカルな操作を共通化する

初代Macintoshは、Xerox PARCなどで開発されていたグラフィカルユーザーインターフェース（GUI）の発想を、一般向けのコンピュータに取り入れた製品です。多数のアプリケーションが共通の操作方法を使えるよう、Appleは描画やウィンドウ、メニューなどの機能をシステムソフトウェアとして整えました。

初代Macに搭載されたMacPaintは、共通の描画機能QuickDrawを活用しました。128KBのメモリでOSとアプリケーションが共存していたという点からも、その設計の工夫が分かります。[2]

<figure class="system-diagram">
  <div class="system-diagram__row">
    <div class="system-diagram__column"><strong>MacPaint</strong><br>絵を描く</div>
    <div class="system-diagram__column"><strong>MacWrite</strong><br>文書を書く</div>
  </div>
  <div class="system-diagram__arrow">↓ 共通の操作・描画機能 ↓</div>
  <div class="system-diagram__row"><strong>Macintoshのシステムソフトウェア</strong><br>ウィンドウ・メニュー・描画など</div>
  <div class="system-diagram__arrow">↓</div>
  <div class="system-diagram__row">Macintoshハードウェア</div>
  <figcaption>図1：GUIとアプリケーションの関係を表した概念図。実際のソフトウェアの配置とは異なります。</figcaption>
</figure>

ユーザーにとっては、別のアプリケーションでも同じように操作できることが利点です。開発者にとっては、機能を一から作る代わりにOSの部品を再利用できることが利点でした。

## 2. 複数のアプリケーションへ

初代のシステムから機能が拡張され、後のSystem 7やMac OS 8、9の時代には複数のアプリケーションを同時に起動する利用方法が定着しました。これらは今日ではClassic Mac OSと総称されます。

しかし、例えばMac OS 8ではアプリケーション間のCPU使用時間を協調的に切り替えていました。これは協調型マルチタスクと呼ばれる仕組みです。アプリケーションが適切なタイミングで制御を譲ることに依存するため、あるアプリケーションの停止が他の操作にも影響する可能性がありました。[3]

一方、プリエンプティブマルチタスクでは、OSがCPU使用時間を管理し、必要に応じて処理を中断して別の処理へ切り替えます。Classic Mac OSにも一部機能には異なる並行処理の仕組みがありましたが、アプリケーション全体を管理するモデルは現代のOSとは異なっていました。

<figure class="system-diagram">
  <div class="system-diagram__row">
    <div class="system-diagram__column"><strong>協調型</strong><br>アプリA → 自分で制御を譲る → アプリB</div>
    <div class="system-diagram__column"><strong>プリエンプティブ型</strong><br>OSのスケジューラがAとBを切り替える</div>
  </div>
  <div class="system-diagram__row">同じCPUでも処理の切り替え方が異なる</div>
  <figcaption>図2：マルチタスクの違い。複数処理にCPU時間を割り当てる制御方法の比較です。</figcaption>
</figure>

## 3. メモリ保護の問題

もう一つの課題はメモリです。Mac OS 9では、異なるアプリケーションが共通のアドレス空間を共有していました。[3] そのため、あるプログラムが誤って他のプログラムの領域を書き換えた場合、別のアプリケーションやシステム全体に影響することがあります。

メモリ保護を備えたOSでは、原則としてプログラムごとにアドレス空間を分け、許可されていない領域へのアクセスを防ぎます。[4] これは障害を局所化する上で重要な仕組みです。

1984年の限られた計算資源で優れた操作性を実現する設計と、1990年代の複雑なアプリケーションを支える設計では、求められる条件が異なります。しかもAppleには多くの既存ユーザーと開発者がいました。OSの根幹を変えても、アプリケーションが使えなくなれば困ります。

次回は、この二つの課題を同時に解こうとしたCoplandを見ていきます。

## 参考資料

1. Computer History Museum, [Hello. The Apple Mac @ 40](https://computerhistory.org/exhibits/hello-the-mac-at-40/)
2. Computer History Museum, [MacPaint and QuickDraw Source Code](https://computerhistory.org/blog/macpaint-and-quickdraw-source-code/)
3. Apple Developer, [About Multitasking on the Mac OS](https://developer.apple.com/library/archive/documentation/Carbon/Conceptual/Multitasking_MultiproServ/02concepts/concepts.html)
4. Apple Developer, [Kernel Architecture Overview](https://developer.apple.com/library/archive/documentation/Darwin/Conceptual/KernelProgramming/Architecture/Architecture.html)
