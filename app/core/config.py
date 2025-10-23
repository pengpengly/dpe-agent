from pydantic_settings import BaseSettings
from typing import List


class Settings(BaseSettings):
    """应用配置"""
    
    # 应用信息
    app_name: str = "数据ETL工作流管理系统"
    app_version: str = "1.0.0"
    app_description: str = "基于FastAPI的数据ETL工作流管理API，支持项目、工作流和任务管理"
    
    # 服务器配置
    host: str = "0.0.0.0"
    port: int = 8000
    debug: bool = True
    
    # API配置
    api_prefix: str = "/api/v1"
    docs_url: str = "/docs"
    redoc_url: str = "/redoc"
    
    # CORS配置
    cors_origins: List[str] = ["http://localhost:3000", "http://localhost:8080"]
    
    # 数据库配置 (未来扩展使用)
    database_url: str = "sqlite:///./etl_workflow.db"
    
    class Config:
        env_file = "config.env"
        case_sensitive = False
        extra = "ignore"


# 创建全局配置实例
settings = Settings()
