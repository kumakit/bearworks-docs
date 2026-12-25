# CompaqとDellはどうやって成長したのか？ ── 互換機から販売モデルの競争へ

[連載目次](pc-history-series.md) ／ [前回：IBM PCはなぜ、IBMだけの製品ではなくなったのか？](pc-history-ibm-pc.md)

IBM PCと同じソフトが動くパソコンを作れたとしたら、IBMより魅力的な製品を売れるかもしれません。ただし、1980年代の初めには互換性の確保自体が技術的な課題でした。

Compaqはこれを乗り越え、Dellは共通化したPCの部品や技術を活かして販売方法を工夫しました。この2社を見ると、PC市場の競争がどのように変わったかがわかります。

## 1. CompaqはIBMのBIOSをどう置き換えたのか？

1983年、Compaq Portableが市場に登場しました。IBM PC向けのソフトウェアを動かせるように設計され、画面やキーボードを備えた持ち運び可能なPCでした。[1]

互換性を実現するために必要だったのがBIOSです。CompaqはIBMのBIOSをそのまま複製せず、元の動作を調べた仕様を基に独自のプログラムを開発しました。また、MicrosoftからMS-DOSの提供を受けました。[1][2]

既存の実装を調べる工程と、それを見ずに同じ機能を実装する工程を分離する手法をクリーンルーム方式と呼びます。

<figure class="system-diagram">
  <div class="system-diagram__row"><strong>IBM PCのBIOS</strong><br>機能・外部から見た動作を調べる</div>
  <span class="system-diagram__arrow" aria-hidden="true">↓</span>
  <div class="system-diagram__row">動作を記述した仕様<br>IBMのソースコードそのものは渡さない</div>
  <span class="system-diagram__arrow" aria-hidden="true">↓</span>
  <div class="system-diagram__row"><strong>独自に実装するBIOS</strong><br>対応するIBM PC用ソフトウェアの動作を確認</div>
  <figcaption>図1　クリーンルーム方式の考え方。実装の複製ではなく、機能上の互換性を目指します。</figcaption>
</figure>

コードが異なっていても、ソフトウェアから見た動作が同じであれば互換性を実現できます。ただし、クリーンルーム方式ならどのような製品でも自由に複製できるという意味ではありません。

## 2. IBMを追う企業から、IBMに先行する企業へ

1986年、CompaqはIntel 80386を搭載するDeskpro 386を投入し、このCPUの製品化でIBMに先行しました。[3]

互換機メーカーは常にIBMが新しいPCを出すのを待つ存在ではなくなったのです。既存の利用環境との互換性を保ちつつ、新しいCPUや機能を搭載する競争へと変わりました。

従来のソフトを活かしながら処理性能を高められることは、PCを業務で使う企業にとっても大きな魅力でした。

## 3. Dellは「作り方」と「売り方」を変えた

Michael Dellが1984年に創業したDellは、顧客にPCを直接販売するモデルを発展させました。電話やインターネットによる注文、受注仕様に応じた組み立て（BTO）、サポートを組み合わせました。[4]

メーカーが先に完成品を大量に製造し、卸売業者や小売店に流すやり方では、需要が予測と異なると売れ残りが発生します。PCのように技術の更新と価格変動が速い商品では、古い機種の在庫を抱えることも経営上の負担になります。

Dellのモデルでは顧客の注文を起点に生産するため、完成品の在庫を抑えながら必要な仕様を柔軟に提供することを狙えます。ただし部品在庫や調達、納期の管理は依然必要です。[5]

<figure class="system-diagram">
  <div class="system-diagram__column"><strong>見込み生産・店舗販売</strong><br>需要予測で完成品を生産<br>↓<br>流通・店舗の在庫<br>↓<br>顧客が購入</div>
  <div class="system-diagram__column"><strong>直販・BTO</strong><br>顧客の注文・構成選択<br>↓<br>必要な部品を組み立て<br>↓<br>顧客へ出荷</div>
  <div class="system-diagram__row"><strong>競争の軸</strong><br>価格・在庫回転・調達力・納期・サポート</div>
  <figcaption>図2　典型的な販売方式の比較。実際には両方の方式を組み合わせる企業もあります。</figcaption>
</figure>

PCの基本構成が多くのメーカーで共通になれば、製造や販売、サプライチェーンの管理能力も差別化につながります。

## 4. 大きくなった互換機メーカーも再編される

成長したCompaqも独立企業として残り続けたわけではありません。2002年5月3日、Hewlett-Packard（HP）によるCompaqの買収が完了しました。[6]

これは単なるPCメーカーの統合にとどまらず、企業向けIT製品やサービスなども含む事業の再編でした。

PC市場では優れた技術だけでなく、規模、販売経路、在庫管理、法人顧客との関係が競争力になります。一方、複数のPCメーカーに共通して部品やソフトを供給する企業にも、独自の成長機会が生まれました。

次回は、その代表的な組み合わせであるMicrosoftとIntelに注目します。

## 参考資料

1. Computer History Museum, [1983 Timeline](https://www.computerhistory.org/timeline/1983/)：Compaq Portable、BIOSのリバースエンジニアリングとMS-DOS。
2. PBS, [Triumph of the Nerds, Part II](https://www.pbs.org/nerds/part2.html)：Compaq共同創業者Rod CanionによるBIOS開発の回顧インタビュー。
3. Computer History Museum, [1986 Timeline](https://www.computerhistory.org/timeline/1986/)：Deskpro 386とIBMに先行した80386の採用。
4. Dell, [1998 Corporate Report](https://i.dell.com/sites/doccontent/corporate/environment/en/documents/cr-report-1998.pdf)：創業と直販・BTOモデル。
5. Dell, [2005 Form 10-K](https://www.sec.gov/Archives/edgar/data/826083/000095013405004423/d22995e10vk.htm)：流通コスト、受注生産、在庫とサプライチェーンについての説明。
6. HP, [HP History: 2000s](https://www.hp.com/hpinfo/abouthp/histnfacts/timeline/hist_00s.html)：2002年5月3日のCompaqとの統合。

[次回：Wintelの時代](pc-history-wintel.md)
