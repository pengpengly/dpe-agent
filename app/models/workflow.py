from datetime import datetime
from enum import Enum
from typing import List, Optional
from pydantic import BaseModel, Field
from uuid import UUID, uuid4

from .node import WorkflowNode


class WorkflowKind(str, Enum):
    """工作流类型枚举"""
    SYNC = "sync"
    PIPELINE = "pipeline"


class WorkflowMetadata(BaseModel):
    """工作流元数据"""
    kind: WorkflowKind = Field(..., description="工作流类型")
    name: str = Field(..., description="工作流名称")
    description: Optional[str] = Field(None, description="工作流描述")
    version: str = Field(default="1.0.0", description="版本号")
    owner: Optional[str] = Field(None, description="负责人")


class Workflow(BaseModel):
    """工作流模型"""
    metadata: WorkflowMetadata = Field(..., description="工作流元数据")
    nodes: List[WorkflowNode] = Field(..., description="节点列表")


class WorkflowBase(BaseModel):
    """工作流基础模型"""
    name: str = Field(..., description="工作流名称")
    description: Optional[str] = Field(None, description="工作流描述")
    kind: WorkflowKind = Field(..., description="工作流类型")
    config: dict = Field(default_factory=dict, description="工作流配置")


class WorkflowCreate(WorkflowBase):
    """创建工作流请求模型"""
    project_id: Optional[UUID] = Field(None, description="所属项目ID")
    workflow: Optional[Workflow] = Field(None, description="工作流DSL配置")


class WorkflowUpdate(BaseModel):
    """更新工作流请求模型"""
    name: Optional[str] = None
    description: Optional[str] = None
    config: Optional[dict] = None
    workflow: Optional[Workflow] = None


class WorkflowModel(WorkflowBase):
    """工作流数据模型"""
    id: UUID = Field(default_factory=uuid4, description="工作流ID")
    project_id: UUID = Field(..., description="所属项目ID")
    workflow: Optional[Workflow] = Field(None, description="工作流DSL配置")
    created_at: datetime = Field(default_factory=datetime.now, description="创建时间")
    updated_at: datetime = Field(default_factory=datetime.now, description="更新时间")

    class Config:
        from_attributes = True
