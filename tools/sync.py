"""让本仓（旧版春秋图）与单仓 lidai-yutu 的春秋卷同步：python tools/sync.py <lidai-yutu 仓库路径>，再 python run.py。

从 <lidai-yutu>/eras/chunqiu/ 取：
  content/seeds.txt、content/links.txt   归属点与各点所落的归属点（原样复制）
  content/features.py                    条目、节点、政权（原样复制，再把本仓的 STATE_COLORS、FALLS 两段接回去：
                                         单仓的颜色改由全局色板定、灭国表改成 falls.tsv，本仓旧版页面照旧用这两段）
  content/en/                            英文（原样复制，再把本仓的灭国表英文 fall:* 与它的指纹接回去）
  engine.json                            疆域：转成 content/territory.json（tools/territory.py）
本仓的页面模板、配色、界面不动。复制前先核对两边的节点、政权次序相同，不同就停下。
"""
import importlib.util, json, re, shutil, subprocess, sys
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
if len(sys.argv) != 2:
    sys.exit(__doc__)
LY = Path(sys.argv[1]).resolve() / "eras" / "chunqiu"
if not (LY / "era.toml").exists():
    sys.exit(f"{LY} 不是单仓的春秋卷")
C = ROOT / "content"

def load(p):
    spec = importlib.util.spec_from_file_location("f" + str(abs(hash(p))), p)
    m = importlib.util.module_from_spec(spec); spec.loader.exec_module(m); return m

mine, theirs = load(C / "features.py"), load(LY / "content" / "features.py")
if [s[0] for s in mine.STATES] != [s[0] for s in theirs.STATES]:
    sys.exit("两边 STATES 的政权或次序不同，本仓的 STATE_COLORS 对不上：先手工补色再同步")

# features.py：单仓的文件 + 本仓的配色、灭国表
old = (C / "features.py").read_text(encoding="utf8")
new = (LY / "content" / "features.py").read_text(encoding="utf8")
def block(s, a, b):
    i, j = s.index(a), s.index(b); return s[i:j]
colors = block(old, "# 配色：浅色 / 深色", "# ---------------- 时间节点 ----------------")
falls = block(old, "# 年表里的灭国条目", "# ---------------- 国都 ----------------").rstrip("\n") + "\n"  # 去掉段尾空行，免得每同步一次多一行
HEAD_NEW = "# 颜色不在这里定：按政权全局 ID 统一在单仓的 global/palette.toml（《规范-页面》第三节），同一政权跨卷同色。\n"
HEAD_OLD = "# 本仓（旧版页面）由 tools/sync.py 从单仓 lidai-yutu 的春秋卷同步：除 STATE_COLORS、FALLS 两段外与单仓的这个文件相同，改内容先改单仓。\n"
FALLS_NEW = "# 灭国表（年表的「某亡」与图例里划掉的本期新亡）在 content/falls.tsv，九卷同一写法，见 core/web/falls.py\n"
for a in (HEAD_NEW, FALLS_NEW, "# ---------------- 时间节点 ----------------"):
    if a not in new: sys.exit(f"单仓 features.py 的写法变了，找不到：{a.strip()[:30]}…")
new = new.replace(HEAD_NEW, HEAD_OLD, 1)
new = new.replace("# ---------------- 时间节点 ----------------", colors + "# ---------------- 时间节点 ----------------", 1)
new = new.replace(FALLS_NEW, falls, 1)
(C / "features.py").write_text(new, encoding="utf8")

for f in ("seeds.txt", "links.txt"):
    shutil.copyfile(LY / "content" / f, C / f)

# 英文：单仓的 + 本仓的灭国表英文
dump = lambda o, p: p.write_text(json.dumps(o, ensure_ascii=False, indent=1, sort_keys=True) + "\n", encoding="utf8")
keep_misc = {k: v for k, v in json.load(open(C / "en" / "misc.json", encoding="utf8")).items() if k.startswith("fall:")}
keep_lock = {k: v for k, v in json.load(open(C / "en" / "zh.lock.json", encoding="utf8")).items() if k.startswith("misc|fall:")}
shutil.rmtree(C / "en"); shutil.copytree(LY / "content" / "en", C / "en")
misc = json.load(open(C / "en" / "misc.json", encoding="utf8")); misc.update(keep_misc); dump(misc, C / "en" / "misc.json")
lock = json.load(open(C / "en" / "zh.lock.json", encoding="utf8")); lock.update(keep_lock); dump(lock, C / "en" / "zh.lock.json")

subprocess.run([sys.executable, str(ROOT / "tools" / "territory.py"), str(LY.parent.parent)], check=True)
print("已同步。接着运行 python run.py 重建 docs/index.html")
