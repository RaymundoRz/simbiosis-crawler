import { Page } from 'playwright';

export class HomePage {
  public static url = 'https://example.com';

  public static selectors = {
    searchInput: 'input[name="q"]',
    goButton: 'button[type="submit"]'
  };

  constructor(public page: Page) {}

  get locators() {
    return {
      searchInput: this.page.locator(HomePage.selectors.searchInput),
      goButton: this.page.locator(HomePage.selectors.goButton)
    };
  }

  async goto() {
    await this.page.goto(HomePage.url, { waitUntil: 'networkidle' });
  }

  async search(term: string) {
    await this.locators.searchInput.waitFor({ state: 'visible' });
    await this.locators.searchInput.fill(term);
    await this.locators.goButton.click();
    await this.page.waitForLoadState('networkidle');
  }
}
