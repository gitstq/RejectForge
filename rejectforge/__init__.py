#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""
RejectForge - 智能拒绝理由生成器
Intelligent Rejection Reason Generator

一个强大而有趣的CLI工具，帮助你在各种场景下生成得体的拒绝理由。
A powerful and fun CLI tool to help you generate appropriate rejection reasons in various scenarios.
"""

__version__ = "1.0.0"
__author__ = "gitstq"
__license__ = "MIT"
__title__ = "RejectForge"
__description__ = "智能拒绝理由生成器 - Intelligent Rejection Reason Generator"

from .core import RejectionGenerator
from .models import RejectionConfig, RejectionResult

__all__ = [
    "RejectionGenerator",
    "RejectionConfig", 
    "RejectionResult",
    "__version__",
]
