# SL₂ の log Calabi–Yau 開部分のミラー対称性

2026-12-22 / v0.1　日本語研究草稿

[研究方針](00_research_plan.md) → [主稿](papers/sl2-logcy-mirror.tex)・[研究ノート](01_research_notes.md)・[作業指示](AGENTS.md)

[分類側](https://github.com/uedakazushi/sl2-logcy) の具体的な開部分について、wrapped 深谷圏の同値類と、係数を動かすことで生じる自己同値を調べる。主稿には次の証明を収録した。査読・形式検証・新規性の確定は未実施。

| 問い | 現在の結論 |
| --- | --- |
| Newton 多角形は何で決まるか | [§3](papers/sections/proper.tex) の固有写像の面積不等式と等号剛性、[§4](papers/sections/center.tex) の二周期化。通常のホモトピー型は面積だけで決まる。 |
| 台形の全 wrapped HMS に何が必要か | [§5](papers/sections/nccr.tex) で切断数の上限とその達成に同値な HMS を証明。一般の上限達成は未証明。 |
| 楕円型の圏はどんな対称性を持つか | [§6](papers/sections/elliptic.tex) の八次元の球面軌道と算術的モノドロミー。[§7](papers/sections/hidden.tex) で中心を固定する作用、tilting 不存在、幾何的ミラーの種数一曲線族と特殊ファイバーの制約。 |
| どの族が区別できるか | [§8](papers/sections/fricke.tex) の系8.3で楕円型、D₄ 型、単元階数二以上を整理。D₄ の中心の六係数は未決定。[§9](papers/sections/period.tex) は二つの二次切断族の標識付き局所周期座標。 |

## 再現方法

LuaTeX-ja と和文フォントを含む TeX Live、latexmk、BibTeX、検算には Python 3.9 以上の標準ライブラリを使う。リポジトリ直下で実行する。

```sh
latexmk
python3 scripts/check.py
```

VS Code ではリポジトリ全体を開き、LaTeX Workshop から主稿をビルドする。出力は `build/sl2-logcy-mirror.pdf` と同名の SyncTeX。Git ではソースと[文献](papers/references.bib)を管理する。

[検算](scripts/check.py) は61多角形の有理指標での符号の跳び、30台形の双対半群の有限範囲、126組の固有値での補間と端点変換、偶数符号変更群の跡、D₄ の可能単項式を確認する。位相・Floer 理論・HMS の証明を機械検証するものではない。
