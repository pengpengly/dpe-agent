# 项目分层结构说明

## 📁 目录结构

```
dagster-agent/
├── app/                           # 🏠 应用主目录
│   ├── __init__.py               # 应用包初始化
│   ├── main.py                   # 🚀 FastAPI应用入口
│   ├── api/                      # 🌐 API路由层
│   │   ├── __init__.py           # API包初始化
│   │   ├── projects.py           # 📁 项目相关API路由
│   │   ├── workflows.py          # 🔄 工作流相关API路由
│   │   ├── jobs.py               # ⚙️ 任务相关API路由
│   │   └── router.py             # 🔗 路由汇总和注册
│   ├── core/                     # ⚙️ 核心配置层
│   │   ├── __init__.py           # 核心包初始化
│   │   └── config.py             # 🔧 应用配置管理
│   ├── models/                   # 🗃️ 数据模型层（预留）
│   │   └── __init__.py           # 模型包初始化
│   ├── schemas/                  # 📋 数据模式层
│   │   ├── __init__.py           # 模式包初始化
│   │   └── models.py             # 📝 Pydantic数据模型定义
│   └── services/                 # 🔧 业务逻辑层
│       ├── __init__.py           # 服务包初始化
│       ├── project_service.py    # 📁 项目服务
│       ├── workflow_service.py   # 🔄 工作流服务
│       └── execution_service.py  # ⚙️ 执行服务
├── tests/                        # 🧪 测试目录
│   ├── __init__.py               # 测试包初始化
│   └── test_api.py               # 🔍 API功能测试
├── pyproject.toml                # 📦 项目配置和依赖
├── config.env                    # ⚙️ 环境配置文件
├── start.py                      # 🐍 Python启动脚本
├── start.bat                     # 🪟 Windows启动脚本
├── start.sh                      # 🐧 Linux/Mac启动脚本
└── README.md                     # 📖 项目文档
```

## 🏗️ 架构分层说明

### 1. **API层** (`app/api/`)
- **职责**: 处理HTTP请求和响应
- **文件**:
  - `projects.py`: 项目相关API端点
  - `workflows.py`: 工作流相关API端点
  - `jobs.py`: 任务相关API端点
  - `router.py`: 路由汇总和注册

### 2. **服务层** (`app/services/`)
- **职责**: 业务逻辑处理
- **文件**:
  - `workflow_services.py`: 包含ProjectService、WorkflowService、JobService

### 3. **模式层** (`app/schemas/`)
- **职责**: 数据验证和序列化
- **文件**:
  - `models.py`: Pydantic模型定义（请求/响应模型）

### 4. **核心层** (`app/core/`)
- **职责**: 应用配置和核心功能
- **文件**:
  - `config.py`: 应用配置管理

### 5. **模型层** (`app/models/`)
- **职责**: 数据库模型（预留）
- **说明**: 未来可扩展数据库ORM模型

### 6. **测试层** (`tests/`)
- **职责**: 功能测试和API测试
- **文件**:
  - `test_api.py`: API功能测试脚本

## 🔄 数据流向

```
HTTP请求 → API层 → 服务层 → 模式层 → 响应
    ↓         ↓        ↓        ↓
  路由处理   业务逻辑   数据验证   返回结果
```

## 🎯 设计优势

1. **分层清晰**: 每层职责明确，便于维护
2. **模块化**: 按功能拆分，便于扩展
3. **可测试**: 独立的测试目录和测试文件
4. **可配置**: 统一的配置管理
5. **标准化**: 符合Python项目最佳实践

## 🚀 启动方式

- **Python脚本**: `python scripts/start.py`
- **Windows批处理**: `scripts/start.bat`
- **Linux/Mac脚本**: `./scripts/start.sh`
- **手动启动**: `uvicorn app.main:app --reload`
- **API测试**: `python tests/test_api.py`
