"""把单仓 lidai-yutu 春秋卷统一疆域引擎的结果转成本仓旧版页面用的疆域：content/territory.json。

  python tools/territory.py <lidai-yutu 仓库路径>

读 <lidai-yutu>/eras/chunqiu/engine.json（引擎的结果，入库）。每个节点写三样，与原来 src/build.py 栅格分区画出来的写法相同：
  s  各国疆域环（键是国名，环的编码同 GEO.land：经纬度 ×100 的差分）
  l  国名注记位置 [经度, 纬度, 面积（0.05° 格数）, 内切半径（度）]：陆上最大的一块与飞地，最多 3 处
  w  共主着色的「周天下」外缘：引擎政权层的「周」（王畿与奉周诸侯合成一片）
节点年份与本仓 content/features.py 的 SNAPS 逐个核对，国名与 STATES 核对，对不上就停下。
"""
import importlib.util, json, sys
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
if len(sys.argv) != 2:
    sys.exit(__doc__)
ENG = Path(sys.argv[1]) / "eras" / "chunqiu" / "engine.json"
E = json.load(open(ENG, encoding="utf8"))
spec = importlib.util.spec_from_file_location("features", ROOT / "content" / "features.py")
F = importlib.util.module_from_spec(spec); spec.loader.exec_module(F)

if E.get("era") != "chunqiu":
    sys.exit(f"{ENG} 不是春秋卷的结果（era = {E.get('era')}）")
keys = E["meta"]["keys"]
states = [s[0] for s in F.STATES]
if [keys[str(i)] for i in range(len(keys))] != states:
    sys.exit("engine.json 的单位次序与 features.py 的 STATES 不同")
if len(E["nodes"]) != len(F.SNAPS):
    sys.exit(f"节点数不同：engine.json {len(E['nodes'])}，features.py {len(F.SNAPS)}")
ZHOU = states.index("周")
out = []
for nd, (y, *_) in zip(E["nodes"], F.SNAPS):
    if int(nd["t"]) != y * 12 + 11:
        sys.exit(f"节点年份对不上：engine.json t={nd['t']}，features.py {y}")
    s = {keys[u]: E["geom"][g] for u, g in nd["u"].items()}
    l = {keys[u]: L for u, L in nd["ul"].items()}
    w = E["geom"][nd["pu"][str(ZHOU)]] if str(ZHOU) in nd.get("pu", {}) else []
    out.append({"y": y, "s": s, "l": l, "w": w})
meta = {"from": "lidai-yutu/eras/chunqiu/engine.json", "input": E["meta"].get("input"), "nodes": len(out)}
dst = ROOT / "content" / "territory.json"
dst.write_text(json.dumps({"meta": meta, "snaps": out}, ensure_ascii=False, separators=(",", ":")) + "\n", encoding="utf8")
print(f"{dst}：{len(out)} 个节点，{dst.stat().st_size // 1024} KB")
