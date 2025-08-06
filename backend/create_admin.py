#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""
创建默认管理员用户
"""

import sys
from sqlalchemy.orm import Session
from database import SessionLocal, User
from auth import get_password_hash, get_user_by_username

def create_admin_user():
    """创建默认管理员用户"""
    db = SessionLocal()
    try:
        # 检查admin用户是否已存在
        existing_user = get_user_by_username(db, "admin")
        if existing_user:
            print("✅ admin用户已存在")
            return True
        
        # 创建admin用户
        hashed_password = get_password_hash("admin123")
        admin_user = User(
            username="admin",
            email="admin@example.com",
            password_hash=hashed_password
        )
        
        db.add(admin_user)
        db.commit()
        db.refresh(admin_user)
        
        print(f"✅ 成功创建admin用户，ID: {admin_user.id}")
        print("📋 登录信息:")
        print("   用户名: admin")
        print("   密码: admin123")
        return True
        
    except Exception as e:
        db.rollback()
        print(f"❌ 创建admin用户失败: {e}")
        return False
    finally:
        db.close()

if __name__ == "__main__":
    print("🔧 开始创建默认管理员用户...")
    if create_admin_user():
        print("🎉 操作完成！")
    else:
        sys.exit(1)