# Linuxはなぜスマートフォンとクラウドの基盤になったのか？

[前回](unix-history-distributions.md)は、Linuxカーネルに周辺ソフトウェアを組み合わせ、配布・保守するディストリビューションを見ました。今回は、その基盤がパソコンやサーバーの枠を超えて利用されるようになった理由を考えます。

## 1. サーバーが必要なときだけ増やせる時代へ

従来、企業はサーバーの購入・設置・管理を行い、将来の負荷を見積もって機器を用意する必要がありました。2006年8月、AmazonはEC2のベータ版を発表し、仮想サーバーを必要に応じて起動し、停止できるサービスを提供し始めました。[1]

仮想化は物理機器を直接意識する必要を減らします。対応するOSのイメージを複製すれば、同じ環境を複数の仮想マシンに展開できます。Linuxを使ったWebシステムにも、この仕組みが利用されてきました。もちろん、クラウドで動作するOSはLinuxに限りません。

## 2. AndroidはLinuxディストリビューションと同じなのか？

AndroidもLinuxカーネルを利用します。ただし、一般的なPC向けLinuxと同じアプリがそのまま動くわけではありません。Androidは独自のアプリケーション実行環境（ART）やフレームワーク、ハードウェア抽象化層などを備えます。[2]

<figure class="system-diagram">
  <div class="system-diagram__column"><strong>一般的なLinuxサーバー</strong><br>Webアプリ・シェル・パッケージ管理</div>
  <div class="system-diagram__column"><strong>Android</strong><br>モバイルアプリ・ART・フレームワーク</div>
  <span class="system-diagram__arrow" aria-hidden="true">↓</span>
  <div class="system-diagram__row"><strong>Linuxカーネルという共通の設計基盤</strong><br>プロセス・メモリ・デバイスなどを管理</div>
  <figcaption>図1　Linuxを利用していても、上位のソフトウェア層は用途ごとに異なる。実機のカーネル構成も同一とは限らない。</figcaption>
</figure>

Androidの例は、OSの中でも、他の用途に引き継げる部分と作り替える部分があることを示しています。カーネルの再利用と、製品全体の互換性は別の問題です。

## 3. 仮想マシンからコンテナへ

仮想マシンでは、通常それぞれにゲストOSのカーネルが存在します。Linuxコンテナでは、ホストのLinuxカーネルを共有して複数のアプリケーションを分離した環境で動かします。

この分離には、プロセスから見える資源の範囲を分ける名前空間（namespaces）や、CPU・メモリなどの資源利用を管理するcontrol groups（cgroups）が利用されます。[3][4]

2013年にDockerが公開され、アプリケーションと依存関係をイメージとしてまとめ、別の環境でも起動しやすくする仕組みが広まりました。[5]

<figure class="system-diagram">
  <div class="system-diagram__column"><strong>仮想マシンA／B</strong><br>アプリ＋各ゲストOS・カーネル<br>仮想化基盤</div>
  <div class="system-diagram__column"><strong>LinuxコンテナA／B</strong><br>アプリ＋依存ライブラリ<br>共有するホストカーネル</div>
  <span class="system-diagram__arrow" aria-hidden="true">↓</span>
  <div class="system-diagram__row">どちらも物理マシンの計算資源を活用できるが、分離の仕組みは異なる</div>
  <figcaption>図2　仮想マシンとLinuxコンテナの概念比較。実際には仮想マシンの中でコンテナを動かす構成も多い。</figcaption>
</figure>

コンテナの軽量性は、分離方式が仮想マシンと同じであることを意味しません。CPUアーキテクチャ、カーネル機能、権限設定などの違いによって、実行条件は変わります。

## 4. 大量のコンテナをどう管理するか？

Googleの社内システムBorgなどで蓄積された知見を背景に、2014年にKubernetesがオープンソースプロジェクトとして始まり、2015年にバージョン1.0が公開されました。[6][7]

Kubernetesは、複数のマシンにコンテナ化された処理を配置し、指定した状態に近づけるよう管理する仕組みです。例えばWebアプリを3つ稼働させる設定なら、障害で一つ停止したときにコントローラーが代替のPodを起動するよう調整できます。ただし、データベースの整合性やバックアップ、安全なアプリケーション更新まで自動的に保証するものではありません。

## 5. UNIXから続くもの

UNIXが普及させた考え方には、個別のプログラムを組み合わせることや、機器に依存する部分を切り分けることがありました。Linuxとその周辺のソフトウェアは、その考えを別の実装や共同開発の形で発展させてきました。

クラウド時代には、サーバー全体やアプリケーションの実行環境も交換・再配置できる単位として扱われます。企業システムの更新では、どの層を共通化でき、どの層に固有のデータや業務ルールが残るかを考えることが大切です。

[連載目次](unix-history-series.md) ｜ [次の連載：AppleのOS再生史](apple-os-history-series.md)

## 参考資料

1. AWS（2006年）、[Amazon EC2 Beta](https://aws.amazon.com/blogs/aws/amazon_ec2_beta/)。仮想サーバーを必要に応じて起動するサービスの発表。
2. Android Open Source Project、[Architecture overview](https://source.android.com/docs/core/architecture)。Androidのソフトウェア層。
3. Linux Kernel documentation、[Control Group v2](https://docs.kernel.org/admin-guide/cgroup-v2.html)。資源管理の仕様。
4. Kubernetes、[User Namespaces](https://kubernetes.io/docs/concepts/workloads/pods/user-namespaces/)。コンテナの名前空間による分離の例。
5. Docker、[What is a Container?](https://www.docker.com/resources/what-container/)。コンテナとイメージ、2013年の公開。
6. Kubernetes（2024年）、[Kubernetesの10年間の歴史](https://kubernetes.io/ja/blog/2024/06/06/10-years-of-kubernetes/)。プロジェクトの発表と1.0への道のり。
7. Kubernetes（2015年）、[Borg: The Predecessor to Kubernetes](https://kubernetes.io/blog/2015/04/borg-predecessor-to-kubernetes/)。Googleのクラスタ管理とKubernetesの関係。
