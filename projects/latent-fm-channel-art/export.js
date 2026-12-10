// Renders each art board to an exact-size PNG. Usage: node export.js
const { chromium } = require('playwright');
const path = require('path');
(async () => {
  const b = await chromium.launch();
  const p = await b.newPage({ viewport: { width: 3200, height: 3200 }, deviceScaleFactor: 1 });
  await p.goto('file://' + path.join(__dirname, 'art.html'));
  await p.waitForSelector('body[data-ready="1"]');
  for (const [id, name] of [['profile', 'latent-fm-profile-800.png'], ['banner', 'latent-fm-youtube-banner-2560x1440.png'], ['cover', 'latent-fm-podcast-cover-3000.png']]) {
    await p.locator('#' + id).screenshot({ path: path.join(__dirname, 'out', name) });
    console.log('wrote', name);
  }
  await b.close();
})();
