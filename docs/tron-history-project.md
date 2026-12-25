# 坂村健とTRONプロジェクト ── あらゆる機器にコンピュータが入る未来

[日本のTRON技術史：目次](tron-history-series.md)

## 1984年、パソコンの先にあった構想

1984年には、IBM PCの互換機が広がり始め、パソコンが企業や家庭へ入りつつありました。その時代に日本で始まったTRONプロジェクトは、パソコン用のOSを作ることだけを目指したものではありませんでした。

東京大学の坂村健氏を中心に、大学と企業が協力して、将来のコンピュータの共通仕様を研究する計画が始まりました。TRONは「The Real-time Operating system Nucleus」の略称です。[1][2]

家電や自動車、通信機器などに小さなコンピュータが入り、それらが協調して動作する未来を想定したのです。今ならIoTという言葉で理解しやすい発想ですが、当時はまだインターネットが一般家庭に普及する前でした。

<figure class="system-diagram">
  <div class="system-diagram__column">
    <strong>従来のイメージ</strong>
    <div class="system-diagram__row">人がコンピュータを操作する</div>
    <div class="system-diagram__arrow">↓</div>
    <div class="system-diagram__row">計算・文書・データ処理</div>
  </div>
  <div class="system-diagram__column">
    <strong>TRONが描いた未来</strong>
    <div class="system-diagram__row">生活の中の多数の機器</div>
    <div class="system-diagram__arrow">↕</div>
    <div class="system-diagram__row">組み込みコンピュータが協調</div>
  </div>
  <figcaption>図1：コンピュータを使う場所そのものが変わるという発想（筆者作成の概念図）</figcaption>
</figure>

## TRONは一つのOSではない

TRONはWindowsのような一つのOS製品の名前ではありません。用途に応じたコンピュータの設計を研究し、共通の仕様を作るプロジェクトです。

たとえばITRONは、機器に組み込まれるリアルタイムOSの仕様です。BTRONは人が直接操作するコンピュータ向け、CTRONは通信システム向けの仕様でした。複数の機器が連携する構想も研究され、マイクロプロセッサに関する仕様開発も行われました。[2][3]

<figure class="system-diagram">
  <div class="system-diagram__row"><strong>TRONプロジェクト：用途ごとの共通仕様を設計</strong></div>
  <div class="system-diagram__arrow">↓</div>
  <div class="system-diagram__column">
    <strong>ITRON</strong>
    <div class="system-diagram__row">家電・機器の制御</div>
  </div>
  <div class="system-diagram__column">
    <strong>BTRON / CTRON</strong>
    <div class="system-diagram__row">人の操作 / 通信処理</div>
  </div>
  <div class="system-diagram__row">それぞれの仕様に沿って個別の製品を実装</div>
  <figcaption>図2：TRONの複数の研究分野と仕様・製品の関係（代表例、筆者作成）</figcaption>
</figure>

重要なのは、OSの仕様と実際に動くプログラムを区別することです。ITRONの仕様に従っていても、異なるCPU向けに作られた実行ファイルを無条件で交換できるわけではありません。実装や動作環境の違いが残る一方で、共通の考え方やプログラムインターフェースを共有できれば、製品ごとの開発負担を減らせます。

## なぜリアルタイム性が必要だったのか

文書を編集するとき、画面の表示が一瞬遅れても通常は大きな問題になりません。しかし、機械のセンサーが異常を検知したときには、決められた時間内に制御処理が行われる必要があります。

リアルタイムOSの重要な役割は、単に処理を速くすることではなく、応答時間を予測できるようにすることです。機器の動作に合わせてタスクの優先順位や割り込みへの対応を設計します。こうした技術はパソコンとは別の要求から発展していきました。

## 1989年の実験住宅

プロジェクトの構想は研究室の中だけにとどまりませんでした。1989年12月には東京・六本木でTRON電脳住宅が完成し、翌年に公開されました。住宅内の設備に組み込んだコンピュータをネットワークで接続し、協調させる試みでした。[4]

現代のスマートホームとは通信技術や製品構成が違いますが、個々の機器を独立した道具として扱うのではなく、住宅全体を情報システムとして設計する考え方に通じています。

## 日本発の仕様はどこまで広がったのか

TRONの組み込みリアルタイムOS群は2023年にIEEEマイルストーンとして認定されました。[2] 一方、人が操作するパソコンの市場では別の歴史をたどりました。

同じプロジェクトでありながら、なぜ用途ごとに異なる普及結果になったのでしょうか。OSの技術だけでなく、既存のアプリケーションやメーカー、利用者が形成する市場も重要だったと考えられます。次回はBTRONの挑戦について見ていきます。

## 参考資料

1. トロンフォーラム：[TRON PROJECT](https://www.tron.org/ja/tron-project/)
2. TRON Forum：[IEEE MILESTONE — TRON Real-time Operating System Family, 1984](https://www.tron.org/ieee-milestones/rtos/)
3. TRON Forum：[What is ITRON?](https://www.tron.org/tron-project/itron/)
4. TRON Forum：[IEEE MILESTONE — The Pioneering TRON Intelligent House, 1989](https://www.tron.org/ieee-milestones/house/)

[目次へ](tron-history-series.md) | 次回：[BTRONと国産PC向けOSの挑戦](tron-history-btron.md)
