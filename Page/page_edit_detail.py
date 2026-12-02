from selenium.webdriver.common.by import By
from selenium.webdriver.support.wait import WebDriverWait
from selenium.webdriver.support import expected_conditions as EC
from Page.Base_Page import BasePage


class PageEditDetail(BasePage):
    def __init__(self,driver):
        super().__init__(driver)
        self.expirydate = By.XPATH,("//label[text()='License Expiry Date']/../following-sibling::div//input")
        self.birthdate = By.XPATH,("//label[text()='Date of Birth']/../following-sibling::div//input")
        self.nationality = By.XPATH,("//label[text()='Nationality']/../following-sibling::div")
        self.Chinese_selection = By.XPATH,("//*[text()='Chinese']")
        self.marital_status = By.XPATH,("//label[text()='Marital Status']/../following-sibling::div")
        self.Single_selection = By.XPATH,("//*[text()='Single']")
        self.gender_male = By.XPATH,("//label[normalize-space()='Male']")
        self.gender_female = By.XPATH,("//label[normalize-space()='Female']")
        self.personal_details_save_btn = By.XPATH,("//*[text()=' * Required']/../button")

    def finish_details(self,ed,bd):
        self.send_keys(self.expirydate,ed)
        self.send_keys(self.birthdate,bd)
        self.wait_loader()
        self.click(self.nationality)
        self.click(self.Chinese_selection)
        self.wait_loader()
        self.click(self.marital_status)
        self.click(self.Single_selection)
        self.click(self.gender_male)
        self.click(self.personal_details_save_btn)

    def get_finish_success(self):
        return self.find_element_await(self.Single_selection).text

    def wait_loader(self,timeout=10):
        WebDriverWait(self.driver,timeout).until(
            EC.invisibility_of_element_located((By.CLASS_NAME,"oxd-form-loader"))
        )