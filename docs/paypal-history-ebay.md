# PayPalの成長とeBayによる買収

[PayPal産業史・目次](paypal-history-series.md) ｜ [前回：ConfinityとX.com](paypal-history-confinity-xcom.md)

インターネットで商品を探して注文できても、お金の受け渡しが簡単でなければ取引は成立しません。2000年前後、PayPalはメールを利用した決済を広げ、ネットオークションとともに成長しました。

## 1. メールアドレスで送金する

2002年の株式公開時の目論見書によれば、PayPalは銀行口座やクレジットカードといった既存の金融インフラに接続するサービスでした。[1]

当時の利用者は相手のメールアドレスと金額を指定し、カードや銀行口座、PayPal残高などから資金の支払方法を選択できました。受取人がまだPayPalに登録していなければ、支払いの通知を受け、登録して資金を受け取る仕組みです。[1][2]

<figure class="system-diagram">
  <div class="system-diagram__column"><strong>支払人</strong><br>相手のメールアドレスと金額</div>
  <div class="system-diagram__column"><strong>受取人</strong><br>通知を受け、資金を受領</div>
  <div class="system-diagram__row">↕　PayPalの決済サービス　↕<br>取引と口座残高を管理</div>
  <span class="system-diagram__arrow" aria-hidden="true">↕</span>
  <div class="system-diagram__row">銀行・クレジットカードなどの既存金融インフラ</div>
  <figcaption>図1　初期のPayPal決済の概念図。メールで資金そのものを送信するのではなく、メールアドレスを使って相手を指定し、資金の移動と記録は決済システムで行う。</figcaption>
</figure>

メールは多くの人がすでに使っているため、受取人が新たに利用者となるきっかけにもなりました。利用者が増えるほど送金できる相手が増え、サービスの利便性が高まる関係をネットワーク効果と呼びます。

## 2. eBayの買い手と出品者が決済を必要とした

ネットオークションのeBayは、離れた場所にいる出品者と買い手を結びつけました。商品を売買する機会が増えるほど、決済を簡単にするサービスも必要になります。

<figure class="system-diagram">
  <div class="system-diagram__column"><strong>買い手</strong><br>使いたい商品を探し、代金を支払う</div>
  <div class="system-diagram__column"><strong>出品者</strong><br>商品を販売し、代金を受け取る</div>
  <div class="system-diagram__row">eBayで売買が成立</div>
  <span class="system-diagram__arrow" aria-hidden="true">↓</span>
  <div class="system-diagram__row">PayPalで支払い<br>受け入れる出品者と利用する買い手が増える</div>
  <figcaption>図2　マーケットプレイスと決済サービスが利用者を増やしていく関係。実際の取引手順ではなく、成長の仕組みを表した概念図。</figcaption>
</figure>

2001年末のPayPalの登録口座数は1,280万でした。また、2001年の総決済金額の66.9％は、利用者がオンラインオークションでの購入代金だと申告したもので、特にeBayでの利用が多くありました。[2]

ただし、この比率はeBayだけの決済割合ではありません。買収前のeBayにはBillpointという競合の決済サービスもあり、PayPalはオークション市場への依存を事業上のリスクとして説明していました。

## 3. 決済を支える不正対策

決済サービスでは規模が大きくなるほど、不正利用や取引の取り消しによる損失を抑える必要があります。

PayPalは2002年の目論見書で、カード取引の確認や、取引とアカウントのパターンからリスクを調べる独自ソフトウェアなどについて説明しています。[1]

重要なのは、取引をすべて機械的に受け入れるのでも、すべてを拒否するのでもなく、正当な取引を妨げないようにしながら不正を抑えることです。データ分析と人による確認を組み合わせる考え方は、現代の決済にも通じます。

## 4. 2002年に株式公開、その後eBay傘下へ

| 日付 | 出来事 |
| --- | --- |
| 2002年2月15日 | PayPalがNASDAQに株式公開（公開価格13ドル）[1][3] |
| 2002年7月8日 | eBayがPayPal買収の合意を発表 |
| 2002年10月3日 | 買収完了。PayPalはeBayの傘下へ[4] |
| 2015年7月17日 | PayPalがeBayから分離し独立[5] |

2002年の買収は現金で15億ドルを支払う取引ではなく、PayPal株1株に対してeBay株0.39株を交換する株式を対価とした取引でした。買収完了時の発表では、発表日前後の株価を基に約15億ドルと評価されています。[4]

13年後の2015年、今度はeBayの株主に保有株1株につきPayPal株1株を分配する形で、PayPalは独立した上場会社となりました。[5]

## 5. 2026年、PayPalはどのような企業になったのか

2026年4月、PayPalはオンライン決済、消費者向け金融サービスとVenmo、決済サービスと暗号資産という3事業を中心とする再編を発表しました。[6]

2026年7〜9月期の決算は次のとおりです。[7]

| 指標 | 実績 | 前年同期比 |
| --- | ---: | ---: |
| アクティブ口座 | 4億4,000万 | +0.6% |
| 決済取扱高 | 4,871億ドル | +6% |
| 売上高 | 約86億ドル | +2% |
| 営業利益（米国会計基準） | 約14億ドル | -8% |

アクティブ口座は直近12か月に決済取引を行った口座数で、利用者の実人数とは異なります。決済取扱高もPayPal自身の売上ではありません。

同四半期の決済関連売上は、企業向けのBraintreeが約2.7億ドル、米国の個人間送金サービスVenmoが約1億ドル増加し、PayPalの製品・サービスでは約2.4億ドル減少しました。[8] PayPalの名前が表に出ない決済処理や別ブランドも、事業の成長を支えていることが分かります。

また、2025年にはOpenAIとの提携を、2026年にはGoogleのAIショッピング向け共通仕様（UCP）への対応方針を発表しています。[9][10] かつてeBayで売買を支えたように、AIエージェントが商品を選ぶ時代にも、決済の基盤を提供しようとしています。これらは公表された戦略・対応方針であり、実際の普及や売上を保証するものではありません。

PayPalの成長は、売買の場と決済が結びついたこと、そしてオンライン上で安全に資金を扱うシステムを整備したことに特徴があります。インターネット上のサービスが金融機能と結びついた、重要な事例です。

[次回：ピーター・ティールとPalantir](paypal-history-thiel-palantir.md)

## 参考資料

1. PayPal (2002年2月14日), [IPO目論見書（Form 424B4）](https://www.sec.gov/Archives/edgar/data/1103415/000091205702006471/a2071068z424b4.htm) — 決済サービス、リスク管理、公開価格。
2. PayPal (2002年), [Form S-1](https://www.sec.gov/Archives/edgar/data/1103415/000091205702023923/a2082068zs-1.htm) — 登録口座数、オークション決済の比率、事業上のリスク。
3. eBay (2002年), [Form S-4/A](https://www.sec.gov/Archives/edgar/data/1065088/000089161802004121/f83130a1sv4za.htm) — 株式公開日と買収条件。
4. eBay (2002年10月3日), [PayPal買収完了発表（Form 8-K添付資料）](https://www.sec.gov/Archives/edgar/data/1065088/000089161802004533/f84762exv99w1.htm) — 買収日、株式交換比率、評価額。
5. PayPal, [2015年 Form 10-K](https://www.sec.gov/Archives/edgar/data/1633917/000163391716000113/pypl201510-k.htm) — eBayからの分離。
6. PayPal（2026年4月29日）, [PayPal Announces Strategic Reorganization to Accelerate Growth](https://investor.pypl.com/news-and-events/news-details/2026/PayPal-Announces-Strategic-Reorganization-to-Accelerate-Growth/default.aspx) — 事業再編の発表。
7. PayPal（2026年10月27日）, [2026年第3四半期決算](https://www.sec.gov/Archives/edgar/data/1633917/000163391726000086/pypl3q-26earningsrelease.htm) — 取扱高、売上、営業利益、アクティブ口座。
8. PayPal（2026年）, [第3四半期 Form 10-Q](https://www.sec.gov/Archives/edgar/data/1633917/000163391726000088/pypl-20260930.htm) — 決済関連売上の製品別増減要因。
9. PayPal（2025年）, [OpenAI and PayPal Team Up to Power Instant Checkout and Agentic Commerce in ChatGPT](https://investor.pypl.com/news-and-events/news-details/2025/OpenAI-and-PayPal-Team-Up-to-Power-Instant-Checkout-and-Agentic-Commerce-in-ChatGPT/default.aspx)。
10. PayPal（2026年）, [From Search to Checkout: PayPal Supports Trusted AI Checkout with Google](https://investor.pypl.com/news-and-events/news-details/2026/From-Search-to-Checkout-PayPal-Supports-Trusted-AI-Checkout-with-Google/default.aspx)。
