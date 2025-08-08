#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""
启动简化版SEO内容生成器API服务器
"""

import os
import sys
import uvicorn

if __name__ == "__main__":
    print("🚀 启动简化SEO API服务器...")
    print("📍 服务地址: http://localhost:8000")
    print("📚 API文档: http://localhost:8000/docs")
    print("🔓 权限验证: 已禁用")
    print("🔑 API密钥: 使用默认DeepSeek密钥")
    print("=" * 50)
    
    # 启动服务器
    uvicorn.run(
        "simple_server:app", 
        host="0.0.0.0", 
        port=8000, 
        log_level="info",
        reload=True
    )