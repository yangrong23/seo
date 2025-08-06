<template>
  <div class="home">
    <!-- 欢迎横幅 -->
    <div class="hero-section">
      <el-card class="hero-card">
        <div class="hero-content">
          <div class="hero-badge">AI驱动</div>
          <h1 class="hero-title">SEO内容生成器</h1>
          <p class="hero-subtitle">基于GPT-4的智能内容生成平台，为您的企业提供专业的多平台营销内容</p>
          <div class="hero-actions">
            <el-button type="primary" size="large" @click="$router.push('/generator')" class="pulse-animation">
              <el-icon><Edit /></el-icon>
              开始生成内容
            </el-button>
            <el-button size="large" @click="scrollToFeatures" class="learn-more-btn">
              <el-icon><InfoFilled /></el-icon>
              了解更多
            </el-button>
          </div>
          <div class="hero-stats-preview">
            <div class="hero-stat-item">
              <el-icon><Document /></el-icon>
              <span>1000+ 文章生成</span>
            </div>
            <div class="hero-stat-item">
              <el-icon><Star /></el-icon>
              <span>95% 客户满意度</span>
            </div>
          </div>
        </div>
      </el-card>
    </div>

    <!-- 核心特性 -->
    <div class="features-section" ref="featuresRef">
      <div class="section-header">
        <h2 class="section-title">核心特性</h2>
        <div class="section-subtitle">专业的内容生成能力，满足多种营销需求</div>
      </div>
      <el-row :gutter="30">
        <el-col :xs="24" :sm="12" :md="6" v-for="(feature, index) in features" :key="feature.title">
          <el-card class="feature-card" shadow="hover" :class="`feature-card-${index + 1}`">
            <div class="feature-icon">
              <el-icon :size="40"><component :is="feature.icon" /></el-icon>
            </div>
            <h3>{{ feature.title }}</h3>
            <p>{{ feature.description }}</p>

          </el-card>
        </el-col>
      </el-row>
    </div>

    <!-- 支持平台 -->
    <div class="platforms-section">
      <div class="section-header">
        <h2 class="section-title">支持平台</h2>
        <div class="section-subtitle">一次生成，多平台适配，满足不同平台内容需求</div>
      </div>
      <el-row :gutter="30">
        <el-col :xs="12" :sm="6" v-for="platform in platforms" :key="platform.name">
          <el-card class="platform-card" shadow="hover">
            <div class="platform-icon-wrapper">
              <div class="platform-icon">
                <el-icon :size="30"><component :is="platform.icon" /></el-icon>
              </div>
            </div>
            <h4>{{ platform.name }}</h4>
            <p>{{ platform.description }}</p>
            <el-button class="platform-btn" text>查看示例</el-button>
          </el-card>
        </el-col>
      </el-row>
    </div>

    <!-- 生成流程 -->
    <div class="process-section">
      <div class="section-header">
        <h2 class="section-title process-title">生成流程</h2>
        <div class="section-subtitle">简单五步，轻松生成高质量SEO内容</div>
      </div>
      <div class="process-steps-wrapper">
        <el-steps :active="0" finish-status="success" class="custom-steps">
          <el-step
            v-for="(step, index) in steps"
            :key="index"
            :title="step.title"
            :description="step.description"
          >
            <template #icon>
              <el-icon :size="20">
                <component :is="step.icon" />
              </el-icon>
            </template>
          </el-step>
        </el-steps>
      </div>
    </div>

    <!-- 统计数据 -->
    <div class="stats-section">
      <div class="stats-overlay"></div>
      <div class="stats-content">
        <div class="section-header light">
          <h2 class="section-title">数据亮点</h2>
          <div class="section-subtitle">我们的成果与客户反馈</div>
        </div>
        <el-row :gutter="30">
          <el-col :xs="12" :sm="6" v-for="(stat, index) in stats" :key="stat.label">
            <div class="stat-item" :class="`stat-item-${index + 1}`">
              <div class="stat-icon">
                <el-icon :size="24"><component :is="stat.icon" /></el-icon>
              </div>
              <div class="stat-number">{{ stat.value }}</div>
              <div class="stat-label">{{ stat.label }}</div>
            </div>
          </el-col>
        </el-row>
        <div class="stats-cta">
          <el-button type="primary" size="large" @click="$router.push('/generator')">
            <el-icon><Edit /></el-icon>
            立即体验
          </el-button>
        </div>
      </div>
    </div>
  </div>
</template>

<script setup>
import { ref, onMounted } from 'vue'
import {
  Edit,
  InfoFilled,
  Document,
  DataAnalysis,
  Setting,
  Check,
  Platform,
  ChatDotRound,
  Promotion,
  TrendCharts,
  Star,
  User,
  Collection,
  Medal
} from '@element-plus/icons-vue'

const featuresRef = ref(null)

const features = [
  {
    title: '专业输出',
    description: '技术干货、行业洞察、问题解决指南',
    icon: Star
  },
  {
    title: '客户案例',
    description: '成功故事、合作历程、成果展示',
    icon: DataAnalysis
  },
  {
    title: '测评对比',
    description: '产品对比、方案比较、技术选型分析',
    icon: TrendCharts
  },
  {
    title: '趋势分析',
    description: '行业趋势、技术发展、市场洞察',
    icon: Promotion
  }
]

const platforms = [
  {
    name: '小红书',
    description: '轻松活泼，图文并茂',
    icon: ChatDotRound
  },
  {
    name: '微信公众号',
    description: '深度专业，逻辑清晰',
    icon: Platform
  },
  {
    name: '微博',
    description: '简洁明了，重点突出',
    icon: Promotion
  },
  {
    name: '知乎',
    description: '深度分析，逻辑严密',
    icon: Document
  }
]

const steps = [
  {
    title: '内容策略',
    description: '目标受众分析、痛点识别',
    icon: DataAnalysis
  },
  {
    title: '文章大纲',
    description: '详细章节结构、SEO元数据',
    icon: Document
  },
  {
    title: '内容生成',
    description: '高质量文章内容生成',
    icon: Edit
  },
  {
    title: '质量检查',
    description: '可读性、SEO优化评估',
    icon: Check
  },
  {
    title: '内容优化',
    description: '根据反馈进行优化调整',
    icon: Setting
  }
]

const stats = [
  { value: '1000+', label: '生成文章', icon: Document },
  { value: '50+', label: '企业客户', icon: User },
  { value: '4', label: '支持平台', icon: Platform },
  { value: '95%', label: '客户满意度', icon: Medal }
]

const scrollToFeatures = () => {
  featuresRef.value?.scrollIntoView({ behavior: 'smooth' })
}

onMounted(() => {
  // 添加页面加载动画效果
  document.body.classList.add('page-loaded')
})
</script>

<style scoped>
.home {
  max-width: 1200px;
  margin: 0 auto;
  padding: 40px 30px;
}

/* 欢迎横幅 */
.hero-section {
  margin-bottom: 100px;
  position: relative;
}

.hero-card {
  background: linear-gradient(135deg, #667eea 0%, #764ba2 100%);
  border: none;
  color: white;
  overflow: hidden;
  position: relative;
  border-radius: 16px;
  box-shadow: 0 15px 30px rgba(102, 126, 234, 0.25);
}

.hero-card::before {
  content: '';
  position: absolute;
  top: -50%;
  left: -50%;
  width: 200%;
  height: 200%;
  background: radial-gradient(circle, rgba(255,255,255,0.1) 0%, rgba(255,255,255,0) 60%);
  transform: rotate(30deg);
  pointer-events: none;
}

.hero-content {
  text-align: center;
  padding: 60px 20px;
  position: relative;
  z-index: 1;
}

.hero-badge {
  display: inline-block;
  background-color: rgba(255, 255, 255, 0.2);
  color: white;
  font-size: 14px;
  font-weight: 600;
  padding: 6px 16px;
  border-radius: 20px;
  margin-bottom: 20px;
  backdrop-filter: blur(5px);
  box-shadow: 0 2px 10px rgba(0, 0, 0, 0.1);
  animation: fadeInDown 0.8s ease;
}

.hero-title {
  font-size: 52px;
  margin-bottom: 20px;
  font-weight: 800;
  letter-spacing: -0.5px;
  text-shadow: 0 2px 10px rgba(0, 0, 0, 0.2);
  animation: fadeInUp 0.8s ease 0.2s both;
}

.hero-subtitle {
  font-size: 18px;
  margin-bottom: 40px;
  opacity: 0.9;
  line-height: 1.6;
  max-width: 700px;
  margin-left: auto;
  margin-right: auto;
  animation: fadeInUp 0.8s ease 0.4s both;
}

.hero-actions {
  display: flex;
  gap: 20px;
  justify-content: center;
  flex-wrap: wrap;
  margin-bottom: 40px;
  animation: fadeInUp 0.8s ease 0.6s both;
}

.pulse-animation {
  animation: pulse 2s infinite;
  box-shadow: 0 8px 20px rgba(102, 126, 234, 0.4);
}

.learn-more-btn {
  background-color: rgba(255, 255, 255, 0.15);
  border: 1px solid rgba(255, 255, 255, 0.3);
  color: white;
  backdrop-filter: blur(5px);
}

.learn-more-btn:hover {
  background-color: rgba(255, 255, 255, 0.25);
  color: white;
}

.hero-stats-preview {
  display: flex;
  justify-content: center;
  gap: 30px;
  animation: fadeInUp 0.8s ease 0.8s both;
}

.hero-stat-item {
  display: flex;
  align-items: center;
  gap: 8px;
  background-color: rgba(255, 255, 255, 0.15);
  padding: 8px 16px;
  border-radius: 8px;
  font-size: 14px;
  font-weight: 500;
}

.hero-stat-item .el-icon {
  opacity: 0.8;
}

/* 章节标题 */
.section-header {
  text-align: center;
  margin-bottom: 80px;
  position: relative;
}

.section-title {
  font-size: 42px;
  margin-bottom: 20px;
  color: #2c3e50;
  font-weight: 800;
  position: relative;
  display: inline-block;
  letter-spacing: -0.5px;
}

.section-title::after {
  content: '';
  position: absolute;
  bottom: -12px;
  left: 50%;
  transform: translateX(-50%);
  width: 80px;
  height: 4px;
  background: linear-gradient(90deg, #667eea, #764ba2);
  border-radius: 4px;
  box-shadow: 0 2px 8px rgba(102, 126, 234, 0.3);
}

.section-subtitle {
  font-size: 18px;
  color: #7f8c8d;
  max-width: 700px;
  margin: 0 auto;
  line-height: 1.6;
  font-weight: 400;
}

.section-header.light .section-title,
.section-header.light .section-subtitle {
  color: white;
}

.section-header.light .section-title::after {
  background: white;
}

/* 生成流程标题特殊样式 */
.process-title::after {
  display: none;
}

/* 特性部分 */
.features-section,
.platforms-section,
.process-section {
  margin-bottom: 100px;
}

.feature-card,
.platform-card {
  text-align: center;
  padding: 30px 20px;
  height: 240px;
  display: flex;
  flex-direction: column;
  justify-content: center;
  transition: transform 0.3s cubic-bezier(0.4, 0, 0.2, 1), box-shadow 0.3s ease;
  border-radius: 12px;
  position: relative;
  overflow: hidden;
  border: none;
  will-change: transform;
}

.feature-card {
  background: linear-gradient(145deg, #ffffff 0%, #f8f9ff 100%);
  box-shadow: 0 12px 35px rgba(0, 0, 0, 0.08);
  border: 1px solid rgba(102, 126, 234, 0.08);
}

.feature-card:hover {
  transform: translateY(-8px);
  box-shadow: 0 16px 32px rgba(102, 126, 234, 0.2);
}

.feature-card-1 { 
  border-top: 4px solid #667eea;
  background: linear-gradient(145deg, #ffffff 0%, #f0f4ff 100%);
}
.feature-card-2 { 
  border-top: 4px solid #f6ad55;
  background: linear-gradient(145deg, #ffffff 0%, #fffaf0 100%);
}
.feature-card-3 { 
  border-top: 4px solid #fc8181;
  background: linear-gradient(145deg, #ffffff 0%, #fff5f5 100%);
}
.feature-card-4 { 
  border-top: 4px solid #68d391;
  background: linear-gradient(145deg, #ffffff 0%, #f0fff4 100%);
}

.feature-icon {
  margin-bottom: 25px;
  height: 70px;
  display: flex;
  align-items: center;
  justify-content: center;
  position: relative;
}

.feature-icon::before {
  content: '';
  position: absolute;
  width: 60px;
  height: 60px;
  border-radius: 50%;
  opacity: 0.1;
  z-index: 0;
}

.feature-card-1 .feature-icon::before { background: #667eea; }
.feature-card-2 .feature-icon::before { background: #f6ad55; }
.feature-card-3 .feature-icon::before { background: #fc8181; }
.feature-card-4 .feature-icon::before { background: #68d391; }

.feature-icon .el-icon {
  position: relative;
  z-index: 1;
}

.feature-card-1 .feature-icon { color: #667eea; }
.feature-card-2 .feature-icon { color: #f6ad55; }
.feature-card-3 .feature-icon { color: #fc8181; }
.feature-card-4 .feature-icon { color: #68d391; }

.feature-card h3 {
  margin: 0 0 15px;
  color: #2c3e50;
  font-size: 20px;
  font-weight: 600;
}

.feature-card p {
  color: #7f8c8d;
  font-size: 14px;
  line-height: 1.6;
  margin-bottom: 20px;
}



/* 平台部分 */
.platform-card {
  background: linear-gradient(145deg, #ffffff 0%, #f8f9ff 100%);
  height: 240px;
  box-shadow: 0 12px 35px rgba(0, 0, 0, 0.08);
  border: 1px solid rgba(102, 126, 234, 0.08);
  transition: all 0.4s cubic-bezier(0.4, 0, 0.2, 1);
}

.platform-card:hover {
  transform: translateY(-8px);
  box-shadow: 0 16px 32px rgba(102, 126, 234, 0.18);
}

.platform-icon-wrapper {
  width: 80px;
  height: 80px;
  border-radius: 50%;
  background: linear-gradient(135deg, #667eea 0%, #764ba2 100%);
  display: flex;
  align-items: center;
  justify-content: center;
  margin: 0 auto 20px;
  box-shadow: 0 6px 16px rgba(102, 126, 234, 0.2);
  position: relative;
}

.platform-icon {
  color: white;
  position: relative;
  z-index: 1;
}

.platform-card h4 {
  margin: 0 0 12px;
  color: #2c3e50;
  font-size: 20px;
  font-weight: 700;
  letter-spacing: -0.3px;
}

.platform-card p {
  color: #7f8c8d;
  font-size: 15px;
  line-height: 1.6;
  margin-bottom: 20px;
}

.platform-btn {
  margin-top: auto;
  color: #667eea;
  font-weight: 600;
  font-size: 14px;
  transition: color 0.2s ease;
}

.platform-btn:hover {
  color: #764ba2;
}

/* 流程部分 */
.process-section {
  background: #fafbff;
  padding: 80px 40px;
  border-radius: 24px;
  margin: 80px 0;
  position: relative;
  border: 1px solid #e2e8f0;
}

.process-steps-wrapper {
  position: relative;
  margin-top: 40px;
}

.custom-steps {
  background: #ffffff;
  padding: 60px 40px;
  border-radius: 16px;
  box-shadow: 0 4px 20px rgba(0, 0, 0, 0.08);
  border: 1px solid #e2e8f0;
  position: relative;
}

.custom-steps :deep(.el-steps) {
  display: flex;
  justify-content: space-between;
  align-items: flex-start;
}

.custom-steps :deep(.el-step) {
  display: flex;
  flex-direction: column;
  align-items: center;
  text-align: center;
  flex: 1;
}

.custom-steps :deep(.el-step__head) {
  border: 2px solid #d1d5db;
  background: #f8fafc;
  width: 56px;
  height: 56px;
  transition: all 0.3s ease;
  box-shadow: 0 2px 8px rgba(0, 0, 0, 0.15);
  display: flex;
  align-items: center;
  justify-content: center;
  margin: 0 auto;
  position: relative;
}

.custom-steps :deep(.el-step__main) {
  display: flex;
  flex-direction: column;
  align-items: center;
  text-align: center;
  margin-top: 16px;
  width: 100%;
}



.custom-steps :deep(.el-step__head):hover {
  transform: translateY(-2px);
  box-shadow: 0 4px 16px rgba(0, 0, 0, 0.15);
  border-color: #3b82f6;
}

.custom-steps :deep(.el-step__head.is-success) {
  background: #3b82f6;
  border-color: #3b82f6;
  box-shadow: 0 4px 16px rgba(59, 130, 246, 0.3);
}

.custom-steps :deep(.el-step__title) {
  font-weight: 600;
  color: #1f2937;
  font-size: 16px;
  margin-top: 16px;
  transition: all 0.3s ease;
}

.custom-steps :deep(.el-step):hover .el-step__title {
  color: #3b82f6;
}

.custom-steps :deep(.el-step__description) {
  color: #6b7280;
  font-size: 14px;
  margin-top: 8px;
  line-height: 1.4;
  font-weight: 400;
}

.custom-steps :deep(.el-step__line) {
  background: #e5e7eb;
  height: 2px;
}

.custom-steps :deep(.el-step__icon) {
  font-size: 20px;
  transition: all 0.3s ease;
  display: flex;
  align-items: center;
  justify-content: center;
  width: 100%;
  height: 100%;
}

.custom-steps :deep(.el-step__head.is-success) .el-step__icon {
  color: #ffffff;
}

.custom-steps :deep(.el-step__head:not(.is-success)) .el-step__icon {
  color: #1e40af;
  font-weight: 600;
}

/* 统计部分 */
.stats-section {
  background: linear-gradient(135deg, #667eea 0%, #764ba2 100%);
  padding: 80px 40px;
  border-radius: 20px;
  margin-bottom: 80px;
  position: relative;
  overflow: hidden;
  box-shadow: 0 20px 40px rgba(102, 126, 234, 0.3);
  border: 1px solid rgba(255, 255, 255, 0.1);
}

.stats-overlay {
  position: absolute;
  top: 0;
  left: 0;
  right: 0;
  bottom: 0;
  background-image: url("data:image/svg+xml,%3Csvg width='100' height='100' viewBox='0 0 100 100' xmlns='http://www.w3.org/2000/svg'%3E%3Cpath d='M11 18c3.866 0 7-3.134 7-7s-3.134-7-7-7-7 3.134-7 7 3.134 7 7 7zm48 25c3.866 0 7-3.134 7-7s-3.134-7-7-7-7 3.134-7 7 3.134 7 7 7zm-43-7c1.657 0 3-1.343 3-3s-1.343-3-3-3-3 1.343-3 3 1.343 3 3 3zm63 31c1.657 0 3-1.343 3-3s-1.343-3-3-3-3 1.343-3 3 1.343 3 3 3zM34 90c1.657 0 3-1.343 3-3s-1.343-3-3-3-3 1.343-3 3 1.343 3 3 3zm56-76c1.657 0 3-1.343 3-3s-1.343-3-3-3-3 1.343-3 3 1.343 3 3 3zM12 86c2.21 0 4-1.79 4-4s-1.79-4-4-4-4 1.79-4 4 1.79 4 4 4zm28-65c2.21 0 4-1.79 4-4s-1.79-4-4-4-4 1.79-4 4 1.79 4 4 4zm23-11c2.76 0 5-2.24 5-5s-2.24-5-5-5-5 2.24-5 5 2.24 5 5 5zm-6 60c2.21 0 4-1.79 4-4s-1.79-4-4-4-4 1.79-4 4 1.79 4 4 4zm29 22c2.76 0 5-2.24 5-5s-2.24-5-5-5-5 2.24-5 5 2.24 5 5 5zM32 63c2.76 0 5-2.24 5-5s-2.24-5-5-5-5 2.24-5 5 2.24 5 5 5zm57-13c2.76 0 5-2.24 5-5s-2.24-5-5-5-5 2.24-5 5 2.24 5 5 5zm-9-21c1.105 0 2-.895 2-2s-.895-2-2-2-2 .895-2 2 .895 2 2 2zM60 91c1.105 0 2-.895 2-2s-.895-2-2-2-2 .895-2 2 .895 2 2 2zM35 41c1.105 0 2-.895 2-2s-.895-2-2-2-2 .895-2 2 .895 2 2 2zM12 60c1.105 0 2-.895 2-2s-.895-2-2-2-2 .895-2 2 .895 2 2 2z' fill='%23ffffff' fill-opacity='0.05' fill-rule='evenodd'/%3E%3C/svg%3E");
  opacity: 0.5;
}

.stats-content {
  position: relative;
  z-index: 1;
}

.stat-item {
  text-align: center;
  color: white;
  background-color: rgba(255, 255, 255, 0.1);
  border-radius: 12px;
  padding: 25px 15px;
  backdrop-filter: blur(5px);
  transition: transform 0.3s ease, box-shadow 0.3s ease;
}

.stat-item:hover {
  transform: translateY(-5px);
  box-shadow: 0 10px 20px rgba(0, 0, 0, 0.1);
}

.stat-icon {
  margin-bottom: 15px;
  opacity: 0.8;
}

.stat-number {
  font-size: 36px;
  font-weight: bold;
  margin-bottom: 10px;
}

.stat-label {
  font-size: 16px;
  opacity: 0.9;
}

.stats-cta {
  text-align: center;
  margin-top: 40px;
}

/* 动画 */
@keyframes fadeInUp {
  from {
    opacity: 0;
    transform: translateY(20px);
  }
  to {
    opacity: 1;
    transform: translateY(0);
  }
}

@keyframes fadeInDown {
  from {
    opacity: 0;
    transform: translateY(-20px);
  }
  to {
    opacity: 1;
    transform: translateY(0);
  }
}

@keyframes pulse {
  0% {
    box-shadow: 0 0 0 0 rgba(102, 126, 234, 0.7);
  }
  70% {
    box-shadow: 0 0 0 10px rgba(102, 126, 234, 0);
  }
  100% {
    box-shadow: 0 0 0 0 rgba(102, 126, 234, 0);
  }
}

/* 响应式调整 */
@media (max-width: 768px) {
  .home {
    padding: 20px 15px;
  }
  
  .hero-title {
    font-size: 32px;
  }
  
  .hero-subtitle {
    font-size: 16px;
  }
  
  .section-title {
    font-size: 32px;
  }
  
  .section-subtitle {
    font-size: 16px;
  }
  
  .hero-content {
    padding: 40px 15px;
  }
  
  .hero-stats-preview {
    flex-direction: column;
    gap: 15px;
  }
  
  .hero-actions {
    flex-direction: column;
    align-items: center;
  }
  
  .features-section,
  .platforms-section,
  .process-section {
    margin-bottom: 60px;
  }
  
  .stats-section {
    padding: 50px 20px;
    margin-bottom: 50px;
  }
  
  .section-header {
    margin-bottom: 50px;
  }
  
  .feature-card,
  .platform-card {
    margin-bottom: 20px;
  }
  
  .custom-steps {
    padding: 30px 20px;
  }
}
</style>