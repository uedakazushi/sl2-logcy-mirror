# トーラス上の円錐曲線束と wrapped 深谷圏

2026-12-25 / v0.23

[研究方針](00_research_plan.md) → [主稿](papers/sl2-logcy-mirror.tex) · [研究ノート](01_research_notes.md) · [作業指示](AGENTS.md)

- 主稿の [§3](papers/sections/proper.tex) の固有非零次数写像の面積・辺長不等式と等号剛性、[§4](papers/sections/center.tex) の二周期化により、面非退化な二次元多角形で固有ホモトピー型と圏の分類が一致する。[§5](papers/sections/nccr.tex) は台形の全 wrapped HMS の必要十分条件を証明。所要の切断族の存在は未証明。

SL₂ の [楕円型](https://github.com/uedakazushi/elliptic-logcy/blob/main/papers/quadric.tex) と [二円錐曲線・Fricke 補集合](https://github.com/uedakazushi/d4-logcy/blob/main/papers/fricke-pairs.tex) の全同値は各リンク先の独立稿で扱う。

## 再現

LuaTeX-ja と和文フォントを含む TeX Live、BibTeX、latexmk、Python 3.9 以上の標準ライブラリを用いる。リポジトリ直下で実行する。

```sh
latexmk papers/sl2-logcy-mirror.tex
python3 scripts/check.py
```

LaTeX Workshop の既定レシピでも build/ に PDF と SyncTeX を生成する。61多角形の符号と30台形の半群の有限検算であり、一般の存在や Floer 理論は未検証。未査読。
