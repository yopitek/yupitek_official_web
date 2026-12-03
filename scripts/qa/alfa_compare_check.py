#!/usr/bin/env python3
"""Check static/alfa_compare.html against the GX10 round-2 test results (2026-11-23–2026-12-02):
all 9 adapters, correct chipsets, in-kernel ≥6.14 for ACH/ACS, round-1 handshake column
(7 of 9 end-to-end, AXM/AXML unverified), 5 GHz 80 MHz AP for ACS/EACS, WPA3 AP column,
and absence of superseded round-1 wording.
Usage (repo root): python3 scripts/qa/alfa_compare_check.py [path-or-url]"""
import html
import re
import sys
import urllib.request

# Chipsets per ALFA's official spec sheets & Alfa_driver_project data/models.yaml (main@c6e44d0).
CHIPS = {
    "AWUS036ACM": "MT7612U", "AWUS036ACHM": "MT7610U", "AWUS036ACH": "RTL8812AU",
    "AWUS036ACS": "RTL8811AU", "AWUS036EACS": "RTL8821CU", "AWUS036AX": "RTL8832BU",
    "AWUS036AXER": "RTL8832BU", "AWUS036AXM": "MT7921AUN", "AWUS036AXML": "MT7921AUN",
}
MIN_KERNELS = {
    "AWUS036ACM": "4.19", "AWUS036ACHM": "4.19", "AWUS036ACH": "6.14",
    "AWUS036ACS": "6.14", "AWUS036EACS": "6.2", "AWUS036AX": "6.17",
    "AWUS036AXER": "6.17", "AWUS036AXM": "5.18", "AWUS036AXML": "5.18",
}
UNVERIFIED_MON_INJ = {"AWUS036AXM", "AWUS036AXML"}
AP_5G_80MHZ = {"AWUS036ACS", "AWUS036EACS"}
EXPECTED_MAX_POWER = {
    "AWUS036AXML": "2.7 W",
    "AWUS036AXM": "2.7 W",
    "AWUS036AX": "3.6 W",
    "AWUS036AXER": "0.8 A @ 5 V",
    "AWUS036ACH": "0.7 A @ 5 V",
    "AWUS036ACM": "—",
    "AWUS036ACHM": "—",
    "AWUS036ACS": "—",
    "AWUS036EACS": "—",
}
EXPECTED_MAX_SPEED = {
    "AWUS036AXML": "600 / 1200 / 1200 Mbps",
    "AWUS036AXM": "600 / 1200 / 1200 Mbps",
    "AWUS036AX": "573.5 / 1201 Mbps",
    "AWUS036AXER": "573.5 / 1201 Mbps",
    "AWUS036ACH": "300 / 867 Mbps",
    "AWUS036ACM": "300 / 867 Mbps",
    "AWUS036ACHM": "150 / 433 Mbps",
    "AWUS036ACS": "150 / 433 Mbps",
    "AWUS036EACS": "150 / 433 Mbps",
}
STALE_PATTERNS = [
    r"6\.13",
    r"broadcast only",
    r"fails on stock",
    r"mac80211 regression",
    r"chanctx",
    r"6 GHz untested",
    r"VHT80 not tested",
    r"802\.11a 20 MHz",
    r"✅✅",
    r"best monitor mode",
    r"\bBest For\b",
    r"\bBest:\s*AWUS036",
    r"\bBest for desktops\b",
]


def text(cell):
    return re.sub(r"\s+", " ", html.unescape(re.sub(r"<[^>]+>", "", cell))).strip()


def spec_table(page):
    table = re.search(r"<table>.*?</table>", page, re.S).group(0)
    heads = [text(h) for h in re.findall(r"<th[^>]*>(.*?)</th>", table, re.S)]
    rows = {}
    for tr in re.findall(r"<tr[^>]*>(.*?)</tr>", table, re.S):
        cells = [text(c) for c in re.findall(r"<td[^>]*>(.*?)</td>", tr, re.S)]
        if cells:
            rows[cells[0]] = dict(zip(heads, cells))
    return heads, rows


def problems(page):
    heads, rows = spec_table(page)
    errs = []
    missing = set(CHIPS) - set(rows)
    if missing:
        errs.append(f"missing models: {sorted(missing)}")
    hs = next((h for h in heads if "handshake" in h.lower()), None)
    if not hs:
        errs.append("no handshake column")
    wpa3 = next((h for h in heads if "wpa3" in h.lower()), None)
    if not wpa3:
        errs.append("no WPA3 AP column")
    for model, chip in CHIPS.items():
        row = rows.get(model)
        if not row:
            continue
        if row.get("Chipset") != chip:
            errs.append(f"{model} chipset {row.get('Chipset')!r} != {chip}")
        want_k = MIN_KERNELS[model]
        if want_k not in row.get("Linux Driver", ""):
            errs.append(f"{model} Linux Driver {row.get('Linux Driver')!r} lacks {want_k}")
        if hs:
            if model in UNVERIFIED_MON_INJ:
                if "unverified" not in row.get(hs, "").lower() or "❌" in row.get(hs, ""):
                    errs.append(f"{model} handshake {row.get(hs)!r} should be unverified (not ❌)")
            else:
                if "✅" not in row.get(hs, "") or "round 1" not in row.get(hs, "").lower():
                    errs.append(f"{model} handshake {row.get(hs)!r} should contain ✅ and (round 1)")
        if model in UNVERIFIED_MON_INJ:
            for col in ("Monitor Mode", "Packet Inject"):
                val = row.get(col, "")
                if "unverified" not in val.lower() or "❌" in val:
                    errs.append(f"{model} {col} {val!r} should be unverified (not ❌)")
        if model == "AWUS036ACHM" and "30/30" not in row.get("Packet Inject", ""):
            errs.append(f"{model} Packet Inject {row.get('Packet Inject')!r} should show 30/30")
        if model in AP_5G_80MHZ and "80 MHz" not in row.get("AP Mode", ""):
            errs.append(f"{model} AP Mode {row.get('AP Mode')!r} lacks 5 GHz 80 MHz")
        if wpa3 and "✅" not in row.get(wpa3, ""):
            errs.append(f"{model} {wpa3} {row.get(wpa3)!r} should contain ✅")
        for col in ("Monitor Mode", "Packet Inject"):
            if "best" in row.get(col, "").lower():
                errs.append(f"{model} {col} {row.get(col)!r} must not contain 'Best' ranking mark")
        if row.get("Max Power") != EXPECTED_MAX_POWER[model]:
            errs.append(f"{model} Max Power {row.get('Max Power')!r} != {EXPECTED_MAX_POWER[model]!r}")
        if row.get("Max Speed") != EXPECTED_MAX_SPEED[model]:
            errs.append(f"{model} Max Speed {row.get('Max Speed')!r} != {EXPECTED_MAX_SPEED[model]!r}")
    axer_ant = rows.get("AWUS036AXER", {}).get("Antennas", "")
    if "internal antenna" not in axer_ant.lower() or "nano" in axer_ant.lower():
        errs.append(f"AWUS036AXER Antennas {axer_ant!r} should say 'internal antenna' without 'nano'")
    if wpa3:
        axm_w = rows.get("AWUS036AXM", {}).get(wpa3, "")
        axml_w = rows.get("AWUS036AXML", {}).get(wpa3, "")
        if axm_w == axml_w:
            errs.append("AWUS036AXM and AWUS036AXML WPA3 AP cells must not be identical")
        if "only on 6 ghz he20" not in axm_w.lower() or "2.4g he20" in axm_w.lower() or "5g he80" in axm_w.lower():
            errs.append(f"AWUS036AXM {wpa3} {axm_w!r} must state 6 GHz HE20 only")
        for band_tok in ("2.4 / 5 / 6 GHz", "2.4G HE20", "5G HE80", "6G HE20"):
            if band_tok not in axml_w:
                errs.append(f"AWUS036AXML {wpa3} {axml_w!r} lacks {band_tok!r}")
    if re.search(r"All 8 Models|8 款", page):
        errs.append("page still says 8 models")
    for pat in STALE_PATTERNS:
        if re.search(pat, page, re.I):
            errs.append(f"stale round-1 pattern matched: {pat}")
    return errs


def main() -> int:
    src = sys.argv[1] if len(sys.argv) > 1 else "static/alfa_compare.html"
    if src.startswith("http"):
        page = urllib.request.urlopen(src).read().decode("utf-8")
    else:
        page = open(src, encoding="utf-8").read()
    errs = problems(page)
    for e in errs:
        print("FAIL", e)
    print(f"{len(errs)} problems")
    return 1 if errs else 0


if __name__ == "__main__":
    sys.exit(main())
