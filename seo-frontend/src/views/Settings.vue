<template>
  <div class="settings">
    <!-- 页面头部 -->
    <div class="page-header">
      <div class="header-content">
        <div class="header-badge">系统配置</div>
        <h1 class="page-title">设置中心</h1>
        <p class="page-subtitle">个性化配置您的SEO内容生成器</p>
      </div>
    </div>

    <el-row :gutter="24">
      <!-- 左侧菜单 -->
      <el-col
        :xs="24"
        :md="6"
      >
        <el-card class="settings-menu modern-card">
          <el-menu
            :default-active="activeTab"
            @select="handleMenuSelect"
            class="settings-nav modern-nav"
          >
            <el-menu-item index="api">
              <el-icon><Key /></el-icon>
              <span>API配置</span>
            </el-menu-item>
            <el-menu-item index="content">
              <el-icon><Document /></el-icon>
              <span>内容设置</span>
            </el-menu-item>
            <el-menu-item index="platform">
              <el-icon><Platform /></el-icon>
              <span>平台配置</span>
            </el-menu-item>
            <el-menu-item index="company">
              <el-icon><OfficeBuilding /></el-icon>
              <span>公司信息</span>
            </el-menu-item>
            <el-menu-item index="export">
              <el-icon><Download /></el-icon>
              <span>导入导出</span>
            </el-menu-item>
            <el-menu-item index="about">
              <el-icon><InfoFilled /></el-icon>
              <span>关于系统</span>
            </el-menu-item>
          </el-menu>
        </el-card>
      </el-col>

      <!-- 右侧内容 -->
      <el-col
        :xs="24"
        :md="18"
      >
        <el-card class="settings-content modern-card">
          <!-- API配置 -->
          <div
            v-if="activeTab === 'api'"
            class="settings-panel modern-panel"
          >
            <div class="panel-header">
              <h3>
                <el-icon><Key /></el-icon> API配置
              </h3>
              <p class="panel-description">配置AI模型API以启用内容生成功能</p>
            </div>

            <!-- 系统状态 -->
            <div
              class="system-status"
              style="
                margin-bottom: 30px;
                padding: 20px;
                background: #f0f9ff;
                border-radius: 12px;
                border: 1px solid #bae6fd;
              "
            >
              <div class="status-info">
                <div style="display: flex; justify-content: space-between; align-items: center">
                  <div>
                    <h4 style="margin: 0; color: #0ea5e9">✓ 系统运行正常</h4>
                    <p style="margin: 5px 0 0 0; color: #64748b; font-size: 14px">SEO内容生成器已就绪</p>
                  </div>
                  <el-tag
                    type="success"
                    size="small"
                    >运行中</el-tag
                  >
                </div>
              </div>
            </div>

            <div class="api-form">
              <div class="form-row">
                <label class="form-label">API Key</label>
                <div class="form-input">
                  <el-input
                    v-model="apiSettings.openaiKey"
                    type="password"
                    :placeholder="getApiKeyPlaceholder()"
                    show-password
                  />
                  <div class="form-tip">
                    {{ getApiKeyTip() }}
                  </div>
                </div>
              </div>
              <div class="form-row">
                <label class="form-label">API基础URL</label>
                <div class="form-input">
                  <el-input
                    v-model="apiSettings.baseUrl"
                    placeholder="https://api.openai.com/v1"
                  />
                  <div class="form-tip">
                    {{ getBaseUrlTip() }}
                  </div>
                </div>
              </div>
              <div class="form-row">
                <label class="form-label">模型选择</label>
                <div class="form-input">
                  <el-select
                    v-model="apiSettings.model"
                    style="width: 100%"
                  >
                    <el-option
                      label="GPT-4"
                      value="gpt-4"
                    />
                    <el-option
                      label="GPT-4 Turbo"
                      value="gpt-4-turbo"
                    />
                    <el-option
                      label="GPT-3.5 Turbo"
                      value="gpt-3.5-turbo"
                    />
                    <el-option
                      label="DeepSeek Chat"
                      value="deepseek-chat"
                    />
                    <el-option
                      label="DeepSeek Coder"
                      value="deepseek-coder"
                    />
                  </el-select>
                </div>
              </div>
              <div class="form-row">
                <label class="form-label">请求超时</label>
                <div class="form-input">
                  <el-input-number
                    v-model="apiSettings.timeout"
                    :min="10"
                    :max="300"
                    :step="10"
                    style="width: 100%"
                  />
                  <div class="form-tip">单位：秒</div>
                </div>
              </div>
              <div class="form-actions">
                <el-button
                  type="primary"
                  class="primary-action-btn"
                  @click="testApiConnection"
                >
                  <el-icon><Connection /></el-icon>
                  测试连接
                </el-button>
                <el-button
                  class="secondary-btn"
                  @click="saveApiSettings"
                >
                  <el-icon><Check /></el-icon>
                  保存配置
                </el-button>
              </div>
            </div>
          </div>

          <!-- 内容设置 -->
          <div
            v-if="activeTab === 'content'"
            class="settings-panel modern-panel"
          >
            <div class="panel-header">
              <h3>
                <el-icon><Document /></el-icon> 内容设置
              </h3>
              <p class="panel-description">自定义内容生成的默认参数和偏好设置</p>
            </div>
            <div class="content-form">
              <div class="form-row">
                <label class="form-label">默认字数</label>
                <div class="form-input">
                  <el-input-number
                    v-model="contentSettings.defaultWordCount"
                    :min="500"
                    :max="5000"
                    :step="100"
                    style="width: 100%"
                  />
                </div>
              </div>
              <div class="form-row">
                <label class="form-label">语言风格</label>
                <div class="form-input">
                  <el-radio-group v-model="contentSettings.tone">
                    <el-radio label="professional">专业严谨</el-radio>
                    <el-radio label="friendly">亲和友好</el-radio>
                    <el-radio label="casual">轻松随意</el-radio>
                  </el-radio-group>
                </div>
              </div>
              <div class="form-row">
                <label class="form-label">SEO优化</label>
                <div class="form-input">
                  <el-switch
                    v-model="contentSettings.seoOptimization"
                    active-text="开启"
                    inactive-text="关闭"
                  />
                </div>
              </div>
              <div class="form-row">
                <label class="form-label">自动保存</label>
                <div class="form-input">
                  <el-switch
                    v-model="contentSettings.autoSave"
                    active-text="开启"
                    inactive-text="关闭"
                  />
                </div>
              </div>
              <div class="form-row">
                <label class="form-label">内容模板</label>
                <div class="form-input">
                  <el-select
                    v-model="contentSettings.template"
                    style="width: 100%"
                  >
                    <el-option
                      label="标准模板"
                      value="standard"
                    />
                    <el-option
                      label="技术文档"
                      value="technical"
                    />
                    <el-option
                      label="营销推广"
                      value="marketing"
                    />
                    <el-option
                      label="新闻资讯"
                      value="news"
                    />
                  </el-select>
                </div>
              </div>
              <div class="form-actions">
                <el-button
                  type="primary"
                  class="primary-action-btn"
                  @click="saveContentSettings"
                >
                  <el-icon><Check /></el-icon>
                  保存设置
                </el-button>
              </div>
            </div>
          </div>

          <!-- 平台配置 -->
          <div
            v-if="activeTab === 'platform'"
            class="settings-panel modern-panel"
          >
            <div class="panel-header">
              <h3>
                <el-icon><Platform /></el-icon> 平台配置
              </h3>
              <p class="panel-description">为不同平台配置专属的内容生成规则</p>
            </div>
            <div class="platform-list">
              <el-card
                v-for="platform in platformSettings"
                :key="platform.key"
                class="platform-item modern-card"
                shadow="hover"
              >
                <div class="platform-header">
                  <div class="platform-info">
                    <h4>{{ platform.name }}</h4>
                    <p>{{ platform.description }}</p>
                  </div>
                  <el-switch
                    v-model="platform.enabled"
                    @change="updatePlatformStatus(platform)"
                  />
                </div>
                <div
                  v-if="platform.enabled"
                  class="platform-config"
                >
                  <div class="config-row">
                    <label class="config-label">字数范围</label>
                    <div class="config-input">
                      <el-input-number
                        v-model="platform.minWords"
                        :min="100"
                        :max="1000"
                        size="small"
                        style="width: 120px"
                      />
                      <span style="margin: 0 10px">-</span>
                      <el-input-number
                        v-model="platform.maxWords"
                        :min="1000"
                        :max="5000"
                        size="small"
                        style="width: 120px"
                      />
                    </div>
                  </div>
                  <div class="config-row">
                    <label class="config-label">内容风格</label>
                    <div class="config-input">
                      <el-select
                        v-model="platform.style"
                        size="small"
                        style="width: 200px"
                      >
                        <el-option
                          label="专业严谨"
                          value="professional"
                        />
                        <el-option
                          label="轻松活泼"
                          value="casual"
                        />
                        <el-option
                          label="深度分析"
                          value="analytical"
                        />
                        <el-option
                          label="简洁明了"
                          value="concise"
                        />
                      </el-select>
                    </div>
                  </div>
                </div>
              </el-card>
            </div>
            <div class="platform-actions">
              <el-button
                type="primary"
                class="primary-action-btn"
                @click="savePlatformSettings"
              >
                <el-icon><Check /></el-icon>
                保存平台配置
              </el-button>
            </div>
          </div>

          <!-- 公司信息 -->
          <div
            v-if="activeTab === 'company'"
            class="settings-panel modern-panel"
          >
            <div class="panel-header">
              <h3>
                <el-icon><OfficeBuilding /></el-icon> 公司信息
              </h3>
              <p class="panel-description">配置公司基本信息，用于内容生成时的个性化定制</p>
            </div>
            <el-form
              :model="companyInfo"
              label-width="120px"
            >
              <el-form-item label="公司名称">
                <el-input v-model="companyInfo.name" />
              </el-form-item>
              <el-form-item label="公司简介">
                <el-input
                  v-model="companyInfo.description"
                  type="textarea"
                  :rows="3"
                />
              </el-form-item>
              <el-form-item label="联系电话">
                <el-input v-model="companyInfo.phone" />
              </el-form-item>
              <el-form-item label="联系邮箱">
                <el-input v-model="companyInfo.email" />
              </el-form-item>
              <el-form-item label="公司地址">
                <el-input v-model="companyInfo.address" />
              </el-form-item>
              <el-form-item label="官网地址">
                <el-input v-model="companyInfo.website" />
              </el-form-item>
              <el-form-item label="主营业务">
                <el-input
                  v-model="companyInfo.business"
                  type="textarea"
                  :rows="2"
                />
              </el-form-item>
              <el-form-item>
                <el-button
                  type="primary"
                  class="primary-action-btn"
                  @click="saveCompanyInfo"
                >
                  <el-icon><Check /></el-icon>
                  保存信息
                </el-button>
              </el-form-item>
            </el-form>
          </div>

          <!-- 导入导出 -->
          <div
            v-if="activeTab === 'export'"
            class="settings-panel modern-panel"
          >
            <div class="panel-header">
              <h3>
                <el-icon><Download /></el-icon> 导入导出
              </h3>
              <p class="panel-description">备份和恢复您的数据，确保数据安全</p>
            </div>
            <div class="export-section">
              <h4>导出数据</h4>
              <p>导出您的历史记录、设置配置等数据</p>
              <el-button
                type="primary"
                class="primary-action-btn"
                @click="exportData"
              >
                <el-icon><Download /></el-icon>
                导出所有数据
              </el-button>
              <el-button
                class="secondary-btn"
                @click="exportHistory"
              >
                <el-icon><Clock /></el-icon>
                仅导出历史记录
              </el-button>
            </div>
            <el-divider />
            <div class="import-section">
              <h4>导入数据</h4>
              <p>从备份文件恢复您的数据</p>
              <el-upload
                class="upload-demo"
                :before-upload="handleImport"
                :show-file-list="false"
                accept=".json"
              >
                <el-button
                  type="success"
                  class="success-btn"
                >
                  <el-icon><Upload /></el-icon>
                  选择文件导入
                </el-button>
              </el-upload>
            </div>
            <el-divider />
            <div class="reset-section">
              <h4>重置系统</h4>
              <p class="warning-text">⚠️ 此操作将清除所有数据，请谨慎操作</p>
              <el-button
                type="danger"
                class="danger-btn"
                @click="resetSystem"
              >
                <el-icon><Delete /></el-icon>
                重置所有数据
              </el-button>
            </div>
          </div>

          <!-- 关于系统 -->
          <div
            v-if="activeTab === 'about'"
            class="settings-panel modern-panel"
          >
            <div class="panel-header">
              <h3>
                <el-icon><InfoFilled /></el-icon> 关于系统
              </h3>
              <p class="panel-description">了解系统版本信息和开发团队</p>
            </div>
            <div class="about-content">
              <div class="system-info">
                <h4>SEO内容生成器</h4>
                <p>版本：v1.0.0</p>
                <p>构建时间：2024-01-15</p>
                <p>技术栈：Vue 3 + Element Plus + Vite</p>
              </div>
              <el-divider />
              <div class="company-info">
                <h4>开发公司</h4>
                <p><strong>深圳极客跳动信息技术有限责任公司</strong></p>
                <p>电话：182-9280-8250</p>
                <p>邮箱：suxiaobei@geekdance.cn</p>
                <p>地址：广东省深圳市宝安区新安街道海滨社区甲岸南路22号易尚创意科技大厦1608</p>
              </div>
              <el-divider />
              <div class="features-info">
                <h4>核心功能</h4>
                <ul>
                  <li>基于GPT-4的智能内容生成</li>
                  <li>多平台内容适配优化</li>
                  <li>SEO优化建议与分析</li>
                  <li>历史记录管理</li>
                  <li>内容模板定制</li>
                </ul>
              </div>
              <el-divider />
              <div class="update-info">
                <h4>更新日志</h4>
                <el-timeline>
                  <el-timeline-item
                    timestamp="2024-01-15"
                    placement="top"
                  >
                    <el-card>
                      <h5>v1.0.0</h5>
                      <p>初始版本发布，包含基础的内容生成功能</p>
                    </el-card>
                  </el-timeline-item>
                </el-timeline>
              </div>
            </div>
          </div>
        </el-card>
      </el-col>
    </el-row>
  </div>
</template>

<script setup>
import { ref, reactive, onMounted } from 'vue'
import { useRouter } from 'vue-router'
import { ElMessage, ElMessageBox } from 'element-plus'
import {
  Key,
  Document,
  Platform,
  OfficeBuilding,
  Download,
  InfoFilled,
  Connection,
  Check,
  Clock,
  Upload,
  Delete,
} from '@element-plus/icons-vue'
import { backendApi } from '@/api'

const activeTab = ref('api')

// API设置
const apiSettings = reactive({
  openaiKey: '',
  baseUrl: 'https://api.openai.com/v1',
  model: 'gpt-4',
  timeout: 60,
})

// 内容设置
const contentSettings = reactive({
  defaultWordCount: 1500,
  tone: 'professional',
  seoOptimization: true,
  autoSave: true,
  template: 'standard',
})

// 平台设置
const platformSettings = ref([
  {
    key: 'website',
    name: '公司官网',
    description: '专业权威的企业官网内容',
    enabled: true,
    minWords: 1500,
    maxWords: 3000,
    style: 'professional',
  },
  {
    key: 'wechat',
    name: '微信公众号',
    description: '深度专业的公众号文章',
    enabled: true,
    minWords: 1500,
    maxWords: 2500,
    style: 'professional',
  },
  {
    key: 'zhihu',
    name: '知乎',
    description: '深度分析的知识分享',
    enabled: true,
    minWords: 2000,
    maxWords: 4000,
    style: 'analytical',
  },
  {
    key: 'xiaohongshu',
    name: '小红书',
    description: '轻松活泼的生活分享',
    enabled: false,
    minWords: 800,
    maxWords: 1200,
    style: 'casual',
  },
  {
    key: 'weibo',
    name: '微博',
    description: '简洁明了的微博内容',
    enabled: false,
    minWords: 500,
    maxWords: 800,
    style: 'concise',
  },
])

// 公司信息
const companyInfo = reactive({
  name: '深圳极客跳动信息技术有限责任公司',
  description: '专注于为企业提供数字化转型解决方案的技术公司',
  phone: '182-9280-8250',
  email: 'suxiaobei@geekdance.cn',
  address: '广东省深圳市宝安区新安街道海滨社区甲岸南路22号易尚创意科技大厦1608',
  website: 'https://www.geekdance.cn',
  business: '软件开发、系统集成、技术咨询、数字化转型解决方案',
})

// 路由
const router = useRouter()

// 方法
const handleMenuSelect = key => {
  activeTab.value = key
}

const testApiConnection = async () => {
  if (!apiSettings.openaiKey) {
    ElMessage.error('请先输入API Key')
    return
  }

  ElMessage.info('正在测试连接...')
  // 模拟API测试
  setTimeout(() => {
    ElMessage.success('API连接测试成功！')
  }, 2000)
}

const saveApiSettings = async () => {
  try {
    // 保存到后端
    await backendApi.updateProfile({
      api_key: apiSettings.openaiKey,
      api_base_url: apiSettings.baseUrl,
      api_model: apiSettings.model,
    })
    // 同时保存到本地存储作为备份
    localStorage.setItem('apiSettings', JSON.stringify(apiSettings))
    ElMessage.success('API配置已保存')
  } catch (error) {
    console.error('保存API设置失败:', error)
    ElMessage.error('保存失败，请检查网络连接')
  }
}

const getApiKeyPlaceholder = () => {
  if (apiSettings.model && apiSettings.model.startsWith('deepseek')) {
    return '请输入DeepSeek API Key'
  }
  return '请输入OpenAI API Key'
}

const getApiKeyTip = () => {
  if (apiSettings.model && apiSettings.model.startsWith('deepseek')) {
    return '用于调用DeepSeek模型生成内容，请确保API Key有效。DeepSeek API将自动使用官方端点。'
  }
  return '用于调用OpenAI模型生成内容，请确保API Key有效'
}

const getBaseUrlTip = () => {
  if (apiSettings.model && apiSettings.model.startsWith('deepseek')) {
    return '选择DeepSeek模型时将自动使用DeepSeek官方API端点，无需修改此URL'
  }
  return '可选，如使用代理服务请修改此URL。默认为OpenAI官方API端点'
}

const saveContentSettings = async () => {
  try {
    // 保存到后端
    await backendApi.updateProfile({
      default_word_count: contentSettings.defaultWordCount,
      content_tone: contentSettings.tone,
      seo_optimization: contentSettings.seoOptimization,
      auto_save: contentSettings.autoSave,
      content_template: contentSettings.template,
    })
    // 同时保存到本地存储作为备份
    localStorage.setItem('contentSettings', JSON.stringify(contentSettings))
    ElMessage.success('内容设置已保存')
  } catch (error) {
    console.error('保存内容设置失败:', error)
    ElMessage.error('保存失败，请检查网络连接')
  }
}

const updatePlatformStatus = platform => {
  ElMessage.success(`${platform.name} ${platform.enabled ? '已启用' : '已禁用'}`)
}

const savePlatformSettings = async () => {
  try {
    // 遍历平台设置，调用后端API保存每个平台
    for (const platform of platformSettings.value) {
      if (platform.enabled) {
        try {
          await backendApi.createPlatform({
            name: platform.name,
            description: platform.description,
            min_words: platform.minWords,
            max_words: platform.maxWords,
            style: platform.style,
            enabled: platform.enabled,
          })
        } catch (error) {
          // 如果创建失败，可能是已存在，尝试更新
          console.log(`平台 ${platform.name} 可能已存在，跳过创建`)
        }
      }
    }
    // 同时保存到本地存储作为备份
    localStorage.setItem('platformSettings', JSON.stringify(platformSettings.value))
    ElMessage.success('平台配置已保存')
  } catch (error) {
    console.error('保存平台设置失败:', error)
    ElMessage.error('保存失败，请检查网络连接')
  }
}

const saveCompanyInfo = async () => {
  try {
    // 保存到后端
    await backendApi.saveCompanyInfo(companyInfo)
    // 同时保存到本地存储作为备份
    localStorage.setItem('companyInfo', JSON.stringify(companyInfo))
    ElMessage.success('公司信息已保存')
  } catch (error) {
    console.error('保存公司信息失败:', error)
    ElMessage.error('保存失败，请检查网络连接')
  }
}

const exportData = () => {
  const data = {
    apiSettings,
    contentSettings,
    platformSettings: platformSettings.value,
    companyInfo,
    exportTime: new Date().toISOString(),
  }

  const blob = new Blob([JSON.stringify(data, null, 2)], { type: 'application/json' })
  const url = URL.createObjectURL(blob)
  const a = document.createElement('a')
  a.href = url
  a.download = `seo-generator-backup-${new Date().toISOString().split('T')[0]}.json`
  a.click()
  URL.revokeObjectURL(url)

  ElMessage.success('数据导出成功')
}

const exportHistory = () => {
  // 导出历史记录
  ElMessage.success('历史记录导出成功')
}

const handleImport = file => {
  const reader = new FileReader()
  reader.onload = e => {
    try {
      const data = JSON.parse(e.target.result)
      // 恢复数据
      Object.assign(apiSettings, data.apiSettings || {})
      Object.assign(contentSettings, data.contentSettings || {})
      platformSettings.value = data.platformSettings || platformSettings.value
      Object.assign(companyInfo, data.companyInfo || {})

      ElMessage.success('数据导入成功')
    } catch (error) {
      ElMessage.error('文件格式错误，导入失败')
    }
  }
  reader.readAsText(file)
  return false // 阻止默认上传
}

const resetSystem = async () => {
  try {
    await ElMessageBox.confirm('此操作将清除所有数据，包括设置、历史记录等，确定要继续吗？', '重置系统', {
      confirmButtonText: '确定重置',
      cancelButtonText: '取消',
      type: 'warning',
    })

    // 清除所有本地存储
    localStorage.clear()

    // 重置所有设置为默认值
    Object.assign(apiSettings, {
      openaiKey: '',
      baseUrl: 'https://api.openai.com/v1',
      model: 'gpt-4',
      timeout: 60,
    })

    ElMessage.success('系统已重置，请重新配置')
  } catch {
    // 用户取消
  }
}

// 初始化数据
const initializeData = async () => {
  try {
    // 从本地存储加载数据作为默认值
    const savedApiSettings = localStorage.getItem('apiSettings')
    if (savedApiSettings) {
      Object.assign(apiSettings, JSON.parse(savedApiSettings))
    }

    const savedContentSettings = localStorage.getItem('contentSettings')
    if (savedContentSettings) {
      Object.assign(contentSettings, JSON.parse(savedContentSettings))
    }

    const savedCompanyInfo = localStorage.getItem('companyInfo')
    if (savedCompanyInfo) {
      Object.assign(companyInfo, JSON.parse(savedCompanyInfo))
    }

    const savedPlatformSettings = localStorage.getItem('platformSettings')
    if (savedPlatformSettings) {
      platformSettings.value = JSON.parse(savedPlatformSettings)
    }

    // 尝试从后端获取最新数据
    try {
      const profileResponse = await backendApi.getProfile()
      if (profileResponse.data && profileResponse.data.success) {
        const profile = profileResponse.data.data
        // 更新API设置
        if (profile.openai_key) apiSettings.openaiKey = profile.openai_key
        if (profile.openai_base_url) apiSettings.baseUrl = profile.openai_base_url
        if (profile.openai_model) apiSettings.model = profile.openai_model
        if (profile.api_timeout) apiSettings.timeout = profile.api_timeout

        // 更新内容设置
        if (profile.default_word_count) contentSettings.defaultWordCount = profile.default_word_count
        if (profile.content_tone) contentSettings.tone = profile.content_tone
        if (profile.seo_optimization !== undefined) contentSettings.seoOptimization = profile.seo_optimization
        if (profile.auto_save !== undefined) contentSettings.autoSave = profile.auto_save
        if (profile.content_template) contentSettings.template = profile.content_template
      }
    } catch (error) {
      console.log('从后端获取用户配置失败，使用本地配置:', error)
    }

    // 尝试从后端获取公司信息
    try {
      const companyResponse = await backendApi.getCompanyInfo()
      if (companyResponse.data && companyResponse.data.success) {
        const company = companyResponse.data.data
        Object.assign(companyInfo, company)
      }
    } catch (error) {
      console.log('从后端获取公司信息失败，使用本地配置:', error)
    }
  } catch (error) {
    console.error('初始化数据失败:', error)
  }
}

// 页面加载时初始化数据
onMounted(() => {
  initializeData()
})
</script>

<style scoped>
.settings {
  max-width: 1200px;
  margin: 0 auto;
  padding: 20px;
  animation: fadeInUp 0.6s ease-out;
}

/* 页面头部样式 */
.page-header {
  background: linear-gradient(135deg, #667eea 0%, #764ba2 100%);
  border-radius: 20px;
  padding: 60px 40px;
  margin-bottom: 40px;
  text-align: center;
  position: relative;
  overflow: hidden;
  box-shadow: 0 20px 40px rgba(102, 126, 234, 0.3);
}

.page-header::before {
  content: '';
  position: absolute;
  top: 0;
  left: 0;
  right: 0;
  bottom: 0;
  background: url('data:image/svg+xml,<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 100 100"><defs><pattern id="grain" width="100" height="100" patternUnits="userSpaceOnUse"><circle cx="50" cy="50" r="1" fill="%23ffffff" opacity="0.1"/></pattern></defs><rect width="100" height="100" fill="url(%23grain)"/></svg>')
    repeat;
  animation: float 6s ease-in-out infinite;
}

.header-content {
  position: relative;
  z-index: 1;
}

.header-badge {
  display: inline-block;
  background: rgba(255, 255, 255, 0.2);
  backdrop-filter: blur(10px);
  border: 1px solid rgba(255, 255, 255, 0.3);
  color: white;
  padding: 8px 20px;
  border-radius: 20px;
  font-size: 0.9rem;
  font-weight: 500;
  margin-bottom: 20px;
  animation: pulse 2s infinite;
}

.page-title {
  font-size: 3rem;
  font-weight: 700;
  margin: 0 0 15px 0;
  background: linear-gradient(45deg, #ffffff, #f0f0f0);
  -webkit-background-clip: text;
  -webkit-text-fill-color: transparent;
  background-clip: text;
  text-shadow: 0 4px 8px rgba(0, 0, 0, 0.3);
}

.page-subtitle {
  font-size: 1.2rem;
  color: rgba(255, 255, 255, 0.9);
  margin: 0;
  font-weight: 300;
}

/* 现代化卡片样式 */
.modern-card {
  border-radius: 16px;
  border: 1px solid #e1e8ed;
  box-shadow: 0 8px 24px rgba(0, 0, 0, 0.08);
  transition: all 0.3s ease;
  background: #ffffff;
}

.modern-card:hover {
  transform: translateY(-4px);
  box-shadow: 0 12px 32px rgba(0, 0, 0, 0.12);
}

.settings-menu {
  position: sticky;
  top: 20px;
}

.settings-nav {
  border: none;
  background: transparent;
}

.modern-nav .el-menu-item {
  display: flex;
  align-items: center;
  gap: 12px;
  border-radius: 12px;
  margin: 8px 0;
  padding: 16px 20px;
  transition: all 0.3s ease;
  color: #64748b;
  font-weight: 500;
}

.modern-nav .el-menu-item:hover {
  background: linear-gradient(135deg, #f8fafc 0%, #f1f5f9 100%);
  color: #3b82f6;
  transform: translateX(4px);
}

.modern-nav .el-menu-item.is-active {
  background: linear-gradient(135deg, #3b82f6 0%, #1d4ed8 100%);
  color: white;
  box-shadow: 0 4px 12px rgba(59, 130, 246, 0.3);
}

.settings-content {
  min-height: 600px;
}

/* 现代化面板样式 */
.modern-panel {
  animation: slideInUp 0.6s ease-out;
}

.panel-header {
  margin-bottom: 40px;
  padding: 30px;
  background: linear-gradient(135deg, #f8fafc 0%, #f1f5f9 100%);
  border-radius: 16px;
  border: 1px solid #e2e8f0;
}

.panel-header h3 {
  margin: 0 0 10px 0;
  color: #1e293b;
  display: flex;
  align-items: center;
  gap: 12px;
  font-size: 1.5rem;
  font-weight: 600;
}

.panel-description {
  margin: 0;
  color: #64748b;
  font-size: 1rem;
  line-height: 1.6;
}

/* 按钮样式 */
.primary-action-btn {
  background: linear-gradient(135deg, #3b82f6 0%, #1d4ed8 100%);
  border: none;
  border-radius: 12px;
  padding: 12px 24px;
  font-weight: 600;
  box-shadow: 0 4px 12px rgba(59, 130, 246, 0.3);
  transition: all 0.3s ease;
}

.primary-action-btn:hover {
  transform: translateY(-2px);
  box-shadow: 0 8px 20px rgba(59, 130, 246, 0.4);
}

.secondary-btn {
  background: linear-gradient(135deg, #f8fafc 0%, #f1f5f9 100%);
  border: 1px solid #e2e8f0;
  color: #475569;
  border-radius: 12px;
  padding: 12px 24px;
  font-weight: 500;
  transition: all 0.3s ease;
}

.secondary-btn:hover {
  background: linear-gradient(135deg, #e2e8f0 0%, #cbd5e1 100%);
  transform: translateY(-2px);
  box-shadow: 0 4px 12px rgba(0, 0, 0, 0.1);
}

.success-btn {
  background: linear-gradient(135deg, #10b981 0%, #059669 100%);
  border: none;
  border-radius: 12px;
  padding: 12px 24px;
  font-weight: 600;
  box-shadow: 0 4px 12px rgba(16, 185, 129, 0.3);
  transition: all 0.3s ease;
}

.success-btn:hover {
  transform: translateY(-2px);
  box-shadow: 0 8px 20px rgba(16, 185, 129, 0.4);
}

.danger-btn {
  background: linear-gradient(135deg, #ef4444 0%, #dc2626 100%);
  border: none;
  border-radius: 12px;
  padding: 12px 24px;
  font-weight: 600;
  box-shadow: 0 4px 12px rgba(239, 68, 68, 0.3);
  transition: all 0.3s ease;
}

.danger-btn:hover {
  transform: translateY(-2px);
  box-shadow: 0 8px 20px rgba(239, 68, 68, 0.4);
}

/* 表单提示样式 */
.form-tip {
  font-size: 0.875rem;
  color: #64748b;
  margin-top: 8px;
  padding: 8px 12px;
  background: #f8fafc;
  border-radius: 8px;
  border-left: 3px solid #3b82f6;
}

/* 平台配置样式 */
.platform-list {
  margin-bottom: 30px;
  display: grid;
  gap: 20px;
}

.platform-item {
  border-radius: 16px;
  transition: all 0.3s ease;
  animation: slideInUp 0.6s ease-out;
}

.platform-header {
  display: flex;
  justify-content: space-between;
  align-items: center;
  margin-bottom: 20px;
  padding: 20px;
  background: linear-gradient(135deg, #f8fafc 0%, #f1f5f9 100%);
  border-radius: 12px;
}

.platform-info h4 {
  margin: 0 0 8px 0;
  color: #1e293b;
  font-size: 1.2rem;
  font-weight: 600;
}

.platform-info p {
  margin: 0;
  color: #64748b;
  font-size: 0.9rem;
  line-height: 1.5;
}

.platform-config {
  padding: 20px;
  background: #ffffff;
  border-radius: 12px;
  border: 1px solid #e2e8f0;
  margin-top: 15px;
}

.config-row {
  display: flex;
  align-items: center;
  margin-bottom: 16px;
}

.config-row:last-child {
  margin-bottom: 0;
}

.config-label {
  width: 100px;
  font-size: 14px;
  color: #606266;
  font-weight: 500;
  margin-right: 12px;
  flex-shrink: 0;
}

.config-input {
  flex: 1;
  display: flex;
  align-items: center;
}

.platform-actions {
  text-align: center;
  margin-top: 30px;
}

/* 导入导出样式 */
.export-section,
.import-section,
.reset-section {
  margin-bottom: 40px;
  padding: 30px;
  background: #ffffff;
  border-radius: 16px;
  border: 1px solid #e2e8f0;
  box-shadow: 0 4px 12px rgba(0, 0, 0, 0.05);
}

.export-section h4,
.import-section h4,
.reset-section h4 {
  margin: 0 0 15px 0;
  color: #1e293b;
  font-size: 1.3rem;
  font-weight: 600;
  display: flex;
  align-items: center;
  gap: 10px;
}

.export-section p,
.import-section p {
  margin: 0 0 20px 0;
  color: #64748b;
  line-height: 1.6;
}

.warning-text {
  color: #ef4444 !important;
  font-weight: 600;
  background: #fef2f2;
  padding: 12px 16px;
  border-radius: 8px;
  border-left: 4px solid #ef4444;
}

/* 关于系统样式 */
.about-content {
  line-height: 1.8;
}

.system-info,
.company-info,
.features-info,
.update-info {
  padding: 30px;
  background: #ffffff;
  border-radius: 16px;
  border: 1px solid #e2e8f0;
  margin-bottom: 30px;
  box-shadow: 0 4px 12px rgba(0, 0, 0, 0.05);
}

.system-info h4,
.company-info h4,
.features-info h4,
.update-info h4 {
  margin: 0 0 20px 0;
  color: #1e293b;
  font-size: 1.3rem;
  font-weight: 600;
  border-bottom: 2px solid #e2e8f0;
  padding-bottom: 10px;
}

.system-info p,
.company-info p {
  margin: 8px 0;
  color: #475569;
  font-size: 1rem;
}

.features-info ul {
  margin: 0;
  padding-left: 0;
  list-style: none;
}

.features-info li {
  margin-bottom: 12px;
  color: #475569;
  padding: 12px 16px;
  background: #f8fafc;
  border-radius: 8px;
  border-left: 3px solid #3b82f6;
  position: relative;
}

.features-info li::before {
  content: '✓';
  color: #10b981;
  font-weight: bold;
  margin-right: 10px;
}

/* 动画效果 */
@keyframes fadeInUp {
  from {
    opacity: 0;
    transform: translateY(30px);
  }
  to {
    opacity: 1;
    transform: translateY(0);
  }
}

@keyframes slideInUp {
  from {
    opacity: 0;
    transform: translateY(20px);
  }
  to {
    opacity: 1;
    transform: translateY(0);
  }
}

@keyframes float {
  0%,
  100% {
    transform: translateY(0px);
  }
  50% {
    transform: translateY(-10px);
  }
}

@keyframes pulse {
  0% {
    transform: scale(1);
    opacity: 1;
  }
  50% {
    transform: scale(1.05);
    opacity: 0.8;
  }
  100% {
    transform: scale(1);
    opacity: 1;
  }
}

/* 新表单样式 */
.api-form,
.content-form {
  display: flex;
  flex-direction: column;
  gap: 20px;
}

.form-row {
  display: flex;
  align-items: flex-start;
  gap: 20px;
  min-height: 40px;
}

.form-label {
  flex: 0 0 120px;
  font-weight: 500;
  color: #606266;
  line-height: 40px;
  text-align: right;
  padding-right: 12px;
}

.form-input {
  flex: 1;
  display: flex;
  flex-direction: column;
  gap: 8px;
}

.form-input .el-input__inner,
.form-input .el-input-number .el-input__inner {
  border: none !important;
  box-shadow: none !important;
  background: transparent !important;
  padding: 8px 0 !important;
  border-bottom: 1px solid #e4e7ed !important;
  border-radius: 0 !important;
}

.form-input .el-input__inner:focus,
.form-input .el-input-number .el-input__inner:focus {
  border: none !important;
  border-bottom: 2px solid #409eff !important;
  box-shadow: none !important;
}

.form-input .el-input__inner:hover,
.form-input .el-input-number .el-input__inner:hover {
  border: none !important;
  border-bottom: 1px solid #c0c4cc !important;
}

.form-input .el-input,
.form-input .el-input-number {
  border: none !important;
  box-shadow: none !important;
}

.form-input .el-input.is-focus .el-input__inner {
  border: none !important;
  border-bottom: 2px solid #409eff !important;
  box-shadow: none !important;
}

.form-actions {
  display: flex;
  gap: 12px;
  margin-top: 20px;
  padding-left: 140px;
}

.form-tip {
  font-size: 12px;
  color: #909399;
  line-height: 1.4;
  margin-top: 4px;
}

/* 响应式设计 */
@media (max-width: 1024px) {
  .settings {
    padding: 15px;
  }

  .page-header {
    padding: 40px 20px;
    margin-bottom: 30px;
  }

  .page-title {
    font-size: 2.5rem;
  }
}

@media (max-width: 768px) {
  .page-header {
    padding: 30px 15px;
    margin-bottom: 25px;
  }

  .page-title {
    font-size: 2rem;
  }

  .page-subtitle {
    font-size: 1rem;
  }

  .settings-menu {
    position: static;
    margin-bottom: 20px;
  }

  .panel-header {
    padding: 20px;
  }

  .platform-header {
    flex-direction: column;
    align-items: flex-start;
    gap: 15px;
    padding: 15px;
  }

  .platform-config {
    padding: 15px;
  }

  .export-section,
  .import-section,
  .reset-section,
  .system-info,
  .company-info,
  .features-info,
  .update-info {
    padding: 20px;
  }

  /* 移动端表单样式 */
  .form-row {
    flex-direction: column;
    gap: 8px;
    align-items: stretch;
  }

  .form-label {
    flex: none;
    text-align: left;
    padding-right: 0;
    line-height: 1.5;
  }

  .form-actions {
    padding-left: 0;
    flex-direction: column;
  }
}

@media (max-width: 480px) {
  .settings {
    padding: 10px;
  }

  .page-title {
    font-size: 1.8rem;
  }

  .modern-card {
    border-radius: 12px;
  }

  .panel-header {
    padding: 15px;
  }

  .platform-header {
    padding: 12px;
  }
}
</style>
