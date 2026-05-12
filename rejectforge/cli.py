#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""
命令行界面模块
Command Line Interface Module
"""

import sys
from typing import Optional

import click
from rich.console import Console
from rich.panel import Panel
from rich.table import Table
from rich.text import Text
from rich import box

from . import __version__, __title__, __description__
from .core import RejectionGenerator
from .models import RejectionConfig, Language, Tone, Category, ExportFormat
from .tui import InteractiveTUI

console = Console()


def print_banner():
    """打印程序横幅"""
    banner = Text()
    banner.append("╔══════════════════════════════════════════╗\n", style="cyan")
    banner.append("║     ", style="cyan")
    banner.append("🔨 RejectForge", style="bold yellow")
    banner.append("                  ║\n", style="cyan")
    banner.append("║     ", style="cyan")
    banner.append("智能拒绝理由生成器", style="dim")
    banner.append("           ║\n", style="cyan")
    banner.append("╚══════════════════════════════════════════╝", style="cyan")
    console.print(banner)
    console.print()


@click.group(invoke_without_command=True)
@click.option('--version', '-v', is_flag=True, help='显示版本信息')
@click.pass_context
def cli(ctx, version):
    """RejectForge - 智能拒绝理由生成器"""
    if version:
        console.print(f"[bold cyan]{__title__}[/bold cyan] version [bold green]{__version__}[/bold green]")
        return
    
    if ctx.invoked_subcommand is None:
        print_banner()
        console.print("[dim]使用 [bold]rejectforge --help[/bold] 查看所有命令[/dim]")
        console.print()
        console.print("[bold]快速开始:[/bold]")
        console.print("  [green]rejectforge generate[/green]       交互式生成")
        console.print("  [green]rejectforge quick[/green]          快速生成")
        console.print("  [green]rejectforge list[/green]           查看所有选项")


@cli.command()
def interactive():
    """启动交互式TUI界面"""
    print_banner()
    tui = InteractiveTUI()
    tui.run()


@cli.command()
@click.option('--language', '-l', 
              type=click.Choice(['zh_cn', 'zh_tw', 'en'], case_sensitive=False),
              default='zh_cn',
              help='语言 (默认: zh_cn)')
@click.option('--tone', '-t',
              type=click.Choice(['polite', 'humorous', 'direct', 'professional', 'empathetic'], 
                               case_sensitive=False),
              default='polite',
              help='语气 (默认: polite)')
@click.option('--category', '-c',
              type=click.Choice(['work', 'social', 'date', 'money', 'invitation', 
                               'request', 'favor', 'other'],
                              case_sensitive=False),
              default='other',
              help='场景分类 (默认: other)')
@click.option('--count', '-n', default=3, type=int, help='生成数量 (默认: 3)')
@click.option('--context', '-x', default=None, help='自定义上下文')
@click.option('--no-alternatives', is_flag=True, help='不包含替代建议')
@click.option('--export', '-e',
              type=click.Choice(['text', 'json', 'markdown', 'yaml'], case_sensitive=False),
              default=None,
              help='导出格式')
@click.option('--output', '-o', default=None, help='输出文件路径')
def generate(language, tone, category, count, context, no_alternatives, export, output):
    """生成拒绝理由"""
    print_banner()
    
    # 创建配置
    config = RejectionConfig(
        language=Language(language),
        tone=Tone(tone),
        category=Category(category),
        count=count,
        custom_context=context,
        include_alternatives=not no_alternatives
    )
    
    # 显示配置
    table = Table(title="生成配置", box=box.ROUNDED)
    table.add_column("选项", style="cyan")
    table.add_column("值", style="green")
    
    table.add_row("语言", language)
    table.add_row("语气", tone)
    table.add_row("场景", category)
    table.add_row("数量", str(count))
    if context:
        table.add_row("上下文", context)
    
    console.print(table)
    console.print()
    
    # 生成
    with console.status("[bold green]正在生成拒绝理由..."):
        generator = RejectionGenerator()
        result = generator.generate(config)
    
    # 显示结果
    console.print("[bold cyan]生成的拒绝理由:[/bold cyan]")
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
    
    # 导出
    if export:
        export_format = ExportFormat(export)
        output_path = generator.export(result, export_format, output)
        console.print(f"[bold green]✓[/bold green] 已导出到: [cyan]{output_path}[/cyan]")


@cli.command(name='quick')
@click.argument('category', default='other')
@click.option('--tone', '-t', default='polite', 
              type=click.Choice(['polite', 'humorous', 'direct', 'professional', 'empathetic']))
@click.option('--language', '-l', default='zh_cn',
              type=click.Choice(['zh_cn', 'zh_tw', 'en']))
def quick_generate(category, tone, language):
    """快速生成一个拒绝理由"""
    try:
        cat = Category(category)
    except ValueError:
        cat = Category.OTHER
    
    config = RejectionConfig(
        language=Language(language),
        tone=Tone(tone),
        category=cat,
        count=1
    )
    
    generator = RejectionGenerator()
    result = generator.generate(config)
    
    if result.results:
        r = result.results[0]
        console.print(f"[bold green]{r.content}[/bold green]")


@cli.command()
@click.option('--type', 'list_type',
              type=click.Choice(['categories', 'tones', 'languages', 'all']),
              default='all',
              help='要列出的类型')
@click.option('--language', '-l', default='zh_cn',
              type=click.Choice(['zh_cn', 'zh_tw', 'en']))
def list(list_type, language):
    """列出所有可用的选项"""
    generator = RejectionGenerator()
    
    if list_type in ('categories', 'all'):
        table = Table(title="场景分类", box=box.ROUNDED)
        table.add_column("键", style="cyan")
        table.add_column("名称", style="green")
        
        for cat in generator.get_categories(language):
            table.add_row(cat['key'], cat['name'])
        
        console.print(table)
        console.print()
    
    if list_type in ('tones', 'all'):
        table = Table(title="语气类型", box=box.ROUNDED)
        table.add_column("键", style="cyan")
        table.add_column("名称", style="green")
        
        for tone in generator.get_tones(language):
            table.add_row(tone['key'], tone['name'])
        
        console.print(table)
        console.print()
    
    if list_type in ('languages', 'all'):
        table = Table(title="支持的语言", box=box.ROUNDED)
        table.add_column("键", style="cyan")
        table.add_column("名称", style="green")
        
        for lang in generator.get_languages():
            table.add_row(lang['key'], lang['name'])
        
        console.print(table)


@cli.command()
def demo():
    """运行演示，展示所有语气和场景"""
    print_banner()
    
    generator = RejectionGenerator()
    
    console.print("[bold cyan]🎭 RejectForge 演示模式[/bold cyan]")
    console.print("[dim]展示不同场景和语气的效果[/dim]")
    console.print()
    
    tones = ['polite', 'humorous', 'direct', 'professional', 'empathetic']
    categories = ['work', 'social', 'date', 'money']
    
    for category in categories:
        console.print(f"[bold yellow]📂 场景: {category.upper()}[/bold yellow]")
        console.print()
        
        for tone in tones:
            config = RejectionConfig(
                language=Language.ZH_CN,
                tone=Tone(tone),
                category=Category(category),
                count=1,
                include_alternatives=False
            )
            
            result = generator.generate(config)
            if result.results:
                r = result.results[0]
                console.print(f"  [cyan]{tone:12}[/cyan]: {r.content[:50]}...")
        
        console.print()
    
    console.print("[bold green]✓[/bold green] 演示结束！使用 [bold]rejectforge generate[/bold] 开始生成")


def main():
    """主入口点"""
    try:
        cli()
    except KeyboardInterrupt:
        console.print("\n[bold yellow]👋 再见！[/bold yellow]")
        sys.exit(0)
    except Exception as e:
        console.print(f"[bold red]错误: {e}[/bold red]")
        sys.exit(1)


if __name__ == '__main__':
    main()
