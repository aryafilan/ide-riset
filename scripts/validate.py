"""Periksa katalog publikasi dan ide riset. Hanya memakai pustaka standar Python."""
import json, re, sys
from datetime import date
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parent))
from math_check import problems

ROOT = Path(__file__).resolve().parents[1]
FIELDS = {"graf", "kombinatorika", "optimasi", "fuzzy"}
PUB = {"id", "title", "author", "position", "year", "venue", "kind", "primary_field", "fields", "summary", "object",
       "method", "result", "basis", "tags", "sources", "s1_record", "extensions", "updated"}
EXT = {"id", "title", "proposal", "importance", "literature", "contributions", "plan", "gap", "nearest_works", "target_result", "risk", "venues",
       "detail_level", "checked", "origin", "status", "idea_id", "created", "updated"}
IDEA = {"id", "title", "slug", "path", "primary_field", "fields", "summary", "object", "importance", "potential",
        "contribution", "exploration", "related", "labels", "status", "tags", "checked", "created", "updated"}
HEADINGS = ("Sekilas", "Masalah Penelitian", "Celah Riset", "Artikel Terdekat", "Kontribusi yang Ditargetkan",
            "Bukti Awal", "Rencana Pembuktian dan Komputasi", "Relevansi Penerapan", "Risiko dan Jalan Mundur",
            "Calon Jurnal", "Pertanyaan Terbuka", "Riwayat Revisi")
HISTORY_LABELS = {"Asal", "Batasan", "Berikutnya", "Cara", "Definisi", "Dugaan", "Keberatan", "Keputusan", "Koreksi", "Kurasi", "Masalah",
                  "Pelajaran", "Pendahulu", "Penyebab", "Sumber", "Telaah", "Temuan", "Tidak berhasil", "Uji"}
HISTORY_KINDS = {"buka", "temuan", "telaah", "koreksi", "literatur", "uji", "tampil"}
errors = []

def check(ok, msg):
    if not ok:
        errors.append(msg)
    return bool(ok)

def text(v): return isinstance(v, str) and bool(v.strip())
def day(v):
    try: return date.fromisoformat(v).isoformat() == v
    except (TypeError, ValueError): return False
def url(v): return isinstance(v, str) and re.match(r"https://\S+$", v) is not None
def no_raw_math(p, d, keys):
    for k in keys:
        bad = sorted(set(problems(d.get(k) or "")))
        check(not bad, f"{p}: matematika di luar LaTeX pada {k}: {bad[:6]}")
def fields_ok(p, d):
    f = d["fields"]
    check(isinstance(f, list) and f and set(f) <= FIELDS and len(set(f)) == len(f) and f[0] == d["primary_field"], f"{p}: bidang tidak sah")
def works_ok(p, works):
    check(isinstance(works, list) and len(works) >= 2 and all(isinstance(w, dict) and set(w) == {"title", "url", "difference"}
          and text(w["title"]) and url(w["url"]) and text(w["difference"]) for w in works),
          f"{p}: perlu minimal dua artikel terdekat (title, url, difference)")

def main():
    pubs = json.loads((ROOT / "publications/catalog.json").read_text(encoding="utf-8"))["records"]
    ideas = json.loads((ROOT / "catalog.json").read_text(encoding="utf-8"))["ideas"]
    idea_ids = {i.get("id") for i in ideas}
    seen, ext_n = set(), 0
    for r in pubs:
        p = str(r.get("id"))
        if not check(set(r) == PUB, f"{p}: kunci salah: {sorted(set(r) ^ PUB)}"): continue
        check(re.fullmatch(r"PB-\d{3,}", p) and p not in seen, f"{p}: ID salah atau ganda"); seen.add(p)
        for k in ("title", "author", "venue", "summary", "object", "method", "result"): check(text(r[k]), f"{p}: {k} kosong")
        check(r["kind"] in {"artikel", "prosiding", "pracetak", "tesis", "laporan"}, f"{p}: kind salah")
        check(r["basis"] in {"naskah", "abstrak", "judul"}, f"{p}: basis salah")
        check(type(r["year"]) is int and type(r["position"]) is int and r["position"] >= 1, f"{p}: tahun/posisi salah")
        check(r["s1_record"] is None or re.fullmatch(r"RB-\d+", r["s1_record"]), f"{p}: s1_record salah")
        check(r["sources"] and all(set(s) == {"label", "url"} and text(s["label"]) and url(s["url"]) for s in r["sources"]), f"{p}: sumber salah")
        check(day(r["updated"]), f"{p}: tanggal salah"); fields_ok(p, r)
        no_raw_math(p, r, ("title", "summary", "object", "method", "result"))
        for e in r["extensions"]:
            q = str(e.get("id")); ext_n += 1
            if not check(set(e) - {"closed_reason"} == EXT, f"{q}: kunci salah: {sorted((set(e) - {'closed_reason'}) ^ EXT)}"): continue
            check(re.fullmatch(re.escape(p) + r"-A\d{2,}", q) and q not in seen, f"{q}: ID salah atau ganda"); seen.add(q)
            keys = ("title", "proposal", "importance", "literature", "gap", "target_result", "risk")
            for k in keys: check(text(e[k]), f"{q}: {k} kosong")
            check(not re.search(r"\banalisis\b", e["title"], re.I), f"{q}: judul memakai kata 'Analisis'")
            check(len(str(e["literature"]).split()) >= 60, f"{q}: tinjauan literatur terlalu singkat (minimal 60 kata)")
            check(isinstance(e["nearest_works"], list) and len(e["nearest_works"]) >= 4, f"{q}: perlu minimal empat artikel terdekat")
            for k, n in (("contributions", 2), ("plan", 4)):
                if check(isinstance(e[k], list) and len(e[k]) >= n and all(text(v) for v in e[k]), f"{q}: {k} minimal {n} butir"):
                    for v in e[k]: no_raw_math(q, {k: v}, (k,))
            works_ok(q, e["nearest_works"]); no_raw_math(q, e, keys)
            check(isinstance(e["venues"], list) and all(text(v) for v in e["venues"]), f"{q}: venues salah")
            check(e["detail_level"] in {"ringkas", "lengkap"}, f"{q}: detail_level salah")
            check(e["origin"] in {"agent", "pemilik", "abstrak"} and e["status"] in {"open", "closed"}, f"{q}: origin/status salah")
            check(e["status"] == "open" or text(e.get("closed_reason")), f"{q}: closed_reason kosong")
            check(e["idea_id"] is None or e["idea_id"] in idea_ids, f"{q}: idea_id tidak dikenal")
            check(all(day(e[k]) for k in ("checked", "created", "updated")), f"{q}: tanggal salah")
    paths = set()
    for d in ideas:
        p = str(d.get("id"))
        if not check(set(d) == IDEA, f"{p}: kunci salah: {sorted(set(d) ^ IDEA)}"): continue
        check(re.fullmatch(r"RS-\d{4,}", p) and p not in seen, f"{p}: ID salah atau ganda"); seen.add(p)
        check(d["path"] == f"ideas/{p}-{d['slug']}.md", f"{p}: path salah"); paths.add(d["path"]); fields_ok(p, d)
        check(d["status"] in {"active", "draft", "ready", "archived"}, f"{p}: status salah")
        check(isinstance(d["labels"], list) and set(d["labels"]) <= {"S3"}, f"{p}: label salah")
        check(d["status"] != "ready" or day(d["checked"]), f"{p}: status ready memerlukan tanggal cek literatur")
        check(d["checked"] is None or day(d["checked"]), f"{p}: checked salah")
        check(all(day(d[k]) for k in ("created", "updated")), f"{p}: tanggal salah")
        check(set(d["related"]) <= idea_ids - {p}, f"{p}: related tidak dikenal")
        no_raw_math(p, d, ("title", "summary", "object", "importance", "potential", "contribution"))
        f = ROOT / d["path"]
        if not check(f.is_file(), f"{p}: berkas Markdown tidak ada"): continue
        t = f.read_text(encoding="utf-8"); lines = t.splitlines()
        check(lines[:1] == ["# " + d["title"]], f"{p}: judul berbeda dengan Markdown")
        if d["status"] == "ready":
            check("## Tinjauan Literatur Singkat" in lines, f"{p}: ide ready memerlukan Tinjauan Literatur Singkat")
            sec = t.split("## Artikel Terdekat", 1)[-1].split("\n## ", 1)[0]
            check(len(set(re.findall(r"\]\((https://[^)\s]+)\)", sec))) >= 4, f"{p}: ide ready memerlukan minimal empat artikel terdekat")
        for h in HEADINGS: check(f"## {h}" in lines, f"{p}: bagian '{h}' tidak ada")
        body = "\n".join(l for l in t.split("\n## Riwayat Revisi")[0].splitlines()[1:] if not l.startswith("|"))
        bad = sorted(set(problems(body))); check(not bad, f"{p}: matematika di luar LaTeX: {bad[:8]}")
        check("YYYY-MM-DD" not in t and "RS-0000" not in t, f"{p}: sisa template")
    for f in (ROOT / "ideas").glob("RS-*.md"):
        check(f.relative_to(ROOT).as_posix() in paths, f"{f.name}: belum masuk katalog")
    h = json.loads((ROOT / "riwayat.json").read_text(encoding="utf-8"))
    known = {i["id"] for i in h["ideas"]}; last = ""
    for i in h["ideas"]:
        check(set(i) == {"id", "title", "published", "note", "problem", "limits", "open"} and re.fullmatch(r"L-\d{3}", i["id"]) and text(i["title"]), f"riwayat {i.get('id')}: kunci salah")
        check(text(i.get("problem")) and all(isinstance(i.get(k), list) and all(text(x) for x in i[k]) for k in ("limits", "open")), f"riwayat {i['id']}: problem, limits, atau open salah")
        for x in [i["problem"], *i["limits"], *i["open"]]: no_raw_math(f"riwayat {i['id']}", {"isi": x}, ("isi",))
        check((ROOT / i["note"]).is_file(), f"riwayat {i['id']}: catatan tidak ada")
        check(i["published"] is None or i["published"] in seen, f"riwayat {i['id']}: published tidak dikenal")
    for n, e in enumerate(h["entries"], 1):
        p = f"riwayat butir {n}"
        if not check(set(e) == {"at", "idea", "kind", "title", "text", "stage", "points"}, f"{p}: kunci salah"): continue
        check(re.fullmatch(r"\d{4}-\d\d-\d\dT\d\d:\d\d", e["at"]) and e["at"] >= last, f"{p}: waktu salah atau tidak berurutan"); last = e["at"]
        check(e["idea"] in known and e["kind"] in HISTORY_KINDS and text(e["title"]) and text(e["text"]), f"{p}: isi salah")
        check(len(e["title"]) <= 90 and len(e["text"]) <= 420, f"{p}: terlalu panjang")
        no_raw_math(p, e, ("title", "text"))
        for x in e["points"]:
            check(set(x) == {"label", "text"} and x["label"] in HISTORY_LABELS and text(x["text"]) and len(x["text"]) <= 420, f"{p}: butir lengkap salah: {x}")
            no_raw_math(p, x, ("text",))
    if errors:
        print("\n".join("ERROR: " + e for e in errors), file=sys.stderr); return 1
    print(f"Valid: {len(pubs)} publikasi, {ext_n} arah pengembangan, {len(ideas)} ide riset, {len(h['entries'])} butir riwayat.")
    return 0

if __name__ == "__main__":
    raise SystemExit(main())
