from fastapi import FastAPI, Depends, HTTPException, status, BackgroundTasks
from fastapi.middleware.cors import CORSMiddleware
from fastapi.security import HTTPBearer
from sqlalchemy.orm import Session
from datetime import timedelta
from typing import List, Optional
import uvicorn

# 导入模块
from database import get_db, create_tables, User, ArticleType, SEOAnalysis, ContentTemplate, KeywordAnalysis, ContentOptimization, UsageStatistic
from database import Platform as DBPlatform
from database import GenerationTask as DBGenerationTask
from database import CompanyInfo as DBCompanyInfo
from database import GeneratedContent as DBGeneratedContent
from schemas import *
from auth import authenticate_user, create_access_token, get_current_user, create_user, ACCESS_TOKEN_EXPIRE_MINUTES
from ai_service import AIService
from platform_strategies import PlatformStrategies

# 创建FastAPI应用
app = FastAPI(
    title="SEO内容生成器API",
    description="基于AI的SEO内容生成和优化平台",
    version="1.0.0"
)

# CORS配置
app.add_middleware(
    CORSMiddleware,
    allow_origins=["http://localhost:3000", "http://127.0.0.1:3000"],
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)

# 创建数据库表
try:
    create_tables()
    print("✅ 数据库表创建成功")
except Exception as e:
    print(f"⚠️ 数据库初始化失败，将在无数据库模式下运行: {e}")
    # 服务依然可以启动，只是没有数据库功能

# 认证路由
@app.post("/api/auth/register", response_model=APIResponse)
def register(user_data: UserCreate, db: Session = Depends(get_db)):
    """用户注册"""
    try:
        user = create_user(db, user_data.username, user_data.email, user_data.password)
        return APIResponse(
            success=True,
            message="注册成功",
            data={"user_id": user.id, "username": user.username}
        )
    except HTTPException as e:
        raise e
    except Exception as e:
        raise HTTPException(status_code=500, detail=str(e))

@app.post("/api/auth/login", response_model=APIResponse)
def login(username: str, password: str, db: Session = Depends(get_db)):
    """用户登录"""
    user = authenticate_user(db, username, password)
    if not user:
        raise HTTPException(
            status_code=status.HTTP_401_UNAUTHORIZED,
            detail="用户名或密码错误"
        )
    
    access_token_expires = timedelta(minutes=ACCESS_TOKEN_EXPIRE_MINUTES)
    access_token = create_access_token(
        data={"sub": user.username}, expires_delta=access_token_expires
    )
    
    return APIResponse(
        success=True,
        message="登录成功",
        data={
            "access_token": access_token,
            "token_type": "bearer",
            "user": {
                "id": user.id,
                "username": user.username,
                "email": user.email
            }
        }
    )

# 用户管理路由
@app.get("/api/user/profile", response_model=APIResponse)
def get_profile(current_user: User = Depends(get_current_user)):
    """获取用户资料"""
    return APIResponse(
        success=True,
        message="获取成功",
        data={
            "id": current_user.id,
            "username": current_user.username,
            "email": current_user.email,
            "api_provider": current_user.api_provider,
            "api_model": current_user.api_model,
            "api_base_url": current_user.api_base_url
        }
    )

@app.put("/api/user/profile", response_model=APIResponse)
def update_profile(user_update: UserUpdate, current_user: User = Depends(get_current_user), db: Session = Depends(get_db)):
    """更新用户资料"""
    for field, value in user_update.model_dump(exclude_unset=True).items():
        setattr(current_user, field, value)
    
    db.commit()
    db.refresh(current_user)
    
    return APIResponse(success=True, message="更新成功")

@app.post("/api/user/test-api", response_model=APIResponse)
def test_api_connection(current_user: User = Depends(get_current_user)):
    """测试API连接"""
    try:
        ai_service = AIService(current_user)
        result = ai_service.test_connection()
        return APIResponse(
            success=result["success"],
            message=result["message"],
            data=result
        )
    except Exception as e:
        return APIResponse(
            success=False,
            message=f"测试失败: {str(e)}"
        )

# 公司信息路由
@app.get("/api/company", response_model=APIResponse)
def get_company_info(current_user: User = Depends(get_current_user), db: Session = Depends(get_db)):
    """获取公司信息"""
    company = db.query(DBCompanyInfo).filter(DBCompanyInfo.user_id == current_user.id).first()
    if not company:
        return APIResponse(success=True, message="暂无公司信息", data=None)
    
    return APIResponse(
        success=True,
        message="获取成功",
        data={
            "id": company.id,
            "name": company.name,
            "description": company.description,
            "phone": company.phone,
            "email": company.email,
            "address": company.address,
            "website": company.website,
            "business": company.business
        }
    )

@app.post("/api/company", response_model=APIResponse)
def create_company_info(company_data: CompanyInfoCreate, current_user: User = Depends(get_current_user), db: Session = Depends(get_db)):
    """创建/更新公司信息"""
    existing_company = db.query(DBCompanyInfo).filter(DBCompanyInfo.user_id == current_user.id).first()
    
    if existing_company:
        # 更新现有公司信息
        for field, value in company_data.model_dump().items():
            setattr(existing_company, field, value)
        db.commit()
        db.refresh(existing_company)
        return APIResponse(success=True, message="公司信息更新成功")
    else:
        # 创建新的公司信息
        company = DBCompanyInfo(**company_data.model_dump(), user_id=current_user.id)
        db.add(company)
        db.commit()
        db.refresh(company)
        return APIResponse(success=True, message="公司信息创建成功", data={"id": company.id})

# 平台配置路由
@app.get("/api/platforms", response_model=APIResponse)
def get_platforms(current_user: User = Depends(get_current_user), db: Session = Depends(get_db)):
    """获取平台配置"""
    platforms = db.query(DBPlatform).filter(DBPlatform.user_id == current_user.id).all()
    return APIResponse(
        success=True,
        message="获取成功",
        data=[{
            "id": p.id,
            "platform_key": p.platform_key,
            "platform_name": p.platform_name,
            "description": p.description,
            "enabled": p.enabled,
            "min_words": p.min_words,
            "max_words": p.max_words,
            "style": p.style
        } for p in platforms]
    )

@app.post("/api/platforms", response_model=APIResponse)
def create_platform(platform_data: PlatformCreate, current_user: User = Depends(get_current_user), db: Session = Depends(get_db)):
    """创建平台配置"""
    platform = DBPlatform(**platform_data.model_dump(), user_id=current_user.id)
    db.add(platform)
    db.commit()
    db.refresh(platform)
    return APIResponse(success=True, message="平台配置创建成功", data={"id": platform.id})

@app.put("/api/platforms/{platform_id}", response_model=APIResponse)
def update_platform(platform_id: int, platform_update: PlatformUpdate, current_user: User = Depends(get_current_user), db: Session = Depends(get_db)):
    """更新平台配置"""
    platform = db.query(DBPlatform).filter(DBPlatform.id == platform_id, DBPlatform.user_id == current_user.id).first()
    if not platform:
        raise HTTPException(status_code=404, detail="平台配置不存在")
    
    for field, value in platform_update.model_dump(exclude_unset=True).items():
        setattr(platform, field, value)
    
    db.commit()
    return APIResponse(success=True, message="平台配置更新成功")

# 文章类型路由
@app.get("/api/article-types", response_model=APIResponse)
def get_article_types(db: Session = Depends(get_db)):
    """获取文章类型"""
    article_types = db.query(ArticleType).all()
    return APIResponse(
        success=True,
        message="获取成功",
        data=[{
            "id": at.id,
            "type_key": at.type_key,
            "type_name": at.type_name,
            "description": at.description
        } for at in article_types]
    )

# 平台策略路由
@app.get("/api/platform-strategies", response_model=APIResponse)
def get_platform_strategies():
    """获取平台策略列表"""
    try:
        strategies = PlatformStrategies.get_strategies()
        platform_list = []
        
        for key, strategy in strategies.items():
            platform_list.append({
                "key": strategy.key,
                "name": strategy.name,
                "content_tone": strategy.content_tone,
                "content_form": strategy.content_form,
                "user_preference": strategy.user_preference,
                "soft_ad_suggestions": strategy.soft_ad_suggestions,
                "word_count_range": {
                    "min": strategy.word_count_range[0],
                    "max": strategy.word_count_range[1]
                },
                "structure_template": strategy.structure_template,
                "seo_focus": strategy.seo_focus,
                "content_style": strategy.content_style,
                "cta_style": strategy.cta_style,
                "tag_strategy": strategy.tag_strategy
            })
        
        return APIResponse(
            success=True,
            message="获取成功",
            data=platform_list
        )
    except Exception as e:
        raise HTTPException(status_code=500, detail=str(e))

@app.get("/api/platform-strategies/{platform_key}", response_model=APIResponse)
def get_platform_strategy(platform_key: str):
    """获取指定平台的策略详情"""
    try:
        strategy = PlatformStrategies.get_strategy(platform_key)
        if not strategy:
            raise HTTPException(status_code=404, detail="平台策略不存在")
        
        strategy_data = {
            "key": strategy.key,
            "name": strategy.name,
            "content_tone": strategy.content_tone,
            "content_form": strategy.content_form,
            "user_preference": strategy.user_preference,
            "soft_ad_suggestions": strategy.soft_ad_suggestions,
            "word_count_range": {
                "min": strategy.word_count_range[0],
                "max": strategy.word_count_range[1]
            },
            "structure_template": strategy.structure_template,
            "seo_focus": strategy.seo_focus,
            "content_style": strategy.content_style,
            "cta_style": strategy.cta_style,
            "tag_strategy": strategy.tag_strategy,
            "description": PlatformStrategies.get_strategy_description(platform_key)
        }
        
        return APIResponse(
            success=True,
            message="获取成功",
            data=strategy_data
        )
    except HTTPException:
        raise
    except Exception as e:
        raise HTTPException(status_code=500, detail=str(e))

# 内容生成路由
@app.post("/api/generate/strategy", response_model=APIResponse)
def generate_strategy(task_data: GenerationTaskCreate, background_tasks: BackgroundTasks, current_user: User = Depends(get_current_user), db: Session = Depends(get_db)):
    """生成内容策略"""
    try:
        print(f"收到生成策略请求: {task_data.model_dump()}")
        
        # 验证必填字段
        if not task_data.topic:
            raise HTTPException(status_code=422, detail="文章主题不能为空")
        if not task_data.platform_key:
            raise HTTPException(status_code=422, detail="目标平台不能为空")
        if not task_data.article_type:
            raise HTTPException(status_code=422, detail="文章类型不能为空")
        if not task_data.keywords:
            raise HTTPException(status_code=422, detail="关键词不能为空")
        if not task_data.target_audience:
            raise HTTPException(status_code=422, detail="目标受众不能为空")
        
        # 创建生成任务 - 使用数据库模型
        task = DBGenerationTask(
            user_id=current_user.id,
            topic=task_data.topic,
            platform_key=task_data.platform_key,
            article_type=task_data.article_type,
            word_count=task_data.word_count,
            keywords=task_data.keywords,
            target_audience=task_data.target_audience,
            special_requirements=task_data.special_requirements,
            generate_options=task_data.generate_options,
            status='pending'
        )
        db.add(task)
        db.commit()
        db.refresh(task)
        print(f"任务创建成功，ID: {task.id}")
    except Exception as e:
        print(f"生成策略错误: {str(e)}")
        db.rollback()
        if isinstance(e, HTTPException):
            raise e
        raise HTTPException(status_code=422, detail=f"创建任务失败: {str(e)}")
    
    # 后台生成策略
    def generate_strategy_task():
        # 创建新的数据库会话
        from database import SessionLocal, User as DBUser
        task_db = SessionLocal()
        try:
            # 重新获取任务对象
            current_task = task_db.query(DBGenerationTask).filter(DBGenerationTask.id == task.id).first()
            if not current_task:
                return
            
            # 重新获取用户对象
            task_user = task_db.query(DBUser).filter(DBUser.id == current_task.user_id).first()
            if not task_user:
                return
            
            ai_service = AIService(task_user)
            strategy = ai_service.generate_strategy(
                current_task.topic, current_task.platform_key, 
                current_task.target_audience, current_task.keywords
            )
            
            # 保存生成的策略
            content = DBGeneratedContent(
                task_id=current_task.id,
                content_type=ContentType.strategy,
                title=f"{current_task.topic} - 内容策略",
                content=strategy
            )
            task_db.add(content)
            
            # 更新任务状态
            current_task.status = TaskStatus.completed
            task_db.commit()
            
            # 记录使用统计
            usage = UsageStatistic(
                user_id=task_user.id,
                action_type='generate',
                platform=current_task.platform_key,
                article_type=current_task.article_type,
                tokens_used=len(strategy) // 4  # 估算token数
            )
            task_db.add(usage)
            task_db.commit()
            
        except Exception as e:
            print(f"❌ 后台任务执行失败: {str(e)}")
            import traceback
            traceback.print_exc()
            # 重新获取任务对象并更新状态
            current_task = task_db.query(DBGenerationTask).filter(DBGenerationTask.id == task.id).first()
            if current_task:
                current_task.status = TaskStatus.failed
                task_db.commit()
        finally:
            task_db.close()
    
    background_tasks.add_task(generate_strategy_task)
    
    return APIResponse(
        success=True,
        message="策略生成任务已启动",
        data={"task_id": task.id}
    )

@app.post("/api/generate/outline", response_model=APIResponse)
def generate_outline(task_data: GenerationTaskCreate, background_tasks: BackgroundTasks, current_user: User = Depends(get_current_user), db: Session = Depends(get_db)):
    """生成内容大纲"""
    # 创建生成任务 - 使用数据库模型
    task = DBGenerationTask(
        user_id=current_user.id,
        topic=task_data.topic,
        platform_key=task_data.platform_key,
        article_type=task_data.article_type,
        word_count=task_data.word_count,
        keywords=task_data.keywords,
        target_audience=task_data.target_audience,
        special_requirements=task_data.special_requirements,
        generate_options=task_data.generate_options,
        status='pending'
    )
    db.add(task)
    db.commit()
    db.refresh(task)
    
    # 后台生成大纲
    def generate_outline_task():
        # 创建新的数据库会话
        from database import SessionLocal, User as DBUser
        task_db = SessionLocal()
        try:
            # 重新获取任务对象
            current_task = task_db.query(DBGenerationTask).filter(DBGenerationTask.id == task.id).first()
            if not current_task:
                return
            
            # 重新获取用户对象
            task_user = task_db.query(DBUser).filter(DBUser.id == current_task.user_id).first()
            if not task_user:
                return
            
            ai_service = AIService(task_user)
            outline = ai_service.generate_outline(
                current_task.topic, current_task.platform_key, current_task.article_type,
                current_task.word_count, current_task.keywords
            )
            
            # 保存生成的大纲
            content = DBGeneratedContent(
                task_id=current_task.id,
                content_type=ContentType.outline,
                title=f"{current_task.topic} - 内容大纲",
                content=outline
            )
            task_db.add(content)
            
            # 更新任务状态
            current_task.status = TaskStatus.completed
            task_db.commit()
            
            # 记录使用统计
            usage = UsageStatistic(
                user_id=task_user.id,
                action_type='generate',
                platform=current_task.platform_key,
                article_type=current_task.article_type,
                tokens_used=len(outline) // 4
            )
            task_db.add(usage)
            task_db.commit()
            
        except Exception as e:
            print(f"❌ 大纲生成任务执行失败: {str(e)}")
            import traceback
            traceback.print_exc()
            # 重新获取任务对象并更新状态
            current_task = task_db.query(DBGenerationTask).filter(DBGenerationTask.id == task.id).first()
            if current_task:
                current_task.status = TaskStatus.failed
                task_db.commit()
        finally:
            task_db.close()
    
    background_tasks.add_task(generate_outline_task)
    
    return APIResponse(
        success=True,
        message="大纲生成任务已启动",
        data={"task_id": task.id}
    )

@app.post("/api/generate/content", response_model=APIResponse)
def generate_content(task_data: GenerationTaskCreate, background_tasks: BackgroundTasks, current_user: User = Depends(get_current_user), db: Session = Depends(get_db)):
    """生成完整内容"""
    # 获取平台配置
    platform = db.query(DBPlatform).filter(
        DBPlatform.user_id == current_user.id,
        DBPlatform.platform_key == task_data.platform_key
    ).first()
    
    style = platform.style if platform else "professional"
    
    # 创建生成任务 - 使用数据库模型
    task = DBGenerationTask(
        user_id=current_user.id,
        topic=task_data.topic,
        platform_key=task_data.platform_key,
        article_type=task_data.article_type,
        word_count=task_data.word_count,
        keywords=task_data.keywords,
        target_audience=task_data.target_audience,
        special_requirements=task_data.special_requirements,
        generate_options=task_data.generate_options,
        status='pending'
    )
    db.add(task)
    db.commit()
    db.refresh(task)
    
    # 后台生成内容
    def generate_content_task():
        # 创建新的数据库会话
        from database import SessionLocal, User as DBUser
        task_db = SessionLocal()
        try:
            # 重新获取任务对象
            current_task = task_db.query(DBGenerationTask).filter(DBGenerationTask.id == task.id).first()
            if not current_task:
                return
            
            # 重新获取用户对象
            task_user = task_db.query(DBUser).filter(DBUser.id == current_task.user_id).first()
            if not task_user:
                return
            
            ai_service = AIService(task_user)
            content_text = ai_service.generate_content(
                current_task.topic, current_task.platform_key, current_task.article_type,
                current_task.word_count, current_task.keywords, current_task.target_audience,
                current_task.special_requirements, style
            )
            
            # 保存生成的内容
            content = DBGeneratedContent(
                task_id=current_task.id,
                content_type=ContentType.content,
                title=f"{current_task.topic}",
                content=content_text
            )
            task_db.add(content)
            task_db.commit()
            task_db.refresh(content)
            
            # 进行SEO分析
            seo_analysis = ai_service.analyze_seo(content_text, current_task.keywords)
            if not seo_analysis.get('error'):
                seo_record = SEOAnalysis(
                    content_id=content.id,
                    readability_score=seo_analysis.get('readability_score'),
                    keyword_density=seo_analysis.get('keyword_density'),
                    uniqueness_score=seo_analysis.get('uniqueness_score'),
                    seo_score=seo_analysis.get('seo_score'),
                    interaction_potential=seo_analysis.get('interaction_potential'),
                    suggestions=seo_analysis.get('suggestions')
                )
                task_db.add(seo_record)
            
            # 更新任务状态
            current_task.status = TaskStatus.completed
            task_db.commit()
            
            # 记录使用统计
            usage = UsageStatistic(
                user_id=task_user.id,
                action_type='generate',
                platform=current_task.platform_key,
                article_type=current_task.article_type,
                tokens_used=len(content_text) // 4
            )
            task_db.add(usage)
            task_db.commit()
            
        except Exception as e:
            print(f"❌ 内容生成任务执行失败: {str(e)}")
            import traceback
            traceback.print_exc()
            # 重新获取任务对象并更新状态
            current_task = task_db.query(DBGenerationTask).filter(DBGenerationTask.id == task.id).first()
            if current_task:
                current_task.status = TaskStatus.failed
                task_db.commit()
        finally:
            task_db.close()
    
    # 直接执行内容生成任务（同步执行）
    try:
        print(f"🚀 开始执行任务 {task.id} 的内容生成...")
        generate_content_task()
        print(f"✅ 任务 {task.id} 执行完成")
        return APIResponse(
            success=True,
            message="内容生成完成",
            data={"task_id": task.id}
        )
    except Exception as e:
        print(f"❌ 任务 {task.id} 执行失败: {str(e)}")
        return APIResponse(
            success=False,
            message=f"内容生成失败: {str(e)}",
            data={"task_id": task.id}
        )

# 任务和内容管理路由
@app.get("/api/tasks", response_model=APIResponse)
def get_tasks(page: int = 1, page_size: int = 10, current_user: User = Depends(get_current_user), db: Session = Depends(get_db)):
    """获取生成任务列表"""
    offset = (page - 1) * page_size
    tasks = db.query(DBGenerationTask).filter(
        DBGenerationTask.user_id == current_user.id
    ).offset(offset).limit(page_size).all()
    
    total = db.query(DBGenerationTask).filter(
        DBGenerationTask.user_id == current_user.id
    ).count()
    
    return PaginatedResponse(
        success=True,
        message="获取成功",
        data=[{
            "id": task.id,
            "topic": task.topic,
            "platform_key": task.platform_key,
            "article_type": task.article_type,
            "status": task.status,
            "created_at": task.created_at.isoformat()
        } for task in tasks],
        total=total,
        page=page,
        page_size=page_size,
        total_pages=(total + page_size - 1) // page_size
    )

@app.get("/api/tasks/{task_id}/content", response_model=APIResponse)
def get_task_content(task_id: int, current_user: User = Depends(get_current_user), db: Session = Depends(get_db)):
    """获取任务生成的内容"""
    task = db.query(DBGenerationTask).filter(
        DBGenerationTask.id == task_id,
        DBGenerationTask.user_id == current_user.id
    ).first()
    
    if not task:
        raise HTTPException(status_code=404, detail="任务不存在")
    
    contents = db.query(DBGeneratedContent).filter(
        DBGeneratedContent.task_id == task_id
    ).all()
    
    return APIResponse(
        success=True,
        message="获取成功",
        data={
            "task": {
                "id": task.id,
                "topic": task.topic,
                "platform_key": task.platform_key,
                "article_type": task.article_type,
                "status": task.status,
                "created_at": task.created_at.isoformat()
            },
            "contents": [{
                "id": content.id,
                "content_type": content.content_type,
                "title": content.title,
                "content": content.content,
                "created_at": content.created_at.isoformat()
            } for content in contents]
        }
    )

# 关键词分析路由
@app.post("/api/analyze/keywords", response_model=APIResponse)
def analyze_keywords(keywords: str, topic: Optional[str] = None, platform: Optional[str] = None, current_user: User = Depends(get_current_user), db: Session = Depends(get_db)):
    """关键词分析"""
    try:
        ai_service = AIService(current_user)
        analysis_result = ai_service.analyze_keywords(keywords, topic, platform)
        
        # 保存分析结果
        keyword_analysis = KeywordAnalysis(
            user_id=current_user.id,
            keywords=keywords,
            topic=topic,
            platform=platform,
            analysis_result=analysis_result
        )
        db.add(keyword_analysis)
        db.commit()
        
        # 记录使用统计
        usage = UsageStatistic(
            user_id=current_user.id,
            action_type=ActionType.analyze,
            platform=platform,
            tokens_used=len(keywords) // 4
        )
        db.add(usage)
        db.commit()
        
        return APIResponse(
            success=True,
            message="关键词分析完成",
            data=analysis_result
        )
    except Exception as e:
        return APIResponse(
            success=False,
            message=f"分析失败: {str(e)}"
        )

# 内容优化路由
@app.post("/api/optimize/{content_id}", response_model=APIResponse)
def optimize_content(content_id: int, optimization_type: OptimizationType, target_keywords: Optional[str] = None, current_user: User = Depends(get_current_user), db: Session = Depends(get_db)):
    """内容优化"""
    # 获取内容
    content = db.query(DBGeneratedContent).join(DBGenerationTask).filter(
        DBGeneratedContent.id == content_id,
        DBGenerationTask.user_id == current_user.id
    ).first()
    
    if not content:
        raise HTTPException(status_code=404, detail="内容不存在")
    
    try:
        ai_service = AIService(current_user)
        optimized_content = ai_service.optimize_content(
            content.content, optimization_type.value, target_keywords
        )
        
        # 保存优化记录
        optimization = ContentOptimization(
            content_id=content_id,
            optimization_type=optimization_type,
            original_content=content.content,
            optimized_content=optimized_content,
            optimization_notes=f"使用{optimization_type.value}优化"
        )
        db.add(optimization)
        db.commit()
        
        # 记录使用统计
        usage = UsageStatistic(
            user_id=current_user.id,
            action_type=ActionType.optimize,
            tokens_used=len(optimized_content) // 4
        )
        db.add(usage)
        db.commit()
        
        return APIResponse(
            success=True,
            message="内容优化完成",
            data={
                "original_content": content.content,
                "optimized_content": optimized_content,
                "optimization_type": optimization_type.value
            }
        )
    except Exception as e:
        return APIResponse(
            success=False,
            message=f"优化失败: {str(e)}"
        )

# 统计信息路由
@app.get("/api/statistics", response_model=APIResponse)
def get_statistics(current_user: User = Depends(get_current_user), db: Session = Depends(get_db)):
    """获取使用统计"""
    # 总任务数
    total_tasks = db.query(DBGenerationTask).filter(
        DBGenerationTask.user_id == current_user.id
    ).count()
    
    # 完成任务数
    completed_tasks = db.query(DBGenerationTask).filter(
        DBGenerationTask.user_id == current_user.id,
        DBGenerationTask.status == TaskStatus.completed
    ).count()
    
    # 总内容数
    total_contents = db.query(DBGeneratedContent).join(DBGenerationTask).filter(
        DBGenerationTask.user_id == current_user.id
    ).count()
    
    # 总token使用量
    total_tokens = db.query(UsageStatistic).filter(
        UsageStatistic.user_id == current_user.id
    ).with_entities(db.func.sum(UsageStatistic.tokens_used)).scalar() or 0
    
    return APIResponse(
        success=True,
        message="获取成功",
        data={
            "total_tasks": total_tasks,
            "completed_tasks": completed_tasks,
            "total_contents": total_contents,
            "total_tokens": total_tokens,
            "success_rate": round(completed_tasks / total_tasks * 100, 2) if total_tasks > 0 else 0
        }
    )

if __name__ == "__main__":
    uvicorn.run(app, host="0.0.0.0", port=8000)