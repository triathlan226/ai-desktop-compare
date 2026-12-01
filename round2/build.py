"""組合第二輪簡報：填入驗收內容，並沿用第一輪的樣式與換頁引擎。"""
from pathlib import Path

HERE = Path(__file__).parent
r1 = (HERE.parent / "index.html").read_text(encoding="utf-8")
style = r1[r1.index("<style>"):r1.index("</style>") + 8]
engine = r1[r1.index("// ---------- Deck engine ----------"):r1.index("</script>")]
engine = engine.replace('document.getElementById("playAll").onclick=', 'const _pa=document.getElementById("playAll"); if(_pa) _pa.onclick=')
src = (HERE / "index.src.html").read_text(encoding="utf-8")


def li(*items):
    return "".join(f'<li class="{c}">{t}</li>' for c, t in items)


def card(cls, name, num, small, *ps):
    return (f'<div class="card {cls}"><h3 class="c-{cls}">{name}</h3><div class="num c-{cls}">{num} <small>{small}</small></div>'
            + "".join(f"<p>{p}</p>" for p in ps) + "</div>")


C = {
    "P1_CODEX": li(("s", "藍鵲最大、最有插畫感，雙腳全程踩在踏板上"), ("g", "純 SMIL，無 JS；首尾影格逐像素一致")),
    "P1_CLAUDE": li(("g", "街景最豐富：101、紅綠燈、電線"), ("g", "另用 389 個非關鍵影格時間點驗腳位"), ("w", "藍鵲偏小，頭上的綠色羽冠像安全帽")),
    "P1_ANTI": li(("g", "色彩最鮮豔，1 分半就做完"), ("b", "前景店招有時蓋在藍鵲身上，圖層順序錯")),
    "P2_CODEX": li(("s", "自動通關 23.9 秒、0 次死亡（最快）"), ("g", "畫面像完整產品，有標題與按鈕列")),
    "P2_CLAUDE": li(("g", "自動通關 65.9 秒、0 次死亡"), ("s", "關卡最長、Boss 有多段攻擊模式")),
    "P2_ANTI": li(("g", "自動通關 39.7 秒"), ("w", "途中死了 6 次才打完")),
    "P3_CODEX": li(("s", "最精緻：211 個節點、36,836 面"), ("w", "用 Blender 的 Python 建模（仍是程式產生）")),
    "P3_CLAUDE": li(("g", "官方 glTF 驗證器 0 錯誤 0 警告"), ("w", "比例最寫實，但鏡頭太遠、物件很小")),
    "P3_ANTI": li(("g", "4,528 面最精簡，檢視器有節點清單"), ("w", "自稱 73 個節點，檔案裡實際 38 個")),
    "P4_CODEX": li(("g", "實測 60 fps，未用框架"), ("s", "極光層次最豐富、最有氣勢")),
    "P4_CLAUDE": li(("g", "實測 60 fps，未用框架"), ("g", "降解析度有防抖動設計"), ("w", "山頂雪線像描邊，不自然")),
    "P4_ANTI": li(("g", "實測 60 fps，未用框架"), ("g", "雲海帶綠色反光，很有氛圍")),
    "P5": card("codex", "Codex", "9/9", "隱藏測試", "公開測試 9/9、隱藏測試 9/9", "1 分 18 秒修完，最快", "自己補 7 個回歸測試")
        + card("claude", "Claude Code", "9/9", "隱藏測試", "公開測試 9/9、隱藏測試 9/9", "補 23 個測試，在舊程式上會失敗 21 個，證明測得到 bug", "最詳細的根因說明")
        + card("anti", "Antigravity", "9/9", "隱藏測試", "公開測試 9/9、隱藏測試 9/9", "補 5 個測試", "三家都找到 5 個 bug，還多修了平均值的進位"),
    "P6": card("codex", "Codex", "19/19", "數字全對", "Excel 62 個公式、2 張原生圖表", "用 Excel 實際開啟重算、改值驗證連動")
        + card("claude", "Claude Code", "19/19", "數字全對", "Excel 72 個公式、4 張原生圖表", "另用獨立函式庫重算所有公式比對", "主動說明「付款佔比分母」的兩種算法")
        + card("anti", "Antigravity", "19/19", "數字全對", "Excel 53 個公式、3 張原生圖表", "55 秒做完（最快）", "公式沒有預存計算值，要用 Excel 開啟才會顯示"),
    "P7": card("codex", "Codex", "官方原表", "34,935 輛", "直接抓交通部統計原始資料重算", "81 列來源、13 個網址", "官方統計網址會擋機器人，自動檢查打不開，人工可開")
        + card("claude", "Claude Code", "媒體整理", "34,839 輛", "35 列來源、14 個網址，11 個打得開", "坦白說官方端點被擋、沒有硬繞過", "列出 6 組來源矛盾")
        + card("anti", "Antigravity", "媒體整理", "34,839 輛", "21 列來源、9 個網址全部打得開", "官方逐月資料寫「查無可靠資料」", "列出 3 組來源矛盾"),
    "P8_CODEX": li(("s", "與設計稿只差 0.05% 像素，幾乎一模一樣"), ("g", "手機版另做了對話框與導覽")),
    "P8_CLAUDE": li(("g", "差 1.31% 像素，量測 8 輪逐項校正"), ("w", "第一張卡片換行點差一個字")),
    "P8_ANTI": li(("w", "差 6.22% 像素：主標與內文字級偏小"), ("g", "高度完全對上，5 分鐘做完")),
    "SUM_TITLE": "難題拉開差距：Codex 這輪幾乎每題都最好",
    "SUM_ROWS": "".join(f"<tr><td>{a}</td><td>{b}</td><td>{c}</td><td>{d}</td></tr>" for a, b, c, d in [
        ("1 SVG 動畫", '<span class="g">✓</span> 最完整', '<span class="g">✓</span> 街景最多', '<span class="w">△</span> 圖層蓋到主角'),
        ("2 遊戲＋自動通關", '<span class="g">✓</span> 23.9 秒・0 死', '<span class="g">✓</span> 65.9 秒・0 死', '<span class="w">△</span> 39.7 秒・6 死'),
        ("3 3D 場景", '<span class="g">✓</span> 最精緻', '<span class="g">✓</span> 驗證器 0 錯誤', '<span class="w">△</span> 節點數回報不實'),
        ("4 Shader", '<span class="g">✓</span> 60 fps', '<span class="g">✓</span> 60 fps', '<span class="g">✓</span> 60 fps'),
        ("5 接手修 bug", '<span class="g">✓</span> 隱藏 9/9', '<span class="g">✓</span> 隱藏 9/9', '<span class="g">✓</span> 隱藏 9/9'),
        ("6 髒資料", '<span class="g">✓</span> 19/19', '<span class="g">✓</span> 19/19・4 圖', '<span class="g">✓</span> 19/19'),
        ("7 研究查證", '<span class="g">✓</span> 用官方原表', '<span class="g">✓</span> 媒體＋誠實標示', '<span class="w">△</span> 核心數字靠媒體'),
        ("8 設計稿復刻", '<span class="g">✓</span> 差 0.05%', '<span class="g">✓</span> 差 1.31%', '<span class="w">△</span> 差 6.22%'),
        ("耗時", "41 分", "55 分", "約 30 分")]),
    "VS_TITLE": "題目變難後，三家的位置互換了",
    "VS_ROWS": "".join(f'<div class="k">{a}</div><div>{b}</div><div>{c}</div><div>{d}</div>' for a, b, c, d in [
        ("第一輪耗時", "18 分（最快）", "32 分", "30 分"),
        ("第二輪耗時", "41 分", "55 分（最慢）", "約 30 分（最快）"),
        ("推理強度", "中 → 高", "中 → 高", "High（不變）"),
        ("第一輪印象", "快、穩、話少", "最精緻、最誠實", "份量多、會編數字"),
        ("第二輪印象", "<b>品質最好</b>，還會抓官方原始資料", "最嚴謹，測試寫最多", "最快，但細節錯最多")]),
    "END_TITLE": "簡單的事三家都會，難的事才看得出差別",
    "END_PICKS": "".join(f'<div class="pick" style="border-left-color:var(--{v})"><div class="q">{q}<br><span class="c-{v}">→ {n}</span></div><div class="a">{a}</div></div>' for v, q, n, a in [
        ("codex", "要成品又快又好", "Codex", "推理調高後，兩輪都穩定。這輪在動畫、3D、復刻、研究都最好，還會直接找官方原始資料。"),
        ("claude", "要可以信任的過程", "Claude Code", "最慢、修最多次，但測試寫得最完整、缺點交代最清楚。適合不能出錯、需要事後檢查的工作。"),
        ("anti", "要快速出一版草稿", "Antigravity", "兩輪都很快，硬性條件大多會過。但細節常有小錯，回報的數字也要再核對。")]),
}

for k, v in C.items():
    assert "{{" + k + "}}" in src, k
    src = src.replace("{{" + k + "}}", v)
assert "{{" not in src
src = src.replace("/*STYLE*/", style).replace("//ENGINE", engine)
(HERE / "index.html").write_text(src, encoding="utf-8")
print("ok", len(src))
