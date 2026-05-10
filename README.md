# ParaBank 银行系统测试项目

## 项目简介
对ParaBank在线银行系统进行功能测试和接口自动化测试。

## 测试范围
- 登录/注册模块
- 转账模块

## 测试成果
- 编写了4个接口自动化用例（使用requests + unittest）
- 生成HTML测试报告

## 运行自动化脚本
1. pip install -r requirements.txt
2. pytest automation/test_parabank_unittest.py --html=reports/report.html

## 测试环境
- 操作系统：Windows 11
- 浏览器：Chrome
- 测试网站：https://parabank.parasoft.com/