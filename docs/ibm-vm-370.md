# まだない機械の上で、OSを作ったIBM ── VM/370と仮想マシン、小さな研究所と顧客が育てたもの

この記事の内容は、[12ページのコミック](ibm-vm-370-comic.md)でも読めます。

1971年1月末、米国マサチューセッツ州ケンブリッジにあるIBMの研究所から、アラン・オルー（Alain Auroux）と同僚2人が、ニューヨーク州エンディコットへ向かいました[4]。「System/370 Model 145」の試作機で、自分たちが作ったソフトを試すためです[4]。

持ち込んだのは「CP-370」という試作のソフトでした[4]。OS（コンピュータ全体を管理する基本ソフト）の中核にあたり、その成果はのちに「VM/370」という製品に取り入れられます[4]。VMの歴史をまとめたメリンダ・ヴァリアン（Melinda Varian）の記録によれば、CP-370は最初の起動で立ち上がりました[4]。

System/370は、IBMの主力の大型コンピュータの系列です。Model 145も含めて、1970年に発表されていました[8]。ただし、[前回の記事](ibm-system-370.md)で取り上げた「仮想記憶」（実際より広いメモリがあるように見せる仕組み）を使えるSystem/370は、まだ発表されていませんでした[8]。その機能を備えた試作機はエンディコットにありましたが、ケンブリッジの研究所の手元にはありません[4]。

手元にない機械のためのOSを、どうやって作ったのでしょうか。

## MITの商談を逃したIBMと、小さな研究所の独自開発

発端は1964年2月にさかのぼります[4]。IBMは小さな研究所を率いる責任者としてノーム・ラスムッセン（Norm Rasmussen）をケンブリッジに送り、のちのケンブリッジ科学センターを作らせました[4]。入居したのは、MITの研究計画「Project MAC」と同じ建物です[4]。

<figure markdown="span">
  ![広い駐車場のわきに、格子状の外壁の高層ビルが3棟並ぶ街の航空写真](images/ibm-vm-370/technology-square-1966.jpg){ loading=lazy }
  <figcaption>研究所とProject MACが入っていたケンブリッジのテクノロジー・スクエア一帯。1966年12月撮影。写真：米国陸軍工兵隊、米国国立公文書館所蔵（<a href="https://commons.wikimedia.org/wiki/File:NASA_Headquarters_-_DPLA_-_b8d2788238f5a156df3f29e8fbbb7747.jpg">Wikimedia Commons</a>、パブリックドメイン、縮小して掲載）</figcaption>
</figure>

当時は、時分割（1台を大勢で少しずつ交代に使う方式）への関心が高まっていた時期でした。ところが1964年、Project MACは必要な機能への対応と共同開発に積極的だったGEの機械を選びます[6][8][15]。IBMは主力大型機の系列である[System/360](ibm-system-360.md)にアドレス変換（プログラムが使うメモリの番地を実際の番地に置き換える機能）を加えた案を追加で示しましたが覆らず、同じころベル研究所の商談も失いました[4][6][8]。

IBMは時分割への備えを急ぎ、新機種の「Model 67」と、専用のOS「TSS」の開発に乗り出します[4][6][8]。一方、ヴァリアンによると、ラスムッセンはTSSの先行きを疑い、研究所でも独自の時分割システムを作ると決めました[4]。社内には、仮想記憶を使うとプログラムがどう動くかを調べる研究だと説明しています[4][9]。それは表向きの理由でしたが、実際にこの研究へ強い関心を寄せる開発者もいました[4][11]。本流から離れた小さな研究所に、何ができたのでしょうか。

## 全員に、コンピュータが1台ずつあるように見せる

1964年の最後の週、研究所の研究者ボブ・クリーシー（Bob Creasy）とレス・コモー（Les Comeau）は、最初の試作システム「CP-40」の設計を練りました[4]。クリーシー本人の回想によれば、開発を決めたのはアーリントンからケンブリッジへ向かうバスの中だったといいます[4]。

二人がたどり着いた答えは、一人ひとりにSystem/360が丸ごと1台あるように見せる「仮想マシン」でした[3][4]。仮想記憶が広いメモリを見せる仕組みなら、仮想マシンは、CPU（計算装置）やメモリ、入出力装置まで備えた機械そのものを見せる仕組みです[2][3]。

仮想マシンの中のプログラムとの約束ごとには、System/360の公開済みの説明書「Principles of Operation」にある命令の決まりを、そのまま使いました[3][4]。管理ソフトの「CP」が、利用者ごとに仮想マシンを用意します。その中で、ジョン・ハーモン（John Harmon）らが作った「CMS」（一人用の簡素なOS）が、一人の利用者を相手にします[3][4]。CPとCMSを切り分けたことは、重要な設計判断になりました[3][4]。

<figure class="history-figure history-figure--pair">
<div class="hf-panel hf-panel--emu">
<p class="hf-title">1つのOSを、<wbr>みんなで分け合う</p>
<div class="hf-trio"><div class="hf-item"><div class="hf-pic"><img src="../images/ibm-vm-370-figures/terminal.webp" width="416" height="480" alt="" loading="lazy"></div><p class="hf-label">利用者A</p></div><div class="hf-item"><div class="hf-pic"><img src="../images/ibm-vm-370-figures/terminal.webp" width="416" height="480" alt="" loading="lazy"></div><p class="hf-label">利用者B</p></div><div class="hf-item"><div class="hf-pic"><img src="../images/ibm-vm-370-figures/terminal.webp" width="416" height="480" alt="" loading="lazy"></div><p class="hf-label">利用者C</p></div></div>
<div class="hf-band hf-slab hf-slab--tall"><strong>共通のOS</strong><span>全員が同じOSを使う</span></div>
<div class="hf-item hf-base"><div class="hf-machine"><img src="../images/system-360-figures/s360-medium.webp" width="320" height="281" alt="" loading="lazy"></div><p class="hf-label">1台の実機</p></div>
</div>
<div class="hf-panel hf-panel--new">
<p class="hf-title">1人ずつ、<wbr>仮想マシンを持つ</p>
<div class="hf-trio"><div class="hf-item"><div class="hf-pic"><img src="../images/ibm-vm-370-figures/terminal.webp" width="416" height="480" alt="" loading="lazy"></div><p class="hf-label">利用者A</p></div><div class="hf-item"><div class="hf-pic"><img src="../images/ibm-vm-370-figures/terminal.webp" width="416" height="480" alt="" loading="lazy"></div><p class="hf-label">利用者B</p></div><div class="hf-item"><div class="hf-pic"><img src="../images/ibm-vm-370-figures/terminal.webp" width="416" height="480" alt="" loading="lazy"></div><p class="hf-label">利用者C</p></div></div>
<div class="hf-trio"><div class="hf-vm"><p class="hf-core">OS</p><img src="../images/ibm-vm-370-figures/virtual.webp" width="480" height="267" alt="" loading="lazy"><p class="hf-label">仮想<br>マシン</p></div><div class="hf-vm"><p class="hf-core">OS</p><img src="../images/ibm-vm-370-figures/virtual.webp" width="480" height="267" alt="" loading="lazy"><p class="hf-label">仮想<br>マシン</p></div><div class="hf-vm"><p class="hf-core">OS</p><img src="../images/ibm-vm-370-figures/virtual.webp" width="480" height="267" alt="" loading="lazy"><p class="hf-label">仮想<br>マシン</p></div></div>
<div class="hf-band hf-slab"><strong>CP</strong><span>1台を、何台にも見せる</span></div>
<div class="hf-item hf-base"><div class="hf-machine"><img src="../images/system-360-figures/s360-medium.webp" width="320" height="281" alt="" loading="lazy"></div><p class="hf-label">1台の実機</p></div>
</div>
<figcaption>図1：1つのOSを分け合うか、1人ずつ仮想マシンを持つか。[2][3]を基に筆者作成。実機は左右とも同じ1台。絵はAIで生成したイメージで、実物の再現ではない。</figcaption>
</figure>

CP-40は、改造したModel 40の上で1966年に動き出し、1967年1月に研究所内で日常的に使われ始めました[3][4][5]。1台で十数台の仮想マシンを動かす、初期の仮想マシンシステムの一つでした[4][5][12]。

では、1台しかない機械を、どうやって何台にも見せるのでしょうか。

## そのまま動かす命令と、CPに引き渡す命令

実機とCPが、仕事を分担します。初期のCPは、仮想マシンの中のOSを、実機全体を操作する権限のない状態で動かしました[2][3]。ふつうの命令は、実機のCPUがそのまま実行します[2][3]。

中のOSが「特権命令」（機械全体の状態に関わる命令）を実行しようとすると、権限がないため、CPUはその命令を止めてCPに引き渡します[2][3]。CPは、その仮想マシンで実行してよい命令かを確かめ、仮想マシンに合わせて働きを再現します[2][12]。

入出力が終わったときや、必要なデータがメモリにないときにも、CPの出番があります[2]。1台の実機のCPU時間、メモリ、ディスクを各仮想マシンに割り当てるのも、CPの仕事です[2][3]。

<figure class="history-figure">
<div class="hf-panel hf-panel--new">
<p class="hf-title">仮想マシンの中のOSが<wbr>命令を出すと</p>
<div class="hf-item"><div class="hf-pic"><img src="../images/ibm-vm-370-figures/virtual.webp" width="480" height="267" alt="" loading="lazy"></div><p class="hf-label">仮想マシンの中のOS</p><div class="hf-arrow" aria-hidden="true"></div></div>
<div class="hf-frame">
<div class="hf-band"><strong>実機のCPUに届く</strong><span>中のOSには、実機全体を操作する権限がない</span></div>
<div class="hf-item"><div class="hf-machine"><img src="../images/system-360-figures/s360-medium.webp" width="320" height="281" alt="" loading="lazy"></div></div>
</div>
<div class="hf-cols hf-cols--2 hf-branch">
<div class="hf-item"><div class="hf-arrow" aria-hidden="true"></div><p class="hf-core">ふつうの<wbr>命令</p><p class="hf-text"><strong>CPUが<wbr>そのまま<wbr>実行する</strong><br>CPは<wbr>間に入らない</p></div>
<div class="hf-item"><div class="hf-arrow" aria-hidden="true"></div><p class="hf-core">特権命令</p><p class="hf-text"><strong>CPUが止めて、<wbr>CPに<wbr>引き渡す</strong></p><div class="hf-arrow" aria-hidden="true"></div><div class="hf-pic"><img src="../images/ibm-vm-370-figures/clerk.webp" width="480" height="366" alt="" loading="lazy"></div><p class="hf-text">CPが<wbr>命令を確かめ、<wbr>仮想マシンに<wbr>合わせて<wbr>働きを<wbr>再現する</p></div>
</div>
<p class="hf-note">※ 初期のCPの<wbr>基本的な動き</p>
</div>
<figcaption>図2：そのまま実行する命令と、CPに引き渡す命令。[2][3][12]を基に筆者作成。係員はCPの役割をたとえたもの。絵はAIで生成したイメージで、実物の再現ではない。</figcaption>
</figure>

ただし、仮想マシンを増やしても、実機のCPUの処理能力やメモリの量は増えません。CPUなどの順番を待つ時間と、CPが間に入る手間のぶん、遅くなることもあります[2][13]。一方で、1台全体の利用効率が上がる場合もありました[4]。

こうして動いた仕組みは、社内でどう迎えられたのでしょうか。

## 社内で割れた評価、一緒にコードを直す顧客

研究所は、CP-40に続いて、新機種のModel 67で動く「CP-67」を開発します[4][5][12]。当時、本命のTSSは開発が難航していました[4][6]。Model 67の顧客だったMITのリンカーン研究所は、別の選択肢を求めていました[10]。

ヴァリアンの記録によると、計算機センター長のジャック・アーノウ（Jack Arnow）は、CP-67を起動してから1分足らずですべての操作卓が使えるようになるのを見て、導入を求めました[4]。1967年には、同研究所で日常的に使われています[4]。技術者のフランク・ベルビン（Frank Belvin）らはコードを改良し、ケンブリッジの研究所と定期的に変更を持ち寄りました[4][10]。顧客が、開発の仲間にもなったのです。

<figure markdown="span">
  ![表示灯の並ぶ大きな操作パネルの前で、男性がタイプライター型の操作卓に向かう](images/ibm-vm-370/ibm-360-67-michigan-1969.jpg){ loading=lazy }
  <figcaption>CP-67が動いた機種、System/360 Model 67。写真はミシガン大学の計算機センターで、1969年撮影。写真：Dave Mills（<a href="https://commons.wikimedia.org/wiki/File:IBM360-67AtUmichWithMikeAlexander.jpg">Wikimedia Commons</a>、パブリックドメイン）</figcaption>
</figure>

IBMの中では、評価が割れました。CP-67の開発に加わったディック・ベイルズ（Dick Bayles）によると、TSSやOS/360を担当する開発部門はCP-67に反対し、ケンブリッジのチームは技術監査を受けます。そのチームを、リンカーン研究所などの顧客が擁護したといいます[4][9]。同僚だったハーモンも、ラスムッセンが何度も中止を求められたと振り返っています[4]。

一方で、営業部門は、TSSが安定するまでリンカーン研究所を支えるため、CP-67の開発資金を用意しました[4]。IBM全体が反対していたわけではありません。

反対と監査の話は、ケンブリッジ側の証言に基づきます。正式な中止命令や、反対した側の言い分を示す記録は、今回の調査では見つかりませんでした。また、TSSも後に性能が上がり、使い続けた顧客がいます[4][7][8]。Model 67とTSSで得た経験は、System/370やVM/370の開発にも役立ったと評価されています[8]。

1968年には、ほかのModel 67の利用者もCP-67を入手できるようになりました[4][5]。はじめは保守の約束がない形でしたが、1970年の第3版から正式な保守の対象になります[4][12]。そして、次の世代の開発でも使われることになりました。

## まだない機械を、いまある機械の中に作り出す

1970年、研究所はSystem/370の仮想記憶を使うソフトの開発に取り組んでいました[4]。しかし、それを試せる実機が手元にありません[4]。

<figure markdown="span">
  ![丸いつまみと小さなスイッチが格子状に並ぶ、灰色の操作盤](images/ibm-vm-370/ibm-360-67-configuration-console.jpg){ loading=lazy }
  <figcaption>Model 67の操作盤の一部。装置の構成を切り替えるためのもの。ミシガン大学、1968年ごろ撮影。写真：Scott Gerstenberger（<a href="https://commons.wikimedia.org/wiki/File:IBM-S360-67ConfigurationConsoleCloseup.jpg">Wikimedia Commons</a>、パブリックドメイン、縮小して掲載）</figcaption>
</figure>

そこで、オルーを中心とするチームはCP-67を拡張し、社内用の版を作りました[4]。手元のModel 67の上に、仮想記憶の新機能を備えたSystem/370を、仮想マシンとして再現したのです[3][4]。その中で動かしたのが、冒頭のCP-370でした[4]。いまある機械の中に「まだない機械」を作り、その上でOSを育てたことになります。

<figure class="history-figure history-figure--carry">
<div class="hf-panel hf-panel--new">
<p class="hf-title">ケンブリッジ<br>仮想マシンの中で試す</p>
<div class="hf-vm hf-vm--wide"><div class="hf-item"><div class="hf-pic"><img src="../images/ibm-vm-370-figures/diskpack.webp" width="480" height="349" alt="" loading="lazy"></div><p class="hf-label">試作のソフト「CP-370」</p></div><img src="../images/ibm-vm-370-figures/virtual.webp" width="480" height="267" alt="" loading="lazy"><p class="hf-label">仮想のSystem/370<br>（手元にない機械）</p></div>
<div class="hf-band hf-slab"><strong>拡張したCP-67</strong><span>仮想記憶の新機能まで再現する</span></div>
<div class="hf-item hf-base"><div class="hf-machine"><img src="../images/system-360-figures/s360-large.webp" width="590" height="367" alt="" loading="lazy"></div><p class="hf-label">Model 67の実機<br>（手元にある機械）</p></div>
</div>
<div class="hf-carry"><p class="hf-label">1971年<wbr>1月末に<wbr>持ち込む</p><div class="hf-arrow" aria-hidden="true"></div></div>
<div class="hf-panel hf-panel--emu">
<p class="hf-title">エンディコット<br>試作機の上で動かす</p>
<div class="hf-item"><div class="hf-pic"><img src="../images/ibm-vm-370-figures/diskpack.webp" width="480" height="349" alt="" loading="lazy"></div><p class="hf-label">試作のソフト「CP-370」</p></div>
<div class="hf-item hf-base"><div class="hf-machine"><img src="../images/system-360-figures/s360-medium.webp" width="320" height="281" alt="" loading="lazy"></div><p class="hf-label">Model 145の試作機<br>（新機能を備えた実機）</p></div>
</div>
<figcaption>図3：まだない機械を、いまある機械の中に。[3][4]を基に筆者作成。基本の関係だけを示した。実際には、仮想マシンをさらに重ねて試している。円盤の束は、持ち込んだソフトを表したもの。絵はAIで生成したイメージで、実物の再現ではない。</figcaption>
</figure>

ヴァリアンによると、CP-370の不具合は、1970年末までに仮想マシンの中で取り除かれていました[4]。翌年1月末、エンディコットの試作機に持ち込むと、最初の起動で立ち上がります[4]。チームの一人チャーリー・ソールズベリー（Charlie Salisbury）は、まだ作られていない機械のためのソフトを、仮想マシンの上で開発できると示せたと、当時の社内報で語りました。ヴァリアンが引用しています[4]。

Model 67の上にSystem/370を再現する仕組みは、IBMのほかの開発拠点にも広がりました[4]。ヴァリアンによれば、のちに主力となるOS「MVS」の開発者も、これを頼りにしていました。それがVM自身の存続にもつながったのではないかと、ヴァリアンは見ています[4]。

並行して、製品化の準備も進んでいました。

## 1972年8月2日、4つのOSの1つとして発表

製品化を担ったのは、1969年に研究所から分かれた開発グループです[4]。1970年夏にSystem/370版の開発を始め、オルーたちの成果を取り入れていきました[4]。ヴァリアンによると、費用を出す部門がなく、保守部門から移る人たちの給料を元の部門に負担してもらって人を増やしました[4]。

1972年8月2日、IBMは仮想記憶に対応する4つのOSを発表しました[5][8]。その1つが「VM/370」です。IBMは、種類の違うOSを1台で同時に動かせ、新しいOSへの移行にも役立つと説明しました[1]。

たとえば、いまのOSで給与計算を続けながら、別の仮想マシンで新しいOSを試せます。機械をもう1台用意しなくても、移行の準備を進められるわけです。提供は同年11月、まずModel 135と145向けに始まりました[1][4][14]。

その後の道のりは、平坦ではありませんでした。1976年8月には、ボストン近郊のバーリントンにあったVMの開発拠点が閉じ、開発はニューヨーク州のポキプシーへ移ります[4]。それでも利用は広がり、ヴァリアンによると導入は1978年末に1,000か所に達しています[4]。

## 条件がそろうのを待つか、試せる場所を作るか

CP-40から始まった系統は、現在のIBMの製品「z/VM」まで続いています[16]。CPの役割は、いまのクラウドを支えるハイパーバイザー（仮想マシンを管理する基盤ソフト）とも共通します[17]。大型機でのその後の展開は、[LPARとz/VMの記事](ibm-lpar-zvm.md)でたどります。

主な計画の外で育つものが、すべて当たるわけではありません。それでもVMの歩みをたどると、試せる場所を自分たちで作った研究者と、使いながら一緒に直した顧客の姿が見えてきます[4][9][10]。

新しいことを始めるとき、条件がすべてそろう日を待つのか。それとも、いまあるものの中に、試せる場所を作るのか。会社の主な開発計画から外れた取り組みを残すかどうかを決める前に、誰がそれを使い、誰が一緒に直しているのかを見る価値はありそうです。

次回は、本流の側のOSを取り上げます。1つのOSの中で、仕事ごとに独立した場所を用意した[MVSの記事](ibm-mvs.md)に続きます。

[連載の目次へ戻る](ibm-mainframe-series.md)

## 参考資料

1. IBM（1972年8月2日）、[Virtual Machine Facility/370の発表資料](https://www.ibm.com/support/pages/zvm/history/50th/vm370ann.pdf)、P72-91。
2. L. H. Seawright、R. A. MacKinnon（1979年）、[VM/370 — A study of multiplicity and usefulness](https://www.ibm.com/support/pages/zvm/history/50th/vm370use.pdf)、IBM Systems Journal 18巻1号、4〜17ページ。
3. R. J. Creasy（1981年）、[The Origin of the VM/370 Time-sharing System](https://www.ibm.com/support/pages/zvm/history/50th/vm370ori.pdf)、IBM Journal of Research and Development 25巻5号、483〜490ページ。開発した本人の論文。
4. Melinda Varian（1991年4月版）、[VM and the VM Community: Past, Present, and Future](https://www.leeandmelindavarian.com/Melinda/neuvm.pdf)、23〜57、67〜68、82〜89ページ。VMの利用者の立場でまとめた歴史。当事者の私信や、付録のDave Tuttleの回想（主に138〜147ページ）を含む。
5. IBM（1972年8月2日）、[IBM News: Virtual Storage Announcement Special](https://www.ibm.com/support/pages/zvm/history/50th/370inews.pdf)。社内報。
6. 米国対IBM訴訟の提出資料、[Historical Narrative — The 1960s](https://archive.org/details/bitsavers_charlesRivit14971part2Jul80_43225678)（1980年）、418〜435、506ページ。IBM側が提出したもの。
7. 同、[第3部](https://archive.org/details/bitsavers_charlesRivit14971part3Jul80_31643018)、1466ページ。System/370でTSSを使い続けた顧客の記録。
8. Emerson W. Pughほか（1991年）、[『IBM's 360 and Early 370 Systems』](https://mitpress.mit.edu/9780262517201/ibms-360-and-early-370-systems/)、MIT Press、360〜365、482〜487、638ページ。
9. Computer History Museum（2009年）、[Oral History of Richard (Dick) Bayles](https://archive.computerhistory.org/resources/access/text/2013/03/102701990-05-01-acc.pdf)、7〜11ページ。
10. Computer History Museum（2009年）、[Oral History of Frank Belvin](https://archive.computerhistory.org/resources/access/text/2013/03/102702246-05-01-acc.pdf)、12〜13ページ。
11. L. W. Comeau（1982年）、[CP/40 — The Origin of VM/370](https://leeandmelindavarian.com/Melinda/JimMarch/CP40_The_Origin_of_VM370.pdf)。開発した本人の論文。
12. R. P. Parmeleeほか（1972年）、[Virtual storage and virtual machine concepts](https://bitsavers.trailing-edge.com/pdf/ibm/IBM_Systems_Journal/112/ibmsj1102B.pdf)、IBM Systems Journal 11巻2号、109〜115ページ。
13. P. H. Gum（1983年）、[System/370 Extended Architecture: Facilities for Virtual Machines](https://www.ibm.com/support/pages/zvm/history/50th/s370eavm.pdf)、530〜533ページ。
14. Datapro（1975年3月）、[IBM System/370](https://www.bitsavers.org/pdf/datapro/datapro_reports_70s-90s/IBM/70C-491-04_7503_IBM_System_370.pdf)、70C-491-04jj（機種別の提供時期）、70C-491-04qq（VM/370の項）。
15. Multicians.org、[Multicsの歴史](https://www.multicians.org/general.html)、2.1.3節。
16. IBM、[z/VM History: Timeline](https://www.ibm.com/support/pages/zvm/history/timeline.html)。
17. IBM、[What is a virtual machine?](https://www.ibm.com/think/topics/virtual-machines)
