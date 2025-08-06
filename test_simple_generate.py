#!/usr/bin/env python3
# -*- coding: utf-8 -*-

import requests
import json
import time

# 后端API地址
BASE_URL = "http://localhost:8000"

def test_simple_content_generation():
    """简单测试内容生成功能"""
    
    print("=== 简单内容生成测试 ===")
    
    # 1. 用户注册/登录
    print("\n1. 用户注册...")
    register_data = {
        "username": "testuser",
        "email": "test@example.com",
        "password": "testpass123"
    }
    
    response = requests.post(f"{BASE_URL}/api/auth/register", json=register_data)
    if response.status_code == 200:
        print("✓ 注册成功")
    else:
        print("注册失败，可能用户已存在，尝试登录...")
    
    # 登录
    print("\n2. 用户登录...")
    login_data = {
        "username": "testuser",
        "password": "testpass123"
    }
    
    response = requests.post(f"{BASE_URL}/api/auth/login", json=login_data)
    if response.status_code == 200:
        result = response.json()
        token = result["access_token"]
        print("✓ 登录成功")
        print(f"Token: {token[:20]}...")
    else:
        print(f"✗ 登录失败: {response.text}")
        return
    
    # 设置请求头
    headers = {
        "Authorization": f"Bearer {token}",
        "Content-Type": "application/json"
    }
    
    # 3. 直接生成内容（使用默认的DeepSeek配置）
    print("\n3. 生成内容...")
    content_data = {
        "topic": "人工智能在软件开发中的应用",
        "platform": "微信公众号",
        "article_type": "技术分析",
        "word_count": 800,
        "keywords": "人工智能,软件开发,自动化",
        "target_audience": "软件开发者",
        "style": "专业"
    }
    
    response = requests.post(f"{BASE_URL}/api/generate/content", json=content_data, headers=headers)
    if response.status_code == 200:
        result = response.json()
        task_id = result["task_id"]
        print(f"✓ 内容生成任务创建成功，任务ID: {task_id}")
        
        # 4. 检查任务状态
        print("\n4. 检查任务状态...")
        max_attempts = 10
        for attempt in range(max_attempts):
            print(f"检查第 {attempt + 1} 次...")
            
            response = requests.get(f"{BASE_URL}/api/tasks/{task_id}", headers=headers)
            if response.status_code == 200:
                task_info = response.json()
                status = task_info["status"]
                print(f"任务状态: {status}")
                
                if status == "completed":
                    print("\n✓ 任务完成！")
                    
                    # 获取生成的内容
                    response = requests.get(f"{BASE_URL}/api/tasks/{task_id}/content", headers=headers)
                    if response.status_code == 200:
                        content_result = response.json()
                        print(f"生成内容数量: {len(content_result)}")
                        if content_result:
                            print("\n生成的内容:")
                            for i, content in enumerate(content_result[:1]):  # 只显示第一个
                                print(f"\n--- 内容 {i+1} ---")
                                print(f"标题: {content.get('title', 'N/A')}")
                                print(f"内容长度: {len(content.get('content', ''))} 字符")
                                print(f"内容预览: {content.get('content', '')[:200]}...")
                    break
                elif status == "failed":
                    print("\n✗ 任务失败")
                    break
                else:
                    print("任务进行中，等待5秒...")
                    time.sleep(5)
            else:
                print(f"✗ 获取任务状态失败: {response.text}")
                break
        else:
            print("\n⚠ 任务检查超时")
    else:
        print(f"✗ 内容生成请求失败: {response.text}")

if __name__ == "__main__":
    test_simple_content_generation()