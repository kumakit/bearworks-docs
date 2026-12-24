# 国産大型コンピュータの誕生 ── 3社が共同開発したFONTAC

これまで[IBMメインフレームの技術史](ibm-mainframe-series.md)をたどり、1960年代から現代まで、企業の基幹システムを支えてきた技術を見てきました。

では、同じ時代の日本では、どのようなコンピュータが作られていたのでしょうか。

1964年、富士通・沖電気・日本電気の3社は、大型コンピュータのFONTAC（フォンタック）を完成させました。この共同開発を出発点に、日本のメインフレーム産業が直面した課題を見ていきます。

## 1. 日本にも、コンピュータ開発の蓄積があった

1950年代には、日本の企業や研究機関もさまざまな方式のコンピュータを開発していました。

例えば1956年には、富士通がリレー式の商用科学計算機FACOM 128Aを納入し、電気試験所（ETL）がトランジスタ式計算機ETL Mark IIIを完成させています。[1]

リレーは電磁石で接点を動かすスイッチです。トランジスタは半導体によって電気信号を制御できるため、機械式の接点を動かさずに演算回路を構成できます。

日本の技術者たちは、こうした異なる方式を試しながら、計算機の実用化を進めていたのです。

しかし、企業や研究機関が大規模な計算を行うための大型コンピュータでは、輸入機の存在感が大きくなっていました。自国で大型機を設計し、製造できる技術を持つことが、日本の産業政策上の課題になりました。[2][3]

## 2. 1962年、民間3社による共同開発が始まる

1962年7月、当時の通商産業省（通産省）の支援を受けて、富士通信機製造（現在の富士通）、沖電気工業、日本電気（NEC）の3社が電子計算機技術研究組合を発足させました。[2][3]

これがFONTACプロジェクトです。

FONTACという名称は、Fujitsu、Oki、Nippondenkiという参加企業の名前と、Triple Allied Computer（3社連合のコンピュータ）を組み合わせたものです。

3社が同じ装置をそれぞれ開発するのではなく、一つのシステムを構成する役割を分担しました。国立科学博物館の技術系統化調査報告によれば、次のような担当でした。[3]

<figure class="system-diagram">
  <div class="system-diagram__row"><strong>通商産業省</strong><br>大型機の国産開発を助成</div>
  <span class="system-diagram__arrow" aria-hidden="true">↓</span>
  <div class="system-diagram__row"><strong>富士通</strong><br>FONTAC Central（主計算機）</div>
  <span aria-hidden="true">↕</span>
  <span aria-hidden="true">↕</span>
  <div class="system-diagram__column"><strong>日本電気</strong><br>FONTAC Sub I<br>磁気テープ装置など</div>
  <div class="system-diagram__column"><strong>沖電気</strong><br>FONTAC Sub II<br>カード読取装置やプリンタなど</div>
  <figcaption>図1　FONTACの開発分担と主計算機・衛星計算機の関係を簡略化した概念図。</figcaption>
</figure>

### 主計算機と衛星計算機を分ける意味

演算装置が高速に計算できても、カードからデータを読み取ったり、結果をプリンタに出力したりする装置との速度差は大きくなります。

例えば、企業内の複数部署から集めたデータを集計するとき、主計算機が入力機器の都合ですべての処理を待つ構成では、貴重な計算能力を十分に活用できません。

FONTACでは、大規模な計算を担当する主計算機と、入出力を支える衛星計算機を密接に接続し、記憶装置間で直接データを受け渡す構成を取りました。[2][3]

また、主計算機には複数の処理を扱うための記憶保護や割り込み機構が備わっていました。構成部品を高速にするだけでなく、システム全体として仕事を効率よく進める設計だったのです。

## 3. 同じ1964年、IBMもSystem/360を発表

FONTACの開発が進んでいたころ、米国IBMでは別の大規模開発が進行していました。

1964年4月7日、IBMはSystem/360を発表。性能や用途の異なる機種を、共通のアーキテクチャに基づく製品群にまとめました。[4]

同年11月、日本ではFONTACが完成します。[2]

<figure class="system-diagram">
  <div class="system-diagram__column"><strong>日本</strong></div>
  <div class="system-diagram__column"><strong>米国・IBM</strong></div>
  <div class="system-diagram__row"><strong>1962年</strong></div>
  <div class="system-diagram__column">FONTACの共同開発開始</div>
  <div class="system-diagram__column">次世代コンピュータの開発中</div>
  <div class="system-diagram__row"><strong>1964年</strong></div>
  <div class="system-diagram__column">11月：FONTAC完成</div>
  <div class="system-diagram__column">4月：System/360発表</div>
  <div class="system-diagram__row"><strong>1966年</strong><br>富士通FACOM 230-50の商用稼働</div>
  <figcaption>図2　FONTACとSystem/360を同じ時間軸上で比較したもの。両者の開発は並行して進んでいた。</figcaption>
</figure>

ここで注意したいのは、FONTACがSystem/360の発表を受けて始まったプロジェクトではないことです。1962年の国産大型機開発構想では、当時のIBM 7040・7044やUNIVAC IIIなどが競争対象とされていました。[3]

また、FONTACとSystem/360は同じ設計上の課題に取り組んだ機械ではありません。

FONTACには大型機を国産化するという目標がありました。一方、IBMのSystem/360は異なる性能や用途を持つ複数機種に共通した命令体系を採用し、ソフトウェアを引き継げる製品系列を確立することを重視しました。

国立科学博物館の調査報告でも、FONTACの課題として、ハードウェア中心の開発で、事務計算やソフトウェア、機種間の共通設計への配慮が十分でなかった点を指摘しています。[3]

## 4. 共同開発の成果が企業の基幹業務に届く

FONTACの成果は、研究用の装置だけで終わりませんでした。

主計算機を担当した富士通は、その技術を発展させてFACOM 230-50を商用化しました。

1号機は1965年に労働省の労働市場センターのデータ通信システムに採用され、翌1966年に稼働。さらに日本通運の輸送管理や第一銀行のオンライン預金処理にも使用されました。[5]

1968年に稼働した全国地方銀行協会のデータ通信システムでは、62行の4,000店を超える店舗間を結ぶ仕組みにもFACOM 230-50が活用されています。[5]

こうした用途から、当時の大型コンピュータは大規模な科学技術計算だけでなく、離れた拠点同士で情報をやりとりする社会インフラへも役割を広げていったことが分かります。

研究開発で獲得した技術が、輸送、雇用、金融などの実際の業務に使われる段階に進んだのです。

## 5. 次の課題は、互換性とソフトウェア

FONTACは、国産大型コンピュータの技術基盤を築いた重要な共同開発でした。

しかし、一台の高性能なコンピュータを作ることと、利用者が長い期間使い続けられる製品系列を育てることは別の問題です。

ハードウェアを更新したときに、それまでに作った業務プログラムやデータを引き継げるのか。この問いは、先に見てきたIBMのSystem/360にも通じています。

次回の「[IBM互換機への挑戦](japan-mainframe-m-series.md)」では、日本のメーカーが欠かせなくなったソフトウェア互換性にどのように向き合ったのかを見ていきます。

[日本のメインフレーム技術史の目次へ戻る](japan-mainframe-series.md)

## 参考資料

1. 情報処理学会コンピュータ博物館、[黎明期のコンピュータ](https://museum.ipsj.or.jp/computer/dawn/index.html)。1950年代の国内計算機開発の年表。
2. 情報処理学会コンピュータ博物館、[FONTAC](https://museum.ipsj.or.jp/computer/main/0005.html)。FONTACの開発背景、完成時期、システム構成。
3. 山田昭彦（2002年）、国立科学博物館技術の系統化調査報告、[コンピュータ開発史概要と資料保存状況について](https://sts.kahaku.go.jp/albums/abm.php?d=3277&f=abm00011039.pdf&n=006.pdf#page=16)。FONTACの開発目標、3社の具体的な分担、成果と課題。
4. IBM、[The IBM System/360](https://www.ibm.com/history/system-360)。System/360の発表時期と単一アーキテクチャによる製品系列。
5. 富士通バーチャル博物館、[FACOM 230-50（1966年）](https://global.fujitsu/ja-jp/about/corporate/museum/products/products/computer-mainframe-facom230-50)。FONTACからの技術継承と商用システムでの採用事例。
