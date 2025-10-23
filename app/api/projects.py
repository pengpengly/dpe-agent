from typing import List
from uuid import UUID
from fastapi import APIRouter, HTTPException, Query

from app.models import (
    Project, ProjectCreate, ProjectUpdate, ProjectWithWorkflows
)
from app.services import project_service

# 项目路由
project_router = APIRouter(prefix="/projects", tags=["projects"])


@project_router.post("/", response_model=Project)
async def create_project(project_data: ProjectCreate):
    """创建项目"""
    project = project_service.create_project(project_data)
    return project


@project_router.get("/", response_model=List[Project])
async def get_projects(
    skip: int = Query(0, ge=0, description="跳过记录数"),
    limit: int = Query(100, ge=1, le=1000, description="返回记录数")
):
    """获取项目列表"""
    return project_service.get_projects(skip=skip, limit=limit)


@project_router.get("/{project_id}", response_model=Project)
async def get_project(project_id: UUID):
    """获取项目详情"""
    project = project_service.get_project(project_id)
    if not project:
        raise HTTPException(status_code=404, detail="项目不存在")
    return project


@project_router.get("/{project_id}/with-workflows", response_model=ProjectWithWorkflows)
async def get_project_with_workflows(project_id: UUID):
    """获取项目及其工作流"""
    project = project_service.get_project_with_workflows(project_id)
    if not project:
        raise HTTPException(status_code=404, detail="项目不存在")
    return project


@project_router.put("/{project_id}", response_model=Project)
async def update_project(project_id: UUID, project_data: ProjectUpdate):
    """更新项目"""
    project = project_service.update_project(project_id, project_data)
    if not project:
        raise HTTPException(status_code=404, detail="项目不存在")
    return project


@project_router.delete("/{project_id}")
async def delete_project(project_id: UUID):
    """删除项目"""
    success = project_service.delete_project(project_id)
    if not success:
        raise HTTPException(status_code=404, detail="项目不存在")
    return {"message": "项目删除成功"}
