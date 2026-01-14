import { Page } from 'playwright';
import { Functions } from '@crawlers/zod-schema';
import { SimbiosisHomePage } from './pages/simbiosis-home.page';
import { writeFileSync, mkdirSync, existsSync } from 'node:fs';
import { join } from 'node:path';

export class SimbiosisScript {
  constructor(
    private readonly page: Page,
    private readonly config: Functions.Simbiosis.SimbiosisInputSchemaDto
  ) {}

  async run(): Promise<Functions.Simbiosis.SimbiosisOutputSchemaDto> {
    const homePage = new SimbiosisHomePage(this.page);
    await homePage.goto();

    const licenseNumber = '145661'; 
    await homePage.searchLicense(licenseNumber);

    const aboutPage = await homePage.navToAboutUs();
    await aboutPage.waitForContentLoaded();

    const downloadsDir = './downloads';
    if (!existsSync(downloadsDir)) {
      mkdirSync(downloadsDir, { recursive: true });
    }

    const pdfPath = join(downloadsDir, `license-${licenseNumber}.pdf`);
    
    const pdfBuffer = await this.page.pdf({
      format: 'A4',
      printBackground: true
    });

    writeFileSync(pdfPath, new Uint8Array(pdfBuffer));

    return {
      success: true,
    };
  }
}