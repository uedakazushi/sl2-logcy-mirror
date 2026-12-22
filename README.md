# SL₂ の log Calabi–Yau 開部分のミラー対称性

2026-12-22 / v0.5　日本語研究草稿

[研究方針](00_research_plan.md) → [主稿](papers/sl2-logcy-mirror.tex)・[研究ノート](01_research_notes.md)・[作業指示](AGENTS.md)

[分類側](https://github.com/uedakazushi/sl2-logcy) の具体的な開部分について、wrapped 深谷圏の同値類と、係数を動かすことで生じる自己同値を調べる。主稿には次の証明を収録した。査読・形式検証・新規性の確定は未実施。

| 問い | 現在の結論 |
| --- | --- |
| Newton 多角形は何で決まるか | [§3](papers/sections/proper.tex) の固有写像の面積不等式と等号剛性、[§4](papers/sections/center.tex) の二周期化。通常のホモトピー型は面積だけで決まる。 |
| 台形の全 wrapped HMS に何が必要か | [§5](papers/sections/nccr.tex) で切断数の上限とその達成に同値な HMS を証明。一般の上限達成は未証明。 |
| 楕円型の圏はどんな対称性を持つか | [§6](papers/sections/elliptic.tex)・[§7](papers/sections/hidden.tex) の球面と中心固定作用。[§8](papers/sections/lattice.tex) で整数モノドロミー像、31個の部分トーラスを除く標識付きモジュライ、周期による大域復元。 |
| 滑らかな準射影ミラーがあるなら何か | [§9](papers/sections/numerical.tex) で数値格子と平坦性・有理切断、[§10](papers/sections/generic.tex) で巻き数、[§11](papers/sections/models.tex) で一般ファイバーを決定。[§12](papers/sections/resolution.tex) の系12.5で一つの圏に帰着。HMS は未証明。 |
| ミラー候補で何が計算できるか | [§12](papers/sections/resolution.tex) でクレパント解消、七成分、二対象の形式性、平坦変形と D₆ 格子を独立に構成・計算。 |
| どこまで HMS が成立するか | [§13](papers/sections/pair.tex)・[§14](papers/sections/neck.tex) の二球面の同値と閉開写像の比較から、[定理16.1](papers/sections/third.tex) で三球面と [三曲線](papers/sections/axes.tex) の生成する部分圏の同値を証明。 |
| 中心の作用まで一致するか | [§15](papers/sections/pair-center.tex) の冪零項と二次不変量、[定理16.7](papers/sections/detection.tex) の全非正次数での制限の単射性を用いる。三対象上で p↦U、q↦V+W、核は (pq)。強い R 線形性は未解決。 |
| 全圏の生成元は何か | [§17](papers/sections/cocores.tex) で十四個の実余芯のうち八個を選んで生成。[§18](papers/sections/bounded.tex) で有界な余芯の自己射と半回転の積を計算。[§19](papers/sections/generators.tex) では八つの直線束で生成し、充満忠実な関手の存在に全 HMS を帰着。 |
| 全圏での比較はどこまで進んだか | [式 (20.1)](papers/sections/comparison.tex) の一因子と七直線束も分裂生成する。[系20.5](papers/sections/corner.tex) は一般点の Euler 形式の行列式公式。[定理20.6](papers/sections/faces.tex) で全射複体を個別に同定。[命題20.11](papers/sections/products.tex) により二項積の比較に一つの非消滅が残る。 |
| どの族が区別できるか | [§21](papers/sections/fricke.tex) の系21.3で楕円型、D₄ 型、単元階数二以上を整理。D₄ の中心の六係数は未決定。[§22](papers/sections/period.tex) は二つの二次切断族の標識付き局所周期座標。 |

### 楕円型の主問題

二次式の零点を SL₂ から除き、射影閉包の二次切断と無限遠の交線がともに滑らかな場合を扱う。中心の二座標を p, q とする。候補は

$y^2=x(x-p)^2+(pqx)^2$

の平面三次曲線による射影閉包を解消した三次元多様体。まず [定理11.1](papers/sections/models.tex) と [定理12.1・12.3、命題12.4](papers/sections/resolution.tex) を参照。

[§16](papers/sections/third.tex) の三対象は中央ファイバーの L₊、E₂、L₋ 上の次数 −1 の直線束に対応する。三対象の Hochschild 中心の被約化は三本の形式的な座標軸の和である。外側の対は p 軸へ、E₂ を含む二対はそれぞれ q 軸へ写る。全圏の比較では、三球面への射に加え、無限遠の楕円曲線上の [実閉曲線](papers/sections/ovals.tex) を使う。

八対象の対応はまだ候補である。現在の核心は [式 (20.2)](papers/sections/products.tex) の積 $u_{X'}t$ が非零かどうかで、係数は $cp$、$c\in\mathbb C$ まで決まる。これが非零なら冪等元と中心を保ったコホモロジー代数の同型が得られる。全 wrapped HMS にはさらに高次積までの比較が必要である。特に [命題19.3](papers/sections/generators.tex) と系20.12により、各頂点の自己射が形式的でも生成系全体は形式的にならない。

## 再現方法

LuaTeX-ja と和文フォントを含む TeX Live、latexmk、BibTeX、検算には Python 3.9 以上の標準ライブラリを使う。リポジトリ直下で実行する。

```sh
latexmk
python3 scripts/check.py
```

VS Code ではリポジトリ全体を開き、LaTeX Workshop から主稿をビルドする。出力は `build/sl2-logcy-mirror.pdf` と同名の SyncTeX。Git ではソースと[文献](papers/references.bib)を管理する。

[検算](scripts/check.py) は61多角形の有理指標での符号の跳び、30台形の双対半群の有限範囲、126組の固有値での補間と端点変換、偶数符号変更群の跡、D₆ の部分格子の指数、判別式の係数、座標変換とブローアップの各チャートでの代入、三球面の交点次数と巻き数、三曲線の遠端座標、不変函数の小行列式、長さ14までの巡回語、臨界点の指数、余芯の消去順、八対象の多重次数の行列式、直像を保つ因子の加減、D₄ の可能単項式を確認する。位相・Floer 理論・HMS の証明を機械検証するものではない。
