# 嶋正利とIntel 4004の誕生 ── 電卓から生まれた汎用CPU

[連載目次](cpu-history-series.md) / [前回：ビジコンと電卓開発](cpu-history-busicom.md) / [次回：8080とZ80](cpu-history-8080-z80.md)

1971年、日本の電卓メーカー、ビジコンの製品開発をきっかけに Intel 4004 が登場しました。注目すべきは、電卓の計算速度が上がったことだけではありません。特定の製品のために作るはずだった回路が、プログラム次第で別の製品にも使える部品へと変わったことです。

## 1. 構想を実物にした4人

1969年、ビジコンの嶋正利らが Intel に渡り、電卓用の半導体開発を進めました。当初の構想では多数の専用LSIが必要でした。Intel のテッド・ホフは、共通の演算・制御部分を CPU としてまとめ、個別の処理はプログラムに任せる構成を提案しました。

しかし、構想があればすぐに半導体を製造できるわけではありません。実現には、それぞれ異なる役割が必要でした。

- **テッド・ホフ（Ted Hoff）**：共通CPUを中心とする構成の提案とアーキテクチャ設計。
- **スタン・メイザー（Stan Mazor）**：ホフや嶋と共に命令体系・機能仕様を具体化し、ソフトウェアにも関与。
- **嶋正利（Masatoshi Shima）**：ビジコン側の要求をもとに機能仕様を共同で定義し、1970年以降は CPU の詳細論理設計、シミュレーション、試験プログラム作成にも参加。
- **フェデリコ・ファジン（Federico Faggin）**：1970年に加わり、開発を主導。シリコンゲートMOS技術を用いて論理設計を実際のチップに落とし込み、製品化まで進めました。

役割には重なりがあります。4004は一人の発想だけでも、どちらか一国の技術だけでも完成しませんでした。利用者が求める機能、命令体系、論理回路、半導体の製造技術が組み合わさった成果です。[2][3]

<figure class="system-diagram">
  <div class="system-diagram__column"><strong>ビジコン：嶋</strong><br>電卓の仕様・処理要件<br>論理設計・検証</div>
  <div class="system-diagram__column"><strong>Intel：ホフ・メイザー</strong><br>汎用CPUの構想<br>機能仕様・命令体系</div>
  <span class="system-diagram__arrow" aria-hidden="true">↓ 共同設計 ↓</span>
  <div class="system-diagram__row"><strong>Intel：ファジン</strong><br>開発主導・半導体設計・実装</div>
  <span class="system-diagram__arrow" aria-hidden="true">↓</span>
  <div class="system-diagram__row"><strong>MCS-4チップセット</strong></div>
  <figcaption>図1：利用側の仕様から半導体の製品化まで。主な役割を模式化したもので、実際の作業には重なりがあります。</figcaption>
</figure>

## 2. 4004はコンピュータ全部ではなかった

4004は4ビットCPUで、演算と命令の解読、実行順序の制御などを1個のチップに集約しました。4ビットなら16種類の値を表現でき、十進数字0〜9を1桁ずつ扱う電卓の処理にも適しています。複数桁はプログラムで順次計算できます。

ただし、4004にはプログラム全体を保存するメモリや、まとまった作業データを保持するメモリは内蔵されていません。MCS-4は4種類のチップを組み合わせるシステムでした。[4]

<figure class="system-diagram">
  <div class="system-diagram__column"><strong>4001 ROM</strong><br>命令・定数表<br>256 × 8ビット／個</div>
  <div class="system-diagram__column"><strong>4002 RAM</strong><br>計算途中のデータ<br>320ビット／個</div>
  <span class="system-diagram__arrow" aria-hidden="true">↕ 4本のデータ線 ↕</span>
  <div class="system-diagram__row"><strong>4004 CPU</strong><br>命令の実行・4ビット演算</div>
  <span class="system-diagram__arrow" aria-hidden="true">↕ 入出力制御 ↕</span>
  <div class="system-diagram__column"><strong>4003 シフトレジスタ</strong><br>出力の拡張</div>
  <div class="system-diagram__column"><strong>周辺機器</strong><br>入力キー・印字装置など</div>
  <figcaption>図2：MCS-4の構成と機能。各チップの役割を示す概念図であり、実際の配線図ではありません。</figcaption>
</figure>

ROMに格納された命令をCPUが順番に取り出し、データをRAMに書き込み、周辺機器を制御します。条件に応じて命令の実行先を変えることもできました。4ビットCPUでも命令は8ビット単位で格納され、長い命令は2バイトを使います。

例えば電卓で「12＋34」を計算するには、各桁の値を取り込み、加算し、桁上がりを処理し、結果を印字します。その順序を定めるのがプログラムです。4001は製造時に内容を固定するマスクROMだったので、現代のように利用者が自由に書き換えるわけではありません。それでも、製品ごとにROMの内容や周辺回路を変えながら、同じCPUを使うという開発方法が可能になりました。

## 3. 電卓専用の取引から市場へ

Intelは契約を見直して電卓以外の用途への販売権を取得し、1971年11月15日に MCS-4 の広告を出しました。[1]

4004は一般に、商用化された最初の汎用単一チップCPUとして位置づけられます。ただし同時代には Four-Phase Systems の AL-1 のようなCPU構成用チップや、Texas Instruments の単一チップCPU試作品なども存在しました。「世界初」の意味は、単一チップか、汎用か、商用化されたかによって異なります。[5]

4004の意義は、その称号以上に、電子機器ごとに必要だった論理回路の一部を共通のCPUとプログラムに分離したことにあります。小さなコンピュータを一から設計するのではなく、標準化された部品を組み合わせて作る道が開かれました。

次に登場する8ビットCPUは、さらに広いデータ処理と用途へ向かいます。嶋正利とファジンはこの後も、8080やZ80の歴史に関わっていきます。

## 参考資料

1. [Intel History: Announcing a New Era of Integrated Electronics](https://www.intel.com/content/www/us/en/history/virtual-vault/articles/the-intel-4004.html) — 開発経緯・販売権・一般市場への展開。
2. [Computer History Museum: Oral History Panel of the Intel 4004 Microprocessor, Part I（2006）](https://archive.computerhistory.org/resources/access/text/2012/08/102657974-05-01-acc.pdf) — 当事者証言。
3. [Computer History Museum: Oral History Panel of the Intel 4004 Microprocessor, Part II（2007）](https://archive.computerhistory.org/resources/access/text/2012/04/102658187-05-01-acc.pdf) — 嶋とファジンらの共同開発。
4. [Intel: MCS-4 Micro Computer Set（1971年11月データシート、Bitsavers所蔵）](https://www.bitsavers.org/components/intel/MCS4/MCS4_Data_Sheet_Nov71.pdf) — チップ構成、メモリ容量、命令仕様。
5. [Computer History Museum: Who Invented the Microprocessor?](https://computerhistory.org/blog/who-invented-the-microprocessor/) — 同時期の開発と「世界初」の整理。
