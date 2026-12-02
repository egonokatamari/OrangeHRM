import time

import pytest

from Page.page_pim import PagePim
from Scripts import log
from tools import read_json


class TestAddEmployee:
    @pytest.mark.parametrize("ft_name,md_name,lt_name,id",read_json("add_emp_success.json"))
    def est_01_add_employee_success(self,login,ft_name,md_name,lt_name,id):
        lg = login
        lg.login("Admin","admin123")
        pim = PagePim(lg.driver)
        try:
            pim.enter_pim()
            pim.add_employee(ft_name,md_name,lt_name,id)
            res = pim.get_add_success_res(lt_name)
            log.info(f"员工创建成功：{res}")
            assert lt_name in res
        finally:
            pim.delete_employee(id)

    @pytest.mark.parametrize("ft_name,md_name,lt_name,id,expect",read_json("add_emp_fail.json"))
    def test_02_add_employee_fail(self,login,ft_name,md_name,lt_name,id,expect):
        lg = login
        lg.login("Admin", "admin123")
        pim = PagePim(lg.driver)
        pim.enter_pim()
        pim.add_employee_fail(ft_name, md_name, lt_name, id)
        res = pim.get_add_fail_res()
        log.info(f"添加失败：{res}")
        assert res in expect