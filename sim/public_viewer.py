"""The public 3D viewer without its check warnings: they were for the design work, and the robot is finished.

    python sim/public_viewer.py <folder of `rh viewer`>

Takes the warnings out of viewer.json and hides their button, their panel and their count in index.html. The full check
report stays in cad/robot/verify-result.txt. Run by .github/workflows/viewer.yml on the site it publishes.
"""
import json
import os
import sys

HIDE = "<style>#pins, #dWarn { display: none !important }</style>\n</head>"
COUNT = " · ${meta.report.n_warn} warnings`;"


def clean(folder):
    page, data = os.path.join(folder, "index.html"), os.path.join(folder, "viewer.json")
    with open(page, encoding="utf-8") as f:
        html = f.read()
    for text in ('id="pins"', 'id="dWarn"', "</head>", COUNT):
        if html.count(text) != 1:
            sys.exit(f"public_viewer: {text!r} found {html.count(text)} times in {page}, not once: `rh viewer` changed its page")
    with open(data, encoding="utf-8") as f:
        meta = json.load(f)
    meta["warnings"] = []
    with open(data, "w", encoding="utf-8") as f:
        json.dump(meta, f, separators=(",", ":"))
    with open(page, "w", encoding="utf-8") as f:
        f.write(html.replace("</head>", HIDE).replace(COUNT, "`;"))


if __name__ == "__main__":
    if len(sys.argv) != 2:
        sys.exit(__doc__)
    clean(sys.argv[1])
