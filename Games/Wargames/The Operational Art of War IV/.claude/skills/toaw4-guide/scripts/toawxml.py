#!/usr/bin/env python3
"""toawxml.py - read a TOAW IV scenario saved as XML (editor: File > Save Game(XML) As...) and its text dump.

Streams the file with xml.etree.iterparse (never a whole DOM: a big scenario is 16 MB / 90k cells).
Codes are decoded per DUMP-FORMAT.md (same folder's parent); a field marked PROBABLE there is printed as such.

Usage (run with python3 -I):
  toawxml.py summary FILE.gam                  header, calendar, globals and force settings vs defaults, counts
  toawxml.py units FILE.gam --csv OUT [--dump DUMP.txt]
                                               one row per unit: force, formation, unit, type/size, proficiency,
                                               readiness, supply, status, place, entry (turn/event), equipment lines;
                                               --dump adds the dump's computed strengths (AT/AP/AA/Def/Move)
  toawxml.py events FILE.gam --csv OUT         one row per event, references turned 1-based like the dump,
                                               stale fields dropped, plus a mechanical 'family'
  toawxml.py map FILE.gam                      size, places, VP hexes, exclusion zones, supply points, cell layers
  toawxml.py equipment FILE.gam [--dump DUMP.txt] [--csv OUT]
                                               equipment types in the scenario: assigned / authorised per force;
                                               --dump adds replacement on-hand, rate, begin, end. (Stats are NOT in
                                               the .gam or the dump: they live in the equipment database.)
  toawxml.py schedule FILE.gam [--by prefix|force] [--step 52]
                                               reinforcement schedule: units entering per period (by turn) and by event
  toawxml.py replacements DUMP.txt --csv OUT   the dump's Inventory and Replacements lines (all items, both forces)
  (toaw2 2026-12-05, equipment database; formats in EQUIPMENT-FORMAT.md:)
  toawxml.py eqp FILE.eqp [--find REGEX] [--n 40] [--csv OUT]
                                               the equipment database (Editor: File > Save Equipment(XML) As...):
                                               per item index, database and game values, flag names
  units ... --eqp FILE.eqp                     adds eq_AT/AP/AA/DF per unit (assigned x game value) and per-line stats
  equipment ... --eqp FILE.eqp                 adds database index, country, AT/AP/AA/DF game values, range, flags

No arguments: print this text.
"""
import sys, os, re, csv, collections, datetime
import xml.etree.ElementTree as ET

# ---- code tables (sources in DUMP-FORMAT.md) ----
TURN_LENGTH = {0: "6 hours", 1: "half day", 2: "full day", 3: "half week", 4: "full week"}   # manual 17.8 order; 4 matched to dump
TURN_DAYS = {0: 0.25, 1: 0.5, 2: 1, 3: 3.5, 4: 7}
UNIT_STATUS = {"1": "reinforcement (turn)", "2": "reinforcement (event)", "5": "on map (PROBABLE fortified)",
               "8": "on map (PROBABLE mobile/defending)", "3": "on map (status 3, unknown)", "4": "on map (status 4, unknown)"}
VAR_DEFAULTS = {"attritionDivider": "10", "maxRoundsPerBattle": "99", "AAALethalityRate": "100", "engineeringRate": "100",
                "hexConversionRate": "100", "entrenchmentRate": "100", "combatDensityRate": "100",
                "supplyMovementRate": "100", "supplyReadinessRate": "100", "roadCost": "1", "navalAttritionDivider": "10"}
FORCE_DEFAULTS = {"forceMoveBias": "100", "forceCommunication": "100", "forceLossIntolerance": "100", "ZOCCost": "100",
                  "roadSupplyRadius": "4", "forcePestilence": "0", "RFCScalar": "10", "globalRailDestruction": "100",
                  "globalHandicap": "100", "globalAirHandicap": "100"}
UNIT_REF_EFFECTS = ("Withdraw unit", "Withdraw army", "Disband unit")
EVENT_REF_EFFECTS = ("Cancel event", "Enable event", "Activate event", "Theater Option 1", "Theater Option 2",
                     "1 PO activate", "2 PO activate")


# CELL b slot names (toaw2 2026-12-05): fits from one scenario (Great War), graded in DUMP-FORMAT.md; none proven in the editor.
SLOT_NAMES = {0: "unknown point feature", 1: "desert/arid (probable)", 2: "second desert kind (possible)", 3: "desert extra (unknown)",
              4: "desert extra (unknown)", 5: "hills (probable)", 6: "mountains (probable)", 7: "high mountain/impassable (possible)",
              8: "marsh (probable)", 9: "flooded marsh/swamp (possible)", 10: "whole-hex water kind (unknown)",
              11: "open water/sea (probable)", 12: "cultivated (probable)", 14: "urban, 64 = town in centre (probable)",
              15: "urban, second kind (probable)", 22: "river, hex sides (probable)", 23: "major river or canal (possible)",
              24: "unknown", 27: "forest kind A (probable)", 28: "forest kind B (probable)", 30: "fortified (possible)",
              31: "road or railroad (probable)", 33: "railroad or road (probable)", 32: "heavy urban (probable)",
              35: "coastal/shallow water sectors (probable)", 36: "coastal/shallow water sectors (probable)",
              37: "not a mask: value 3-100 (unknown)", 41: "exclusion zones (8 = zone 1, 16 = zone 2)", 44: "victory points"}


# ---- equipment database (.eqp), toaw2 2026-12-05; field proofs in EQUIPMENT-FORMAT.md ----
# The 64 flag names and numbers as the game's Equipment Editor labels them (Opart 4.exe strings). FLAGj byte bit k = flag 8*j+k.
FLAG_NAMES = ["Invalid", "Armored", "Active Defender", "Reconnaissance", "Static", "Engineer", "Horse Movement", "Fixed",
              "Transport", "Slow Movement", "Motorized Movement", "Helicopter Movement", "High Altitude AA", "Long Range",
              "Light Naval", "Medium Naval", "Heavy Naval", "Carrier Naval", "Low Altitude Aircraft", "High Altitude Aircraft",
              "Amphibious", "Naval Aircraft", "Riverine Movement", "High/Low Altitude AA", "All Weather", "Anti-Shipping",
              "Fast Horse Movement", "Major Fording Support", "Rail Movement", "Anti-Shipping Only", "Slow Motorized Movement",
              "Fast Motorized Movement", "Composite Armor", "Laminate Armor", "NBC Protection", "Nuclear Capability",
              "Kinetic Anti-Armor", "Precision Guided Weapon", "In Flight Refueling", "Lightweight", "Airborne Movement Allowed",
              "Optics1", "Optics2", "Optics3", "Optics4", "Support", "Command", "Smoke", "Reactive Armor", "Police",
              "Light Transport Helicopter", "Medium Transport Helicopter", "Heavy Transport Helicopter", "Agile", "Roadbound",
              "Extended Range Fire", "Standoff Weapons", "Shock Cavalry", "Rail Repair", "Infantry", "Poor Geometry",
              "Fair Geometry", "Dual Purpose Missile", "Torpedo Bomber"]
EQP_INT = ("EQUIP1", "EQUIP2", "AT", "AP", "AA", "DF", "ARTY_RNG", "EARLY_RNG", "SAM_RNG", "NUKE", "VOL", "WEIGHT", "SHELL_W",
           "ARMOR", "DEFENDER")


def demoji(s):
    """Undo repeated UTF-8-read-as-cp1252 encoding (TOAW re-encodes non-ASCII names on each export:
    .eqp 'PhÃƒÂ¶nix' and .gam 'PhÃ¶nix' are both 'Phönix'). Stops when a round fails or changes nothing."""
    s = (s or "").strip()
    for _ in range(4):
        try:
            t = s.encode("cp1252").decode("utf-8")
        except (UnicodeEncodeError, UnicodeDecodeError):
            break
        if t == s:
            break
        s = t
    return s


def load_eqp(path):
    """Read an equipment database XML (.eqp): {index: item dict}. Index = the N of ITEM_N (0-based), the database
    position. Old TOAW III-era files (2,019 items, no DEFENDER) read too; missing fields stay absent."""
    items = {}
    for ev, el in ET.iterparse(path):
        if el.tag.startswith("ITEM_"):
            d = {c.tag: (c.text or "").strip() for c in el}
            for k in EQP_INT:
                if k in d:
                    d[k] = int(d[k] or 0)
            d["flags"] = sum(int(d.get(f"FLAG{j}", 0) or 0) << (8 * j) for j in range(8))
            d["index"] = int(el.tag[5:])
            items[d["index"]] = d
            el.clear()
    return items


def eqp_flags(d):
    return [FLAG_NAMES[b] for b in range(64) if d["flags"] >> b & 1]


def eqp_game(d):
    """Database values -> the values the game displays (rules proven against Manuals/Equipment List.rtf, 1,869 items):
    AP /8 rounded half up (aircraft: /2 rounded down), at least 1 if non-zero; AT and AA as stored; DF as stored, but for
    Armored items DF = 5 + ARMOR//10 (the DF field then holds a weight figure); RCSB = floor(sqrt(VOL) x 20.4125)."""
    f = d["flags"]
    air = bool(f >> 18 & 1 or f >> 19 & 1 or f >> 21 & 1)
    ap = d.get("AP", 0)
    ap_g = (ap // 2 if air else int(ap / 8 + 0.5)) if ap else 0
    if ap and ap_g < 1:
        ap_g = 1
    armored = bool(f >> 1 & 1)
    df_g = 5 + d.get("ARMOR", 0) // 10 if armored else d.get("DF", 0)
    rcsb = int((d.get("VOL", 0) ** 0.5) * 20.4125) if armored and d.get("VOL", 0) < 999 else ""
    return {"AT": d.get("AT", 0), "AP": ap_g, "AA": d.get("AA", 0), "DF": df_g, "air": air, "armored": armored, "RCSB": rcsb,
            "range_km": d.get("ARTY_RNG", 0), "aa_range_km": d.get("SAM_RNG", 0)}


def eqp_by_name(items):
    """Name -> index, names normalised with demoji; 'Spare Equipment' and category titles (flag Invalid) skipped.
    A duplicate name keeps the first index and is listed in the second return value."""
    idx, dups = {}, collections.defaultdict(list)
    for i in sorted(items):
        d = items[i]
        if d["flags"] & 1 or d.get("COUNTRY") == "Do not use":
            continue
        n = demoji(d.get("NAME"))
        if n in idx:
            dups[n].append(i)
        else:
            idx[n] = i
    return idx, dups


def cmd_eqp(path, args):
    """List or search an .eqp: database values, game values and flag names; --csv writes every item."""
    items = load_eqp(path)
    nfields = len([k for k in items[0] if k.isupper()]) if items else 0
    spare = sum(1 for d in items.values() if d.get("COUNTRY") == "Do not use")
    titles = sum(1 for d in items.values() if d["flags"] & 1)
    print(f"{len(items)} items (0..{max(items)}), {nfields} fields per item ({'TOAW IV layout' if 'DEFENDER' in items[0] else 'old TOAW III layout, no DEFENDER'}); "
          f"spare 'Do not use' {spare}, category titles (flag Invalid) {titles}")
    idx, dups = eqp_by_name(items)
    if dups:
        print(f"duplicate names among real items: {len(dups)}: " + ", ".join(list(dups)[:8]))
    rx = opt(args, "--find")
    out = opt(args, "--csv")
    cols = ["index", "rep_id", "name", "country", "AT", "AP_db", "AP_game", "AA", "DF_db", "DF_game", "ARMOR", "range_km",
            "aa_range_km", "early_rng", "shell_kg", "vol", "rcsb", "weight", "nuke", "silhouette", "image3d", "defender", "flags"]
    rows = []
    for i in sorted(items):
        d = items[i]; g = eqp_game(d)
        rows.append([i, i + 1, demoji(d.get("NAME")), d.get("COUNTRY"), g["AT"], d.get("AP"), g["AP"], g["AA"], d.get("DF"), g["DF"],
                     d.get("ARMOR"), d.get("ARTY_RNG"), d.get("SAM_RNG"), d.get("EARLY_RNG"), d.get("SHELL_W"), d.get("VOL"),
                     g["RCSB"], d.get("WEIGHT"), d.get("NUKE"), d.get("EQUIP1"), d.get("EQUIP2"), d.get("DEFENDER", ""),
                     ",".join(eqp_flags(d))])
    if out:
        with open(out, "w", newline="", encoding="utf-8") as fh:
            w = csv.writer(fh); w.writerow(cols); w.writerows(rows)
        print(f"{len(rows)} items -> {out}")
    if rx:
        r = re.compile(rx, re.I)
        hits = [x for x in rows if r.search(x[2]) or r.search(x[3] or "")]
        print(f"{len(hits)} items match /{rx}/ (index = ITEM_n; rep_id = index+1 = REPLACEMENTS NODE ID; game values AP/DF):")
        for x in hits[:int(opt(args, '--n', '40'))]:
            print(f"  {x[0]:>4} {x[2][:34]:34} {(x[3] or '')[:26]:26} AT {x[4]:>3} AP {x[6]:>3} ({x[5]}) AA {x[7]:>3} DF {x[9]:>3}"
                  + (f" armor {x[10]}" if 'Armored' in x[22] else "") + (f" rng {x[11]}km" if x[11] else "") + f" | {x[22]}")


def die(msg):
    print(msg, file=sys.stderr); sys.exit(2)


def opt(args, name, default=None):
    if name in args:
        i = args.index(name)
        if i + 1 < len(args):
            return args[i + 1]
    return default


def hexbits(s):
    try:
        return int(s or "0", 16)
    except ValueError:
        return 0


def reconstitute(chars):
    c = hexbits(chars)
    if c & 0x80000000:
        return "No"
    if c & 0x20000000:
        return "Fixed (track 1, objective 1)"
    return "Yes"


def read_header(path):
    """Small elements before MAP: header attributes, calendar, environment, variables, force variables."""
    out = {"forces": {}}
    for ev, el in ET.iterparse(path, events=("end",)):
        t = el.tag
        if t in ("HEADER", "CALENDAR", "ENVIRONMENT", "VARIABLES", "SECURITY"):
            out[t] = dict(el.attrib)
            if t == "HEADER":
                d = el.find("description")
                out["briefing"] = (d.text or "").strip() if d is not None else ""
        elif t == "FORCE" and "forceMoveBias" in el.attrib:      # FORCEVARIABLES/FORCE
            out["forces"][el.get("ID")] = dict(el.attrib)
        elif t == "ZONE":
            out.setdefault("zones", []).append(dict(el.attrib))
        elif t == "MAP":
            out["MAP"] = {k: v for k, v in el.attrib.items()}
            break
        if t == "CELL":
            el.clear()
    return out


def start_date(cal):
    # Observed (Great War 1914-18): XML startYear 1913 startMonth 7 startDay 0 = dump "August 1st, 1914".
    try:
        return datetime.date(int(cal["startYear"]) + 1, int(cal["startMonth"]) + 1, int(cal["startDay"]) + 1)
    except (KeyError, ValueError):
        return None


def turn_date(cal, turn):
    """Date of a 1-based turn. The game's calendar has no 29 February (Great War dump: turn 119 = 5 Nov 1916,
    a real-calendar count gives 4 Nov), so leap days are skipped."""
    d0 = start_date(cal)
    days = TURN_DAYS.get(int(cal.get("turnLength", 4)), 7)
    if d0 is None or turn is None:
        return ""
    left, d = int(days * (turn - 1)), d0
    while left > 0:
        d += datetime.timedelta(days=1)
        if not (d.month == 2 and d.day == 29):
            left -= 1
    return d.isoformat()


def iter_units(path):
    """Yield (force_id, formation attrib, unit attrib, [equipment attrib]) in file order."""
    stack, force, form = [], None, None
    for ev, el in ET.iterparse(path, events=("start", "end")):
        if ev == "start":
            stack.append(el.tag)
            if el.tag == "FORCE" and len(stack) >= 2 and stack[-2] == "OOB":
                force = el.get("ID")
            elif el.tag == "FORMATION":
                form = dict(el.attrib)
            elif el.tag == "FORMATION_UNASSIGNED":
                form = {"ID": "", "NAME": "(unassigned)"}
            continue
        stack.pop()
        if el.tag == "UNIT":
            yield force, form, dict(el.attrib), [dict(e.attrib) for e in el.findall("EQUIPMENT")]
            el.clear()
        elif el.tag in ("CELL", "PLACE", "EVENT", "OBJECTIVE"):
            el.clear()
        elif el.tag == "OOB":
            break


def parse_dump_units(dump):
    """Dump unit blocks in file order (they align 1:1 with the XML's UNITs, checked on Great War: 3999/3999)."""
    units, cur = [], None
    with open(dump, encoding="utf-8", errors="replace") as fh:
        for line in fh:
            s = line.rstrip("\n")
            if s.startswith("      Unit:"):
                cur = {"name": s[11:]}; units.append(cur)
            elif s.startswith("Inventory and"):
                cur = None
            elif cur is not None and s.startswith("      ") and not s.startswith("        "):
                k, _, v = s.strip().partition(":")
                cur[k] = v.strip().rstrip(".")
    return units


def cmd_summary(path):
    h = read_header(path)
    hd, cal = h.get("HEADER", {}), h.get("CALENDAR", {})
    print(f"Title: {hd.get('name')}  (version field {hd.get('version')})")
    print(f"Forces: 1 = {hd.get('forceName1')}, 2 = {hd.get('forceName2')}; first player index {hd.get('firstPlayer')}")
    m = re.search(r"Designer:\s*(.+)", h.get("briefing", ""))
    if m:
        print("Designer line:", m.group(1).strip())
    tl = int(cal.get("turnLength", 4))
    print(f"Calendar: {TURN_LENGTH.get(tl, tl)} turns, start {start_date(cal)}, last turn {int(cal.get('finalTurn', 0)) + 1}"
          f" ({turn_date(cal, int(cal.get('finalTurn', 0)) + 1)})")
    env = h.get("ENVIRONMENT", {})
    print(f"Environment: scale code {env.get('scale')}, precipitation {env.get('precipitation')}, temperature {env.get('temperature')},"
          f" climate zone {env.get('zone')}, zone boundaries rows {env.get('boundary1')}/{env.get('boundary2')}")
    print("Global variables off default:")
    for k, v in h.get("VARIABLES", {}).items():
        if k in VAR_DEFAULTS and v != VAR_DEFAULTS[k]:
            print(f"  {k} = {v} (default {VAR_DEFAULTS[k]})")
    tags = collections.Counter()
    trig, eff = collections.Counter(), collections.Counter()
    oob = {}
    for ev, el in ET.iterparse(path):
        tags[el.tag] += 1
        if el.tag == "EVENT":
            trig[el.get("TRIGGER")] += 1; eff[el.get("EFFECT")] += 1
        if el.tag == "FORCE" and "proficiency" in el.attrib:       # OOB/FORCE: name, proficiency, stockpile, flag
            oob[el.get("ID")] = dict(el.attrib); el.clear()
        if el.tag in ("CELL", "EQUIPMENT", "EVENT", "PLACE", "OBJECTIVE", "NODE", "UNIT", "FORMATION"):
            el.clear()
    print("Force settings (OOB force proficiency and supply stockpile; force variables off default):")
    for fid, f in h["forces"].items():
        o = oob.get(fid, {})
        offs = ", ".join(f"{k}={f[k]} (def {d})" for k, d in FORCE_DEFAULTS.items() if k in f and f[k] != d)
        print(f"  {fid} {o.get('NAME')}: proficiency {o.get('proficiency')}, stockpile {o.get('supply')}; {offs}")
    print("Element counts:", ", ".join(f"{t} {tags[t]}" for t in ("CELL", "PLACE", "FORMATION", "UNIT", "EQUIPMENT", "OBJECTIVE", "EVENT", "NODE")))
    print("Event triggers:", dict(trig.most_common()))
    print("Event effects (top 15):", dict(eff.most_common(15)))
    per = collections.Counter()
    for force, form, u, eq in iter_units(path):
        per[(force, "start" if u.get("STATUS") not in ("1", "2") else "later")] += 1
    print("Units per force:", {f"force {k[0]} {k[1]}": n for k, n in sorted(per.items())})


def cmd_units(path, args):
    out = opt(args, "--csv") or die("units needs --csv OUT")
    dump = opt(args, "--dump")
    dunits = parse_dump_units(dump) if dump else None
    cal = read_header(path).get("CALENDAR", {})
    cols = ["force", "formation_id", "formation", "unit_id", "unit", "prefix", "icon", "size", "experience", "proficiency",
            "readiness", "supply", "status", "x", "y", "entry_kind", "entry", "entry_date", "reconstitute",
            "replacement_priority", "color", "emphasis", "equipment_lines", "items_assigned", "items_authorised", "equipment"]
    if dunits:
        cols += ["dump_weight", "dump_AT", "dump_AP", "dump_AA_high", "dump_AA", "dump_defense", "dump_move"]
    eqpf = opt(args, "--eqp")   # toaw2 2026-12-05: join each TO&E line to the equipment database by name
    if eqpf:
        eitems = load_eqp(eqpf); eidx, _ = eqp_by_name(eitems); unmatched = collections.Counter()
        cols += ["eq_AT", "eq_AP", "eq_AA", "eq_DF", "eq_lines_unmatched", "equipment_stats"]
    n = mism = 0
    with open(out, "w", newline="", encoding="utf-8") as fh:
        w = csv.writer(fh); w.writerow(cols)
        for i, (force, form, u, eq) in enumerate(iter_units(path)):
            st = u.get("STATUS", "")
            kind = "turn" if st == "1" else "event" if st == "2" else ""
            entry = u.get("ENTRY", "") if kind else ""
            row = [force, form.get("ID"), form.get("NAME", "").strip(), u.get("ID"), u.get("NAME", "").strip(),
                   u.get("NAME", "").split(" ")[0], u.get("ICON"), u.get("SIZE"), u.get("EXPERIENCE"), u.get("PROFICIENCY"),
                   u.get("READINESS"), u.get("SUPPLY"), UNIT_STATUS.get(st, st), u.get("X", ""), u.get("Y", ""), kind, entry,
                   turn_date(cal, int(entry)) if kind == "turn" and entry else "", reconstitute(u.get("CHARACTERISTICS")),
                   u.get("REPLACEMENTPRIORITY"), u.get("COLOR"), u.get("EMPHASIS"), len(eq),
                   sum(int(e.get("NUMBER", 0)) for e in eq), sum(int(e.get("MAX", 0)) for e in eq),
                   "; ".join(f"{e.get('NAME')}:{e.get('NUMBER')}/{e.get('MAX')}" + (f" dmg{e.get('DAMAGE')}" if e.get("DAMAGE", "0") != "0" else "") for e in eq)]
            if dunits:
                d = dunits[i] if i < len(dunits) else {}
                if not d.get("name", "").startswith(u.get("NAME", "")):
                    mism += 1
                row += [d.get("Size Equivalent", "").split("weight:")[-1], d.get("Anti Armor Strength"), d.get("Anti Personnel Strength"),
                        d.get("Anti Air Strength (High)"), d.get("Anti Air Strength"), d.get("Defense Strength"), d.get("Movement")]
            if eqpf:
                tot = {"AT": 0, "AP": 0, "AA": 0, "DF": 0}; parts = []; um = 0
                for e in eq:
                    k = eidx.get(demoji(e.get("NAME")))
                    if k is None:
                        um += 1; unmatched[e.get("NAME")] += 1; continue
                    g = eqp_game(eitems[k]); num = int(e.get("NUMBER", 0))
                    for s in tot:
                        tot[s] += num * g[s]
                    parts.append(f"{e.get('NAME')}#{k}:AT{g['AT']}/AP{g['AP']}/AA{g['AA']}/DF{g['DF']}")
                row += [tot["AT"], tot["AP"], tot["AA"], tot["DF"], um, "; ".join(parts)]
            w.writerow(row); n += 1
    print(f"{n} units -> {out}" + (f"; dump alignment mismatches: {mism}" if dunits else ""))
    if eqpf:
        print("eq_* = sum over lines of assigned x game value (raw, before proficiency/readiness/supply); "
              f"TO&E names not in the database: {dict(unmatched) or 'none'}")


def event_family(e):
    eff = e.get("EFFECT", "")
    for key, fam in (("Victory", "victory points"), ("End", "scenario end"), ("Theater Option", "theater option"),
                     ("Shock", "shock"), ("Air shock", "shock"), ("Supply", "supply"), ("transport", "transport"),
                     ("Replacement", "replacements"), ("front", "weather"), ("Storms", "weather"), ("Withdraw", "withdraw/disband"),
                     ("Disband", "withdraw/disband"), ("Variable", "event variable"), ("event", "event control"),
                     ("zone", "exclusion zone"), ("ownership", "ownership"), ("recon", "recon"), ("Cease", "cease fire"),
                     ("Open Fire", "cease fire"), ("Refugees", "refugees"), ("Pestilence", "pestilence"),
                     ("Form", "formation orders"), ("Track", "PO track"), ("bias", "PO/movement bias"), ("News", "news only")):
        if key.lower() in eff.lower():
            return fam
    return "other"


def cmd_events(path, args):
    out = opt(args, "--csv") or die("events needs --csv OUT")
    h = read_header(path); cal = h.get("CALENDAR", {}); fn = {"1": h["HEADER"].get("forceName1"), "2": h["HEADER"].get("forceName2")}
    places, units, events = {}, {}, []
    for force, form, u, eq in iter_units(path):
        units[(int(force) - 1) * 10000 + int(u["ID"]) - 1] = f"{fn.get(force)}: {u.get('NAME','').strip()} ({form.get('NAME','').strip()})"
    entries = collections.Counter()
    for force, form, u, eq in iter_units(path):
        if u.get("STATUS") == "2":
            entries[int(u.get("ENTRY", 0))] += 1
    for ev, el in ET.iterparse(path):
        if el.tag == "PLACE":
            places[el.get("loc")] = el.get("name", "").strip()
        elif el.tag == "EVENT":
            events.append(dict(el.attrib))
        if el.tag in ("CELL", "PLACE", "EVENT", "EQUIPMENT", "UNIT", "OBJECTIVE"):
            el.clear()
    cols = ["id", "family", "trigger", "trigger_turn", "trigger_date", "trigger_event", "delay", "range", "chance",
            "location", "effect", "value", "target", "units_entering", "news"]
    with open(out, "w", newline="", encoding="utf-8") as fh:
        w = csv.writer(fh); w.writerow(cols)
        for e in events:
            trg, eff = e.get("TRIGGER", ""), e.get("EFFECT", "")
            tturn = int(e.get("TURN", 0)) + 1 if trg == "Turn" else ""
            delay = e.get("TURN", "") if trg != "Turn" else ""
            loc = f"{e.get('X')},{e.get('Y')}"
            uses_loc = "occupies" in trg or "attacks" in trg or any(k in eff for k in ("Refugees", "ownership", "Supply point", "Nuclear"))
            target = ""
            v = e.get("VALUE", "")
            if eff in UNIT_REF_EFFECTS or trg == "Unit destroyed":
                target = units.get(int(v or 0), f"unit ref {v}")
            if eff in EVENT_REF_EFFECTS:
                target = f"event {int(v or 0) + 1}"
            parked = tturn != "" and tturn > int(cal.get("finalTurn", 9998)) + 1   # e.g. turn 999: fires only when activated
            w.writerow([e.get("ID"), event_family(e), trg, tturn, ("parked (after last turn)" if parked else turn_date(cal, tturn)) if tturn else "",
                        e.get("CONTINGENCY", "") if "Event" in trg else "", delay,
                        e.get("VARIABLE", ""), e.get("CHANCE", "100"),
                        (loc + (f" ({places[loc]})" if loc in places else "")) if uses_loc else "",
                        eff, v, target, entries.get(int(e["ID"]), 0), e.get("NEWS", "")])
    print(f"{len(events)} events -> {out}")


def cmd_map(path):
    h = read_header(path); m = h.get("MAP", {})
    print(f"Map: x 0..{m.get('maxx')}, y 0..{m.get('maxy')} ({int(m.get('maxx', 0)) + 1} x {int(m.get('maxy', 0)) + 1})")
    places, vp, zones, layers, n = {}, {}, collections.Counter(), collections.Counter(), 0
    supply = collections.defaultdict(list)
    stack = []
    for ev, el in ET.iterparse(path, events=("start", "end")):
        if ev == "start":
            stack.append((el.tag, el.get("ID"))); continue
        stack.pop()
        if el.tag == "CELL":
            b = el.get("b", "").split("/")[1:]
            n += 1
            for i, val in enumerate(b):
                if val != "0":
                    layers[i] += 1
            if len(b) > 44 and b[44] != "0":
                vp[el.get("loc")] = int(b[44])
            if len(b) > 41 and b[41] != "0":
                z = int(b[41])
                zones["zone 1 (8)" if z & 8 else "-"] += 1 if z & 8 else 0
                zones["zone 2 (16)" if z & 16 else "-"] += 1 if z & 16 else 0
                zones["bit 1 (unknown)" if z & 1 else "-"] += 1 if z & 1 else 0
            el.clear()
        elif el.tag == "PLACE":
            places[el.get("loc")] = el.get("name", "").strip(); el.clear()
        elif el.tag == "NODE" and stack and len(stack) >= 2 and stack[-2][0] == "SUPPLIES":
            supply[stack[-1][1]].append(f"{el.get('x')},{el.get('y')}")
        elif el.tag in ("UNIT", "EQUIPMENT", "EVENT", "OBJECTIVE"):
            el.clear()
    zones.pop("-", None)
    print(f"Cells {n}, named places {len(places)}")
    print(f"VP hexes {len(vp)}, total {sum(vp.values())}; values {dict(collections.Counter(vp.values()).most_common())}")
    print("Top VP:", ", ".join(f"{places.get(k, k)} {v}" for k, v in sorted(vp.items(), key=lambda kv: -kv[1])[:20]))
    print("Exclusion zones (cells):", dict(zones))
    for fid, locs in supply.items():
        print(f"Supply points force {fid}: {len(locs)}: " + ", ".join(f"{places.get(l, l)}" for l in locs[:40]))
    # print("Cell slots non-zero (slot: cells) - slots 0-37 are 6-bit hexside masks of terrain/feature layers, names unknown:")
    # print("  " + " ".join(f"{i}:{layers[i]}" for i in sorted(layers)))   # as it was (toaw2, 2026-12-05)
    print("Cell slots non-zero (slot: cells, name; 0-37 = 6-bit sector/side masks, 64 = centre dot; names PROBABLE/possible, "
          "DUMP-FORMAT.md 'CELL slot names'):")
    for i in sorted(layers):
        print(f"  {i:2}: {layers[i]:6}  {SLOT_NAMES.get(i, '')}")


def parse_dump_replacements(dump):
    rows, force, sect = [], None, None
    rx = re.compile(r"^  (.+?) - Assigned:(\d+), On Hand:(\d+),\s+Rate:(\d+), Begin\s+:(\d+), End\s+:(\d+)\.")
    with open(dump, encoding="utf-8", errors="replace") as fh:
        for line in fh:
            if line.startswith("Inventory and Replacements:"):
                force = line.split(":", 1)[1].strip().rstrip("."); sect = "rep"; continue
            if line and not line.startswith(" "):
                sect = None
            if sect == "rep":
                mm = rx.match(line)
                if mm:
                    rows.append([force] + [mm.group(1)] + [int(g) for g in mm.groups()[1:]])
    return rows


def cmd_replacements(dump, args):
    out = opt(args, "--csv") or die("replacements needs --csv OUT")
    rows = parse_dump_replacements(dump)
    with open(out, "w", newline="", encoding="utf-8") as fh:
        w = csv.writer(fh); w.writerow(["force", "equipment", "assigned", "on_hand", "rate", "begin", "end"]); w.writerows(rows)
    print(f"{len(rows)} replacement lines -> {out}")


def cmd_equipment(path, args):
    h = read_header(path); fn = {"1": h["HEADER"].get("forceName1"), "2": h["HEADER"].get("forceName2")}
    agg = collections.defaultdict(lambda: [0, 0, 0, ""])
    for force, form, u, eq in iter_units(path):
        for e in eq:
            a = agg[(fn.get(force), e.get("NAME"))]
            a[0] += int(e.get("NUMBER", 0)); a[1] += int(e.get("MAX", 0)); a[2] += 1; a[3] = e.get("ID")
    rep = {}
    dump = opt(args, "--dump")
    if dump:
        for r in parse_dump_replacements(dump):
            rep[(r[0], r[1])] = r[3:]
    rows = sorted(([k[0], k[1], v[3], v[0], v[1], v[2]] + list(rep.get(k, ["", "", "", ""])) for k, v in agg.items()),
                  key=lambda r: (r[0], -r[3]))
    cols = ["force", "equipment", "line_id_in_unit", "assigned", "authorised", "units", "rep_on_hand", "rep_rate", "rep_begin", "rep_end"]
    eqpf = opt(args, "--eqp")   # toaw2 2026-12-05: database stats per item (join by name, see EQUIPMENT-FORMAT.md)
    if eqpf:
        eitems = load_eqp(eqpf); eidx, _ = eqp_by_name(eitems)
        cols += ["db_index", "country", "AT", "AP_game", "AA", "DF_game", "range_km", "flags"]
        for r in rows:
            k = eidx.get(demoji(r[1]))
            if k is None:
                r += ["NOT IN DB", "", "", "", "", "", "", ""]; continue
            d = eitems[k]; g = eqp_game(d)
            r += [k, d.get("COUNTRY"), g["AT"], g["AP"], g["AA"], g["DF"], g["range_km"], ",".join(eqp_flags(d))]
    out = opt(args, "--csv")
    if out:
        with open(out, "w", newline="", encoding="utf-8") as fh:
            w = csv.writer(fh); w.writerow(cols); w.writerows(rows)
        print(f"{len(rows)} force/equipment rows -> {out}")
    print(f"{len(set(r[1] for r in rows))} equipment types in units. Note: the .gam holds no equipment stats.")
    for f in sorted(set(r[0] for r in rows)):
        top = [r for r in rows if r[0] == f][:12]
        print(f"{f}: " + "; ".join(f"{r[1]} {r[3]}/{r[4]}" + (f" rate {r[7]}/turn" if r[7] != "" else "")
                                   + (f" [AT{r[12]} AP{r[13]} AA{r[14]} DF{r[15]}]" if eqpf and r[10] != "NOT IN DB" else "") for r in top))
    if eqpf:
        miss = sorted(set(r[1] for r in rows if r[10] == "NOT IN DB"))
        print(f"Joined to {eqpf.split('/')[-1]} by name: {len(set(r[1] for r in rows)) - len(miss)} found, not found: {miss or 'none'}")


def cmd_schedule(path, args):
    by = opt(args, "--by", "prefix"); step = int(opt(args, "--step", "52"))
    cal = read_header(path).get("CALENDAR", {})
    t = collections.Counter(); evs = collections.Counter(); start = collections.Counter()
    for force, form, u, eq in iter_units(path):
        key = u.get("NAME", "").split(" ")[0] if by == "prefix" else force
        st = u.get("STATUS")
        if st == "1":
            b = (int(u.get("ENTRY", 1)) - 1) // step
            t[(key, b)] += 1
        elif st == "2":
            evs[key] += 1
        else:
            start[key] += 1
    keys = sorted(set(k for k, _ in t) | set(evs) | set(start), key=lambda k: -(start[k] + evs[k] + sum(v for (kk, _), v in t.items() if kk == k)))
    nb = max([b for _, b in t] + [0]) + 1
    print("key".ljust(8) + "start".rjust(6) + "".join(f"T{b * step + 1}-".rjust(8) for b in range(nb)) + "  by-event")
    print("".ljust(14) + "".join(turn_date(cal, b * step + 1)[:7].rjust(8) for b in range(nb)))
    for k in keys:
        print(k[:8].ljust(8) + str(start[k]).rjust(6) + "".join(str(t[(k, b)] or ".").rjust(8) for b in range(nb)) + str(evs[k] or ".").rjust(10))


def main(argv):
    if len(argv) < 2:
        print(__doc__); return 0
    cmd, path, rest = argv[0], argv[1], argv[2:]
    if not os.path.exists(path):
        die(f"no such file: {path}")
    fns = {"summary": lambda: cmd_summary(path), "units": lambda: cmd_units(path, rest), "events": lambda: cmd_events(path, rest),
           "map": lambda: cmd_map(path), "equipment": lambda: cmd_equipment(path, rest), "schedule": lambda: cmd_schedule(path, rest),
           "replacements": lambda: cmd_replacements(path, rest),
           "eqp": lambda: cmd_eqp(path, rest)}   # toaw2 2026-12-05
    if cmd not in fns:
        print(__doc__); return 2
    fns[cmd]()
    return 0


if __name__ == "__main__":
    sys.exit(main(sys.argv[1:]))
