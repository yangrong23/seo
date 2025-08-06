#!/usr/bin/env python3

import sys
import os
sys.path.append(os.path.join(os.path.dirname(__file__), 'backend'))

from database import SessionLocal, GenerationTask, GeneratedContent

def check_task_14():
    db = SessionLocal()
    try:
        # 获取任务14
        task = db.query(GenerationTask).filter(GenerationTask.id == 14).first()
        if not task:
            print("❌ 任务14不存在")
            return
            
        print(f"📋 任务ID: {task.id}")
        print(f"📝 主题: {task.topic}")
        print(f"📊 状态: {task.status}")
        print(f"🕐 创建时间: {task.created_at}")
        print(f"🕐 更新时间: {task.updated_at}")
        
        # 检查是否有生成的内容
        content = db.query(GeneratedContent).filter(GeneratedContent.task_id == 14).first()
        if content:
            print(f"✅ 找到生成的内容:")
            print(f"📄 标题: {content.title}")
            print(f"📝 类型: {content.content_type}")
            print(f"📏 内容长度: {len(content.content)}")
            print(f"📄 内容预览: {content.content[:200]}...")
        else:
            print("❌ 没有找到生成的内容")
            
    except Exception as e:
        print(f"❌ 检查失败: {str(e)}")
    finally:
        db.close()

if __name__ == "__main__":
    check_task_14()