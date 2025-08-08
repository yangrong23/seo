from sqlalchemy import create_engine, Column, Integer, String, Text, Boolean, DECIMAL, TIMESTAMP, Enum, JSON, ForeignKey
from sqlalchemy.ext.declarative import declarative_base
from sqlalchemy.orm import sessionmaker, relationship
from sqlalchemy.sql import func
import os
from dotenv import load_dotenv

load_dotenv()

# 数据库配置 - 使用SQLite
DATABASE_URL = os.getenv(
    "DATABASE_URL", 
    "sqlite:///./seo_generator.db"
)

engine = create_engine(DATABASE_URL, echo=False, connect_args={"check_same_thread": False})
SessionLocal = sessionmaker(autocommit=False, autoflush=False, bind=engine)
Base = declarative_base()

# 数据库模型定义
class User(Base):
    __tablename__ = "users"
    
    id = Column(Integer, primary_key=True, index=True)
    username = Column(String(50), unique=True, index=True, nullable=False)
    email = Column(String(100), unique=True, index=True, nullable=False)
    password_hash = Column(String(255), nullable=False)
    api_key = Column(String(255))
    api_provider = Column(Enum('openai', 'deepseek'), default='openai')
    api_model = Column(String(50), default='gpt-4')
    api_base_url = Column(String(255), default='https://api.openai.com/v1')
    created_at = Column(TIMESTAMP, server_default=func.now())
    updated_at = Column(TIMESTAMP, server_default=func.now(), onupdate=func.now())
    
    # 关系
    company_info = relationship("CompanyInfo", back_populates="user", cascade="all, delete-orphan")
    platforms = relationship("Platform", back_populates="user", cascade="all, delete-orphan")
    generation_tasks = relationship("GenerationTask", back_populates="user", cascade="all, delete-orphan")
    content_templates = relationship("ContentTemplate", back_populates="user", cascade="all, delete-orphan")
    keyword_analyses = relationship("KeywordAnalysis", back_populates="user", cascade="all, delete-orphan")
    usage_statistics = relationship("UsageStatistic", back_populates="user", cascade="all, delete-orphan")

class CompanyInfo(Base):
    __tablename__ = "company_info"
    
    id = Column(Integer, primary_key=True, index=True)
    user_id = Column(Integer, ForeignKey("users.id"), nullable=False)
    name = Column(String(200), nullable=False)
    description = Column(Text)
    phone = Column(String(20))
    email = Column(String(100))
    address = Column(Text)
    website = Column(String(255))
    business = Column(Text)
    created_at = Column(TIMESTAMP, server_default=func.now())
    updated_at = Column(TIMESTAMP, server_default=func.now(), onupdate=func.now())
    
    # 关系
    user = relationship("User", back_populates="company_info")

class Platform(Base):
    __tablename__ = "platforms"
    
    id = Column(Integer, primary_key=True, index=True)
    user_id = Column(Integer, ForeignKey("users.id"), nullable=False)
    platform_key = Column(String(50), nullable=False)
    platform_name = Column(String(100), nullable=False)
    description = Column(Text)
    enabled = Column(Boolean, default=True)
    min_words = Column(Integer, default=500)
    max_words = Column(Integer, default=3000)
    style = Column(Enum('professional', 'casual', 'analytical', 'concise'), default='professional')
    created_at = Column(TIMESTAMP, server_default=func.now())
    updated_at = Column(TIMESTAMP, server_default=func.now(), onupdate=func.now())
    
    # 关系
    user = relationship("User", back_populates="platforms")

class ArticleType(Base):
    __tablename__ = "article_types"
    
    id = Column(Integer, primary_key=True, index=True)
    type_key = Column(String(50), unique=True, nullable=False)
    type_name = Column(String(100), nullable=False)
    description = Column(Text)
    created_at = Column(TIMESTAMP, server_default=func.now())

class GenerationTask(Base):
    __tablename__ = "generation_tasks"
    
    id = Column(Integer, primary_key=True, index=True)
    user_id = Column(Integer, ForeignKey("users.id"), nullable=False)
    topic = Column(String(500), nullable=False)
    platform_key = Column(String(50), nullable=False)
    article_type = Column(String(50), nullable=False)
    word_count = Column(Integer, default=1500)
    keywords = Column(Text)
    target_audience = Column(Text)
    special_requirements = Column(Text)
    generate_options = Column(JSON)
    status = Column(Enum('pending', 'processing', 'completed', 'failed'), default='pending')
    created_at = Column(TIMESTAMP, server_default=func.now())
    updated_at = Column(TIMESTAMP, server_default=func.now(), onupdate=func.now())
    
    # 关系
    user = relationship("User", back_populates="generation_tasks")
    generated_content = relationship("GeneratedContent", back_populates="task", cascade="all, delete-orphan")

class GeneratedContent(Base):
    __tablename__ = "generated_content"
    
    id = Column(Integer, primary_key=True, index=True)
    task_id = Column(Integer, ForeignKey("generation_tasks.id"), nullable=False)
    content_type = Column(Enum('strategy', 'outline', 'content'), nullable=False)
    title = Column(String(500))
    content = Column(Text, nullable=False)
    seo_metadata = Column(JSON)
    quality_score = Column(JSON)
    created_at = Column(TIMESTAMP, server_default=func.now())
    
    # 关系
    task = relationship("GenerationTask", back_populates="generated_content")
    seo_analysis = relationship("SEOAnalysis", back_populates="content", cascade="all, delete-orphan")
    optimizations = relationship("ContentOptimization", back_populates="content", cascade="all, delete-orphan")

class SEOAnalysis(Base):
    __tablename__ = "seo_analysis"
    
    id = Column(Integer, primary_key=True, index=True)
    content_id = Column(Integer, ForeignKey("generated_content.id"), nullable=False)
    readability_score = Column(DECIMAL(5, 2))
    keyword_density = Column(DECIMAL(5, 2))
    uniqueness_score = Column(DECIMAL(5, 2))
    seo_score = Column(DECIMAL(5, 2))
    interaction_potential = Column(DECIMAL(5, 2))
    suggestions = Column(JSON)
    created_at = Column(TIMESTAMP, server_default=func.now())
    
    # 关系
    content = relationship("GeneratedContent", back_populates="seo_analysis")

class ContentTemplate(Base):
    __tablename__ = "content_templates"
    
    id = Column(Integer, primary_key=True, index=True)
    user_id = Column(Integer, ForeignKey("users.id"), nullable=False)
    template_name = Column(String(200), nullable=False)
    platform_key = Column(String(50), nullable=False)
    article_type = Column(String(50), nullable=False)
    template_content = Column(JSON, nullable=False)
    is_public = Column(Boolean, default=False)
    usage_count = Column(Integer, default=0)
    created_at = Column(TIMESTAMP, server_default=func.now())
    updated_at = Column(TIMESTAMP, server_default=func.now(), onupdate=func.now())
    
    # 关系
    user = relationship("User", back_populates="content_templates")

class KeywordAnalysis(Base):
    __tablename__ = "keyword_analysis"
    
    id = Column(Integer, primary_key=True, index=True)
    user_id = Column(Integer, ForeignKey("users.id"), nullable=False)
    keywords = Column(Text, nullable=False)
    topic = Column(String(500))
    platform = Column(String(50))
    analysis_result = Column(JSON)
    created_at = Column(TIMESTAMP, server_default=func.now())
    
    # 关系
    user = relationship("User", back_populates="keyword_analyses")

class ContentOptimization(Base):
    __tablename__ = "content_optimizations"
    
    id = Column(Integer, primary_key=True, index=True)
    content_id = Column(Integer, ForeignKey("generated_content.id"), nullable=False)
    optimization_type = Column(Enum('seo', 'readability', 'interaction', 'professional'), nullable=False)
    original_content = Column(Text)
    optimized_content = Column(Text, nullable=False)
    optimization_notes = Column(Text)
    created_at = Column(TIMESTAMP, server_default=func.now())
    
    # 关系
    content = relationship("GeneratedContent", back_populates="optimizations")

class UsageStatistic(Base):
    __tablename__ = "usage_statistics"
    
    id = Column(Integer, primary_key=True, index=True)
    user_id = Column(Integer, ForeignKey("users.id"), nullable=False)
    action_type = Column(Enum('generate', 'optimize', 'analyze', 'export'), nullable=False)
    platform = Column(String(50))
    article_type = Column(String(50))
    tokens_used = Column(Integer, default=0)
    created_at = Column(TIMESTAMP, server_default=func.now())
    
    # 关系
    user = relationship("User", back_populates="usage_statistics")

# 数据库依赖
def get_db():
    db = SessionLocal()
    try:
        yield db
    finally:
        db.close()

# 创建所有表
def create_tables():
    Base.metadata.create_all(bind=engine)