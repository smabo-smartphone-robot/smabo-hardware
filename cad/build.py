"""部品のスクリプトを実行し、STEP と STL をリポジトリの step/・stl/ に書く。

    python build.py                 # すべての部品
    python build.py tilt_post base  # 名前を指定した部品だけ

書き出す場所は、step/・stl/ にある同じ名前のファイルのフォルダー。
stl/ に同じ名前のファイルがないときは、step/ と同じ名前のフォルダーに書く。
"""
import glob
import os
import runpy
import shutil
import sys
import tempfile

HERE = os.path.dirname(os.path.abspath(__file__))
ROOT = os.path.dirname(HERE)


def folder(name, ext, required=True):
    """step/ か stl/ の中で、その部品のファイルがあるフォルダー（組み立ての assembly/ は除く）"""
    found = [p for p in glob.glob(os.path.join(ROOT, ext, "**", name + "." + ext), recursive=True)
             if os.sep + "assembly" + os.sep not in p]
    if not found and not required:
        return None
    if len(found) != 1:
        raise SystemExit("%s: %s/ に同じ名前のファイルが %d 個あります" % (name, ext, len(found)))
    return os.path.relpath(os.path.dirname(found[0]), os.path.join(ROOT, ext))


def main():
    names = sys.argv[1:] or sorted(os.path.basename(p)[:-3] for p in glob.glob(os.path.join(HERE, "parts", "*.py")))
    sys.path.insert(0, HERE)
    with tempfile.TemporaryDirectory() as tmp:
        for name in names:
            sub = {"step": folder(name, "step")}
            sub["stl"] = folder(name, "stl", required=False) or sub["step"]
            mod = runpy.run_path(os.path.join(HERE, "parts", name + ".py"))
            s = mod["make"]()
            if "PRINT_DOWN" in mod:   # 印刷の向きに回す
                s = mod["print_pose"](s, mod["PRINT_DOWN"])
            mod["save"](s, os.path.join(tmp, name + ".step"), os.path.join(tmp, name + ".stl"))
            for ext in ("step", "stl"):
                dst = os.path.join(ROOT, ext, sub[ext])
                os.makedirs(dst, exist_ok=True)
                shutil.copyfile(os.path.join(tmp, name + "." + ext), os.path.join(dst, name + "." + ext))
            print(name, "->", sub["step"], sub["stl"])


if __name__ == "__main__":
    main()
