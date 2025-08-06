#!/usr/bin/env python3
import requests
import json

# 获取token
login_url = "http://localhost:8000/api/auth/login?username=admin&password=admin123"
response = requests.post(login_url)
token = response.json()['data']['access_token']

headers = {
    "Authorization": f"Bearer {token}",
    "Content-Type": "application/json"
}

# 先获取平台和文章类型
platforms_url = "http://localhost:8000/api/platforms"
platforms_response = requests.get(platforms_url, headers=headers)
print(f"平台列表: {platforms_response.text}")

article_types_url = "http://localhost:8000/api/article-types"
article_types_response = requests.get(article_types_url, headers=headers)
print(f"文章类型列表: {article_types_response.text}")

# 测试策略生成
strategy_url = "http://localhost:8000/api/generate/strategy"
strategy_data = {
    "topic": "人工智能在教育中的应用",
    "platform_key": "wechat",
    "article_type": "tutorial",
    "word_count": 1500,
    "keywords": "AI教育,智能学习,教育科技",
    "target_audience": "教育工作者",
    "special_requirements": "专业但易懂"
}

print("正在测试策略生成...")
response = requests.post(strategy_url, headers=headers, json=strategy_data)
print(f"策略生成响应状态码: {response.status_code}")
print(f"策略生成响应内容: {response.text}")

if response.status_code == 200:
    result = response.json()
    if result.get('success'):
        print("\n✅ 策略生成成功！")
        task_id = result['data']['task_id']
        print(f"任务ID: {task_id}")
        
        # 等待一下任务完成
        import time
        time.sleep(3)
        
        # 获取任务内容
        content_url = f"http://localhost:8000/api/tasks/{task_id}/content"
        content_response = requests.get(content_url, headers=headers)
        print(f"\n获取内容响应状态码: {content_response.status_code}")
        if content_response.status_code == 200:
            content_result = content_response.json()
            if content_result.get('success') and content_result.get('data'):
                print("\n✅ 内容生成成功！")
                print(f"返回的数据结构: {content_result['data']}")
            else:
                print("\n⚠️ 内容还在生成中或生成失败")
        else:
            print(f"\n❌ 获取内容失败: {content_response.text}")
    else:
        print(f"\n❌ 策略生成失败: {result.get('message')}")
else:
    print(f"\n❌ 策略生成请求失败: {response.text}")