#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""
交互式TUI界面
Interactive TUI Interface
"""

from typing import Optional

from rich.console import Console
from rich.panel import Panel
from rich.table import Table
from rich.text import Text
from rich import box
from rich.align import Align
from rich.layout import Layout
from rich.live import Live

from .core import RejectionGenerator
from .models import RejectionConfig, Language, Tone, Category, ExportFormat

console = Console()


class InteractiveTUI:
    """交互式终端用户界面"""
    
    def __init__(self):
        self.generator = RejectionGenerator()
        self.config = RejectionConfig()
    
    def run(self):
        """运行TUI"""
        console.print("[bold cyan]🚀 欢迎使用交互式生成模式[/bold cyan]")
        console.print()
        
        # 选择语言
        self._select_language()
        
        # 选择场景
        self._select_category()
        
        # 选择语气
        self._select_tone()
        
        # 选择数量
        self._select_count()
        
        # 自定义上下文
        self._input_context()
        
        # 确认配置
        if not self._confirm_config():
            console.print("[yellow]已取消[/yellow]")
            return
        
        # 生成
        self._generate()
    
    def _select_language(self):
        """选择语言"""
        console.print("[bold]🌐 请选择语言:[/bold]")
        languages = self.generator.get_languages()
        
        for i, lang in enumerate(languages, 1):
            console.print(f"  [cyan]{i}.[/cyan] {lang['name']}")
        
        choice = console.input("\n[dim]请输入数字 (默认: 1): [/dim]").strip()
        
        try:
            idx = int(choice) - 1 if choice else 0
            self.config.language = Language(languages[idx]['key'])
        except (ValueError, IndexError):
            self.config.language = Language.ZH_CN
        
        console.print(f"[green]✓[/green] 已选择: {self.config.language.value}\n")
    
    def _select_category(self):
        """选择场景"""
        console.print("[bold]📂 请选择场景分类:[/bold]")
        categories = self.generator.get_categories(self.config.language.value)
        
        for i, cat in enumerate(categories, 1):
            console.print(f"  [cyan]{i}.[/cyan] {cat['name']}")
        
        choice = console.input("\n[dim]请输入数字 (默认: 8): [/dim]").strip()
        
        try:
            idx = int(choice) - 1 if choice else 7
            self.config.category = Category(categories[idx]['key'])
        except (ValueError, IndexError):
            self.config.category = Category.OTHER
        
        console.print(f"[green]✓[/green] 已选择: {self.config.category.value}\n")
    
    def _select_tone(self):
        """选择语气"""
        console.print("[bold]🎭 请选择语气类型:[/bold]")
        tones = self.generator.get_tones(self.config.language.value)
        
        for i, tone in enumerate(tones, 1):
            console.print(f"  [cyan]{i}.[/cyan] {tone['name']}")
        
        choice = console.input("\n[dim]请输入数字 (默认: 1): [/dim]").strip()
        
        try:
            idx = int(choice) - 1 if choice else 0
            self.config.tone = Tone(tones[idx]['key'])
        except (ValueError, IndexError):
            self.config.tone = Tone.POLITE
        
        console.print(f"[green]✓[/green] 已选择: {self.config.tone.value}\n")
    
    def _select_count(self):
        """选择数量"""
        console.print("[bold]🔢 请选择生成数量 (1-10):[/bold]")
        choice = console.input("[dim]请输入数字 (默认: 3): [/dim]").strip()
        
        try:
            count = int(choice) if choice else 3
            self.config.count = max(1, min(10, count))
        except ValueError:
            self.config.count = 3
        
        console.print(f"[green]✓[/green] 已选择: {self.config.count}\n")
    
    def _input_context(self):
        """输入自定义上下文"""
        console.print("[bold]📝 自定义上下文 (可选):[/bold]")
        console.print("[dim]可以输入具体情况，让拒绝理由更贴合实际[/dim]")
        
        context = console.input("[dim]请输入 (直接回车跳过): [/dim]").strip()
        
        if context:
            self.config.custom_context = context
            console.print(f"[green]✓[/green] 已添加上下文\n")
        else:
            console.print("[dim]已跳过[/dim]\n")
    
    def _confirm_config(self) -> bool:
        """确认配置"""
        table = Table(title="配置确认", box=box.ROUNDED)
        table.add_column("选项", style="cyan")
        table.add_column("值", style="green")
        
        # 获取显示名称
        languages = {l['key']: l['name'] for l in self.generator.get_languages()}
        categories = {c['key']: c['name'] for c in self.generator.get_categories(self.config.language.value)}
        tones = {t['key']: t['name'] for t in self.generator.get_tones(self.config.language.value)}
        
        table.add_row("语言", languages.get(self.config.language.value, self.config.language.value))
        table.add_row("场景", categories.get(self.config.category.value, self.config.category.value))
        table.add_row("语气", tones.get(self.config.tone.value, self.config.tone.value))
        table.add_row("数量", str(self.config.count))
        if self.config.custom_context:
            table.add_row("上下文", self.config.custom_context[:30] + "...")
        
        console.print(table)
        console.print()
        
        confirm = console.input("[bold]确认生成? (Y/n): [/bold]").strip().lower()
        return confirm in ('', 'y', 'yes')
    
    def _generate(self):
        """生成并显示结果"""
        with console.status("[bold green]正在生成拒绝理由..."):
            result = self.generator.generate(self.config)
        
        console.print()
        console.print("[bold cyan]✨ 生成的拒绝理由:[/bold cyan]")
        console.print()
        
        for i, r in enumerate(result.results, 1):
            panel_content = Text()
            panel_content.append(f"{r.content}\n\n", style="bold white")
            
            if r.alternatives:
                panel_content.append("💡 替代建议:\n", style="dim")
                for alt in r.alternatives:
                    panel_content.append(f"   • {alt}\n", style="dim")
                panel_content.append("\n")
            
            if r.tips:
                panel_content.append(f"📌 提示: {r.tips}", style="italic yellow")
            
            panel = Panel(
                panel_content,
                title=f"[bold]#{i}[/bold]",
                border_style="green",
                box=box.ROUNDED
            )
            console.print(panel)
            console.print()
        
        # 询问是否导出
        export = console.input("[bold]是否导出结果? (y/N): [/bold]").strip().lower()
        
        if export in ('y', 'yes'):
            self._export_result(result)
    
    def _export_result(self, result):
        """导出结果"""
        console.print()
        console.print("[bold]📤 选择导出格式:[/bold]")
        console.print("  [cyan]1.[/cyan] 纯文本 (.txt)")
        console.print("  [cyan]2.[/cyan] JSON (.json)")
        console.print("  [cyan]3.[/cyan] Markdown (.md)")
        console.print("  [cyan]4.[/cyan] YAML (.yaml)")
        
        choice = console.input("\n[dim]请输入数字 (默认: 1): [/dim]").strip()
        
        format_map = {
            '1': ExportFormat.TEXT,
            '2': ExportFormat.JSON,
            '3': ExportFormat.MARKDOWN,
            '4': ExportFormat.YAML,
        }
        
        export_format = format_map.get(choice, ExportFormat.TEXT)
        
        try:
            output_path = self.generator.export(result, export_format)
            console.print(f"\n[bold green]✓[/bold green] 已导出到: [cyan]{output_path}[/cyan]")
        except Exception as e:
            console.print(f"\n[bold red]导出失败: {e}[/bold red]")
