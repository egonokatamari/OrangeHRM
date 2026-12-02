import os

from selenium.common import TimeoutException
from selenium.webdriver.support.wait import WebDriverWait
from selenium.webdriver.support import expected_conditions as EC

from config import PATH
from tools import GetLog


class BasePage:
    def __init__(self,driver):
        self.driver = driver

    def find_element_await(self,locator,timeout=10):
        try:
            return WebDriverWait(self.driver,timeout).until(
                EC.visibility_of_element_located(locator)
            )
        except TimeoutException as e:
            GetLog.get_log().error(f"查找元素超时：{e}")
            raise

    def find_elements_await(self,locator,timeout=10):
        try:
            return WebDriverWait(self.driver,timeout).until(
                EC.visibility_of_all_elements_located(locator)
            )
        except TimeoutException as e:
            GetLog.get_log().error(f"查找元素超时：{e}")
            raise


    def click(self,locator):
        self.find_element_await(locator).click()

    def send_keys(self,locator,text):
        self.find_element_await(locator).send_keys(text)

    def get_shot(self,filename):
        file_path = os.path.join(PATH,'img',filename+'.jpg')
        os.makedirs(os.path.dirname(file_path),exist_ok=True)
        self.driver.get_screenshot_as_file(file_path)


