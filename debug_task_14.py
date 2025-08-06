#!/usr/bin/env python3

import sys
import os
sys.path.append(os.path.join(os.path.dirname(__file__), 'backend'))

from database import SessionLocal, GenerationTask, GeneratedContent, UsageStatistic
from datetime import datetime

def debug_task_14():
    db = SessionLocal()
    try:
        # 获取任务14的详细信息
        task = db.query(GenerationTask).filter(GenerationTask.id == 14).first()
        if not task:
            print("❌ 任务14不存在")
            return
            
        print(f"📋 任务详细信息:")
        print(f"   ID: {task.id}")
        print(f"   用户ID: {task.user_id}")
        print(f"   主题: {task.topic}")
        print(f"   平台: {task.platform_key}")
        print(f"   文章类型: {task.article_type}")
        print(f"   状态: {task.status}")
        print(f"   创建时间: {task.created_at}")
        print(f"   更新时间: {task.updated_at}")
        print()
        
        # 检查生成的内容
        contents = db.query(GeneratedContent).filter(GeneratedContent.task_id == 14).all()
        print(f"📄 生成的内容数量: {len(contents)}")
        for i, content in enumerate(contents, 1):
            print(f"   内容{i}:")
            print(f"     ID: {content.id}")
            print(f"     类型: {content.content_type}")
            print(f"     标题: {content.title}")
            print(f"     内容长度: {len(content.content)}")
            print(f"     创建时间: {content.created_at}")
            print()
        
        # 检查使用统计
        stats = db.query(UsageStatistic).filter(UsageStatistic.user_id == task.user_id).all()
        print(f"📊 使用统计记录数量: {len(stats)}")
        for i, stat in enumerate(stats, 1):
            print(f"   统计{i}:")
            print(f"     ID: {stat.id}")
            print(f"     用户ID: {stat.user_id}")
            print(f"     操作类型: {stat.action_type}")
            print(f"     Token使用: {stat.tokens_used}")
            print(f"     创建时间: {stat.created_at}")
            print()
            
        # 手动测试后台任务
        print("🔧 手动测试后台任务执行...")
        try:
            from main import generate_strategy_task
            from database import User as DBUser
            
            # 重新获取任务
            current_task = db.query(GenerationTask).filter(GenerationTask.id == 14).first()
            if current_task:
                print(f"   任务当前状态: {current_task.status}")
                
                # 获取用户
                task_user = db.query(DBUser).filter(DBUser.id == current_task.user_id).first()
                if task_user:
                    print(f"   用户信息: {task_user.username} (ID: {task_user.id})")
                    print(f"   API配置: {task_user.api_provider} - {task_user.api_model}")
                else:
                    print("   ❌ 用户不存在")
            else:
                print("   ❌ 任务不存在")
                
        except Exception as e:
            print(f"   ❌ 测试失败: {str(e)}")
            import traceback
            traceback.print_exc()
            
    except Exception as e:
        print(f"❌ 调试失败: {str(e)}")
        import traceback
        traceback.print_exc()
    finally:
        db.close()

if __name__ == "__main__":
    debug_task_14()