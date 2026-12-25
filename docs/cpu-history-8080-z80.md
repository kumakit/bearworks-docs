# 8080・Z80とマイコン時代 ── 自分でプログラムを動かすコンピュータへ

[連載目次](cpu-history-series.md) ／ [前回：Intel 4004](cpu-history-4004.md)

前回の4004は、日本の電卓メーカー、ビジコン向けの開発から生まれた4ビットCPUでした。次の時代には8ビットCPUが登場し、機器の制御だけでなく、利用者自身がプログラムを作る小型コンピュータへと用途が広がります。

## 1. 8008は電卓とは別の計画から生まれた

1972年にIntelが発売した8008は、4004を単純に8ビット化した製品ではありません。米国のComputer Terminal Corporation（CTC、後のDatapoint）向けの開発が出発点でした。[1][2]

8ビットとは、CPUが基本的な演算やデータ転送に扱う単位の大きさを表します。たとえば8ビットなら、一つの単位で256通りの値を表現でき、数値だけでなく文字の処理にも利用しやすくなります。

ただし、8ビットだから扱えるメモリが256バイトしかない、という意味ではありません。データの幅と、メモリ上の場所を指定するアドレスの幅は別です。

<figure class="system-diagram">
  <div class="system-diagram__column"><strong>ビジコンの電卓向け開発</strong><br>10進数の計算など</div>
  <div class="system-diagram__column"><strong>CTCの端末向け開発</strong><br>文字やデータを扱う処理など</div>
  <span aria-hidden="true">↓</span>
  <span aria-hidden="true">↓</span>
  <div class="system-diagram__column"><strong>4004（1971年）</strong><br>4ビットCPU</div>
  <div class="system-diagram__column"><strong>8008（1972年）</strong><br>8ビットCPU</div>
  <figcaption>図1　二つのマイクロプロセッサの開発の出発点。4004と8008は異なる顧客向けの計画から生まれた。</figcaption>
</figure>

## 2. 8080、個人がコンピュータを組み立てる時代へ

Intelは8008利用者からの意見を踏まえ、1974年に8ビットCPUの8080を発売しました。アドレス指定可能なメモリは8008の16KBから64KBへ広がり、より大きなプログラムを扱えるようになりました。[2][3]

ここでいうCPUは、プログラムの命令を実行する部品です。それだけでコンピュータ全体ができるわけではなく、メモリや入出力の仕組みも必要です。

8080を採用した代表的な小型コンピュータがMITSの**Altair 8800**です。1975年1月号の米国の雑誌『Popular Electronics』で紹介された組立キットは、電子工作の愛好家が手にできるコンピュータとなりました。[4]

当初の基本機はスイッチで入力し、ランプで結果を確認するものでした。やがてBASICというプログラミング言語の処理系も提供され、利用者はより人間に近い表現でプログラムを書けるようになります。

ハードウェアを購入した後に、異なるソフトウェアを使って新しい用途を増やせる。電卓からマイコンの時代へ移ったことで、この可能性が個人にも開かれました。

## 3. Z80は互換性を利用して用途を広げた

1976年、ZilogはZ80を登場させました。[9]これは8080Aで定義された命令を実行できるようにしつつ、追加の命令や機能を持たせた8ビットCPUです。[5]

例えばメモリ上のまとまったデータを転送したり、検索したりする命令が追加されました。

<figure class="system-diagram">
  <div class="system-diagram__row"><strong>8080A向けの既存プログラム</strong></div>
  <span class="system-diagram__arrow" aria-hidden="true">↓</span>
  <div class="system-diagram__row"><strong>Z80の命令体系</strong></div>
  <div class="system-diagram__column">8080Aの定義済み命令<br>既存資産を活用する土台</div>
  <div class="system-diagram__column">Z80の追加命令<br>新しい機能を利用する余地</div>
  <figcaption>図2　Z80の命令体系の概念。既存の命令を継承しながら、追加機能を提供する。</figcaption>
</figure>

!!! note "互換性と、部品をそのまま交換できることは別"
    Z80の端子配置や電気的な接続は8080と同じではありません。また、命令の互換性があっても、入出力機器やメモリ配置、タイミングに依存するプログラムまで無条件に動作するとは限りません。[6]

## 4. 日本の技術者とマイコンの普及

ビジコンで4004の共同開発に参加した嶋正利は、その後Intelで8080の開発に関わり、1975年にZilogへ移ってZ80などの開発に取り組みました。[7]

日本との関係は開発だけではありません。1978年にシャープはZ80を搭載したMZ-80Kを製品化しました。画面とキーボードなどを備え、カセットテープからBASICを読み込んで利用できる半完成キットでした。[8]

8ビットCPUは主記憶容量や処理性能の制約を持ちながらも、小さなコンピュータを手にする人を増やしました。CPUを作る企業だけでなく、メモリや周辺装置、コンピュータ本体、そしてソフトウェアを作る企業も関わる産業が育っていったのです。

次回の「[x86の誕生](cpu-history-x86.md)」では、さらに大きなデータとアドレス空間を扱う16ビットへの移行と、現在まで続く命令体系の歴史を見ていきます。

## 参考資料

1. Intel、[The Intel 8008](https://www.intel.com/content/www/us/en/history/virtual-vault/articles/the-8008.html)。CTC向けの開発、8008と4004の出発点。
2. Intel、[Microprocessor Quick Reference Guide](https://www.intel.com/pressroom/kits/quickreffam.htm)。8008と8080の発売年月、アドレス可能なメモリ容量。
3. Intel、[50 Years Ago: Celebrating the Influential Intel 8080](https://www.intel.com/content/www/us/en/newsroom/news/50-years-ago-the-influential-intel-8080.html)。8008の利用者の意見と8080の開発。
4. Computer History Museum、[1975: Timeline of Computer History](https://www.computerhistory.org/timeline/1975/)。Altair 8800とBASICの展開。
5. Zilog、[Z80 CPU User Manual](https://www.zilog.com/docs/z80/um0080.pdf#page=46)。8080Aとの命令互換性と追加命令。
6. Zilog（1981年）、[Microprocessor Applications Reference Book](https://bitsavers.computerhistory.org/components/zilog/1981_Zilog_Microprocessor_Applications_Reference_Book_Volume_1.pdf#page=68)。8080との端子配置の相違。
7. 情報処理学会 コンピュータ博物館、[嶋 正利](https://museum.ipsj.or.jp/pioneer/shima.html)。4004、8080、Z80開発への関与。
8. 情報処理学会 コンピュータ博物館、[MZ-80K](https://museum.ipsj.or.jp/heritage/mz80k.html)。日本でのZ80採用機、半完成キットとBASICの利用。
9. Computer History Museum、[1976: Timeline of Computer History](https://www.computerhistory.org/timeline/1976/)。Z80の登場。
