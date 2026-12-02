import json
import logging
import os
from logging import handlers

from config import PATH


class GetLog:
    __log = None
    @classmethod
    def get_log(cls):
        if cls.__log is None:
            # 获取日志器
            cls.__log = logging.getLogger()
            cls.__log.setLevel(logging.INFO)
            # 获取处理器
            filename = os.path.join(PATH,'log','web.log')
            os.makedirs(os.path.dirname(filename), exist_ok=True)
            tf = logging.handlers.TimedRotatingFileHandler(filename=filename,
                                                           when='midnight',
                                                           interval=1,
                                                           backupCount=3,
                                                           encoding='utf-8')
            # 获取格式器
            fmt = "%(asctime)s %(levelname)s [%(filename)s(%(funcName)s:%(lineno)d)] - %(message)s"
            fm = logging.Formatter(fmt)
            tf.setFormatter(fm)
            cls.__log.addHandler(tf)

        return cls.__log

def read_json(filename):
    data = []
    file_path = os.path.join(PATH,'data',filename)
    with open(file_path,mode='r',encoding='utf-8') as f:
        temp = json.load(f)
        for item in temp:
            a = tuple(item.values())
            data.append(a)
    return data