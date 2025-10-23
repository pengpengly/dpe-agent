# 数据ETL工作流管理系统

这是一个基于FastAPI构建的数据ETL工作流管理系统，提供项目、工作流和任务三种资源的RESTful API。

## 项目结构

```
dagster-agent/
├── app/                    # 应用主目录
│   ├── __init__.py
│   ├── api/                # API路由层
│   │   ├── __init__.py
│   │   ├── projects.py     # 项目相关API
│   │   ├── workflows.py    # 工作流相关API
│   │   ├── jobs.py         # 任务相关API
│   │   └── router.py       # 路由汇总
│   ├── core/               # 核心配置
│   │   ├── __init__.py
│   │   └── config.py       # 应用配置
│   ├── models/             # 数据模型（预留）
│   │   └── __init__.py
│   ├── schemas/            # 数据模式定义
│   │   ├── __init__.py
│   │   └── models.py       # Pydantic模型
│   └── services/           # 业务逻辑层
│       ├── __init__.py
│       └── workflow_services.py  # 业务服务
├── scripts/                # 启动脚本目录
│   ├── __init__.py
│   ├── start.py            # Python启动脚本
│   ├── start.bat           # Windows启动脚本
│   ├── start.sh            # Linux/Mac启动脚本
│   └── test_api.py         # API测试脚本
├── tests/                   # 测试目录
│   ├── __init__.py
│   └── test_api.py         # API测试
├── main.py                  # FastAPI应用入口
├── requirements.txt         # 项目依赖
├── config.env              # 环境配置
└── README.md               # 项目文档
```

## 功能特性

### 资源关系
- **Project（项目）**: 项目空间，包含多个工作流
- **Workflow（工作流）**: 工作流模板，基于kind字段区分类型（sync、pipeline等）
- **Execution（执行）**: 工作流的一次运行实例

### API接口

#### 项目管理
- `POST /api/v1/projects` - 创建项目
- `GET /api/v1/projects` - 获取项目列表
- `GET /api/v1/projects/{project_id}` - 获取项目详情
- `GET /api/v1/projects/{project_id}/with-workflows` - 获取项目及其工作流
- `PUT /api/v1/projects/{project_id}` - 更新项目
- `DELETE /api/v1/projects/{project_id}` - 删除项目

#### 工作流管理
- `POST /api/v1/workflows` - 创建工作流
- `GET /api/v1/workflows` - 获取工作流列表
- `GET /api/v1/workflows/{workflow_id}` - 获取工作流详情
- `GET /api/v1/workflows/{workflow_id}/with-executions` - 获取工作流及其执行
- `PUT /api/v1/workflows/{workflow_id}` - 更新工作流
- `DELETE /api/v1/workflows/{workflow_id}` - 删除工作流

#### 执行管理
- `POST /api/v1/executions` - 创建执行
- `GET /api/v1/executions` - 获取执行列表
- `GET /api/v1/executions/{execution_id}` - 获取执行详情
- `PUT /api/v1/executions/{execution_id}` - 更新执行
- `DELETE /api/v1/executions/{execution_id}` - 删除执行
- `POST /api/v1/executions/{execution_id}/start` - 启动执行
- `POST /api/v1/executions/{execution_id}/complete` - 完成执行
- `POST /api/v1/executions/{execution_id}/cancel` - 取消执行

## 快速开始

### 1. 安装依赖
```bash
pip install -r requirements.txt
```

### 2. 启动服务

#### 方法1: 使用批处理文件（Windows）
```bash
scripts/start.bat
```

#### 方法2: 使用Python脚本
```bash
python scripts/start.py
```

#### 方法3: 使用Shell脚本（Linux/Mac）
```bash
chmod +x scripts/start.sh
./scripts/start.sh
```

#### 方法4: 手动启动
```bash
uvicorn app.main:app --host 0.0.0.0 --port 8000 --reload
```

### 3. 访问API文档
- Swagger UI: http://localhost:8000/docs
- ReDoc: http://localhost:8000/redoc

### 4. 运行测试
```bash
python tests/test_api.py
```

## 使用示例

### 创建项目
```bash
curl -X POST "http://localhost:8000/api/v1/projects" \
     -H "Content-Type: application/json" \
     -d '{
       "name": "数据仓库项目",
       "description": "企业数据仓库ETL项目"
     }'
```

### 创建工作流
```bash
curl -X POST "http://localhost:8000/api/v1/workflows" \
     -H "Content-Type: application/json" \
     -d '{
       "name": "用户数据同步",
       "description": "从用户系统同步数据到数据仓库",
       "kind": "sync",
       "project_id": "项目ID",
       "config": {
         "source": "user_system",
         "target": "data_warehouse"
       }
     }'
```

### 创建执行
```bash
curl -X POST "http://localhost:8000/api/v1/executions" \
     -H "Content-Type: application/json" \
     -d '{
       "name": "用户数据同步执行",
       "description": "执行用户数据同步",
       "workflow_id": "工作流ID",
       "parameters": {
         "batch_size": 1000,
         "timeout": 3600
       }
     }'
```

## 技术栈

- **FastAPI**: 现代、快速的Web框架
- **Pydantic**: 数据验证和序列化
- **Uvicorn**: ASGI服务器
- **Python 3.8+**: 编程语言

## 注意事项

- 当前版本使用内存存储，重启后数据会丢失
- 生产环境建议集成数据库（如PostgreSQL、MySQL等）
- 建议添加认证和授权机制
- 可以扩展添加更多工作流类型和任务状态
