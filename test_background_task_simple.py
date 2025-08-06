#!/usr/bin/env python3

import sys
import os
sys.path.append(os.path.join(os.path.dirname(__file__), 'backend'))

from database import SessionLocal, GenerationTask, User, GeneratedContent
from ai_service import AIService
from schemas import ContentType, TaskStatus
import traceback

def test_background_task():
    """模拟后台任务的执行过程"""
    print("🚀 开始模拟后台任务执行...")
    
    # 创建新的数据库会话
    task_db = SessionLocal()
    try:
        # 获取最新的pending任务
        current_task = task_db.query(GenerationTask).filter(GenerationTask.status == 'pending').order_by(GenerationTask.id.desc()).first()
        if not current_task:
            print("❌ 没有找到pending状态的任务")
            return
            
        print(f"📋 找到任务ID: {current_task.id}")
        print(f"📝 主题: {current_task.topic}")
        
        # 重新获取用户对象
        task_user = task_db.query(User).filter(User.id == current_task.user_id).first()
        if not task_user:
            print("❌ 用户不存在")
            return
            
        print(f"👤 用户: {task_user.username}")
        print(f"🔑 API Key: {task_user.api_key[:10]}...")
        
        print("\n🤖 创建AI服务...")
        ai_service = AIService(task_user)
        print(f"✅ AI服务创建成功")
        print(f"🔗 实际使用的base_url: {ai_service.api_base_url}")
        
        print("\n📝 开始生成策略...")
        strategy = ai_service.generate_strategy(
            current_task.topic, current_task.platform_key, 
            current_task.target_audience, current_task.keywords
        )
        print(f"✅ 策略生成成功！长度: {len(strategy)}")
        
        print("\n💾 保存生成的策略...")
        # 保存生成的策略
        content = GeneratedContent(
            task_id=current_task.id,
            content_type=ContentType.strategy,
            title=f"{current_task.topic} - 内容策略",
            content=strategy
        )
        task_db.add(content)
        print("✅ 内容对象已添加到会话")
        
        # 更新任务状态
        current_task.status = TaskStatus.completed
        print("✅ 任务状态已更新为completed")
        
        # 提交事务
        task_db.commit()
        print("✅ 数据库事务已提交")
        
        print("\n🎉 后台任务执行成功！")
        
    except Exception as e:
        print(f"❌ 后台任务执行失败: {str(e)}")
        print(f"📋 错误类型: {type(e).__name__}")
        print("📋 完整错误追踪:")
        traceback.print_exc()
        
        # 回滚事务
        task_db.rollback()
        print("🔄 数据库事务已回滚")
        
    finally:
        task_db.close()
        print("🔒 数据库会话已关闭")

if __name__ == "__main__":
    test_background_task()