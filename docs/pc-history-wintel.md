# Wintelの時代 ── PCの標準は誰が握ったのか？

[前回の記事](pc-history-compaq-dell.md)では、IBM PC互換機のメーカーが、互換性や販売方法を生かして市場を広げた流れを見ました。

ここでは、PCの部品を作る企業、OSを提供する企業、完成品を販売する企業の関係を考えます。

## 1. MicrosoftはIBM以外にもOSを提供できた

1981年にIBM PCが登場したとき、IBMはIntelの8088とMicrosoftが供給するOSを採用しました。

MicrosoftはIBM向けにPC DOSを提供しましたが、他社向けにもMS-DOSをライセンスする権利を保持していました。互換機メーカーはIBMとは別にMicrosoftからOSを調達できたのです。[1]

<figure class="system-diagram">
  <div class="system-diagram__row"><strong>共通のPCプラットフォーム</strong><br>対応するCPUとOS・アプリケーション</div>
  <span class="system-diagram__arrow" aria-hidden="true">↓</span>
  <div class="system-diagram__column"><strong>IBM PC</strong><br>Intel CPU・PC DOS</div>
  <div class="system-diagram__column"><strong>互換機メーカー</strong><br>対応CPU・MS-DOS</div>
  <div class="system-diagram__row">利用者は、ソフトウェア資産を生かしながら機種を選べる</div>
  <figcaption>図1　IBMと互換機メーカーが、共通性のある部品・OSを利用する産業構造。BIOSや周辺機器など、互換性の条件も別途必要になる。</figcaption>
</figure>

PCの販売先が増えるほど、OSをライセンスする機会も増えます。完成品のメーカーがどこであるかにかかわらず、CPUやOSのサプライヤーには事業拡大の機会が生まれます。

## 2. Windowsへの移行が共通基盤を強めた

1990年にはWindows 3.0、1995年8月にはWindows 95が登場しました。[2][3]

Windows 3.0はMS-DOSの上で動作し、従来のDOS用ソフトも利用しながら、画面・アイコン・マウスによる操作やWindows用ソフトウェアへ移行する道を提供しました。

Windows 95では、Windows向けのアプリケーションの利用がさらに広がります。Microsoftの1996年度の年次報告書にも、Windows 95と関連する開発ツール・アプリケーションの販売が記録されています。[3]

ここで大切なのは、CPUの命令体系だけではなく、OSの機能やアプリケーションの実行環境にも共通性が生まれたことです。

## 3. Wintelという水平分業

WindowsとIntelを組み合わせたPCの産業構造は、一般に**Wintel（ウィンテル）**と呼ばれます。これは特定の製品名や技術規格ではなく、PC産業を説明するための呼称です。[4]

<figure class="system-diagram">
  <div class="system-diagram__row"><strong>アプリケーション開発会社</strong><br>文書作成・表計算・ゲーム</div>
  <span class="system-diagram__arrow" aria-hidden="true">↓</span>
  <div class="system-diagram__column"><strong>OS</strong><br>Windowsの実行環境</div>
  <div class="system-diagram__column"><strong>CPU</strong><br>x86の命令体系</div>
  <span aria-hidden="true">↓</span>
  <span aria-hidden="true">↓</span>
  <div class="system-diagram__column">完成品メーカーA<br>筐体・部品構成・販売</div>
  <div class="system-diagram__column">完成品メーカーB<br>筐体・部品構成・販売</div>
  <figcaption>図2　異なる企業がそれぞれの役割を担う水平分業の概念図。OS・CPU・完成品・アプリケーションは別々の市場でもある。</figcaption>
</figure>

共通基盤といっても、競争がなくなったわけではありません。例えばAMDは1991年にx86互換のAm386を投入しており、当時の年次報告書にも販売実績とIntelとの競争が述べられています。[5]

IBMも1987年のPS/2で、独自の拡張バスであるMicro Channel Architecture（MCA）を採用するモデルを投入しました。[6] それまでの規格では不足していた転送能力の改善などを図ったものです。しかし既存の周辺機器を利用できることも、ユーザーにとって重要な価値でした。

## 4. 完成品メーカーには、何が残されたのか？

共通のCPUやOSを使っても、PCそのものが同じ製品になるわけではありません。メーカーは品質、筐体、冷却、販売、保守などで差別化できます。

ただし、同じソフトが利用できる製品が増えると、価格やスペックの比較も容易になります。OSやCPUの供給企業には複数メーカーへ販売する機会がある一方、完成品メーカーには価格競争の圧力が強まると考えられます。

これは産業構造からの考察であり、どの企業も同じ利益率だったという意味ではありません。次回は、こうした市場で持ち運びやすさという独自価値を追求した[日本のノートPC](pc-history-japan-notebooks.md)を見ていきます。

[連載目次](pc-history-series.md)

## 参考資料

1. Computer History Museum、[Fifty Years of the Personal Computer Operating System](https://computerhistory.org/blog/fifty-years-of-the-personal-computer-operating-system/)。MicrosoftのOSライセンス権。
2. Microsoft、[The History of Microsoft - 1990](https://learn.microsoft.com/en-us/shows/history/history-of-microsoft-1990)。Windows 3.0の時代。
3. Microsoft（1996年）、[Annual Report: Management's Discussion and Analysis](https://www.microsoft.com/investor/reports/ar96/financials/md.htm)。Windows 95と関連製品の販売。
4. Computer History Museum、[Game On](https://computerhistory.org/blog/game-on/)。PC互換機とWintelプラットフォームの発展。
5. AMD（1994年提出）、[1993 Annual Report](https://ir.amd.com/financial-information/sec-filings/content/0000891618-94-000068/EX-13.txt)。Am386の1991年投入とx86市場。
6. IBM、[The PS/2](https://www.ibm.com/history/ps-2)。MCAの特徴とPCの拡張規格。
