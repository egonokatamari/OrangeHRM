from Scripts import log


class TestFinishDetails:
    def test_01_finish_details(self,details):
        dt = details
        dt.wait_loader()
        dt.finish_details("2035-01-01","2000-01-01")
        res = dt.get_finish_success()
        log.info(f"编辑成功：{res}")
        assert res == "Single"