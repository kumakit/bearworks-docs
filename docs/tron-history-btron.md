# BTRONと国産PC向けOSの挑戦 ── コンピュータを使う体験をどう変えるか

[日本のTRON技術史：目次](tron-history-series.md)

## 日本語の使いやすさもOSから考える

1980年代、日本でもパソコンが急速に普及し始めました。しかし、多くの漢字を扱い、日本語の文章を書き、図や資料を整理する環境を整えることは、当時のコンピュータにとって容易ではありませんでした。

TRONプロジェクトの中で、人が直接操作するコンピュータの環境を研究したのがBTRONです。1989年の教育向けBTRONに関する論文では、メーカー間で人とコンピュータの操作方式を共通化すること、アプリケーション間のデータや操作の互換性、多種類の文字集合への対応が目標として示されています。[1]

単に外国製OSを日本製に置き換えるのではなく、日常的なコンピュータの使い方を見直すことが研究の中心でした。

## 実身と仮身という情報管理

BTRONの特徴的な考え方に、実身（じっしん）と仮身（かしん）があります。実身は文書などのデータそのもの、仮身はそのデータを参照する情報です。たとえば一つの会議資料を、プロジェクトのメモと会議記録の両方から参照できます。仮身を文書や図の中に組み込めることも特徴です。[2]

<figure class="system-diagram">
  <div class="system-diagram__column">
    <strong>プロジェクトメモ</strong>
    <div class="system-diagram__row">仮身：会議資料</div>
  </div>
  <div class="system-diagram__column">
    <strong>会議記録</strong>
    <div class="system-diagram__row">仮身：会議資料</div>
  </div>
  <div class="system-diagram__arrow">↓ 同じデータを参照 ↓</div>
  <div class="system-diagram__row"><strong>実身：会議資料の本体</strong></div>
  <figcaption>図1：複数の文書から一つの実身を参照する仕組み（筆者作成）</figcaption>
</figure>

今日でいえばリンクを使った情報整理に似ています。ただしWebにおけるURLの仕組みと同一ではありません。BTRONでは情報を関連付けて管理することが、デスクトップでの基本的な操作に組み込まれていました。

## 教育用パソコンと日米の通商問題

1980年代後半、学校教育向けパソコンにBTRON仕様を採用する構想が進みました。学校を通じて共通の操作環境を普及させる可能性があった一方で、米国側は日本の公的調達で他のOSを使う製品が不利になることを懸念しました。

1989年6月の国会答弁では、米通商代表部（USTR）との間でTRON仕様が米国製OSなどを排除するとの認識が問題になり、専門家会合で説明したことが報告されています。[3] 米国国際貿易委員会の同年の資料も、日本市場への参入をめぐる懸念としてTRONを取り上げています。[4]

結果としてBTRONが学校用パソコンの全国的な統一規格になることはありませんでした。しかし、通商問題だけですべてが決まったと断定することはできません。

新しいOSが市場で普及するには、メーカーが機器を作るだけでなく、教材やアプリケーションがそろい、教員や利用者が扱えることも必要です。既存のパソコンやソフトウェアが残る環境では、互換性や移行の負担も重要になります。

<figure class="system-diagram">
  <div class="system-diagram__column">
    <strong>技術の魅力</strong>
    <div class="system-diagram__row">日本語・多文字</div>
    <div class="system-diagram__row">統一操作・情報の関連付け</div>
  </div>
  <div class="system-diagram__column">
    <strong>普及の条件</strong>
    <div class="system-diagram__row">アプリ・教材・既存資産</div>
    <div class="system-diagram__row">調達・供給・利用者の習熟</div>
  </div>
  <div class="system-diagram__arrow">↓ 両方が必要 ↓</div>
  <div class="system-diagram__row">継続して利用されるPC環境</div>
  <figcaption>図2：優れたOS仕様を作ることと、広く利用されることの間には別の課題がある（筆者作成の整理）</figcaption>
</figure>

## 超漢字へ受け継がれた設計

BTRON仕様の製品開発自体が終わったわけではありません。パーソナルメディアは1991年にノート型パソコン「1B/note」を発売し、後にBTRON仕様のOSを使った「超漢字」シリーズを展開しました。2001年発売の超漢字3では17万字以上の文字を備え、人名の異体字や古い文献に現れる文字などの取り扱いを重視していました。[5]

文字コード、入力手段、フォント、ファイル管理まで一貫して文字を使えるようにする発想には、今日の人名マスターや行政システムの文字処理を考えるうえでも参考になる点があります。

## PC市場と組み込み市場の違い

BTRONはPC用OSの主流にはなりませんでしたが、それはTRON全体の失敗を意味しません。TRONはそもそも複数の用途を対象とするプロジェクトでした。

次回は、PCとは異なる普及条件を持ち、機器の内部へ広がったITRONを取り上げます。

## 参考資料

1. 1989年の論文：[Educational aspects of BTRON](https://doi.org/10.1016/S0167-9287(89)80013-5)
2. パーソナルメディア：[超漢字ウェブコンバータ プレスリリース（2001年）](https://download.personal-media.co.jp/press/ckcv/010426ckcvpress.html)
3. 国立国会図書館・国会会議録：[第114回国会 衆議院 商工委員会 第7号（1989年6月14日）](https://kokkai.ndl.go.jp/simple/detail?minId=111404461X00719890614)
4. United States International Trade Commission：[International Economic Review, October 1989](https://www.usitc.gov/publications/ier/ier_1989_10.pdf#page=9)
5. パーソナルメディア：[超漢字3 新発売 プレスリリース（2001年）](https://download.personal-media.co.jp/press/ck3/010116ck3press.html)

前回：[坂村健とTRONプロジェクト](tron-history-project.md) | [目次へ](tron-history-series.md) | 次回：[ITRONと組み込みOS](tron-history-itron.md)
