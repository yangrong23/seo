#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""
简化的SEO内容生成器API服务器
移除所有权限验证，直接使用默认API密钥
"""

from fastapi import FastAPI, HTTPException
from fastapi.middleware.cors import CORSMiddleware
from pydantic import BaseModel, Field
from typing import Optional
import uvicorn
from datetime import datetime

from ai_service import AIService
from database import User
from platform_strategies import PlatformStrategies

# 创建FastAPI应用
app = FastAPI(
    title="SEO内容生成器API - 简化版",
    description="基于AI的SEO内容生成和优化平台 - 无权限验证版本",
    version="1.0.0"
)

# CORS配置
app.add_middleware(
    CORSMiddleware,
    allow_origins=["*"],
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)

# 数据模型
class StrategyGenerateRequest(BaseModel):
    topic: str = Field(..., min_length=1, description="文章主题不能为空")
    platform_key: str = Field(..., description="目标平台")
    article_type: str = Field(..., description="文章类型")
    word_count: Optional[int] = 1500
    keywords: Optional[str] = None
    target_audience: Optional[str] = None
    special_requirements: Optional[str] = None

class OutlineGenerateRequest(BaseModel):
    topic: str
    platform_key: str
    article_type: str
    word_count: Optional[int] = 1500
    keywords: Optional[str] = None
    target_audience: Optional[str] = None
    special_requirements: Optional[str] = None
    strategy_content: str
    feedback: Optional[str] = None

class ContentGenerateRequest(BaseModel):
    topic: str
    platform_key: str
    article_type: str
    word_count: Optional[int] = 1500
    keywords: Optional[str] = None
    target_audience: Optional[str] = None
    special_requirements: Optional[str] = None
    strategy_content: str
    outline_content: str
    feedback: Optional[str] = None

# 创建默认用户（无权限验证）
default_user = User(
    id=1,
    username="default_user",
    email="default@example.com",
    password_hash="",
    api_key="sk-d5r3zt9PJPdtjFPz8e34E2Bd53114cC8A70f210d6e2c2918",
    api_provider="openai",
    api_model="gpt-4.1",
    api_base_url="https://api.aloongai.com/v1",
    created_at=datetime.now(),
    updated_at=datetime.now()
)

# 创建AI服务实例
ai_service = AIService(default_user)

# 内存存储
generated_content_history = []

@app.get("/", tags=["基础"])
def read_root():
    """根路径"""
    return {
        "message": "SEO内容生成器API运行中 - 简化版",
        "status": "ok",
        "version": "1.0.0",
        "timestamp": datetime.now().isoformat(),
        "note": "无权限验证，直接使用默认API密钥"
    }

@app.get("/health", tags=["基础"])
def health_check():
    """健康检查"""
    return {
        "status": "healthy",
        "uptime": "running",
        "database": "memory",
        "ai_service": "configured",
        "auth": "disabled"
    }

@app.get("/api/platforms", tags=["配置"])
def get_platforms():
    """获取支持的平台列表"""
    return {
        "platforms": [
            {
                "id": "xiaohongshu",
                "name": "小红书",
                "description": "轻松活泼，图文并茂",
                "word_range": "800-1200字",
                "style": "casual"
            },
            {
                "id": "wechat",
                "name": "微信公众号",
                "description": "深度专业，逻辑清晰",
                "word_range": "1500-2500字",
                "style": "professional"
            },
            {
                "id": "weibo",
                "name": "微博",
                "description": "简洁明了，重点突出",
                "word_range": "500-800字",
                "style": "concise"
            },
            {
                "id": "zhihu",
                "name": "知乎",
                "description": "深度分析，逻辑严密",
                "word_range": "2000-4000字",
                "style": "analytical"
            }
        ]
    }

@app.get("/api/article-types", tags=["配置"])
def get_article_types():
    """获取支持的文章类型"""
    return {
        "article_types": [
            {
                "id": "专业输出",
                "name": "专业输出",
                "description": "技术干货、行业洞察、问题解决指南",
                "characteristics": ["专业性强", "实用性高", "权威性"]
            },
            {
                "id": "客户案例",
                "name": "客户案例",
                "description": "成功故事、合作历程、成果展示",
                "characteristics": ["真实性", "可信度", "说服力"]
            },
            {
                "id": "测评对比",
                "name": "测评对比",
                "description": "产品对比、方案比较、技术选型分析",
                "characteristics": ["客观性", "数据化", "对比性"]
            },
            {
                "id": "趋势分析",
                "name": "趋势分析",
                "description": "行业趋势、技术发展、市场洞察",
                "characteristics": ["前瞻性", "分析性", "预测性"]
            }
        ]
    }

@app.post("/api/generate/strategy", tags=["内容生成"])
def generate_strategy(request: StrategyGenerateRequest):
    """生成内容策略"""
    try:
        # 直接使用AI服务生成策略
        strategy_content = ai_service.generate_strategy(
            topic=request.topic,
            platform=request.platform_key,
            target_audience=request.target_audience,
            keywords=request.keywords
        )
        
        return {
            "success": True,
            "message": "策略生成成功",
            "data": {
                "strategy_content": strategy_content,
                "strategy_data": {
                    "topic": request.topic,
                    "platform": request.platform_key,
                    "article_type": request.article_type,
                    "target_audience": request.target_audience,
                    "keywords": request.keywords
                }
            }
        }
        
    except Exception as e:
        raise HTTPException(status_code=500, detail=f"策略生成失败: {str(e)}")

@app.post("/api/generate/outline", tags=["内容生成"])
def generate_outline(request: OutlineGenerateRequest):
    """生成文章大纲"""
    try:
        # 直接使用AI服务生成大纲
        outline_content = ai_service.generate_outline(
            topic=request.topic,
            platform=request.platform_key,
            article_type=request.article_type,
            word_count=request.word_count,
            keywords=request.keywords
        )
        
        return {
            "success": True,
            "message": "大纲生成成功",
            "data": {
                "outline_content": outline_content,
                "outline_data": {
                    "topic": request.topic,
                    "platform": request.platform_key,
                    "article_type": request.article_type,
                    "word_count": request.word_count,
                    "keywords": request.keywords
                }
            }
        }
        
    except Exception as e:
        raise HTTPException(status_code=500, detail=f"大纲生成失败: {str(e)}")

@app.post("/api/generate/content", tags=["内容生成"])
def generate_content(request: ContentGenerateRequest):
    """生成完整内容"""
    try:
        # 直接使用AI服务生成内容
        content = ai_service.generate_content(
            topic=request.topic,
            platform=request.platform_key,
            article_type=request.article_type,
            word_count=request.word_count,
            keywords=request.keywords,
            target_audience=request.target_audience,
            special_requirements=request.special_requirements
        )
        
        # 质量检查
        seo_analysis = ai_service.analyze_seo(content, request.keywords)
        
        generated_content = {
            "id": f"content_{datetime.now().strftime('%Y%m%d_%H%M%S')}",
            "title": f"关于{request.topic}的{request.article_type}",
            "tldr": f"专业解读{request.topic}",
            "content": content,
            "metadata": {
                "platform": request.platform_key,
                "article_type": request.article_type,
                "word_count": len(content),
                "keywords": request.keywords.split(',') if request.keywords else [request.topic],
                "seo_score": seo_analysis.get('seo_score', 80),
                "readability_score": seo_analysis.get('readability_score', 80)
            },
            "quality_report": {
                "overall_score": (seo_analysis.get('seo_score', 80) + 
                                seo_analysis.get('readability_score', 80)) // 2,
                "eeat_score": seo_analysis.get('uniqueness_score', 80),
                "ai_friendliness": seo_analysis.get('readability_score', 80),
                "keyword_optimization": seo_analysis.get('seo_score', 80),
                "platform_adaptation": seo_analysis.get('engagement_score', 80),
                "suggestions": seo_analysis.get('improvement_suggestions', [])
            },
            "created_at": datetime.now().isoformat(),
            "status": "completed"
        }
        
        # 保存到历史记录
        generated_content_history.append(generated_content)
        
        return {
            "success": True,
            "message": "内容生成成功",
            "data": generated_content
        }
        
    except Exception as e:
        raise HTTPException(status_code=500, detail=f"内容生成失败: {str(e)}")

@app.post("/api/test-connection", tags=["测试"])
def test_api_connection():
    """测试API连接"""
    try:
        test_result = ai_service.test_connection()
        return {
            "success": True,
            "message": "API连接测试成功",
            "data": {
                "status": "connected",
                "test_result": test_result
            }
        }
    except Exception as e:
        return {
            "success": False,
            "message": f"API连接测试失败: {str(e)}",
            "data": {
                "status": "failed",
                "error": str(e)
            }
        }

if __name__ == "__main__":
    print("🚀 启动简化SEO API服务器...")
    print("📍 服务地址: http://localhost:8000")
    print("📚 API文档: http://localhost:8000/docs")
    print("🔓 权限验证: 已禁用")
    print("🔑 API密钥: 使用默认DeepSeek密钥")
    
    uvicorn.run(app, host="0.0.0.0", port=8000, log_level="info")
