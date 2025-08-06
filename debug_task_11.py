#!/usr/bin/env python3

import sys
import os
sys.path.append(os.path.join(os.path.dirname(__file__), 'backend'))

from database import SessionLocal, GenerationTask, User
from ai_service import AIService
import traceback

def debug_task_11():
    db = SessionLocal()
    try:
        # 获取任务11
        task = db.query(GenerationTask).filter(GenerationTask.id == 11).first()
        if not task:
            print("❌ 任务11不存在")
            return
            
        print(f"📋 调试任务ID: {task.id}")
        print(f"📝 主题: {task.topic}")
        print(f"🏷️ 平台: {task.platform_key}")
        print(f"👥 目标受众: {task.target_audience}")
        print(f"🔑 关键词: {task.keywords}")
        
        # 获取用户信息
        user = db.query(User).filter(User.id == task.user_id).first()
        if not user:
            print("❌ 用户不存在")
            return
            
        print(f"👤 用户: {user.username}")
        print(f"🔑 API Key: {user.api_key[:10]}...")
        print(f"🤖 API Provider: {user.api_provider}")
        print(f"📡 API Model: {user.api_model}")
        print(f"🌐 API Base URL: {user.api_base_url}")
        
        print("\n🤖 创建AI服务...")
        
        try:
            ai_service = AIService(user)
            print(f"✅ AI服务创建成功")
            print(f"🔗 实际使用的base_url: {ai_service.api_base_url}")
            print(f"🤖 实际使用的model: {ai_service.api_model}")
            print(f"🔑 实际使用的api_key: {ai_service.api_key[:10]}...")
            
            print("\n📝 尝试生成策略...")
            strategy = ai_service.generate_strategy(
                topic=task.topic,
                platform=task.platform_key,
                target_audience=task.target_audience,
                keywords=task.keywords
            )
            print(f"✅ 策略生成成功！长度: {len(strategy)}")
            print(f"📄 策略内容预览: {strategy[:200]}...")
            
        except Exception as e:
            print(f"❌ AI服务创建或策略生成失败: {str(e)}")
            print(f"📋 错误类型: {type(e).__name__}")
            print("📋 完整错误追踪:")
            traceback.print_exc()
            
    except Exception as e:
        print(f"❌ 调试过程出错: {str(e)}")
        traceback.print_exc()
    finally:
        db.close()

if __name__ == "__main__":
    debug_task_11()