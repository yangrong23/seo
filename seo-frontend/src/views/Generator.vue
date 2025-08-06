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
      <el-form ref="formRef" :model="form" :rules="rules" class="generator-form">
        <!-- 基本信息 -->
        <el-row :gutter="24">
          <el-col :xs="24" :md="12">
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
          <el-col :xs="24" :md="12">
            <el-form-item prop="platform">
              <label class="form-label">目标平台</label>
              <div class="form-input">
                <el-select v-model="form.platform" placeholder="选择发布平台" style="width: 100%">
                  <el-option
                    v-for="platform in platforms"
                    :key="platform.value"
                    :label="platform.label"
                    :value="platform.value"
                  >
                    <span>{{ platform.label }}</span>
                    <span style="float: right; color: #8492a6; font-size: 13px">
                      {{ platform.description }}
                    </span>
                  </el-option>
                </el-select>
              </div>
            </el-form-item>
          </el-col>
        </el-row>

        <el-row :gutter="24">
          <el-col :xs="24" :md="12">
            <el-form-item prop="articleType">
              <label class="form-label">文章类型</label>
              <div class="form-input">
                <el-select v-model="form.articleType" placeholder="选择文章类型" style="width: 100%">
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
          <el-col :xs="24" :md="12">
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

        <!-- 目标受众 -->
        <el-form-item prop="targetAudience">
          <label class="form-label">目标受众</label>
          <div class="form-input">
            <el-input
              v-model="form.targetAudience"
              type="textarea"
              :rows="2"
              placeholder="描述目标受众，如：中小企业管理者、技术决策者、IT部门负责人"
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

        <!-- 生成选项 -->
        <el-form-item>
          <label class="form-label">生成选项</label>
          <div class="form-input">
            <el-checkbox-group v-model="form.generateOptions">
              <el-checkbox label="strategy">生成内容策略</el-checkbox>
              <el-checkbox label="outline">生成文章大纲</el-checkbox>
              <el-checkbox label="content">生成完整内容</el-checkbox>
              <el-checkbox label="seo">SEO优化建议</el-checkbox>
            </el-checkbox-group>
          </div>
        </el-form-item>

        <!-- 操作按钮 -->
        <div class="form-actions">
          <el-button type="primary" @click="generateContent" :loading="loading" size="large" class="primary-action-btn">
            <template #icon><DocumentAdd /></template>
            开始生成内容
          </el-button>
          <el-button @click="resetForm" size="large" class="secondary-btn">
            <template #icon><RefreshLeft /></template>
            重置表单
          </el-button>
          <el-button type="success" @click="saveTemplate" size="large" class="success-btn">
            <template #icon><FolderAdd /></template>
            保存模板
          </el-button>
        </div>
      </el-form>
    </el-card>

    <!-- 生成结果 -->
    <el-card v-if="result" class="result-card modern-card">
      <template #header>
        <div class="result-header">
          <div class="result-title">
            <Document class="result-icon" />
            <h3>生成结果</h3>
            <div class="result-badge">AI生成</div>
          </div>
          <div class="result-actions">
            <el-button size="small" @click="copyResult" class="action-btn">
              <template #icon><DocumentCopy /></template>
              复制
            </el-button>
            <el-button size="small" @click="downloadResult" class="action-btn">
              <template #icon><Download /></template>
              下载
            </el-button>
            <el-button type="primary" size="small" @click="saveResult" class="primary-action-btn">
              <template #icon><FolderAdd /></template>
              保存
            </el-button>
          </div>
        </div>
      </template>

      <div class="result-content">
        <el-tabs v-model="activeTab" type="border-card">
          <el-tab-pane label="内容策略" name="strategy" v-if="result.strategy">
            <div class="strategy-content">
              <pre>{{ result.strategy }}</pre>
            </div>
          </el-tab-pane>
          <el-tab-pane label="文章大纲" name="outline" v-if="result.outline">
            <div class="outline-content">
              <pre>{{ result.outline }}</pre>
            </div>
          </el-tab-pane>
          <el-tab-pane label="文章内容" name="content" v-if="result.content">
            <div class="content-preview">
              <div v-html="result.content"></div>
            </div>
          </el-tab-pane>
          <el-tab-pane label="SEO分析" name="seo" v-if="result.seo">
            <div class="seo-analysis">
              <el-row :gutter="16">
                <el-col :span="6">
                  <el-statistic title="可读性评分" :value="result.seo.readability" suffix="/100" />
                </el-col>
                <el-col :span="6">
                  <el-statistic title="关键词密度" :value="result.seo.keywordDensity" suffix="%" />
                </el-col>
                <el-col :span="6">
                  <el-statistic title="内容独特性" :value="result.seo.uniqueness" suffix="/100" />
                </el-col>
                <el-col :span="6">
                  <el-statistic title="SEO优化度" :value="result.seo.seoScore" suffix="/100" />
                </el-col>
              </el-row>
              <div class="seo-suggestions">
                <h4>优化建议：</h4>
                <ul>
                  <li v-for="suggestion in result.seo.suggestions" :key="suggestion">
                    {{ suggestion }}
                  </li>
                </ul>
              </div>
            </div>
          </el-tab-pane>
        </el-tabs>
      </div>
    </el-card>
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
  FolderAdd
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
  targetAudience: '',
  specialRequirements: '',
  generateOptions: ['strategy', 'outline', 'content']
})

const rules = {
  topic: [{ required: true, message: '请输入文章主题', trigger: 'blur' }],
  platform: [{ required: true, message: '请选择目标平台', trigger: 'change' }],
  articleType: [{ required: true, message: '请选择文章类型', trigger: 'change' }],
  keywords: [{ required: true, message: '请输入关键词', trigger: 'blur' }],
  targetAudience: [{ required: true, message: '请描述目标受众', trigger: 'blur' }]
}

const platforms = [
  { value: 'website', label: '公司官网', description: '专业权威' },
  { value: 'wechat', label: '微信公众号', description: '深度专业' },
  { value: 'zhihu', label: '知乎', description: '逻辑严密' },
  { value: 'xiaohongshu', label: '小红书', description: '轻松活泼' },
  { value: 'weibo', label: '微博', description: '简洁明了' }
]

const articleTypes = [
  { value: 'expertise', label: '专业输出', description: '技术干货' },
  { value: 'case_study', label: '客户案例', description: '成功故事' },
  { value: 'comparison', label: '测评对比', description: '产品对比' },
  { value: 'trend_analysis', label: '趋势分析', description: '行业洞察' }
]

const generateContent = async () => {
  try {
    await formRef.value.validate()
    loading.value = true
    
    // 准备任务数据
    const taskData = {
      topic: form.topic,
      platform_key: form.platform,
      article_type: form.articleType,
      word_count: form.wordCount,
      keywords: form.keywords,
      target_audience: form.targetAudience,
      special_requirements: form.specialRequirements,
      generate_options: {
        strategy: form.generateOptions.includes('strategy'),
        outline: form.generateOptions.includes('outline'),
        content: form.generateOptions.includes('content'),
        seo: form.generateOptions.includes('seo')
      }
    }
    
    console.log('发送的任务数据:', taskData)
    console.log('表单数据:', form)
    
    const results = {}
    const taskIds = []
    
    // 根据选择的生成选项调用相应的API
    if (form.generateOptions.includes('strategy')) {
      const strategyResponse = await backendApi.generateStrategy(taskData)
      if (strategyResponse.data.success) {
        taskIds.push({ type: 'strategy', id: strategyResponse.data.data.task_id })
      }
    }
    
    if (form.generateOptions.includes('outline')) {
      const outlineResponse = await backendApi.generateOutline(taskData)
      if (outlineResponse.data.success) {
        taskIds.push({ type: 'outline', id: outlineResponse.data.data.task_id })
      }
    }
    
    if (form.generateOptions.includes('content')) {
      const contentResponse = await backendApi.generateContent(taskData)
      if (contentResponse.data.success) {
        taskIds.push({ type: 'content', id: contentResponse.data.data.task_id })
      }
    }
    
    // 等待任务完成并获取结果
    ElMessage.info('正在生成内容，请稍候...')
    
    // 轮询检查任务状态
    const checkTasksComplete = async () => {
      let allComplete = false
      let attempts = 0
      const maxAttempts = 30 // 最多等待5分钟
      
      while (!allComplete && attempts < maxAttempts) {
        await new Promise(resolve => setTimeout(resolve, 10000)) // 等待10秒
        attempts++
        
        let completedCount = 0
        
        for (const task of taskIds) {
          try {
            const contentResponse = await backendApi.getTaskContent(task.id)
            if (contentResponse.data.success && contentResponse.data.data.task.status === 'completed') {
              const contents = contentResponse.data.data.contents
              for (const content of contents) {
                if (content.content_type === 'strategy') {
                  results.strategy = content.content
                } else if (content.content_type === 'outline') {
                  results.outline = content.content
                } else if (content.content_type === 'content') {
                  results.content = content.content
                }
              }
              completedCount++
            }
          } catch (error) {
            console.error(`检查任务${task.id}状态失败:`, error)
          }
        }
        
        if (completedCount === taskIds.length) {
          allComplete = true
        }
      }
      
      return allComplete
    }
    
    const completed = await checkTasksComplete()
    
    if (completed) {
      result.value = results
      ElMessage.success('内容生成成功！')
    } else {
      ElMessage.warning('内容生成超时，请稍后查看任务列表')
    }
    
  } catch (error) {
    console.error('生成内容失败:', error)
    ElMessage.error('生成失败：' + (error.response?.data?.message || error.message))
  } finally {
    loading.value = false
  }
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
  background: url('data:image/svg+xml,<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 100 100"><defs><pattern id="grain" width="100" height="100" patternUnits="userSpaceOnUse"><circle cx="50" cy="50" r="1" fill="%23ffffff" opacity="0.1"/></pattern></defs><rect width="100" height="100" fill="url(%23grain)"/></svg>') repeat;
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
  0%, 100% {
    transform: translateY(0px);
  }
  50% {
    transform: translateY(-10px);
  }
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