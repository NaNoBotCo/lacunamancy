"""Take a one-file Lacunamancy Atlas apart for the web: page.html (markup and code) and docs/data/*.bin (gzip).

    python3 tools/import.py ~/Documents/Lacunamancy-Atlas-R2.html && python3 tools/build.py

The one-file edition carries its data inside itself, 49 MB of it. Here each source is a file
that loads when it is opened. The swaps below stop the import if the code they replace has changed.
"""
import base64, gzip, json, pathlib, re, sys

root = pathlib.Path(__file__).resolve().parent.parent
src = pathlib.Path(sys.argv[1]).expanduser().read_text(encoding="utf-8")
data = root / "docs/data"
data.mkdir(parents=True, exist_ok=True)
tag = re.compile(r'<script type="application/octet-stream" id="(\w+)Data">([^<]*)</script>\n?')
sizes = {}
for m in tag.finditer(src):
    for i, part in enumerate(m[2].split("|")):
        b = base64.b64decode(part)
        gzip.decompress(b)
        (data / f"{m[1]}{i}.bin").write_bytes(b)
        sizes[f"{m[1]}{i}"] = len(b)
page = tag.sub("", src)
if "octet-stream" in page or len(sizes) != 8:
    sys.exit(f"data blocks: {sizes}")

SWAPS = [
    # the reader: files in data/ in place of base64 in the page
    ("function decode(s){let str=atob(s),a=new Uint8Array(str.length);for(let i=0;i<a.length;i++)a[i]=str.charCodeAt(i);return a}\n"
     "async function unpack(val,asJSON=false){let bytes=decode(val);let rsp=new Response(new Blob([bytes]).stream().pipeThrough(new DecompressionStream('gzip')));return asJSON?rsp.json():rsp.arrayBuffer()}",
     "const packs=new Map(),sizes=" + json.dumps(sizes, separators=(",", ":")) + "\n"
     "let got=0,want=0\n"
     "async function pull(name){\n"
     " if(!packs.has(name)){\n"
     " want+=sizes[name]\n"
     " let rsp=await fetch('data/'+name+'.bin'),parts=[]\n"
     " if(!rsp.ok)throw Error('The data did not arrive ('+rsp.status+')')\n"
     " for(let r=rsp.body.getReader(),c;!(c=await r.read()).done;){parts.push(c.value);got+=c.value.length\n"
     " if(busy&&want>1e6)warn('Opening '+titles[mode]+'… '+Math.floor(got/1e6)+' of '+Math.round(want/1e6)+' MB')}\n"
     " packs.set(name,new Blob(parts))}\n"
     " return packs.get(name)\n"
     "}\n"
     "async function unpack(name,asJSON=false){let rsp=new Response((await pull(name)).stream().pipeThrough(new DecompressionStream('gzip')));return asJSON?rsp.json():rsp.arrayBuffer()}"),
    ("if(k!=='custom'){let data=$(k+'Data').textContent.split('|');meta=await unpack(data[0],true);raw=await unpack(data[1])}else meta=custom.meta",
     "got=want=0\n"
     " if(k!=='custom')[meta,raw]=await Promise.all([unpack(k+'0',true),unpack(k+'1'),...(k==='lex'?[pull('sense0'),pull('sense1')]:[])]);else meta=custom.meta"),
    ("if(!senseMap){let p=$('senseData').textContent.split('|');let data=await unpack(p[0],true);extraRaw=new Int8Array(await unpack(p[1]));[senseMap,senseIDs]=data}",
     "if(!senseMap){let data=await unpack('sense0',true);extraRaw=new Int8Array(await unpack('sense1'));[senseMap,senseIDs]=data}"),
    ("(await unpack($('geoData').textContent.split('|')[0],true))[2]", "(await unpack('geo0',true))[2]"),
    ("' · Try opening this file in current desktop Chrome.'", "' · Reload the page, or open it in current desktop Chrome.'"),
    # what the page says about where it runs
    ("All calculations run locally. No account, server or API is required.", "The calculations run in your browser."),
    ("Each record takes one line. Your file stays in the browser.", "Each record takes one line. The browser reads the file."),
]
for old, new in SWAPS:
    if page.count(old) != 1:
        sys.exit(f"found {page.count(old)} times, wanted once: {old[:80]}")
    page = page.replace(old, new)
if re.search(r"\$\([^)]*Data'\)", page):
    sys.exit("something still reads data from the page")
(root / "page.html").write_text(page, encoding="utf-8")
print("page.html", len(page), "·", sum(sizes.values()), "bytes of data in", len(sizes), "files")
