from typing import List, Optional
from uuid import UUID
from fastapi import APIRouter, HTTPException, Query, Path, Body

from app.models import (
    WorkflowModel, WorkflowCreate, WorkflowUpdate
)
from app.services import project_service, workflow_service

# 工作流路由 - 必须挂在project下
workflow_router = APIRouter(prefix="/{project_id}/workflows", tags=["workflows"])


@workflow_router.post("/", response_model=WorkflowModel)
async def create_workflow(
    project_id: UUID = Path(..., description="项目ID"),
    workflow_data: WorkflowCreate = Body(..., description="工作流创建数据")
):
    """在指定项目下创建工作流"""
    # 验证项目是否存在
    project = project_service.get_project(project_id)
    if not project:
        raise HTTPException(status_code=404, detail="项目不存在")
    
    # 设置项目ID
    workflow_data.project_id = project_id
    workflow = workflow_service.create_workflow(workflow_data)
    if not workflow:
        raise HTTPException(status_code=500, detail="创建工作流失败")
    return workflow


@workflow_router.get("/", response_model=List[WorkflowModel])
async def get_workflows(
    project_id: UUID = Path(..., description="项目ID"),
    skip: int = Query(0, ge=0, description="跳过记录数"),
    limit: int = Query(100, ge=1, le=1000, description="返回记录数")
):
    """获取指定项目下的工作流列表"""
    # 验证项目是否存在
    project = project_service.get_project(project_id)
    if not project:
        raise HTTPException(status_code=404, detail="项目不存在")
    
    return workflow_service.get_workflows(project_id=project_id, skip=skip, limit=limit)


@workflow_router.get("/{workflow_id}", response_model=WorkflowModel)
async def get_workflow(
    project_id: UUID = Path(..., description="项目ID"),
    workflow_id: UUID = Path(..., description="工作流ID")
):
    """获取指定项目下的工作流详情"""
    # 验证项目是否存在
    project = project_service.get_project(project_id)
    if not project:
        raise HTTPException(status_code=404, detail="项目不存在")
    
    workflow = workflow_service.get_workflow(workflow_id)
    if not workflow:
        raise HTTPException(status_code=404, detail="工作流不存在")
    
    # 验证工作流是否属于指定项目
    if workflow.project_id != project_id:
        raise HTTPException(status_code=404, detail="工作流不属于指定项目")
    
    return workflow




@workflow_router.put("/{workflow_id}", response_model=WorkflowModel)
async def update_workflow(
    project_id: UUID = Path(..., description="项目ID"),
    workflow_id: UUID = Path(..., description="工作流ID"),
    workflow_data: WorkflowUpdate = Body(..., description="工作流更新数据")
):
    """更新指定项目下的工作流"""
    # 验证项目是否存在
    project = project_service.get_project(project_id)
    if not project:
        raise HTTPException(status_code=404, detail="项目不存在")
    
    workflow = workflow_service.get_workflow(workflow_id)
    if not workflow:
        raise HTTPException(status_code=404, detail="工作流不存在")
    
    # 验证工作流是否属于指定项目
    if workflow.project_id != project_id:
        raise HTTPException(status_code=404, detail="工作流不属于指定项目")
    
    updated_workflow = workflow_service.update_workflow(workflow_id, workflow_data)
    if not updated_workflow:
        raise HTTPException(status_code=500, detail="更新工作流失败")
    return updated_workflow


@workflow_router.delete("/{workflow_id}")
async def delete_workflow(
    project_id: UUID = Path(..., description="项目ID"),
    workflow_id: UUID = Path(..., description="工作流ID")
):
    """删除指定项目下的工作流"""
    # 验证项目是否存在
    project = project_service.get_project(project_id)
    if not project:
        raise HTTPException(status_code=404, detail="项目不存在")
    
    workflow = workflow_service.get_workflow(workflow_id)
    if not workflow:
        raise HTTPException(status_code=404, detail="工作流不存在")
    
    # 验证工作流是否属于指定项目
    if workflow.project_id != project_id:
        raise HTTPException(status_code=404, detail="工作流不属于指定项目")
    
    success = workflow_service.delete_workflow(workflow_id)
    if not success:
        raise HTTPException(status_code=500, detail="删除工作流失败")
    return {"message": "工作流删除成功"}
