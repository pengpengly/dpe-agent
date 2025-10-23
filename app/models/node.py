from enum import Enum
from typing import List, Optional
from pydantic import BaseModel, Field, field_validator


class NodeType(str, Enum):
    """节点类型枚举"""
    INPUT_DATASET = "Input.Dataset"
    OUTPUT_DATASET = "Output.Dataset"
    TRANSFORM = "Transform"


class TransactionType(str, Enum):
    """事务类型枚举"""
    SNAPSHOT = "SNAPSHOT"
    INCREMENTAL = "INCREMENTAL"
    STREAMING = "STREAMING"


class InputDatasetNode(BaseModel):
    """输入数据集节点"""
    id: str = Field(..., description="节点ID")
    type: NodeType = Field(default=NodeType.INPUT_DATASET, description="节点类型")
    dataset: str = Field(..., description="数据集名称")
    description: Optional[str] = Field(None, description="节点描述")

    @field_validator('type')
    @classmethod
    def validate_type(cls, v):
        if v != NodeType.INPUT_DATASET:
            raise ValueError('InputDatasetNode type must be Input.Dataset')
        return v


class TransformNode(BaseModel):
    """转换节点"""
    id: str = Field(..., description="节点ID")
    type: NodeType = Field(default=NodeType.TRANSFORM, description="节点类型")
    description: Optional[str] = Field(None, description="节点描述")
    transaction: Optional[TransactionType] = Field(None, description="事务类型")
    deps: List[str] = Field(default_factory=list, description="依赖的节点ID列表")
    sql: str = Field(..., description="SQL语句")

    @field_validator('type')
    @classmethod
    def validate_type(cls, v):
        if v != NodeType.TRANSFORM:
            raise ValueError('TransformNode type must be Transform')
        return v


class OutputDatasetNode(BaseModel):
    """输出数据集节点"""
    id: str = Field(..., description="节点ID")
    type: NodeType = Field(default=NodeType.OUTPUT_DATASET, description="节点类型")
    description: Optional[str] = Field(None, description="节点描述")
    output: str = Field(..., description="输出目标")
    transaction: Optional[TransactionType] = Field(None, description="事务类型")
    deps: List[str] = Field(default_factory=list, description="依赖的节点ID列表")
    sql: Optional[str] = Field(None, description="SQL语句")

    @field_validator('type')
    @classmethod
    def validate_type(cls, v):
        if v != NodeType.OUTPUT_DATASET:
            raise ValueError('OutputDatasetNode type must be Output.Dataset')
        return v

    @field_validator('deps')
    @classmethod
    def validate_deps(cls, v):
        if len(v) != 1:
            raise ValueError('OutputDatasetNode deps must contain exactly one dependency')
        return v


class WorkflowNode(BaseModel):
    """工作流节点联合类型"""
    node: InputDatasetNode | TransformNode | OutputDatasetNode = Field(..., description="具体节点")

    @field_validator('node')
    @classmethod
    def validate_node_type(cls, v):
        if not isinstance(v, (InputDatasetNode, TransformNode, OutputDatasetNode)):
            raise ValueError('Node must be one of InputDatasetNode, TransformNode, or OutputDatasetNode')
        return v
