# cad

寸法を数字で決めて形を作る部品のスクリプトです。
Open CASCADE を Python から使う OCP で、STEP と STL を書き出します。

| ファイル | 中身 |
|---|---|
| `cadlib.py` | 箱・円柱・角柱・ピンなどを作り、足したり引いたりする道具 |
| `parts/<部品の名前>.py` | 部品ごとの形。寸法は、スクリプトの最初に名前のついた数で書く |
| `build.py` | 部品のスクリプトを実行し、`step/`・`stl/` の同じ名前のファイルを書き直す |

## 使い方

```bash
pip install -r requirements.txt
python build.py                 # すべての部品
python build.py tilt_post       # 名前を指定した部品だけ
```

形を変えるときは、`parts/` のスクリプトの数を変えて `build.py` を実行します。
STEP と STL は、同じスクリプトからいっしょに書き出されます。
STL の三角形の細かさは、`cadlib.py` の `STL_LIN`（mm）と `STL_ANG`（rad）で決めます。

## English

Parametric scripts for the parts in `parts/`.
They use OCP (Open CASCADE for Python) and write both STEP and STL.
Run `python build.py` (or `python build.py <part>`) to rewrite the files in `step/` and `stl/`.
Dimensions are named constants at the top of each script in `parts/`.
