#!/usr/bin/env python3
import sys
sys.path.append('./backend')

from database import get_db, GenerationTask as DBGenerationTask, User
from ai_service import AIService

def debug_task():
    """调试后台任务执行"""
    print("🔍 开始调试后台任务...")
    
    # 创建数据库会话
    db = next(get_db())
    
    try:
        # 获取最新的失败任务
        task = db.query(DBGenerationTask).filter(DBGenerationTask.status == 'failed').order_by(DBGenerationTask.id.desc()).first()
        if not task:
            print("❌ 没有找到失败的任务")
            return
        
        print(f"📋 调试任务ID: {task.id}")
        print(f"📝 主题: {task.topic}")
        print(f"🏷️ 平台: {task.platform_key}")
        print(f"👥 目标受众: {task.target_audience}")
        print(f"🔑 关键词: {task.keywords}")
        
        # 获取用户信息
        user = db.query(User).filter(User.id == task.user_id).first()
        if not user:
            print("❌ 没有找到用户")
            return
            
        print(f"👤 用户: {user.username}")
        print(f"🔑 API Key: {user.api_key[:10] if user.api_key else 'None'}...")
        print(f"🤖 API Provider: {user.api_provider}")
        print(f"📡 API Model: {user.api_model}")
        print(f"🌐 API Base URL: {user.api_base_url}")
        
        # 尝试创建AI服务
        print("\n🤖 创建AI服务...")
        ai_service = AIService(user)
        
        # 尝试生成策略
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
        print(f"❌ 执行失败: {str(e)}")
        import traceback
        traceback.print_exc()
    finally:
        db.close()

if __name__ == "__main__":
    debug_task()