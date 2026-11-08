// Měření rychlosti webu (složka web/) v Chrome se zpomaleným telefonem: LCP a CLS (Core Web Vitals)
// a objem přenesených dat. Vývojový nástroj týmu – web ho ke spuštění nepotřebuje.
//
// Spuštění (Node.js 18+, Google Chrome, Python 3 pro místní server):
//   npm install --prefix /tmp/tranzistor-test playwright-core@1.48.2
//   NODE_PATH=/tmp/tranzistor-test/node_modules node tools/test_performance.js [složka-webu]
// Profil: CPU 4× pomalejší, síť 1,6 Mb/s se zpožděním 150 ms (podobné „Slow 4G“), šířka 390 px.
// Hranice „dobrý“ podle web.dev: LCP ≤ 2,5 s, CLS ≤ 0,1.
const { chromium } = require('playwright-core');
const { spawn } = require('child_process');
const path = require('path');
const ROOT = path.resolve(process.argv[2] || path.join(__dirname, '..', 'web'));
const CHROME = process.env.CHROME || '/Applications/Google Chrome.app/Contents/MacOS/Google Chrome';
const PORT = 8000 + Math.floor(Math.random() * 900);
const PAGES = ['index.html', 'program.html', 'program/sum-a-signal.html', 'program/rodinna-dilna-svetelny-brouk.html', 'ucinkujici.html',
  'ucinkujici/kristyna-malatova.html', 'sceny.html', 'sceny/nabrezi.html', 'muj-program.html', 'prakticke-informace.html',
  'hledani.html?q=malatova', 'o-festivalu.html'];
let failures = 0;
const ok = (cond, msg) => { console.log((cond ? 'PASS ' : 'FAIL ') + msg); if (!cond) failures++; };

(async () => {
  const server = spawn('python3', ['-m', 'http.server', String(PORT), '--bind', '127.0.0.1', '--directory', ROOT], { stdio: 'ignore' });
  await new Promise((r) => setTimeout(r, 800));
  const browser = await chromium.launch({ executablePath: CHROME });
  try {
    for (const p of PAGES) {
      const ctx = await browser.newContext({ viewport: { width: 390, height: 844 }, deviceScaleFactor: 3, isMobile: true, hasTouch: true });
      const page = await ctx.newPage();
      const cdp = await ctx.newCDPSession(page);
      await cdp.send('Network.enable');
      await cdp.send('Network.setCacheDisabled', { cacheDisabled: true });
      await cdp.send('Network.emulateNetworkConditions', { offline: false, latency: 150, downloadThroughput: 1.6e6 / 8, uploadThroughput: 750e3 / 8 });
      await cdp.send('Emulation.setCPUThrottlingRate', { rate: 4 });
      await page.addInitScript(() => {
        window.__perf = { lcp: 0, cls: 0 };
        new PerformanceObserver((l) => l.getEntries().forEach((e) => { window.__perf.lcp = e.startTime; })).observe({ type: 'largest-contentful-paint', buffered: true });
        new PerformanceObserver((l) => l.getEntries().forEach((e) => { if (!e.hadRecentInput) window.__perf.cls += e.value; })).observe({ type: 'layout-shift', buffered: true });
      });
      await page.goto(`http://127.0.0.1:${PORT}/${p}`, { waitUntil: 'load' });
      await page.waitForTimeout(1500);
      await page.mouse.click(5, 300); // ukončí měření LCP jako první interakce uživatele
      const r = await page.evaluate(() => {
        const res = performance.getEntriesByType('resource'), nav = performance.getEntriesByType('navigation')[0];
        const kb = (res.reduce((s, e) => s + e.transferSize, 0) + nav.transferSize) / 1024;
        return { lcp: window.__perf.lcp / 1000, cls: window.__perf.cls, kb, requests: res.length + 1 };
      });
      ok(r.lcp <= 2.5 && r.cls <= 0.1, `${p} – LCP ${r.lcp.toFixed(2)} s, CLS ${r.cls.toFixed(3)}, ${Math.round(r.kb)} kB ve ${r.requests} požadavcích`);
      await ctx.close();
    }
  } finally {
    await browser.close();
    server.kill();
  }
  console.log(failures ? failures + ' FAILED' : 'ALL PASSED');
  process.exit(failures ? 1 : 0);
})();
