const { test, expect } = require('@playwright/test');

const URL = 'https://ari-builds.github.io/netclicks-site-v2-preview/partners.html';

async function expectNoErrors(page, errors) {
  const realErrors = errors.filter(e => !e.includes('Content Security Policy') && !e.includes('frame-ancestors'));
  expect(realErrors).toEqual([]);
}

test.describe('Partners page', () => {
  test('WebKit 390px - content, offer terms, icons, no console errors', async ({ page }, testInfo) => {
    test.skip(testInfo.project.name !== 'webkit-390', 'Runs in the webkit-390 project only');
    const errors = [];
    page.on('console', msg => { if (msg.type() === 'error') errors.push(msg.text()); });
    page.on('pageerror', err => errors.push(err.message));

    await page.emulateMedia({ reducedMotion: 'reduce' });
    await page.setViewportSize({ width: 390, height: 844 });
    await page.goto(URL, { waitUntil: 'networkidle' });
    await expectNoErrors(page, errors);

    await expect(page.locator('h1')).toBeVisible();
    await expect(page.locator('text=Three steps').first()).toBeVisible();
    await expect(page.locator('h3:has-text("1. You introduce")').first()).toBeVisible();
    await expect(page.locator('h3:has-text("2. We build")').first()).toBeVisible();
    await expect(page.locator('h3:has-text("3. You get paid")').first()).toBeVisible();

    // Offer terms: 20% setup, 20% months 1-12, 10% after, written agreement
    await expect(page.getByText("of the client's setup fee", { exact: true })).toBeVisible();
    await expect(page.getByText('of our share of closed leads, first 12 months', { exact: true })).toBeVisible();
    await expect(page.getByText('of our share after month 12', { exact: true })).toBeVisible();
    await expect(page.locator('text=In writing').first()).toBeVisible();
    await expect(page.locator('text=Example month')).toBeVisible();
    await expect(page.locator('.eyebrow:has-text("Questions")')).toBeVisible();
    await expect(page.locator('summary:has-text("How much do partners earn?")')).toBeVisible();

    // Icon kit: every <use> resolves to a symbol (no blank icons)
    const unresolved = await page.evaluate(() =>
      [...document.querySelectorAll('svg.ic use')]
        .map(u => u.getAttribute('href'))
        .filter(h => !document.querySelector(`symbol${h}`))
    );
    expect(unresolved).toEqual([]);
    expect(await page.locator('svg.ic use').count()).toBeGreaterThan(8);

    // Reveal content is visible under reduced motion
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

    // Clean full-page capture (hide fixed chat/preferred-source widgets so they do not overlap content in stitched image)
    await page.addStyleTag({ content: '.cw,.gpref{display:none!important}' });
    await page.evaluate(() => document.fonts.ready);
    await page.screenshot({ path: 'jobs-dec10/partners-webkit-390.png', fullPage: true, scale: 'css' });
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

    await expect(page.locator('h1')).toBeVisible();
    await expect(page.locator('text=of the client\'s setup fee').first()).toBeVisible();
    await expect(page.locator('text=In writing').first()).toBeVisible();
    await expect(page.locator('.eyebrow:has-text("Questions")')).toBeVisible();

    const unresolved = await page.evaluate(() =>
      [...document.querySelectorAll('svg.ic use')]
        .map(u => u.getAttribute('href'))
        .filter(h => !document.querySelector(`symbol${h}`))
    );
    expect(unresolved).toEqual([]);

    const navOn = await page.locator('.nl a.on').textContent();
    expect(navOn.trim()).toBe('Partners');

    const hidden = await page.evaluate(() =>
      [...document.querySelectorAll('.rv')].filter(el => getComputedStyle(el).opacity !== '1').length
    );
    expect(hidden).toBe(0);

    await page.addStyleTag({ content: '.cw,.gpref{display:none!important}' });
    await page.evaluate(() => document.fonts.ready);
    await page.screenshot({ path: 'jobs-dec10/partners-chromium-1440.png', fullPage: true, scale: 'css' });
  });

  test('Reveal animation replays in both scroll directions', async ({ page }) => {
    await page.setViewportSize({ width: 1440, height: 900 });
    await page.goto(URL, { waitUntil: 'networkidle' });
    const target = page.locator('.faq.rv').first();
    await target.scrollIntoViewIfNeeded();
    await expect(target).toHaveClass(/in/);
    await page.evaluate(() => window.scrollTo(0, 0));
    await expect(target).not.toHaveClass(/in/);
    await target.scrollIntoViewIfNeeded();
    await expect(target).toHaveClass(/in/);
  });
});
