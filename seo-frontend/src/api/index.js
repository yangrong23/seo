import axios from 'axios'
import { ElMessage } from 'element-plus'
import { useSettingsStore } from '@/stores'

// 创建axios实例
const api = axios.create({
  timeout: 60000,
  headers: {
    'Content-Type': 'application/json'
  }
})

// 请求拦截器
api.interceptors.request.use(
  (config) => {
    const settingsStore = useSettingsStore()
    
    // 如果是后端API请求
    if (config.baseURL === 'http://localhost:8000' || config.url?.startsWith('/api/')) {
      const token = localStorage.getItem('access_token')
      if (token) {
        config.headers.Authorization = `Bearer ${token}`
      }
    }
    // 如果是OpenAI API请求
    else if (config.url && config.url.includes('/chat/completions')) {
      const { apiSettings } = settingsStore
      
      if (!apiSettings.openaiKey) {
        throw new Error('请先配置API Key')
      }
      
      // 根据模型类型设置基础URL
      if (apiSettings.model && apiSettings.model.startsWith('deepseek')) {
        // DeepSeek模型使用DeepSeek API
        config.baseURL = 'https://api.deepseek.com/v1'
      } else if (apiSettings.baseUrl) {
        // 其他模型使用配置的URL
        config.baseURL = apiSettings.baseUrl
      }
      
      // 设置API密钥
      config.headers.Authorization = `Bearer ${apiSettings.openaiKey}`
      
      // 设置超时时间
      if (apiSettings.timeout) {
        config.timeout = apiSettings.timeout * 1000
      }
    }
    
    return config
  },
  (error) => {
    return Promise.reject(error)
  }
)

// 响应拦截器
api.interceptors.response.use(
  (response) => {
    return response.data
  },
  (error) => {
    let message = '请求失败'
    
    if (error.response) {
      const { status, data } = error.response
      
      switch (status) {
        case 400:
          message = data?.error?.message || '请求参数错误'
          break
        case 401:
          message = 'API密钥无效或已过期'
          break
        case 403:
          message = '没有权限访问此资源'
          break
        case 404:
          message = '请求的资源不存在'
          break
        case 429:
          message = '请求过于频繁，请稍后再试'
          break
        case 500:
          message = '服务器内部错误'
          break
        default:
          message = data?.error?.message || `请求失败 (${status})`
      }
    } else if (error.request) {
      message = '网络连接失败，请检查网络设置'
    } else {
      message = error.message || '未知错误'
    }
    
    ElMessage.error(message)
    return Promise.reject(error)
  }
)

// SEO内容生成API
export const seoApi = {
  // 生成SEO策略
  async generateStrategy(params) {
    const { topic, platform, targetAudience, keywords, companyInfo } = params
    
    const prompt = `作为一名专业的SEO策略师，请为以下内容制定详细的SEO策略：

主题：${topic}
目标平台：${platform}
目标受众：${targetAudience}
关键词：${keywords}
公司信息：${companyInfo?.name || ''}

请提供：
1. 关键词分析和布局策略
2. 内容结构建议
3. SEO优化要点
4. 竞争对手分析
5. 预期效果评估

请用中文回答，内容要专业且实用。`
    
    return api.post('/chat/completions', {
      model: 'gpt-4',
      messages: [
        {
          role: 'system',
          content: '你是一名专业的SEO策略师和内容营销专家，擅长为不同平台制定有效的SEO策略。'
        },
        {
          role: 'user',
          content: prompt
        }
      ],
      temperature: 0.7,
      max_tokens: 2000
    })
  },
  
  // 生成内容大纲
  async generateOutline(params) {
    const { topic, platform, articleType, wordCount, keywords, targetAudience, companyInfo } = params
    
    const prompt = `请为以下内容创建详细的文章大纲：

主题：${topic}
平台：${platform}
文章类型：${articleType}
目标字数：${wordCount}
关键词：${keywords}
目标受众：${targetAudience}
公司：${companyInfo?.name || ''}

请提供：
1. 吸引人的标题建议（3-5个选项）
2. 详细的内容大纲（包含各级标题）
3. 每个部分的关键点
4. SEO关键词分布建议
5. 内容亮点和差异化要素

请确保大纲逻辑清晰，适合${platform}平台的特点。`
    
    return api.post('/chat/completions', {
      model: 'gpt-4',
      messages: [
        {
          role: 'system',
          content: '你是一名专业的内容策划师，擅长为不同平台创建高质量的内容大纲。'
        },
        {
          role: 'user',
          content: prompt
        }
      ],
      temperature: 0.8,
      max_tokens: 1500
    })
  },
  
  // 生成完整内容
  async generateContent(params) {
    const { topic, platform, articleType, wordCount, keywords, targetAudience, specialRequirements, companyInfo } = params
    
    const companyDesc = companyInfo ? `
公司信息：
- 公司名称：${companyInfo.name}
- 公司描述：${companyInfo.description}
- 业务范围：${companyInfo.business}
- 联系方式：${companyInfo.phone}，${companyInfo.email}
- 公司地址：${companyInfo.address}
- 官网：${companyInfo.website}` : ''
    
    const prompt = `请创作一篇高质量的${articleType}文章：

主题：${topic}
目标平台：${platform}
目标字数：${wordCount}字
关键词：${keywords}
目标受众：${targetAudience}
特殊要求：${specialRequirements || '无'}${companyDesc}

要求：
1. 内容原创且有价值
2. 结构清晰，逻辑性强
3. 自然融入关键词，符合SEO要求
4. 适合${platform}平台的风格和特点
5. 包含引人入胜的开头和有力的结尾
6. 如果涉及公司信息，请自然地融入相关内容
7. 字数控制在${wordCount}字左右

请直接输出完整的文章内容，使用Markdown格式。`
    
    return api.post('/chat/completions', {
      model: 'gpt-4',
      messages: [
        {
          role: 'system',
          content: '你是一名专业的内容创作者和SEO专家，擅长为不同平台创作高质量、符合SEO要求的原创内容。'
        },
        {
          role: 'user',
          content: prompt
        }
      ],
      temperature: 0.8,
      max_tokens: Math.min(4000, Math.ceil(wordCount * 1.5))
    })
  },
  
  // 优化现有内容
  async optimizeContent(content, requirements) {
    const prompt = `请优化以下内容：

原内容：
${content}

优化要求：
${requirements}

请提供优化后的内容，确保：
1. 保持原意不变
2. 提升可读性和吸引力
3. 优化SEO效果
4. 符合平台特点

请直接输出优化后的内容。`
    
    return api.post('/chat/completions', {
      model: 'gpt-4',
      messages: [
        {
          role: 'system',
          content: '你是一名专业的内容编辑和SEO优化专家。'
        },
        {
          role: 'user',
          content: prompt
        }
      ],
      temperature: 0.7,
      max_tokens: 3000
    })
  },
  
  // 关键词分析
  async analyzeKeywords(keywords, topic, platform) {
    const prompt = `请分析以下关键词的SEO价值：

关键词：${keywords}
主题：${topic}
目标平台：${platform}

请提供：
1. 关键词竞争度分析
2. 搜索意图分析
3. 相关长尾关键词建议
4. 关键词布局策略
5. 内容优化建议

请用专业且易懂的方式回答。`
    
    return api.post('/chat/completions', {
      model: 'gpt-4',
      messages: [
        {
          role: 'system',
          content: '你是一名专业的SEO关键词分析师。'
        },
        {
          role: 'user',
          content: prompt
        }
      ],
      temperature: 0.6,
      max_tokens: 1500
    })
  }
}

// 工具函数
export const utils = {
  // 检查API配置
  checkApiConfig() {
    const settingsStore = useSettingsStore()
    const { apiSettings } = settingsStore
    
    if (!apiSettings.openaiKey) {
      ElMessage.warning('请先配置OpenAI API密钥')
      return false
    }
    
    if (!apiSettings.baseUrl) {
      ElMessage.warning('请先配置API基础URL')
      return false
    }
    
    return true
  },
  
  // 格式化错误信息
  formatError(error) {
    if (error.response?.data?.error?.message) {
      return error.response.data.error.message
    }
    return error.message || '未知错误'
  },
  
  // 计算预估token数
  estimateTokens(text) {
    // 简单估算：中文字符约等于1.5个token，英文单词约等于1.3个token
    const chineseChars = (text.match(/[\u4e00-\u9fa5]/g) || []).length
    const englishWords = (text.match(/[a-zA-Z]+/g) || []).length
    return Math.ceil(chineseChars * 1.5 + englishWords * 1.3)
  },
  
  // 验证内容长度
  validateContentLength(content, targetLength) {
    const actualLength = content.length
    const tolerance = 0.2 // 20%的容差
    const minLength = targetLength * (1 - tolerance)
    const maxLength = targetLength * (1 + tolerance)
    
    return {
      isValid: actualLength >= minLength && actualLength <= maxLength,
      actualLength,
      targetLength,
      difference: actualLength - targetLength
    }
  }
}

// 后端API调用
export const backendApi = {
  // 更新用户配置
  async updateProfile(profileData) {
    return api.put('/api/user/profile', profileData, {
      baseURL: 'http://localhost:8000'
    })
  },

  // 获取用户配置
  async getProfile() {
    return api.get('/api/user/profile', {
      baseURL: 'http://localhost:8000'
    })
  },

  // 创建/更新公司信息
  async saveCompanyInfo(companyData) {
    return api.post('/api/company', companyData, {
      baseURL: 'http://localhost:8000'
    })
  },

  // 获取公司信息
  async getCompanyInfo() {
    return api.get('/api/company', {
      baseURL: 'http://localhost:8000'
    })
  },

  // 生成内容策略
  async generateStrategy(taskData) {
    return api.post('/api/generate/strategy', taskData, {
      baseURL: 'http://localhost:8000'
    })
  },

  // 生成内容大纲
  async generateOutline(taskData) {
    return api.post('/api/generate/outline', taskData, {
      baseURL: 'http://localhost:8000'
    })
  },

  // 生成完整内容
  async generateContent(taskData) {
    return api.post('/api/generate/content', taskData, {
      baseURL: 'http://localhost:8000'
    })
  },

  // 获取任务列表
  async getTasks(page = 1, pageSize = 10) {
    return api.get(`/api/tasks?page=${page}&page_size=${pageSize}`, {
      baseURL: 'http://localhost:8000'
    })
  },

  // 获取任务内容
  async getTaskContent(taskId) {
    return api.get(`/api/tasks/${taskId}/content`, {
      baseURL: 'http://localhost:8000'
    })
  },

  // 获取平台列表
  async getPlatforms() {
    return api.get('/api/platforms', {
      baseURL: 'http://localhost:8000'
    })
  },

  // 创建平台
  async createPlatform(platformData) {
    return api.post('/api/platforms', platformData, {
      baseURL: 'http://localhost:8000'
    })
  },

  // 更新平台
  async updatePlatform(platformId, platformData) {
    return api.put(`/api/platforms/${platformId}`, platformData, {
      baseURL: 'http://localhost:8000'
    })
  },

  // 用户登录
  async login(username, password) {
    return api.post('/api/auth/login', null, {
      baseURL: 'http://localhost:8000',
      params: {
        username: username,
        password: password
      }
    })
  },

  // 用户注册
  async register(userData) {
    return api.post('/api/auth/register', userData, {
      baseURL: 'http://localhost:8000'
    })
  }
}

export default api