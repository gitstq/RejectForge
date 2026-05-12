#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""
核心功能模块
Core Functionality Module
"""

import os
import random
import uuid
from datetime import datetime
from typing import List, Optional, Dict, Any
from pathlib import Path

import yaml

from .models import (
    RejectionConfig,
    RejectionResult,
    BatchResult,
    Language,
    Tone,
    Category,
    ExportFormat,
)


class RejectionGenerator:
    """拒绝理由生成器核心类"""
    
    def __init__(self, data_path: Optional[str] = None):
        """
        初始化生成器
        
        Args:
            data_path: 数据文件路径，默认为内置数据
        """
        self.data_path = data_path or self._get_default_data_path()
        self.data = self._load_data()
    
    def _get_default_data_path(self) -> str:
        """获取默认数据文件路径"""
        module_dir = Path(__file__).parent
        return str(module_dir / "data" / "reasons.yaml")
    
    def _load_data(self) -> Dict[str, Any]:
        """加载数据文件"""
        try:
            with open(self.data_path, 'r', encoding='utf-8') as f:
                return yaml.safe_load(f)
        except Exception as e:
            raise RuntimeError(f"Failed to load data file: {e}")
    
    def generate(
        self,
        config: Optional[RejectionConfig] = None,
        **kwargs
    ) -> BatchResult:
        """
        生成拒绝理由
        
        Args:
            config: 生成配置
            **kwargs: 配置参数覆盖
            
        Returns:
            BatchResult: 批量生成结果
        """
        if config is None:
            config = RejectionConfig(**kwargs)
        else:
            # 更新配置
            for key, value in kwargs.items():
                if hasattr(config, key):
                    setattr(config, key, value)
        
        results = []
        for i in range(config.count):
            result = self._generate_single(config)
            results.append(result)
        
        return BatchResult(
            total=len(results),
            results=results,
            config=config
        )
    
    def _generate_single(self, config: RejectionConfig) -> RejectionResult:
        """生成单个拒绝理由"""
        lang = config.language.value if isinstance(config.language, Language) else config.language
        tone = config.tone.value if isinstance(config.tone, Tone) else config.tone
        category = config.category.value if isinstance(config.category, Category) else config.category
        
        # 获取理由列表
        reasons = self._get_reasons(lang, category, tone)
        
        # 随机选择
        content = random.choice(reasons) if reasons else "Sorry, I can't help with that."
        
        # 如果有自定义上下文，添加到内容中
        if config.custom_context:
            content = self._apply_context(content, config.custom_context, lang)
        
        # 获取替代建议
        alternatives = None
        if config.include_alternatives:
            alternatives = self._get_alternatives(lang, category)
        
        # 获取使用建议
        tips = self._get_tips(lang, tone)
        
        return RejectionResult(
            id=str(uuid.uuid4())[:8],
            content=content,
            language=lang,
            tone=tone,
            category=category,
            alternatives=alternatives,
            tips=tips,
            created_at=datetime.now().isoformat()
        )
    
    def _get_reasons(self, lang: str, category: str, tone: str) -> List[str]:
        """获取理由列表"""
        try:
            return self.data.get(lang, {}).get(category, {}).get(tone, [])
        except Exception:
            return []
    
    def _get_alternatives(self, lang: str, category: str) -> List[str]:
        """获取替代建议"""
        try:
            alts = self.data.get("alternatives", {}).get(lang, {}).get(category, [])
            return random.sample(alts, min(2, len(alts))) if alts else None
        except Exception:
            return None
    
    def _get_tips(self, lang: str, tone: str) -> Optional[str]:
        """获取使用建议"""
        try:
            return self.data.get("tips", {}).get(lang, {}).get(tone)
        except Exception:
            return None
    
    def _apply_context(self, content: str, context: str, lang: str) -> str:
        """应用自定义上下文"""
        # 简单的上下文整合
        if lang == "zh_cn":
            return f"{content}（具体情况：{context}）"
        elif lang == "zh_tw":
            return f"{content}（具體情況：{context}）"
        else:
            return f"{content} (Context: {context})"
    
    def get_categories(self, lang: str = "zh_cn") -> List[Dict[str, str]]:
        """获取所有场景分类"""
        categories = []
        category_names = {
            "zh_cn": {
                "work": "工作相关",
                "social": "社交场合",
                "date": "约会/感情",
                "money": "借钱/财务",
                "invitation": "邀请活动",
                "request": "他人请求",
                "favor": "求助/帮忙",
                "other": "其他",
            },
            "zh_tw": {
                "work": "工作相關",
                "social": "社交場合",
                "date": "約會/感情",
                "money": "借錢/財務",
                "invitation": "邀請活動",
                "request": "他人請求",
                "favor": "求助/幫忙",
                "other": "其他",
            },
            "en": {
                "work": "Work Related",
                "social": "Social Occasions",
                "date": "Dating/Relationship",
                "money": "Money/Finance",
                "invitation": "Event Invitations",
                "request": "Requests from Others",
                "favor": "Asking for Help",
                "other": "Other",
            }
        }
        
        names = category_names.get(lang, category_names["en"])
        for key, name in names.items():
            categories.append({"key": key, "name": name})
        return categories
    
    def get_tones(self, lang: str = "zh_cn") -> List[Dict[str, str]]:
        """获取所有语气类型"""
        tones = []
        tone_names = {
            "zh_cn": {
                "polite": "礼貌委婉",
                "humorous": "幽默风趣",
                "direct": "直接明了",
                "professional": "专业正式",
                "empathetic": "同理心",
            },
            "zh_tw": {
                "polite": "禮貌委婉",
                "humorous": "幽默風趣",
                "direct": "直接明了",
                "professional": "專業正式",
                "empathetic": "同理心",
            },
            "en": {
                "polite": "Polite & Tactful",
                "humorous": "Humorous",
                "direct": "Direct & Clear",
                "professional": "Professional",
                "empathetic": "Empathetic",
            }
        }
        
        names = tone_names.get(lang, tone_names["en"])
        for key, name in names.items():
            tones.append({"key": key, "name": name})
        return tones
    
    def get_languages(self) -> List[Dict[str, str]]:
        """获取所有支持的语言"""
        return [
            {"key": "zh_cn", "name": "简体中文"},
            {"key": "zh_tw", "name": "繁体中文"},
            {"key": "en", "name": "English"},
        ]
    
    def export(
        self,
        result: BatchResult,
        format: ExportFormat,
        output_path: Optional[str] = None
    ) -> str:
        """
        导出结果
        
        Args:
            result: 生成结果
            format: 导出格式
            output_path: 输出路径，默认为自动生成
            
        Returns:
            str: 导出文件路径
        """
        if output_path is None:
            timestamp = datetime.now().strftime("%Y%m%d_%H%M%S")
            output_path = f"rejectforge_export_{timestamp}.{format.value}"
        
        format_str = format.value if isinstance(format, ExportFormat) else format
        
        if format_str == "json":
            content = self._export_json(result)
        elif format_str == "markdown":
            content = self._export_markdown(result)
        elif format_str == "yaml":
            content = self._export_yaml(result)
        else:
            content = self._export_text(result)
        
        with open(output_path, 'w', encoding='utf-8') as f:
            f.write(content)
        
        return output_path
    
    def _export_json(self, result: BatchResult) -> str:
        """导出为JSON格式"""
        import json
        return json.dumps(result.model_dump(), ensure_ascii=False, indent=2)
    
    def _export_markdown(self, result: BatchResult) -> str:
        """导出为Markdown格式"""
        lines = [
            "# RejectForge 导出结果",
            "",
            f"**生成时间**: {datetime.now().strftime('%Y-%m-%d %H:%M:%S')}",
            f"**语言**: {result.config.language}",
            f"**语气**: {result.config.tone}",
            f"**场景**: {result.config.category}",
            "",
            "## 生成的拒绝理由",
            "",
        ]
        
        for i, r in enumerate(result.results, 1):
            lines.extend([
                f"### #{i}",
                "",
                f"> {r.content}",
                "",
            ])
            if r.alternatives:
                lines.extend([
                    "**替代建议**:",
                    "",
                ])
                for alt in r.alternatives:
                    lines.append(f"- {alt}")
                lines.append("")
            if r.tips:
                lines.extend([
                    f"**使用建议**: {r.tips}",
                    "",
                ])
            lines.append("---")
            lines.append("")
        
        return "\n".join(lines)
    
    def _export_yaml(self, result: BatchResult) -> str:
        """导出为YAML格式"""
        return yaml.dump(result.model_dump(), allow_unicode=True, sort_keys=False)
    
    def _export_text(self, result: BatchResult) -> str:
        """导出为纯文本格式"""
        lines = [
            "=" * 50,
            "RejectForge 生成结果",
            "=" * 50,
            "",
            f"生成时间: {datetime.now().strftime('%Y-%m-%d %H:%M:%S')}",
            f"语言: {result.config.language}",
            f"语气: {result.config.tone}",
            f"场景: {result.config.category}",
            "",
            "-" * 50,
            "",
        ]
        
        for i, r in enumerate(result.results, 1):
            lines.extend([
                f"[{i}] {r.content}",
                "",
            ])
            if r.alternatives:
                lines.append("替代建议:")
                for alt in r.alternatives:
                    lines.append(f"  • {alt}")
                lines.append("")
            if r.tips:
                lines.extend([
                    f"提示: {r.tips}",
                    "",
                ])
            lines.append("-" * 50)
            lines.append("")
        
        return "\n".join(lines)
