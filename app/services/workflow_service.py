"""
工作流服务模块 - 使用模块级函数而非class
"""
from typing import List, Optional
from uuid import UUID
from datetime import datetime

from app.models import (
    WorkflowModel, WorkflowCreate, WorkflowUpdate
)
from .project_service import get_workflows_storage, get_projects_storage, get_project


def create_workflow(workflow_data: WorkflowCreate) -> Optional[WorkflowModel]:
    """创建工作流"""
    # 检查项目是否存在
    _projects = get_projects_storage()
    if not _projects.get(workflow_data.project_id):
        return None
    
    workflow = WorkflowModel(**workflow_data.model_dump())
    _workflows = get_workflows_storage()
    _workflows[workflow.id] = workflow
    return workflow


def get_workflow(workflow_id: UUID) -> Optional[WorkflowModel]:
    """获取工作流"""
    _workflows = get_workflows_storage()
    return _workflows.get(workflow_id)


def get_workflows(project_id: Optional[UUID] = None, 
                 skip: int = 0, limit: int = 100) -> List[WorkflowModel]:
    """获取工作流列表"""
    _workflows = get_workflows_storage()
    workflows = list(_workflows.values())
    
    if project_id:
        workflows = [wf for wf in workflows if wf.project_id == project_id]
    
    return workflows[skip:skip + limit]


def update_workflow(workflow_id: UUID, workflow_data: WorkflowUpdate) -> Optional[WorkflowModel]:
    """更新工作流"""
    _workflows = get_workflows_storage()
    workflow = _workflows.get(workflow_id)
    if not workflow:
        return None
    
    update_data = workflow_data.model_dump(exclude_unset=True)
    for field, value in update_data.items():
        setattr(workflow, field, value)
    
    workflow.updated_at = datetime.now()
    return workflow


def delete_workflow(workflow_id: UUID) -> bool:
    """删除工作流"""
    _workflows = get_workflows_storage()
    if workflow_id in _workflows:
        del _workflows[workflow_id]
        return True
    return False