import { Page } from 'playwright';
import * as fs from 'fs/promises';
import * as path from 'path';

const SCREENSHOTS_DIR = process.env['SCREENSHOTS_DIR'] || path.join(process.cwd(), 'descargas');

async function ensureScreenshotsDir(): Promise<void> {
  await fs.mkdir(SCREENSHOTS_DIR, { recursive: true });
}

export async function takeScreenshot(
  page: Page,
  filename: string,
  options?: { fullPage?: boolean; timestamp?: boolean }
): Promise<string> {
  await ensureScreenshotsDir();
  const { fullPage = true, timestamp = true } = options || {};
  const name = timestamp ? `${filename}-${Date.now()}.png` : `${filename}.png`;
  const filepath = path.join(SCREENSHOTS_DIR, name);
  await page.screenshot({ path: filepath, fullPage });
  // eslint-disable-next-line no-console
  console.log(`✅ Captura guardada: ${filepath}`);
  return filepath;
}

export async function takeElementScreenshot(page: Page, selector: string, filename: string): Promise<string> {
  await ensureScreenshotsDir();
  await page.waitForSelector(selector, { state: 'visible', timeout: 5000 });
  const filepath = path.join(SCREENSHOTS_DIR, `${filename}-${Date.now()}.png`);
  const element = page.locator(selector);
  await element.screenshot({ path: filepath });
  // eslint-disable-next-line no-console
  console.log(`✅ Captura del elemento guardada: ${filepath}`);
  return filepath;
}

export async function takeModalScreenshot(page: Page, filename: string): Promise<string> {
  return await takeElementScreenshot(page, '[role="dialog"]', filename);
}

export async function takeMultipleScreenshots(page: Page, baseFilename: string, count: number, delayMs = 500): Promise<string[]> {
  const filepaths: string[] = [];
  for (let i = 0; i < count; i++) {
    const filepath = await takeScreenshot(page, `${baseFilename}-${i + 1}`, { timestamp: false });
    filepaths.push(filepath);
    if (i < count - 1) await page.waitForTimeout(delayMs);
  }
  return filepaths;
}
