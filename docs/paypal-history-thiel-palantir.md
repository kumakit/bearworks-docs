# Peter ThielとPalantir・投資活動 ── 決済の会社からデータ活用と投資へ

[連載目次](paypal-history-series.md) / [前回：eBayによる買収](paypal-history-ebay.md) / [次回：YouTubeとLinkedIn](paypal-history-youtube-linkedin.md)

2002年、PayPalはeBayに買収されました。共同創業者の一人であるピーター・ティール（Peter Thiel）は、2000年から買収までPayPalのCEO、社長、取締役会会長を務めていました。[1] この後の活動には、企業を創業する経営者という側面と、起業家に資金を提供する投資家という側面があります。

## 1. Palantirの共同創業

ティールは2003年、アレックス・カープ（Alex Karp）らとPalantir Technologiesを共同創業しました。PayPalのような一般利用者向けの決済サービスではなく、組織が大量の情報を統合し、分析するためのソフトウェアを開発する企業です。

Palantirの2020年の上場申請書によれば、当初は米国の情報機関向けソフトウェアを開発し、その後、民間企業にも事業を広げました。その代表的な製品がGothamとFoundryです。[2]

Gothamは複数の情報源を分析する用途から発展し、Foundryは企業内の多様なデータを扱うプラットフォームとして2016年に登場しました。[3]

## 2. 決済とデータ分析に共通する課題

ネット上の決済では、支払いが正しく実行されるだけでなく、不正取引の検出も重要です。一件の取引だけを見ても正常に見える場合、複数の取引データと照らし合わせることで初めて異常に気づけることがあります。

これを一般化すると、異なるシステムのデータ同士を関連付け、単独では分からない全体像を把握するという課題になります。PayPalとPalantirは異なる製品ですが、複数の情報から判断に必要な材料を取り出すという問題には共通性があります。

<figure class="system-diagram">
  <div class="system-diagram__column"><strong>決済サービス</strong><br>取引・アカウントなど</div>
  <div class="system-diagram__column"><strong>組織のデータ活用</strong><br>受注・在庫・設備など</div>
  <div class="system-diagram__arrow">↓ 複数情報を関連付ける ↓</div>
  <div class="system-diagram__column">異常の調査・決済の判断</div>
  <div class="system-diagram__column">業務状況の分析・意思決定</div>
  <figcaption>図1：両事業が扱う情報活用上の課題の比較。PayPalの技術がそのままPalantirに移されたことを示す図ではありません。</figcaption>
</figure>

例えばFoundryでは、異なる業務システムに接続し、データを変換する仕組みがあります。さらにOntology（オントロジー）という層で、データを注文、製品、設備など実際の業務上の対象と結び付けます。[4][5] 単にデータを集めるだけでなく、利用者が業務の意味に沿って分析し、その結果を業務へ反映できるようにする仕組みです。

ただし、創業者が共通していることは、ソフトウェアの設計やコードが直接引き継がれた証拠ではありません。技術的な共通点と人的なつながりは、区別して見る必要があります。

## 3. 投資家としての活動

ティールは創業後の企業経営と並行して、投資活動にも携わりました。Founders Fundの公式プロフィールでは、Facebookへの最初の外部出資者と説明されています。[6] Facebookへの投資は、その後のベンチャーキャピタルとしての活動と混同しないようにしましょう。

2005年に設立されたFounders Fundは、投資家から集めた資金で成長段階にある企業などに投資するベンチャーキャピタルです。ティールは創設時期から同社のパートナーを務めています（2026年に提出されたPalantirの株主総会資料による）。[1] 同社の投資先としてSpaceXやAirbnbが挙げられています。[6] 2026年のPalantirの株主総会資料にも、ティールは取締役会会長、Founders Fundのパートナーとして記載されています。[1]

<figure class="system-diagram">
  <div class="system-diagram__row"><strong>Peter Thiel</strong></div>
  <div class="system-diagram__arrow">↓ 異なる立場で関与 ↓</div>
  <div class="system-diagram__column"><strong>企業の創業・経営</strong><br>PayPal：共同創業・CEO<br>Palantir：共同創業</div>
  <div class="system-diagram__column"><strong>投資活動</strong><br>Facebookへの初期出資<br>Founders Fundへの参画</div>
  <div class="system-diagram__arrow">↓</div>
  <div class="system-diagram__row">Founders Fundの投資例：SpaceX、Airbnb</div>
  <figcaption>図2：創業者としての関与と投資活動の区別。ファンドの投資をすべてティール個人の資金による出資と見なすことはできません。</figcaption>
</figure>

PayPal後の起業家ネットワークを理解するには、誰がどの会社を創業したのかだけでなく、資金提供、取締役としての関与、採用といった異なる関係も見ることが重要です。次回は、その人的なつながりから登場したYouTubeとLinkedInの事業を見ていきます。

## 参考資料

1. Palantir Technologies, [2026 Proxy Statement（SEC提出文書）](https://www.sec.gov/Archives/edgar/data/1321655/000132165526000019/pltr-20260423.htm)
2. Palantir Technologies, [Form S-1（2020年、SEC提出文書）](https://www.sec.gov/Archives/edgar/data/1321655/000119312520230013/d904406ds1.htm)
3. Palantir Technologies, [2020 Form 10-K（SEC提出文書）](https://www.sec.gov/Archives/edgar/data/1321655/000119312521060650/d65934d10k.htm)
4. Palantir, [Data integration](https://www.palantir.com/docs/foundry/data-integration)
5. Palantir, [Ontology overview](https://www.palantir.com/docs/foundry/ontology/overview)
6. Founders Fund, [Peter Thiel](https://foundersfund.com/team/peter-thiel/) / [Portfolio](https://foundersfund.com/portfolio/)
