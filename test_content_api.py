#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""
测试 /api/generate/content 接口
"""

import requests
import json
import time

BASE_URL = "http://localhost:8000"

def test_content_generation():
    """测试内容生成接口"""
    print("=== 测试内容生成接口 ===")
    
    # 1. 注册用户
    print("\n1. 注册测试用户...")
    register_data = {
        "username": "contenttest",
        "email": "contenttest@example.com",
        "password": "testpass123"
    }
    
    response = requests.post(f"{BASE_URL}/api/auth/register", json=register_data)
    print(f"注册响应: {response.status_code}")
    if response.status_code != 200:
        print(f"注册失败: {response.text}")
    
    # 2. 登录获取token
    print("\n2. 登录获取token...")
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
    
    # 3. 测试内容生成接口
    print("\n3. 测试内容生成接口...")
    content_data = {
        "topic": "人工智能在教育领域的应用",
        "platform_key": "wechat",
        "article_type": "analysis",
        "word_count": 1500,
        "keywords": "人工智能,教育,在线学习",
        "target_audience": "教育工作者",
        "special_requirements": "需要包含实际案例",
        "generate_options": {
            "strategy": True,
            "outline": True,
            "content": True,
            "seo": True
        }
    }
    
    print(f"发送数据: {json.dumps(content_data, ensure_ascii=False, indent=2)}")
    
    response = requests.post(
        f"{BASE_URL}/api/generate/content",
        json=content_data,
        headers=headers
    )
    
    print(f"\n响应状态码: {response.status_code}")
    print(f"响应内容: {response.text}")
    
    if response.status_code == 200:
        result = response.json()
        if result.get("success"):
            print("\n✅ 内容生成接口测试成功！")
            task_id = result.get("data", {}).get("task_id")
            if task_id:
                print(f"任务ID: {task_id}")
        else:
            print(f"\n❌ 接口返回失败: {result.get('message')}")
    else:
        print(f"\n❌ 接口调用失败: {response.status_code}")
        try:
            error_detail = response.json()
            print(f"错误详情: {json.dumps(error_detail, ensure_ascii=False, indent=2)}")
        except:
            print(f"错误详情: {response.text}")

if __name__ == "__main__":
    test_content_generation()