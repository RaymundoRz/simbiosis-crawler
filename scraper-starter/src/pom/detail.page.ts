import { Page } from 'playwright';

export class DetailPage {
  constructor(public page: Page) {}

  async waitForContent() {
    // Placeholder: implement waits for the real detail page/modal
    await this.page.waitForLoadState('networkidle');
  }
}
