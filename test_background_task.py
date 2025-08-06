#!/usr/bin/env python3
import sys
sys.path.append('./backend')

from database import get_db, User, GenerationTask as DBGenerationTask
from ai_service import AIService
from schemas import TaskStatus, ContentType
from database import GeneratedContent as DBGeneratedContent, UsageStatistic
from schemas import ActionType

def test_background_task():
    """测试后台任务执行"""
    print("🔍 开始测试后台任务...")
    
    # 创建数据库会话
    task_db = next(get_db())
    
    try:
        # 获取最新的任务
        task = task_db.query(DBGenerationTask).order_by(DBGenerationTask.id.desc()).first()
        if not task:
            print("❌ 没有找到任务")
            return
        
        print(f"📋 找到任务 ID: {task.id}, 状态: {task.status}")
        
        # 获取用户
        user = task_db.query(User).filter(User.id == task.user_id).first()
        if not user:
            print("❌ 没有找到用户")
            return
        
        print(f"👤 用户: {user.username}")
        print(f"🔑 API配置: {user.api_provider}, {user.api_model}")
        
        # 测试AI服务
        print("🤖 测试AI服务...")
        ai_service = AIService(user)
        
        try:
            strategy = ai_service.generate_strategy(
                task.topic, task.platform_key, 
                task.target_audience, task.keywords
            )
            print(f"✅ AI服务正常，生成策略长度: {len(strategy)}")
            
            # 保存生成的策略
            content = DBGeneratedContent(
                task_id=task.id,
                content_type=ContentType.strategy,
                title=f"{task.topic} - 内容策略",
                content=strategy
            )
            task_db.add(content)
            
            # 更新任务状态
            task.status = TaskStatus.completed
            task_db.commit()
            
            print("✅ 任务执行成功！")
            
        except Exception as ai_error:
            print(f"❌ AI服务错误: {ai_error}")
            import traceback
            traceback.print_exc()
            
    except Exception as e:
        print(f"❌ 数据库错误: {e}")
        import traceback
        traceback.print_exc()
    finally:
        task_db.close()

if __name__ == "__main__":
    test_background_task()