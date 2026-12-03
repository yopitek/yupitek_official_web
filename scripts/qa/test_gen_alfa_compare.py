"""產生器測試：11 語系的 alfa_compare 必須與 static/alfa_compare.html 的第二輪事實一致。

重點是「事實不可因語系而異」：型號、晶片、驅動、kernel 版本、handshake 與 WPA3 AP 結果，
在每個語系都必須完全相同；語系之間只有標籤與說明文字不同。
"""
import importlib.util
import re
from pathlib import Path

import pytest

REPO = Path(__file__).resolve().parent.parent.parent
spec = importlib.util.spec_from_file_location("gen", REPO / "scripts" / "gen_alfa_compare.py")
gen = importlib.util.module_from_spec(spec)
spec.loader.exec_module(gen)

LOCALES = ["zh-tw", "zh-cn", "en", "ja", "ko", "de", "fr", "es", "pt", "ru", "ar"]
MODELS = ["AWUS036AXML", "AWUS036AXM", "AWUS036AX", "AWUS036AXER", "AWUS036ACH",
          "AWUS036ACM", "AWUS036ACHM", "AWUS036ACS", "AWUS036EACS"]


@pytest.fixture(scope="module")
def facts():
    return gen.parse_facts(REPO / "static" / "alfa_compare.html")


def test_parses_nine_models(facts):
    assert [r[0] for r in facts["spec_rows"]] == MODELS


def test_spec_table_shape(facts):
    assert len(facts["spec_headers"]) == 18
    assert all(len(r) == 18 for r in facts["spec_rows"])


def test_i18n_covers_every_locale():
    i18n = gen.load_i18n(REPO / "data" / "alfa_compare_i18n.yaml")
    missing = [loc for loc in LOCALES if loc not in i18n]
    assert not missing, f"缺少語系翻譯：{missing}"


def test_i18n_has_every_key():
    i18n = gen.load_i18n(REPO / "data" / "alfa_compare_i18n.yaml")
    base = set(i18n["en"])
    for loc in LOCALES:
        missing = base - set(i18n[loc])
        assert not missing, f"{loc} 缺少鍵：{sorted(missing)[:6]}"


@pytest.mark.parametrize("loc", LOCALES)
def test_generated_page_exists_and_lists_nine_models(loc):
    page = REPO / "content" / loc / "alfa_compare.md"
    assert page.is_file(), f"缺少 {page}"
    text = page.read_text(encoding="utf-8")
    for m in MODELS:
        assert m in text, f"{loc} 缺少 {m}"


@pytest.mark.parametrize("loc", LOCALES)
def test_generated_page_is_not_a_stub(loc):
    """先前 11 語系都是空殼（本文 <100 字），確保產出頁為完整比較表。"""
    body = (REPO / "content" / loc / "alfa_compare.md").read_text(encoding="utf-8").split("---", 2)[2]
    assert len(body) > 2000, f"{loc} 本文僅 {len(body)} 字，仍是空殼"


def _spec_rows(loc):
    """回傳該語系規格表的資料列，已拆成欄。"""
    text = (REPO / "content" / loc / "alfa_compare.md").read_text(encoding="utf-8")
    rows = []
    for line in text.splitlines():
        if re.match(r"^\|\s*\[AWUS036", line):
            rows.append([c.strip() for c in line.strip().strip("|").split("|")])
    return rows


def _nums(value):
    value = value.replace(",", ".")
    return sorted(re.findall(r"\d+(?:\.\d+)?", value))


@pytest.mark.parametrize("loc", LOCALES)
def test_fact_columns_identical_to_english(loc):
    """事實欄（型號、晶片、頻段、速率、USB 數字、MIMO、功耗、藍牙）各語系必須一致。

    只有標籤與括號註記可以因語系而異；規格數據不行。
    """
    FACT_COLS = {0: "型號", 2: "晶片", 3: "頻段", 4: "速率", 5: "USB",
                 7: "MIMO", 15: "功耗", 16: "藍牙"}

    def bands(value):
        value = re.sub(r"[（(].*?[）)]", "", value)
        value = value.replace(",", ".").replace("ГГц", "GHz")
        return sorted(re.findall(r"\d+(?:\.\d+)?", value))

    en_rows, rows = _spec_rows("en"), _spec_rows(loc)
    assert len(rows) == len(en_rows) == 9
    for en_row, row in zip(en_rows, rows):
        for i, name in FACT_COLS.items():
            got, want = row[i], en_row[i]
            if i == 3:
                assert bands(got) == bands(want), \
                    f"{loc} 頻段與英文版不符：{got!r} vs {want!r}"
                continue
            if i == 5:
                got_base = re.split(r"[（(]", got, maxsplit=1)[0].strip()
                want_base = re.split(r"[（(]", want, maxsplit=1)[0].strip()
                assert got_base == want_base, \
                    f"{loc} USB 介面與英文版不符：{got!r} vs {want!r}"
                assert _nums(got) == _nums(want), \
                    f"{loc} USB 數字與英文版不符：{got!r} vs {want!r}"
                continue
            if i == 0:
                got = re.match(r"\[([^\]]+)\]", got).group(1)
                want = re.match(r"\[([^\]]+)\]", want).group(1)
                assert f"/{loc}/products/alfa/{got.lower()}/" in row[i], \
                    f"{loc} 型號連結未指向本語系：{row[i]!r}"
            assert got == want, f"{loc} 第 {i} 欄（{name}）與英文版不符：{got!r} vs {want!r}"


@pytest.mark.parametrize("loc", LOCALES)
def test_chipsets_present(loc):
    """9 款的晶片都要出現。AXM 與 AXML 同為 MT7921AUN（ALFA 官方規格）。"""
    chips = [r[2] for r in _spec_rows(loc)]
    assert sorted(chips) == sorted(["MT7921AUN", "MT7921AUN", "RTL8832BU", "RTL8832BU",
                                    "RTL8812AU", "MT7612U", "MT7610U", "RTL8811AU", "RTL8821CU"])


@pytest.mark.parametrize("loc", LOCALES)
def test_kernel_versions_present(loc):
    text = (REPO / "content" / loc / "alfa_compare.md").read_text(encoding="utf-8")
    for kernel in ("4.19", "5.18", "6.2", "6.14", "6.17"):
        assert kernel in text, f"{loc} 缺少 kernel 版本 {kernel}"
    assert "6.13" not in text, f"{loc} 仍殘留舊版 kernel 6.13"


@pytest.mark.parametrize("loc", LOCALES)
def test_handshake_seven_of_nine_and_axm_axml_unverified(loc):
    """9 款中 7 款為第一輪端到端成功，AXM / AXML 標示 GX10 / kernel 6.17 未驗證（不寫 ❌）。"""
    rows = _spec_rows(loc)
    ok = [r for r in rows if "✅" in r[10]]
    assert len(ok) == 7, f"{loc} 端到端成功應為 7 款，實得 {len(ok)}"
    for model in ("AWUS036AXM", "AWUS036AXML"):
        row = next(r for r in rows if r[0].startswith(f"[{model}]"))
        for col_idx in (8, 9, 10):
            assert "⚠️" in row[col_idx] and "❌" not in row[col_idx], \
                f"{loc} {model} 第 {col_idx} 欄應為未驗證（⚠️），實得：{row[col_idx]!r}"


@pytest.mark.parametrize("loc", LOCALES)
def test_acs_eacs_5ghz_80mhz_and_wpa3_all_nine(loc):
    """ACS / EACS 的 5 GHz AP 改為 80 MHz 實測；9 款皆有 WPA3 AP 結果；AXM 與 AXML 寫法不同。"""
    rows = _spec_rows(loc)
    for model in ("AWUS036ACS", "AWUS036EACS"):
        row = next(r for r in rows if r[0].startswith(f"[{model}]"))
        assert "80 MHz" in row[13], f"{loc} {model} AP 欄缺少 80 MHz：{row[13]!r}"
        assert "20 MHz" not in row[13] and "802.11a" not in row[13]
    for row in rows:
        assert "✅" in row[14], f"{loc} {row[0]} WPA3 AP 欄缺少 ✅：{row[14]!r}"
    axm = next(r for r in rows if r[0].startswith("[AWUS036AXM]"))
    axml = next(r for r in rows if r[0].startswith("[AWUS036AXML]"))
    assert axm[14] != axml[14], f"{loc} AXM 與 AXML 的 WPA3 AP 不可寫成一樣"


ROUND1_MARKERS = {
    "en": "round 1",
    "zh-tw": "第一輪",
    "zh-cn": "第一轮",
    "ja": "第1ラウンド",
    "ko": "1차 테스트",
    "de": "Runde 1",
    "fr": "série 1",
    "es": "ronda 1",
    "pt": "rodada 1",
    "ru": "раунд 1",
    "ar": "الجولة 1",
}

AXM_ONLY_6G_HE20_MARKERS = {
    "en": ("only on 6 GHz HE20",),
    "zh-tw": ("僅 6 GHz HE20",),
    "zh-cn": ("仅 6 GHz HE20",),
    "ja": ("6 GHz HE20 のみ",),
    "ko": ("6 GHz HE20에서만",),
    "de": ("nur auf 6 GHz HE20",),
    "fr": ("uniquement sur 6 GHz HE20",),
    "es": ("solo en 6 GHz HE20",),
    "pt": ("apenas em 6 GHz HE20",),
    "ru": ("только на 6 GHz HE20",),
    "ar": ("على 6 GHz HE20 فقط",),
}


@pytest.mark.parametrize("loc", LOCALES)
def test_handshake_round1_marker_all_locales(loc):
    """11 種語言的 7 款通過 handshake 欄都必須帶有該語系的 (round 1) 標示。"""
    marker = ROUND1_MARKERS[loc]
    rows = _spec_rows(loc)
    ok_rows = [r for r in rows if "✅" in r[10]]
    assert len(ok_rows) == 7
    for r in ok_rows:
        assert marker in r[10], f"{loc} {r[0]} handshake 欄缺少 {marker!r}：{r[10]!r}"


@pytest.mark.parametrize("loc", LOCALES)
def test_axm_axml_wpa3_scope_all_locales(loc):
    """11 種語言中 AXM 的 WPA3 欄必載明「僅 6 GHz HE20」，AXML 必載明 2.4 / 5 / 6 GHz 三頻 HE。"""
    rows = _spec_rows(loc)
    axm = next(r for r in rows if r[0].startswith("[AWUS036AXM]"))
    axml = next(r for r in rows if r[0].startswith("[AWUS036AXML]"))
    for tok in AXM_ONLY_6G_HE20_MARKERS[loc]:
        assert tok in axm[14], f"{loc} AXM WPA3 欄缺少 {tok!r}：{axm[14]!r}"
    assert "2.4G HE20" not in axm[14] and "5G HE80" not in axm[14], \
        f"{loc} AXM WPA3 欄不應宣稱 2.4G/5G HE：{axm[14]!r}"
    for tok in ("2.4 / 5 / 6 GHz", "2.4G HE20", "5G HE80", "6G HE20"):
        assert tok in axml[14], f"{loc} AXML WPA3 欄缺少 {tok!r}：{axml[14]!r}"


def test_zh_tw_has_no_untranslated_native():
    """zh-tw 頁面不可殘留未翻譯的 'Native'，也不可用簡體「原生支持」，應使用台灣用語「原生支援」。"""
    text = (REPO / "content" / "zh-tw" / "alfa_compare.md").read_text(encoding="utf-8")
    assert "Native" not in text, "zh-tw 頁面仍殘留未翻譯的 'Native'"
    assert "原生支持" not in text, "zh-tw 頁面不可使用「原生支持」，應為「原生支援」"
    rows = _spec_rows("zh-tw")
    assert all("原生支援" in r[13] for r in rows), "zh-tw 所有機型的 AP 模式欄應為「原生支援」"


@pytest.mark.parametrize("loc", LOCALES)
def test_no_best_ranking_and_axer_internal_antenna(loc):
    """11 種語言不得出現 ✅✅ 排名標記，且 AXER 天線欄不得含 nano。"""
    text = (REPO / "content" / loc / "alfa_compare.md").read_text(encoding="utf-8")
    assert "✅✅" not in text, f"{loc} 仍殘留 ✅✅ 排名標記"
    rows = _spec_rows(loc)
    axer = next(r for r in rows if r[0].startswith("[AWUS036AXER]"))
    assert "nano" not in axer[6].lower(), f"{loc} AXER 天線欄不應含 nano：{axer[6]!r}"


def test_en_has_no_best_header_or_label():
    """en 頁面不可有 Best 欄名或 Best: 標籤，也不得有 Best for desktops。"""
    text = (REPO / "content" / "en" / "alfa_compare.md").read_text(encoding="utf-8")
    header_line = next(ln for ln in text.splitlines() if ln.startswith("| Model |"))
    assert "Best" not in header_line, f"en 規格表標頭仍含 Best：{header_line!r}"
    assert "Use case" in header_line, f"en 規格表標頭缺少 Use case：{header_line!r}"
    assert "Best:" not in text, "en 頁面仍殘留 'Best:' 標籤"
    assert "Best for" not in text, "en 頁面仍殘留 'Best for'"


def test_zh_eacs_card_translated_without_english_best_or_suited():
    """zh-tw 與 zh-cn 的 EACS 卡片不可含以 Best for 或 Suited to 開頭的英文句子。"""
    for loc in ("zh-tw", "zh-cn"):
        text = (REPO / "content" / loc / "alfa_compare.md").read_text(encoding="utf-8")
        assert "Best for" not in text, f"{loc} EACS 卡片仍含英文 'Best for'"
        assert "Suited to" not in text, f"{loc} EACS 卡片仍含英文 'Suited to'"
    tw_text = (REPO / "content" / "zh-tw" / "alfa_compare.md").read_text(encoding="utf-8")
    cn_text = (REPO / "content" / "zh-cn" / "alfa_compare.md").read_text(encoding="utf-8")
    assert "桌上型電腦" in tw_text and "台式机" not in tw_text
    assert "台式机" in cn_text


HUB_RE = re.compile(
    r"USB hub|USB 集線器|USB 集线器|USB ハブ|USB 허브|USB-Hub|hub USB|USB-концентратор|موزّع USB",
    re.I,
)
MODEL_RE = re.compile(r"AWUS036|\b(?:AXML|AXER|AXM|ACHM|EACS|ACH|ACM|ACS|AX)\b")
WATT_RE = re.compile(r"\b\d+(?:\.\d+)?\s*[WVA]\b|\bW\b")


@pytest.mark.parametrize("loc", LOCALES)
def test_powered_usb_hub_sentence_no_model_or_wattage(loc):
    """11 種語言的供電 USB hub 建議句不可綁定特定型號（AWUS036...）或瓦數 W。"""
    text = (REPO / "content" / loc / "alfa_compare.md").read_text(encoding="utf-8")
    hub_texts = []
    for line in text.splitlines():
        if not HUB_RE.search(line):
            continue
        if line.startswith("|"):
            cells = [c.strip() for c in line.strip().strip("|").split("|")]
            hub_texts.append(cells[-1])
        else:
            hub_texts.append(line)
    assert len(hub_texts) >= 2, f"{loc} 預期至少 2 處供電 USB hub 建議，實得 {len(hub_texts)}"
    for snippet in hub_texts:
        assert not MODEL_RE.search(snippet), f"{loc} USB hub 句不可含型號：{snippet!r}"
        assert not WATT_RE.search(snippet), f"{loc} USB hub 句不可含瓦數或電流：{snippet!r}"


T57_TARGET_PAIRS = [
    ("zh-tw", "🔴 Kali Linux / Pentesting"),
    ("zh-tw", "🔵 WiFi 6E (Tri-Band) Power User"),
    ("zh-tw", "🌐 Soft-AP / Hotspot Emulation"),
    ("zh-tw", "🟢 Linux Daily Driver (Plug & Play)"),
    ("zh-tw", "🟣 Raspberry Pi / Embedded"),
    ("zh-tw", "🟡 Budget / Beginner Security"),
    ("zh-tw", "⚡ Compact Travel Adapter"),
    ("zh-tw", "🏠 Windows Home User + Bluetooth"),
    ("zh-tw", "🍎 macOS Compatibility"),
    (
        "zh-tw",
        "MT7612U — in-kernel since kernel 4.19, zero driver setup on Ubuntu / Debian / Fedora. Most hassle-free Linux experience.",
    ),
    (
        "zh-tw",
        "ACH has good macOS support via third-party driver. AXML's MT7921AUN has community macOS support. Always verify macOS version compatibility. Intel Macs have better driver legacy support than M-series.",
    ),
    ("zh-tw", "MT7612U in-kernel since 4.19; MT7921AUN since 5.18"),
    ("zh-tw", "WiFi 6 performance; EACS adds Bluetooth combo"),
    (
        "zh-tw",
        "Third-party drivers available; verify macOS version. Intel Macs have legacy drivers; Apple Silicon (M1/M2/M3) has restricted experimental support.",
    ),
    (
        "zh-tw",
        "RTL8812AU & RTL8811AU have NetHunter support; OTG adapter & custom kernel compilation required.",
    ),
    ("de", "Monitor Mode"),
    ("de", "🔴 Kali Linux / Pentesting"),
    ("de", "🟣 Raspberry Pi / Embedded"),
    ("fr", "Chipset"),
    ("fr", "Monitor Mode"),
    ("fr", "Linux plug & play"),
    ("fr", "✅ 2.4 & 5 GHz (incl. WPA3 + HE)"),
    ("es", "Chipset"),
    ("es", "Monitor Mode"),
    ("es", "Linux plug & play"),
    ("es", "🔴 Kali Linux / Pentesting"),
    ("es", "✅ 2.4 & 5 GHz (incl. WPA3 + HE)"),
    ("pt", "Chipset"),
    ("pt", "✅ 2.4 & 5 GHz (incl. WPA3 + HE)"),
]

T57_KEPT_CHIPSET_PAIRS = {
    ("fr", "Chipset"),
    ("es", "Chipset"),
    ("pt", "Chipset"),
}

T57_GLOSSARY = {
    ("fr", "Monitor Mode"): "Mode moniteur",
    ("es", "Monitor Mode"): "Modo monitor",
    ("de", "Monitor Mode"): "Monitor-Modus",
    ("pt", "Monitor Mode"): "Modo monitor",
    ("de", "Chipset"): "Chipsatz",
    ("fr", "Chipset"): "Chipset",
    ("es", "Chipset"): "Chipset",
    ("pt", "Chipset"): "Chipset",
}


def test_t57_untranslated_pairs_are_translated():
    """29 組中除了 3 個依術語表保留的 Chipset 外，其餘 26 組皆不可仍等於英文值。"""
    i18n = gen.load_i18n(REPO / "data" / "alfa_compare_i18n.yaml")
    assert len(T57_TARGET_PAIRS) == 29
    for loc, key in T57_TARGET_PAIRS:
        val = i18n[loc][key]
        if (loc, key) in T57_KEPT_CHIPSET_PAIRS:
            assert val == "Chipset", f"{loc} {key!r} 依術語表應保留 'Chipset'，實得 {val!r}"
        else:
            en_val = i18n["en"][key]
            assert val != en_val and val != key, f"{loc} {key!r} 仍未翻譯：{val!r}"


def test_t57_glossary_values_in_i18n_and_generated_pages():
    """術語表指定值必須存在於 i18n 與產出的規格表標頭中（欄名首字大寫）。"""
    i18n = gen.load_i18n(REPO / "data" / "alfa_compare_i18n.yaml")
    for (loc, key), expected in T57_GLOSSARY.items():
        assert i18n[loc][key] == expected, f"{loc} {key!r} 應為 {expected!r}，實得 {i18n[loc][key]!r}"
        text = (REPO / "content" / loc / "alfa_compare.md").read_text(encoding="utf-8")
        header_line = next(ln for ln in text.splitlines() if ln.startswith("| ") and "|---" not in ln)
        header_cells = [c.strip() for c in header_line.strip().strip("|").split("|")]
        assert expected in header_cells, f"{loc} 規格表標頭缺少術語表值 {expected!r}：{header_cells!r}"
    pt_text = (REPO / "content" / "pt" / "alfa_compare.md").read_text(encoding="utf-8")
    assert "| Modo Monitor |" not in pt_text, "pt 規格表標頭不應再使用舊大小寫 'Modo Monitor'"


def test_de_has_no_english_monitor_mode():
    """content/de/alfa_compare.md 不得殘留任何英文 'Monitor Mode'，須統一使用 'Monitor-Modus'。"""
    text = (REPO / "content" / "de" / "alfa_compare.md").read_text(encoding="utf-8")
    assert not re.search(r"monitor mode", text, re.I), "de 頁面仍殘留英文 'Monitor Mode'"
    assert "Monitor-Modus" in text, "de 頁面缺少 'Monitor-Modus'"


def test_zh_tw_uses_taiwan_terms_not_mainland_terms():
    """zh-tw 頁面不可混用大陸用語或簡體詞彙。"""
    text = (REPO / "content" / "zh-tw" / "alfa_compare.md").read_text(encoding="utf-8")
    for bad in (
        "支持", "驱动", "兼容", "内核", "社区", "性能", "转接器", "台式机", "硬件", "默认", "适配器",
        "網絡", "信息", "軟件", "默認", "服務器", "數據", "鼠標", "視頻",
    ):
        assert bad not in text, f"zh-tw 頁面不可出現非台灣用語：{bad!r}"
