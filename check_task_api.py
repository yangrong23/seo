#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""
通过API检查任务状态
"""

import requests
import json

BASE_URL = "http://localhost:8000"

def check_task_via_api():
    """通过API检查任务状态"""
    print("=== 通过API检查任务状态 ===")
    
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
        
        # 2. 获取任务列表
        print("\n2. 获取任务列表...")
        tasks_response = requests.get(
            f"{BASE_URL}/api/tasks",
            headers=headers
        )
        
        if tasks_response.status_code == 200:
            tasks_data = tasks_response.json()
            if tasks_data.get("success"):
                tasks = tasks_data.get("data", [])
                print(f"找到 {len(tasks)} 个任务:")
                
                for task in tasks:
                    print(f"\n--- 任务 {task.get('id')} ---")
                    print(f"主题: {task.get('topic')}")
                    print(f"平台: {task.get('platform_key')}")
                    print(f"状态: {task.get('status')}")
                    print(f"创建时间: {task.get('created_at')}")
                    
                    # 如果是任务24，获取详细内容
                    if task.get('id') == 24:
                        print("\n🎯 找到任务24！获取详细内容...")
                        content_response = requests.get(
                            f"{BASE_URL}/api/tasks/24/content",
                            headers=headers
                        )
                        
                        if content_response.status_code == 200:
                            content_data = content_response.json()
                            if content_data.get("success"):
                                contents = content_data.get("data", [])
                                print(f"任务24有 {len(contents)} 个生成内容:")
                                
                                for i, content in enumerate(contents, 1):
                                    print(f"\n  内容 {i}:")
                                    if isinstance(content, dict):
                                        print(f"  类型: {content.get('content_type')}")
                                        print(f"  标题: {content.get('title')}")
                                        print(f"  内容长度: {len(content.get('content', '')) if content.get('content') else 0} 字符")
                                        
                                        if content.get('content'):
                                            preview = content['content'][:200]
                                            print(f"  内容预览: {preview}...")
                                    else:
                                        print(f"  原始内容: {content}")
                                        print(f"  内容类型: {type(content)}")
                                        print(f"  内容长度: {len(str(content))} 字符")
                                        if len(str(content)) > 200:
                                            print(f"  内容预览: {str(content)[:200]}...")
                                        else:
                                            print(f"  完整内容: {content}")
                            else:
                                print(f"获取内容失败: {content_data.get('message')}")
                        else:
                            print(f"获取内容失败: {content_response.status_code}")
            else:
                print(f"获取任务列表失败: {tasks_data.get('message')}")
        else:
            print(f"获取任务列表失败: {tasks_response.status_code}")
            print(f"响应: {tasks_response.text}")
            
    except Exception as e:
        print(f"❌ 错误: {e}")

if __name__ == "__main__":
    check_task_via_api()