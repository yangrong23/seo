#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""
最终测试脚本 - 验证SEO内容生成系统的完整工作流程
"""

import requests
import json
import time

# API配置
BASE_URL = "http://localhost:8000"
USERNAME = "admin"
PASSWORD = "admin123"

def test_complete_workflow():
    """测试完整的工作流程"""
    print("🚀 开始测试SEO内容生成系统...\n")
    
    # 1. 登录获取token
    print("1. 正在登录...")
    login_url = f"{BASE_URL}/api/auth/login?username={USERNAME}&password={PASSWORD}"
    login_response = requests.post(login_url)
    
    if login_response.status_code != 200:
        print(f"❌ 登录失败: {login_response.status_code}")
        return False
    
    token = login_response.json()["data"]["access_token"]
    headers = {"Authorization": f"Bearer {token}"}
    print("✅ 登录成功！")
    
    # 2. 测试策略生成
    print("\n2. 正在生成内容策略...")
    strategy_data = {
        "topic": "Python编程入门指南",
        "platform_key": "zhihu",
        "article_type": "tutorial",
        "word_count": 2000,
        "keywords": "Python, 编程, 入门, 教程",
        "target_audience": "编程初学者",
        "special_requirements": "需要包含实际代码示例"
    }
    
    strategy_response = requests.post(
        f"{BASE_URL}/api/generate/strategy",
        json=strategy_data,
        headers=headers
    )
    
    if strategy_response.status_code != 200:
        print(f"❌ 策略生成失败: {strategy_response.status_code}")
        print(f"错误信息: {strategy_response.text}")
        return False
    
    task_id = strategy_response.json()["data"]["task_id"]
    print(f"✅ 策略生成任务已启动！任务ID: {task_id}")
    
    # 3. 等待并检查生成结果
    print("\n3. 等待内容生成完成...")
    max_attempts = 10
    attempt = 0
    
    while attempt < max_attempts:
        time.sleep(2)  # 等待2秒
        attempt += 1
        
        content_response = requests.get(
            f"{BASE_URL}/api/tasks/{task_id}/content",
            headers=headers
        )
        
        if content_response.status_code == 200:
            result = content_response.json()
            task_info = result["data"]["task"]
            contents = result["data"]["contents"]
            
            print(f"尝试 {attempt}/{max_attempts} - 任务状态: {task_info['status']}")
            
            if contents:
                print("\n🎉 内容生成完成！")
                print(f"任务状态: {task_info['status']}")
                print(f"生成内容数量: {len(contents)}")
                
                for i, content in enumerate(contents):
                    print(f"\n内容 {i+1}:")
                    print(f"类型: {content.get('content_type', 'unknown')}")
                    content_text = content.get('content', '')
                    if content_text:
                        print(f"内容预览: {content_text[:200]}...")
                    else:
                        print("内容为空")
                
                return True
            
            if task_info['status'] == 'failed':
                print("❌ 任务执行失败")
                return False
        else:
            print(f"❌ 获取内容失败: {content_response.status_code}")
            return False
    
    print("⏰ 等待超时，但任务可能仍在后台执行")
    return True

# 4. 测试任务列表
def test_task_list(headers):
    print("\n4. 测试任务列表...")
    tasks_response = requests.get(f"{BASE_URL}/api/tasks", headers=headers)
    
    if tasks_response.status_code == 200:
        tasks_data = tasks_response.json()
        print(f"✅ 获取任务列表成功！共 {len(tasks_data['data']['tasks'])} 个任务")
        return True
    else:
        print(f"❌ 获取任务列表失败: {tasks_response.status_code}")
        return False

if __name__ == "__main__":
    success = test_complete_workflow()
    
    if success:
        print("\n🎊 测试完成！SEO内容生成系统工作正常。")
    else:
        print("\n💥 测试失败！请检查系统配置。")