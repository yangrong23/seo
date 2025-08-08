#!/bin/bash

echo "🎨 启动SEO内容生成器前端服务..."

# 进入前端目录
cd seo-frontend

# 检查依赖是否安装
if [ ! -d "node_modules" ]; then
    echo "📦 首次启动，正在安装依赖..."
    npm install
fi

echo "🎯 启动前端开发服务器..."
npm run dev
