import {
  Locators,
  PlaywrightPage,
  Selectors,
} from '../../../shared/playwright.page';
import { SimbiosisAboutPage } from './simbiosis-about.page';

export class SimbiosisHomePage
  extends PlaywrightPage
  implements Selectors, Locators
{
  public static override url = 'https://eservices.nysed.gov/professions/verification-search';

  static get selectors() {
    return {
      searchTypeDropdown: '#vs12-combobox',
      searchTypeListbox: '#vs12-listbox',
      licenseNumberOption: 'li[role="option"]:has-text("License Number")',
      professionDropdown: '#vs19-combobox',
      professionListbox: '#vs19-listbox',
      physicianOption: '#vs19-option-94',
      searchInput: '#searchInput',
      goButton: '#goButton',
      searchTable: '#searchTable',
      tableLoading: '.fixed-table-loading',
      detailsLink: 'a.information',
      detailModal: '#licenseeDetailModal',
    };
  }

  get locators() {
    return {
      searchTypeDropdown: this.page.locator(SimbiosisHomePage.selectors.searchTypeDropdown),
      searchTypeListbox: this.page.locator(SimbiosisHomePage.selectors.searchTypeListbox),
      licenseNumberOption: this.page.locator(SimbiosisHomePage.selectors.licenseNumberOption),
      professionDropdown: this.page.locator(SimbiosisHomePage.selectors.professionDropdown),
      professionListbox: this.page.locator(SimbiosisHomePage.selectors.professionListbox),
      physicianOption: this.page.locator(SimbiosisHomePage.selectors.physicianOption),
      searchInput: this.page.locator(SimbiosisHomePage.selectors.searchInput),
      goButton: this.page.locator(SimbiosisHomePage.selectors.goButton),
      searchTable: this.page.locator(SimbiosisHomePage.selectors.searchTable),
      tableLoading: this.page.locator(SimbiosisHomePage.selectors.tableLoading),
      detailsLink: this.page.locator(SimbiosisHomePage.selectors.detailsLink),
      detailModal: this.page.locator(SimbiosisHomePage.selectors.detailModal),
    };
  }

  override async goto() {
    await this.page.goto(SimbiosisHomePage.url, {
      waitUntil: 'networkidle'
    });
  }

  async searchLicense(licenseNumber: string) {
    await this.locators.searchTypeDropdown.waitFor({ state: 'visible' });
    await this.locators.searchTypeDropdown.click();

    await this.locators.searchTypeListbox.waitFor({ state: 'visible' });
    await this.locators.licenseNumberOption.click();

    await this.locators.professionDropdown.waitFor({ state: 'visible' });
    await this.locators.professionDropdown.click();

    await this.locators.professionListbox.waitFor({ state: 'visible' });
    await this.locators.physicianOption.click();

    await this.locators.searchInput.waitFor({ state: 'visible' });
    await this.locators.searchInput.fill(licenseNumber);

    await this.locators.goButton.click();

    await this.page.waitForLoadState('networkidle');
  }

  async navToAboutUs() {
    await this.locators.searchTable.waitFor({ state: 'visible' });
    await this.locators.tableLoading.waitFor({ state: 'hidden' });
    await this.locators.detailsLink.waitFor({ state: 'visible' });
    await this.locators.detailsLink.click();
    await this.locators.detailModal.waitFor({ state: 'visible' });
    return new SimbiosisAboutPage(this.page);
  }
}