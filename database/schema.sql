-- SEO内容生成器数据库表结构
-- 适用于MySQL数据库

-- 创建数据库
CREATE DATABASE IF NOT EXISTS seo_generator CHARACTER SET utf8mb4 COLLATE utf8mb4_unicode_ci;
USE seo_generator;

-- 用户表
CREATE TABLE users (
    id INT PRIMARY KEY AUTO_INCREMENT,
    username VARCHAR(50) UNIQUE NOT NULL,
    email VARCHAR(100) UNIQUE NOT NULL,
    password_hash VARCHAR(255) NOT NULL,
    api_key VARCHAR(255),
    api_provider ENUM('openai', 'deepseek') DEFAULT 'openai',
    api_model VARCHAR(50) DEFAULT 'gpt-4',
    api_base_url VARCHAR(255) DEFAULT 'https://api.openai.com/v1',
    created_at TIMESTAMP DEFAULT CURRENT_TIMESTAMP,
    updated_at TIMESTAMP DEFAULT CURRENT_TIMESTAMP ON UPDATE CURRENT_TIMESTAMP
);

-- 公司信息表
CREATE TABLE company_info (
    id INT PRIMARY KEY AUTO_INCREMENT,
    user_id INT NOT NULL,
    name VARCHAR(200) NOT NULL,
    description TEXT,
    phone VARCHAR(20),
    email VARCHAR(100),
    address TEXT,
    website VARCHAR(255),
    business TEXT,
    created_at TIMESTAMP DEFAULT CURRENT_TIMESTAMP,
    updated_at TIMESTAMP DEFAULT CURRENT_TIMESTAMP ON UPDATE CURRENT_TIMESTAMP,
    FOREIGN KEY (user_id) REFERENCES users(id) ON DELETE CASCADE
);

-- 平台配置表
CREATE TABLE platforms (
    id INT PRIMARY KEY AUTO_INCREMENT,
    user_id INT NOT NULL,
    platform_key VARCHAR(50) NOT NULL,
    platform_name VARCHAR(100) NOT NULL,
    description TEXT,
    enabled BOOLEAN DEFAULT TRUE,
    min_words INT DEFAULT 500,
    max_words INT DEFAULT 3000,
    style ENUM('professional', 'casual', 'analytical', 'concise') DEFAULT 'professional',
    created_at TIMESTAMP DEFAULT CURRENT_TIMESTAMP,
    updated_at TIMESTAMP DEFAULT CURRENT_TIMESTAMP ON UPDATE CURRENT_TIMESTAMP,
    FOREIGN KEY (user_id) REFERENCES users(id) ON DELETE CASCADE,
    UNIQUE KEY unique_user_platform (user_id, platform_key)
);

-- 文章类型表
CREATE TABLE article_types (
    id INT PRIMARY KEY AUTO_INCREMENT,
    type_key VARCHAR(50) UNIQUE NOT NULL,
    type_name VARCHAR(100) NOT NULL,
    description TEXT,
    created_at TIMESTAMP DEFAULT CURRENT_TIMESTAMP
);

-- 插入默认文章类型
INSERT INTO article_types (type_key, type_name, description) VALUES
('expertise', '专业输出', '技术干货、行业洞察、问题解决指南'),
('case_study', '客户案例', '成功故事、合作历程、成果展示'),
('comparison', '测评对比', '产品对比、方案比较、技术选型分析'),
('trend_analysis', '趋势分析', '行业趋势、技术发展、市场洞察');

-- 内容生成任务表
CREATE TABLE generation_tasks (
    id INT PRIMARY KEY AUTO_INCREMENT,
    user_id INT NOT NULL,
    topic VARCHAR(500) NOT NULL,
    platform_key VARCHAR(50) NOT NULL,
    article_type VARCHAR(50) NOT NULL,
    word_count INT DEFAULT 1500,
    keywords TEXT,
    target_audience TEXT,
    special_requirements TEXT,
    generate_options JSON,
    status ENUM('pending', 'processing', 'completed', 'failed') DEFAULT 'pending',
    created_at TIMESTAMP DEFAULT CURRENT_TIMESTAMP,
    updated_at TIMESTAMP DEFAULT CURRENT_TIMESTAMP ON UPDATE CURRENT_TIMESTAMP,
    FOREIGN KEY (user_id) REFERENCES users(id) ON DELETE CASCADE
);

-- 生成内容表
CREATE TABLE generated_content (
    id INT PRIMARY KEY AUTO_INCREMENT,
    task_id INT NOT NULL,
    content_type ENUM('strategy', 'outline', 'content') NOT NULL,
    title VARCHAR(500),
    content LONGTEXT NOT NULL,
    seo_metadata JSON,
    quality_score JSON,
    created_at TIMESTAMP DEFAULT CURRENT_TIMESTAMP,
    FOREIGN KEY (task_id) REFERENCES generation_tasks(id) ON DELETE CASCADE
);

-- SEO分析结果表
CREATE TABLE seo_analysis (
    id INT PRIMARY KEY AUTO_INCREMENT,
    content_id INT NOT NULL,
    readability_score DECIMAL(5,2),
    keyword_density DECIMAL(5,2),
    uniqueness_score DECIMAL(5,2),
    seo_score DECIMAL(5,2),
    interaction_potential DECIMAL(5,2),
    suggestions JSON,
    created_at TIMESTAMP DEFAULT CURRENT_TIMESTAMP,
    FOREIGN KEY (content_id) REFERENCES generated_content(id) ON DELETE CASCADE
);

-- 内容模板表
CREATE TABLE content_templates (
    id INT PRIMARY KEY AUTO_INCREMENT,
    user_id INT NOT NULL,
    template_name VARCHAR(200) NOT NULL,
    platform_key VARCHAR(50) NOT NULL,
    article_type VARCHAR(50) NOT NULL,
    template_content JSON NOT NULL,
    is_public BOOLEAN DEFAULT FALSE,
    usage_count INT DEFAULT 0,
    created_at TIMESTAMP DEFAULT CURRENT_TIMESTAMP,
    updated_at TIMESTAMP DEFAULT CURRENT_TIMESTAMP ON UPDATE CURRENT_TIMESTAMP,
    FOREIGN KEY (user_id) REFERENCES users(id) ON DELETE CASCADE
);

-- 关键词分析表
CREATE TABLE keyword_analysis (
    id INT PRIMARY KEY AUTO_INCREMENT,
    user_id INT NOT NULL,
    keywords TEXT NOT NULL,
    topic VARCHAR(500),
    platform VARCHAR(50),
    analysis_result JSON,
    created_at TIMESTAMP DEFAULT CURRENT_TIMESTAMP,
    FOREIGN KEY (user_id) REFERENCES users(id) ON DELETE CASCADE
);

-- 内容优化记录表
CREATE TABLE content_optimizations (
    id INT PRIMARY KEY AUTO_INCREMENT,
    content_id INT NOT NULL,
    optimization_type ENUM('seo', 'readability', 'interaction', 'professional') NOT NULL,
    original_content LONGTEXT,
    optimized_content LONGTEXT NOT NULL,
    optimization_notes TEXT,
    created_at TIMESTAMP DEFAULT CURRENT_TIMESTAMP,
    FOREIGN KEY (content_id) REFERENCES generated_content(id) ON DELETE CASCADE
);

-- 用户使用统计表
CREATE TABLE usage_statistics (
    id INT PRIMARY KEY AUTO_INCREMENT,
    user_id INT NOT NULL,
    action_type ENUM('generate', 'optimize', 'analyze', 'export') NOT NULL,
    platform VARCHAR(50),
    article_type VARCHAR(50),
    tokens_used INT DEFAULT 0,
    created_at TIMESTAMP DEFAULT CURRENT_TIMESTAMP,
    FOREIGN KEY (user_id) REFERENCES users(id) ON DELETE CASCADE
);

-- 创建索引以提高查询性能
CREATE INDEX idx_generation_tasks_user_status ON generation_tasks(user_id, status);
CREATE INDEX idx_generated_content_task_type ON generated_content(task_id, content_type);
CREATE INDEX idx_usage_statistics_user_date ON usage_statistics(user_id, created_at);
CREATE INDEX idx_content_templates_user_platform ON content_templates(user_id, platform_key);
CREATE INDEX idx_platforms_user_enabled ON platforms(user_id, enabled);