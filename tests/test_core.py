#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""
核心功能测试
Core Functionality Tests
"""

import pytest
import os
import tempfile

from rejectforge.core import RejectionGenerator
from rejectforge.models import RejectionConfig, Language, Tone, Category, ExportFormat


class TestRejectionGenerator:
    """测试拒绝理由生成器"""
    
    def test_init(self):
        """测试初始化"""
        generator = RejectionGenerator()
        assert generator is not None
        assert generator.data is not None
    
    def test_generate_single(self):
        """测试生成单个理由"""
        generator = RejectionGenerator()
        config = RejectionConfig(count=1)
        result = generator.generate(config)
        
        assert result.total == 1
        assert len(result.results) == 1
        assert result.results[0].content is not None
        assert len(result.results[0].content) > 0
    
    def test_generate_multiple(self):
        """测试生成多个理由"""
        generator = RejectionGenerator()
        config = RejectionConfig(count=5)
        result = generator.generate(config)
        
        assert result.total == 5
        assert len(result.results) == 5
    
    def test_generate_different_languages(self):
        """测试不同语言"""
        generator = RejectionGenerator()
        
        for lang in [Language.ZH_CN, Language.ZH_TW, Language.EN]:
            config = RejectionConfig(language=lang, count=1)
            result = generator.generate(config)
            assert result.results[0].language == lang.value
    
    def test_generate_different_tones(self):
        """测试不同语气"""
        generator = RejectionGenerator()
        
        for tone in [Tone.POLITE, Tone.HUMOROUS, Tone.DIRECT, Tone.PROFESSIONAL, Tone.EMPATHETIC]:
            config = RejectionConfig(tone=tone, count=1)
            result = generator.generate(config)
            assert result.results[0].tone == tone.value
    
    def test_generate_different_categories(self):
        """测试不同场景"""
        generator = RejectionGenerator()
        
        for category in [Category.WORK, Category.SOCIAL, Category.DATE, Category.MONEY]:
            config = RejectionConfig(category=category, count=1)
            result = generator.generate(config)
            assert result.results[0].category == category.value
    
    def test_get_categories(self):
        """测试获取分类"""
        generator = RejectionGenerator()
        categories = generator.get_categories("zh_cn")
        
        assert len(categories) > 0
        assert all('key' in cat and 'name' in cat for cat in categories)
    
    def test_get_tones(self):
        """测试获取语气"""
        generator = RejectionGenerator()
        tones = generator.get_tones("zh_cn")
        
        assert len(tones) > 0
        assert all('key' in tone and 'name' in tone for tone in tones)
    
    def test_get_languages(self):
        """测试获取语言"""
        generator = RejectionGenerator()
        languages = generator.get_languages()
        
        assert len(languages) > 0
        assert all('key' in lang and 'name' in lang for lang in languages)
    
    def test_export_text(self):
        """测试导出文本"""
        generator = RejectionGenerator()
        config = RejectionConfig(count=2)
        result = generator.generate(config)
        
        with tempfile.NamedTemporaryFile(mode='w', delete=False, suffix='.txt') as f:
            output_path = generator.export(result, ExportFormat.TEXT, f.name)
        
        assert os.path.exists(output_path)
        with open(output_path, 'r', encoding='utf-8') as f:
            content = f.read()
            assert len(content) > 0
        
        os.unlink(output_path)
    
    def test_export_json(self):
        """测试导出JSON"""
        import json
        
        generator = RejectionGenerator()
        config = RejectionConfig(count=2)
        result = generator.generate(config)
        
        with tempfile.NamedTemporaryFile(mode='w', delete=False, suffix='.json') as f:
            output_path = generator.export(result, ExportFormat.JSON, f.name)
        
        assert os.path.exists(output_path)
        with open(output_path, 'r', encoding='utf-8') as f:
            data = json.load(f)
            assert 'total' in data
            assert 'results' in data
        
        os.unlink(output_path)
    
    def test_export_markdown(self):
        """测试导出Markdown"""
        generator = RejectionGenerator()
        config = RejectionConfig(count=2)
        result = generator.generate(config)
        
        with tempfile.NamedTemporaryFile(mode='w', delete=False, suffix='.md') as f:
            output_path = generator.export(result, ExportFormat.MARKDOWN, f.name)
        
        assert os.path.exists(output_path)
        with open(output_path, 'r', encoding='utf-8') as f:
            content = f.read()
            assert '# RejectForge' in content
        
        os.unlink(output_path)
    
    def test_alternatives_included(self):
        """测试包含替代建议"""
        generator = RejectionGenerator()
        config = RejectionConfig(count=1, include_alternatives=True)
        result = generator.generate(config)
        
        assert result.results[0].alternatives is not None
    
    def test_alternatives_excluded(self):
        """测试不包含替代建议"""
        generator = RejectionGenerator()
        config = RejectionConfig(count=1, include_alternatives=False)
        result = generator.generate(config)
        
        assert result.results[0].alternatives is None
    
    def test_custom_context(self):
        """测试自定义上下文"""
        generator = RejectionGenerator()
        config = RejectionConfig(
            count=1,
            custom_context="这是一个测试上下文"
        )
        result = generator.generate(config)
        
        assert "这是一个测试上下文" in result.results[0].content


if __name__ == '__main__':
    pytest.main([__file__])
