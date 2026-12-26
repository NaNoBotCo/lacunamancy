// card.mjs: draw docs/card.jpg, the 1200×630 share card, from the page's own chart.
//   node tools/card.mjs <folder whose node_modules has playwright-core>
import { createRequire } from 'node:module'
import http from 'node:http'
import fs from 'node:fs'
import path from 'node:path'
const root = path.resolve(import.meta.dirname, '..'), docs = path.join(root, 'docs')
const { chromium } = createRequire(path.resolve(process.argv[2]) + '/')('playwright-core')
const srv = http.createServer((q, s) => { let p = path.join(docs, q.url.split('?')[0]); if (p.endsWith('/')) p += 'index.html'
  fs.readFile(p, (e, b) => { s.writeHead(e ? 404 : 200, { 'content-type': p.endsWith('.html') ? 'text/html' : 'application/octet-stream' }); s.end(b) }) }).listen(0, '127.0.0.1')
await new Promise(r => srv.once('listening', r))
const b = await chromium.launch({ executablePath: process.env.CHROME || '/Applications/Google Chrome.app/Contents/MacOS/Google Chrome' })
const p = await b.newPage({ viewport: { width: 1200, height: 900 }, deviceScaleFactor: 2 })
await p.goto(`http://127.0.0.1:${srv.address().port}/`)
await p.waitForFunction(() => typeof ready !== 'undefined' && ready && !busy)
const chart = await p.evaluate(() => { plot(['oracle', 'river', 'algorithm'].map(w => lookup.get(w))); return document.getElementById('field').toDataURL('image/png') })
const c = await b.newPage({ viewport: { width: 1200, height: 630 } })
await c.setContent(`<style>*{box-sizing:border-box}body{margin:0;width:1200px;height:630px;overflow:hidden;background:#0b1019;color:#eef1f1;font:28px/1.4 system-ui,"Thonburi",sans-serif}
img{position:absolute;right:-6px;top:0;height:630px;-webkit-mask:linear-gradient(90deg,transparent,#000 16%)}
div{position:absolute;left:60px;top:0;bottom:0;width:520px;display:flex;flex-direction:column;justify-content:center;gap:16px}
h1{font:400 76px/1 Georgia,serif;letter-spacing:-2px;margin:0;color:#a3efd8}b{font-weight:500;font-size:32px;color:#f9ce91}p{margin:0;font-size:32px}small{font-size:23px;color:#adbbca}</style>
<img src="${chart}"><div><small>ATLAS II</small><h1>Lacunamancy</h1><b>ลาคูนาแมนซี ทำนายจากช่องว่าง</b><p>Three words make a circle.<br>Read the gaps.</p><small>nanobotco.github.io/lacunamancy</small></div>`)
await c.waitForTimeout(300)
await c.screenshot({ path: path.join(docs, 'card.jpg'), type: 'jpeg', quality: 86 })
if (process.argv[3]) for (const [n, w, h] of [['phone', 412, 820], ['desk', 1280, 860]]) {
  const x = await b.newContext({ viewport: { width: w, height: h }, deviceScaleFactor: 1.5, isMobile: w < 500, hasTouch: w < 500 }), q = await x.newPage(), bad = []
  q.on('console', m => m.type() === 'error' && bad.push(m.text())); q.on('pageerror', e => bad.push(String(e)))
  await q.goto(`http://127.0.0.1:${srv.address().port}/`); await q.waitForFunction(() => typeof ready !== 'undefined' && ready && !busy)
  await q.screenshot({ path: path.join(process.argv[3], n + '.png') })
  if (w < 500) { await q.evaluate(() => document.getElementById('triple').scrollIntoView()); await q.screenshot({ path: path.join(process.argv[3], n + '2.png') }) }
  console.log(n, 'errors', bad, 'sideways scroll', await q.evaluate(() => document.documentElement.scrollWidth - innerWidth))
}
await b.close(); srv.close()
console.log('card.jpg', fs.statSync(path.join(docs, 'card.jpg')).size)
