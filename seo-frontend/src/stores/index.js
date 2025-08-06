import { defineStore } from 'pinia'
import { ref, computed } from 'vue'

// 主应用状态管理
export const useAppStore = defineStore('app', () => {
  // 状态
  const loading = ref(false)
  const theme = ref('light')
  const language = ref('zh-CN')
  
  // 计算属性
  const isLoading = computed(() => loading.value)
  
  // 方法
  const setLoading = (value) => {
    loading.value = value
  }
  
  const setTheme = (value) => {
    theme.value = value
    localStorage.setItem('theme', value)
  }
  
  const setLanguage = (value) => {
    language.value = value
    localStorage.setItem('language', value)
  }
  
  // 初始化
  const init = () => {
    const savedTheme = localStorage.getItem('theme')
    const savedLanguage = localStorage.getItem('language')
    
    if (savedTheme) theme.value = savedTheme
    if (savedLanguage) language.value = savedLanguage
  }
  
  return {
    loading,
    theme,
    language,
    isLoading,
    setLoading,
    setTheme,
    setLanguage,
    init
  }
})

// 内容生成器状态管理
export const useGeneratorStore = defineStore('generator', () => {
  // 状态
  const currentForm = ref({
    topic: '',
    platform: '',
    articleType: '',
    wordCount: 1500,
    keywords: '',
    targetAudience: '',
    specialRequirements: '',
    generateOptions: ['strategy', 'outline', 'content']
  })
  
  const generationHistory = ref([])
  const templates = ref([])
  
  // 计算属性
  const hasHistory = computed(() => generationHistory.value.length > 0)
  const hasTemplates = computed(() => templates.value.length > 0)
  
  // 方法
  const updateForm = (formData) => {
    Object.assign(currentForm.value, formData)
  }
  
  const resetForm = () => {
    currentForm.value = {
      topic: '',
      platform: '',
      articleType: '',
      wordCount: 1500,
      keywords: '',
      targetAudience: '',
      specialRequirements: '',
      generateOptions: ['strategy', 'outline', 'content']
    }
  }
  
  const addToHistory = (item) => {
    const historyItem = {
      id: Date.now(),
      ...item,
      createTime: new Date().toISOString()
    }
    generationHistory.value.unshift(historyItem)
    saveHistory()
  }
  
  const removeFromHistory = (id) => {
    const index = generationHistory.value.findIndex(item => item.id === id)
    if (index > -1) {
      generationHistory.value.splice(index, 1)
      saveHistory()
    }
  }
  
  const clearHistory = () => {
    generationHistory.value = []
    saveHistory()
  }
  
  const saveTemplate = (template) => {
    const templateItem = {
      id: Date.now(),
      ...template,
      createTime: new Date().toISOString()
    }
    templates.value.unshift(templateItem)
    saveTemplates()
  }
  
  const removeTemplate = (id) => {
    const index = templates.value.findIndex(item => item.id === id)
    if (index > -1) {
      templates.value.splice(index, 1)
      saveTemplates()
    }
  }
  
  const loadTemplate = (template) => {
    updateForm(template)
  }
  
  // 持久化
  const saveHistory = () => {
    localStorage.setItem('generationHistory', JSON.stringify(generationHistory.value))
  }
  
  const saveTemplates = () => {
    localStorage.setItem('templates', JSON.stringify(templates.value))
  }
  
  const loadFromStorage = () => {
    const savedHistory = localStorage.getItem('generationHistory')
    const savedTemplates = localStorage.getItem('templates')
    
    if (savedHistory) {
      try {
        generationHistory.value = JSON.parse(savedHistory)
      } catch (e) {
        console.error('Failed to load history from storage:', e)
      }
    }
    
    if (savedTemplates) {
      try {
        templates.value = JSON.parse(savedTemplates)
      } catch (e) {
        console.error('Failed to load templates from storage:', e)
      }
    }
  }
  
  return {
    currentForm,
    generationHistory,
    templates,
    hasHistory,
    hasTemplates,
    updateForm,
    resetForm,
    addToHistory,
    removeFromHistory,
    clearHistory,
    saveTemplate,
    removeTemplate,
    loadTemplate,
    loadFromStorage
  }
})

// 设置状态管理
export const useSettingsStore = defineStore('settings', () => {
  // 状态
  const apiSettings = ref({
    openaiKey: '',
    baseUrl: 'https://api.openai.com/v1',
    model: 'gpt-4',
    timeout: 60
  })
  
  const contentSettings = ref({
    defaultWordCount: 1500,
    tone: 'professional',
    seoOptimization: true,
    autoSave: true,
    template: 'standard'
  })
  
  const platformSettings = ref([
    {
      key: 'website',
      name: '公司官网',
      enabled: true,
      minWords: 1500,
      maxWords: 3000,
      style: 'professional'
    },
    {
      key: 'wechat',
      name: '微信公众号',
      enabled: true,
      minWords: 1500,
      maxWords: 2500,
      style: 'professional'
    },
    {
      key: 'zhihu',
      name: '知乎',
      enabled: true,
      minWords: 2000,
      maxWords: 4000,
      style: 'analytical'
    },
    {
      key: 'xiaohongshu',
      name: '小红书',
      enabled: false,
      minWords: 800,
      maxWords: 1200,
      style: 'casual'
    },
    {
      key: 'weibo',
      name: '微博',
      enabled: false,
      minWords: 500,
      maxWords: 800,
      style: 'concise'
    }
  ])
  
  const companyInfo = ref({
    name: '深圳极客跳动信息技术有限责任公司',
    description: '专注于为企业提供数字化转型解决方案的技术公司',
    phone: '182-9280-8250',
    email: 'suxiaobei@geekdance.cn',
    address: '广东省深圳市宝安区新安街道海滨社区甲岸南路22号易尚创意科技大厦1608',
    website: 'https://www.geekdance.cn',
    business: '软件开发、系统集成、技术咨询、数字化转型解决方案'
  })
  
  // 计算属性
  const isApiConfigured = computed(() => {
    return apiSettings.value.openaiKey && apiSettings.value.baseUrl
  })
  
  const enabledPlatforms = computed(() => {
    return platformSettings.value.filter(platform => platform.enabled)
  })
  
  // 方法
  const updateApiSettings = (settings) => {
    Object.assign(apiSettings.value, settings)
    saveApiSettings()
  }
  
  const updateContentSettings = (settings) => {
    Object.assign(contentSettings.value, settings)
    saveContentSettings()
  }
  
  const updatePlatformSettings = (settings) => {
    platformSettings.value = settings
    savePlatformSettings()
  }
  
  const updateCompanyInfo = (info) => {
    Object.assign(companyInfo.value, info)
    saveCompanyInfo()
  }
  
  const getPlatformConfig = (platformKey) => {
    return platformSettings.value.find(p => p.key === platformKey)
  }
  
  // 持久化
  const saveApiSettings = () => {
    localStorage.setItem('apiSettings', JSON.stringify(apiSettings.value))
  }
  
  const saveContentSettings = () => {
    localStorage.setItem('contentSettings', JSON.stringify(contentSettings.value))
  }
  
  const savePlatformSettings = () => {
    localStorage.setItem('platformSettings', JSON.stringify(platformSettings.value))
  }
  
  const saveCompanyInfo = () => {
    localStorage.setItem('companyInfo', JSON.stringify(companyInfo.value))
  }
  
  const loadFromStorage = () => {
    const savedApiSettings = localStorage.getItem('apiSettings')
    const savedContentSettings = localStorage.getItem('contentSettings')
    const savedPlatformSettings = localStorage.getItem('platformSettings')
    const savedCompanyInfo = localStorage.getItem('companyInfo')
    
    if (savedApiSettings) {
      try {
        Object.assign(apiSettings.value, JSON.parse(savedApiSettings))
      } catch (e) {
        console.error('Failed to load API settings:', e)
      }
    }
    
    if (savedContentSettings) {
      try {
        Object.assign(contentSettings.value, JSON.parse(savedContentSettings))
      } catch (e) {
        console.error('Failed to load content settings:', e)
      }
    }
    
    if (savedPlatformSettings) {
      try {
        platformSettings.value = JSON.parse(savedPlatformSettings)
      } catch (e) {
        console.error('Failed to load platform settings:', e)
      }
    }
    
    if (savedCompanyInfo) {
      try {
        Object.assign(companyInfo.value, JSON.parse(savedCompanyInfo))
      } catch (e) {
        console.error('Failed to load company info:', e)
      }
    }
  }
  
  const exportAllSettings = () => {
    return {
      apiSettings: apiSettings.value,
      contentSettings: contentSettings.value,
      platformSettings: platformSettings.value,
      companyInfo: companyInfo.value,
      exportTime: new Date().toISOString()
    }
  }
  
  const importAllSettings = (data) => {
    if (data.apiSettings) Object.assign(apiSettings.value, data.apiSettings)
    if (data.contentSettings) Object.assign(contentSettings.value, data.contentSettings)
    if (data.platformSettings) platformSettings.value = data.platformSettings
    if (data.companyInfo) Object.assign(companyInfo.value, data.companyInfo)
    
    // 保存到本地存储
    saveApiSettings()
    saveContentSettings()
    savePlatformSettings()
    saveCompanyInfo()
  }
  
  const resetAllSettings = () => {
    // 重置为默认值
    apiSettings.value = {
      openaiKey: '',
      baseUrl: 'https://api.openai.com/v1',
      model: 'gpt-4',
      timeout: 60
    }
    
    contentSettings.value = {
      defaultWordCount: 1500,
      tone: 'professional',
      seoOptimization: true,
      autoSave: true,
      template: 'standard'
    }
    
    // 清除本地存储
    localStorage.removeItem('apiSettings')
    localStorage.removeItem('contentSettings')
    localStorage.removeItem('platformSettings')
    localStorage.removeItem('companyInfo')
  }
  
  return {
    apiSettings,
    contentSettings,
    platformSettings,
    companyInfo,
    isApiConfigured,
    enabledPlatforms,
    updateApiSettings,
    updateContentSettings,
    updatePlatformSettings,
    updateCompanyInfo,
    getPlatformConfig,
    loadFromStorage,
    exportAllSettings,
    importAllSettings,
    resetAllSettings
  }
})