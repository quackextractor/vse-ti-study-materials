import { chromium } from 'file:///C:/Users/Soul/AppData/Local/Temp/pwplaywright/node_modules/playwright/index.mjs';
import { readFileSync } from 'node:fs';

const base = 'http://localhost:3100';
const ti = JSON.parse(readFileSync('app/ti-questions.json', 'utf8'));
const browser = await chromium.launch({ headless: true });
const page = await browser.newPage({ viewport: { width: 1280, height: 900 } });
const errors = [];
page.on('pageerror', (e) => errors.push(String(e)));
page.on('console', (m) => { if (m.type() === 'error') errors.push(m.text()); });

const ok = (cond, msg) => { if (!cond) throw new Error(msg); };

await page.goto(base);
await page.evaluate(() => localStorage.clear());
await page.reload();
await page.getByText('VŠE quiz', { exact: false }).first().waitFor();
ok((await page.locator('h1').innerText()).includes('Řešení problémů'), 'default subject title');

// Legacy data migrates into the problemy namespace.
await page.evaluate(() => {
  localStorage.clear();
  localStorage.setItem('rp1-settings', JSON.stringify({ theme: 'dark', count: 5 }));
});
await page.reload();
await page.waitForTimeout(150);
const migrated = await page.evaluate(() => localStorage.getItem('vse:problemy:settings'));
ok(migrated && JSON.parse(migrated).count === 5, 'legacy settings migrated');

// Switch to TI.
await page.getByRole('button', { name: 'TI', exact: true }).click();
await page.getByRole('heading', { name: 'TI – Technologie a informatika' }).waitFor();
ok((await page.locator('h1').innerText()).includes('TI'), 'TI title');
ok((await page.evaluate(() => JSON.parse(localStorage.getItem('vse:subject')))) === 'ti', 'subject persisted');

// All questions render text and checkbox inputs.
await page.getByRole('button', { name: 'Nastavení' }).click();
await page.getByLabel(/Všechny \(60\)/).click();
await page.locator('#count').selectOption('100');
await page.getByLabel(/Povolit vyhodnocení i s nezodpovězenými/).check();
await page.getByRole('button', { name: 'Nový test s tímto nastavením' }).click();
await page.waitForTimeout(300);
const textInputs = await page.locator('input[type="text"]').count();
const checkboxes = await page.locator('input[type="checkbox"]').count();
ok(textInputs >= 1, `write input rendered (${textInputs})`);
ok(checkboxes >= 1, `multi checkbox rendered (${checkboxes})`);

// Fill a known written answer and check instant feedback/score path.
const write = ti.find((q) => q.type === 'write');
const card = page.locator('.card', { hasText: write.q }).first();
const input = card.locator('input[type="text"]');
ok(await input.count() === 1, 'write card input');
await input.fill(write.a[0]);
await page.getByRole('button', { name: 'Vyhodnotit' }).click();
await page.waitForTimeout(300);
ok(await page.locator('.alert[role="status"]').count() > 0, 'result shown');

// Switch back to problemy, data still separate.
await page.getByRole('button', { name: 'Řešení problémů', exact: true }).click();
await page.getByRole('heading', { name: 'Řešení problémů I' }).waitFor();
ok((await page.locator('h1').innerText()).includes('Řešení problémů'), 'switch back');

if (errors.length) throw new Error(`browser errors:\n${errors.join('\n')}`);
console.log('UI OK: brand, migration, subject switch, hard render, write submit, switch back');
await browser.close();
