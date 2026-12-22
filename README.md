# SL₂ の log Calabi–Yau 開部分のミラー対称性

2026-12-22 / v0.3　日本語研究草稿

[研究方針](00_research_plan.md) → [主稿](papers/sl2-logcy-mirror.tex)・[研究ノート](01_research_notes.md)・[作業指示](AGENTS.md)

[分類側](https://github.com/uedakazushi/sl2-logcy) の具体的な開部分について、wrapped 深谷圏の同値類と、係数を動かすことで生じる自己同値を調べる。主稿には次の証明を収録した。査読・形式検証・新規性の確定は未実施。

| 問い | 現在の結論 |
| --- | --- |
| Newton 多角形は何で決まるか | [§3](papers/sections/proper.tex) の固有写像の面積不等式と等号剛性、[§4](papers/sections/center.tex) の二周期化。通常のホモトピー型は面積だけで決まる。 |
| 台形の全 wrapped HMS に何が必要か | [§5](papers/sections/nccr.tex) で切断数の上限とその達成に同値な HMS を証明。一般の上限達成は未証明。 |
| 楕円型の圏はどんな対称性を持つか | [§6](papers/sections/elliptic.tex)・[§7](papers/sections/hidden.tex) の球面と中心固定作用。[§8](papers/sections/lattice.tex) で整数モノドロミー像、31個の部分トーラスを除く標識付きモジュライ、周期による大域復元。 |
| 滑らかな準射影ミラーがあるなら何か | [§9](papers/sections/numerical.tex) で数値格子と平坦性・有理切断、[§10](papers/sections/generic.tex) で巻き数、[§11](papers/sections/models.tex) で一般ファイバーを決定。[§12](papers/sections/resolution.tex) の系12.5で一つの圏に帰着。HMS は未証明。 |
| ミラー候補で何が計算できるか | [§12](papers/sections/resolution.tex) でクレパント解消、七成分、二対象の形式性、平坦変形と D₆ 格子を独立に構成・計算。 |
| A 側とどこまで比較できたか | [§13](papers/sections/pair.tex) で実球面と移送球面の二対象が生成する部分圏のミラー同値を証明。形式変形の中心指標は一係数まで。点条件つき正則二角形の個数を計算し、閉開写像との比較が残る。 |
| どの族が区別できるか | [§14](papers/sections/fricke.tex) の系14.3で楕円型、D₄ 型、単元階数二以上を整理。D₄ の中心の六係数は未決定。[§15](papers/sections/period.tex) は二つの二次切断族の標識付き局所周期座標。 |

### 楕円型の主問題

二次式の零点を SL₂ から除き、射影閉包の二次切断と無限遠の交線がともに滑らかな場合を扱う。中心の二座標を p, q とする。候補は

$y^2=x(x-p)^2+(pqx)^2$

の平面三次曲線による射影閉包を解消した三次元多様体。まず [定理11.1](papers/sections/models.tex) と [定理12.1・12.3、命題12.4](papers/sections/resolution.tex) を参照。[定理13.1](papers/sections/pair.tex) は二対象の部分圏の同値を与える。次は二つの変形パラメータの積の係数を閉開写像で決め、中心上で比較する。

## 再現方法

LuaTeX-ja と和文フォントを含む TeX Live、latexmk、BibTeX、検算には Python 3.9 以上の標準ライブラリを使う。リポジトリ直下で実行する。

```sh
latexmk
python3 scripts/check.py
```

VS Code ではリポジトリ全体を開き、LaTeX Workshop から主稿をビルドする。出力は `build/sl2-logcy-mirror.pdf` と同名の SyncTeX。Git ではソースと[文献](papers/references.bib)を管理する。

[検算](scripts/check.py) は61多角形の有理指標での符号の跳び、30台形の双対半群の有限範囲、126組の固有値での補間と端点変換、偶数符号変更群の跡、D₆ の部分格子の指数、判別式の係数、座標変換とブローアップの各チャートでの代入、D₄ の可能単項式を確認する。位相・Floer 理論・HMS の証明を機械検証するものではない。
