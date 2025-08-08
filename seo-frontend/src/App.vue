<template>
  <div id="app">
    <!-- 应用主布局 -->
    <el-container class="layout-container">
      <!-- 顶部导航 -->
      <el-header class="header">
        <div class="header-content">
          <div class="logo">
            <h1>SEO内容生成器</h1>
            <span class="company">极客跳动</span>
          </div>
          <div class="nav-section">
            <el-menu
              :default-active="$route.path"
              class="nav-menu"
              mode="horizontal"
              router
            >
              <el-menu-item index="/">首页</el-menu-item>
              <el-menu-item index="/generator">内容生成</el-menu-item>
              <el-menu-item index="/history">历史记录</el-menu-item>
              <el-menu-item index="/settings">设置</el-menu-item>
            </el-menu>

            <div class="user-section">
              <div class="user-info">
                <span class="username">SEO内容生成器</span>
                <span class="status">● 运行中</span>
              </div>
            </div>
          </div>
        </div>
      </el-header>

      <!-- 主要内容区域 -->
      <el-main class="main-content">
        <router-view />
      </el-main>

      <!-- 底部 -->
      <el-footer class="footer">
        <div class="footer-content">
          <p>&copy; 2024 深圳极客跳动信息技术有限责任公司 | 电话：182-9280-8250</p>
          <p>地址：广东省深圳市宝安区新安街道海滨社区甲岸南路22号易尚创意科技大厦1608</p>
        </div>
      </el-footer>
    </el-container>
  </div>
</template>

<script setup>
import { onMounted } from 'vue'

onMounted(() => {
  console.log('SEO内容生成器已启动')
})
</script>

<style scoped>
.layout-container {
  min-height: 100vh;
  display: flex;
  flex-direction: column;
}

.header {
  background: linear-gradient(135deg, #667eea 0%, #764ba2 100%);
  color: white;
  padding: 0;
  box-shadow: 0 4px 20px rgba(102, 126, 234, 0.25);
  backdrop-filter: blur(10px);
  position: relative;
  z-index: 100;
}

.header-content {
  display: flex;
  justify-content: space-between;
  align-items: center;
  max-width: 1200px;
  margin: 0 auto;
  padding: 0 30px;
  height: 100%;
  position: relative;
}

.logo {
  display: flex;
  flex-direction: column;
  align-items: flex-start;
}

.logo h1 {
  margin: 0;
  font-size: 26px;
  font-weight: 800;
  letter-spacing: -0.5px;
  text-shadow: 0 2px 4px rgba(0, 0, 0, 0.1);
}

.logo .company {
  font-size: 11px;
  opacity: 0.85;
  font-weight: 500;
  margin-top: 2px;
  letter-spacing: 0.5px;
}

.nav-section {
  display: flex;
  align-items: center;
  gap: 30px;
}

.user-section {
  display: flex;
  align-items: center;
  gap: 15px;
}

.user-info {
  display: flex;
  align-items: center;
  gap: 12px;
}

.username {
  color: white;
  font-weight: 500;
  font-size: 14px;
}

.status {
  color: #4ade80;
  font-weight: 500;
  font-size: 12px;
  background: rgba(74, 222, 128, 0.1);
  padding: 2px 8px;
  border-radius: 12px;
  border: 1px solid rgba(74, 222, 128, 0.2);
}

.nav-menu {
  background: transparent;
  border: none;
}

.nav-menu .el-menu-item {
  color: white;
  border-bottom: 2px solid transparent;
  font-weight: 500;
  font-size: 15px;
  transition: all 0.3s ease;
  border-radius: 8px 8px 0 0;
  margin: 0 4px;
}

.nav-menu .el-menu-item:hover {
  background: rgba(255, 255, 255, 0.15);
  border-bottom-color: rgba(255, 255, 255, 0.8);
  transform: translateY(-2px);
}

.nav-menu .el-menu-item.is-active {
  background: rgba(255, 255, 255, 0.2);
  border-bottom-color: white;
  box-shadow: 0 2px 8px rgba(0, 0, 0, 0.1);
}

.main-content {
  background: linear-gradient(180deg, #f8f9ff 0%, #ffffff 100%);
  flex: 1;
  padding: 0;
  overflow-x: hidden;
  min-height: calc(100vh - 120px);
}

.footer {
  background: linear-gradient(135deg, #2c3e50 0%, #34495e 100%);
  color: white;
  text-align: center;
  padding: 40px 20px;
  margin-top: auto;
  box-shadow: 0 -4px 12px rgba(0, 0, 0, 0.1);
  min-height: 120px;
  display: flex;
  align-items: center;
  justify-content: center;
}

.footer-content {
  max-width: 1200px;
  margin: 0 auto;
  line-height: 1.6;
}

.footer-content p {
  margin: 10px 0;
  font-size: 14px;
  opacity: 0.9;
  word-wrap: break-word;
  overflow-wrap: break-word;
  white-space: normal;
}

/* 响应式设计 */
@media (max-width: 768px) {
  .footer {
    padding: 20px 15px;
  }

  .footer-content p {
    font-size: 12px;
    line-height: 1.5;
    margin: 6px 0;
  }
}

@media (max-width: 480px) {
  .footer {
    padding: 15px 10px;
  }

  .footer-content p {
    font-size: 11px;
    line-height: 1.4;
    margin: 4px 0;
  }

  /* 在小屏幕上分行显示 */
  .footer-content p:first-child {
    margin-bottom: 10px;
  }
}
</style>
