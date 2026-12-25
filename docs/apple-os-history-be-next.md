# BeOSとNeXTSTEP ── Appleが次のOSに選んだもの

[連載目次](apple-os-history-series.md) / [前回：Copland](apple-os-history-copland.md) / [次回：Mac OS X](apple-os-history-osx.md)

Coplandの開発方針を転換したAppleは、次世代のOSに必要な技術を社外からも探すことになりました。1996年、候補として浮上したのがBeとNeXTです。どちらもApple出身者が創業に関わった会社でしたが、技術的な出発点は異なります。[1]

## 1. BeOSという選択肢

Beは元Apple幹部のJean-Louis Gasséeが共同創業した企業です。1995年にはPowerPCプロセッサを2個搭載するBeBoxを発売しました。このハードウェアのために開発されたOSがBeOSです。[2]

マルチメディア処理などのために、複数の処理を並行して動かせる新しい環境を目指していました。Macintoshの古いOSを改良するのではなく、新しい基盤を設計するという考え方です。

一方で、BeOSは既存Macアプリケーションと同一の実行環境ではありません。Appleがこれを新しいMacのOSに採用するなら、利用者がそれまで使っていたアプリケーションをどう移行するか、開発者にどのような環境を提供するかという課題がありました。

## 2. NeXTSTEPという選択肢

NeXTは1985年にSteve Jobsが創業した企業です。独自のワークステーション向けにNeXTSTEPを開発し、後にはソフトウェア事業へ軸足を移しました。

NeXTSTEPはMachを基盤とし、UNIX系の機能を兼ね備えたOSです。さらにObjective-Cとオブジェクト指向の開発環境を提供し、GUIの部品を組み合わせてアプリケーションを開発できました。NeXTは後にその開発環境をOPENSTEPとして別のOSにも展開しています。[1][3]

<figure class="system-diagram">
  <div class="system-diagram__row">
    <div class="system-diagram__column"><strong>Be</strong><br>BeBox・PowerPC<br>新設計のOS・マルチメディア</div>
    <div class="system-diagram__column"><strong>NeXT</strong><br>UNIX系の基盤<br>オブジェクト指向の開発環境</div>
  </div>
  <div class="system-diagram__arrow">↓ Appleが検討 ↓</div>
  <div class="system-diagram__row"><strong>次世代Mac OSに使える技術</strong><br>新しい基盤・既存資産の移行・開発環境</div>
  <figcaption>図1：候補となった企業の技術的特徴。これは公開資料に基づく概念的な整理で、Apple内部の選考項目や評価結果を再現したものではありません。</figcaption>
</figure>

## 3. 1996年12月の決定

Appleは1996年12月20日、NeXTを買収する計画を正式に発表しました。約4億ドルという金額はこの発表時点のものです。[4] 買収は1997年2月7日に完了しました。[1]

公式発表では、NeXTのOSの成熟度、ネットワーク機能、メモリ保護、マルチタスク、開発環境といった技術上・事業上の特性が評価されています。

Beとの交渉については、Computer History MuseumもAppleがBeと交渉したことを記録しています。[1] 当時のAppleの技術責任者Ellen Hancockは、Los Angeles Timesの取材で、Beの設計の良さを認めつつ、Appleが必要とする水準へ引き上げるために相応の作業が必要だったという趣旨を語っています。[5] ただしこの証言は判断を説明する一つの見解であり、交渉の価格や個々の人物の意向だけで結論が決まったと断定することはできません。

## 4. 買収は完成ではなく、新しい出発点

<figure class="system-diagram">
  <div class="system-diagram__row">
    <div class="system-diagram__column"><strong>Apple</strong><br>Mac利用者・既存アプリ<br>GUI・周辺機器</div>
    <div class="system-diagram__column"><strong>NeXT</strong><br>OSの基盤・開発環境<br>技術者・ソフトウェア資産</div>
  </div>
  <div class="system-diagram__arrow">↓ 1997年 買収完了 ↓</div>
  <div class="system-diagram__row">新しいMac OSの開発・移行</div>
  <figcaption>図2：買収による技術の統合。買収時点で新しいMac OSが完成したわけではありません。</figcaption>
</figure>

AppleはNeXTの技術に加えて、その技術を開発してきた人々も迎え入れました。Steve JobsもAppleへ戻ることになります。しかし、それは新OSの開発が始まる段階であり、既存のMacintoshアプリとの互換性や使いやすさなどは引き続き解決すべき課題でした。

次回は、これらの技術を組み合わせ、2001年のMac OS Xへとつなげた道のりを見ていきます。

## 参考資料

1. Computer History Museum, [NeXT: Steve Jobs’ dot com IPO that Never Happened](https://computerhistory.org/blog/next-steve-jobs-dot-com-ipo-that-never-happened/)（買収・Beとの交渉・NeXT資料）
2. Computer History Museum, [1995 Timeline: BeBox](https://www.computerhistory.org/timeline/1995/)
3. NeXT (1993), [Object-Oriented Programming and the Objective-C Language](https://bitsavers.computerhistory.org/pdf/next/Release_3_Nov93/Object-Oriented_Programming_and_the_Objective_C_Language_Release_3_Jul93.pdf)
4. Apple (1996-12-20), [Apple Computer, Inc. Agrees to Acquire NeXT Software Inc.](https://webarchive-beta.loc.gov/playback-services/general/20240224010919mp_/https%3A/web.archive.org/web/19990116225648/http%3A/product.info.apple.com/pr/press.releases/1997/q1/961220.pr.rel.next.html)（当時の公式発表）
5. Los Angeles Times (1996-12-23), [Unlikely Apple Exec Behind Jobs' Return](https://www.latimes.com/archives/la-xpm-1996-12-23-fi-11851-story.html)（Ellen Hancock当時の発言）
