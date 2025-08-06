#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""
测试AI服务连接
"""

import sys
sys.path.append('./backend')

from database import get_db, User
from ai_service import AIService

def test_ai_service():
    """测试AI服务"""
    print("🔍 测试AI服务连接...")
    
    # 获取admin用户
    db = next(get_db())
    user = db.query(User).filter(User.username == 'admin').first()
    
    if not user:
        print("❌ 找不到admin用户")
        return False
    
    print(f"用户配置:")
    print(f"  API Provider: {user.api_provider}")
    print(f"  API Model: {user.api_model}")
    print(f"  API Key: {user.api_key[:10] if user.api_key else 'None'}...")
    print(f"  API Base URL: {user.api_base_url}")
    
    # 创建AI服务实例
    ai_service = AIService(user)
    print(f"\nAI服务配置:")
    print(f"  Provider: {ai_service.api_provider}")
    print(f"  Model: {ai_service.api_model}")
    print(f"  Base URL: {ai_service.api_base_url}")
    
    # 测试连接
    try:
        print("\n🔗 测试API连接...")
        result = ai_service.test_connection()
        
        if result.get('success'):
            print("✅ API连接成功！")
            print(f"响应: {result.get('message')}")
            
            # 测试简单的内容生成
            print("\n📝 测试内容生成...")
            strategy = ai_service.generate_strategy(
                topic="Python编程",
                platform="zhihu",
                target_audience="初学者",
                keywords="Python, 编程, 教程"
            )
            
            print("✅ 内容生成成功！")
            print(f"生成内容预览: {strategy[:200]}...")
            return True
        else:
            print(f"❌ API连接失败: {result.get('message')}")
            return False
            
    except Exception as e:
        print(f"❌ 测试失败: {str(e)}")
        return False
    finally:
        db.close()

if __name__ == "__main__":
    success = test_ai_service()
    if success:
        print("\n🎉 AI服务测试通过！")
    else:
        print("\n💥 AI服务测试失败！")