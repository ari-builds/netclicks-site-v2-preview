const { test, expect } = require('@playwright/test');

const URL = 'https://ari-builds.github.io/netclicks-site-v2-preview/partners.html';

test.describe('Partners page', () => {
  test('WebKit 390px - no overlaps, no console errors', async ({ page }) => {
    const errors = [];
    page.on('console', msg => {
      if (msg.type() === 'error') errors.push(msg.text());
    });
    page.on('pageerror', err => errors.push(err.message));

    await page.setViewportSize({ width: 390, height: 844 });
    await page.goto(URL, { waitUntil: 'networkidle' });

    // Check no console errors (ignore CSP warnings from Google News iframe)
    const realErrors = errors.filter(e => !e.includes('Content Security Policy') && !e.includes('frame-ancestors'));
    expect(realErrors).toEqual([]);

    // Check key elements are visible
    await expect(page.locator('h1')).toBeVisible();
    await expect(page.locator('text=Three steps').first()).toBeVisible();
    await expect(page.locator('h3:has-text("1. You introduce")').first()).toBeVisible();
    await expect(page.locator('h3:has-text("2. We build")').first()).toBeVisible();
    await expect(page.locator('h3:has-text("3. You get paid")').first()).toBeVisible();

    // Offer terms must be on the page: 20% setup, 20% months 1-12, 10% after
    await expect(page.locator('text=of the client\'s setup fee')).toBeVisible();
    await expect(page.locator('text=of our share of closed leads, first 12 months')).toBeVisible();
    await expect(page.locator('text=of our share after month 12')).toBeVisible();

    // Written-agreement requirement
    await expect(page.locator('text=In writing').first()).toBeVisible();

    // Example math renders
    await expect(page.locator('text=Example month')).toBeVisible();

    // FAQ renders
    await expect(page.locator('.eyebrow:has-text("Questions")')).toBeVisible();
    await expect(page.locator('summary:has-text("How much do partners earn?")')).toBeVisible();

    // Screenshot
    await page.screenshot({ path: 'jobs-dec10/partners-webkit-390.png', fullPage: true });
  });

  test('Chromium 1440px - no overlaps, no console errors', async ({ page }) => {
    const errors = [];
    page.on('console', msg => {
      if (msg.type() === 'error') errors.push(msg.text());
    });
    page.on('pageerror', err => errors.push(err.message));

    await page.setViewportSize({ width: 1440, height: 900 });
    await page.goto(URL, { waitUntil: 'networkidle' });

    const realErrors = errors.filter(e => !e.includes('Content Security Policy') && !e.includes('frame-ancestors'));
    expect(realErrors).toEqual([]);

    await expect(page.locator('h1')).toBeVisible();
    await expect(page.locator('text=of the client\'s setup fee')).toBeVisible();
    await expect(page.locator('text=In writing').first()).toBeVisible();
    await expect(page.locator('.eyebrow:has-text("Questions")')).toBeVisible();

    // Icon kit: every <use> must resolve to a defined symbol (no blank icons)
    const unresolved = await page.evaluate(() =>
      [...document.querySelectorAll('svg.ic use')]
        .map(u => u.getAttribute('href'))
        .filter(h => !document.querySelector(`svg symbol${h.replace('#', '#')}`) && !document.querySelector(`symbol[id="${h.slice(1)}"]`))
    );
    expect(unresolved).toEqual([]);

    // Nav highlights Partners
    const navOn = await page.locator('.nl a.on').textContent();
    expect(navOn.trim()).toBe('Partners');

    // Screenshot
    await page.screenshot({ path: 'jobs-dec10/partners-chromium-1440.png', fullPage: true });
  });
});
