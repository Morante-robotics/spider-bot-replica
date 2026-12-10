"""Builds this kit's kit.html (and its pictures) from notes.json. The Spanish copy for Morante's phone is built from
Spanish notes kept outside the repo (--lang es --notes <file> --out <dir> --embed); the repo holds English only.

The generic tools/workshop_kit.py is made for assemblies (it needs an ASSEMBLY order); this kit has no assembly: it is
3 test pieces and 1 plate (batch 2 of the coupons). The pictures are drawn with tools/figures.py, as in every kit.

    ../../.venv/bin/python make_kit.py [--lang en|es] [--notes FILE] [--embed] [--out DIR]
"""
import argparse
import base64
import html
import json
import os
import shutil
import sys

HERE = os.path.dirname(os.path.abspath(__file__))
ROOT = os.path.abspath(os.path.join(HERE, "..", ".."))
sys.path.insert(0, os.path.join(ROOT, "tools"))
import figures  # noqa: E402
import matplotlib.pyplot as plt  # noqa: E402
import trimesh  # noqa: E402

CSS = """body{font:17px/1.45 -apple-system,system-ui,sans-serif;margin:0 auto;max-width:760px;padding:16px;color:#1a1a1a;
background:#fff}h1{font-size:1.5em;margin:.2em 0}h2{font-size:1.2em;border-bottom:2px solid #1a1a1a;margin-top:1.6em}
img{width:100%;height:auto;border:1px solid #ddd;border-radius:6px}table{border-collapse:collapse;width:100%}
td,th{border:1px solid #ccc;padding:6px 4px;text-align:left;vertical-align:top}.falta{color:#c0392b;font-weight:bold}
.paso{border:1px solid #ccc;border-radius:8px;padding:10px;margin:14px 0}.ok{color:#1e7e34}.wait{background:#fff3cd;
padding:2px 6px;border-radius:4px}.sheet td{height:2.6em}small{color:#555}"""

T = {"en": {"s1": "1 · What this tests", "works": "Works if:", "s2": "2 · Order of work", "s3": "3 · What you need",
            "tools": "Tools:", "hw": "Screws and parts", "s4": "4 · The coupons, one by one", "do": "What to do",
            "look": "What to look for", "meas": "How to measure", "good": "Step works if", "sets": "This sets",
            "wait": "Waits for the N10 motor", "what": "What it is", "s5": "5 · Results sheet",
            "sheet": "Fill one row per coupon (on paper, then a photo) and send it to Claude.", "s6": "6 · The plate",
            "plates": ("Plate", "Colour", "What", "g", "h", "Support"), "not_yet": "Do not yet:", "may": "The review may change:",
            "also": "Also now", "s7": "7 · What to film", "s8": "8 · Glossary", "coupon_pic": "coupon"},
     "es": {"s1": "1 · Qué se prueba", "works": "Funciona si:", "s2": "2 · Orden de trabajo", "s3": "3 · Qué necesitas",
            "tools": "Herramientas:", "hw": "Tornillos y piezas", "s4": "4 · Las probetas, una a una", "do": "Qué hacer",
            "look": "Qué mirar", "meas": "Cómo medir", "good": "El paso funciona si", "sets": "Esto fija",
            "wait": "Espera al motor N10", "what": "Qué es", "s5": "5 · Hoja de resultados",
            "sheet": "Rellena una fila por probeta (en papel, luego una foto) y mándasela a Claude.", "s6": "6 · La placa",
            "plates": ("Placa", "Color", "Qué es", "g", "h", "Soporte"), "not_yet": "Todavía no:", "may": "La revisión puede cambiar:",
            "also": "Ya se puede", "s7": "7 · Qué grabar", "s8": "8 · Glosario", "coupon_pic": "probeta"}}
E = html.escape


def coupon_picture(c, lang, out):
    """One picture of the coupon as it sits on the bed, seen from the front-right and above."""
    m = trimesh.load(os.path.join(ROOT, "cad", "coupons", "out", c["file"] + ".stl"), force="mesh")
    m = figures.simplify(m)
    fig, ax = plt.subplots(figsize=(6.5, 4.6))
    figures.draw(ax, [{"mesh": m, "color": "#2e86c1"}], view=(38, -55))
    size = m.bounds[1] - m.bounds[0]
    ax.set_title(f"{c['id']} · {c['name'].split(' (')[0]}   ({size[0]:.0f} × {size[1]:.0f} × {size[2]:.0f} mm)", fontsize=figures.FONT + 2)
    fig.tight_layout()
    fig.savefig(out, dpi=100, facecolor="white")
    plt.close(fig)


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("--lang", default="en", choices=["en", "es"])
    ap.add_argument("--embed", action="store_true")
    ap.add_argument("--out", default=HERE)
    ap.add_argument("--notes", default=os.path.join(HERE, "notes.json"), help="the text (Spanish notes live outside the repo)")
    a = ap.parse_args()
    t = T[a.lang]
    n = json.load(open(a.notes))
    if a.lang == "es" and os.path.abspath(a.out).startswith(ROOT):
        sys.exit("the Spanish kit is not written into the repo: pass --out outside it")
    os.makedirs(a.out, exist_ok=True)
    sfx = ""
    missing = []

    def img(path, name):
        if a.embed:
            ext = "png"
            return f'<img src="data:image/{ext};base64,{base64.b64encode(open(path, "rb").read()).decode()}" alt="{E(name)}">'
        return f'<img src="{E(os.path.relpath(path, a.out))}" alt="{E(name)}" loading="lazy">'

    def need(d, keys, where):
        for k in keys:
            if not d.get(k):
                missing.append(f"{where}: {k}")
        return d

    o = [f"<!doctype html><html lang={a.lang}><meta charset=utf-8>"
         f"<meta name=viewport content='width=device-width,initial-scale=1'><title>{E(n['title'])}</title><style>{CSS}</style>",
         f"<h1>{E(n['title'])}</h1>"]
    need(n, ["tests", "works_if", "order", "tools", "hardware", "coupons", "plates", "record", "glossary"], "notes")
    o += [f"<h2>{t['s1']}</h2><p>{E(n['tests'])}</p><p><b>{t['works']}</b> {E(n['works_if'])}</p>",
          f"<h2>{t['s2']}</h2><ol>" + "".join(f"<li>{E(x)}</li>" for x in n["order"]) + "</ol>",
          f"<h2>{t['s3']}</h2><p><b>{t['tools']}</b> {E(', '.join(n['tools']))}</p><p><b>{t['hw']}</b></p><ul>"
          + "".join(f"<li>{E(x)}</li>" for x in n["hardware"]) + "</ul>"]
    # the plate picture of the coupons: print/images/coupons.png (the real arrangement)
    cp = os.path.join(a.out, "coupons-batch-2-plate.png")
    shutil.copy(os.path.join(ROOT, "print", "images", "coupons-batch-2.png"), cp)
    o.append(f"<h2>{t['s4']}</h2>" + img(cp, "coupons-batch-2.3mf"))
    for c in n["coupons"]:
        need(c, ["what", "do", "look", "measure", "good", "sets"], c["id"])
        pic = os.path.join(a.out, f"{c['id']}{sfx}.png")
        coupon_picture(c, a.lang, pic)
        o.append(f'<div class="paso"><h3>{E(c["id"])} · {E(c["name"])}</h3>'
                 + (f'<p><span class="wait">{t["wait"]}</span></p>' if c.get("waits") else "") + img(pic, c["id"])
                 + f"<p><b>{t['what']}:</b> {E(c['what'])}</p><p><b>{t['do']}:</b> {E(c['do'])}</p>"
                 f"<p><b>{t['look']}:</b> {E(c['look'])}</p><p><b>{t['meas']}:</b> {E(c['measure'])}</p>"
                 f"<p class='ok'>✓ {t['good']}: {E(c['good'])}</p><p><small>{t['sets']}: {E(c['sets'])}</small></p></div>")
    cols = n["sheet_cols"]
    o.append(f"<h2>{t['s5']}</h2><p>{t['sheet']}</p><table class='sheet'><tr>" + "".join(f"<th>{E(x)}</th>" for x in cols)
             + "</tr>" + "".join(f"<tr><td><b>{c['id']}</b> {E(c['name'])}{' *' if c.get('waits') else ''}</td><td></td><td></td><td></td></tr>"
                                for c in n["coupons"]) + "</table>")
    o.append(f"<h2>{t['s6']}</h2>")
    for p in n["plates"]:
        need(p, ["what", "grams", "hours", "support"], p["plate"])
    o.append("<table><tr>" + "".join(f"<th>{h}</th>" for h in t["plates"]) + "</tr>" + "".join(
        f"<tr><td>{E(p['plate'])}</td><td>{E(p['colour'])}</td><td>{E(p['what'])}</td><td>{p['grams']}</td>"
        f"<td>{E(p['hours'])}</td><td>{E(p['support'])}</td></tr>" for p in n["plates"]) + "</table>")
    for p in n["plates"]:
        src = os.path.join(ROOT, "print", "images", p["file"] + ".png")
        if p["file"] == "coupons-batch-2":
            continue  # already shown above, under the coupons
        dst = os.path.join(a.out, p["file"] + ".png")
        shutil.copy(src, dst)
        o.append(f"<p><b>{E(p['plate'])}</b> · {E(p['colour'])}</p>" + img(dst, p["plate"]))
    o.append(f"<p><b>{t['also']}</b></p><ul>" + "".join(f"<li>{E(x)}</li>" for x in n.get("also", [])) + "</ul>")
    o.append(f"<p><b>{t['not_yet']}</b></p><ul>" + "".join(f"<li>{E(x)}</li>" for x in n["not_yet"]) + "</ul>")
    o.append(f"<p><b>{t['may']}</b></p><ul>" + "".join(f"<li>{E(x)}</li>" for x in n.get("review_may_change", [])) + "</ul>")
    o.append(f"<h2>{t['s7']}</h2><ul>" + "".join(f"<li>{E(x)}</li>" for x in n["record"]) + "</ul>")
    o.append(f"<h2>{t['s8']}</h2><table>" + "".join(f"<tr><td><b>{E(k)}</b></td><td>{E(v)}</td></tr>" for k, v in n["glossary"]) + "</table>")
    for m in missing:
        o.append(f'<p class="falta">MISSING: {E(m)}</p>')
    name = "kit.html"
    path = os.path.join(a.out, name)
    open(path, "w").write("\n".join(o))
    print(path)
    print(f"{len(missing)} MISSING" if missing else "complete")
    sys.exit(1 if missing else 0)


if __name__ == "__main__":
    main()
