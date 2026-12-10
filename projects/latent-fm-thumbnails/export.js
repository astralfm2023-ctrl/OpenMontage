// Renders one 1280x720 PNG per entry in episodes.json (or a JSON file passed as argv[2]).
// Usage (repo root): NODE_PATH=$(npm root -g) node projects/latent-fm-thumbnails/export.js [episodes.json]
const { chromium } = require('playwright');
const fs = require('fs');
const path = require('path');

(async () => {
  const list = JSON.parse(fs.readFileSync(process.argv[2] || path.join(__dirname, 'episodes.json'), 'utf8'));
  const browser = await chromium.launch();
  for (const ep of list) {
    const page = await browser.newPage({ viewport: { width: 1280, height: 720 }, deviceScaleFactor: 1 });
    // photo paths are relative to this folder (e.g. "photos/ep01.jpg")
    const data = Object.assign({}, ep, { photo: ep.photo ? path.join(__dirname, ep.photo) : null });
    await page.addInitScript((d) => { window.EPISODE = d; }, data);
    await page.goto('file://' + path.join(__dirname, 'template.html'));
    await page.waitForSelector('body[data-ready="1"]');
    const out = path.join(__dirname, 'out', (ep.file || 'thumb') + '.png');
    await page.locator('#thumb').screenshot({ path: out });
    console.log('wrote', path.relative(process.cwd(), out));
    await page.close();
  }
  await browser.close();
})();
