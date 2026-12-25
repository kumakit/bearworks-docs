# Appleの次期OSとWindows NT ── なぜ同じ2001年に大きな転換が起きたのか？

[連載目次](apple-os-history-series.md) ／ [前回：iPhone・iPadに受け継がれた基盤](apple-os-history-mobile.md)

2001年3月にMac OS Xが発売され、同年10月にはWindows XPが発売されました。両社とも家庭や企業のPCで利用されるOSの土台を大きく切り替えた年です。

ただし、その年に新しいOSの開発が始まったわけではありません。Microsoftはすでに十年以上にわたり、別系統のOSを育てていました。

## 1. Microsoftは1988年に開発を始めた

MicrosoftはIBMとOS/2を共同開発していましたが、1988年には新しい32ビットOSを開発するチームを組織しました。[1]

中心人物となったDave Cutlerは、DEC（Digital Equipment Corporation）でVAX/VMSなどのOS開発を経験した技術者です。Microsoftでは当初、将来の32ビット版OS/2のAPIを主要なアプリケーション環境とする方向で開発が始まりました。その後Windowsの普及を受け、Win32中心へと方針が変わります。[2]

VMSでの開発経験が人材とともに受け継がれたことと、VMSのコードそのものが新OSに使われたという主張は別の話です。Windows NTを単純にVMSの改名版と見なすのは正確ではありません。

1993年7月、Windows NT 3.1が登場しました。メモリ保護、プリエンプティブマルチタスク、複数プロセッサへの対応、権限管理などを備えた、業務用やサーバー向けのOSでした。[1]

## 2. Microsoftは新旧2系統を並行させた

家庭用のWindows 95、98、Meと、業務用のWindows NTは、外見やAPIに共通点があってもOSの土台は同じではありません。

1996年のWindows NT 4.0はWindows 95のユーザーインターフェースを取り入れ、2000年にはNT系のWindows 2000が登場しました。[1][3] それと並行して、Microsoftは2000年9月に家庭用Windows Meを発売しています。[4]

<figure class="system-diagram">
  <div class="system-diagram__column"><strong>業務・サーバー向けNT系</strong><br>NT 3.1（1993）<br>↓<br>NT 4.0（1996）<br>↓<br>Windows 2000（2000）</div>
  <div class="system-diagram__column"><strong>家庭用の従来系</strong><br>Windows 95（1995）<br>↓<br>Windows 98（1998）<br>↓<br>Windows Me（2000）</div>
  <span class="system-diagram__arrow" aria-hidden="true">↓</span>
  <div class="system-diagram__row"><strong>Windows XP（2001）</strong><br>Home・ProfessionalともにNT系の基盤</div>
  <figcaption>図1　WindowsのPC向け製品系列の移行。サーバー向けの製品は別途発展します。</figcaption>
</figure>

2001年10月25日に発売されたWindows XPは、Windows 2000を発展させたエンジンを採用しました。家庭向けHome Editionと企業向けProfessional Editionの両方が同じNT系統になったことが重要です。[5]

## 3. Appleは外部の技術を導入して基盤を変えた

Appleも従来のMac OSの限界を克服するためCoplandという次世代OSを計画しましたが、製品としての完成には至りませんでした。1997年にNeXTの買収を完了し、NeXTSTEPを起源とする技術を新たな基盤に据えました。[6]

1999年3月には初代Mac OS X Serverが出荷され、2001年3月24日に一般利用者向けMac OS Xが発売されました。[7][8] 1999年のServer 1.0は、2001年の一般向けMac OS X 10.0とは区別が必要です。

<figure class="system-diagram">
  <div class="system-diagram__column"><strong>Apple</strong><br>Coplandの計画<br>↓<br>NeXT買収（1997）<br>↓<br>Mac OS X Server（1999）<br>↓<br>Mac OS X（2001）</div>
  <div class="system-diagram__column"><strong>Microsoft</strong><br>NT開発開始（1988）<br>↓<br>NT 3.1（1993）<br>↓<br>Windows 2000（2000）<br>↓<br>Windows XP（2001）</div>
  <div class="system-diagram__row"><strong>2001年</strong><br>一般のPC製品にも新しいOS基盤が導入される</div>
  <figcaption>図2　AppleとMicrosoftの製品化の時期と経路。技術の優劣や実際の普及率の比較ではありません。</figcaption>
</figure>

## 4. 共通の課題は既存の利用環境をどう移すか

MicrosoftはNT系OSを企業に先行して展開し、一般向けの既存製品も維持しながら移行しました。Appleは外部で作られたOS技術を取り込み、サーバー製品を経てMacの一般向け製品へつなげました。

企業のOS更新では、使用中のアプリやプリンターのドライバが動くこと、操作方法の変更に対応できることも重要です。MicrosoftのWindows互換環境やAppleのClassic環境はそれぞれ移行を支援しましたが、すべてのソフトの動作を保証するものではありません。

2001年の発売をもって全利用者の移行が完了したわけでもありません。重要なのはOSを作り直す技術と、利用者が旧環境から移る仕組みを両方用意することです。

これは企業システムの刷新にも当てはまります。新基盤の完成と、全社で利用中の業務が新基盤へ移る日は、別のものとして計画する必要があるのです。

## 参考資料

1. Microsoft (1998), [Microsoft Renames Windows NT 5.0 Product Line to Windows 2000](https://news.microsoft.com/source/1998/10/27/microsoft-renames-windows-nt-5-0-product-line-to-windows-2000-signals-evolution-of-windows-nt-technology-into-mainstream/)。
2. Microsoft, [The engineer’s engineer: Dave Cutler](https://news.microsoft.com/features/the-engineers-engineer-computer-industry-luminaries-salute-dave-cutlers-five-decade-long-quest-for-quality/)。
3. Microsoft (2000), [Windows 2000 Available Worldwide Today](https://news.microsoft.com/source/2000/02/17/windows-2000-the-next-generation-of-pc-computing-available-worldwide-today/)。
4. Microsoft (2000), [Immediate Availability of Windows Me](https://news.microsoft.com/source/2000/09/14/microsoft-announces-immediate-availability-of-windows-millennium-edition-windows-me/)。
5. Microsoft (2001), [Bill Gates Unveils Windows XP](https://news.microsoft.com/source/2001/02/13/bill-gates-unveils-microsoft-windows-xp-the-new-windows/)、[Windows XP Is Here!](https://news.microsoft.com/source/2001/10/25/windows-xp-is-here/)。
6. Computer History Museum, [NeXT: Steve Jobs’ dot com IPO that Never Happened](https://computerhistory.org/blog/next-steve-jobs-dot-com-ipo-that-never-happened/)（NeXT責任者が寄贈した当時の資料を含む歴史解説）。
7. Apple (1999), [Mac OS X Server Now Shipping](https://www.mactech.com/1999/03/16/npl-mac-os-x-server-now-shipping/amp/)（当時の発表の保存転載）。
8. Apple (2001), [Apple’s Mac OS X to Ship on March 24](https://www.apple.com/newsroom/2001/01/09Apples-Mac-OS-X-to-Ship-on-March-24/)。

[連載目次に戻る](apple-os-history-series.md)
