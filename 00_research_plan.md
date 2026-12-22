# SL₂ の log Calabi–Yau 開部分のミラー対称性

2026-12-22 / v0.7

## 研究固有の方針

[作業指示](AGENTS.md) と本方針が入口。[主稿](papers/sl2-logcy-mirror.tex) に証明、[ノート](01_research_notes.md) に未完部分の着手法、[README](README.md) に再現手順を置く。研究全体の入口は [research-hub](https://github.com/uedakazushi/research-hub)。

[sl2-logcy](https://github.com/uedakazushi/sl2-logcy/tree/6698996bb42edd57c819dde5ed6ea4699533bd91) の抽象同型分類を出発点に、どの離散データを wrapped 深谷圏が記憶し、どの連続データが移送と周期に現れるかを問う。分類が完成する前に個別の方程式で定理を証明する。代数的な分類の網羅性は同研究に委ねる。[toric4-mirror](https://github.com/uedakazushi/toric4-mirror/tree/720dcef416cc771207f0fce44c1a989f44a099a6) の整数次数付き中心からの多角形復元は既存の出発点である。

### 草稿で証明した範囲

- **中心課題の到達点**。[定理20.28・系20.32](papers/sections/eighth.tex) に楕円型の全 wrapped HMS の証明案を収録。係数は複素数、整数次数付き、冪等完備な完全包の R 線形 dg 森田同値（p,q の定数倍を許す）。ミラーは中心上の y²=x(x−p)²+(pqx)² の射影閉包のクレパント解消 Y∗。底全体での同値で、基点の有界余芯 A₊ を O_{D₃}[−1] に移す。査読・形式化による確定はしていない。
- **証明の構造**。四点付き曲線に対応する五対象から [定理20.24](papers/sections/seven.tex) で二つの制限米田加群を認識して七行を保つ R 線形同値を得る。$E_2$ だけを縮約した Y₀ を使い、第八対象を補題20.30と20.31で認識。Drinfeld 商からの dg 代数の復元（補題20.27）を二度使う。最後は Anno–Logvinenko の判定による相対球状捻りの二乗を許すため、個々の七行との同時両立は未確定。

- **楕円型の中心結果**。[§§6–7](papers/sections/elliptic.tex) と [§8](papers/sections/lattice.tex) で整数モノドロミーは Hom(D₆, ℤ²) ⋊ (SL₂(ℤ) × W(D₅))。全平行移動が中心を固定する移送の像にある。実球面の軌道は整数中間ホモロジーを生成し、楕円型の標識付き対は二重留数と射影周期で大域復元できる。[§9](papers/sections/numerical.tex) で固有対象の数値格子と余芯による同変な分裂を得る。
- **ミラーが存在する場合の必要条件**。滑らかな準射影多様体との森田同値を仮定したとき、平坦性、有理切断、相対 Picard 数七を証明。[§10](papers/sections/generic.tex) の巻き数、[§11](papers/sections/models.tex) の Mordell–Weil 群と指数の議論から一般ファイバーは y²=x(x−p)²+(pqx)² に限る。対応する有理楕円曲面 X₁₄₁ 自体は Miranda–Persson の既知の曲面。
- **仮定なしの代数側**。[§12](papers/sections/resolution.tex) で七成分の解消 Y∗ と二本の (−1,−1) 曲線を構成。二球状対象の自己射 dg 代数は形式的で、変形の二変数 α, β に対し q=0, p=αβ。商数値格子 D₆ で二本は ε₀±ε₅ となる。幾何的ミラーの存在問題はこの解消への HMS に帰着する。
- **三対象の部分圏の HMS**。全圏の同値を仮定せず、[§13](papers/sections/pair.tex) の二角形から [§14](papers/sections/neck.tex) で閉入力と自己射の出力を順に取り出し、p=cαβ の c≠0 を証明。[§15](papers/sections/pair-center.tex) は冪零根基と Gerstenhaber 括弧まで調べる。[定理16.1](papers/sections/third.tex) では第三の弧を加え、三つの球面の生成する部分圏と [三曲線 L₊, E₂, L₋](papers/sections/axes.tex) 上の次数 −1 の直線束の生成する部分圏を同定した。二方向の三角形のポテンシャルが高次積を消す。主な入力は Ganatra の巡回模型と Davison の単位の厳密化。
- **中心上の比較**。[定理16.7](papers/sections/detection.tex) は三組の二対象への制限が全ての非正次数の Hochschild コホモロジーで同時に単射であることを示す。系16.8で三対象の中心の被約化は三本の形式軸。被約化前に p↦U, q↦V+W、核は (pq)。三項の複体での q の零ホモトピーの二乗も両側で非零かつ一致する（式 (16.3)）。R 線形 dg 同値の十分条件は未確立。
- **楕円型の全圏での比較**。[定理17.1](papers/sections/cocores.tex) で八つの実余芯が分裂生成し、固有対象に対する数値評価は整数基底。[定理17.4](papers/sections/ovals.tex) により有界な余芯は一般階数・次数が零となる。[§18](papers/sections/bounded.tex) の自己射と積から、[§19](papers/sections/generators.tex) の八本の直線束の代わりに、[式 (20.1)](papers/sections/comparison.tex) の一因子と七直線束で比較する。こちらも全圏を分裂生成する。定理19.2はこの解消の完全圏からの充満忠実な dg 準関手が同値となることを示す。
- **五対象の HMS**。[定理20.16](papers/sections/marked.tex) で幾何的ミラーを仮定せず、中心を p で局所化した全圏と Y∗ の同じ開集合の完全圏を同定。p,q の定数倍を許す。五対象の R 線形同値は底全体に成立する。Lekili–Polishchuk の四点付き曲線のモジュライ、全圏の滑らかさ、符号反転、巻き数、[定理9.1](papers/sections/numerical.tex) の数値格子を組み合わせた。系20.19で全 SH の階数と一次の斉次自由基底を得る。[§10](papers/sections/generic.tex) の一次の微分は標的の無捩れ性を使わず巻き数から排除する。
- **八対象の比較と障害**。[系20.5](papers/sections/corner.tex) は一般点の Euler 形式、[定理20.6](papers/sections/faces.tex) は全射複体の個別の同定。[命題20.11](papers/sections/products.tex) の有限傾きの議論に [補題20.13](papers/sections/half-square.tex) の半回転の二乗を合わせ、定理20.12で通常の積を同定した。ところが [定理20.23](papers/sections/obstruction.tex) の錐からの射は式 (20.1) では像が (p) と R に分かれ、行を保つ同値が存在しない。最後の二行の余芯を式 (20.8) に替えると生成性と上の結果を保ちこの障害が消える。依存する幾何的入力は Ganatra–Pardon–Shende、Lazarev、Pomerleano §4.4 の短い弦の議論と中心上での有限性・双対性。
- [§21](papers/sections/fricke.tex) は D₄ 型の中心を六係数の二重被覆に絞り、単元を決定。楕円型・D₄ 型・単元階数二以上のリストは二周期化の後も区別できる。二周期化は整数次数付き圏の係数拡大。[§22](papers/sections/period.tex) は二族の局所周期座標を与える。周期は付加データである。
- [§3](papers/sections/proper.tex) の固有非零次数写像の不等式と等号剛性、[§4](papers/sections/center.tex) の二周期化により、面非退化な二次元多角形で固有ホモトピー型と圏の分類が一致する。[§5](papers/sections/nccr.tex) は台形の全 wrapped HMS の必要十分条件を証明。所要の切断族の存在は未証明。
- Floer 理論は Chan–Pomerleano–Ueda、Ganatra–Pomerleano、Pomerleano、Ganatra と Zhao の巡回理論、Bosshard のコボルディズム定理などに依存する。参照箇所は主稿と [文献](papers/references.bib) を参照。全て未査読。新規性の確定と形式検証は未実施。

### 次の課題と到達基準

1. 最優先は楕円型の全 HMS の証明案の独立監査と公表用原稿への整理。[ノート](01_research_notes.md) を入口に、五対象の部分圏を構成する Floer 計算と、その後の純粋に代数的な二回の復元を分けて点検する。特に [補題20.27](papers/sections/seven.tex) の dg 商の自然性、補題20.30の二候補の網羅性、補題20.31の相対捻りを確認する。次の数学的課題は二候補の実際の判別と三球面の像の決定である。
   - 並行して、三対象に対する R 線形構造の高次の比較を進める。定理16.7から、負次数の Hochschild 類に入る障害は三つの二対象で同時に検査できる。各対の比較で使うホモトピーの選択を揃える必要がある。
   - 独立検証では [補題20.8](papers/sections/faces.tex) の角での正の移動、Pomerleano の第一頁の生成と [命題20.11](papers/sections/products.tex) の有限傾きの比較、[半回転の積](papers/sections/half-square.tex) の共通移動と正則性、五対象の極小模型への中心と対称性の移行を点検する。[§14](papers/sections/neck.tex) の有限長の評価と二種類の退化の貼り合わせは三球面の比較として別途点検し、[補題9.2](papers/sections/numerical.tex) の負の巡回理論と局所化、余芯による分裂、[§10](papers/sections/generic.tex) の巻き数と括弧の比較も確認する。
2. D₄ の式 (21.1) の係数を決める。まず平方完成後の重み差一の二項を調べ、中央ファイバーで現れる曲線と特異点の型を決定する。随伴次数だけでは積の低次項は決まらない。
3. 台形では系5.6を使い、一つのコンパクト対象による試験と射の次数集中を先に示す。全圏の同値には定理5.1の上限達成が必要。中心の同定だけでは足りない。
4. 固有写像・圏の分類と楕円型のモノドロミーは独立に読める。証明の精査後、査読用には論理的なまとまりで分割を検討する。輪型全体、とくに非アフィンな直線除去例の wrapped 圏は未着手。

## 共通原則と保存許可

- 数学的重要性、新規性、理解の深化、応用、正確性、実現可能性を総合して目標を更新する。実質的変更では理由、解決済みの点、残る点を現行方針に統合する。
- 証明済み・仮定付き・未完・予想・計算を分け、根拠と証明箇所を示す。原稿への収録、今回の検証、形式証明、新規性を別に扱う。誤りは依存する結論と要約・hubにも反映する。先行研究は一次資料で仮定と結論を確かめ、Introductionに位置付けを記す。
- 日本語 LuaLaTeX の本文を `papers/sl2-logcy-mirror.tex` に置く。価値ある成果と証明を現行論文に、論文外の有用な計算や障害をノートに統合する。日付・版と参照を揃え、会話・日誌・旧版や中間出力を蓄積しない。再開に必要な資料と再現資産を保持する。
- GitHub の main が正本。区切りごと、長時間なら15〜30分を目安に、承諾を求めず通常コミットと main への反映を行う。並行変更を保持し、force push、Actions の追加・起動、生成 PDF の追跡は行わない。Library は移行前の bundle、移行後の push 不可時の緊急保存または別途指定に用いる。既存資料を無断削除しない。
- 組版・計算・参照を検査し、対象 repo の保存後に research-hub の該当項目を最新内容に基づいて更新する。到達点、確実性、核心、次手、依存、再開先、実確認日を保つ。各検証と両リポジトリへの反映の成否を分けて報告する。
