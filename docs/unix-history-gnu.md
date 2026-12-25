# GNUとフリーソフトウェア運動

[UNIXからLinuxへ・目次](unix-history-series.md) ｜ [前回：BSDと商用UNIX](unix-history-bsd-commercial.md)

UNIXの使いやすい開発環境は研究機関や企業に広がりました。しかし、ソフトウェアを利用できることと、その中身を調べたり、改変したものを配布できたりすることは同じではありません。

1980年代、UNIXに似た環境を、利用者が自由に扱えるソフトウェアだけで構築しようとするプロジェクトが生まれました。GNUです。

## 1. 1983年、GNUの構想が発表された

1983年9月27日、リチャード・ストールマンは自由に利用・改変・配布できるUNIX互換のシステムを開発する構想を発表しました。GNUは再帰的な略称で、GNU's Not Unix（GNUはUNIXではない）を意味します。1984年から開発が始まりました。[1][2]

UNIXの便利な操作方法やプログラムの考え方を活用する一方、既存のUNIX製品そのものを配布するのではなく、新たな自由な実装を作るという計画でした。

1985年にはフリーソフトウェア財団（FSF）が設立され、開発や利用者の自由を支える活動が進められました。[6]

## 2. 「無料」と「自由」は違う

GNUのいうフリーソフトウェアは、単に無料で入手できるソフトウェアではありません。利用者が次のような自由を持つことを重視します。[3]

- 目的を問わずプログラムを実行する。
- 仕組みを調べ、自分の目的に合うよう改変する。
- コピーを再配布する。
- 改変した版を他の人にも配布する。

プログラムの中身を調べ、改変するにはソースコードへのアクセスが欠かせません。

<figure class="system-diagram">
  <div class="system-diagram__column"><strong>無料だが改変・再配布不可</strong></div>
  <div class="system-diagram__column"><strong>フリーソフトウェア</strong></div>
  <div class="system-diagram__column">費用なしで実行できる<br>他の利用方法は制限される</div>
  <div class="system-diagram__column">実行・調査・改変・再配布が可能<br>配布時のライセンス条件は守る</div>
  <figcaption>図1　価格と利用者の自由は異なる概念。フリーソフトウェアを有償で提供することも可能。</figcaption>
</figure>

1989年には、GNU General Public License（GPL）の第1版が生まれました。GPLは著作権を放棄するのではなく、著作権を利用して受取人の自由を守る仕組みです。GPLの対象となる改変版を配布する際には、対応するソースコードや同じライセンス条件など、所定の要件を満たす必要があります。[4]

社内だけでコードを改変して利用したというだけで、一般公開が義務づけられるわけではありません。また、自由なソフトウェアと商用サービスは両立します。

## 3. OSを作るためには何が必要か

パソコンにOSを導入すると、ファイルを操作したり、プログラムを書いて実行したりできます。これらには、CPUやメモリを管理するカーネルだけでなく、さまざまなソフトウェアが必要です。

GNUではCなどのプログラムを機械が実行できる形へ変換するGCC、コマンドを操作するシェルのBash、テキスト編集のGNU Emacsなどが整備されました。[2][5]

<figure class="system-diagram">
  <div class="system-diagram__row"><strong>利用者・開発者</strong></div>
  <span class="system-diagram__arrow" aria-hidden="true">↓</span>
  <div class="system-diagram__column">GCC<br>プログラムの開発</div>
  <div class="system-diagram__column">シェル・各種コマンド<br>日常の操作</div>
  <div class="system-diagram__row">ライブラリなど</div>
  <span class="system-diagram__arrow" aria-hidden="true">↓</span>
  <div class="system-diagram__row">カーネル<br>CPU・メモリ・装置の管理</div>
  <figcaption>図2　OSとして使う環境を構成する要素。すべての部品をGNUが最初から開発したという意味ではない。</figcaption>
</figure>

1991年までに多くの主要な要素が用意されていましたが、GNUが開発していたカーネルHurdはまだ実用段階に達していませんでした。[5]

## 4. 別のプロジェクトと結びつく

GNUの活動は、一つの企業がすべての部品を提供するのとは異なる形で、OSの構成要素を積み上げていきました。利用者や開発者が、同じソフトウェアを別の環境へ移したり、その機能を改良したりできることにも価値があります。

その一方、フィンランドでは1991年に別のカーネルの開発が始まっていました。次回は、Linus Torvaldsが作ったLinuxがGNUのソフトウェアなどと組み合わされ、実用的なOSへ発展する過程を見ていきます。

[次回：Linus TorvaldsとLinuxカーネル](unix-history-linux-kernel.md)

## 参考資料

1. Richard Stallman (1983)、[The Initial Announcement of the GNU Operating System（GNU公式書籍収録）](https://www.gnu.org/doc/Press-use/fsfs3.pdf#page=38)
2. GNU、[GNU Project（GCCマニュアル）](https://gcc.gnu.org/onlinedocs/gcc/GNU-Project.html)
3. GNU、[The Free Software Definition（GNU公式書籍収録）](https://www.gnu.org/philosophy/fsfs2/scrap1.pdf#page=15)
4. GNU、[Free Software, Free Society（GPL成立史の章）](https://www.gnu.org/doc/Press-use/fsfs3.pdf#page=182)
5. GNU、[Linux and the GNU System（GNUマニュアル付録G）](https://www.gnu.org/software/ccd2cue/manual/ccd2cue.pdf#page=93)
6. Free Software Foundation、[What is free software?](https://static.fsf.org/common/what-is-fs-new.pdf) — 財団の設立と運動の目的。
