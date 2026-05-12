#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""
API服务器模块
API Server Module
"""

from typing import List, Optional
from datetime import datetime

from fastapi import FastAPI, HTTPException, Query
from fastapi.middleware.cors import CORSMiddleware
from pydantic import BaseModel

from . import __version__, __title__, __description__
from .core import RejectionGenerator
from .models import (
    RejectionConfig,
    RejectionResult,
    BatchResult,
    Language,
    Tone,
    Category,
    APICreateRequest,
    APIResponse,
)

# 创建FastAPI应用
app = FastAPI(
    title=__title__,
    description=__description__,
    version=__version__,
    docs_url="/docs",
    redoc_url="/redoc",
)

# 添加CORS中间件
app.add_middleware(
    CORSMiddleware,
    allow_origins=["*"],
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)

# 初始化生成器
generator = RejectionGenerator()


class HealthResponse(BaseModel):
    """健康检查响应"""
    status: str
    version: str
    timestamp: str


class CategoriesResponse(BaseModel):
    """分类列表响应"""
    categories: List[dict]


class TonesResponse(BaseModel):
    """语气列表响应"""
    tones: List[dict]


class LanguagesResponse(BaseModel):
    """语言列表响应"""
    languages: List[dict]


@app.get("/", response_model=APIResponse)
async def root():
    """根路径"""
    return APIResponse(
        success=True,
        data={
            "name": __title__,
            "description": __description__,
            "version": __version__,
            "docs": "/docs",
        },
        message="Welcome to RejectForge API"
    )


@app.get("/health", response_model=HealthResponse)
async def health():
    """健康检查"""
    return HealthResponse(
        status="healthy",
        version=__version__,
        timestamp=datetime.now().isoformat()
    )


@app.get("/categories", response_model=APIResponse)
async def get_categories(
    language: str = Query(default="zh_cn", description="语言代码")
):
    """获取所有场景分类"""
    try:
        categories = generator.get_categories(language)
        return APIResponse(
            success=True,
            data=categories,
            message="Categories retrieved successfully"
        )
    except Exception as e:
        raise HTTPException(status_code=500, detail=str(e))


@app.get("/tones", response_model=APIResponse)
async def get_tones(
    language: str = Query(default="zh_cn", description="语言代码")
):
    """获取所有语气类型"""
    try:
        tones = generator.get_tones(language)
        return APIResponse(
            success=True,
            data=tones,
            message="Tones retrieved successfully"
        )
    except Exception as e:
        raise HTTPException(status_code=500, detail=str(e))


@app.get("/languages", response_model=APIResponse)
async def get_languages():
    """获取所有支持的语言"""
    try:
        languages = generator.get_languages()
        return APIResponse(
            success=True,
            data=languages,
            message="Languages retrieved successfully"
        )
    except Exception as e:
        raise HTTPException(status_code=500, detail=str(e))


@app.post("/generate", response_model=APIResponse)
async def generate(request: APICreateRequest):
    """生成拒绝理由"""
    try:
        config = RejectionConfig(
            language=Language(request.language),
            tone=Tone(request.tone),
            category=Category(request.category),
            count=request.count,
            custom_context=request.custom_context,
            include_alternatives=request.include_alternatives
        )
        
        result = generator.generate(config)
        
        return APIResponse(
            success=True,
            data=result.model_dump(),
            message="Rejection reasons generated successfully"
        )
    except Exception as e:
        raise HTTPException(status_code=500, detail=str(e))


@app.get("/generate", response_model=APIResponse)
async def generate_get(
    language: str = Query(default="zh_cn", description="语言"),
    tone: str = Query(default="polite", description="语气"),
    category: str = Query(default="other", description="场景"),
    count: int = Query(default=3, ge=1, le=10, description="数量"),
    context: Optional[str] = Query(default=None, description="自定义上下文"),
):
    """生成拒绝理由 (GET方式)"""
    try:
        config = RejectionConfig(
            language=Language(language),
            tone=Tone(tone),
            category=Category(category),
            count=count,
            custom_context=context,
            include_alternatives=True
        )
        
        result = generator.generate(config)
        
        return APIResponse(
            success=True,
            data=result.model_dump(),
            message="Rejection reasons generated successfully"
        )
    except Exception as e:
        raise HTTPException(status_code=500, detail=str(e))


@app.get("/random", response_model=APIResponse)
async def random_rejection(
    language: str = Query(default="zh_cn", description="语言"),
):
    """随机生成一个拒绝理由"""
    try:
        import random
        
        tones = ["polite", "humorous", "direct", "professional", "empathetic"]
        categories = ["work", "social", "date", "money", "invitation", "request", "favor", "other"]
        
        config = RejectionConfig(
            language=Language(language),
            tone=Tone(random.choice(tones)),
            category=Category(random.choice(categories)),
            count=1,
            include_alternatives=False
        )
        
        result = generator.generate(config)
        
        return APIResponse(
            success=True,
            data=result.results[0].model_dump() if result.results else None,
            message="Random rejection reason generated"
        )
    except Exception as e:
        raise HTTPException(status_code=500, detail=str(e))


def start_server(host: str = "0.0.0.0", port: int = 8000, reload: bool = False):
    """启动服务器"""
    import uvicorn
    uvicorn.run(
        "rejectforge.server:app",
        host=host,
        port=port,
        reload=reload
    )


if __name__ == "__main__":
    start_server()
