#!/bin/bash

echo "🚀 启动SEO内容生成器完整系统..."
echo "=================================================="

# 检查后端是否已运行
if curl -s http://localhost:8000/ > /dev/null 2>&1; then
    echo "✅ 后端服务已在运行 (http://localhost:8000)"
else
    echo "🔧 启动后端服务..."
    cd backend
    python start_simple.py &
    BACKEND_PID=$!
    echo "✅ 后端服务已启动 (PID: $BACKEND_PID)"
    cd ..
    
    # 等待后端启动
    echo "⏳ 等待后端服务启动..."
    sleep 5
fi

# 检查前端是否已运行
if curl -s http://localhost:3000/ > /dev/null 2>&1; then
    echo "✅ 前端服务已在运行 (http://localhost:3000)"
else
    echo "🔧 启动前端服务..."
    cd seo-frontend
    npm run dev &
    FRONTEND_PID=$!
    echo "✅ 前端服务已启动 (PID: $FRONTEND_PID)"
    cd ..
    
    # 等待前端启动
    echo "⏳ 等待前端服务启动..."
    sleep 10
fi

echo ""
echo "🎉 系统启动完成！"
echo "=================================================="
echo "📱 前端地址: http://localhost:3000"
echo "🔧 后端地址: http://localhost:8000"
echo "📚 API文档: http://localhost:8000/docs"
echo "🔓 权限验证: 已禁用"
echo "🔑 API密钥: 使用默认DeepSeek密钥"
echo ""
echo "💡 使用说明:"
echo "   1. 打开浏览器访问 http://localhost:3000"
echo "   2. 选择平台和文章类型"
echo "   3. 输入主题和关键词"
echo "   4. 点击生成策略"
echo ""
echo "🛑 停止服务: 按 Ctrl+C"

# 等待用户中断
wait
