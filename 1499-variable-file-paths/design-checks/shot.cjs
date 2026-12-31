const { webkit } = require("/home/pfms/pfms/node_modules/.pnpm/playwright-core@1.65.2/node_modules/playwright-core");
const [file, out, w, h] = process.argv.slice(2);
(async () => {
  const browser = await webkit.launch({ executablePath: "/home/pfms/.cache/ms-playwright/webkit-2388/pw_run.sh" });
  for (const colorScheme of ["light", "dark"]) {
    const page = await browser.newPage({ colorScheme, viewport: { width: +w, height: +h } });
    await page.goto("file://" + file);
    await page.screenshot({ path: `${out}-${colorScheme}.png` });
  }
  await browser.close();
})().catch((e) => { console.error(String(e).slice(0, 1500)); process.exit(1); });
