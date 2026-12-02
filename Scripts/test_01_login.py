import pytest

from Scripts import log
from tools import read_json


class TestLogin:
    @pytest.mark.parametrize("username,password,expect",read_json("login_success.json"))
    def est_01_login_success(self,login,username,password,expect):
        # 调用方法
        lg = login
        lg.login(username,password)
        # 打印日志
        res = lg.get_success_res()
        log.info(f"登录成功{res}")
        # 断言
        assert expect == res
        # 截图
        lg.get_shot("login_success")

    @pytest.mark.parametrize("username,password,expect",read_json("login_match_fail.json"))
    def est_02_login_match_fail(self,login,username,password,expect):
        lg = login
        lg.login(username,password)
        res = lg.get_match_fail_res()
        log.info(f"账号密码不匹配：{res}")
        assert expect == res

    @pytest.mark.parametrize("username,password,expect",read_json("login_empty_fail.json"))
    def test_03_login_empty_fail(self,login,username,password,expect):
        lg = login
        lg.login(username,password)
        res = lg.get_empty_fail_res()
        res = lg.get_empty_fail_res()
        log.info(f"账号密码不能为空：{res}")
        assert expect == res