#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""
RejectForge - 智能拒绝理由生成器
Intelligent Rejection Reason Generator
"""

from setuptools import setup, find_packages
import os

here = os.path.abspath(os.path.dirname(__file__))

with open(os.path.join(here, "README.md"), "r", encoding="utf-8") as f:
    long_description = f.read()

with open(os.path.join(here, "requirements.txt"), "r", encoding="utf-8") as f:
    requirements = [line.strip() for line in f if line.strip() and not line.startswith("#")]

setup(
    name="rejectforge",
    version="1.0.0",
    author="gitstq",
    author_email="",
    description="智能拒绝理由生成器 - Intelligent Rejection Reason Generator",
    long_description=long_description,
    long_description_content_type="text/markdown",
    url="https://github.com/gitstq/RejectForge",
    packages=find_packages(),
    classifiers=[
        "Development Status :: 4 - Beta",
        "Intended Audience :: Developers",
        "Intended Audience :: End Users/Desktop",
        "License :: OSI Approved :: MIT License",
        "Operating System :: OS Independent",
        "Programming Language :: Python :: 3",
        "Programming Language :: Python :: 3.8",
        "Programming Language :: Python :: 3.9",
        "Programming Language :: Python :: 3.10",
        "Programming Language :: Python :: 3.11",
        "Programming Language :: Python :: 3.12",
        "Topic :: Utilities",
        "Topic :: Communications",
        "Topic :: Office/Business",
    ],
    python_requires=">=3.8",
    install_requires=requirements,
    entry_points={
        "console_scripts": [
            "rejectforge=rejectforge.cli:main",
            "rjf=rejectforge.cli:main",
        ],
    },
    include_package_data=True,
    package_data={
        "rejectforge": ["data/*.yaml", "data/*.json"],
    },
    project_urls={
        "Bug Reports": "https://github.com/gitstq/RejectForge/issues",
        "Source": "https://github.com/gitstq/RejectForge",
    },
)
