#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""
数据模型定义
Data Models Definition
"""

from enum import Enum
from typing import List, Optional, Dict, Any
from pydantic import BaseModel, Field


class Language(str, Enum):
    """支持的语言"""
    ZH_CN = "zh_cn"  # 简体中文
    ZH_TW = "zh_tw"  # 繁体中文
    EN = "en"        # English


class Tone(str, Enum):
    """语气类型"""
    POLITE = "polite"      # 礼貌委婉
    HUMOROUS = "humorous"  # 幽默风趣
    DIRECT = "direct"      # 直接明了
    PROFESSIONAL = "professional"  # 专业正式
    EMPATHETIC = "empathetic"      # 同理心


class Category(str, Enum):
    """场景分类"""
    WORK = "work"          # 工作相关
    SOCIAL = "social"      # 社交场合
    DATE = "date"          # 约会/感情
    MONEY = "money"        # 借钱/财务
    INVITATION = "invitation"  # 邀请活动
    REQUEST = "request"    # 他人请求
    FAVOR = "favor"        # 求助/帮忙
    OTHER = "other"        # 其他


class ExportFormat(str, Enum):
    """导出格式"""
    TEXT = "text"
    JSON = "json"
    MARKDOWN = "markdown"
    YAML = "yaml"


class RejectionConfig(BaseModel):
    """拒绝理由生成配置"""
    language: Language = Field(default=Language.ZH_CN, description="输出语言")
    tone: Tone = Field(default=Tone.POLITE, description="语气类型")
    category: Category = Field(default=Category.OTHER, description="场景分类")
    count: int = Field(default=3, ge=1, le=10, description="生成数量")
    custom_context: Optional[str] = Field(default=None, description="自定义上下文")
    include_alternatives: bool = Field(default=True, description="是否包含替代建议")
    
    class Config:
        use_enum_values = True


class RejectionResult(BaseModel):
    """生成的拒绝理由结果"""
    id: str = Field(description="唯一标识")
    content: str = Field(description="拒绝理由内容")
    language: str = Field(description="语言")
    tone: str = Field(description="语气")
    category: str = Field(description="场景分类")
    alternatives: Optional[List[str]] = Field(default=None, description="替代建议")
    tips: Optional[str] = Field(default=None, description="使用建议")
    created_at: str = Field(description="创建时间")
    
    class Config:
        use_enum_values = True


class BatchResult(BaseModel):
    """批量生成结果"""
    total: int = Field(description="总数")
    results: List[RejectionResult] = Field(description="结果列表")
    config: RejectionConfig = Field(description="使用的配置")


class APICreateRequest(BaseModel):
    """API创建请求"""
    language: Language = Field(default=Language.ZH_CN)
    tone: Tone = Field(default=Tone.POLITE)
    category: Category = Field(default=Category.OTHER)
    count: int = Field(default=3, ge=1, le=10)
    custom_context: Optional[str] = Field(default=None)
    include_alternatives: bool = Field(default=True)


class APIResponse(BaseModel):
    """API响应"""
    success: bool = Field(description="是否成功")
    data: Optional[Any] = Field(default=None, description="响应数据")
    message: Optional[str] = Field(default=None, description="消息")
    error: Optional[str] = Field(default=None, description="错误信息")
