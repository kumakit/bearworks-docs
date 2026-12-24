# Parallel Sysplexでは、複数のz/OSがどう協調するのか？

同じ商品について、注文処理が残り在庫を減らそうとしたときに、別のシステムが店頭販売の結果を反映するとします。両方が同じ古い在庫数を読んで更新すると、後に書き込んだ処理が先の変更を上書きしかねません。処理を分担しながら、同じデータを安全に扱うにはどうすればよいのでしょうか。

[前回の記事](ibm-lpar-zvm.md)では、1台のIBM Zに独立して起動できるLPARを作りました。今回は視点を変えて、**複数のz/OSが一つの業務をどう分担するか**を見ていきます。

## 1. 複数のz/OSを、協調する構成にする

**Parallel Sysplex**は、複数のz/OSが通信し、共通の業務を協調して処理できる構成です。同じ実機の別々のLPARにz/OSを置くことも、複数の実機に分けることもできます。Db2のデータ共有を使う構成では、複数のDb2サブシステムが一つのデータ共有グループに参加し、同じデータベースを読み書きします。[1][2]

## 2. Coupling Facilityで、ロックやキャッシュを調整する

**Coupling Facility（CF）**は、システム間でロック情報やキャッシュなどを共有するための機能です。Db2の例では、各システム上のDb2がCFを使って更新を調整しつつ、共有ディスク上の同じデータを扱います。図の上段は処理を行う側、下段はそれぞれが利用する共有の機能と保存先です。[1][2][3]

<figure class="system-diagram">
  <div class="system-diagram__column">
    <strong>z/OS A</strong><br>
    Db2 A<br>
    注文処理
  </div>
  <div class="system-diagram__column">
    <strong>z/OS B</strong><br>
    Db2 B<br>
    店頭販売
  </div>
  <span aria-hidden="true">↕</span>
  <span aria-hidden="true">↕</span>
  <div class="system-diagram__row">
    <strong>両方のDb2が利用</strong><br>
    CFで調整し、ディスクを共有
  </div>
  <div class="system-diagram__column">
    <strong>CF</strong><br>
    ロック<br>キャッシュ
  </div>
  <div class="system-diagram__column">
    <strong>共有ディスク</strong><br>
    在庫データ
  </div>
  <figcaption>図1　二つのDb2がCFで更新を調整し、それぞれ共有ディスク上の在庫データを扱う。下段は二つの共有資源を並べて示す。[1][2][3]</figcaption>
</figure>

たとえば、Db2 Aが更新したいデータに対してロックを取り、Db2 Bが競合する更新をしようとすると、Bはロックが解放されるまで待ちます。また、変更前のページをBが手元のキャッシュに持っている場合、CFを使ってそのコピーを無効にできます。Bは次にそのページが必要になったとき、更新後の内容を取得します。ロックは競合する操作の順序を調整し、キャッシュの無効化は古いコピーの再利用を防ぎます。[2][3]

## 3. 仕事を分担できる構成と、停止時の運用を考える

複数のメンバーで処理を受け付けられるようにしておくと、計画停止などで一部を外したときに、残るメンバーに処理を寄せられます。どこまで業務を継続できるかは、残る側の容量、接続の切り替え、CFや共有ディスクの構成にも依存します。[1][4]

ここまで、アドレス空間、仮想マシン、LPAR、そして複数のOSの協調と、扱う単位を広げてきました。次回の[Linux on IBM Z](ibm-linux-on-z.md)では、同じ基盤上で異なる種類のOSを使い分ける例を見ていきます。

[連載の目次へ戻る](ibm-mainframe-series.md)

## 参考資料

1. IBM、[The z/OS sysplex](https://www.ibm.com/docs/en/zos-basic-skills?topic=sysplex-zos)。z/OS間の協調とCoupling Facility。
2. IBM、[Db2 data sharing](https://www.ibm.com/docs/en/db2-for-zos/12.0.0?topic=concepts-db2-data-sharing)。データ共有グループ、ロック、共有ディスク。
3. IBM、[Introduction to Db2 for z/OS](https://www.ibm.com/docs/en/SSEPEK_13.0.0/pdf/db2z_13_introbook.pdf#page=185)。グループバッファープールとキャッシュの無効化。
4. IBM、[Planning for coupling facility availability for data sharing](https://www.ibm.com/docs/en/db2-for-zos/12.0.0?topic=environment-planning-coupling-facility-availability-data-sharing)。CFの障害分離、接続性、構成上の条件。
