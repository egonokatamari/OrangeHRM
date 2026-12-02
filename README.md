# OrangeHRM Web UI 自动化测试项目

## 1. 项目介绍

本项目基于 OrangeHRM Web 管理系统，使用 Python + Selenium + pytest 实现 Web UI 自动化测试。

通过模拟用户操作，练习常见 Web 管理系统的自动化测试流程，包括用户登录、员工新增、员工信息编辑等功能。

项目采用 Page Object Model（POM）设计模式，将页面元素定位、页面操作和测试用例进行分层管理，提高代码的可维护性和复用性。

## 2. 技术栈

| 技术 | 用途 |
|---|---|
| Python | 自动化测试开发语言 |
| Selenium | Web UI 自动化操作 |
| pytest | 测试用例管理与执行 |
| PyCharm | 开发工具 |
| Git | 版本管理 |
| JSON | 测试数据管理 |
| Logging | 日志记录 |

## 3. 项目结构

```text
OrangeHRM/
├── data/                  # 测试数据
│   └── *.json
├── Page/                  # 页面对象层
│   ├── Base_Page.py       # 页面基础操作
│   ├── page_login.py      # 登录页面
│   ├── page_pim.py        # 员工管理页面
│   └── page_edit_detail.py# 员工信息编辑页面
├── Scripts/               # 测试用例
│   ├── test_01_login.py
│   ├── test_02_add_employee.py
│   └── test_03_finish_details.py
├── img/                   # 项目截图
├── log/                   # 运行日志
├── config.py              # 项目配置
├── conftest.py            # pytest Fixtures
├── tools.py               # 工具函数
├── requirements.txt       # 项目依赖
├── .gitignore
└── README.md
```

## 4. 已实现功能

- 登录功能测试
  - 正常登录
  - 异常登录
  - 参数化测试

- 员工管理功能测试
  - 新增员工
  - 员工信息编辑
  - 员工信息删除

- 自动化测试基础功能
  - Page Object Model 页面封装
  - pytest Fixture 前置条件与后置清理
  - JSON 参数化测试数据
  - Selenium 显式等待
  - 日志记录
  - 测试断言

## 5. 设计思路

### Page Object Model

将页面操作封装在 Page 类中，测试脚本通过调用页面方法完成业务流程。

### pytest Fixture

使用 Fixture 管理测试环境和测试数据。

例如，员工信息编辑测试中：

1. 打开浏览器并访问系统。
2. 登录系统。
3. 创建测试员工。
4. 执行员工信息编辑测试。
5. 测试结束后删除本次创建的测试员工。
6. 关闭浏览器。

通过 `yield` 实现测试结束后的资源清理，减少测试数据残留。

### 显式等待

使用 `WebDriverWait` 和 Selenium Expected Conditions 等待页面元素满足指定条件，减少因页面加载和元素状态变化导致的执行失败。

## 6. 环境配置

建议使用 Python 3.13。

安装项目依赖：

```bash
pip install -r requirements.txt
```

根据本地环境配置 Chrome 浏览器及对应的 ChromeDriver。

## 7. 运行项目

运行全部测试用例：

```bash
pytest Scripts/ -v
```

运行指定测试文件：

```bash
pytest Scripts/test_03_finish_details.py -v
```

## 8. 项目总结

通过本项目练习了 Selenium Web UI 自动化测试的基本流程，进一步熟悉了 pytest 测试框架、Page Object Model 设计模式、Fixture、参数化测试、显式等待及测试数据管理。

后续将继续完善测试用例设计、异常处理及自动化测试框架。