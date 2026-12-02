from selenium.webdriver.common.by import By

from Page.Base_Page import BasePage


class PageLogin(BasePage):
    def __init__(self,driver):
        super().__init__(driver)
        self.username = By.CSS_SELECTOR,"[name='username']"
        self.password = By.CSS_SELECTOR,"[name='password']"
        self.login_btn = By.CSS_SELECTOR,".oxd-button.oxd-button--medium.oxd-button--main.orangehrm-login-button"
        self.success_res = By.CSS_SELECTOR,".oxd-glass-button.orangehrm-upgrade-button"
        self.empty_fail_res = By.CSS_SELECTOR,".oxd-text.oxd-text--span.oxd-input-field-error-message.oxd-input-group__message"
        self.match_fail_res = By.CSS_SELECTOR,".oxd-text.oxd-text--p.oxd-alert-content-text"

    def open_url(self):
        self.driver.get("https://opensource-demo.orangehrmlive.com/web/index.php/auth/login")

    def login(self,username,password):
        self.send_keys(self.username,username)
        self.send_keys(self.password,password)
        self.click(self.login_btn)

    def get_success_res(self):
        return self.find_element_await(self.success_res).text

    def get_empty_fail_res(self):
        ele = self.find_elements_await(self.empty_fail_res)
        return ele[0].text

    def get_match_fail_res(self):
        return self.find_element_await(self.match_fail_res).text