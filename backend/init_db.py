#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""
数据库初始化脚本
"""

import os
import sys
from sqlalchemy import create_engine, text
from dotenv import load_dotenv
from database import Base, engine, SessionLocal, ArticleType

load_dotenv()

def create_database():
    """创建数据库（如果不存在）"""
    database_url = os.getenv("DATABASE_URL", "mysql://root:password@localhost:3306/seo_generator")
    
    # 解析数据库URL获取数据库名
    db_name = database_url.split('/')[-1]
    base_url = database_url.rsplit('/', 1)[0]
    
    try:
        # 连接到MySQL服务器（不指定数据库）
        temp_engine = create_engine(base_url + '/mysql')
        with temp_engine.connect() as conn:
            # 创建数据库（如果不存在）
            conn.execute(text(f"CREATE DATABASE IF NOT EXISTS {db_name} CHARACTER SET utf8mb4 COLLATE utf8mb4_unicode_ci"))
            conn.commit()
        
        print(f"✅ 数据库 '{db_name}' 创建成功或已存在")
        temp_engine.dispose()
        
    except Exception as e:
        print(f"❌ 创建数据库失败: {e}")
        return False
    
    return True

def create_tables():
    """创建所有数据表"""
    try:
        Base.metadata.create_all(bind=engine)
        print("✅ 数据表创建成功")
        return True
    except Exception as e:
        print(f"❌ 创建数据表失败: {e}")
        return False

def insert_initial_data():
    """插入初始数据"""
    db = SessionLocal()
    try:
        # 检查是否已有文章类型数据
        existing_types = db.query(ArticleType).count()
        if existing_types > 0:
            print("📋 初始数据已存在，跳过插入")
            return True
        
        # 插入文章类型数据
        article_types = [
            ArticleType(
                type_key="expertise",
                type_name="专业输出",
                description="技术干货、行业洞察、问题解决指南"
            ),
            ArticleType(
                type_key="case_study",
                type_name="客户案例",
                description="成功故事、合作历程、成果展示"
            ),
            ArticleType(
                type_key="comparison",
                type_name="测评对比",
                description="产品对比、方案比较、技术选型分析"
            ),
            ArticleType(
                type_key="trend_analysis",
                type_name="趋势分析",
                description="行业趋势、技术发展、市场洞察"
            ),
            ArticleType(
                type_key="tutorial",
                type_name="教程指南",
                description="操作教程、使用指南、最佳实践"
            ),
            ArticleType(
                type_key="news",
                type_name="新闻资讯",
                description="行业新闻、公司动态、产品发布"
            ),
            ArticleType(
                type_key="opinion",
                type_name="观点评论",
                description="行业观点、专家评论、深度分析"
            ),
            ArticleType(
                type_key="faq",
                type_name="常见问题",
                description="FAQ解答、问题汇总、疑难解决"
            )
        ]
        
        for article_type in article_types:
            db.add(article_type)
        
        db.commit()
        print(f"✅ 成功插入 {len(article_types)} 个文章类型")
        return True
        
    except Exception as e:
        db.rollback()
        print(f"❌ 插入初始数据失败: {e}")
        return False
    finally:
        db.close()

def main():
    """主函数"""
    print("🔧 开始初始化数据库...")
    
    # 1. 创建数据库
    if not create_database():
        sys.exit(1)
    
    # 2. 创建数据表
    if not create_tables():
        sys.exit(1)
    
    # 3. 插入初始数据
    if not insert_initial_data():
        sys.exit(1)
    
    print("🎉 数据库初始化完成！")
    print("\n📋 下一步操作:")
    print("1. 复制 .env.example 为 .env 并配置相关参数")
    print("2. 运行 python start.py 启动后端服务")
    print("3. 访问 http://localhost:8000/docs 查看API文档")

if __name__ == "__main__":
    main()