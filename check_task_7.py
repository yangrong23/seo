#!/usr/bin/env python3
import sys
sys.path.append('./backend')

from database import get_db, GenerationTask as DBGenerationTask, GeneratedContent as DBGeneratedContent

def check_task_7():
    """检查任务7的状态"""
    print("🔍 检查任务7的状态...")
    
    # 创建数据库会话
    db = next(get_db())
    
    try:
        # 获取任务7
        task = db.query(DBGenerationTask).filter(DBGenerationTask.id == 7).first()
        if not task:
            print("❌ 没有找到任务7")
            return
        
        print(f"📋 任务7状态: {task.status}")
        print(f"📝 主题: {task.topic}")
        print(f"🕐 创建时间: {task.created_at}")
        print(f"🕐 更新时间: {task.updated_at}")
        
        # 检查是否有生成的内容
        contents = db.query(DBGeneratedContent).filter(DBGeneratedContent.task_id == 7).all()
        print(f"📄 生成内容数量: {len(contents)}")
        
        for content in contents:
            print(f"  - {content.content_type}: {content.title}")
            print(f"    内容长度: {len(content.content) if content.content else 0}")
            
    except Exception as e:
        print(f"❌ 数据库错误: {e}")
        import traceback
        traceback.print_exc()
    finally:
        db.close()

if __name__ == "__main__":
    check_task_7()