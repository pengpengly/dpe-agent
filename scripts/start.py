#!/usr/bin/env python3
"""
启动脚本 - 数据ETL工作流管理系统
"""

import subprocess
import sys
import os


def install_dependencies():
    """安装项目依赖"""
    print("正在安装项目依赖...")
    try:
        # 获取脚本所在目录的父目录（项目根目录）
        project_root = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
        
        # 使用pip安装当前项目（开发模式）
        subprocess.check_call([sys.executable, "-m", "pip", "install", "-e", project_root])
        print("✅ 依赖安装完成")
        return True
    except subprocess.CalledProcessError as e:
        print(f"❌ 依赖安装失败: {e}")
        return False


def start_server():
    """启动服务器"""
    print("正在启动服务器...")
    try:
        # 获取脚本所在目录的父目录（项目根目录）
        project_root = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
        main_py_path = os.path.join(project_root, "main.py")
        
        # 切换到项目根目录
        os.chdir(project_root)
        subprocess.run([sys.executable, "-m", "uvicorn", "app.main:app", "--host", "0.0.0.0", "--port", "8000", "--reload"])
    except KeyboardInterrupt:
        print("\n👋 服务器已停止")
    except Exception as e:
        print(f"❌ 启动失败: {e}")


def main():
    """主函数"""
    print("🚀 数据ETL工作流管理系统")
    print("=" * 50)
    
    # 获取脚本所在目录的父目录（项目根目录）
    project_root = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
    requirements_path = os.path.join(project_root, "requirements.txt")
    
    # 检查pyproject.toml是否存在
    pyproject_path = os.path.join(project_root, "pyproject.toml")
    if not os.path.exists(pyproject_path):
        print("❌ 未找到pyproject.toml文件")
        return
    
    # 安装依赖
    if not install_dependencies():
        return
    
    print("\n📋 服务信息:")
    print("  - API文档: http://localhost:8000/docs")
    print("  - ReDoc文档: http://localhost:8000/redoc")
    print("  - 健康检查: http://localhost:8000/health")
    print("  - API前缀: /api/v1")
    print("\n按 Ctrl+C 停止服务器")
    print("=" * 50)
    
    # 启动服务器
    start_server()


if __name__ == "__main__":
    main()
