import { chromium } from 'playwright';
import { HomePage } from './pom/home.page';
import { retry } from './utils/retry';
import { InputSchema } from './schema/input.schema';
import { promises as fs } from 'fs';
import { join } from 'path';

async function main() {
  const input = { licenseNumber: '145661' };
  // validate input
  InputSchema.parse(input);

  const browser = await chromium.launch();
  const context = await browser.newContext();
  const page = await context.newPage();

  const home = new HomePage(page);
  await home.goto();

  // retry the search in case of flakiness
  try {
    await retry(() => home.search(input.licenseNumber), 3, 500);
  } catch (e: any) {
    console.warn('search failed or selector not present, skipping search step:', e?.message ?? e);
  }

  // example: save a PDF of the resulting page
  const downloads = join(process.cwd(), 'downloads');
  await fs.mkdir(downloads, { recursive: true });

  const pdfBuffer = await page.pdf({ format: 'A4', printBackground: true }).catch((e) => {
    console.warn('page.pdf() failed:', e?.message ?? e);
    return Buffer.from('');
  });

  if (pdfBuffer && pdfBuffer.length > 0) {
    await fs.writeFile(join(downloads, `license-${input.licenseNumber}.pdf`), pdfBuffer);
    console.log('PDF saved');
  } else {
    console.log('No PDF generated (environment may not support page.pdf).');
  }

  await browser.close();
}

main().catch((e) => {
  console.error(e);
  process.exit(1);
});
