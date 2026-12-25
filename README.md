# SL₂ の log Calabi–Yau 開部分のミラー対称性

2026-12-25 / v0.22　日本語研究草稿

[研究方針](00_research_plan.md) → [主稿](papers/sl2-logcy-mirror.tex)・[円錐曲線束の独立稿](papers/conic-bundles.tex)・[研究ノート](01_research_notes.md)・[作業指示](AGENTS.md)

[分類側](https://github.com/uedakazushi/sl2-logcy) の具体的な開部分について、wrapped 深谷圏の同値類と、係数を動かすことで生じる自己同値を調べる。中心目標は **D₄ 型の全 wrapped HMS**。楕円型の全圏の同値と三球面の対応も主稿に収める。固有写像の剛性と台形の判定は独立稿の §§3–5 にまとめた。査読・形式検証・新規性の確定は未実施。

| 問い | 現在の結論 |
| --- | --- |
| 周囲を与えずにどちらの同値を適用できるか | [系24.1](papers/sections/intrinsic-mirror.tex) で [分類稿 v0.107 の定理44.4, 系44.15](https://github.com/uedakazushi/sl2-logcy/tree/dbab38901d3e09f0d5334b02176434afd3ff184d/papers) を使用。端・臨界長の条件は不要。一般ファイバーが同じ D₄ でも中間交叉形式の階数が 4 になる種数二の族は対象外。 |
| 二円錐曲線の周期で何が分かるか | [§23](papers/sections/d4-marked.tex) で標識付き空間を五次元トーラスから21個の部分トーラスを除いたものと同定。成分を順序付けた族の周期を保つ移送は対の射影同型から来る。両ミラーの自己同値の数値的作用は [系24.2](papers/sections/intrinsic-mirror.tex)。 |
| A³ 内の滑らかな Fricke 三次曲面の補集合 X₅ ではどうなるか | [定理24.24・系24.26](papers/sections/fricke-mixed.tex) に全 wrapped HMS と SH⁰ の証明案。[二つの商](papers/sections/fricke-localization.tex) の核を [消滅路](papers/sections/fricke-route.tex) と [二項表示](papers/sections/fricke-kernel.tex) で同定。余芯は平面の構造層のシフト。[自己射環](papers/sections/fricke-self.tex) は [巻き数の上界](papers/sections/fricke-real.tex) でも求まる。注意24.25ではこの上界を使わない。移送と混合射の独立検証、閉軌道とテータ基底の対応が残る。 |
| Newton 多角形は何で決まるか | 独立稿 [§3](papers/sections/proper.tex) の固有写像の面積不等式・向き別の辺長差の上界・等号剛性、[§4](papers/sections/center.tex) の二周期化。通常のホモトピー型は面積だけで決まる。 |
| 台形の全 wrapped HMS に何が必要か | 独立稿 [§5](papers/sections/nccr.tex) で切断数の上限とその達成に同値な HMS を証明。一般の上限達成は未証明。 |
| 楕円型で次数零の代数に帰着できるか | [系2.5](papers/sections/geometry.tex) で、中心上の一般点で残る対象は必ず一次自己射を持つ。ホモロジー的切断も傾斜生成元も存在しない。全 HMS の証明を使わない。 |
| 楕円型の圏はどんな対称性を持つか | [§3](papers/sections/elliptic.tex)・[§4](papers/sections/hidden.tex) の球面と中心固定作用。[§5](papers/sections/lattice.tex) で整数モノドロミー像、31個の部分トーラスを除く標識付きモジュライ、周期による大域復元。系5.7はこの族内で F³ を保つ移送を対の射影同型で実現する。 |
| 滑らかな準射影ミラーがあるなら何か | [§6](papers/sections/numerical.tex) で数値格子と平坦性・有理切断、[§7](papers/sections/generic.tex) で巻き数、[§8](papers/sections/models.tex) で一般ファイバーを決定。[§9](papers/sections/resolution.tex) の系9.5で一つの圏に帰着。 |
| ミラー候補で何が計算できるか | [§9](papers/sections/resolution.tex) でクレパント解消、七成分、二対象の形式性、平坦変形と D₆ 格子を独立に構成・計算。 |
| 三球面には何が対応するか | [§10](papers/sections/pair.tex)・[§11](papers/sections/neck.tex) の二球面の同値と閉開写像の比較から、[定理13.1](papers/sections/third.tex) で三球面と [三曲線](papers/sections/axes.tex) の生成する部分圏の同値を証明。 |
| 中心の作用まで一致するか | [§12](papers/sections/pair-center.tex) の冪零項と二次不変量、[定理13.7](papers/sections/detection.tex) の全非正次数での制限の単射性を用いる。三対象上で p↦U、q↦V+W、核は (pq)。[系19.11](papers/sections/eighth.tex) は全圏の同値から三対象の R 線形同値を構成。 |
| 全圏の生成元は何か | [§14](papers/sections/cocores.tex) で十四個の実余芯のうち八個を選んで生成。[§15](papers/sections/bounded.tex) で有界な余芯の自己射と半回転の積を計算。[§16](papers/sections/generators.tex) では八つの直線束で生成し、充満忠実な関手の存在に全 HMS を帰着。 |
| 全圏での比較はどこまで進んだか | [定理17.12](papers/sections/half-square.tex) で一因子と七直線束、八余芯の通常の積を同定。[定理18.1](papers/sections/marked.tex) で五対象の R 線形 HMS と、p≠0 上の全圏の HMS。[定理18.8](papers/sections/obstruction.tex) で行の選択を判別。[定理19.1](papers/sections/seven.tex) で修正後の七対象、[定理19.5](papers/sections/eighth.tex) で楕円型の全 wrapped HMS の証明案を収録。 |
| 三球面が生成するのはどの部分か | [定理20.1・系20.2–3](papers/sections/mckay.tex) で、五余芯の右直交圏を Klein 四元群の導来 McKay 対応で記述。その原点台が三球面の完全包に等しい。中心の軸上の単純対象と第四の球状対象も決まる。 |
| どの族が区別できるか | [§21](papers/sections/fricke.tex) の系21.3で楕円型、D₄ 型、単元階数二以上を整理。[§22](papers/sections/period.tex) は二つの二次切断族の標識付き局所周期座標。 |

### D₄ 型の現在地

**[定理 C・定理21.41](papers/sections/d4-modifying.tex) に条件 (L) を使わない全 wrapped HMS の証明案を収録。** [分類側の定理27.1](https://github.com/uedakazushi/sl2-logcy/tree/9debc1ac45d4d9e2919f6708b338a58d895591bf) に対応する、二本の滑らかな円錐曲線が二点で横断する族を扱う。複素数体上、整数次数付きの完全包と解消の完全圏の中心線形 dg 森田同値を主張する。有限段の作用、角での摂動、継続と積を一次資料と照合し、濾過の比較を補強した。定理全体は未査読である。

1. [二重被覆と解消](papers/sections/d4-model.tex) は P=e(sh−e), z²=P(P−4h)。s が可逆なところは D₄ 特異点を持つ Fricke 三次曲面と乗法群の積。原点上の五曲線から局所傾斜束の階数 1,1,1,1,2,2 を得る。
2. [三つのテータ積](papers/sections/d4-theta.tex) と [完全トーラスへの閉開写像](papers/sections/d4-torus.tex) は独立な計算。後者により SH⁰ の六係数を規格化後 (0,−4,0,−2,4,1) とする証明案がある。平滑化した境界の内側に Tonkonog の定理を適用し、外側の切り口のみを非退化に変え、二動径の最大値原理と作用の下限から傾き 5/4 の段へ戻す。三成分は局所系の捻りで分離する。
3. [実単体による切断の構成案と生成判定](papers/sections/d4-section.tex) を [原点での判定と二軸の数値検査](papers/sections/d4-six.tex) に接続した。切断を含む六対象について、射の次数零への集中と、二軸でのファイバー次元から作る行列の非退化で十分。代数側の表の行列式は 40。[系21.22](papers/sections/d4-numerical.tex) では二軸の計算を固有対象に対する数値的独立性で置き換えられる。
4. [命題21.20](papers/sections/d4-numerical.tex) で六実領域の数値類が張る格子は階数五。一つの移送で整数基底になる。[定理21.25](papers/sections/d4-defect.tex) で一次射の長さを計算。[定理21.26、命題21.27](papers/sections/d4-recognition.tex) で用いる[半周弦の条件 (L)](papers/sections/d4-chords.tex) のうち (L2) の符号の一様性は未証明。
5. **第六の加群**は D₄ 軸の構造層の第二シジジー。[定理21.28・系21.29](papers/sections/d4-syzygy.tex) で、四つの階数一加群と一つの階数二加群にこれを加えて NCCR を構成した。この構成は (L) に依存しない。[定理21.30](papers/sections/d4-syzygy.tex) は軸上の対象による別の実現判定。
6. **第六の対象**は [定理21.32・命題21.33](papers/sections/d4-thimble.tex) の混合実形の三次元球体 W を使う拡大 J。W は E₀ とだけ半周弦を持ち、残る四対象と直交する。J の数値類は 2[E₀]−[W]。四小領域と F₋ に J を加える。同じファイバーでコンパクトな三球面 K を取り、F₋ だけからの射を残す。[系21.34](papers/sections/d4-thimble.tex) の全生成判定は六球面の数値格子に依存しない。
7. [補題21.35 とその後の継続](papers/sections/d4-thimble.tex)・[補題21.37](papers/sections/d4-real-model.tex)・[補題21.38](papers/sections/d4-growth.tex) で、閉側の重み w 以下の類は任意の非共鳴傾き m>w で表せ、開側の積は総周数濾過を保つ。四小領域では閉開写像が濾過付き同型。小領域から小領域への一般階数は 1、大領域へは両符号とも 2。大領域間の一次射は原点台。実模型の (L1), (L3) と全順序対の随伴次数加群の有限生成性も得る。
8. [補題21.39](papers/sections/d4-corner.tex)・[命題21.40、定理21.41–42](papers/sections/d4-modifying.tex) で、五成分を経由する射による商が ℂ であることから、残る自己準同型環の深さ三と HW¹(F₋,F₋)=0 を導く。E₀,E₁,E₂,E₃,J,F₋ が傾斜生成し、原点での完備化後は上の六加群に対応する。[系21.43](papers/sections/d4-modifying.tex) は、その加法閉包を大域的に上記 NCCR の射影加群の圏と同定する。対して元の六実領域は分裂生成せず、大領域間に一次射が両向きに一本ずつ残る。上記の移送でも次数集中は得られない。
9. **[定理21.45](papers/sections/d4-global.tex)** で E₀ から F₋, F₊ への射加群を、中心全体でそれぞれ Z₋, Z₊ の行列と同定する。傾斜生成元の自己射環は頂点を指定して End_R(D) となる。F₊ 自身の像は原点外で [系21.47](papers/sections/d4-global.tex) の加群になるが、原点での完全複体には一次コホモロジーが残る。
10. **[定理21.46・定理21.48](papers/sections/d4-global.tex)** で右直交圏を決定する。四小領域と F₋ のみなら N 頂点に残る ℂ[s] で生成される。六実領域全てなら D₄ 軸の原点を除く各点の寄与の直和である。各点の生成元の自己射 dg 代数は微分零の H*(S¹×S²,ℂ) と擬同型である。[系21.49](papers/sections/d4-global.tex) により、原点で完備化した代数の完全圏では右直交圏が零になる一方、六実領域は分裂生成しない。
11. **[系21.50・命題21.51](papers/sections/d4-global.tex)** で、四小領域と J の右直交圏は K が生成し、K の像は原点の U 頂点の単純加群になる。上半平面を通る迂回では HW¹(F₊,K)=ℂ だけが残る。F₊ の完備局所での極小射影複体には U が最左項の次数 −1 に一度だけ現れる。
12. **[補題21.52・定理21.53–54](papers/sections/d4-global.tex)** で、F₊ 自身の像を中心全体で三項複体 U → L ⊕ N → N として決定する。L は四つの階数一加群の和。両微分を多項式行列で与えた。N 頂点の商への導来制限は次数 0,1 の ℂ[s] → ℂ[s] で、微分は s 倍。
13. [研究ノート](01_research_notes.md) に作用の符号、異なる傾きの比較、二通りの階数評価の依存関係をまとめた。次の独立検証は W, K の移送に伴う次数と向き、拡大 J と自己射の深さ、二頂点での三項複体。

### 楕円型の読み方

主稿の定理 A は全圏の同値、定理 B は階数二のミラーと三球面の対応である。解消の幾何だけを読むには [§9.4](papers/sections/bidegree.tex) から始められる。[§9.5](papers/sections/bidegree.tex) で射影二次曲面の標準ミラーと比較する。次の表の最後の列だけが圏同値に依存する。

| 最初に吹く軸（式 (9.11)） | 対称な解消からフロップする曲線 | 最初に吹く軸の底での像 | 往復に対応する逆球状捻りの対象 |
| --- | --- | --- | --- |
| A | L₋ | p=0 | K₁ |
| B | L₊ | p=0 | K₀ |
| C | E₂ | q=0 | Kₘ |

[定理9.7・命題9.8](papers/sections/bidegree.tex) は Hori–Vafa 模型 $pu(1-u)v(2q-v)=1$ の二重次数 (2,2) の閉包を使う。被約特異集合を一度に吹いた解消と三次曲線の解消が底上で同型になる。表の最後の列と、特異三軸への収縮の導来直像の核が五余芯の右直交圏に一致することは [系20.5](papers/sections/mckay.tex) による。球状捻りは圏論的に取る。

[定理9.9・系9.10](papers/sections/bidegree.tex) では Pech–Rietsch の三項をどう割り当てるかを固定すると、四解消のうち標準ミラーの指定の開同型が延びるものが一つに決まる。臨界スキームは四解消とも p=q, p⁴=4p。[命題9.11](papers/sections/bidegree.tex) は Gross–Siebert の二つの原始テータ函数の全混合トレースと二点形式の非退化性を与える。Floer 基底全体の同定と Fukaya–Seidel 圏の同値は主張しない。

### 楕円型の主問題

二次式の零点を SL₂ から除き、射影閉包の二次切断と無限遠の交線がともに滑らかな場合を扱う。中心の二座標を p, q とする。ミラーは

$y^2=x(x-p)^2+(pqx)^2$

の平面三次曲線による射影閉包を解消した三次元多様体。**底全体での全圏の同値は [定理19.5](papers/sections/eighth.tex)** にまとめた。係数は複素数、次数は対数体積形式による整数次数。未査読の長い証明であり、個々の仮定の照合と独立検証を優先する。ミラーの決定と構成は [定理8.1](papers/sections/models.tex) と [定理9.1・9.3、命題9.4](papers/sections/resolution.tex) を参照。

[§13](papers/sections/third.tex) の三対象は中央ファイバーの L₊、E₂、L₋ 上の次数 −1 の直線束に対応する。三対象の Hochschild 中心の被約化は三本の形式的な座標軸の和である。外側の対は p 軸へ、E₂ を含む二対はそれぞれ q 軸へ写る。全圏の比較では、三球面への射に加え、無限遠の楕円曲線上の [実閉曲線](papers/sections/ovals.tex) を使う。

**中心を p で局所化すると全圏が同値になる。** [定理18.1・系18.4](papers/sections/marked.tex) は、一般ファイバーとともに q=0 の二成分、pq²=4 の節点も扱う。五対象の高次積を Lekili–Polishchuk の四点付き曲線で復元した。SH の階数は順に 1,3,4,3,1 で、一次の斉次自由基底の巻き数は 0,−1,−1 である。

**底全体では対応の取り方が重要。** [式 (17.1)](papers/sections/comparison.tex) の二列はともに生成し、通常の積は全て一致するが、[式 (18.4)](papers/sections/obstruction.tex) の錐からの射の像が (p) と R になり、この八行を保つ同値は存在しない。最後の二つの余芯だけを $C_3^{++},C_3^{+-}$ に替えた式 (18.5) では、この像は両側で R になる。どちらの選択でも五対象 $X',V,U,Z_+,Z_-$ の生成する部分圏は底全体で同値である。五対象の曲線族の特異直線を含む開集合は $uv=qr^3,\ 1+2qr\ne0$ である。

**全圏への拡張には dg 商を二度使う。** [定理19.1・補題19.4](papers/sections/seven.tex) で特異直線上の制限米田加群を同定し、商の正次数消滅から七対象の自己射 dg 代数を復元する。次に [補題19.6–19.8](papers/sections/eighth.tex) で $E_2$ を一点に縮約し、第八対象の制限を二候補に絞る。[系19.9](papers/sections/eighth.tex) で p,q の定数倍を許して全同値を R 線形に取る。

**八行を同時に指定できる対応は [式 (19.4)](papers/sections/eighth.tex)** にある。命題19.10で $C_1^{--}\to C_1^{++}$ の錐から第八対象への射を調べると、二候補では次数が 0 と 2 に分かれる。相対球状捻りの二乗が必要で、式 (18.5) の修正だけでは全八行は揃わない。さらに $C_1^{++}$ を $C_1^{--}$ に替え、対応する直線束を $\mathcal O(D_0+D_1+D_2)$ と取る。系19.11で同じ全同値が三球面を三曲線の次数 −1 の直線束へ移す。命題19.12は残る六余芯の像も与える。

[命題17.11](papers/sections/products.tex) の積は、中心の p が可逆な固有対象の数値類が D₆ の中で張る階数が高々一であることから決まる。非消滅には [補題17.13](papers/sections/half-square.tex) が要る。全同値と三球面の像の証明に、§11 の二角形から閉開写像への比較は使わない。

**五つの余芯の選び方は二種類ある。** 定理18.1は曲線の復元用。定理20.1は $C_1^{--},C_1^{+-},C_1^{-+},C_2^{-+},C_2^{--}$ からの射の消滅を課す。この右直交圏には三頂点の箙で表せる心があり、頂点単純は三球面である。心の有界導来圏と右直交圏は三角圏としても同値でない。原点で自明指標に対応する第四の球状対象は $\omega_{L_+\cup E_2\cup L_-}[1]$ で、埋め込み完全 Lagrangian 球面による実現は未解決。[命題20.4](papers/sections/mckay.tex) に余芯との射と四つの積を使う必要十分条件がある。

## 再現方法

LuaTeX-ja と和文フォントを含む TeX Live、latexmk、BibTeX、検算には Python 3.9 以上の標準ライブラリを使う。リポジトリ直下で実行する。

```sh
latexmk
python3 scripts/check.py
```

`latexmk` で両稿を組版する。個別には `latexmk papers/sl2-logcy-mirror.tex` または `latexmk papers/conic-bundles.tex` を使う。VS Code ではリポジトリ全体を開き、LaTeX Workshop から各稿をビルドする。共通の `preamble.tex` と `geometry.tex` の root は主稿を指す。出力は `build/sl2-logcy-mirror.pdf`、`build/conic-bundles.pdf` とそれぞれの SyncTeX。Git ではソースと[文献](papers/references.bib)を管理する。

[検算](scripts/check.py) は §23 の格子指数と21条件、§24 の四つの接触条件・二図表・平面上の中心作用と臨界点を動かす51例に加え、二項表示の行列式、129重みの次元式と実パラメータ59例の変数変換を含む。これらは有限検算であり Floer 理論の証明を検証するものではない。ほかに61多角形の有理指標での符号の跳び、30台形の双対半群の有限範囲、126組の固有値での補間と端点変換、偶数符号変更群の跡、D₆ の部分格子の指数、判別式の係数、座標変換とブローアップの各チャートでの代入、階数二の模型の逆写像・留数とフロップの座標、標準ミラーの座標と逆写像の有理点での代入、総次数18までの混合・和の Laurent 定数項、三球面の交点次数と巻き数、三曲線の遠端座標、不変函数の小行列式、長さ14までの巡回語、臨界点の指数、三通りの余芯の消去順、三成分の鎖上の切断、三球面を認識する次数式、二つの生成系の行列式、直像を保つ因子の加減、四点付き曲線の二式と特異直線の座標変換、二通りの余芯と錐の巻き数、節点への座標変換、第八対象の Euler 数と次数の上界、McKay の乗法表、五段の表現、長さ30までの禁止道、D₄ の可能単項式・接触数、125組の有理点でのトーラス座標と逆写像・分岐式・Fricke 変換・解消の第一段、二軸の次数と Gram 行列式、管の交叉数の符号を変えた行列式、八つの支持の指標、二行列の平方、軸の関係式と外積代数の作用、混合実形の方程式・二端点の位置、三球面の126有理点での値と実交点、増大度の定数・129 個の傾き窓・総周数 24 までの八種類の枝数、125組の有理点における九つの因子分解の合成（分母を払った式）、第二シジジー経由の積と二つの捻りの行列、三種類のパラメータでの分岐二面の同時基底変換、原点外での分解、N 頂点の商に使う合成、三項複体の両微分の合成と z 作用の整合、中央項から四座標を消した後の Z₊ を確認する。位相・Floer 理論・HMS の証明を機械検証するものではない。
