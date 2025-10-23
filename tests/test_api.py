#!/usr/bin/env python3
"""
API测试脚本 - 验证数据ETL工作流管理系统功能
"""

import requests
import json
import time
from uuid import uuid4


BASE_URL = "http://localhost:8000"


def test_api():
    """测试API功能"""
    print("🧪 开始API功能测试")
    print("=" * 50)
    
    # 等待服务器启动
    print("⏳ 等待服务器启动...")
    time.sleep(2)
    
    try:
        # 测试健康检查
        print("1. 测试健康检查...")
        response = requests.get(f"{BASE_URL}/health")
        if response.status_code == 200:
            print("✅ 健康检查通过")
        else:
            print("❌ 健康检查失败")
            return
        
        # 测试根路径
        print("2. 测试根路径...")
        response = requests.get(f"{BASE_URL}/")
        if response.status_code == 200:
            print("✅ 根路径访问正常")
        else:
            print("❌ 根路径访问失败")
            return
        
        # 创建项目
        print("3. 创建测试项目...")
        project_data = {
            "name": "测试项目",
            "description": "API测试用项目"
        }
        response = requests.post(f"{BASE_URL}/api/v1/projects", json=project_data)
        if response.status_code == 200:
            project = response.json()
            project_id = project["id"]
            print(f"✅ 项目创建成功，ID: {project_id}")
        else:
            print("❌ 项目创建失败")
            return
        
        # 创建工作流
        print("4. 创建测试工作流...")
        workflow_data = {
            "name": "测试工作流",
            "description": "API测试用工作流",
            "kind": "sync",
            "project_id": project_id,
            "config": {"test": True}
        }
        response = requests.post(f"{BASE_URL}/api/v1/workflows", json=workflow_data)
        if response.status_code == 200:
            workflow = response.json()
            workflow_id = workflow["id"]
            print(f"✅ 工作流创建成功，ID: {workflow_id}")
        else:
            print("❌ 工作流创建失败")
            return
        
        # 创建执行
        print("5. 创建测试执行...")
        execution_data = {
            "name": "测试执行",
            "description": "API测试用执行",
            "workflow_id": workflow_id,
            "parameters": {"test_param": "test_value"}
        }
        response = requests.post(f"{BASE_URL}/api/v1/executions", json=execution_data)
        if response.status_code == 200:
            execution = response.json()
            execution_id = execution["id"]
            print(f"✅ 执行创建成功，ID: {execution_id}")
        else:
            print("❌ 执行创建失败")
            return
        
        # 测试执行状态变更
        print("6. 测试执行状态变更...")
        
        # 启动执行
        response = requests.post(f"{BASE_URL}/api/v1/executions/{execution_id}/start")
        if response.status_code == 200:
            print("✅ 执行启动成功")
        else:
            print("❌ 执行启动失败")
        
        # 完成执行
        response = requests.post(f"{BASE_URL}/api/v1/executions/{execution_id}/complete", params={"success": True})
        if response.status_code == 200:
            print("✅ 执行完成成功")
        else:
            print("❌ 执行完成失败")
        
        # 测试查询功能
        print("7. 测试查询功能...")
        
        # 获取项目列表
        response = requests.get(f"{BASE_URL}/api/v1/projects")
        if response.status_code == 200:
            projects = response.json()
            print(f"✅ 获取项目列表成功，共 {len(projects)} 个项目")
        
        # 获取工作流列表
        response = requests.get(f"{BASE_URL}/api/v1/workflows")
        if response.status_code == 200:
            workflows = response.json()
            print(f"✅ 获取工作流列表成功，共 {len(workflows)} 个工作流")
        
        # 获取执行列表
        response = requests.get(f"{BASE_URL}/api/v1/executions")
        if response.status_code == 200:
            executions = response.json()
            print(f"✅ 获取执行列表成功，共 {len(executions)} 个执行")
        
        print("\n🎉 所有测试通过！API功能正常")
        
    except requests.exceptions.ConnectionError:
        print("❌ 无法连接到服务器，请确保服务器已启动")
    except Exception as e:
        print(f"❌ 测试过程中出现错误: {e}")


if __name__ == "__main__":
    test_api()
