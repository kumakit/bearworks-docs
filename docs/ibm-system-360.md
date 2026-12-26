# 売れ筋を自ら時代遅れにしたIBM ── System/360、年商を超える50億ドルの賭け

この記事の内容は、[12ページのコミック](ibm-system-360-comic.md)でも読めます。

1964年4月7日、IBMは新型の汎用コンピュータ「System/360」を発表しました。IBMによれば、全米の165都市で10万人を超える人々が発表会に集まりました。報道陣はニューヨークのグランドセントラル駅から列車に乗せられ、同社の拠点があるポキプシーへと運ばれています[4][6]。

<figure markdown="span">
  ![赤と白の筐体の前に、操作卓とプリンター付きの机が並ぶSystem/360 Model 30](images/system-360/system-360-model-30.jpg)
  <figcaption>System/360の小型機、Model 30。米国のコンピュータ歴史博物館の展示。写真：Dave Ross（<a href="https://commons.wikimedia.org/wiki/File:IBM_System360_Model_30.jpg">Wikimedia Commons</a>、<a href="https://creativecommons.org/licenses/by/2.0/">CC BY 2.0</a>、縮小して掲載）</figcaption>
</figure>

会場ではSystem/360の実機が動く様子も披露されました[11]。一方で、当時の会長ワトソン・ジュニア（Thomas J. Watson Jr.）の回想によれば、展示品の一部は木製の模型でした[6][9]。まだ完成していない部分を抱えたまま、IBMは社運を賭けた計画を発表したのです。

この計画にIBMが投じようとしていた資金は、約4年間で約50億ドルにのぼります[1][10]。当時の同社の年間売上高は1962年が約26億ドル、発表のあった1964年が約32億ドルでしたから、1962年の年商の約2倍、1964年の年商も大きく上回る規模です[9]。

1966年の経済誌『Fortune』によれば、研究開発にはすでに5億ドル超を費やし、工場や設備、顧客に貸し出す機械には1967年末までに計45億ドルの予算を組んでいました[10]。同誌は、System/360の狙いを、自社の製品も含めた既存のコンピュータのほぼすべてを時代遅れにすることだと伝えています[10]。

すでに市場で圧倒的な成功を収めていたIBMは、なぜ自らの売れ筋を時代遅れにするような巨大な賭けに出たのでしょうか。

## 売れすぎた主力機が、会社を縛り始めた

System/360の登場以前、IBMの成長を支えていた代表作の一つが「IBM 1401」でした。1401は1959年に発表され、1971年に引退するまでに、累計で1万2,000台を超える大ヒットとなります[6][13][14]。

<figure markdown="span">
  ![左上に操作パネルがあり、黒いパネルと青い帯で覆われた大型の箱形のIBM 1401](images/system-360/ibm-1401-chm.jpg){ loading=lazy }
  <figcaption>売れ筋だったIBM 1401の本体。コンピュータ歴史博物館で撮影。写真：ArnoldReinhold（<a href="https://commons.wikimedia.org/wiki/File:IBM_1401_at_CHM.jpg">Wikimedia Commons</a>、<a href="https://creativecommons.org/licenses/by-sa/3.0/">CC BY-SA 3.0</a>、縮小して掲載）</figcaption>
</figure>

ところが、この成功が皮肉な問題を引き起こします。仕事が増えて1401では手狭になると、顧客はより大きなコンピュータへ移る必要が出てきます。しかし、当時のIBMには互換性のない製品系列がいくつもありました。たとえば大型の7000系列へ移るには、それまで使ってきたソフトウェアを書き直さなければなりません[6]。

<figure markdown="span">
  ![磁気テープ装置が並ぶ部屋で、5人の男女がIBM 7090を囲んで立っている白黒写真](images/system-360/ibm-7090-nasa-1961.jpg){ loading=lazy }
  <figcaption>NASAエイムズ研究センターに導入された大型機、IBM 7090（1961年）。1401からこうした大型機へ移るには、ソフトウェアの書き直しが必要だった。写真：NASA Ames Research Center / Emerson Shaw（<a href="https://commons.wikimedia.org/wiki/File:IBM_7090_computer.jpg">Wikimedia Commons</a>、パブリックドメイン、縮小して掲載）</figcaption>
</figure>

米国の技術誌『IEEE Spectrum』の解説によると、書き直しの費用が、新しい機械へ移る利点を上回ることもありました。どうせ書き直すのなら、他社のコンピュータへ乗り換えるという選択肢もあります[6]。

困っていたのは顧客だけではありません。IBM自身も、用途や規模の異なる複数の製品系列を別々に開発し、維持する負担を抱えていました[1][6]。IBMの公式ページによれば、同社は互換性のない5つの製品系列を、共通の設計に基づく1つの系列へまとめる構想を描きます[1]。置き換えの対象には、売れ筋の1401も含まれていました[6][13]。

答えは「1つにまとめる」ことでした。しかし、どの製品を、どの技術で、いつ作るのか。その方針をめぐって、技術幹部の間で激しい論争が起きます[6][7][8]。

## 社内の論争で敗れた男が、新計画の責任者になった

対立の軸に立ったのは、2人の技術幹部でした。一人は大型機部門で新機種「8000」シリーズを率いていたフレッド・ブルックス（Fred Brooks）、もう一人は全社で1つの系列に統一する構想を推進していたボブ・エバンス（Bob Evans）です[6][7][11]。

2人の争点は、部門ごとの新機種を早く出すか、それとも新しい電子技術の完成を待って全社統一の系列へ踏み切るかにありました。論争は約半年に及びます。1961年3月の経営委員会では、いったんブルックス側の8000計画が勝利しました。ところが、わずか2か月後の5月、再び開かれた経営委員会で結論が覆り、ブルックスは敗れます[6][7][11]。

自らの計画を潰されたブルックスは、開発の現場を離れ、研究の仕事に戻るつもりでいました。すると、論争に勝ったはずのエバンスが、新しい統一系列の責任者をブルックスに任せたのです[7][8]。ブルックスは引き受けるべきか迷い、エバンスの上司だったジェリー・ハダッド（Jerry Haddad）に相談したうえで、この大役を受け入れました。ブルックスは後年、このときの論争について「彼が正しく、私が間違っていた」と語っています[7]。

<figure markdown="span">
  ![眼鏡をかけ、スーツ姿で話す晩年のフレッド・ブルックス](images/system-360/fred-brooks-2007.jpg){ width="280" loading=lazy }
  <figcaption>論争に敗れた後、新計画を任されたフレッド・ブルックス。2007年に撮影。写真：SD&amp;M（<a href="https://commons.wikimedia.org/wiki/File:Fred_Brooks_(cropped).jpg">Wikimedia Commons</a>、<a href="https://creativecommons.org/licenses/by-sa/3.0/">CC BY-SA 3.0</a>、縮小して掲載）</figcaption>
</figure>

こうしてIBMは、特別チーム「SPREAD」を編成します。メンバーはコネチカット州のモーテルで秘密裏に会合を重ね、1961年12月、互いに互換性を持つ5機種の構想をまとめ上げました[1][6][12]。

対立を越えて手を組んだブルックスたちは、具体的に何を「共通」にすることで、小さな機械から大きな機械までを1つの系列に束ねたのでしょうか。

## 性能差50倍の6機種を束ねた「共通の取り決め」

1964年4月の発表時、System/360は6つの機種で構成されていました。最も小さい機種から最も大きい機種まで、処理性能の幅は約50倍にも達します[1][2]。なお、発表された機種の一部は、出荷前に別の機種へ置き換えられています[4]。

これほど性能差のある機械で同じプログラムを動かすために、設計チームが徹底したのが「アーキテクチャ」と「実装」の切り分けでした。アーキテクチャとは、プログラムに対して機械がどう振る舞うかという共通の取り決めのことです。ブルックスらが1964年に発表した設計論文の脚注でも、プログラマーから見える構造や動作と、それを内部で実現する方法を明確に区別しています[2]。

自動車にたとえてみましょう。軽自動車と大型トラックでは、エンジンも内部の仕組みも異なります。それでも、ハンドルやアクセル、ブレーキの基本的な操作には共通の取り決めがあります。

System/360で共通にしたのは、命令の意味やデータの表し方など、プログラムから見える取り決めです。それを実現する回路や制御の方式は機種ごとに異なり、処理速度にも差がありました。それでも、必要な機能や装置が揃えば、同じプログラムを書き換えずに別の機種で実行できます[2][3]。考え方そのものには先行例がありましたが、性能差が約50倍もある商用機の系列全体に適用した点に、この計画の新しさがありました[1][2]。

<figure class="history-figure">
<div class="hf-panel hf-panel--old">
<p class="hf-title">互換性のない機種の場合</p>
<div class="hf-cols hf-cols--2">
<div class="hf-item"><div class="hf-cards"><img src="../images/system-360-figures/cards.webp" width="525" height="280" alt="" loading="lazy"></div><p class="hf-label">プログラムA</p><div class="hf-arrow" aria-hidden="true"></div><div class="hf-machine"><img src="../images/system-360-figures/older-a.webp" width="436" height="392" alt="" loading="lazy"></div><p class="hf-label">機種A</p></div>
<div class="hf-item"><div class="hf-cards"><img src="../images/system-360-figures/cards.webp" width="525" height="280" alt="" loading="lazy"></div><p class="hf-label">プログラムB</p><div class="hf-arrow" aria-hidden="true"></div><div class="hf-machine"><img src="../images/system-360-figures/older-b.webp" width="260" height="466" alt="" loading="lazy"></div><p class="hf-label">機種B</p></div>
</div>
<p class="hf-point">機種が違うと、同じプログラムを<wbr>そのままでは動かせない</p>
</div>
<div class="hf-panel hf-panel--new">
<p class="hf-title">System/360の考え方</p>
<div class="hf-item"><div class="hf-cards"><img src="../images/system-360-figures/cards.webp" width="525" height="280" alt="" loading="lazy"></div><p class="hf-label">同じ機械語プログラム</p><div class="hf-arrow" aria-hidden="true"></div></div>
<div class="hf-frame">
<div class="hf-band"><strong>共通の取り決め<wbr>（アーキテクチャ）</strong><span>命令の意味、データの表し方など</span></div>
<div class="hf-family">
<div class="hf-item"><img src="../images/system-360-figures/s360-small.webp" width="172" height="261" alt="" loading="lazy"><p class="hf-label">小型機</p></div>
<div class="hf-item"><img src="../images/system-360-figures/s360-medium.webp" width="320" height="281" alt="" loading="lazy"><p class="hf-label">中型機</p></div>
<div class="hf-item"><img src="../images/system-360-figures/s360-large.webp" width="590" height="367" alt="" loading="lazy"><p class="hf-label">大型機</p></div>
</div>
<p class="hf-point">内部の回路や処理速度は、<wbr>機種ごとに違う</p>
</div>
<p class="hf-note">※ 必要なメモリ・機能・装置が<wbr>そろい、<wbr>機種固有の処理時間に頼らない場合</p>
</div>
<figcaption>図1：互換性のない機種と、共通の取り決めを持つ系列の比較。[2][3]を基に筆者作成。機械とカードの絵はAIで生成したイメージで、実物の再現ではない。</figcaption>
</figure>

この設計によって、顧客は小さな機種から使い始め、業務が増えたら、それまでのプログラムを使い続けながら上位機種へ移れるようになりました[1][2]。では、共通の取り決めさえあれば、本当にどんなプログラムでもそのまま動いたのでしょうか。

<figure markdown="span">
  ![つまみと色付きの押しボタン、多数のスイッチが並ぶModel 91の操作卓](images/system-360/system-360-model-91-console.jpg){ loading=lazy }
  <figcaption>後に系列へ加わった高性能機、Model 91の操作卓。写真：Marcin Wichary（<a href="https://commons.wikimedia.org/wiki/File:CHM_Artifacts_IBM_System_360_Model_91_console_(2273907366).jpg">Wikimedia Commons</a>、<a href="https://creativecommons.org/licenses/by/2.0/">CC BY 2.0</a>、縮小して掲載）</figcaption>
</figure>

## それでも「何でもそのまま動く」わけではなかった

現実の企業システムは、理想どおりには割り切れません。System/360の互換性にも、明確な条件と限界がありました。

1964年の発表資料と設計論文には、同じ系列内の別機種でプログラムを動かすための前提が記されています。必要なメモリ容量やオプション機能、入出力装置が揃っていることに加え、プログラムが機種固有の処理時間に頼っていないことが条件でした[2][3]。つまり、機械の計算速度を前提にした特殊な書き方をしていれば、上位機種に移したときに動作が変わってしまう可能性があったのです。

さらに大きな課題が、過去の資産でした。1961年のSPREADの報告書では、新しい系列は既存のコンピュータと互換性を持たないとされていました[12]。新しい系列へ移るときに、一度だけプログラムを書き直してもらう、という考え方です[6]。

しかし、すでに多くの顧客が1401を使っています。IBMは1963年から対応を検討し、小型機のModel 30とModel 40に、1401の命令を新しい機械の上で再現する仕組みを加えることにしました。こうした仕組みを「エミュレーション」と呼びます[6][11]。1964年4月の発表資料にも、条件を満たす1401のプログラムを実行できる構成が記されています[3]。

<figure markdown="span">
  ![つまみと青や赤の押しボタンが並ぶModel 40の操作パネル](images/system-360/system-360-model-40-panel.jpg){ loading=lazy }
  <figcaption>1401のプログラムにも対応したModel 40の操作パネル。写真：Bubba73（Jud McCranie）（<a href="https://commons.wikimedia.org/wiki/File:IBM_360_model_40_close_-2.jpg">Wikimedia Commons</a>、<a href="https://creativecommons.org/licenses/by-sa/4.0/">CC BY-SA 4.0</a>、縮小して掲載）</figcaption>
</figure>

<figure class="history-figure history-figure--pair">
<div class="hf-panel hf-panel--new">
<p class="hf-title">System/360の<wbr>系列内で移る</p>
<div class="hf-item"><div class="hf-from"><img src="../images/system-360-figures/s360-small.webp" width="172" height="261" alt="" loading="lazy"><img src="../images/system-360-figures/cards.webp" width="525" height="280" alt="" loading="lazy"></div><p class="hf-label">System/360の<wbr>機械語プログラム</p><div class="hf-arrow" aria-hidden="true"></div></div>
<div class="hf-frame">
<div class="hf-band"><strong>共通の取り決め</strong><span>同じ命令をそのまま実行</span></div>
<div class="hf-item"><div class="hf-machine"><img src="../images/system-360-figures/s360-medium.webp" width="320" height="281" alt="" loading="lazy"></div><p class="hf-label">別のSystem/360</p></div>
</div>
<p class="hf-note">※ 必要なメモリ・機能・装置が<wbr>そろい、<wbr>機種固有の処理時間に頼らない場合</p>
</div>
<div class="hf-panel hf-panel--emu">
<p class="hf-title">旧機種の<wbr>IBM&nbsp;1401から移る</p>
<div class="hf-item"><div class="hf-from"><img src="../images/system-360-figures/older-a.webp" width="436" height="392" alt="" loading="lazy"><img src="../images/system-360-figures/cards.webp" width="525" height="280" alt="" loading="lazy"></div><p class="hf-label">1401の<wbr>機械語プログラム</p><div class="hf-arrow" aria-hidden="true"></div></div>
<div class="hf-frame">
<div class="hf-band"><strong>エミュレーション機能</strong><span>1401の命令の動作を再現</span></div>
<div class="hf-item"><div class="hf-machine"><img src="../images/system-360-figures/s360-small.webp" width="172" height="261" alt="" loading="lazy"></div><p class="hf-label">Model&nbsp;30・40</p></div>
</div>
<p class="hf-note">※ 対応機能を備えた構成で、<wbr>条件を満たすプログラムが対象</p>
</div>
<figcaption>図2：系列内の互換性と、旧機種からの移行は別の仕組み。[3][6][11]を基に筆者作成。機械とカードの絵はAIで生成したイメージで、実物の再現ではない。</figcaption>
</figure>

1401という機械は置き換えても、その上で動いていた顧客のプログラムは残す。系列内の共通の取り決めとは別に、もう一つの工夫が必要だったのです。1401のプログラムを新しい機械の上でどう動かしたのか、その仕組みについては[IBM 1401とエミュレーション](ibm-1401-emulation.md)で詳しく取り上げています。

こうして旧機種からの移行にも道を開いたSystem/360には、IBMの予想を超える注文が寄せられました[1][11]。ところが、その需要に応えようと量産を進めるなかで、IBMは深刻な危機に直面します。

## 注文殺到の後、量産とOS開発の遅れがIBMを追い詰めた

研究書の記録によると、発表からわずか1か月で1,100件を超える注文がIBMへ舞い込みました。1965年4月には最初の納入が始まり、計画は順調に滑り出したかに見えます[11]。

ところが1965年9月、電子回路を小さな部品にまとめた「SLT」を量産するフィッシュキル工場で、重大な品質問題が明らかになります。研究書によると、品質管理部門が差し止めた部品は、同工場の年間生産量の約25%に相当しました。SLTの生産と出荷も一時止まります[11]。

<figure markdown="span">
  ![小さな白い基板の上に、銀色の配線と黒い抵抗、小さな半導体が載ったSLTの内部](images/system-360/ibm-slt-module.jpg){ width="360" loading=lazy }
  <figcaption>量産でつまずいた電子部品SLTの内部。カバーを外した状態で、幅は約11ミリ。写真：Jud McCranie（<a href="https://commons.wikimedia.org/wiki/File:IBM_SLT_chip,_side_view.jpg">Wikimedia Commons</a>、<a href="https://creativecommons.org/licenses/by-sa/4.0/">CC BY-SA 4.0</a>、縮小して掲載）</figcaption>
</figure>

部品の遅れは、そのまま製品の納入に響きました。IBMは1965年10月26日、1966年に納入を予定していた分の大半が60〜120日遅れると発表します[11]。

事態を重く見た会長のワトソン・ジュニアは、1965年秋、それまで製造と開発を任せていた弟のアーサー（Arthur、通称ディック / Dick）を担当から外し、ビンセント・リアソン（T. Vincent Learson）へ権限を委ねました。実の弟を更迭するほどの非常事態であり、ワトソン・ジュニアは後年、このときの弟への仕打ちを悔やんでいます[6][9][11]。

もう一つの難題が、コンピュータの働きを管理する基本ソフト「OS/360」の開発でした。ブルックスによれば、開発に携わった人数はピーク時に約1,000人。研究書によると、プログラマーを支える職種の人も含む規模でした[7][11]。ブルックスは後に、遅れているソフトウェア開発に人を足すと、かえって遅れが広がるという教訓を示します。System/360での経験は、1975年の著書『人月の神話』につながりました[6][9]。

ハードとソフトの両面で追い詰められたIBMは、この巨大な賭けをどう締めくくったのでしょうか。

## 賭けには勝った。それでも幹部は「二度とやらない」と言った

1965年11月、リアソンのもとに特別チームが組まれました。4人の技術幹部が各地の工場や研究所の問題解決に当たり、1966年春までに、IBMは納入の日程を取り戻します[6][11]。記憶装置に使う磁気コアの量産では、日本での手作業の配線も貢献しました[6][11]。一方、OS/360の一部は、予定より数か月遅れて提供されました[9]。

ワトソン・ジュニアの回想録を引用したIBMの社史によれば、1966年末までに7,000〜8,000台のSystem/360が設置されました[9]。

会社の規模も大きく変わります。IBM全社の売上高は、発表年の1964年に約32億ドルでしたが、1971年には約82億ドルへと約2.6倍に拡大しました[6]。System/360だけの成果とは言い切れませんが、賭けの後にIBMが大きく成長したことは確かです。

結果だけを見れば、年商を超える資金を投じた賭けはIBMの勝利に終わりました。それでも、その負担は重いものでした。IEEE Spectrumの記事によると、同じ規模の計画をもう一度やるかと問われたIBMのある幹部は、「二度とやらない」と答えたと伝えられています[6]。誰の発言かは記されていませんが、負担の大きさがうかがえます。

この賭けは、半世紀以上を経た現代のビジネスやシステム刷新に、どんな教訓を残しているのでしょうか。

## 新しくするとき、あなたの会社は何を変えないと決めるか

System/360の物語が現代の私たちに突きつけるのは、「新しくする」とは「何を変えないかを決めること」でもある、という視点です。

企業システムを刷新するとき、私たちはつい新しい機能や処理速度ばかりに目を奪われます。しかし、現場の業務を支えているのは、長年かけて積み上げたデータやソフトウェア、仕事のルールです。それらをどう守るかを決めずに刷新へ進めば、顧客や現場の負担が膨らみ、移行そのものが頓挫しかねません。

同時に、System/360の歴史は「すべてを1つに統一することの難しさ」も教えてくれます。IBMは当初、全機種を1つのOSで動かす構想を描いていました。けれども実際には、命令の取り決めは共通にできても、OSは1つにまとまらず、小型機には別のOSを用意する必要が生じたのです[5][9]。

何を共通の取り決めとして守り、どこから先を分けて柔軟に変えるのか。この線引きこそが、システム刷新の成否を分けます。

もっとも、一度決めた「変えない取り決め」は、次の時代には新しい技術を取り込むうえでの制約にもなり得ます。System/360の互換性を保ちながら、IBMは次の世代へどう進んだのか。その挑戦は、[System/370の記事](ibm-system-370.md)でたどります。

[連載の目次へ戻る](ibm-mainframe-series.md)

## 参考資料

当事者の証言、当時の資料、研究書を中心に確認しました。図は説明用に新たに作成し、写真の出典は各写真の下に示しました。

1. IBM, [The IBM System/360](https://www.ibm.com/history/system-360) — 投資額、製品系列の統合、発表時の機種。
2. G. M. Amdahl, G. A. Blaauw, F. P. Brooks Jr. (1964), [Architecture of the IBM System/360](https://doi.org/10.1147/rd.82.0087), *IBM Journal of Research and Development*, Vol. 8, No. 2, pp. 87–101 — アーキテクチャの定義（87ページ）、互換性の条件（89ページ）。
3. IBM (1964), [Customer Engineering Announcement: IBM System/360](https://s3data.computerhistory.org/brochures/ibm.system-360.1964.102646081.pdf) — 1401用の機能（PDF 10ページ）、互換性の条件（PDF 16ページ）。Computer History Museum所蔵。
4. Computer History Museum, [System/360](https://www.computerhistory.org/revolution/mainframe-computers/7/161) — 発表会の規模、特別列車、機種の置き換え。
5. Computer History Museum, [Inside System/360](https://www.computerhistory.org/revolution/mainframe-computers/7/164) — OSの開発と小型機用のOS。
6. James W. Cortada (2019), [Building the System/360 Mainframe Nearly Destroyed IBM](https://spectrum.ieee.org/building-the-system360-mainframe-nearly-destroyed-ibm), *IEEE Spectrum* — 社内の対立、製造の危機、業績。出荷遅延の発表を1964年10月としているが、本文では[9][11]に基づき1965年10月とした。
7. Computer History Museum (2007), [Oral History of Fred Brooks](https://archive.computerhistory.org/resources/access/text/2012/11/102658255-05-01-acc.pdf) — 8000をめぐる論争と抜擢（20〜22ページ）、OS開発の人数（31ページ）。
8. Bob O. Evans, [The Genesis of the Mainframe](https://www.bitsavers.org/pdf/ibm/360/Evans_-_Genesis_of_the_Mainframe.pdf) — 製品系列の統一とブルックスの抜擢。
9. Chuck Boyer, [The 360 Revolution](https://archive.computerhistory.org/resources/text/IBM/ibm_%20360_revolution_story_102634496.pdf)（IBM） — 投資の内訳（34ページ）、木製の模型（39ページ）、製造とOS開発の危機（40〜43ページ）。
10. T. A. Wise (1966), "I.B.M.'s $5,000,000,000 Gamble", *Fortune*, September 1966 — 当時の報道による投資額と内訳。
11. Emerson W. Pugh, Lyle R. Johnson, John H. Palmer (1991), [IBM's 360 and Early 370 Systems](https://mitpress.mit.edu/9780262517201/ibms-360-and-early-370-systems/)（MIT Press） — 部品工場の問題（104〜105、632ページ）、1401対応（160〜164ページ）、発表会と初月の注文（169ページ）、納入の遅れと対応（171〜173、633ページ）、日本での配線（209〜210ページ）、OS開発の人数（343〜344ページ）。
12. IBM (1961), [Final Report of SPREAD Task Group](https://archive.computerhistory.org/resources/access/text/2011/10/102713231-05-01-acc.pdf) — 新しい系列の構想。Computer History Museum所蔵。
13. IBM, [The IBM 1401](https://www.ibm.com/history/1401) — 発表と引退の時期、普及の規模。
14. The Computer Museum (1984), [The Computer Museum Report, Summer 1984](https://tcm.computerhistory.org/reports/TCMReportSummer1984.pdf) — IBM 1401の累計の設置台数（12ページ）。
