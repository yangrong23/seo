#!/usr/bin/env python3
import requests
import json

# 测试登录
login_url = "http://localhost:8000/api/auth/login?username=admin&password=admin123"

print("正在测试登录...")
response = requests.post(login_url)
print(f"登录响应状态码: {response.status_code}")
print(f"登录响应内容: {response.text}")

if response.status_code == 200:
    login_result = response.json()
    if login_result.get('success'):
        token = login_result['data']['access_token']
        print(f"登录成功，获取到token: {token[:20]}...")
        
        # 测试API连接
        test_url = "http://localhost:8000/api/user/test-api"
        headers = {
            "Authorization": f"Bearer {token}"
        }
        
        print("\n正在测试API连接...")
        test_response = requests.post(test_url, headers=headers)
        print(f"API测试响应状态码: {test_response.status_code}")
        print(f"API测试响应内容: {test_response.text}")
    else:
        print(f"登录失败: {login_result.get('message')}")
else:
    print("登录请求失败")