#!/usr/bin/env python3
"""Regenerate the static mapset table from Geoputer's mapsets directory."""

import argparse
import configparser
import csv
import html
import re
from pathlib import Path
from urllib.parse import quote

START = "<!-- catalog:start -->"
END = "<!-- catalog:end -->"
RELEASE_BASE = "https://github.com/nyatla/geoputer/releases/download/v0.1.0"


def row_for(ini: Path, source_id: str) -> tuple[str, str]:
    config = configparser.ConfigParser(interpolation=None)
    if not config.read(ini, encoding="utf-8"):
        raise ValueError(f"Cannot read {ini}")
    languages = [name for name in config.sections() if name != "dataset"]
    if not languages or "en" not in languages:
        raise ValueError(f"Missing English Wordbook: {ini}")
    if "ja" in languages:
        title = (f'<ml-block><span data-lang="ja">{html.escape(config["ja"]["title"])}</span>'
                 f'<span data-lang="en">{html.escape(config["en"]["title"])}</span></ml-block>')
        description = (f'<ml-block><span data-lang="ja">{html.escape(config["ja"]["description"])}</span>'
                       f'<span data-lang="en">{html.escape(config["en"]["description"])}</span></ml-block>')
    else:
        title = html.escape(config["en"]["title"])
        description = html.escape(config["en"]["description"])
    identifier = ini.parent.name
    zip_url = f"{RELEASE_BASE}/{quote(identifier)}.zip"
    map_url = f"../galuchat/maps/?dataset={quote(source_id)}"
    cells = [
        f'<span class="mapset-name">{title}</span><span class="mapset-id">{html.escape(identifier)}</span>',
        description,
        ", ".join(html.escape(language) for language in languages),
        (f'<a href="{html.escape(zip_url, quote=True)}"><ml-text ja="ZIPを取得" en="Download ZIP"></ml-text></a>'
         f'<a href="{html.escape(map_url, quote=True)}"><ml-text ja="地図で見る" en="View map"></ml-text></a>'),
    ]
    markup = "            <tr>" + "".join(
        f'<td class="mapset-links">{cell}</td>' if index == 3 else f'<td>{cell}</td>'
        for index, cell in enumerate(cells)) + "</tr>"
    return identifier, markup


def main() -> None:
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("mapsets", type=Path, help="Path to Geoputer's mapsets directory")
    args = parser.parse_args()
    manifest = args.mapsets.parent / "tools/mapsets_sources.tsv"
    with manifest.open(encoding="utf-8", newline="") as source:
        sources = {row["id"]: Path(row["release_zip"]).stem
                   for row in csv.DictReader(source, delimiter="\t")}
    inis = list(args.mapsets.glob("*/dataset.ini"))
    mapset_ids = {ini.parent.name for ini in inis}
    if not inis or mapset_ids != sources.keys():
        raise ValueError(f"Mapset/source IDs differ: {mapset_ids ^ sources.keys()}")
    config = Path(__file__).resolve().parents[2] / "galuchat/maps/config.js"
    available_maps = set(re.findall(r'\bid: "([^"]+)"', config.read_text(encoding="utf-8")))
    missing_maps = set(sources.values()) - available_maps
    if missing_maps:
        raise ValueError(f"No published map page for: {sorted(missing_maps)}")
    rows = [row_for(ini, sources[ini.parent.name]) for ini in inis]
    if not rows:
        parser.error(f"No dataset.ini files found in {args.mapsets}")
    rows.sort(key=lambda entry: (entry[0][:2] != "jp", entry[0]))
    page = Path(__file__).resolve().parents[1] / "mapsets.html"
    source = page.read_text(encoding="utf-8")
    if source.count(START) != 1 or source.count(END) != 1:
        raise ValueError("Catalog markers missing or repeated")
    before, remainder = source.split(START, 1)
    _, after = remainder.split(END, 1)
    rendered = "\n".join(markup for _, markup in rows)
    output = before + START + "\n" + rendered + "\n" + END + after
    output, count = re.subn(r'(id="catalog-count"[^>]*>).*?(</p>)',
                            lambda match: f'{match.group(1)}{len(rows)} / {len(rows)}{match.group(2)}', output, count=1)
    if count != 1:
        raise ValueError("Catalog count marker missing")
    page.write_text(output, encoding="utf-8")
    print(f"Updated {page}: {len(rows)} mapsets")


if __name__ == "__main__":
    main()
