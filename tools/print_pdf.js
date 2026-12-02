// Vytiskne HTML z tools/md_to_html.py do PDF (A4, číslo stránky v zápatí) v Chrome.
// Spuštění (Node.js 18+, Google Chrome):
//   npm install --prefix /tmp/tranzistor-test playwright-core@1.48.2
//   NODE_PATH=/tmp/tranzistor-test/node_modules node tools/print_pdf.js vstup.html vystup.pdf "Text v zápatí"
const { chromium } = require('playwright-core');
const path = require('path');
const [, , src, out, footer = ''] = process.argv;
const CHROME = process.env.CHROME || '/Applications/Google Chrome.app/Contents/MacOS/Google Chrome';
(async () => {
  const b = await chromium.launch({ executablePath: CHROME });
  const p = await b.newPage();
  await p.goto('file://' + path.resolve(src));
  await p.pdf({
    path: out, format: 'A4', printBackground: true, preferCSSPageSize: true, displayHeaderFooter: true,
    headerTemplate: '<div></div>',
    footerTemplate: `<div style="font-size:7.5pt;color:#7a8191;width:100%;padding:0 14mm;display:flex;justify-content:space-between;font-family:Helvetica,Arial,sans-serif"><span>${footer}</span><span><span class="pageNumber"></span> / <span class="totalPages"></span></span></div>`,
  });
  await b.close();
  console.log('PDF:', out);
})();
