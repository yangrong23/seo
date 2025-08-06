# SEO内容生成器 - 后端API服务

基于FastAPI构建的SEO内容生成器后端服务，支持OpenAI和DeepSeek模型，提供完整的内容生成、优化和管理功能。

## 🚀 功能特性

### 🔐 用户认证
- JWT令牌认证
- 用户注册/登录
- 密码加密存储
- API密钥管理

### 🤖 AI模型支持
- **OpenAI**: GPT-4, GPT-4 Turbo, GPT-3.5 Turbo
- **DeepSeek**: DeepSeek Chat, DeepSeek Coder
- 自动API端点切换
- 模型配置管理

### 📝 内容生成
- **策略生成**: 目标受众分析、关键词策略
- **大纲生成**: 结构化内容大纲
- **内容生成**: 完整文章内容
- **多平台适配**: 小红书、微信公众号、微博、知乎

### 🔍 SEO优化
- 关键词分析
- SEO评分
- 内容优化建议
- 可读性分析

### 📊 数据管理
- 生成任务管理
- 内容历史记录
- 使用统计分析
- 模板管理

## 🛠 技术栈

- **框架**: FastAPI
- **数据库**: MySQL
- **ORM**: SQLAlchemy
- **认证**: JWT + Passlib
- **AI服务**: OpenAI API, DeepSeek API
- **文档**: Swagger/OpenAPI

## 📋 环境要求

- Python 3.8+
- MySQL 5.7+
- pip

## 🔧 安装配置

### 1. 克隆项目
```bash
cd backend
```

### 2. 安装依赖
```bash
pip install -r requirements.txt
```

### 3. 配置环境变量
```bash
cp .env.example .env
```

编辑 `.env` 文件：
```env
# 数据库配置
DATABASE_URL=mysql://root:password@localhost:3306/seo_generator

# JWT密钥（生产环境请更换）
SECRET_KEY=your-secret-key-here-please-change-this-in-production

# API配置（可选，用户可在界面配置）
OPENAI_API_KEY=your-openai-api-key
DEEPSEEK_API_KEY=your-deepseek-api-key

# 服务器配置
HOST=0.0.0.0
PORT=8000
DEBUG=True

# CORS配置
ALLOWED_ORIGINS=http://localhost:3000,http://127.0.0.1:3000
```

### 4. 初始化数据库
```bash
python init_db.py
```

### 5. 启动服务
```bash
python start.py
```

## 📚 API文档

启动服务后，访问以下地址查看API文档：

- **Swagger UI**: http://localhost:8000/docs
- **ReDoc**: http://localhost:8000/redoc

## 🔗 主要API端点

### 认证相关
- `POST /api/auth/register` - 用户注册
- `POST /api/auth/login` - 用户登录

### 用户管理
- `GET /api/user/profile` - 获取用户资料
- `PUT /api/user/profile` - 更新用户资料
- `POST /api/user/test-api` - 测试API连接

### 公司信息
- `GET /api/company` - 获取公司信息
- `POST /api/company` - 创建/更新公司信息

### 平台配置
- `GET /api/platforms` - 获取平台配置
- `POST /api/platforms` - 创建平台配置
- `PUT /api/platforms/{id}` - 更新平台配置

### 内容生成
- `POST /api/generate/strategy` - 生成内容策略
- `POST /api/generate/outline` - 生成内容大纲
- `POST /api/generate/content` - 生成完整内容

### 任务管理
- `GET /api/tasks` - 获取生成任务列表
- `GET /api/tasks/{id}/content` - 获取任务内容

### 分析优化
- `POST /api/analyze/keywords` - 关键词分析
- `POST /api/optimize/{content_id}` - 内容优化

### 统计信息
- `GET /api/statistics` - 获取使用统计

## 🗄 数据库结构

### 核心表
- `users` - 用户信息
- `company_info` - 公司信息
- `platforms` - 平台配置
- `article_types` - 文章类型
- `generation_tasks` - 生成任务
- `generated_content` - 生成内容
- `seo_analysis` - SEO分析
- `content_templates` - 内容模板
- `keyword_analysis` - 关键词分析
- `content_optimizations` - 内容优化记录
- `usage_statistics` - 使用统计

## 🔒 安全特性

- JWT令牌认证
- 密码BCrypt加密
- API密钥安全存储
- CORS跨域保护
- SQL注入防护
- 输入数据验证

## 🚦 开发模式

开发模式下，服务会自动重载代码变更：
```bash
DEBUG=True python start.py
```

## 🐳 Docker部署（可选）

创建 `Dockerfile`：
```dockerfile
FROM python:3.9-slim

WORKDIR /app
COPY requirements.txt .
RUN pip install -r requirements.txt

COPY . .
EXPOSE 8000

CMD ["python", "start.py"]
```

构建和运行：
```bash
docker build -t seo-backend .
docker run -p 8000:8000 seo-backend
```

## 🔧 故障排除

### 数据库连接问题
1. 确认MySQL服务已启动
2. 检查数据库连接参数
3. 确认数据库用户权限

### API密钥问题
1. 检查API密钥格式
2. 确认API额度充足
3. 验证网络连接

### 依赖安装问题
```bash
# 升级pip
pip install --upgrade pip

# 清理缓存
pip cache purge

# 重新安装
pip install -r requirements.txt --force-reinstall
```

## 📝 开发说明

### 添加新的AI模型
1. 在 `ai_service.py` 中添加模型支持
2. 更新前端模型选项
3. 测试API连接

### 添加新的内容类型
1. 在数据库中添加文章类型
2. 更新生成逻辑
3. 测试生成效果

## 📞 技术支持

如有问题，请联系：
- 邮箱：suxiaobei@geekdance.cn
- 电话：182-9280-8250

## 📄 许可证

本项目为深圳极客跳动信息技术有限责任公司专有项目。