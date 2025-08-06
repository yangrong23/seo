#!/usr/bin/env python3

import requests
import time
import sys
import os
sys.path.append(os.path.join(os.path.dirname(__file__), 'backend'))

from ai_service import AIService
from database import User

def test_direct_generation():
    """直接测试AI内容生成，不依赖后台任务"""
    print("🚀 开始直接测试AI内容生成...")
    
    # 创建一个模拟用户对象
    user = User()
    user.username = "test"
    user.api_key = "sk-6000e46ca9bb4ba4b1e9994db3db3c86"
    user.api_provider = "deepseek"
    user.api_model = "deepseek-chat"
    user.api_base_url = "https://api.deepseek.com"
    
    print(f"👤 用户: {user.username}")
    print(f"🔑 API Key: {user.api_key[:10]}...")
    print(f"🤖 API Provider: {user.api_provider}")
    print(f"📡 API Model: {user.api_model}")
    print(f"🌐 API Base URL: {user.api_base_url}")
    
    try:
        print("\n🤖 创建AI服务...")
        ai_service = AIService(user)
        print("✅ AI服务创建成功")
        
        print("\n📝 开始生成内容...")
        content = ai_service.generate_content(
            topic="Python编程入门",
            platform="zhihu",
            article_type="tutorial",
            word_count=800,
            keywords="Python, 编程, 入门, 教程",
            target_audience="编程初学者",
            special_requirements="通俗易懂，包含代码示例",
            style="professional"
        )
        
        print("\n🎉 内容生成成功！")
        print(f"📏 内容长度: {len(content)} 字符")
        print(f"📄 内容预览: {content[:500]}...")
        
        return True
        
    except Exception as e:
        print(f"\n❌ 内容生成失败: {str(e)}")
        import traceback
        traceback.print_exc()
        return False

if __name__ == "__main__":
    test_direct_generation()