#!/usr/bin/env python3

import sys
import os
sys.path.append(os.path.join(os.path.dirname(__file__), 'backend'))

from database import SessionLocal, GenerationTask, User
from schemas import TaskStatus

def check_tasks():
    db = SessionLocal()
    try:
        # 获取最近的10个任务
        tasks = db.query(GenerationTask).order_by(GenerationTask.id.desc()).limit(10).all()
        
        print("📋 最近的10个任务状态:")
        for task in tasks:
            print(f"ID: {task.id}, 状态: {task.status}, 主题: {task.topic}")
            
        # 创建一个新的测试任务
        user = db.query(User).first()
        if user:
            print(f"\n👤 找到用户: {user.username}")
            
            new_task = GenerationTask(
                user_id=user.id,
                topic="测试任务 - Python基础教程",
                platform_key="zhihu",
                article_type="tutorial",
                target_audience="编程初学者",
                keywords="Python, 基础, 教程",
                status=TaskStatus.pending
            )
            
            db.add(new_task)
            db.commit()
            
            print(f"✅ 创建了新的测试任务，ID: {new_task.id}")
        else:
            print("❌ 没有找到用户")
            
    except Exception as e:
        print(f"❌ 检查任务失败: {str(e)}")
        db.rollback()
    finally:
        db.close()

if __name__ == "__main__":
    check_tasks()