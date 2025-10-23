#!/bin/bash

echo "数据ETL工作流管理系统"
echo "========================"

# 获取脚本所在目录的父目录（项目根目录）
cd "$(dirname "$0")/.."

echo "正在安装依赖..."
pip install -e .

if [ $? -ne 0 ]; then
    echo "依赖安装失败，请检查Python环境"
    exit 1
fi

echo ""
echo "依赖安装完成！"
echo ""
echo "服务将在以下地址启动："
echo "  - API文档: http://localhost:8000/docs"
echo "  - ReDoc文档: http://localhost:8000/redoc"
echo "  - 健康检查: http://localhost:8000/health"
echo "  - API前缀: /api/v1"
echo ""
echo "按 Ctrl+C 停止服务器"
echo "========================"

uvicorn app.main:app --host 0.0.0.0 --port 8000 --reload
