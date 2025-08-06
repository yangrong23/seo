<template>
  <div class="history">
    <div class="page-header">
      <div class="header-content">
        <div class="header-badge">
          <Clock class="badge-icon" />
          <span>数据管理</span>
        </div>
        <h1 class="page-title">历史记录</h1>
        <p class="page-subtitle">管理和查看您的所有SEO内容生成历史，轻松回顾和重用优质内容</p>
        <div class="header-actions">
          <el-input
            v-model="searchKeyword"
            placeholder="搜索历史记录..."
            class="search-input"
            clearable
          >
            <template #prefix>
              <el-icon><Search /></el-icon>
            </template>
          </el-input>
          <el-button type="danger" @click="clearHistory" class="danger-btn">
            <el-icon><Delete /></el-icon>
            清空历史
          </el-button>
        </div>
      </div>
    </div>
    
    <el-card class="history-card modern-card">

      <!-- 筛选器 -->
      <div class="filters modern-filters">
        <div class="filters-header">
          <h3 class="filters-title">筛选条件</h3>
          <el-button @click="resetFilters" class="reset-btn">
            <template #icon><RefreshLeft /></template>
            重置筛选
          </el-button>
        </div>
        <el-row :gutter="20" class="filters-row">
          <el-col :span="6">
            <div class="filter-item">
              <label class="filter-label">平台类型</label>
              <el-select v-model="filterPlatform" placeholder="选择平台" clearable class="filter-select">
                <el-option label="全部平台" value="" />
                <el-option label="公司官网" value="website" />
                <el-option label="微信公众号" value="wechat" />
                <el-option label="知乎" value="zhihu" />
                <el-option label="小红书" value="xiaohongshu" />
                <el-option label="微博" value="weibo" />
              </el-select>
            </div>
          </el-col>
          <el-col :span="6">
            <div class="filter-item">
              <label class="filter-label">内容类型</label>
              <el-select v-model="filterType" placeholder="选择类型" clearable class="filter-select">
                <el-option label="全部类型" value="" />
                <el-option label="专业输出" value="expertise" />
                <el-option label="客户案例" value="case_study" />
                <el-option label="测评对比" value="comparison" />
                <el-option label="趋势分析" value="trend_analysis" />
              </el-select>
            </div>
          </el-col>
          <el-col :span="12">
            <div class="filter-item">
              <label class="filter-label">创建时间</label>
              <el-date-picker
                v-model="dateRange"
                type="daterange"
                range-separator="至"
                start-placeholder="开始日期"
                end-placeholder="结束日期"
                format="YYYY-MM-DD"
                value-format="YYYY-MM-DD"
                class="date-picker"
              />
            </div>
          </el-col>
        </el-row>
      </div>

      <!-- 历史记录列表 -->
      <div class="history-list">
        <el-empty v-if="filteredHistory.length === 0" description="暂无历史记录" />
        <div v-else>
          <el-row :gutter="16">
            <el-col :xs="24" :sm="12" :lg="8" v-for="item in paginatedHistory" :key="item.id">
              <el-card class="history-item modern-card" shadow="hover">
                <div class="item-header">
                  <div class="item-title-wrapper">
                    <h3 class="item-title">{{ item.topic }}</h3>
                    <div class="item-status">
                      <div class="status-dot"></div>
                      <span class="status-text">已完成</span>
                    </div>
                  </div>
                  <el-dropdown @command="handleCommand" class="item-dropdown">
                    <el-button type="text" size="small" class="dropdown-btn">
                      <el-icon><MoreFilled /></el-icon>
                    </el-button>
                    <template #dropdown>
                      <el-dropdown-menu>
                        <el-dropdown-item :command="{action: 'view', item}">
                          <el-icon><View /></el-icon> 查看详情
                        </el-dropdown-item>
                        <el-dropdown-item :command="{action: 'edit', item}">
                          <el-icon><Edit /></el-icon> 重新编辑
                        </el-dropdown-item>
                        <el-dropdown-item :command="{action: 'copy', item}">
                          <el-icon><CopyDocument /></el-icon> 复制内容
                        </el-dropdown-item>
                        <el-dropdown-item :command="{action: 'download', item}">
                          <el-icon><Download /></el-icon> 下载文件
                        </el-dropdown-item>
                        <el-dropdown-item :command="{action: 'delete', item}" divided>
                          <el-icon><Delete /></el-icon> 删除记录
                        </el-dropdown-item>
                      </el-dropdown-menu>
                    </template>
                  </el-dropdown>
                </div>
                
                <div class="item-meta">
                  <el-tag :type="getPlatformTagType(item.platform)" size="small">
                    {{ getPlatformName(item.platform) }}
                  </el-tag>
                  <el-tag type="info" size="small">
                    {{ getTypeName(item.articleType) }}
                  </el-tag>
                  <span class="word-count">{{ item.wordCount }}字</span>
                </div>
                
                <div class="item-content">
                  <p class="keywords">
                    <el-icon><Key /></el-icon>
                    {{ item.keywords }}
                  </p>
                  <p class="audience">
                    <el-icon><User /></el-icon>
                    {{ item.targetAudience }}
                  </p>
                </div>
                
                <div class="item-stats">
                  <div class="stat-item">
                    <span class="stat-label">可读性</span>
                    <el-progress :percentage="item.seoScore?.readability || 0" :show-text="false" />
                  </div>
                  <div class="stat-item">
                    <span class="stat-label">SEO</span>
                    <el-progress :percentage="item.seoScore?.seoScore || 0" :show-text="false" />
                  </div>
                </div>
                
                <div class="item-footer">
                  <span class="create-time">
                    <Clock class="time-icon" />
                    {{ formatDate(item.createTime) }}
                  </span>
                  <div class="item-actions">
                    <el-button size="small" @click="viewItem(item)" class="view-btn">
                      <template #icon><View /></template>
                      查看
                    </el-button>
                    <el-button size="small" type="primary" @click="editItem(item)" class="edit-btn">
                      <template #icon><Edit /></template>
                      编辑
                    </el-button>
                  </div>
                </div>
              </el-card>
            </el-col>
          </el-row>
          
          <!-- 分页 -->
          <div class="pagination">
            <el-pagination
              v-model:current-page="currentPage"
              v-model:page-size="pageSize"
              :page-sizes="[6, 12, 24, 48]"
              :total="filteredHistory.length"
              layout="total, sizes, prev, pager, next, jumper"
              @size-change="handleSizeChange"
              @current-change="handleCurrentChange"
            />
          </div>
        </div>
      </div>
    </el-card>

    <!-- 详情对话框 -->
    <el-dialog v-model="detailVisible" title="历史记录详情" width="80%" top="5vh">
      <div v-if="selectedItem">
        <el-descriptions :column="2" border>
          <el-descriptions-item label="文章主题">{{ selectedItem.topic }}</el-descriptions-item>
          <el-descriptions-item label="目标平台">{{ getPlatformName(selectedItem.platform) }}</el-descriptions-item>
          <el-descriptions-item label="文章类型">{{ getTypeName(selectedItem.articleType) }}</el-descriptions-item>
          <el-descriptions-item label="字数">{{ selectedItem.wordCount }}</el-descriptions-item>
          <el-descriptions-item label="关键词" :span="2">{{ selectedItem.keywords }}</el-descriptions-item>
          <el-descriptions-item label="目标受众" :span="2">{{ selectedItem.targetAudience }}</el-descriptions-item>
          <el-descriptions-item label="创建时间" :span="2">{{ formatDate(selectedItem.createTime) }}</el-descriptions-item>
        </el-descriptions>
        
        <div class="detail-content">
          <el-tabs type="border-card">
            <el-tab-pane label="生成内容">
              <div class="content-preview" v-html="selectedItem.content"></div>
            </el-tab-pane>
            <el-tab-pane label="SEO分析" v-if="selectedItem.seoScore">
              <el-row :gutter="16">
                <el-col :span="6">
                  <el-statistic title="可读性评分" :value="selectedItem.seoScore.readability" suffix="/100" />
                </el-col>
                <el-col :span="6">
                  <el-statistic title="关键词密度" :value="selectedItem.seoScore.keywordDensity" suffix="%" />
                </el-col>
                <el-col :span="6">
                  <el-statistic title="内容独特性" :value="selectedItem.seoScore.uniqueness" suffix="/100" />
                </el-col>
                <el-col :span="6">
                  <el-statistic title="SEO优化度" :value="selectedItem.seoScore.seoScore" suffix="/100" />
                </el-col>
              </el-row>
            </el-tab-pane>
          </el-tabs>
        </div>
      </div>
      
      <template #footer>
        <el-button @click="detailVisible = false">关闭</el-button>
        <el-button type="primary" @click="editItem(selectedItem)">编辑</el-button>
      </template>
    </el-dialog>
  </div>
</template>

<script setup>
import { ref, computed, onMounted } from 'vue'
import { useRouter } from 'vue-router'
import { ElMessage, ElMessageBox } from 'element-plus'
import {
  Clock,
  Search,
  Delete,
  RefreshLeft,
  MoreFilled,
  View,
  Edit,
  CopyDocument,
  Download,
  Key,
  User
} from '@element-plus/icons-vue'

const router = useRouter()

const searchKeyword = ref('')
const filterPlatform = ref('')
const filterType = ref('')
const dateRange = ref([])
const currentPage = ref(1)
const pageSize = ref(12)
const detailVisible = ref(false)
const selectedItem = ref(null)

// 模拟历史数据
const historyData = ref([
  {
    id: 1,
    topic: '企业数字化转型解决方案',
    platform: 'website',
    articleType: 'expertise',
    wordCount: 2500,
    keywords: '数字化转型,企业管理,技术解决方案',
    targetAudience: '中小企业管理者、技术决策者',
    content: '<h1>企业数字化转型解决方案</h1><p>详细内容...</p>',
    seoScore: {
      readability: 85,
      keywordDensity: 2.3,
      uniqueness: 92,
      seoScore: 88
    },
    createTime: '2024-01-15 14:30:00'
  },
  {
    id: 2,
    topic: '小程序开发最佳实践',
    platform: 'wechat',
    articleType: 'case_study',
    wordCount: 1800,
    keywords: '小程序开发,微信生态,用户体验',
    targetAudience: '产品经理、开发者',
    content: '<h1>小程序开发最佳实践</h1><p>详细内容...</p>',
    seoScore: {
      readability: 90,
      keywordDensity: 2.8,
      uniqueness: 88,
      seoScore: 92
    },
    createTime: '2024-01-14 10:15:00'
  },
  {
    id: 3,
    topic: '2024年前端技术趋势分析',
    platform: 'zhihu',
    articleType: 'trend_analysis',
    wordCount: 3200,
    keywords: '前端技术,Vue3,React,技术趋势',
    targetAudience: '前端开发者、技术爱好者',
    content: '<h1>2024年前端技术趋势分析</h1><p>详细内容...</p>',
    seoScore: {
      readability: 82,
      keywordDensity: 3.1,
      uniqueness: 95,
      seoScore: 89
    },
    createTime: '2024-01-13 16:45:00'
  }
])

// 计算属性
const filteredHistory = computed(() => {
  let result = historyData.value
  
  // 搜索过滤
  if (searchKeyword.value) {
    result = result.filter(item => 
      item.topic.includes(searchKeyword.value) ||
      item.keywords.includes(searchKeyword.value)
    )
  }
  
  // 平台过滤
  if (filterPlatform.value) {
    result = result.filter(item => item.platform === filterPlatform.value)
  }
  
  // 类型过滤
  if (filterType.value) {
    result = result.filter(item => item.articleType === filterType.value)
  }
  
  // 日期过滤
  if (dateRange.value && dateRange.value.length === 2) {
    result = result.filter(item => {
      const itemDate = new Date(item.createTime).toISOString().split('T')[0]
      return itemDate >= dateRange.value[0] && itemDate <= dateRange.value[1]
    })
  }
  
  return result.sort((a, b) => new Date(b.createTime) - new Date(a.createTime))
})

const paginatedHistory = computed(() => {
  const start = (currentPage.value - 1) * pageSize.value
  const end = start + pageSize.value
  return filteredHistory.value.slice(start, end)
})

// 方法
const getPlatformName = (platform) => {
  const platforms = {
    website: '公司官网',
    wechat: '微信公众号',
    zhihu: '知乎',
    xiaohongshu: '小红书',
    weibo: '微博'
  }
  return platforms[platform] || platform
}

const getPlatformTagType = (platform) => {
  const types = {
    website: 'primary',
    wechat: 'success',
    zhihu: 'info',
    xiaohongshu: 'warning',
    weibo: 'danger'
  }
  return types[platform] || 'info'
}

const getTypeName = (type) => {
  const types = {
    expertise: '专业输出',
    case_study: '客户案例',
    comparison: '测评对比',
    trend_analysis: '趋势分析'
  }
  return types[type] || type
}

const formatDate = (dateStr) => {
  return new Date(dateStr).toLocaleString('zh-CN')
}

const resetFilters = () => {
  searchKeyword.value = ''
  filterPlatform.value = ''
  filterType.value = ''
  dateRange.value = []
  currentPage.value = 1
}

const clearHistory = async () => {
  try {
    await ElMessageBox.confirm('确定要清空所有历史记录吗？', '警告', {
      confirmButtonText: '确定',
      cancelButtonText: '取消',
      type: 'warning'
    })
    historyData.value = []
    ElMessage.success('历史记录已清空')
  } catch {
    // 用户取消
  }
}

const viewItem = (item) => {
  selectedItem.value = item
  detailVisible.value = true
}

const editItem = (item) => {
  // 跳转到生成器页面并填充数据
  router.push({
    path: '/generator',
    query: {
      topic: item.topic,
      platform: item.platform,
      articleType: item.articleType,
      keywords: item.keywords,
      targetAudience: item.targetAudience
    }
  })
}

const handleCommand = ({ action, item }) => {
  switch (action) {
    case 'view':
      viewItem(item)
      break
    case 'edit':
      editItem(item)
      break
    case 'copy':
      ElMessage.success('内容已复制到剪贴板')
      break
    case 'download':
      ElMessage.success('文件下载中...')
      break
    case 'delete':
      deleteItem(item)
      break
  }
}

const deleteItem = async (item) => {
  try {
    await ElMessageBox.confirm(`确定要删除"${item.topic}"吗？`, '确认删除', {
      confirmButtonText: '确定',
      cancelButtonText: '取消',
      type: 'warning'
    })
    const index = historyData.value.findIndex(h => h.id === item.id)
    if (index > -1) {
      historyData.value.splice(index, 1)
      ElMessage.success('删除成功')
    }
  } catch {
    // 用户取消
  }
}

const handleSizeChange = (size) => {
  pageSize.value = size
  currentPage.value = 1
}

const handleCurrentChange = (page) => {
  currentPage.value = page
}

onMounted(() => {
  // 组件挂载时的初始化逻辑
})
</script>

<style scoped>
.history {
  max-width: 1200px;
  margin: 0 auto;
  padding: 40px 20px;
  animation: fadeInUp 0.6s ease-out;
}

.page-header {
  text-align: center;
  margin-bottom: 60px;
  padding: 60px 0;
  background: linear-gradient(135deg, #4ecdc4 0%, #44a08d 100%);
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
  margin: 0 0 30px 0;
  opacity: 0.9;
  max-width: 600px;
  margin-left: auto;
  margin-right: auto;
  line-height: 1.6;
}

.header-actions {
  display: flex;
  gap: 15px;
  align-items: center;
  justify-content: center;
  flex-wrap: wrap;
}

.search-input {
  width: 300px;
}

.search-input .el-input__wrapper {
  background: rgba(255, 255, 255, 0.9) !important;
  border-radius: 25px !important;
  backdrop-filter: blur(10px);
}

.danger-btn {
  background: linear-gradient(135deg, #ff6b6b 0%, #ee5a52 100%) !important;
  border: none !important;
  border-radius: 25px !important;
  padding: 10px 20px !important;
  font-weight: 500 !important;
  transition: all 0.3s ease !important;
}

.danger-btn:hover {
  transform: translateY(-1px) !important;
  box-shadow: 0 6px 20px rgba(255, 107, 107, 0.3) !important;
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
  box-shadow: 0 15px 35px rgba(78, 205, 196, 0.15);
}

.history-card {
  margin-bottom: 30px;
}

.modern-filters {
  margin-bottom: 30px;
  padding: 30px;
  background: linear-gradient(135deg, #f8f9fa 0%, #e9ecef 100%);
  border-radius: 16px;
  border: 1px solid #e1e8ed;
  box-shadow: 0 4px 12px rgba(0, 0, 0, 0.05);
}

.filters-header {
  display: flex;
  justify-content: space-between;
  align-items: center;
  margin-bottom: 25px;
}

.filters-title {
  margin: 0;
  color: #2c3e50;
  font-size: 1.3rem;
  font-weight: 600;
}

.reset-btn {
  border: 2px solid #e1e8ed !important;
  background: white !important;
  color: #5a6c7d !important;
  border-radius: 20px !important;
  padding: 8px 16px !important;
  font-weight: 500 !important;
  transition: all 0.3s ease !important;
}

.reset-btn:hover {
  border-color: #4ecdc4 !important;
  color: #4ecdc4 !important;
  transform: translateY(-1px) !important;
}

.filters-row {
  margin: 0;
}

.filter-item {
  margin-bottom: 0;
}

.filter-label {
  display: block;
  margin-bottom: 8px;
  color: #5a6c7d;
  font-weight: 500;
  font-size: 14px;
}

.filter-select,
.date-picker {
  width: 100%;
}

.filter-select .el-input__wrapper,
.date-picker .el-input__wrapper {
  border-radius: 12px !important;
  border: 1px solid #e1e8ed !important;
  transition: all 0.3s ease !important;
}

.filter-select .el-input__wrapper:hover,
.date-picker .el-input__wrapper:hover {
  border-color: #4ecdc4 !important;
}

.history-list {
  margin-top: 30px;
}

.history-item {
  margin-bottom: 20px;
  transition: all 0.3s ease;
  animation: slideInUp 0.5s ease-out;
}

.history-item:hover {
  transform: translateY(-4px);
}

.item-header {
  display: flex;
  justify-content: space-between;
  align-items: flex-start;
  margin-bottom: 20px;
}

.item-title-wrapper {
  flex: 1;
  margin-right: 15px;
}

.item-title {
  margin: 0 0 8px 0;
  font-size: 1.1rem;
  font-weight: 600;
  color: #2c3e50;
  line-height: 1.4;
  display: -webkit-box;
  -webkit-line-clamp: 2;
  -webkit-box-orient: vertical;
  overflow: hidden;
}

.item-status {
  display: flex;
  align-items: center;
  gap: 6px;
}

.status-dot {
  width: 8px;
  height: 8px;
  border-radius: 50%;
  background: linear-gradient(135deg, #4ecdc4, #44a08d);
  animation: pulse 2s infinite;
}

.status-text {
  font-size: 12px;
  color: #4ecdc4;
  font-weight: 500;
}

.item-dropdown {
  opacity: 0.7;
  transition: opacity 0.3s ease;
}

.item-dropdown:hover {
  opacity: 1;
}

.dropdown-btn {
  border-radius: 50% !important;
  width: 32px !important;
  height: 32px !important;
  padding: 0 !important;
  transition: all 0.3s ease !important;
}

.dropdown-btn:hover {
  background: rgba(78, 205, 196, 0.1) !important;
  transform: scale(1.1) !important;
}

.item-meta {
  display: flex;
  gap: 10px;
  align-items: center;
  margin-bottom: 18px;
  flex-wrap: wrap;
}

.word-count {
  font-size: 12px;
  color: #5a6c7d;
  background: linear-gradient(135deg, #e9ecef, #f8f9fa);
  padding: 4px 10px;
  border-radius: 12px;
  border: 1px solid #e1e8ed;
  font-weight: 500;
}

.item-content {
  margin-bottom: 18px;
  padding: 15px;
  background: linear-gradient(135deg, #f8f9fa 0%, #e9ecef 100%);
  border-radius: 12px;
  border: 1px solid #e1e8ed;
}

.item-content p {
  margin: 6px 0;
  font-size: 13px;
  color: #5a6c7d;
  display: flex;
  align-items: center;
  gap: 8px;
  line-height: 1.5;
}

.keywords,
.audience {
  overflow: hidden;
  text-overflow: ellipsis;
  white-space: nowrap;
}

.item-stats {
  margin-bottom: 18px;
  padding: 15px;
  background: linear-gradient(135deg, #f0f8ff 0%, #e6f3ff 100%);
  border-radius: 12px;
  border: 1px solid #b3d9ff;
}

.stat-item {
  display: flex;
  align-items: center;
  gap: 12px;
  margin-bottom: 10px;
}

.stat-item:last-child {
  margin-bottom: 0;
}

.stat-label {
  font-size: 12px;
  color: #5a6c7d;
  width: 50px;
  flex-shrink: 0;
  font-weight: 500;
}

.item-footer {
  display: flex;
  justify-content: space-between;
  align-items: center;
  padding-top: 18px;
  border-top: 1px solid #e1e8ed;
}

.create-time {
  font-size: 12px;
  color: #5a6c7d;
  display: flex;
  align-items: center;
  gap: 6px;
  font-weight: 500;
}

.time-icon {
  width: 14px;
  height: 14px;
  color: #4ecdc4;
}

.item-actions {
  display: flex;
  gap: 10px;
}

.view-btn {
  border: 1px solid #e1e8ed !important;
  background: white !important;
  color: #5a6c7d !important;
  border-radius: 20px !important;
  padding: 6px 12px !important;
  font-weight: 500 !important;
  transition: all 0.3s ease !important;
}

.view-btn:hover {
  border-color: #4ecdc4 !important;
  color: #4ecdc4 !important;
  transform: translateY(-1px) !important;
}

.edit-btn {
  background: linear-gradient(135deg, #4ecdc4 0%, #44a08d 100%) !important;
  border: none !important;
  border-radius: 20px !important;
  padding: 6px 12px !important;
  font-weight: 500 !important;
  transition: all 0.3s ease !important;
}

.edit-btn:hover {
  transform: translateY(-1px) !important;
  box-shadow: 0 4px 12px rgba(78, 205, 196, 0.3) !important;
}

.pagination {
  margin-top: 40px;
  text-align: center;
  padding: 20px;
}

.detail-content {
  margin-top: 30px;
}

.content-preview {
  padding: 30px;
  background: linear-gradient(135deg, #fafafa 0%, #f0f0f0 100%);
  border-radius: 16px;
  line-height: 1.8;
  max-height: 500px;
  overflow-y: auto;
  border: 1px solid #e1e8ed;
  box-shadow: 0 4px 12px rgba(0, 0, 0, 0.05);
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

@keyframes pulse {
  0% {
    transform: scale(1);
    opacity: 1;
  }
  50% {
    transform: scale(1.2);
    opacity: 0.7;
  }
  100% {
    transform: scale(1);
    opacity: 1;
  }
}

/* 响应式设计 */
@media (max-width: 1024px) {
  .history {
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
  
  .header-actions {
    flex-direction: column;
    width: 100%;
  }
  
  .search-input {
    width: 100%;
    max-width: 400px;
  }
  
  .filters-header {
    flex-direction: column;
    gap: 15px;
    align-items: stretch;
  }
  
  .filters-row .el-col {
    margin-bottom: 20px;
  }
  
  .item-footer {
    flex-direction: column;
    gap: 15px;
    align-items: stretch;
  }
  
  .item-actions {
    justify-content: center;
  }
  
  .modern-filters {
    padding: 20px;
  }
}

@media (max-width: 480px) {
  .history {
    padding: 15px 10px;
  }
  
  .page-title {
    font-size: 1.8rem;
  }
  
  .modern-card {
    border-radius: 12px;
  }
  
  .item-content,
  .item-stats {
    padding: 12px;
  }
  
  .content-preview {
    padding: 20px;
  }
}
</style>