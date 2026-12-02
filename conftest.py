import pytest
from selenium import webdriver

from Page.page_edit_detail import PageEditDetail
from Page.page_login import PageLogin
from Page.page_pim import PagePim


@pytest.fixture
def driver():
    driver = webdriver.Chrome()
    driver.maximize_window()
    yield driver
    driver.quit()

@pytest.fixture
def login(driver):
    lg = PageLogin(driver)
    lg.open_url()
    return lg

@pytest.fixture
def details(login):
    login.login("Admin","admin123")
    pim = PagePim(login.driver)
    pim.enter_pim()
    pim.add_employee("abc","","abc","07210")
    dt = PageEditDetail(pim.driver)
    yield dt
    pim.delete_employee("07210")

