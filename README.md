# Lacunamancy · Atlas II

Divination by the gaps, and a computer science toy. Put three or more words, Wikipedia articles or places in, and read the circle through them, the edges between them and the holes around them.

https://nanobotco.github.io/lacunamancy/

- `page.html`: the page and its code.
- `docs/data/`: the dictionary, Wikipedia link graph and places, gzip files that load when opened.
- `tools/import.py`: takes a one-file edition of the Atlas apart into those two.
- `tools/build.py`: writes `docs/index.html`, the sitemap, robots.txt and llms.txt.
- `tools/card.mjs`: draws `docs/card.jpg`, the 1200×630 share card.

Text CC BY 4.0, code MIT. The data has its sources' own licences: see `NOTICE.txt`.
