from pydantic import BaseModel, EmailStr
from typing import Optional, List, Dict, Any
from datetime import datetime
from enum import Enum

# 枚举类型
class APIProvider(str, Enum):
    openai = "openai"
    deepseek = "deepseek"

class ContentStyle(str, Enum):
    professional = "professional"
    casual = "casual"
    analytical = "analytical"
    concise = "concise"

class TaskStatus(str, Enum):
    pending = "pending"
    processing = "processing"
    completed = "completed"
    failed = "failed"

class ContentType(str, Enum):
    strategy = "strategy"
    outline = "outline"
    content = "content"

class OptimizationType(str, Enum):
    seo = "seo"
    readability = "readability"
    interaction = "interaction"
    professional = "professional"

class ActionType(str, Enum):
    generate = "generate"
    optimize = "optimize"
    analyze = "analyze"
    export = "export"

# 用户相关模型
class UserBase(BaseModel):
    username: str
    email: EmailStr
    api_key: Optional[str] = None
    api_provider: APIProvider = APIProvider.openai
    api_model: str = "gpt-4"
    api_base_url: str = "https://api.openai.com/v1"

class UserCreate(UserBase):
    password: str

class UserUpdate(BaseModel):
    username: Optional[str] = None
    email: Optional[EmailStr] = None
    api_key: Optional[str] = None
    api_provider: Optional[APIProvider] = None
    api_model: Optional[str] = None
    api_base_url: Optional[str] = None

class User(UserBase):
    id: int
    created_at: datetime
    updated_at: datetime
    
    class Config:
        from_attributes = True

# 公司信息模型
class CompanyInfoBase(BaseModel):
    name: str
    description: Optional[str] = None
    phone: Optional[str] = None
    email: Optional[str] = None
    address: Optional[str] = None
    website: Optional[str] = None
    business: Optional[str] = None

class CompanyInfoCreate(CompanyInfoBase):
    pass

class CompanyInfoUpdate(BaseModel):
    name: Optional[str] = None
    description: Optional[str] = None
    phone: Optional[str] = None
    email: Optional[str] = None
    address: Optional[str] = None
    website: Optional[str] = None
    business: Optional[str] = None

class CompanyInfo(CompanyInfoBase):
    id: int
    user_id: int
    created_at: datetime
    updated_at: datetime
    
    class Config:
        from_attributes = True

# 平台配置模型
class PlatformBase(BaseModel):
    platform_key: str
    platform_name: str
    description: Optional[str] = None
    enabled: bool = True
    min_words: int = 500
    max_words: int = 3000
    style: ContentStyle = ContentStyle.professional

class PlatformCreate(PlatformBase):
    pass

class PlatformUpdate(BaseModel):
    platform_name: Optional[str] = None
    description: Optional[str] = None
    enabled: Optional[bool] = None
    min_words: Optional[int] = None
    max_words: Optional[int] = None
    style: Optional[ContentStyle] = None

class Platform(PlatformBase):
    id: int
    user_id: int
    created_at: datetime
    updated_at: datetime
    
    class Config:
        from_attributes = True

# 文章类型模型
class ArticleType(BaseModel):
    id: int
    type_key: str
    type_name: str
    description: Optional[str] = None
    created_at: datetime
    
    class Config:
        from_attributes = True

# 生成任务模型
class GenerationTaskBase(BaseModel):
    topic: str
    platform_key: str
    article_type: str
    word_count: int = 1500
    keywords: Optional[str] = None
    target_audience: Optional[str] = None
    special_requirements: Optional[str] = None
    generate_options: Optional[Dict[str, Any]] = None

class GenerationTaskCreate(GenerationTaskBase):
    pass

class GenerationTaskUpdate(BaseModel):
    topic: Optional[str] = None
    platform_key: Optional[str] = None
    article_type: Optional[str] = None
    word_count: Optional[int] = None
    keywords: Optional[str] = None
    target_audience: Optional[str] = None
    special_requirements: Optional[str] = None
    generate_options: Optional[Dict[str, Any]] = None
    status: Optional[TaskStatus] = None

class GenerationTask(GenerationTaskBase):
    id: int
    user_id: int
    status: TaskStatus
    created_at: datetime
    updated_at: datetime
    
    class Config:
        from_attributes = True

# 生成内容模型
class GeneratedContentBase(BaseModel):
    content_type: ContentType
    title: Optional[str] = None
    content: str
    seo_metadata: Optional[Dict[str, Any]] = None
    quality_score: Optional[Dict[str, Any]] = None

class GeneratedContentCreate(GeneratedContentBase):
    task_id: int

class GeneratedContent(GeneratedContentBase):
    id: int
    task_id: int
    created_at: datetime
    
    class Config:
        from_attributes = True

# SEO分析模型
class SEOAnalysisBase(BaseModel):
    readability_score: Optional[float] = None
    keyword_density: Optional[float] = None
    uniqueness_score: Optional[float] = None
    seo_score: Optional[float] = None
    interaction_potential: Optional[float] = None
    suggestions: Optional[Dict[str, Any]] = None

class SEOAnalysisCreate(SEOAnalysisBase):
    content_id: int

class SEOAnalysis(SEOAnalysisBase):
    id: int
    content_id: int
    created_at: datetime
    
    class Config:
        from_attributes = True

# 内容模板模型
class ContentTemplateBase(BaseModel):
    template_name: str
    platform_key: str
    article_type: str
    template_content: Dict[str, Any]
    is_public: bool = False

class ContentTemplateCreate(ContentTemplateBase):
    pass

class ContentTemplateUpdate(BaseModel):
    template_name: Optional[str] = None
    platform_key: Optional[str] = None
    article_type: Optional[str] = None
    template_content: Optional[Dict[str, Any]] = None
    is_public: Optional[bool] = None

class ContentTemplate(ContentTemplateBase):
    id: int
    user_id: int
    usage_count: int
    created_at: datetime
    updated_at: datetime
    
    class Config:
        from_attributes = True

# 关键词分析模型
class KeywordAnalysisBase(BaseModel):
    keywords: str
    topic: Optional[str] = None
    platform: Optional[str] = None
    analysis_result: Optional[Dict[str, Any]] = None

class KeywordAnalysisCreate(KeywordAnalysisBase):
    pass

class KeywordAnalysis(KeywordAnalysisBase):
    id: int
    user_id: int
    created_at: datetime
    
    class Config:
        from_attributes = True

# 内容优化模型
class ContentOptimizationBase(BaseModel):
    optimization_type: OptimizationType
    original_content: Optional[str] = None
    optimized_content: str
    optimization_notes: Optional[str] = None

class ContentOptimizationCreate(ContentOptimizationBase):
    content_id: int

class ContentOptimization(ContentOptimizationBase):
    id: int
    content_id: int
    created_at: datetime
    
    class Config:
        from_attributes = True

# 使用统计模型
class UsageStatisticBase(BaseModel):
    action_type: ActionType
    platform: Optional[str] = None
    article_type: Optional[str] = None
    tokens_used: int = 0

class UsageStatisticCreate(UsageStatisticBase):
    pass

class UsageStatistic(UsageStatisticBase):
    id: int
    user_id: int
    created_at: datetime
    
    class Config:
        from_attributes = True

# 认证相关模型
class Token(BaseModel):
    access_token: str
    token_type: str

class TokenData(BaseModel):
    username: Optional[str] = None

# API响应模型
class APIResponse(BaseModel):
    success: bool
    message: str
    data: Optional[Any] = None

class PaginatedResponse(BaseModel):
    success: bool
    message: str
    data: List[Any]
    total: int
    page: int
    page_size: int
    total_pages: int