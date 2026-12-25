# T-KernelとIoT ── TRONの技術はどう国際標準になったのか？

[日本のTRON技術史（目次）](tron-history-series.md)の[前回](tron-history-itron.md)では、ITRONが小さな組込み機器に広がった流れを見ました。

しかし、機器に組み込まれたコンピュータがネットワークにつながり、扱うソフトウェアも複雑になると、個々の機器に適したOSを作るだけではなく、開発環境の共通化も重要になります。

## 1. T-EngineプロジェクトとT-Kernel

2000年代初め、TRONプロジェクトではT-Engineという新しい取り組みが始まりました。組込み機器の高性能化とソフトウェアの複雑化に対応して、メーカーを超えて利用できる開発基盤を整備する構想でした。[1]

μITRONでは共通仕様を定めながら、各社が機器に合わせて実装する柔軟性を重視していました。

T-Engineでは、開発用ボード、OS、ソフトウェア開発環境を整備し、OSについては共通のソースコードも提供する形に進みました。この取り組みから生まれたOSがT-Kernelです。[1][2]

<figure class="system-diagram">
  <div class="system-diagram__column"><strong>μITRON</strong></div>
  <div class="system-diagram__column"><strong>T-Kernel</strong></div>
  <div class="system-diagram__column">共通仕様を公開</div>
  <div class="system-diagram__column">共通仕様と基準の実装を提供</div>
  <span aria-hidden="true">↓</span>
  <span aria-hidden="true">↓</span>
  <div class="system-diagram__column">各メーカーによる実装や最適化</div>
  <div class="system-diagram__column">共通の実装を活用し機器に移植</div>
  <figcaption>図1　共通仕様を中心とするμITRONと、共通のソースコードも活用するT-Kernelの基本的な考え方。μITRONにも公開実装はあります。</figcaption>
</figure>

共通の実装があれば、メーカーごとに異なるOSを前提にミドルウェア（OSとアプリケーションの間を支えるソフトウェア）を作り直す手間を抑えられます。ただし、ハードウェアへの移植や動作確認は引き続き必要です。

## 2. 小さな機器向けのμT-Kernel

T-Kernelは当初、メモリー管理ユニット（MMU）を持つ高性能な32ビットCPUなどを想定していました。MMUはアドレス変換やメモリー保護などに用いられるハードウェアです。

従来のμITRONが対象にしていた小規模なマイコンにも、この新しい開発基盤を広げるため、2007年にμT-Kernelの最初の版が公開されました。2013年にはμT-Kernel 2.0が登場し、必要な機能を選びながらT-Kernelの多くの機能を利用できるようになりました。[1]

これはIoT（モノのインターネット）にも適した考え方です。たとえば工場の温度センサーでは、測定、データ処理、通信などの仕事が発生します。小さなマイコンでも、それらを時間的な制約に応じて管理する必要があるためです。

<figure class="system-diagram">
  <div class="system-diagram__column"><strong>工場のセンサー</strong><br>温度・振動などの測定</div>
  <div class="system-diagram__column"><strong>制御機器</strong><br>状態確認・動作制御</div>
  <span aria-hidden="true">↓</span>
  <span aria-hidden="true">↓</span>
  <div class="system-diagram__column">マイコンとRTOS</div>
  <div class="system-diagram__column">マイコンとRTOS</div>
  <span aria-hidden="true">↓</span>
  <span aria-hidden="true">↓</span>
  <div class="system-diagram__row">ネットワークを介した監視・データ収集システム</div>
  <figcaption>図2　IoTの端末側でRTOSを利用する概念例。ネットワーク機能や通信の安全性は別途設計する必要があります。</figcaption>
</figure>

## 3. 2018年、IEEEの国際標準へ

2018年にはμT-Kernel 2.0の仕様をもとに、小規模組込みシステム向けRTOSの国際標準IEEE 2050-2018が制定されました。対象には限られたメモリーしかない機器や、MMUのないシステムなどが含まれます。[3]

翌2019年に公開されたμT-Kernel 3.0は、この規格に準拠したOSです。トロンフォーラムはソースコードや市販の開発用ボードに向けた移植パッケージも公開しています。[1][4]

規格はソフトウェアの共通の約束事であり、μT-Kernel 3.0はそれに準拠するOSの一つです。規格の制定は、あらゆるIoT機器が同じOSを使うことを意味しません。

## 4. 2023年、IEEE Milestoneとして歴史的貢献を評価

2023年には、1984年に始まったTRONリアルタイムOSファミリーの取り組みがIEEE Milestoneに認定されました。[5]

IEEE 2050-2018は技術の標準規格であるのに対し、IEEE Milestoneは歴史的な技術的功績を顕彰する制度です。両者の意味は異なります。

TRONの歴史には、多くの企業や開発者が共通仕様を使い、技術を発展させ、実際の製品に応用してきたという側面があります。パソコン市場だけを見ていては分からない、日本発のコンピュータ技術の広がりです。

[日本のTRON技術史（目次）に戻る](tron-history-series.md)

## 参考資料

1. トロンフォーラム、[リアルタイムOSとμT-Kernel](https://www.tron.org/ja/page-722/rtos01_1/)
2. トロンフォーラム、[At the Start of TRON Forum](https://www.tron.org/blog/2015/03/at-the-start-of-tron-forum/)（2015年）
3. IEEE Standards Association、[IEEE 2050-2018](https://standards.ieee.org/ieee/2050/7178/)（2018年）
4. トロンフォーラム、[μT-Kernel 3.0](https://www.tron.org/ja/page-6100/)、[ソースコードダウンロード](https://www.tron.org/ja/source-code-download/)
5. トロンフォーラム、[TRON Real-Time OS (RTOS) Family recognized as IEEE Milestone](https://www.tron.org/blog/2023/06/press0622/)（2023年6月22日）
