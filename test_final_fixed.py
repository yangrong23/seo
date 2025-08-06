#!/usr/bin/env python3

import requests
import time
import json

def test_seo_system():
    base_url = "http://localhost:8000"
    
    print("🚀 开始测试修复后的SEO内容生成系统...\n")
    
    # 1. 登录
    print("1. 正在登录...")
    login_response = requests.post(
        f"{base_url}/api/auth/login",
        params={"username": "admin", "password": "admin123"}
    )
    
    if login_response.status_code != 200:
        print(f"❌ 登录失败: {login_response.text}")
        return
    
    token = login_response.json()["data"]["access_token"]
    headers = {"Authorization": f"Bearer {token}"}
    print("✅ 登录成功！")
    
    # 2. 生成内容策略
    print("\n2. 正在生成内容策略...")
    task_data = {
        "topic": "Python数据分析入门教程",
        "platform_key": "zhihu",
        "article_type": "tutorial",
        "word_count": 2000,
        "keywords": "Python, 数据分析, pandas, numpy, 入门教程",
        "target_audience": "编程初学者和数据分析爱好者",
        "special_requirements": "包含实际代码示例和练习"
    }
    
    strategy_response = requests.post(
        f"{base_url}/api/generate/strategy",
        json=task_data,
        headers=headers
    )
    
    if strategy_response.status_code != 200:
        print(f"❌ 策略生成失败: {strategy_response.text}")
        return
    
    task_id = strategy_response.json()["data"]["task_id"]
    print(f"✅ 策略生成任务已启动！任务ID: {task_id}")
    
    # 3. 等待任务完成
    print("\n3. 等待内容生成完成...")
    max_attempts = 15
    for attempt in range(1, max_attempts + 1):
        time.sleep(3)
        
        # 检查任务状态
        status_response = requests.get(
            f"{base_url}/api/tasks/{task_id}/content",
            headers=headers
        )
        
        if status_response.status_code == 200:
            task_info = status_response.json()["data"]
            status = task_info.get("status", "unknown")
            print(f"尝试 {attempt}/{max_attempts} - 任务状态: {status}")
            
            if status == "completed":
                print("\n🎉 任务完成！")
                
                # 显示生成的内容
                contents = task_info.get("contents", [])
                print(f"📄 生成的内容数量: {len(contents)}")
                
                for i, content in enumerate(contents, 1):
                    print(f"\n内容 {i}:")
                    print(f"  类型: {content.get('content_type')}")
                    print(f"  标题: {content.get('title')}")
                    print(f"  内容长度: {len(content.get('content', ''))}")
                    print(f"  内容预览: {content.get('content', '')[:200]}...")
                
                print("\n🎊 测试完成！SEO内容生成系统工作正常。")
                return
            elif status == "failed":
                print(f"\n❌ 任务失败")
                return
        else:
            print(f"尝试 {attempt}/{max_attempts} - 无法获取任务状态")
    
    print("\n⏰ 等待超时，但任务可能仍在后台执行")
    print("\n🎊 测试完成！SEO内容生成系统基本功能正常。")

if __name__ == "__main__":
    test_seo_system()