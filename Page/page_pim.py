import time

from selenium.webdriver import Keys
from selenium.webdriver.common.by import By
from selenium.webdriver.support.expected_conditions import element_to_be_clickable
from selenium.webdriver.support.wait import WebDriverWait
from selenium.webdriver.support import expected_conditions as EC
from Page.Base_Page import BasePage


class PagePim(BasePage):
    def __init__(self, driver):
        super().__init__(driver)
        self.side_menu_btn = By.CSS_SELECTOR, ".oxd-text.oxd-text--span.oxd-main-menu-item--name"
        self.up_menu_btn = By.CSS_SELECTOR, ".oxd-topbar-body-nav-tab-item"
        self.ft_name = By.CSS_SELECTOR, "[name='firstName']"
        self.md_name = By.CSS_SELECTOR, "[name='middleName']"
        self.lt_name = By.CSS_SELECTOR, "[name='lastName']"
        self.input_pos = By.CSS_SELECTOR, ".oxd-input.oxd-input--active"
        self.save_btn = By.CSS_SELECTOR, ".oxd-button.oxd-button--medium.oxd-button--secondary.orangehrm-left-space"
        # self.add_success_res = By.CSS_SELECTOR, ".oxd-text.oxd-text--h6.--strong"
        self.add_success_res = By.CSS_SELECTOR, ".orangehrm-edit-employee-name h6"
        self.add_fail_res = By.CSS_SELECTOR, ".oxd-text.oxd-text--span.oxd-input-field-error-message.oxd-input-group__message"

        self.search_btn = By.CSS_SELECTOR, ".oxd-button.oxd-button--medium.oxd-button--secondary.orangehrm-left-space"
        self.edit_btns = By.CSS_SELECTOR, ".oxd-icon-button.oxd-table-cell-action-space"
        self.delete_conform = By.CSS_SELECTOR, ".oxd-button.oxd-button--medium.oxd-button--label-danger.orangehrm-button-margin"

    def enter_pim(self):
        pim_btn = self.find_elements_await(self.side_menu_btn)
        pim_btn[1].click()

    def add_employee(self, ft_name, md_name, lt_name, id):

        add_emp_btn = self.find_elements_await(self.up_menu_btn)
        add_emp_btn[2].click()
        self.send_keys(self.ft_name, ft_name)
        self.send_keys(self.md_name, md_name)
        self.send_keys(self.lt_name, lt_name)
        id_pos = self.find_elements_await(self.input_pos)
        print("匹配到的元素数量：", len(id_pos))
        id_pos[3].click()
        id_pos[3].send_keys(Keys.CONTROL, "a")
        id_pos[3].send_keys(id)
        self.click(self.save_btn)
    #
    # def get_add_success_res(self):
    #     ele = self.find_element_await(self.add_success_res)
    #     return ele.text

    def delete_employee(self, id):
        lis = self.find_elements_await(self.up_menu_btn)
        lis[1].click()
        input_pos = self.find_elements_await(self.input_pos)
        print(input_pos)
        input_pos[1].send_keys(id)
        time.sleep(1)
        self.click(self.search_btn)
        edit_btn = self.find_elements_await(self.edit_btns)
        edit_btn[1].click()
        WebDriverWait(self.driver,timeout=10).until(
            EC.element_to_be_clickable(self.delete_conform)
        ).click()
        WebDriverWait(self.driver, 10).until(
            EC.invisibility_of_element_located(self.delete_conform)
        )



    def get_add_success_res(self,name):
        WebDriverWait(self.driver, 10).until(
            EC.text_to_be_present_in_element(self.add_success_res,name)
        )

        return self.driver.find_element(*self.add_success_res).text

    def add_employee_fail(self, ft_name, md_name, lt_name, id):

        add_emp_btn = self.find_elements_await(self.up_menu_btn)
        add_emp_btn[2].click()
        self.send_keys(self.ft_name, ft_name)
        self.send_keys(self.md_name, md_name)
        self.send_keys(self.lt_name, lt_name)
        id_pos = self.find_elements_await(self.input_pos)
        id_pos[3].click()
        id_pos[3].send_keys(Keys.CONTROL, "a")
        id_pos[3].send_keys(id)
        self.click(self.save_btn)

    def get_add_fail_res(self):
        return self.find_elements_await(self.add_fail_res)[0].text