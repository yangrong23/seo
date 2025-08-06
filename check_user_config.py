#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""
检查用户API配置
"""

import requests
import json

BASE_URL = "http://localhost:8000"

def check_user_config():
    """检查用户API配置"""
    print("=== 检查用户API配置 ===")
    
    try:
        # 1. 登录获取token
        print("\n1. 登录获取token...")
        login_response = requests.post(
            f"{BASE_URL}/api/auth/login",
            params={"username": "contenttest", "password": "testpass123"}
        )
        
        if login_response.status_code != 200:
            print(f"登录失败: {login_response.text}")
            return
        
        login_data = login_response.json()
        if not login_data.get("success"):
            print(f"登录失败: {login_data}")
            return
        
        token = login_data["data"]["access_token"]
        headers = {"Authorization": f"Bearer {token}"}
        print("登录成功！")
        
        # 2. 获取用户信息
        print("\n2. 获取用户信息...")
        user_response = requests.get(
            f"{BASE_URL}/api/user/profile",
            headers=headers
        )
        
        if user_response.status_code == 200:
            user_data = user_response.json()
            if user_data.get("success"):
                user_info = user_data.get("data", {})
                print(f"用户ID: {user_info.get('id')}")
                print(f"用户名: {user_info.get('username')}")
                print(f"API提供商: {user_info.get('api_provider')}")
                print(f"API模型: {user_info.get('api_model')}")
                print(f"API基础URL: {user_info.get('api_base_url')}")
                
                # 检查API密钥是否存在（不显示完整密钥）
                api_key = user_info.get('api_key')
                if api_key:
                    print(f"API密钥: {'*' * (len(api_key) - 8) + api_key[-8:] if len(api_key) > 8 else '*' * len(api_key)}")
                else:
                    print("❌ API密钥: 未配置")
                    
                # 3. 测试API连接
                print("\n3. 测试API连接...")
                test_response = requests.post(
                    f"{BASE_URL}/api/user/test-api",
                    headers=headers
                )
                
                if test_response.status_code == 200:
                    test_data = test_response.json()
                    if test_data.get("success"):
                        print("✅ API连接测试成功")
                        print(f"测试结果: {test_data.get('data', {})}")
                    else:
                        print(f"❌ API连接测试失败: {test_data.get('message')}")
                else:
                    print(f"❌ API连接测试失败: {test_response.status_code}")
                    print(f"响应: {test_response.text}")
            else:
                print(f"获取用户信息失败: {user_data.get('message')}")
        else:
            print(f"获取用户信息失败: {user_response.status_code}")
            print(f"响应: {user_response.text}")
            
    except Exception as e:
        print(f"❌ 错误: {e}")

if __name__ == "__main__":
    check_user_config()