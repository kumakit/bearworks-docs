# Coplandの行き詰まり ── AppleはなぜOSを作り直せなかったのか？

[連載目次](apple-os-history-series.md) / [前回：Classic Mac OS](apple-os-history-classic.md) / [次回：BeOSとNeXTSTEP](apple-os-history-be-next.md)

1990年代のAppleには大きな課題がありました。使いやすい画面や既存アプリケーションという強みを維持しながら、より安定したOSへ移行することです。Appleはこのために、社内でCoplandと呼ばれる次世代OSの開発を進めました。

## 1. 互換性と新しいOSの両立

既存OSの機能をそのまま残しながら、内部構造を置き換えることは簡単ではありません。

Appleの1995年の開発者向け資料では、Coplandに続くGershwinという計画まで示されていました。Coplandは新しい仕組みを導入する段階であり、従来のMacintosh Toolboxを完全にプリエンプティブ化し、各アプリケーションに個別のメモリ空間を与える構想は、その次のGershwinに位置付けられていました。[1]

つまりCoplandは、すべてを新しくする設計ではありません。旧来のアプリケーションを動かすための仕組みと、新しい内部機能を両立させる必要がありました。

<figure class="system-diagram">
  <div class="system-diagram__row">
    <div class="system-diagram__column"><strong>既存の資産</strong><br>Macintoshアプリ・Toolbox<br>既存利用者との互換性</div>
    <div class="system-diagram__column"><strong>新しい要求</strong><br>処理の並行性・安定性<br>新ハードウェアへの対応</div>
  </div>
  <div class="system-diagram__arrow">↓ 両方を満たす ↓</div>
  <div class="system-diagram__row"><strong>Copland</strong><br>段階的にOSを近代化する計画</div>
  <figcaption>図1：Coplandが扱った設計上の要件。全アプリへの完全なメモリ保護やプリエンプティブ化がこの段階で実現するという意味ではありません。</figcaption>
</figure>

## 2. OSの変更はアプリにも影響する

例えば既存のアプリケーションがシステムと共通のメモリ空間を使う前提で開発されていたとします。新しいOSでメモリ保護を徹底すると、それまで正常に動いていた処理が許可されなくなる場合があります。

さらに当時、MacintoshではMotorola 68000系からPowerPCへのCPU移行も進んでいました。新しいハードウェアの性能を活かしながら旧来のソフトウェアを維持する必要があったのです。[1]

このような変更では、OSの機能が一つ完成しただけでは製品になりません。他の機能との組み合わせを検証し、既存のアプリケーション、ドライバ、開発支援ツールが利用できるかを確かめる必要があります。

## 3. 大規模刷新から段階的な更新へ

1996年、Appleの開発者向け資料ではCoplandの開発者版提供の目標が示されましたが、後に予定は変わりました。[2][3]

同年10月、Appleの技術責任者Ellen Hancockは、OSの開発方針を変更した旨の書簡を発表しました。Coplandで開発してきた技術の多くを、System 7.xやMac OS 8の今後の版へ取り込む方針です。[4]

<figure class="system-diagram">
  <div class="system-diagram__row">
    <div class="system-diagram__column"><strong>従来の計画</strong><br>多数の新機能を一括で統合<br>次世代OSとして提供</div>
    <div class="system-diagram__column"><strong>方針転換</strong><br>完成した機能を段階的に提供<br>既存OSの改良を続ける</div>
  </div>
  <div class="system-diagram__arrow">↓</div>
  <div class="system-diagram__row">基盤を置き換えるための別の道を探る</div>
  <figcaption>図2：1996年の方針転換。Coplandという一つの製品を完成させる計画と、技術を個別に取り込む計画は別です。</figcaption>
</figure>

Coplandは当初構想のOSとして一般販売されませんでした。その後、Mac OS 8という名前の商品は登場しますが、Coplandそのものが完成したわけではありません。

大規模なシステム刷新では、すべての機能を一度に組み込むことが障壁になります。一部を完成させても、全体の品質と互換性が整わなければ出荷できないためです。Appleの当時のCEOであるGil Amelioも、1997年の株主総会でCoplandが進展しなくなった状況と、そこで開発された技術を活かす方針を説明しています。[5]

しかし既存OSを改良するだけでは、基盤の近代化という課題は残ります。そこでAppleは次世代OSの基盤を社外にも求めました。次回はBeとNeXTという二つの企業をめぐる選択を見ていきます。

## 参考資料

1. Apple, [Apple Directions, June 1995](https://www.savagetaylor.com/wp-content/uploads/documents/Apple_Directions/Apple_Directions_1995/Apple_Directions_06-95.pdf)（当時の開発者向け資料）
2. Apple, [Apple Directions, February 1996](https://www.savagetaylor.com/wp-content/uploads/documents/Apple_Directions/Apple_Directions_1996/Apple_Directions_02-96.pdf)
3. Apple, [Apple Directions, June 1996](https://www.tech-insider.org/mac/research/acrobat/960520.pdf)
4. Ellen Hancock, [Apple's OS Strategy Letter（1996年10月）](https://www.mactech.com/1996/10/21/md1-apples-os-strategy-letter/?noamp=mobile)（MacTech掲載の書簡）
5. Gil Amelio, [Shareholder Meeting Speech（1997年2月）](https://www.mactech.com/1997/02/06/md1-amelios-shareholder-mtg-speech/)（MacTech掲載の講演）
