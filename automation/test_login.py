import requests
#登录URL
login_url = "https://parabank.parasoft.com/parabank/login.htm"

#登录参数
login_data = {
    "username" : "john",
    "password" : "demo"
}

#使用session保持登录状态
session = requests.Session()
response = session.post(login_url,data = login_data)

#验证登录是否成功
print("-----登录测试------")
print("状态码：",response.status_code)
#print("响应内容：",response.text)
print("响应内容长度：",len(response.text))

#检查是否包含登录成功的标志（如“Accounts Overview”）
if "Accounts Overview" in response.text:
    print("登录成功")
else:
    print("登录失败")

