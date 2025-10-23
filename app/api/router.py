from fastapi import APIRouter

from app.api.projects import project_router
from app.api.workflows import workflow_router

# 创建API路由汇总
api_router = APIRouter()

# 注册所有路由
api_router.include_router(project_router)
# 工作流路由需要包含在项目路由下
api_router.include_router(workflow_router)
