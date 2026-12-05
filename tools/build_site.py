"""Tanıtım sayfasını derler: _site/ içine index.html + güncel studyo.skill paketi."""
import json
import os
import shutil
import zipfile
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
OUT = ROOT / "_site"


def build() -> None:
    shutil.rmtree(OUT, ignore_errors=True)
    OUT.mkdir()

    html = (ROOT / "site" / "index.html").read_text(encoding="utf-8")
    sha = os.environ.get("GITHUB_SHA", "")[:7]
    ref = os.environ.get("GITHUB_REF_NAME", "")
    if sha:
        html = html.replace('"/*BUILD*/"', json.dumps(f"{ref}@{sha}" if ref else sha))
    (OUT / "index.html").write_text(html, encoding="utf-8")

    with zipfile.ZipFile(OUT / "studyo.skill", "w", zipfile.ZIP_DEFLATED) as z:
        for p in sorted((ROOT / "studyo").rglob("*")):
            if p.is_file() and "__pycache__" not in p.parts:
                z.write(p, p.relative_to(ROOT))
    (OUT / ".nojekyll").write_text("")
    print(f"_site hazır: {len(list(OUT.iterdir()))} dosya")


if __name__ == "__main__":
    build()
