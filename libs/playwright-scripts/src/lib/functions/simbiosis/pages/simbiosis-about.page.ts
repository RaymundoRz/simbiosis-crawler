import {
  Locators,
  PlaywrightPage,
  Selectors,
} from '../../../shared/playwright.page';

export class SimbiosisAboutPage
  extends PlaywrightPage
  implements Selectors, Locators
{
  public static override url = 'https://eservices.nysed.gov/professions/verification-search';

  static get selectors() {
    return {
      detailModal: '#licenseeDetailModal',
      modalBody: '#licenseeDetailModal .modal-body',
      tableLoading: '#licenseeDetailModal .fixed-table-loading',
    };
  }

  get locators() {
    return {
      detailModal: this.page.locator(SimbiosisAboutPage.selectors.detailModal),
      modalBody: this.page.locator(SimbiosisAboutPage.selectors.modalBody),
      tableLoading: this.page.locator(SimbiosisAboutPage.selectors.tableLoading),
    };
  }

  override async goto() {
    await this.page.waitForLoadState('networkidle');
  }

  async waitForContentLoaded() {
    await this.locators.modalBody.waitFor({ state: 'visible' });
    await this.locators.tableLoading.waitFor({ state: 'hidden' });
    await this.page.waitForLoadState('networkidle');
    await this.page.waitForTimeout(3000);
  }
}