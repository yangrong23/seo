#!/usr/bin/env python3
# -*- coding: utf-8 -*-

import requests
import json
import time

# 测试generate_options字段修复
def test_generate_options_fix():
    base_url = "http://localhost:8000"
    
    # 1. 先尝试注册用户（如果已存在会失败，但不影响测试）
    register_data = {
        "username": "testuser",
        "email": "test@example.com",
        "password": "testpass123"
    }
    
    try:
        register_response = requests.post(f"{base_url}/api/auth/register", json=register_data)
        if register_response.status_code == 200:
            print("✓ 用户注册成功")
        else:
            print("用户可能已存在，继续登录测试")
    except Exception as e:
        print(f"注册异常（可忽略）: {e}")
    
    # 2. 登录获取token
    login_params = {
        "username": "testuser",
        "password": "testpass123"
    }
    
    try:
        login_response = requests.post(f"{base_url}/api/auth/login", params=login_params)
        if login_response.status_code != 200:
            print(f"登录失败: {login_response.text}")
            return False
            
        login_result = login_response.json()
        if not login_result.get('success'):
            print(f"登录失败: {login_result.get('message')}")
            return False
            
        token = login_result['data']['access_token']
        headers = {"Authorization": f"Bearer {token}"}
        print("✓ 登录成功")
        
    except Exception as e:
        print(f"登录异常: {e}")
        return False
    
    # 2. 测试正确的字典格式
    correct_task_data = {
        "topic": "Python编程入门指南",
        "platform_key": "website", 
        "article_type": "expertise",
        "word_count": 1500,
        "keywords": "Python, 编程, 入门, 教程",
        "target_audience": "编程初学者",
        "special_requirements": "需要包含实际代码示例",
        "generate_options": {
            "strategy": True,
            "outline": True,
            "content": True,
            "seo": False
        }
    }
    
    print("\n测试正确的字典格式:")
    print(f"发送数据: {json.dumps(correct_task_data, indent=2, ensure_ascii=False)}")
    
    try:
        response = requests.post(
            f"{base_url}/api/generate/strategy",
            json=correct_task_data,
            headers=headers
        )
        
        print(f"响应状态码: {response.status_code}")
        print(f"响应内容: {response.text}")
        
        if response.status_code == 200:
            result = response.json()
            if result.get('success'):
                print("✓ 字典格式测试成功")
                task_id = result['data']['task_id']
                print(f"任务ID: {task_id}")
                return True
            else:
                print(f"✗ 字典格式测试失败: {result.get('message')}")
                return False
        else:
            print(f"✗ 字典格式测试失败，状态码: {response.status_code}")
            return False
            
    except Exception as e:
        print(f"字典格式测试异常: {e}")
        return False
    
    # 3. 测试错误的数组格式（应该失败）
    wrong_task_data = {
        "topic": "Python编程入门指南",
        "platform_key": "website", 
        "article_type": "expertise",
        "word_count": 1500,
        "keywords": "Python, 编程, 入门, 教程",
        "target_audience": "编程初学者",
        "special_requirements": "需要包含实际代码示例",
        "generate_options": ["strategy", "outline", "content"]  # 错误的数组格式
    }
    
    print("\n测试错误的数组格式（应该失败）:")
    print(f"发送数据: {json.dumps(wrong_task_data, indent=2, ensure_ascii=False)}")
    
    try:
        response = requests.post(
            f"{base_url}/api/generate/strategy",
            json=wrong_task_data,
            headers=headers
        )
        
        print(f"响应状态码: {response.status_code}")
        print(f"响应内容: {response.text}")
        
        if response.status_code == 422:
            print("✓ 数组格式正确被拒绝（符合预期）")
            return True
        else:
            print(f"✗ 数组格式未被正确拒绝，状态码: {response.status_code}")
            return False
            
    except Exception as e:
        print(f"数组格式测试异常: {e}")
        return False

if __name__ == "__main__":
    print("开始测试generate_options字段修复...")
    success = test_generate_options_fix()
    if success:
        print("\n🎉 generate_options字段修复测试通过！")
    else:
        print("\n❌ generate_options字段修复测试失败！")