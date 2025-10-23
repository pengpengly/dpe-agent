"""
项目服务模块 - 使用模块级函数而非class
"""
from typing import List, Optional
from uuid import UUID
from datetime import datetime

from app.models import (
    Project, ProjectCreate, ProjectUpdate, ProjectWithWorkflows
)

# 模块级数据存储
_projects = {}
_workflows = {}


def create_project(project_data: ProjectCreate) -> Project:
    """创建项目"""
    project = Project(**project_data.dict())
    _projects[project.id] = project
    return project


def get_project(project_id: UUID) -> Optional[Project]:
    """获取项目"""
    return _projects.get(project_id)


def get_projects(skip: int = 0, limit: int = 100) -> List[Project]:
    """获取项目列表"""
    projects = list(_projects.values())
    return projects[skip:skip + limit]


def update_project(project_id: UUID, project_data: ProjectUpdate) -> Optional[Project]:
    """更新项目"""
    project = _projects.get(project_id)
    if not project:
        return None
    
    update_data = project_data.dict(exclude_unset=True)
    for field, value in update_data.items():
        setattr(project, field, value)
    
    project.updated_at = datetime.now()
    return project


def delete_project(project_id: UUID) -> bool:
    """删除项目"""
    if project_id in _projects:
        del _projects[project_id]
        # 同时删除项目下的工作流
        workflow_ids = [wf_id for wf_id, wf in _workflows.items() 
                      if wf.project_id == project_id]
        for wf_id in workflow_ids:
            del _workflows[wf_id]
        return True
    return False


def get_project_with_workflows(project_id: UUID) -> Optional[ProjectWithWorkflows]:
    """获取项目及其工作流"""
    project = _projects.get(project_id)
    if not project:
        return None
    
    workflows = [wf for wf in _workflows.values() 
                if wf.project_id == project_id]
    
    project_dict = project.dict()
    project_dict['workflows'] = workflows
    return ProjectWithWorkflows(**project_dict)


# 导出工作流数据存储，供workflow_service使用
def get_workflows_storage():
    """获取工作流存储"""
    return _workflows


def get_projects_storage():
    """获取项目存储"""
    return _projects