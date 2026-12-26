"""Put page.html into docs/index.html with the head GitHub Pages needs, and write the small files beside it."""
import datetime, pathlib

root = pathlib.Path(__file__).resolve().parent.parent
docs = root / "docs"
url = "https://nanobotco.github.io/lacunamancy/"
desc = ("Lacunamancy, divination by the gaps, and a computer science toy: put three or more words, Wikipedia articles "
        "or places in and read the circle through them, the edges between them and the holes around them.")
head = f"""<meta name="description" content="{desc}">
<link rel="canonical" href="{url}">
<meta name="theme-color" content="#0b1019">
<link rel="icon" href="data:image/svg+xml,%3Csvg xmlns='http://www.w3.org/2000/svg' viewBox='0 0 64 64'%3E%3Crect width='64' height='64' rx='14' fill='%230b1019'/%3E%3Ccircle cx='32' cy='32' r='19' fill='none' stroke='%23a3efd8' stroke-width='3'/%3E%3Cellipse cx='32' cy='32' rx='27' ry='11' transform='rotate(-28 32 32)' fill='none' stroke='%23e5c997' stroke-width='3'/%3E%3C/svg%3E">
<meta property="og:type" content="website"><meta property="og:site_name" content="NaNoBotCo">
<meta property="og:title" content="Lacunamancy · Atlas II">
<meta property="og:description" content="Three words make a circle. Read the gaps.">
<meta property="og:url" content="{url}">
<meta property="og:image" content="{url}card.jpg">
<meta property="og:image:width" content="1200"><meta property="og:image:height" content="630">
<meta property="og:image:alt" content="The word Lacunamancy beside a star chart of words: a circle drawn through three of them, with coloured arcs for the words nearest its rim.">
<meta name="twitter:card" content="summary_large_image"><meta name="twitter:image" content="{url}card.jpg">
"""
page = (root / "page.html").read_text(encoding="utf-8")
mark = "<title>Lacunamancy · Atlas II</title>\n"
if page.count(mark) != 1:
    raise SystemExit("the title line has changed; check build.py")
(docs / "index.html").write_text(page.replace(mark, mark + head), encoding="utf-8")
(docs / "sitemap.xml").write_text(f"""<?xml version="1.0" encoding="UTF-8"?>
<urlset xmlns="http://www.sitemaps.org/schemas/sitemap/0.9">
  <url><loc>{url}</loc><lastmod>{datetime.date.today().isoformat()}</lastmod></url>
</urlset>
""")
(docs / "robots.txt").write_text(f"User-agent: *\nAllow: /\nSitemap: {url}sitemap.xml\n")
(docs / "llms.txt").write_text(f"""# Lacunamancy · Atlas II · ลาคูนาแมนซี

Divination by the gaps, and a computer science toy. A lacuna is a gap. Put three or more names in; each is a point in a space of many dimensions, and the page reads the shape they make.

- Dictionary: 157,731 words and phrases from Open English WordNet, 224 dimensions. Pick one meaning of a word, blend them all, or roll for one.
- Wikipedia: 4,592 article titles placed by the links between them, 128 dimensions, with the shortest path from title to title.
- Places: populated places from Natural Earth on a globe.
- Import: your own CSV or TSV of vectors or coordinates, up to 200,000 rows.
- Three names: the circle through them, the triangle, the outer layers, the widest gaps, and which entry is nearest at each point.
- Four or more names: edges, center, balance, reverse.
- Save reading: the numbers as JSON.

Opening the dictionary downloads 34 MB. Wikipedia is 2.4 MB, Places under 0.1 MB.

Data: Open English WordNet (CC BY 4.0), derived from Princeton WordNet (WordNet License); Wikispeedia link graph, Robert West, Joelle Pineau, Doina Precup and Jure Leskovec, from Wikipedia contributors' articles; Natural Earth (public domain).

Page: {url}
Repo: https://github.com/NaNoBotCo/lacunamancy

Text CC BY 4.0, code MIT. The data has its sources' own licences, printed in the page under Data, methods & credits.
""", encoding="utf-8")
print("built", docs / "index.html")
