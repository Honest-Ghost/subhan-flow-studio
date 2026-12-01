import { chromium } from 'playwright-core';
const browser = await chromium.connectOverCDP('http://127.0.0.1:9333');
const page = browser.contexts()[0].pages().find(p => p.url().includes('flow.google.com/project'));
page.setDefaultTimeout(3000);
const open = async () => { if (!(await page.locator('input[aria-label=Length]').count())) { await page.getByRole('button', { name: 'Settings trigger' }).click(); await page.waitForTimeout(600); } };
await open();
const read = () => page.evaluate(() => { const i=document.querySelector('input[aria-label=Length]'); const txt=document.body.innerText; return { v:i?.value, len:(txt.match(/Length\s*\n?\s*(\d+)\s*Sec/i)||[])[1], credits:(txt.match(/(\d+)\s+credits/)||[])[1] }; });
const out=[];
for (const v of [0,1,2,3,4,5,6,7,8,9,10,11,12]) {
  await page.evaluate((v)=>{ const i=document.querySelector('input[aria-label=Length]'); i.focus(); }, v);
  await page.keyboard.press('Home'); for (let k=0;k<v;k++) await page.keyboard.press('ArrowRight');
  await page.waitForTimeout(350); out.push(await read());
}
console.log(JSON.stringify(out));
await page.getByRole('button', { name: 'Select model family' }).click().catch(e=>console.log('modelbtn',e.message)); await page.waitForTimeout(500);
console.log('models:', JSON.stringify((await page.getByRole('menuitem').allInnerTexts()).map(s=>s.replace(/\s+/g,' ').trim())));
await page.keyboard.press('Escape');
process.exit(0);
