import requests

session = requests.Session()

#先登录
login_url = "https://parabank.parasoft.com/parabank/login.htm"
login_data = {
    "username" : "john",
    "password" : "demo"
}
session.post(login_url,data=login_data)

#转账请求
transfer_url = "https://parabank.parasoft.com/parabank/services_proxy/bank/transfer"
transfer_data = {
    "amount" : "100",
    "fromAccountId" : "13344",
    "toAccountId": "13455"
}
transfer_response = session.post(transfer_url,data=transfer_data)

if "Transfer Complete" in transfer_response.text or "Successfully transferred" in transfer_response.text:
    print("转账成功")
else:
    print("转账失败")
    print(transfer_response.text[:500])



