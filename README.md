# 春秋列国形势图

[![中文](https://img.shields.io/badge/lang-%E4%B8%AD%E6%96%87-red.svg)](README.md) [![English](https://img.shields.io/badge/lang-English-blue.svg)](README.en.md)

春秋时期（前770—前476）的交互历史地图：46 个时间节点的列国疆域（以西周灭亡前一年前772 开篇），60 个诸侯国（周、晋、楚、齐、秦、鲁、宋、卫、郑、陈、蔡、曹、许、燕、吴、越，以及虢、虞、邢、纪、莒、邾、群舒、徐等小国）与 7 支戎狄部族（赤狄、白狄、山戎、西戎、伊洛之戎、大荔、淮夷），200 多处国都、城邑、关隘的古今地名对照，以及战役、会盟与文化事件、方城与齐长城、运河、山川、周边诸族。界面中英双语，地图右上角「中 | EN」切换。

本仓是旧版页面。2026-12 起，疆域、条目、各地点的归属沿革与英文都与单仓 [lidai-yutu](https://github.com/Jackyijun/lidai-yutu) 的春秋卷（新版 https://jackyijun.github.io/lidai-yutu/chunqiu/ ）相同：疆域直接取那边统一疆域引擎算好的结果，页面的界面与配色仍是本仓原来的，没有地形晕渲。新版的春秋与战国两卷首尾相接；本仓与旧版[战国列国形势图](https://jackyijun.github.io/zhanguo-map/)在前476 / 前475 不再逐像素一致（见第五节第 4 小节）。

---

## 一、直接看

双击 **`docs/index.html`**，用任意现代浏览器（Chrome、Edge、Safari、Firefox）打开即可。

这个文件约 1.7 MB，数据、样式、脚本全部内嵌：不联网、不需要服务器、不依赖任何外部库。可以直接拷到 U 盘、发给别人，或者放到自己的网站上。

---

## 二、线上地址

https://jackyijun.github.io/chunqiu-map/

---

## 三、本地构建

改了配色、界面，或从单仓同步了内容之后才需要重新构建。需要 **Python 3.9 或更新版本**。

**macOS / Linux**

```bash
cd chunqiu-map
python3 -m venv .venv
source .venv/bin/activate
pip install -r requirements.txt
python run.py --open
```

**Windows（PowerShell）**

```powershell
cd chunqiu-map
py -m venv .venv
.venv\Scripts\Activate.ps1
pip install -r requirements.txt
python run.py --open
```

完整构建只要几秒（疆域不在本仓算），完成后会用浏览器打开新生成的 `docs/index.html`。

| 命令 | 作用 |
|---|---|
| `python run.py` | 底图缺失则下载 → 读入疆域、推出各地点的归属沿革 → 拼装 HTML |
| `python tools/sync.py ../lidai-yutu` | 从单仓的春秋卷同步内容与疆域（见第五节），之后再 `python run.py` |
| `python run.py --html` | 只重新拼装 HTML（只改了 `src/template.html`、`content/features.py` 里的文字或 `content/en/` 的英文时用，不到 1 秒） |
| `python run.py --draft` | 英文有缺译或过期时也照样出图（缺译处临时显示中文），只供预览；不加时构建会停下并列出缺译 |
| `python run.py --open` | 构建完后在浏览器中打开 |
| `python run.py --preview -632,-546` | 额外画出这几个节点的疆域草图到 `build/preview.png` |
| `python tools/preview.py -632 110,119,32,38` | 只画草图，可指定经纬范围（西,东,南,北） |

项目里已经带了底图数据（`geodata/ne/`，约 23 MB），离线也能构建。如果删掉了，`run.py` 会自动从 GitHub 下载固定版本（Natural Earth v5.1.2）。

同一份输入，构建结果逐字节一致，可以用 git 追踪改动。

构建完成后，把 docs/index.html 一起提交并推送到 sync_w_lidaiyutu 分支，线上网页会自动更新：2026-12 起 GitHub Pages 从这个分支的 /docs 发布，main 留着同步前的旧版。

---

## 四、目录结构

```
chunqiu-map/
├── run.py                 一键构建入口
├── requirements.txt
├── docs/
│   ├── index.html         ★ 成品，单文件（GitHub Pages 从这里发布）
│   └── .nojekyll          让 GitHub Pages 原样发布
├── README.md · README.en.md   中文说明 · 英文说明
├── content/               ★ 史料内容（手写，主要改这里）
│   ├── seeds.txt          491 个归属点：地名、经纬度、哪年归哪国（照单仓复制，单仓春秋、战国两卷共用）
│   ├── links.txt          城邑、关隘、战役等各点落在哪个归属点，由此推出提示框里的归属沿革（照单仓复制）
│   ├── territory.json     各节点的疆域、国名位置与周天下外缘（单仓统一疆域引擎的结果，tools/territory.py 转出）
│   ├── features.py        列国介绍、配色、部族与别名（除配色 STATE_COLORS、灭国条目 FALLS 外照单仓复制）；46 个时间节点与时间轴短名；国都、战役、关隘、
│   │                      名城、一般城邑、事件会盟、方城与齐长城、山脉、水系、湖泽、运河、诸族、灭国条目
│   └── en/                英文译文（照单仓复制，灭国条目的英文是本仓的）
│       ├── items.json     条目（国、都、战役、城邑、山川……）
│       ├── snaps.json     时间节点的标题、短名、概述
│       ├── misc.json      今省名、灭国条目、当年别名
│       ├── zh.lock.json   每条英文所据中文的指纹
│       └── GLOSSARY.md    译名体例
├── src/
│   ├── config.py          全部路径与底图参数
│   ├── fetch_data.py      下载 Natural Earth 底图
│   ├── build.py           读入疆域，按 seeds.txt 与 links.txt 推出各地点的归属沿革，输出 build/geo.json
│   ├── assemble.py        并入英文、检查缺译，把数据注入模板，输出 docs/index.html
│   ├── i18n.py            英文版的公共部分：待译字段清单、指纹
│   └── template.html      前端：页面结构、样式、交互脚本（含中英界面文字）
├── geodata/
│   ├── prov.json          今省界（简化，已编码）
│   └── ne/                Natural Earth 1:10m GeoJSON（陆地、小岛、河流、湖泊）
├── tools/
│   ├── sync.py            从单仓 lidai-yutu 的春秋卷同步内容与疆域
│   ├── territory.py       把单仓的 engine.json 转成 content/territory.json（sync.py 会调用）
│   ├── preview.py         matplotlib 疆域草图
│   └── i18n.py            英文维护：status · todo · lock · table
└── build/                 中间产物（可随时删除）
```

`src/` 原由战国图仓库的同名文件改出。2026-12 起 `build.py` 不再自己算疆域，原来的代价栅格、多源最短路与描线停用（与单仓的春秋卷第 1 段相同，只是多读一份 `territory.json`）；春秋图另有「诸侯 | 共主」两种着色（`assemble.py` 多并入 `ALLEGIANCE`，`template.html` 多了着色按钮与视野下拉框）。

---

## 五、工作原理

```
lidai-yutu/eras/chunqiu/ ─► tools/sync.py ─► content/（seeds.txt · links.txt · features.py · en/ · territory.json）

content/ + geodata/（底图） ─► build.py ─► build/geo.json ─► assemble.py ─► docs/index.html
                                                              ▲
                                   content/features.py + content/en/ + src/template.html
```

### 1. 为什么疆域要“算”出来

春秋没有现成的边界数据，史书能确定的大多是“某年某邑属某国”“某国灭某国”。所以只手写**地点 → 国家**的归属及其变化年份（`seeds.txt`），再用一张“通行代价”地图让计算机推出国与国之间的分界，让分界尽量落在山脊和大河上。

这一步在单仓 lidai-yutu 里做：统一疆域引擎（`core/engine/`）在投影平面上约 7 km 一格的代价栅格上，从当年参与分区的归属点同时做多源最短路，每一格归给走过去最近的点，再描线、平滑。引擎会护住每个归属点所在的格子，小国（如前656 的虞）也画得出来。结果存在单仓的 `eras/chunqiu/engine.json`，`tools/territory.py` 把它转成本仓的 `content/territory.json`。

本仓原来自己算疆域（0.05° 经纬格、8 邻接、海可通行），2026-12 停用：那套算法描出的界线与新版各节点有 10%—15% 的面积不同，假道伐虢前的虞也画不出来。

### 2. `build.py` 的步骤

1. **陆地**：从 Natural Earth 裁出东亚陆地，简化后编码。
2. **疆域**：从 `territory.json` 读入各节点的疆域环、国名位置和共主着色的「周天下」外缘，节点年份与 `features.py` 的 `SNAPS` 逐个核对。
3. **水系与湖泽**：Natural Earth 河流按英文名对到古名；黄河故道、济水、北洛水、伊洛、汝颍、泗水等手绘补上。
4. **地点归属**：每个城邑、关隘、战役点落在哪个归属点写在 `links.txt`，取那个点在 `seeds.txt` 里的归属变化，供提示框显示“某年属某国”。

### 3. `seeds.txt` 语法

每行一个点：

```
名称 经度 纬度 初始归属 [年份归属 ...] [^年份] [~年份]
```

- `·` 表示不属任何诸侯国（戎狄蛮夷之地，或空白）；部族也有自己的键（如 `赤狄`、`白狄`）。
- 年份用负数表示公元前，`-655晋` 表示前655 年起属晋。
- `~-350` 表示这个点从前350 起不再参与分区：为春秋小国、戎狄和战国早期补的点都带这个标记。
- `^-280` 表示这个点从前280 起才参与分区，此前不参与（如下辨、雍氏，只影响战国卷）。

例：

```
陕 111.2 34.76 虢 -655晋 -453魏 -324秦
潞 113.2 36.1 赤狄 -594晋 -453韩 -262赵 -260秦 -257赵 -247秦
下阳 111.3 34.83 虢 -658晋 -453魏 ~-350
许叶 113.52 33.58 申 -688楚 -576许 -533楚 -529许 -524楚 -506许 -390楚 ~-350
```

### 4. 与战国图的衔接

- 单仓里春秋、战国两卷共用同一份 `seeds.txt` 和同一个引擎，任何一行都不在前475 这一年变更归属，所以新版春秋前476 与战国前475 的疆域逐像素一致。
- 本仓的疆域取自单仓，因此与新版战国卷衔接；旧版战国图（zhanguo-map）仍用原来的算法，与本仓的前476 有约 10% 的面积不同，要等它也照这样同步才重新对上。
- 两图共有的国家（秦、楚、齐、晋、郑、吴、越等 28 个）在本仓与旧版战国图里同键同色，`features.py` 的 `STATE_COLORS` 里浅、深两值完全相同。新版改用单仓的全局色板（如秦按五德作黑），本仓不跟。
- 衔接以「诸侯」着色为准。「共主」着色只有春秋图有，战国图不做。

### 5. `features.py` 里有什么

| 名称 | 内容 |
|---|---|
| `STATES` · `STATE_COLORS` | 67 个政权与部族的姓氏、介绍，以及浅色 / 深色两套疆域色 |
| `STATE_KIND` · `STATE_ALIAS` | 戎狄部族（淡色虚线、不计入国数）；当年别名（前506 以前中山注记为“鲜虞”，前638 起伊洛之戎注记为“陆浑之戎”） |
| `ALLEGIANCE` | 共主着色：哪些国自立、从哪年起，附依据（楚前704 称王、前671 献天子受胙、前606 问鼎；吴前585 称王；越、蜀等不在周的封建之内，徐君称王）。未列出的诸侯一律奉周 |
| `SNAPS` · `SNAP_SHORT` | 46 个时间节点（前772 为开篇节点）：年份、标题、一段概述；时间轴上竖排的短名 |
| `FIRST` · `PERIOD0` · `PLAY_MS` | 首屏节点（前632）、第一个节点“本期”的起算年（前781 幽王即位）、播放间隔 |
| `CAPITALS` | 92 处国都，含起止年份（迁都后旧都显示为虚线框） |
| `BATTLES` | 64 场战役：年份、胜负、主将、经过 |
| `PASSES` · `CITIES` · `TOWNS` | 关隘津渡、名城要邑、一般城邑 |
| `CULTURE` | 48 处事件、会盟、人物与考古遗址 |
| `WALLS` · `RANGES` | 楚方城、齐长城；24 条山脉 |
| `NE_RIVERS` · `MANUAL_RIVERS` · `CANALS` · `MARSHES` · `NE_LAKES` · `LAKE_NOTES` · `RIV_OVERRIDE` | 水系古名、手绘河道、运河（邗沟、菏水，按开凿年份出现）、古泽薮、湖泊 |
| `PEOPLES` | 20 处周边诸族注记，按存续年份显示 |
| `FALLS` | 年表里的灭国条目：年份、亡国名、经过 |

### 6. 前端显示规则

- 战役只显示**本期**的，即上一个节点之后（不含）到本节点（含）发生的；说明栏末尾列出“本期战役”，点击即定位。
- 事件、长城、运河只显示到当前节点为止已经发生的；国都只显示当时的国都和已废的旧都。
- 戎狄部族的疆域淡色、虚线边，注记斜体，不计入顶栏的国数。
- 图例只列本期尚存的政权和本期新亡的政权（划掉），部族排在最后。
- 缩放分级：全图只显示国名、国都、战役；放大后才出现关隘、名城、一般城邑和今名。
- 着色有两种，顶栏切换：**诸侯**（各国本色，默认）与**共主**。共主着色下，周王畿为周色；受周封爵、未称王的诸侯为奉周，用周色浅填加斜线，名义属周、实各自治；称王或不在周的封建之内者为自立，用本色；楚称王后曾向周王进贡受赐，前671—前607 也算奉周；戎狄部族不变。王畿与奉周诸侯合成的「周天下」外缘画一条粗线。
- 视野用下拉框切换（全域、中原、晋秦、齐鲁、江汉、吴越）。

---

## 六、常见修改

内容（归属、条目、节点、说明文字、英文）以单仓为准：先在单仓 lidai-yutu 的春秋卷里改、重算疆域并提交，再在本仓运行 `python tools/sync.py ../lidai-yutu` 和 `python run.py`。直接改本仓的 `content/` 会在下次同步时被覆盖。只有下面几样是本仓自己的：

| 想做的事 | 改哪里 | 之后运行 |
|---|---|---|
| 改配色 | `content/features.py` 的 `STATE_COLORS`；两图共有的国家须在旧版战国图里同步改 | `python run.py --html` |
| 改年表里的灭国条目 | `content/features.py` 的 `FALLS`，英文在 `content/en/misc.json` 的 `fall:年份` | `python tools/i18n.py lock` → `python run.py --html` |
| 改界面文字 | `src/template.html` 里的 `U`（`zh`、`en` 两套） | `python run.py --html` |
| 跟上单仓的修改 | — | `python tools/sync.py ../lidai-yutu` → `python run.py` |

同步前会核对两边的政权次序；单仓若新增了政权，要先在本仓的 `STATE_COLORS` 里补色。

---

## 七、英文版

同一个 `docs/index.html` 里有中、英两种界面，默认中文；地图右上角「中 | EN」切换，选择记在浏览器里，网址加 `#en` 直接打开英文。英文模式下地图只标英文，悬停说明、索引、年表、对照表在英文名后附小号汉字原名；检索同时收中英文，英文不分大小写。

- **中文是源文本。** 英文按“文件 · 键 · 字段”另存在 `content/en/`：条目键为 `类别:古名`（同类同名的第二条起加 `#2`），节点键为年份，今省名为 `prov:省名`，灭国条目为 `fall:年份`，当年别名为 `alias:键:别名`。
- **指纹。** `zh.lock.json` 记下每条英文所据中文的 sha1 前 10 位。中文一改，对应英文就算“过期”；`assemble.py` 默认严格，有缺译或过期就停下，`--draft` 才放行。
- **工具。** `python tools/i18n.py status` 看缺译、过期条数；`todo` 导出待译中文；`table` 导出中英对照表 `build/i18n_table.csv`；`lock` 登记指纹。
- **译名体例**见 `content/en/GLOSSARY.md`，与战国图体例一致，两图同名同译。

---

## 八、调参

疆域的参数（栅格、代价、平滑、简化）都在单仓的 `core/engine/config.toml` 与春秋卷的 `era.toml`，改了要在单仓重算再同步。本仓 `src/config.py` 只剩路径与底图参数（`BBOX` 底图裁剪范围、`LAND_SIMPLIFY` 海岸线简化容差）。

---

## 九、资料与可靠程度

- **疆域归属**：依据《左传》《史记》《国语》《竹书纪年》等史料与谭其骧《中国历史地图集》第一册春秋图的大意推定，由 AI 协助编写，未逐条核对原文。大的格局和关键年份（如前655 晋灭虢虞、前632 城濮、前597 邲、前567 齐灭莱、前506 吴入郢、前487 宋灭曹、前478 楚灭陈）比较可靠；早期诸国的范围、边缘地区（戎狄、群舒、江南、巴蜀）较粗略。
- **边界线**：完全是推算的示意线，只表示“这一带属于这个国家”。
- **小国与戎狄**：春秋诸侯百余，图上只画出六十个；不单独画出的小国（如温、原、应、蒋、宿、颛臾）并入邻近大国。戎狄的分布多据《左传》零星记载示意。
- **有争议处**：地图里注明“一说”“地望有争议”，如楚都丹阳、故绛、邾早期都城、杞的东迁路线；楚早期疆域兼取丹淅、荆睢两说。随（曾）、许的灭亡年代史无明文，图上分别示意为约前360、约前390。
- **英文**：译名与按语由 AI 翻译，经独立复核；体例见 `content/en/GLOSSARY.md`。英文与中文不一致时以中文为准。
- **底图**：Natural Earth 1:10m（公有领域）；今省界沿用自作者此前的另一张地图。

有错欢迎指正。
