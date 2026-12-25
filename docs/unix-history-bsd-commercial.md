# UNIXはなぜ多くの種類に分かれたのか？ ── BSD・DEC・SGIの時代

[UNIXからLinuxへ：目次](unix-history-series.md) / [前回：C言語とUNIXの設計思想](unix-history-portability.md)

移植しやすいUNIXは大学から企業へ広がりました。一方、ハードウェアや利用目的に合わせた独自の改良が行われたため、UNIXは一つの製品ではなく、多くの系譜を持つOSになっていきます。

## 1. 大学で発展したBSDと商用UNIX

カリフォルニア大学バークレー校はAT&TのUNIXにさまざまな改良を加え、その成果をBSD（Berkeley Software Distribution）として配布しました。

初期のBSDはAT&T UNIXへの追加プログラムを中心としたものでしたが、3BSD以降はOS本体も含むようになります。ただし当時はAT&Tのコードが含まれており、現在の自由に利用できるBSDとはライセンス条件が異なります。[1]

4.2BSDにはTCP/IPのネットワーク機能とソケットを用いた通信の仕組みが組み込まれ、ネットワーク上のコンピュータ同士をつなぐ基盤として重要な役割を果たしました。[2]

一方、AT&Tは商用のSystem III、System Vを展開します。各社はこうした系譜を基にしながら、相互の技術も取り入れて製品化しました。BSD系とSystem V系は完全に独立した二陣営ではありません。

<figure class="system-diagram">
  <div class="system-diagram__row"><strong>ベル研究所・AT&TのUNIX</strong></div>
  <div class="system-diagram__arrow">↓</div>
  <div class="system-diagram__column">
    <strong>BSD</strong><br>
    大学で機能を拡張<br>TCP/IP・ソケットなど
  </div>
  <div class="system-diagram__column">
    <strong>System III・System V</strong><br>
    AT&Tの商用UNIX系譜<br>各メーカーも採用
  </div>
  <div class="system-diagram__row">技術が相互に取り込まれ、多様な製品へ</div>
  <figcaption>図1：UNIXの代表的な分岐。系譜を単純化して示しています。</figcaption>
</figure>

## 2. DEC：VAXからRISC、そしてAlphaへ

最初のUNIXが動いたPDP-7を作ったDEC（Digital Equipment Corporation）も、自社のUNIXを製品化しました。

1980年代のULTRIXは、VAXシリーズ向けに提供され、やがてMIPSのRISCプロセッサを採用したDECstationでも動きました。1989年のDECstation 3100は、DEC初のRISCワークステーションです。[3] 1990年のULTRIX技術資料によれば、4.2BSDとSystem V Release 2などの技術を取り込んでいました。[7]

DECは1990年代に自社の64ビットRISCプロセッサAlphaを投入します。1993年にはAlpha向けの64ビットUNIX、DEC OSF/1の出荷を開始しました。これはOpen Software Foundationの技術を基礎にしたもので、後にDIGITAL UNIX、さらにTru64 UNIXと呼ばれるようになります。[3][4]

ULTRIXとDIGITAL UNIXは、単に名称が変わった同一の製品ではありません。ハードウェアとOSの基盤を変えながら、既存のUNIXアプリケーションの利用を継続できるようにしたのです。

## 3. SGI：UNIXで3DCGを扱う

Silicon Graphics（SGI）はグラフィックス処理に強いワークステーションを開発しました。1980年代後半のIRIS 4Dシリーズでは、MIPSのRISCプロセッサが採用されます。[5]

同社のOSであるIRIXは、System Vを基盤にBSDの拡張も取り入れたUNIXです。たとえば1992年のPersonal IRISの技術資料には、その構成が説明されています。[6]

SGIの強みは、UNIXの利用環境に高性能なグラフィックス処理を組み合わせたことです。設計、科学分野の可視化や映像制作など、対話的に複雑な画像を扱う仕事を支えました。

<figure class="system-diagram">
  <div class="system-diagram__column">
    <strong>DECstation・Alpha</strong><br>
    ULTRIX・DEC OSF/1<br>
    科学技術計算や開発
  </div>
  <div class="system-diagram__column">
    <strong>SGIのIRIS・Indigo</strong><br>
    IRIX<br>
    3Dグラフィックス・可視化
  </div>
  <div class="system-diagram__row">共通するUNIXの基盤を用途ごとに拡張</div>
  <figcaption>図2：ワークステーションとUNIXの広がり。用途は代表例です。</figcaption>
</figure>

## 4. メーカーの技術はその後どう受け継がれたのか？

DECは1998年にCompaqに買収され、Compaqも2002年にHPと統合されました。[8] 一方、DECでVMSの開発に携わったDave CutlerはMicrosoftへ移り、Windows NTの開発を率いました。コードが直接受け継がれたという意味ではなく、技術者の経験が別のOS開発へつながった例です（[AppleとWindows NTの比較](apple-os-history-nt-comparison.md)）。

SGIも、特定メーカーのハードウェアを超えて技術を残しました。1992年にSGIが導入したOpenGLは、WindowsやLinuxなどでも用いられるグラフィックスAPIになりました。[9] またIRIXに由来するファイルシステムXFSもLinuxで利用されています。[10] 技術の継承には、人材の移動、共通仕様、ソフトウェアの移植という異なる経路があるのです。

## 5. 共通のOS文化と互換性の課題

この時代、メーカーごとに異なるCPUとOSが競いましたが、UNIXのコマンドやC言語の開発環境を使う文化は共通していました。ソースコードに互換性がある場合でも、異なる機種向けの実行ファイルがそのまま動くわけではありません。

商用製品の多くはライセンスとハードウェアの制約もありました。次回は、こうした状況の中で自由に利用・改変できるUNIX互換環境を目指したGNUプロジェクトを紹介します。

## 参考資料

1. UC Berkeley, [Berkeley Software Distribution records](https://oac.cdlib.org/findaid/ark%3A%2F13030%2Fhb2b69n7b5)
2. Marshall K. McKusick et al., [The Design and Implementation of the 4.4BSD Operating System](https://docs.freebsd.org/en/books/design-44bsd/)
3. DEC, [Digital Computing Timeline](https://archive.computerhistory.org/resources/text/DEC/dec.digital_%28DEC%29_timeline_1957-1997.102630354/timelinetext.htm)・[DECstation 3100](https://archive.computerhistory.org/resources/text/DEC/dec.digital_%28DEC%29_timeline_1957-1997.102630354/1989-5.htm)
4. Compaq (1999), [Tru64 UNIX 5.0 Installation Guide](https://www.manualzz.com/doc/13482058/compaq-5.0-tru64-unix-installation-guide)
5. Computer History Museum, [Silicon Graphics and Graphics Workstations](https://www.computerhistory.org/revolution/story/219)
6. Silicon Graphics (1992), [V30/35 System Integrator's Guide](https://www.bitsavers.org/pdf/sgi/personal_iris/007-5015-020_V30_35_System_Integrators_Guide_1992.pdf#page=10)
7. DEC (1990), [ULTRIX Technical Summary](https://www.bitsavers.org/pdf/dec/vax/ultrix-32/4.0_Jun90/AA-MG63B-TE_ULTRIX_Technical_Summary_Jun90.pdf#page=9)
8. Computer History Museum、[Digital Equipment Corporation (DEC)](https://www.computerhistory.org/brochures/d-f/digital-equipment-corporation-dec/)。Compaqへの買収とHPとの統合。
9. Khronos Group（2009年）、[Khronos Releases Streamlined OpenGL 3.1 Specification](https://www.khronos.org/news/press/khronos-releases-streamlined-opengl-3.1-specification)。SGIによる導入と対応OS。
10. Linux Kernel documentation、[The SGI XFS Filesystem](https://docs.kernel.org/admin-guide/xfs.html)。IRIXを起源とするXFS。

次の記事：[GNUプロジェクト](unix-history-gnu.md)
