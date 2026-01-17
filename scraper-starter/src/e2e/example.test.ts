import { chromium } from 'playwright';
import { HomePage } from '../pom/home.page';

async function run() {
  const browser = await chromium.launch();
  const context = await browser.newContext();
  const page = await context.newPage();

  const home = new HomePage(page);
  await home.goto();
  // example.com has title 'Example Domain'
  const title = await page.title();
  console.log('Title:', title);
  if (!title.toLowerCase().includes('example domain')) {
    throw new Error('Unexpected title');
  }

  await browser.close();
}

run().then(()=> console.log('E2E test passed')).catch((e)=>{console.error(e); process.exit(1);});
