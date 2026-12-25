# ITRONはなぜ組込み機器に広がったのか？ ── 小さなコンピュータに必要なOS

[日本のTRON技術史（目次）](tron-history-series.md)の[前回](tron-history-btron.md)では、パソコン向けのBTRONの取り組みを見ました。

TRONの歴史をパソコンの市場だけで考えると、見落とすことがあります。家庭の洗濯機やプリンター、工場の機械などにもコンピュータが組み込まれており、そこで使うOSの仕様としてITRONが広がったのです。

## 1. 組込み機器では速さよりも間に合うことが重要

たとえば洗濯機の内部では、モーターの制御、水位の確認、操作パネルの表示など、複数の仕事を同時にこなす必要があります。こうした役割を持つ小型のコンピュータをマイコンと呼びます。

モーターの状態を確認する処理が一定の時間内に終わらなければならないとき、操作パネルの表示処理に長い時間を取られていては困ります。

そこで使われるのがリアルタイムOS（RTOS）です。処理の時間的な制約を満たすために、複数の処理（タスク）の実行順序などを管理します。[1]

<figure class="system-diagram">
  <div class="system-diagram__row"><strong>洗濯機のマイコンで動く処理（例）</strong></div>
  <span class="system-diagram__arrow" aria-hidden="true">↓</span>
  <div class="system-diagram__column"><strong>高い優先度</strong><br>モーターの状態確認</div>
  <div class="system-diagram__column"><strong>低い優先度</strong><br>パネル表示の更新</div>
  <span aria-hidden="true">↓</span>
  <span aria-hidden="true">↓</span>
  <div class="system-diagram__row">RTOSが実行可能なタスクの優先度などに基づき処理を選択</div>
  <figcaption>図1　優先度に基づくタスク管理の概念。実際の優先度や期限は製品の設計によって異なります。</figcaption>
</figure>

リアルタイム性は、平均の処理速度の高さと同じではありません。またRTOSを使うだけで時間制約や安全性が保証されるわけではなく、機器全体の設計、負荷の見積もり、異常時の対応、検証が必要です。

## 2. ITRONは小さなマイコンにも使えるようにした

1984年に始まったTRONプロジェクトでは、機器を制御するためのOSの仕様を検討し、1987年に最初のITRON1仕様をまとめました。[2]

1989年には、小規模な8〜16ビットのマイコン向けに機能を絞ったμITRON仕様（Ver. 2.0）と、32ビットクラスのプロセッサを想定したITRON2仕様が公開されました。1993年には、小型から比較的大きなマイコンまでに対応できるμITRON3.0仕様が公開されます。[2]

当時の組込み機器は、使えるメモリや計算能力が限られていました。大量生産する家電では部品コストも重要です。不要な機能を省き、機器に合ったOSを作れることは大きな利点でした。

## 3. 一つのOS製品ではなく、共通の仕様

ITRONは特定の企業が製造する一つのOS製品ではありません。OSの中核であるカーネルをどのような機能・インターフェースで利用できるかを定めた仕様です。

各社はこの仕様をもとに、自分たちのマイコンに向いたカーネルを開発できます。ITRONは当初、プロセッサに合わせた実装を可能にする「弱い標準化」を重視しました。[2]

<figure class="system-diagram">
  <div class="system-diagram__row"><strong>共通のITRON仕様</strong><br>タスク管理・同期などのインターフェース</div>
  <span class="system-diagram__arrow" aria-hidden="true">↓</span>
  <div class="system-diagram__column">A社のカーネル実装</div>
  <div class="system-diagram__column">B社のカーネル実装</div>
  <span aria-hidden="true">↓</span>
  <span aria-hidden="true">↓</span>
  <div class="system-diagram__column">マイコンAに合わせて最適化</div>
  <div class="system-diagram__column">マイコンBに合わせて最適化</div>
  <figcaption>図2　共通仕様と個別実装を分ける考え方。機能選択やハードウェア依存部分は実装により異なります。</figcaption>
</figure>

一方、実装による違いがあるため、機器を変えても同じアプリケーションが必ず動くとは限りません。1999年のμITRON4.0では、互換性を高めるために、厳密に規定された共通機能セット「スタンダードプロファイル」を設けました。[2][3]

機器に合わせた最適化の自由と、ソフトウェアを使い回せることの両立が課題だったのです。

## 4. 普段は意識しないOSとして広がった

トロンフォーラムは、ITRON仕様のカーネルの適用例として家電、カーナビ、プリンター、工場の制御機器などを挙げています。市販される実装だけでなく、企業の内部で独自に開発した実装もあります。[2]

組込みOSの成功は、そのOSの名前が利用者に知られているかどうかだけでは測れません。多くの企業が共通仕様を利用でき、異なる機器の開発に活用できることにも価値があります。

次回は、開発環境の共通化やIoTへの対応を進めた[T-Kernelと国際標準化](tron-history-tkernel.md)を見ます。

## 参考資料

1. トロンフォーラム、[リアルタイムOSとμT-Kernel](https://www.tron.org/ja/page-722/rtos01_1/)
2. トロンフォーラム、[ITRONとは？](https://www.tron.org/ja/tron-project/itron/)
3. トロンフォーラム、[μITRON 4.0 Specification Ver. 4.03.00](https://www.tron.org/wp-content/themes/dp-magjam/pdf/specifications/en_US/TEF024-S001-04.03.00_en.pdf)
