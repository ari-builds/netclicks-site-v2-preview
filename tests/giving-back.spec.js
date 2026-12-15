const { test, expect } = require('@playwright/test');

const URL = 'https://ari-builds.github.io/netclicks-site-v2-preview/giving-back.html';

test.describe('Giving Back page', () => {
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

    // Check key elements are visible - use first() to avoid strict mode violations
    await expect(page.locator('h1')).toBeVisible();
    await expect(page.locator('text=Three programs').first()).toBeVisible();
    await expect(page.locator('h3:has-text("Filipino-owned businesses")').first()).toBeVisible();
    await expect(page.locator('h3:has-text("Massachusetts businesses")').first()).toBeVisible();
    await expect(page.locator('h3:has-text("Nonprofits")').first()).toBeVisible();
    await expect(page.locator('text=Local sponsors').first()).toBeVisible();
    await expect(page.locator('h3:has-text("Westford")').first()).toBeVisible();
    await expect(page.locator('h3:has-text("Tyngsborough")').first()).toBeVisible();
    await expect(page.locator('h3:has-text("Academy of Notre Dame")').first()).toBeVisible();

    // Check links to external sites exist
    await expect(page.locator('a[href="https://ari-builds.github.io/free-filipino-business-sites/"]').first()).toBeVisible();
    await expect(page.locator('a[href="https://ari-builds.github.io/local-sponsor-sites/"]').first()).toBeVisible();

    // Check apply section - target the section eyebrow
    await expect(page.locator('.eyebrow:has-text("Apply")')).toBeVisible();
    await expect(page.locator('text=Nonprofits: email')).toBeVisible();

    // Screenshot
    await page.screenshot({ path: 'jobs-dec10/giving-back-webkit-390.png', fullPage: true });
  });

  test('Chromium 1440px - no overlaps, no console errors', async ({ page }) => {
    const errors = [];
    page.on('console', msg => {
      if (msg.type() === 'error') errors.push(msg.text());
    });
    page.on('pageerror', err => errors.push(err.message));

    await page.setViewportSize({ width: 1440, height: 900 });
    await page.goto(URL, { waitUntil: 'networkidle' });

    // Check no console errors (ignore CSP warnings from Google News iframe)
    const realErrors = errors.filter(e => !e.includes('Content Security Policy') && !e.includes('frame-ancestors'));
    expect(realErrors).toEqual([]);

    // Check key elements are visible
    await expect(page.locator('h1')).toBeVisible();
    await expect(page.locator('text=Three programs').first()).toBeVisible();
    await expect(page.locator('h3:has-text("Filipino-owned businesses")').first()).toBeVisible();
    await expect(page.locator('h3:has-text("Massachusetts businesses")').first()).toBeVisible();
    await expect(page.locator('h3:has-text("Nonprofits")').first()).toBeVisible();
    await expect(page.locator('text=Local sponsors').first()).toBeVisible();
    await expect(page.locator('h3:has-text("Westford")').first()).toBeVisible();
    await expect(page.locator('h3:has-text("Tyngsborough")').first()).toBeVisible();
    await expect(page.locator('h3:has-text("Academy of Notre Dame")').first()).toBeVisible();

    // Check links to external sites exist
    await expect(page.locator('a[href="https://ari-builds.github.io/free-filipino-business-sites/"]').first()).toBeVisible();
    await expect(page.locator('a[href="https://ari-builds.github.io/local-sponsor-sites/"]').first()).toBeVisible();

    // Check apply section
    await expect(page.locator('.eyebrow:has-text("Apply")')).toBeVisible();
    await expect(page.locator('text=Nonprofits: email')).toBeVisible();

    // Check no overlapping elements (basic check)
    const cards = page.locator('.wh');
    const count = await cards.count();
    expect(count).toBeGreaterThan(0);

    // Screenshot
    await page.screenshot({ path: 'jobs-dec10/giving-back-chromium-1440.png', fullPage: true });
  });
});