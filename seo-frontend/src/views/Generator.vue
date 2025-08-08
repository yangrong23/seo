<template>
  <div class="generator">
    <div class="page-header">
      <div class="header-content">
        <div class="header-badge">
          <Edit class="badge-icon" />
          <span>AI驱动</span>
        </div>
        <h1 class="page-title">SEO内容生成器</h1>
        <p class="page-subtitle">基于先进AI技术，为不同平台生成专业的SEO优化内容，提升您的内容营销效果</p>
      </div>
    </div>

    <el-card class="generator-card modern-card">
      <el-form
        ref="formRef"
        :model="form"
        :rules="rules"
        class="generator-form"
      >
        <!-- 基本信息 -->
        <el-row :gutter="24">
          <el-col
            :xs="24"
            :md="12"
          >
            <el-form-item prop="topic">
              <label class="form-label">文章主题</label>
              <div class="form-input">
                <el-input
                  v-model="form.topic"
                  placeholder="请输入文章主题，如：企业数字化转型解决方案"
                  clearable
                />
              </div>
            </el-form-item>
          </el-col>
          <el-col
            :xs="24"
            :md="12"
          >
            <el-form-item prop="platform">
              <label class="form-label">目标平台</label>
              <div class="form-input">
                <el-select
                  v-model="form.platform"
                  placeholder="选择发布平台"
                  style="width: 100%"
                >
                  <el-option-group
                    v-for="group in platformGroups"
                    :key="group.label"
                    :label="group.label"
                  >
                    <el-option
                      v-for="platform in group.options"
                      :key="platform.value"
                      :label="platform.label"
                      :value="platform.value"
                    >
                      <span>{{ platform.label }}</span>
                      <span style="float: right; color: #8492a6; font-size: 13px">
                        {{ platform.description }}
                      </span>
                    </el-option>
                  </el-option-group>
                </el-select>
              </div>
            </el-form-item>
          </el-col>
        </el-row>

        <el-row :gutter="24">
          <el-col
            :xs="24"
            :md="12"
          >
            <el-form-item prop="articleType">
              <label class="form-label">文章类型</label>
              <div class="form-input">
                <el-select
                  v-model="form.articleType"
                  placeholder="选择文章类型"
                  style="width: 100%"
                >
                  <el-option
                    v-for="type in articleTypes"
                    :key="type.value"
                    :label="type.label"
                    :value="type.value"
                  >
                    <span>{{ type.label }}</span>
                    <span style="float: right; color: #8492a6; font-size: 13px">
                      {{ type.description }}
                    </span>
                  </el-option>
                </el-select>
              </div>
            </el-form-item>
          </el-col>
          <el-col
            :xs="24"
            :md="12"
          >
            <el-form-item>
              <label class="form-label">目标字数</label>
              <div class="form-input">
                <el-input-number
                  v-model="form.wordCount"
                  :min="500"
                  :max="5000"
                  :step="100"
                  style="width: 100%"
                />
              </div>
            </el-form-item>
          </el-col>
        </el-row>

        <!-- 关键词设置 -->
        <el-form-item prop="keywords">
          <label class="form-label">关键词</label>
          <div class="form-input">
            <el-input
              v-model="form.keywords"
              type="textarea"
              :rows="2"
              placeholder="请输入关键词，用逗号分隔，如：数字化转型,企业管理,技术解决方案"
            />
          </div>
        </el-form-item>

        <!-- 特殊要求 -->
        <el-form-item>
          <label class="form-label">特殊要求</label>
          <div class="form-input">
            <el-input
              v-model="form.specialRequirements"
              type="textarea"
              :rows="3"
              placeholder="其他特殊要求或补充说明（可选）"
            />
          </div>
        </el-form-item>

        <!-- 操作按钮 -->
        <div class="form-actions">
          <el-button
            type="primary"
            @click="generateStrategy"
            :loading="loading"
            size="large"
            class="primary-action-btn"
          >
            <template #icon><DocumentAdd /></template>
            生成策略
          </el-button>
          <el-button
            @click="resetForm"
            size="large"
            class="secondary-btn"
          >
            <template #icon><RefreshLeft /></template>
            重置表单
          </el-button>
        </div>
      </el-form>
    </el-card>

    <!-- 分步骤生成结果 -->
    <div
      v-if="currentStep > 1 || strategyContent || outlineContent || finalContent"
      class="step-results"
    >
      <!-- 步骤1: 策略生成 -->
      <el-card
        v-if="strategyContent"
        class="result-card modern-card"
      >
        <template #header>
          <div class="result-header">
            <div class="result-title">
              <Document class="result-icon" />
              <h3>步骤 1: 内容策略</h3>
              <div class="result-badge">AI生成</div>
            </div>
            <div class="result-actions">
              <el-button
                size="small"
                @click="copyStrategy"
                class="action-btn"
              >
                <template #icon><DocumentCopy /></template>
                复制
              </el-button>
            </div>
          </div>
        </template>

        <div class="result-content">
          <div class="feedback-section">
            <label class="feedback-label">修改建议（可选）：</label>
            <el-input
              v-model="strategyFeedback"
              type="textarea"
              :rows="3"
              placeholder="请输入修改建议，如：增加更多技术细节、调整关键词分布等"
            />
          </div>

          <div class="strategy-content">
            <pre>{{ strategyContent }}</pre>
          </div>

          <div class="step-actions">
            <el-button
              type="primary"
              @click="generateOutline"
              :loading="loading"
              size="large"
            >
              <template #icon><ArrowRight /></template>
              继续生成大纲
            </el-button>
            <el-button
              @click="regenerateStrategy"
              :loading="loading"
              size="large"
            >
              <template #icon><RefreshLeft /></template>
              重新生成策略
            </el-button>
          </div>
        </div>
      </el-card>

      <!-- 步骤2: 大纲生成 -->
      <el-card
        v-if="outlineContent"
        class="result-card modern-card"
      >
        <template #header>
          <div class="result-header">
            <div class="result-title">
              <Document class="result-icon" />
              <h3>步骤 2: 文章大纲</h3>
              <div class="result-badge">AI生成</div>
            </div>
            <div class="result-actions">
              <el-button
                size="small"
                @click="copyOutline"
                class="action-btn"
              >
                <template #icon><DocumentCopy /></template>
                复制
              </el-button>
            </div>
          </div>
        </template>

        <div class="result-content">
          <div class="feedback-section">
            <label class="feedback-label">修改建议（可选）：</label>
            <el-input
              v-model="outlineFeedback"
              type="textarea"
              :rows="3"
              placeholder="请输入修改建议，如：调整结构、增加章节等"
            />
          </div>

          <div class="outline-content">
            <pre>{{ outlineContent }}</pre>
          </div>

          <div class="step-actions">
            <el-button
              type="primary"
              @click="generateContent"
              :loading="loading"
              size="large"
            >
              <template #icon><ArrowRight /></template>
              生成完整内容
            </el-button>
            <el-button
              @click="regenerateOutline"
              :loading="loading"
              size="large"
            >
              <template #icon><RefreshLeft /></template>
              重新生成大纲
            </el-button>
          </div>
        </div>
      </el-card>

      <!-- 步骤3: 完整内容 -->
      <el-card
        v-if="finalContent"
        class="result-card modern-card"
      >
        <template #header>
          <div class="result-header">
            <div class="result-title">
              <Document class="result-icon" />
              <h3>步骤 3: 完整内容</h3>
              <div class="result-badge">AI生成</div>
            </div>
            <div class="result-actions">
              <el-button
                size="small"
                @click="copyContent"
                class="action-btn"
              >
                <template #icon><DocumentCopy /></template>
                复制
              </el-button>
              <el-button
                size="small"
                @click="downloadContent"
                class="action-btn"
              >
                <template #icon><Download /></template>
                下载
              </el-button>
              <el-button
                type="primary"
                size="small"
                @click="saveContent"
                class="primary-action-btn"
              >
                <template #icon><FolderAdd /></template>
                保存
              </el-button>
            </div>
          </div>
        </template>

        <div class="result-content">
          <div class="feedback-section">
            <label class="feedback-label">修改建议（可选）：</label>
            <el-input
              v-model="contentFeedback"
              type="textarea"
              :rows="3"
              placeholder="请输入修改建议，如：调整内容、优化表达等"
            />
          </div>

          <div class="content-preview">
            <div v-html="finalContent"></div>
          </div>

          <div class="step-actions">
            <el-button
              @click="regenerateContent"
              :loading="loading"
              size="large"
            >
              <template #icon><RefreshLeft /></template>
              重新生成内容
            </el-button>
            <el-button
              @click="resetAll"
              size="large"
            >
              <template #icon><RefreshLeft /></template>
              重新开始
            </el-button>
          </div>
        </div>
      </el-card>
    </div>
  </div>
</template>

<script setup>
import { ref, reactive } from 'vue'
import { ElMessage, ElMessageBox } from 'element-plus'
import {
  Edit,
  RefreshLeft,
  DocumentAdd,
  Document,
  DocumentCopy,
  Download,
  FolderAdd,
  ArrowRight,
} from '@element-plus/icons-vue'
import { backendApi } from '@/api'

const formRef = ref()
const loading = ref(false)
const result = ref(null)
const activeTab = ref('strategy')

const form = reactive({
  topic: '',
  platform: '',
  articleType: '',
  wordCount: 1500,
  keywords: '',
  specialRequirements: '',
  generateOptions: ['strategy', 'outline', 'content'],
})

const rules = {
  topic: [{ required: true, message: '请输入文章主题', trigger: 'blur' }],
  platform: [{ required: true, message: '请选择目标平台', trigger: 'change' }],
  articleType: [{ required: true, message: '请选择文章类型', trigger: 'change' }],
  keywords: [{ required: true, message: '请输入关键词', trigger: 'blur' }],
}

const platformGroups = [
  {
    label: '字节系平台',
    options: [
      { value: 'toutiao', label: '今日头条', description: '新闻热点、科普实用' },
      { value: 'douyin', label: '抖音', description: '情感强、快节奏、幽默' },
      { value: 'xigua', label: '西瓜视频', description: '深度解析、专业解读' },
    ],
  },
  {
    label: '阿里系平台',
    options: [
      { value: 'quark', label: '夸克', description: '知识权威、实用干货' },
      { value: 'baijiahao', label: '百家号', description: '权威专业、深度分析' },
      { value: 'taobao', label: '淘宝', description: '购买导向、产品展示' },
    ],
  },
  {
    label: '海外平台',
    options: [
      { value: 'google_discover', label: 'Google Discover', description: '专业、原生、专题' },
      { value: 'facebook_news', label: 'Facebook News', description: '新鲜事、社群内容' },
      { value: 'instagram_threads', label: 'Instagram Threads', description: '轻松好玩、视觉体验' },
      { value: 'youtube_shorts', label: 'YouTube Shorts', description: '剧情、悬念、知识融合' },
    ],
  },
  {
    label: '其他平台',
    options: [
      { value: 'xiaohongshu', label: '小红书', description: '轻松活泼、个性化体验' },
      { value: 'wechat', label: '微信公众号', description: '深度专业、逻辑清晰' },
      { value: 'zhihu', label: '知乎', description: '深度分析、逻辑严密' },
      { value: 'weibo', label: '微博', description: '简洁明了、重点突出' },
    ],
  },
]

const articleTypes = [
  { value: 'expertise', label: '专业输出', description: '技术干货' },
  { value: 'case_study', label: '客户案例', description: '成功故事' },
  { value: 'comparison', label: '测评对比', description: '产品对比' },
  { value: 'trend_analysis', label: '趋势分析', description: '行业洞察' },
]

// 分步骤生成状态
const currentStep = ref(1) // 1: 策略, 2: 大纲, 3: 内容
const strategyContent = ref('')
const outlineContent = ref('')
const finalContent = ref('')
const strategyFeedback = ref('')
const outlineFeedback = ref('')
const contentFeedback = ref('')

// 生成策略
const generateStrategy = async () => {
  try {
    await formRef.value.validate()
    loading.value = true
    ElMessage.info('AI正在生成策略，请稍候...')

    const strategyData = {
      topic: form.topic,
      platform_key: form.platform,
      article_type: form.articleType,
      word_count: form.wordCount,
      keywords: form.keywords,
      special_requirements: form.specialRequirements,
      feedback: strategyFeedback.value,
    }

    console.log('生成策略数据:', strategyData)

    const response = await backendApi.generateStrategy(strategyData)
    if (response.success) {
      strategyContent.value = response.data.strategy_content
      currentStep.value = 2
      ElMessage.success('策略生成成功！请审查并修改，然后继续生成大纲')
    } else {
      ElMessage.error('策略生成失败：' + response.message)
    }
  } catch (error) {
    console.error('生成策略失败:', error)
    if (error.code === 'ECONNABORTED') {
      ElMessage.error('策略生成超时，请稍后重试')
    } else {
      ElMessage.error('生成策略失败：' + (error.response?.data?.message || error.message))
    }
  } finally {
    loading.value = false
  }
}

// 生成大纲
const generateOutline = async () => {
  try {
    if (!strategyContent.value) {
      ElMessage.warning('请先生成策略')
      return
    }

    loading.value = true
    ElMessage.info('AI正在生成大纲，请稍候...')

    const outlineData = {
      topic: form.topic,
      platform_key: form.platform,
      article_type: form.articleType,
      word_count: form.wordCount,
      keywords: form.keywords,
      special_requirements: form.specialRequirements,
      strategy_content: strategyContent.value,
      feedback: outlineFeedback.value,
    }

    console.log('生成大纲数据:', outlineData)

    const response = await backendApi.generateOutline(outlineData)
    if (response.success) {
      outlineContent.value = response.data.outline_content
      currentStep.value = 3
      ElMessage.success('大纲生成成功！请审查并修改，然后生成完整内容')
    } else {
      ElMessage.error('大纲生成失败：' + response.message)
    }
  } catch (error) {
    console.error('生成大纲失败:', error)
    if (error.code === 'ECONNABORTED') {
      ElMessage.error('大纲生成超时，请稍后重试')
    } else {
      ElMessage.error('生成大纲失败：' + (error.response?.data?.message || error.message))
    }
  } finally {
    loading.value = false
  }
}

// 生成完整内容
const generateContent = async () => {
  try {
    if (!strategyContent.value || !outlineContent.value) {
      ElMessage.warning('请先生成策略和大纲')
      return
    }

    loading.value = true
    ElMessage.info('AI正在生成内容，这可能需要几分钟时间，请耐心等待...')

    const contentData = {
      topic: form.topic,
      platform_key: form.platform,
      article_type: form.articleType,
      word_count: form.wordCount,
      keywords: form.keywords,
      special_requirements: form.specialRequirements,
      strategy_content: strategyContent.value,
      outline_content: outlineContent.value,
      feedback: contentFeedback.value,
    }

    console.log('生成内容数据:', contentData)

    const response = await backendApi.generateContent(contentData)
    if (response.success) {
      finalContent.value = response.data.content
      ElMessage.success('内容生成成功！')
    } else {
      ElMessage.error('内容生成失败：' + response.message)
    }
  } catch (error) {
    console.error('生成内容失败:', error)
    if (error.code === 'ECONNABORTED') {
      ElMessage.error('内容生成超时，AI生成需要较长时间，请稍后重试')
    } else {
      ElMessage.error('生成内容失败：' + (error.response?.data?.message || error.message))
    }
  } finally {
    loading.value = false
  }
}

// 重置所有内容
const resetAll = () => {
  currentStep.value = 1
  strategyContent.value = ''
  outlineContent.value = ''
  finalContent.value = ''
  strategyFeedback.value = ''
  outlineFeedback.value = ''
  contentFeedback.value = ''
  result.value = {}
}

// 重新生成策略
const regenerateStrategy = async () => {
  await generateStrategy()
}

// 重新生成大纲
const regenerateOutline = async () => {
  await generateOutline()
}

// 重新生成内容
const regenerateContent = async () => {
  await generateContent()
}

// 复制策略内容
const copyStrategy = () => {
  navigator.clipboard.writeText(strategyContent.value)
  ElMessage.success('策略内容已复制到剪贴板')
}

// 复制大纲内容
const copyOutline = () => {
  navigator.clipboard.writeText(outlineContent.value)
  ElMessage.success('大纲内容已复制到剪贴板')
}

// 复制完整内容
const copyContent = () => {
  navigator.clipboard.writeText(finalContent.value)
  ElMessage.success('完整内容已复制到剪贴板')
}

// 下载内容
const downloadContent = () => {
  const blob = new Blob([finalContent.value], { type: 'text/markdown' })
  const url = URL.createObjectURL(blob)
  const a = document.createElement('a')
  a.href = url
  a.download = `${form.topic}_内容.md`
  document.body.appendChild(a)
  a.click()
  document.body.removeChild(a)
  URL.revokeObjectURL(url)
  ElMessage.success('内容已下载')
}

// 保存内容
const saveContent = () => {
  // 这里可以调用保存API
  ElMessage.success('内容已保存')
}

const resetForm = () => {
  formRef.value.resetFields()
  result.value = null
}

const saveTemplate = () => {
  ElMessage.success('模板保存成功！')
}

const copyResult = () => {
  // 复制结果到剪贴板
  ElMessage.success('内容已复制到剪贴板')
}

const downloadResult = () => {
  // 下载结果文件
  ElMessage.success('文件下载中...')
}

const saveResult = () => {
  // 保存到历史记录
  ElMessage.success('结果已保存到历史记录')
}
</script>

<style scoped>
.generator {
  max-width: 1200px;
  margin: 0 auto;
  padding: 40px 20px;
  animation: fadeInUp 0.6s ease-out;
}

.page-header {
  text-align: center;
  margin-bottom: 60px;
  padding: 60px 0;
  background: linear-gradient(135deg, #667eea 0%, #764ba2 100%);
  border-radius: 20px;
  color: white;
  position: relative;
  overflow: hidden;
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
  display: inline-flex;
  align-items: center;
  gap: 8px;
  background: rgba(255, 255, 255, 0.2);
  padding: 8px 16px;
  border-radius: 20px;
  font-size: 14px;
  font-weight: 500;
  margin-bottom: 20px;
  backdrop-filter: blur(10px);
}

.badge-icon {
  width: 16px;
  height: 16px;
}

.page-title {
  font-size: 3rem;
  font-weight: 700;
  margin: 0 0 20px 0;
  background: linear-gradient(45deg, #ffffff, #f0f0f0);
  -webkit-background-clip: text;
  -webkit-text-fill-color: transparent;
  background-clip: text;
}

.page-subtitle {
  font-size: 1.2rem;
  margin: 0;
  opacity: 0.9;
  max-width: 600px;
  margin: 0 auto;
  line-height: 1.6;
}

.modern-card {
  border-radius: 16px;
  box-shadow: 0 10px 30px rgba(0, 0, 0, 0.05);
  border: none;
  transition: all 0.3s ease;
  margin-bottom: 30px;
}

.modern-card:hover {
  transform: translateY(-2px);
  box-shadow: 0 15px 35px rgba(102, 126, 234, 0.15);
}

.generator-card {
  margin-bottom: 30px;
}

.form-actions {
  display: flex;
  gap: 15px;
  flex-wrap: wrap;
  justify-content: center;
  padding: 30px 0 20px 0;
}

.primary-action-btn {
  background: linear-gradient(135deg, #667eea 0%, #764ba2 100%) !important;
  border: none !important;
  padding: 12px 30px !important;
  border-radius: 25px !important;
  font-weight: 600 !important;
  transition: all 0.3s ease !important;
  box-shadow: 0 4px 15px rgba(102, 126, 234, 0.3) !important;
}

.primary-action-btn:hover {
  transform: translateY(-2px) !important;
  box-shadow: 0 8px 25px rgba(102, 126, 234, 0.4) !important;
}

.secondary-btn {
  border: 2px solid #e1e8ed !important;
  background: white !important;
  color: #5a6c7d !important;
  border-radius: 25px !important;
  padding: 10px 25px !important;
  font-weight: 500 !important;
  transition: all 0.3s ease !important;
}

.secondary-btn:hover {
  border-color: #667eea !important;
  color: #667eea !important;
  transform: translateY(-1px) !important;
}

.success-btn {
  background: linear-gradient(135deg, #4ecdc4 0%, #44a08d 100%) !important;
  border: none !important;
  border-radius: 25px !important;
  padding: 10px 25px !important;
  font-weight: 500 !important;
  transition: all 0.3s ease !important;
}

.success-btn:hover {
  transform: translateY(-1px) !important;
  box-shadow: 0 6px 20px rgba(78, 205, 196, 0.3) !important;
}

.result-card {
  margin-top: 30px;
  animation: slideInUp 0.5s ease-out;
}

.result-header {
  display: flex;
  justify-content: space-between;
  align-items: center;
  flex-wrap: wrap;
  gap: 20px;
}

.result-title {
  display: flex;
  align-items: center;
  gap: 12px;
}

.result-icon {
  width: 24px;
  height: 24px;
  color: #667eea;
}

.result-title h3 {
  margin: 0;
  color: #2c3e50;
  font-size: 1.5rem;
  font-weight: 600;
}

.result-badge {
  background: linear-gradient(135deg, #667eea, #764ba2);
  color: white;
  padding: 4px 12px;
  border-radius: 12px;
  font-size: 12px;
  font-weight: 500;
}

.result-actions {
  display: flex;
  gap: 10px;
  flex-wrap: wrap;
}

.action-btn {
  border-radius: 20px !important;
  padding: 8px 16px !important;
  font-weight: 500 !important;
  transition: all 0.3s ease !important;
}

.action-btn:hover {
  transform: translateY(-1px) !important;
}

.result-content {
  margin-top: 30px;
}

.strategy-content,
.outline-content {
  background: linear-gradient(135deg, #f8f9fa 0%, #e9ecef 100%);
  padding: 30px;
  border-radius: 16px;
  white-space: pre-wrap;
  font-family: 'SF Mono', 'Monaco', 'Menlo', monospace;
  font-size: 14px;
  line-height: 1.8;
  border: 1px solid #e1e8ed;
  box-shadow: 0 4px 12px rgba(0, 0, 0, 0.05);
  transition: all 0.3s ease;
}

.strategy-content:hover,
.outline-content:hover {
  transform: translateY(-1px);
  box-shadow: 0 6px 20px rgba(0, 0, 0, 0.08);
}

.content-preview {
  padding: 30px;
  background: white;
  border: 1px solid #e1e8ed;
  border-radius: 16px;
  line-height: 1.8;
  box-shadow: 0 4px 12px rgba(0, 0, 0, 0.05);
  transition: all 0.3s ease;
}

.content-preview:hover {
  transform: translateY(-1px);
  box-shadow: 0 6px 20px rgba(0, 0, 0, 0.08);
}

.seo-analysis {
  padding: 30px;
}

.seo-suggestions {
  margin-top: 30px;
  padding: 25px;
  background: linear-gradient(135deg, #f0f8ff 0%, #e6f3ff 100%);
  border-radius: 16px;
  border: 1px solid #b3d9ff;
  box-shadow: 0 4px 12px rgba(0, 123, 255, 0.1);
}

.seo-suggestions h4 {
  margin: 0 0 20px 0;
  color: #2c3e50;
  font-size: 1.2rem;
  font-weight: 600;
}

.seo-suggestions ul {
  margin: 0;
  padding-left: 0;
  list-style: none;
}

.seo-suggestions li {
  margin-bottom: 12px;
  color: #5a6c7d;
  padding: 8px 0;
  border-bottom: 1px solid rgba(0, 123, 255, 0.1);
  position: relative;
  padding-left: 20px;
}

.seo-suggestions li:before {
  content: '✓';
  position: absolute;
  left: 0;
  color: #28a745;
  font-weight: bold;
}

.seo-suggestions li:last-child {
  border-bottom: none;
}

/* 表单样式 */
.form-row {
  display: flex;
  flex-direction: column;
  margin-bottom: 20px;
  gap: 8px;
}

.form-label {
  font-weight: 600;
  color: #2c3e50;
  font-size: 14px;
  margin-bottom: 8px;
}

.form-input {
  width: 100%;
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
  justify-content: flex-start;
  flex-wrap: wrap;
  margin-top: 24px;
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

/* 分步骤结果样式 */
.step-results {
  margin-top: 24px;
  display: flex;
  flex-direction: column;
  gap: 24px;
}

.feedback-section {
  margin-bottom: 20px;
  padding: 16px;
  background: #f8f9fa;
  border-radius: 8px;
  border-left: 4px solid #409eff;
}

.feedback-label {
  display: block;
  font-weight: 600;
  color: #2c3e50;
  margin-bottom: 8px;
  font-size: 14px;
}

.step-actions {
  display: flex;
  gap: 12px;
  justify-content: flex-start;
  flex-wrap: wrap;
  margin-top: 20px;
  padding-top: 20px;
  border-top: 1px solid #e4e7ed;
}

.strategy-content,
.outline-content {
  background: #f8f9fa;
  padding: 16px;
  border-radius: 8px;
  border: 1px solid #e4e7ed;
  margin: 16px 0;
  white-space: pre-wrap;
  font-family: 'Monaco', 'Menlo', 'Ubuntu Mono', monospace;
  font-size: 13px;
  line-height: 1.6;
  max-height: 400px;
  overflow-y: auto;
}

.content-preview {
  background: #ffffff;
  padding: 20px;
  border-radius: 8px;
  border: 1px solid #e4e7ed;
  margin: 16px 0;
  line-height: 1.8;
  font-size: 14px;
}

.content-preview h1,
.content-preview h2,
.content-preview h3,
.content-preview h4 {
  color: #2c3e50;
  margin-top: 24px;
  margin-bottom: 12px;
}

.content-preview h1 {
  font-size: 24px;
  border-bottom: 2px solid #409eff;
  padding-bottom: 8px;
}

.content-preview h2 {
  font-size: 20px;
  color: #409eff;
}

.content-preview h3 {
  font-size: 18px;
  color: #606266;
}

.content-preview p {
  margin-bottom: 12px;
  color: #606266;
}

.content-preview ul,
.content-preview ol {
  margin-bottom: 12px;
  padding-left: 20px;
}

.content-preview li {
  margin-bottom: 6px;
  color: #606266;
}

/* 响应式设计 */
@media (max-width: 1024px) {
  .generator {
    padding: 20px 15px;
  }

  .page-header {
    padding: 40px 20px;
    margin-bottom: 40px;
  }

  .page-title {
    font-size: 2.5rem;
  }
}

@media (max-width: 768px) {
  .page-header {
    padding: 30px 15px;
    margin-bottom: 30px;
  }

  .page-title {
    font-size: 2rem;
  }

  .page-subtitle {
    font-size: 1rem;
  }

  .form-actions {
    flex-direction: column;
    align-items: center;
  }

  .form-actions .el-button {
    width: 100%;
    max-width: 300px;
  }

  .form-row {
    flex-direction: column;
    align-items: flex-start;
  }

  .form-label {
    margin-bottom: 8px;
    width: 100%;
  }

  .form-input {
    width: 100%;
  }

  .result-header {
    flex-direction: column;
    gap: 15px;
    align-items: flex-start;
  }

  .result-actions {
    width: 100%;
    justify-content: flex-start;
  }

  .strategy-content,
  .outline-content,
  .content-preview {
    padding: 20px;
  }

  .seo-suggestions {
    padding: 20px;
  }
}

@media (max-width: 480px) {
  .generator {
    padding: 15px 10px;
  }

  .page-title {
    font-size: 1.8rem;
  }

  .modern-card {
    border-radius: 12px;
  }

  .strategy-content,
  .outline-content,
  .content-preview {
    padding: 15px;
    font-size: 13px;
  }
}
</style>
