#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""
测试内容生成完整流程
"""

import requests
import json
import time

BASE_URL = "http://localhost:8000"

def test_content_generation_flow():
    """测试内容生成完整流程"""
    print("=== 测试内容生成完整流程 ===")
    
    try:
        # 1. 用户注册（如果需要）
        print("\n1. 尝试注册新用户...")
        register_data = {
            "username": "testuser2",
            "email": "testuser2@example.com",
            "password": "testpass123"
        }
        
        register_response = requests.post(
            f"{BASE_URL}/api/auth/register",
            json=register_data
        )
        
        if register_response.status_code == 200:
            print("✅ 用户注册成功")
        else:
            print(f"⚠️ 用户注册失败（可能已存在）: {register_response.status_code}")
        
        # 2. 用户登录
        print("\n2. 用户登录...")
        login_response = requests.post(
            f"{BASE_URL}/api/auth/login",
            params={"username": "testuser2", "password": "testpass123"}
        )
        
        if login_response.status_code != 200:
            print(f"❌ 登录失败: {login_response.text}")
            return
        
        login_data = login_response.json()
        if not login_data.get("success"):
            print(f"❌ 登录失败: {login_data}")
            return
        
        token = login_data["data"]["access_token"]
        headers = {"Authorization": f"Bearer {token}"}
        print("✅ 登录成功！")
        
        # 3. 配置API密钥（模拟）
        print("\n3. 配置用户API设置...")
        user_update_data = {
            "api_key": "sk-test-fake-key-for-testing",
            "api_provider": "openai",
            "api_model": "gpt-4",
            "api_base_url": "https://api.openai.com/v1"
        }
        
        update_response = requests.put(
            f"{BASE_URL}/api/user/profile",
            json=user_update_data,
            headers=headers
        )
        
        if update_response.status_code == 200:
            print("✅ API配置更新成功")
        else:
            print(f"❌ API配置更新失败: {update_response.text}")
        
        # 4. 发送内容生成请求
        print("\n4. 发送内容生成请求...")
        generation_data = {
            "topic": "人工智能在医疗领域的应用前景",
            "platform_key": "wechat",
            "article_type": "深度分析",
            "word_count": 1500,
            "keywords": "人工智能,医疗,诊断,治疗",
            "target_audience": "医疗从业者和技术爱好者",
            "special_requirements": "需要包含具体案例和数据支撑",
            "generate_options": {
                "include_seo": True,
                "include_images": False,
                "tone": "professional"
            }
        }
        
        print(f"请求数据: {json.dumps(generation_data, ensure_ascii=False, indent=2)}")
        
        start_time = time.time()
        generation_response = requests.post(
            f"{BASE_URL}/api/generate/content",
            json=generation_data,
            headers=headers
        )
        end_time = time.time()
        
        print(f"\n⏱️ 请求耗时: {end_time - start_time:.2f} 秒")
        print(f"📊 响应状态码: {generation_response.status_code}")
        print(f"📄 响应内容: {generation_response.text}")
        
        if generation_response.status_code == 200:
            response_data = generation_response.json()
            if response_data.get("success"):
                task_id = response_data["data"]["task_id"]
                print(f"✅ 内容生成任务创建成功，任务ID: {task_id}")
                
                # 5. 等待并检查任务状态
                print("\n5. 检查任务执行状态...")
                for i in range(10):  # 最多等待10次
                    time.sleep(2)  # 等待2秒
                    
                    task_response = requests.get(
                        f"{BASE_URL}/api/tasks/{task_id}/content",
                        headers=headers
                    )
                    
                    if task_response.status_code == 200:
                        task_data = task_response.json()
                        if task_data.get("success"):
                            task_info = task_data["data"]["task"]
                            contents = task_data["data"]["contents"]
                            
                            print(f"\n📋 第{i+1}次检查 - 任务状态: {task_info['status']}")
                            print(f"📝 生成内容数量: {len(contents)}")
                            
                            if task_info['status'] == 'completed':
                                print("\n🎉 任务完成！生成的内容:")
                                for j, content in enumerate(contents, 1):
                                    if isinstance(content, dict):
                                        print(f"\n--- 内容 {j} ---")
                                        print(f"类型: {content.get('content_type')}")
                                        print(f"标题: {content.get('title')}")
                                        content_text = content.get('content', '')
                                        print(f"内容长度: {len(content_text)} 字符")
                                        if len(content_text) > 300:
                                            print(f"内容预览: {content_text[:300]}...")
                                        else:
                                            print(f"完整内容: {content_text}")
                                    else:
                                        print(f"\n--- 内容 {j} ---")
                                        print(f"原始数据: {content}")
                                break
                            elif task_info['status'] == 'failed':
                                print("\n❌ 任务执行失败")
                                break
                        else:
                            print(f"❌ 获取任务状态失败: {task_data.get('message')}")
                    else:
                        print(f"❌ 请求任务状态失败: {task_response.status_code}")
                
                else:
                    print("\n⏰ 等待超时，任务可能仍在执行中")
            else:
                print(f"❌ 任务创建失败: {response_data.get('message')}")
        else:
            print(f"❌ 请求失败: {generation_response.status_code}")
            
    except Exception as e:
        print(f"❌ 测试过程中发生错误: {e}")
        import traceback
        traceback.print_exc()

if __name__ == "__main__":
    test_content_generation_flow()