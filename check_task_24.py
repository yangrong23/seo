#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""
检查任务24的状态和生成内容
"""

import pymysql
import sqlite3
import json
from datetime import datetime
import os

def check_task_24():
    """检查任务24的详细信息"""
    print("=== 检查任务24状态 ===")
    
    # 首先尝试SQLite数据库
    sqlite_path = '/Users/Zhuanz/Desktop/seo/backend/seo_generator.db'
    if os.path.exists(sqlite_path):
        print("\n使用SQLite数据库...")
        try:
            conn = sqlite3.connect(sqlite_path)
            cursor = conn.cursor()
            
            # 查询任务信息
            print("\n1. 查询任务基本信息...")
            cursor.execute("""
                SELECT id, user_id, topic, platform_key, article_type, 
                       word_count, keywords, target_audience, special_requirements,
                       generate_options, status, created_at, updated_at
                FROM generation_tasks 
                WHERE id = 24
            """)
            
            task = cursor.fetchone()
            if task:
                print(f"任务ID: {task[0]}")
                print(f"用户ID: {task[1]}")
                print(f"主题: {task[2]}")
                print(f"平台: {task[3]}")
                print(f"文章类型: {task[4]}")
                print(f"字数: {task[5]}")
                print(f"关键词: {task[6]}")
                print(f"目标受众: {task[7]}")
                print(f"特殊要求: {task[8]}")
                print(f"生成选项: {task[9]}")
                print(f"状态: {task[10]}")
                print(f"创建时间: {task[11]}")
                print(f"更新时间: {task[12]}")
            else:
                print("❌ 未找到任务24")
                # 查询所有任务
                cursor.execute("SELECT id, topic, status FROM generation_tasks ORDER BY id DESC LIMIT 5")
                all_tasks = cursor.fetchall()
                if all_tasks:
                    print("\n最近的任务:")
                    for t in all_tasks:
                        print(f"任务{t[0]}: {t[1][:30]}... - 状态: {t[2]}")
                return
            
            # 查询生成的内容
            print("\n2. 查询生成的内容...")
            cursor.execute("""
                SELECT id, content_type, title, content, created_at
                FROM generated_content 
                WHERE task_id = 24
                ORDER BY created_at DESC
            """)
            
            contents = cursor.fetchall()
            if contents:
                print(f"找到 {len(contents)} 个生成内容:")
                for i, content in enumerate(contents, 1):
                    print(f"\n--- 内容 {i} ---")
                    print(f"ID: {content[0]}")
                    print(f"类型: {content[1]}")
                    print(f"标题: {content[2]}")
                    print(f"创建时间: {content[4]}")
                    print(f"内容长度: {len(content[3]) if content[3] else 0} 字符")
                    if content[3]:
                        # 显示内容前500字符
                        preview = content[3][:500]
                        print(f"内容预览: {preview}..." if len(content[3]) > 500 else f"完整内容: {content[3]}")
            else:
                print("❌ 未找到生成的内容")
            
            # 查询最近的所有任务状态
            print("\n3. 查询最近的任务状态...")
            cursor.execute("""
                SELECT id, topic, status, created_at
                FROM generation_tasks 
                ORDER BY created_at DESC
                LIMIT 10
            """)
            
            recent_tasks = cursor.fetchall()
            print("最近10个任务:")
            for task in recent_tasks:
                topic_preview = task[1][:30] + "..." if len(task[1]) > 30 else task[1]
                print(f"任务{task[0]}: {topic_preview} - 状态: {task[2]} - 时间: {task[3]}")
            
            conn.close()
            return
            
        except Exception as e:
            print(f"❌ SQLite数据库查询错误: {e}")
    
    # 如果SQLite失败，尝试MySQL
    print("\n尝试MySQL数据库...")
    try:
        # 尝试不同的MySQL连接参数
        connection_params = [
            {'host': 'localhost', 'user': 'root', 'password': '', 'database': 'seo_generator'},
            {'host': 'localhost', 'user': 'root', 'password': 'root', 'database': 'seo_generator'},
            {'host': 'localhost', 'user': 'root', 'password': 'password', 'database': 'seo_generator'},
        ]
        
        for params in connection_params:
            try:
                print(f"尝试连接: {params['user']}@{params['host']} (密码: {'有' if params['password'] else '无'})")
                connection = pymysql.connect(charset='utf8mb4', **params)
                print("✅ MySQL连接成功！")
                
                with connection.cursor() as cursor:
                    # 查询任务信息
                    cursor.execute("""
                        SELECT id, user_id, topic, platform_key, article_type, 
                               word_count, keywords, target_audience, special_requirements,
                               generate_options, status, created_at, updated_at
                        FROM generation_tasks 
                        WHERE id = %s
                    """, (24,))
                    
                    task = cursor.fetchone()
                    if task:
                        print(f"\n找到任务24:")
                        print(f"主题: {task[2]}")
                        print(f"状态: {task[10]}")
                    else:
                        print("\n❌ 未找到任务24")
                
                connection.close()
                return
                
            except Exception as e:
                print(f"连接失败: {e}")
                continue
        
        print("\n❌ 所有MySQL连接尝试都失败了")
        
    except Exception as e:
        print(f"❌ MySQL模块错误: {e}")
        print("\n提示: 请确保安装了pymysql: pip install pymysql")

if __name__ == "__main__":
    check_task_24()