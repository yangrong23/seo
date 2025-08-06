#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""
测试内容生成功能 - 使用真实API密钥
"""

import requests
import json
import time

# 配置
BASE_URL = "http://localhost:8000"
headers = {"Content-Type": "application/json"}

def test_content_generation():
    print("=== 测试内容生成功能（需要真实API密钥）===")
    print()
    
    # 1. 用户登录
    print("1. 用户登录...")
    login_data = {
        "username": "testuser2",
        "password": "testpass123"
    }
    
    response = requests.post(f"{BASE_URL}/api/auth/login", 
                           params=login_data, headers=headers)
    
    if response.status_code == 200:
        result = response.json()
        if result.get('success'):
            token = result['data']['access_token']
            auth_headers = {
                "Content-Type": "application/json",
                "Authorization": f"Bearer {token}"
            }
            print("✅ 登录成功！")
        else:
            print(f"❌ 登录失败: {result.get('message')}")
            return
    else:
        print(f"❌ 登录请求失败: {response.status_code}")
        return
    
    # 2. 使用提供的API密钥
    print("\n2. API密钥配置...")
    api_key = "sk-6000e46ca9bb4ba4b1e9994db3db3c86"
    print("✅ 使用提供的API密钥")
    
    # 3. 更新API配置
    api_config = {
        "api_key": api_key,
        "api_provider": "deepseek",
        "api_model": "deepseek-chat",
        "api_base_url": "https://api.deepseek.com"
    }
    
    response = requests.put(f"{BASE_URL}/api/user/profile", 
                          json=api_config, headers=auth_headers)
    
    if response.status_code == 200:
        print("✅ API配置更新成功")
    else:
        print(f"❌ API配置更新失败: {response.status_code}")
        return
    
    # 4. 测试API连接
    print("\n3. 测试API连接...")
    response = requests.post(f"{BASE_URL}/api/user/test-api", 
                           headers=auth_headers)
    
    if response.status_code == 200:
        result = response.json()
        if result.get('success'):
            print("✅ API连接测试成功")
        else:
            print(f"❌ API连接测试失败: {result.get('message')}")
            return
    else:
        print(f"❌ API连接测试请求失败: {response.status_code}")
        return
    
    # 5. 发送内容生成请求
    print("\n4. 发送内容生成请求...")
    task_data = {
        "topic": "人工智能在教育领域的创新应用",
        "platform_key": "wechat",
        "article_type": "深度分析",
        "word_count": 800,
        "keywords": "人工智能,教育,个性化学习,智能辅导",
        "target_audience": "教育工作者和技术爱好者",
        "special_requirements": "需要包含实际案例",
        "generate_options": {
            "include_seo": True,
            "tone": "professional"
        }
    }
    
    print(f"请求数据: {json.dumps(task_data, ensure_ascii=False, indent=2)}")
    print()
    
    start_time = time.time()
    response = requests.post(f"{BASE_URL}/api/generate/content", 
                           json=task_data, headers=auth_headers)
    end_time = time.time()
    
    print(f"⏱️ 请求耗时: {end_time - start_time:.2f} 秒")
    print(f"📊 响应状态码: {response.status_code}")
    print(f"📄 响应内容: {response.text}")
    
    if response.status_code == 200:
        result = response.json()
        if result.get('success'):
            task_id = result['data']['task_id']
            print(f"✅ 内容生成任务创建成功，任务ID: {task_id}")
            
            # 6. 循环检查任务状态
            print("\n5. 检查任务执行状态...")
            max_checks = 30  # 最多检查30次
            check_interval = 2  # 每2秒检查一次
            
            for i in range(max_checks):
                print(f"\n📋 第{i+1}次检查")
                
                # 获取任务内容
                response = requests.get(f"{BASE_URL}/api/tasks/{task_id}/content", 
                                       headers=auth_headers)
                
                if response.status_code == 200:
                    result = response.json()
                    if result.get('success'):
                        task_info = result['data']['task']
                        contents = result['data']['contents']
                        
                        print(f"📋 任务状态: {task_info['status']}")
                        print(f"📝 生成内容数量: {len(contents)}")
                        
                        if task_info['status'] == 'completed':
                            print("\n🎉 任务执行成功！")
                            print("\n📄 生成的内容:")
                            for idx, content in enumerate(contents, 1):
                                print(f"\n--- 内容 {idx} ---")
                                print(f"类型: {content.get('content_type', 'unknown')}")
                                print(f"标题: {content.get('title', 'N/A')}")
                                print(f"内容预览: {content.get('content', '')[:200]}...")
                            break
                        elif task_info['status'] == 'failed':
                            print("❌ 任务执行失败")
                            break
                        else:
                            print(f"⏳ 任务进行中，{check_interval}秒后再次检查...")
                            time.sleep(check_interval)
                    else:
                        print(f"❌ 获取任务信息失败: {result.get('message')}")
                        break
                else:
                    print(f"❌ 获取任务信息请求失败: {response.status_code}")
                    break
            else:
                print("⏰ 检查超时，任务可能仍在执行中")
        else:
            print(f"❌ 内容生成任务创建失败: {result.get('message')}")
    else:
        print(f"❌ 内容生成请求失败: {response.status_code}")
        print(f"错误详情: {response.text}")

if __name__ == "__main__":
    test_content_generation()