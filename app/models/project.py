from datetime import datetime
from typing import List, Optional, TYPE_CHECKING
from pydantic import BaseModel, Field
from uuid import UUID, uuid4

if TYPE_CHECKING:
    from .workflow import Workflow


class ProjectBase(BaseModel):
    """项目基础模型"""
    name: str = Field(..., description="项目名称")
    description: Optional[str] = Field(None, description="项目描述")


class ProjectCreate(ProjectBase):
    """创建项目请求模型"""
    pass


class ProjectUpdate(BaseModel):
    """更新项目请求模型"""
    name: Optional[str] = None
    description: Optional[str] = None


class Project(ProjectBase):
    """项目模型"""
    id: UUID = Field(default_factory=uuid4, description="项目ID")
    created_at: datetime = Field(default_factory=datetime.now, description="创建时间")
    updated_at: datetime = Field(default_factory=datetime.now, description="更新时间")

    class Config:
        from_attributes = True


class ProjectWithWorkflows(Project):
    """包含工作流的项目模型"""
    workflows: List["Workflow"] = Field(default_factory=list, description="项目下的工作流列表")
