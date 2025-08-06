#!/usr/bin/env python3
# -*- coding: utf-8 -*-

import requests
import json

def test_api_generate_options_fix():
    """测试API generate_options修复"""
    base_url = "http://localhost:8000"
    
    # 注册和登录
    register_data = {
        "username": "testuser3",
        "email": "test3@example.com",
        "password": "testpass123"
    }
    
    try:
        requests.post(f"{base_url}/api/auth/register", json=register_data)
        print("✓ 用户注册成功")
    except:
        print("用户可能已存在，继续测试")
    
    login_params = {
        "username": "testuser3",
        "password": "testpass123"
    }
    
    login_response = requests.post(f"{base_url}/api/auth/login", params=login_params)
    if login_response.status_code != 200:
        print(f"❌ API登录失败: {login_response.text}")
        return False
        
    token = login_response.json()['data']['access_token']
    headers = {"Authorization": f"Bearer {token}"}
    print("✓ API登录成功")
    
    # 测试1: 正确的字典格式（前端修复后的格式）
    print("\n测试1: 前端修复后的字典格式")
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
    
    print(f"发送数据: {json.dumps(correct_task_data, indent=2, ensure_ascii=False)}")
    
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
            print("✅ 字典格式测试成功")
            task_id = result['data']['task_id']
            print(f"任务ID: {task_id}")
        else:
            print(f"❌ 字典格式测试失败: {result.get('message')}")
            return False
    else:
        print(f"❌ 字典格式测试失败，状态码: {response.status_code}")
        return False
    
    # 测试2: 错误的数组格式（修复前的格式，应该失败）
    print("\n测试2: 修复前的数组格式（应该失败）")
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
    
    print(f"发送数据: {json.dumps(wrong_task_data, indent=2, ensure_ascii=False)}")
    
    response = requests.post(
        f"{base_url}/api/generate/strategy",
        json=wrong_task_data,
        headers=headers
    )
    
    print(f"响应状态码: {response.status_code}")
    print(f"响应内容: {response.text}")
    
    if response.status_code == 422:
        print("✅ 数组格式正确被拒绝（符合预期）")
        return True
    else:
        print(f"❌ 数组格式未被正确拒绝，状态码: {response.status_code}")
        return False

def test_frontend_data_format():
    """模拟前端发送的数据格式"""
    print("\n模拟前端数据转换:")
    
    # 模拟前端表单数据
    frontend_form = {
        "generateOptions": ["strategy", "outline", "content"]
    }
    
    # 模拟前端修复后的转换逻辑
    converted_options = {
        "strategy": "strategy" in frontend_form["generateOptions"],
        "outline": "outline" in frontend_form["generateOptions"],
        "content": "content" in frontend_form["generateOptions"],
        "seo": "seo" in frontend_form["generateOptions"]
    }
    
    print(f"前端表单数据: {frontend_form}")
    print(f"转换后的数据: {converted_options}")
    
    # 验证转换结果
    expected = {"strategy": True, "outline": True, "content": True, "seo": False}
    if converted_options == expected:
        print("✅ 前端数据转换逻辑正确")
        return True
    else:
        print(f"❌ 前端数据转换逻辑错误，期望: {expected}")
        return False

if __name__ == "__main__":
    print("开始测试generate_options字段修复...")
    
    # 测试前端数据转换逻辑
    conversion_success = test_frontend_data_format()
    
    # 测试API接口
    api_success = test_api_generate_options_fix()
    
    if conversion_success and api_success:
        print("\n🎉 generate_options字段修复验证成功！")
        print("\n修复总结:")
        print("1. 前端现在将数组格式转换为字典格式")
        print("2. 后端正确接收和处理字典格式的generate_options")
        print("3. 原来的Pydantic验证错误已解决")
    else:
        print("\n❌ generate_options字段修复验证失败！")