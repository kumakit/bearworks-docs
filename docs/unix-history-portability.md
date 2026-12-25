# なぜUNIXは異なるコンピュータで動いたのか？ ── C言語と設計思想

[UNIXからLinuxへ：目次](unix-history-series.md) / [前回：MulticsとUNIX誕生](unix-history-birth.md)

1969年に生まれたUNIXが、特定のコンピュータ専用OSのままだったら、これほど広く普及することは難しかったでしょう。

UNIXを広げた重要な要素は、OS本体をC言語で記述したことと、プログラムを組み合わせやすいように設計したことでした。

## 1. 機種が変わるとプログラムも変わる

CPUごとに機械語の命令やレジスタなどの仕組みは異なります。あるCPU向けに書いたアセンブリ言語のプログラムを、別のCPUで動かすには書き直す必要がありました。

初期のPDP-7用UNIXもアセンブリ言語で書かれていました。[1]

そこでベル研究所のKen ThompsonはB言語を開発し、Dennis Ritchieはその流れからC言語を作りました。1973年には、UNIXのカーネルが主にCで書き直されました。[1][2]

<figure class="system-diagram">
  <div class="system-diagram__column">
    <strong>アセンブリ言語</strong><br>
    機種Aの命令に合わせた記述<br>↓<br>機種Bでは書き直す
  </div>
  <div class="system-diagram__column">
    <strong>C言語</strong><br>
    共通の考え方でソースを記述<br>↓<br>機種別のコンパイラで変換
  </div>
  <figcaption>図1：機種固有の命令と高水準言語の関係。ハードウェア依存部分は別途移植が必要です。</figcaption>
</figure>

C言語はハードウェアに近い制御を記述できる一方、個々のCPUの命令を直接記述しなくてもアルゴリズムを表現できます。OSの構造を記述する言語として、改良と移植がしやすくなったのです。

## 2. 「移植」はそのまま動くことではない

1970年代後半にはUNIXの移植が実際に進みました。Stephen C. JohnsonとRitchieは1978年にCプログラムとUNIXの移植性について論文を発表し、PDP-11とは異なるInterdata 8/32への移植経験などを報告しました。[3]

重要なのは、機種別のコンパイラを使えば必ず無修正で動くという意味ではないことです。CPUの割り込み処理やメモリ管理、デバイスとの接続方法は機種ごとに異なります。整数やポインタの大きさへの想定が間違っている場合も、コードを修正する必要があります。

機種を変える際に、すべてを作り直すのではなく、共通部分を残して依存部分を修正できることに価値があります。

## 3. 小さなコマンドをつなげる

UNIXにはもう一つ、重要な設計があります。複数のプログラムの入出力をつなぐパイプです。

たとえばログからエラーを含む行だけを取り出し、その件数を調べる場合、シェルでは次のようなコマンドを書けます。

```sh
grep 'ERROR' app.log | wc -l
```

`grep`は指定した文字列に一致する行を取り出し、`wc -l`は行数を数えます。二つのコマンドをつなぐことで、より複雑な処理ができます。

<figure class="system-diagram">
  <div class="system-diagram__row">入力：app.log</div>
  <div class="system-diagram__arrow">↓</div>
  <div class="system-diagram__column">
    <strong>grep</strong><br>ERRORを含む行を抽出
  </div>
  <div class="system-diagram__column">
    <strong>wc -l</strong><br>パイプ経由の行を数える
  </div>
  <div class="system-diagram__row">出力：エラーを含む行の件数</div>
  <figcaption>図2：コマンドを組み合わせたログ分析の概念図。</figcaption>
</figure>

パイプはUNIXの初期から存在したわけではなく、Doug McIlroyの提案を受けて開発が進み、1970年代初期に取り入れられました。[1][4]

一つの巨大なプログラムにすべての機能を盛り込む代わりに、それぞれの役割を持つ道具を組み合わせるという発想は、今日のシェル操作にも受け継がれています。

## 4. 共通化と分岐の両方をもたらした

Cで書かれた移植しやすいOSと、共通の操作体系は、UNIXが大学や研究所、企業へと広がる土台になりました。

ただし共通の出発点があることと、すべての機種で互換性が保証されることは別です。各メーカーが独自の改良を重ねると、システム間の違いも生まれます。

次回はBSDと商用UNIXに分かれた歴史を、DECやSilicon Graphicsのワークステーションを例に見ていきます。

## 参考資料

1. Dennis M. Ritchie (1979), [The Evolution of the Unix Time-sharing System](https://www.nokia.com/bell-labs/about/dennis-m-ritchie/hist.html)
2. Dennis M. Ritchie (1993), [The Development of the C Language](https://www.bell-labs.com/usr/dmr/www/chist.pdf)
3. S. C. Johnson and D. M. Ritchie (1978), [Portability of C Programs and the UNIX System](https://www.tuhs.org/Archive/Documentation/Papers/BSTJ/bstj57-6-2021.pdf)
4. Dennis M. Ritchie and Ken Thompson (1974), [The UNIX Time-Sharing System](https://www.bell-labs.com/usr/dmr/www/cacm.pdf)

次の記事：[BSDと商用UNIXの分岐](unix-history-bsd-commercial.md)
