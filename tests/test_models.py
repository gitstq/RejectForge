#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""
数据模型测试
Data Models Tests
"""

import pytest
from pydantic import ValidationError

from rejectforge.models import (
    RejectionConfig,
    RejectionResult,
    BatchResult,
    Language,
    Tone,
    Category,
    ExportFormat,
)


class TestRejectionConfig:
    """测试拒绝配置模型"""
    
    def test_default_config(self):
        """测试默认配置"""
        config = RejectionConfig()
        assert config.language == Language.ZH_CN
        assert config.tone == Tone.POLITE
        assert config.category == Category.OTHER
        assert config.count == 3
        assert config.include_alternatives is True
    
    def test_custom_config(self):
        """测试自定义配置"""
        config = RejectionConfig(
            language=Language.EN,
            tone=Tone.HUMOROUS,
            category=Category.WORK,
            count=5,
            custom_context="Test context",
            include_alternatives=False
        )
        assert config.language == Language.EN
        assert config.tone == Tone.HUMOROUS
        assert config.category == Category.WORK
        assert config.count == 5
        assert config.custom_context == "Test context"
        assert config.include_alternatives is False
    
    def test_count_validation(self):
        """测试数量验证"""
        # 有效范围
        config = RejectionConfig(count=1)
        assert config.count == 1
        
        config = RejectionConfig(count=10)
        assert config.count == 10
        
        # 超出范围应该报错
        with pytest.raises(ValidationError):
            RejectionConfig(count=0)
        
        with pytest.raises(ValidationError):
            RejectionConfig(count=11)
    
    def test_enum_values(self):
        """测试枚举值"""
        config = RejectionConfig(
            language=Language.ZH_TW,
            tone=Tone.PROFESSIONAL,
            category=Category.DATE
        )
        assert config.language.value == "zh_tw"
        assert config.tone.value == "professional"
        assert config.category.value == "date"


class TestRejectionResult:
    """测试拒绝结果模型"""
    
    def test_result_creation(self):
        """测试结果创建"""
        result = RejectionResult(
            id="test123",
            content="Test content",
            language="zh_cn",
            tone="polite",
            category="work",
            alternatives=["Alt 1", "Alt 2"],
            tips="Test tips",
            created_at="2024-01-01T00:00:00"
        )
        assert result.id == "test123"
        assert result.content == "Test content"
        assert result.alternatives == ["Alt 1", "Alt 2"]


class TestEnums:
    """测试枚举类型"""
    
    def test_language_enum(self):
        """测试语言枚举"""
        assert Language.ZH_CN.value == "zh_cn"
        assert Language.ZH_TW.value == "zh_tw"
        assert Language.EN.value == "en"
    
    def test_tone_enum(self):
        """测试语气枚举"""
        assert Tone.POLITE.value == "polite"
        assert Tone.HUMOROUS.value == "humorous"
        assert Tone.DIRECT.value == "direct"
        assert Tone.PROFESSIONAL.value == "professional"
        assert Tone.EMPATHETIC.value == "empathetic"
    
    def test_category_enum(self):
        """测试场景枚举"""
        assert Category.WORK.value == "work"
        assert Category.SOCIAL.value == "social"
        assert Category.DATE.value == "date"
        assert Category.MONEY.value == "money"
        assert Category.INVITATION.value == "invitation"
        assert Category.REQUEST.value == "request"
        assert Category.FAVOR.value == "favor"
        assert Category.OTHER.value == "other"
    
    def test_export_format_enum(self):
        """测试导出格式枚举"""
        assert ExportFormat.TEXT.value == "text"
        assert ExportFormat.JSON.value == "json"
        assert ExportFormat.MARKDOWN.value == "markdown"
        assert ExportFormat.YAML.value == "yaml"


if __name__ == '__main__':
    pytest.main([__file__])
