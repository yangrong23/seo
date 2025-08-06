#!/usr/bin/env python3
# -*- coding: utf-8 -*-

import requests
import json
import time

# 后端API地址
BASE_URL = "http://localhost:8000"

def test_with_default_account():
    """使用默认账号测试内容生成"""
    
    print("=== 使用默认账号测试内容生成 ===")
    
    # 尝试多个默认账号
    accounts = [
        {"username": "admin", "password": "admin123"},
        {"username": "testuser", "password": "testpass123"},
        {"username": "testuser2", "password": "testpass123"}
    ]
    
    token = None
    headers = None
    
    # 1. 尝试登录默认账号
    print("\n1. 尝试登录默认账号...")
    for account in accounts:
        print(f"尝试账号: {account['username']}")
        
        response = requests.post(
            f"{BASE_URL}/api/auth/login",
            params=account
        )
        
        if response.status_code == 200:
            result = response.json()
            if result.get("success"):
                token = result["data"]["access_token"]
                headers = {
                    "Authorization": f"Bearer {token}",
                    "Content-Type": "application/json"
                }
                print(f"✓ 登录成功: {account['username']}")
                break
        else:
            print(f"✗ 登录失败: {account['username']}")
    
    if not token:
        print("\n❌ 所有默认账号登录失败，创建新账号...")
        # 创建新账号
        register_data = {
            "username": "quicktest",
            "email": "quicktest@example.com",
            "password": "test123"
        }
        
        response = requests.post(f"{BASE_URL}/api/auth/register", json=register_data)
        if response.status_code == 200:
            print("✓ 新账号注册成功")
            
            # 登录新账号
            response = requests.post(
                f"{BASE_URL}/api/auth/login",
                params={"username": "quicktest", "password": "test123"}
            )
            
            if response.status_code == 200:
                result = response.json()
                if result.get("success"):
                    token = result["data"]["access_token"]
                    headers = {
                        "Authorization": f"Bearer {token}",
                        "Content-Type": "application/json"
                    }
                    print("✓ 新账号登录成功")
        
        if not token:
            print("❌ 无法获取有效token，测试终止")
            return
    
    # 2. 直接生成内容（使用内置的DeepSeek配置）
    print("\n2. 开始生成内容...")
    content_data = {
        "topic": "Python编程基础教程",
        "platform_key": "zhihu",
        "article_type": "tutorial",
        "word_count": 1000,
        "keywords": "Python,编程,基础",
        "target_audience": "初学者",
        "special_requirements": "通俗易懂，包含代码示例"
    }
    
    response = requests.post(
        f"{BASE_URL}/api/generate/content",
        json=content_data,
        headers=headers
    )
    
    if response.status_code == 200:
        result = response.json()
        if result.get("success"):
            task_id = result["data"]["task_id"]
            print(f"✓ 内容生成任务创建成功，任务ID: {task_id}")
            
            # 3. 检查任务状态
            print("\n3. 检查任务状态...")
            for attempt in range(15):  # 最多检查15次
                print(f"检查第 {attempt + 1} 次...")
                
                response = requests.get(
                    f"{BASE_URL}/api/tasks/{task_id}/content",
                    headers=headers
                )
                
                if response.status_code == 200:
                    content_result = response.json()
                    if content_result.get("success"):
                        task_info = content_result["data"]["task"]
                        contents = content_result["data"]["contents"]
                        status = task_info["status"]
                        print(f"任务状态: {status}")
                        
                        if status == "completed":
                            print("\n🎉 任务完成！")
                            
                            if contents:
                                print(f"生成内容数量: {len(contents)}")
                                
                                if contents:
                                    print("\n📝 生成的内容:")
                                    for i, content in enumerate(contents[:1]):
                                        print(f"\n--- 内容 {i+1} ---")
                                        print(f"标题: {content.get('title', 'N/A')}")
                                        print(f"内容长度: {len(content.get('content', ''))} 字符")
                                        print(f"内容预览: {content.get('content', '')[:300]}...")
                                else:
                                    print("❌ 没有生成任何内容")
                            return
                        
                        elif status == "failed":
                            print("\n❌ 任务执行失败")
                            return
                        
                        else:
                            print("任务进行中，等待3秒...")
                            time.sleep(3)
                    else:
                        print(f"❌ 获取任务信息失败: {content_result.get('message')}")
                        return
                else:
                    print(f"❌ 请求失败: {response.status_code}")
                    return
            
            print("\n⏰ 任务检查超时")
        else:
            print(f"❌ 任务创建失败: {result.get('message')}")
    else:
        print(f"❌ 内容生成请求失败: {response.status_code}")
        print(f"错误信息: {response.text}")

if __name__ == "__main__":
    test_with_default_account()