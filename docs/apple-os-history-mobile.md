# iPhone・iPadに受け継がれた基盤 ── MacのOSはどこまで再利用できたのか？

[連載目次](apple-os-history-series.md) ／ [前回：Mach・BSD・Darwin](apple-os-history-osx.md)

Macの次世代OSを作り直したAppleは、やがて電話やタブレットでもその技術を活用することになります。iPhoneやiPadは見た目も操作方法もMacとは大きく違いますが、土台には共通点があります。

## 1. 2007年、電話のための新しい環境

2007年1月、AppleはiPhoneを発表しました。電話、音楽再生、インターネット利用の機能を一体化し、タッチ操作を中心とした製品です。[1]

iPhoneのOSはまったくの新規開発ではありません。NeXTからMac OS Xへ受け継いだOSの系譜を引き継いでいます。Appleの技術資料でも、macOSとiOSでXNUカーネルが使われていることが説明されています。[2]

CPU時間の配分、メモリの管理、ネットワーク通信、ファイルの取り扱いなどは、MacにもiPhoneにも必要です。一方、電話にはタッチ入力や携帯通信、センサー、限られた電池容量といった異なる条件があります。

<figure class="system-diagram">
  <div class="system-diagram__row"><strong>NeXTSTEP → Mac OS Xの技術系譜</strong></div>
  <span class="system-diagram__arrow" aria-hidden="true">↓</span>
  <div class="system-diagram__row"><strong>共通のOS基盤</strong><br>XNU・ネットワーク・ファイルなど</div>
  <div class="system-diagram__column"><strong>Mac</strong><br>ウィンドウ・キーボード・マウス</div>
  <div class="system-diagram__column"><strong>iPhone</strong><br>タッチ・センサー・携帯通信</div>
  <figcaption>図1　OSの基盤を共有しながら機器固有の利用環境を作る。すべての実装が共通という意味ではありません。</figcaption>
</figure>

Mac用のアプリの実行ファイルをそのままiPhoneで動かせるわけではありません。CPUアーキテクチャの違いだけでなく、画面の仕組み、アプリの実行条件、利用できるAPIが異なるためです。

## 2. 2008年、外部の開発者にも入口を作る

2008年3月、AppleはiPhone 2.0のベータ版とSDK（ソフトウェア開発キット）を発表しました。外部の開発者がiPhone向けのネイティブアプリを開発するための環境です。[3]

Mac向けのCocoaとiPhone向けのCocoa Touchには、Foundationなど共通の開発基盤があります。しかし画面を構築する際には、MacではAppKit、当時のiPhoneではUIKitという異なる枠組みが使われます。[4]

これにより、開発者がMac用アプリで培った知識や一部の処理を活かしつつ、操作方法をモバイル機器に合わせることが可能になりました。

同年7月にはApp Storeが登場しました。[5] 単にOSを販売するのではなく、第三者が開発したアプリを利用者に届ける流通の仕組みが加わります。

このことは製品の価値にも影響します。機器を買った後で、自分の用途に合うソフトを入手できるからです。

## 3. iPadは大きな画面だけではなかった

2010年1月、AppleはiPadを発表しました。当時の発表では、iPhoneなど向けの既存App Storeアプリのほとんどを実行できると説明していました。[6]

ただし、電話の小さな画面を前提としたアプリを単に拡大するだけでは、広い画面の価値を十分に活かせません。そこでiPadに合わせたアプリ設計も進みます。

2019年にはiPadOSという名称で、iOSを基礎にしつつ複数のウィンドウやApple Pencilなど、大きな画面や異なる操作に適した機能を展開する方針が打ち出されました。[7]

<figure class="system-diagram">
  <div class="system-diagram__row"><strong>iOSの基盤・アプリ開発環境</strong></div>
  <span class="system-diagram__arrow" aria-hidden="true">↓</span>
  <div class="system-diagram__column"><strong>iPhone</strong><br>持ち歩き・片手操作・通信</div>
  <div class="system-diagram__column"><strong>iPad</strong><br>広い画面・文書作業・ペン入力</div>
  <div class="system-diagram__row">共通の技術を活かしながら製品固有の体験を開発</div>
  <figcaption>図2　iOSとiPadOSの関係。iPadOSは独自の操作・機能を持ちつつiOSの土台を継承しています。</figcaption>
</figure>

## 4. OSへの投資は一つの製品だけで終わらない

Macの再生のために導入した技術は、スマートフォンやタブレットへ展開されました。これは、長期的に利用できる基盤を持つ意義を示す歴史です。

ただし基盤の共通化だけで新しい市場を獲得できるわけではありません。機器固有の機能、アプリ開発環境、販売や配布の仕組みを作ることも必要でした。

次回は同じ時代、MicrosoftがWindows NTで進めていたOS刷新と比較します。

## 参考資料

1. Apple (2007), [Apple Reinvents the Phone with iPhone](https://www.apple.com/newsroom/2007/01/09Apple-Reinvents-the-Phone-with-iPhone/)。
2. Apple Developer, [Tune CPU job scheduling for Apple silicon games](https://developer.apple.com/videos/play/tech-talks/110147/)。
3. Apple (2008), [Apple Announces iPhone 2.0 Software Beta](https://www.apple.com/newsroom/2008/03/06Apple-Announces-iPhone-2-0-Software-Beta/)。
4. Apple Developer, [Cocoa (Touch)](https://developer.apple.com/library/archive/documentation/General/Conceptual/DevPedia-CocoaCore/Cocoa.html)。
5. Apple (2008), [iPhone App Store Downloads Top 10 Million in First Weekend](https://www.apple.com/newsroom/2008/07/14iPhone-App-Store-Downloads-Top-10-Million-in-First-Weekend/)。
6. Apple (2010), [Apple Launches iPad](https://www.apple.com/newsroom/2010/01/27Apple-Launches-iPad/)。
7. Apple (2019), [The new iPadOS powers unique experiences designed for iPad](https://www.apple.com/newsroom/2019/06/the-new-ipados-powers-unique-experiences-designed-for-ipad/)。

[次回：Appleの次期OSとWindows NTの比較](apple-os-history-nt-comparison.md)
