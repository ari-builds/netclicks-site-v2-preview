const { test, expect } = require('@playwright/test');

const URL = 'https://ari-builds.github.io/netclicks-site-v2-preview/giving-back.html';

async function expectNoErrors(page, errors) {
  const realErrors = errors.filter(e => !e.includes('Content Security Policy') && !e.includes('frame-ancestors'));
  expect(realErrors).toEqual([]);
}

async function expectContent(page) {
  await expect(page.locator('h1')).toBeVisible();
  await expect(page.locator('text=Three programs').first()).toBeVisible();
  await expect(page.locator('h3:has-text("Filipino-owned businesses")').first()).toBeVisible();
  await expect(page.locator('h3:has-text("Massachusetts businesses")').first()).toBeVisible();
  await expect(page.locator('h3:has-text("Nonprofits")').first()).toBeVisible();
  await expect(page.locator('text=Local sponsors').first()).toBeVisible();
  await expect(page.locator('h3:has-text("Westford")').first()).toBeVisible();
  await expect(page.locator('h3:has-text("Tyngsborough")').first()).toBeVisible();
  await expect(page.locator('h3:has-text("Academy of Notre Dame")').first()).toBeVisible();
}

test.describe('Giving Back page', () => {
  test('WebKit 390px - content, programs, icons, no console errors', async ({ page }, testInfo) => {
    test.skip(testInfo.project.name !== 'webkit-390', 'Runs in the webkit-390 project only');
    const errors = [];
    page.on('console', msg => { if (msg.type() === 'error') errors.push(msg.text()); });
    page.on('pageerror', err => errors.push(err.message));

    await page.emulateMedia({ reducedMotion: 'reduce' });
    await page.setViewportSize({ width: 390, height: 844 });
    await page.goto(URL, { waitUntil: 'networkidle' });
    await expectNoErrors(page, errors);
    await expectContent(page);

    await expect(page.locator('a[href="https://ari-builds.github.io/free-filipino-business-sites/"]').first()).toBeVisible();
    await expect(page.locator('a[href="https://ari-builds.github.io/local-sponsor-sites/"]').first()).toBeVisible();
    await expect(page.locator('.eyebrow:has-text("Apply")')).toBeVisible();
    await expect(page.locator('text=Nonprofits: email').first()).toBeVisible();
    await expect(page.locator('a[href="mailto:netclicksbyari@gmail.com?subject=Nonprofit%20site%20request"]').first()).toBeAttached();

    // Icon kit: every <use> resolves to a symbol (no blank icons, no emoji)
    const unresolved = await page.evaluate(() =>
      [...document.querySelectorAll('svg.ic use')]
        .map(u => u.getAttribute('href'))
        .filter(h => !document.querySelector(`symbol${h}`))
    );
    expect(unresolved).toEqual([]);
    expect(await page.locator('svg.ic use').count()).toBeGreaterThan(15);

    const hidden = await page.evaluate(() =>
      [...document.querySelectorAll('.rv')].filter(el => getComputedStyle(el).opacity !== '1').length
    );
    expect(hidden).toBe(0);

    // Mobile nav menu opens
    const menuBtn = page.locator('.nc-burger').first();
    await expect(menuBtn).toBeVisible();
    await menuBtn.click();
    await expect(page.locator('.nc-menu.open')).toBeVisible();
    await page.locator('.nc-menu__close').click();
    await expect(page.locator('.nc-menu.open')).toHaveCount(0);

    await page.addStyleTag({ content: '.cw,.gpref{display:none!important}' });
    await page.evaluate(() => document.fonts.ready);
    await page.screenshot({ path: 'jobs-dec10/giving-back-webkit-390.png', fullPage: true, scale: 'css' });
  });

  test('Chromium 1440px - content, nav state, icons, no console errors', async ({ page }, testInfo) => {
    test.skip(testInfo.project.name !== 'chromium-1440', 'Runs in the chromium-1440 project only');
    const errors = [];
    page.on('console', msg => { if (msg.type() === 'error') errors.push(msg.text()); });
    page.on('pageerror', err => errors.push(err.message));

    await page.emulateMedia({ reducedMotion: 'reduce' });
    await page.setViewportSize({ width: 1440, height: 900 });
    await page.goto(URL, { waitUntil: 'networkidle' });
    await expectNoErrors(page, errors);
    await expectContent(page);

    await expect(page.locator('a[href="https://ari-builds.github.io/free-filipino-business-sites/"]').first()).toBeVisible();
    await expect(page.locator('a[href="https://ari-builds.github.io/local-sponsor-sites/"]').first()).toBeVisible();
    await expect(page.locator('.eyebrow:has-text("Apply")')).toBeVisible();
    await expect(page.locator('text=Nonprofits: email').first()).toBeVisible();

    const navOn = await page.locator('.nl a.on').textContent();
    expect(navOn.trim()).toBe('Giving back');

    const unresolved = await page.evaluate(() =>
      [...document.querySelectorAll('svg.ic use')]
        .map(u => u.getAttribute('href'))
        .filter(h => !document.querySelector(`symbol${h}`))
    );
    expect(unresolved).toEqual([]);

    const hidden = await page.evaluate(() =>
      [...document.querySelectorAll('.rv')].filter(el => getComputedStyle(el).opacity !== '1').length
    );
    expect(hidden).toBe(0);

    await page.addStyleTag({ content: '.cw,.gpref{display:none!important}' });
    await page.evaluate(() => document.fonts.ready);
    await page.screenshot({ path: 'jobs-dec10/giving-back-chromium-1440.png', fullPage: true, scale: 'css' });
  });

  test('Reveal animation replays in both scroll directions', async ({ page }) => {
    await page.setViewportSize({ width: 1440, height: 900 });
    await page.goto(URL, { waitUntil: 'networkidle' });
    const target = page.locator('.apply.rv').first();
    await target.scrollIntoViewIfNeeded();
    await expect(target).toHaveClass(/in/);
    await page.evaluate(() => window.scrollTo(0, 0));
    await expect(target).not.toHaveClass(/in/);
    await target.scrollIntoViewIfNeeded();
    await expect(target).toHaveClass(/in/);
  });
});
