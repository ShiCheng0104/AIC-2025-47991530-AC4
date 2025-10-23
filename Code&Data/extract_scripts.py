#!/usr/bin/env python3
# -*- coding: utf-8 -*-

from docx import Document
from docx.shared import Inches
from docx.enum.style import WD_STYLE_TYPE
import re

def extract_scripts_to_docx():
    """从markdown脚本文件中提取台词并保存到docx文档"""
    
    # 创建新的Word文档
    doc = Document()
    
    # 添加标题
    title = doc.add_heading('深海远航船舶作业智能体 - 视频介绍台词', 0)
    title.alignment = 1  # 居中对齐
    
    # 添加副标题
    subtitle = doc.add_paragraph('总时长：约3分钟（180秒）')
    subtitle.alignment = 1
    subtitle_format = subtitle.runs[0]
    subtitle_format.italic = True
    
    doc.add_paragraph()  # 空行
    
    # 台词内容
    scripts = [
        {
            'title': '镜头1：首页展示（0:00 - 0:30，30秒）',
            'content': '''大家好，这是深海远航船舶作业智能体项目。这是一个专为深海船舶作业设计的智能决策系统。
通过顶部导航栏，可以访问不同的功能页面。

页面采用了深蓝色主题配色，与海洋主题相呼应，背景使用了动态网格效果。

主页展示了项目的核心特色，包括实时监控、智能决策和数据分析三大功能板块。紧接着展现了我们项目的核心价值体现在：安全，智能，创新，可拓展四个方面。
最后是立即体验按钮，点击即可进入核心功能界面'''
        },
        {
            'title': '镜头2：核心功能页面（0:30 - 0:50，20秒）',
            'content': '''接下来看功能模块页面，这里展示了系统的三大核心功能。

第一个是智能问答模块，用户可以通过自然语言与系统交互，获取船舶设备信息、能耗分析等数据。

第二个是可视化面板，提供实时的数据监控和图表展示。

第三个是数据规格查看，可以查询船舶各类设备的详细参数和技术规范。

每个功能卡片都有悬浮动效，点击可以进入相应的功能界面。'''
        },
        {
            'title': '镜头3：船舶设备监控系统（0:50 - 1:00，10秒）',
            'content': '''这是船舶设备监控系统的核心界面，采用了卡片式布局展示各类设备。系统包含了A架、门架主液压泵、绞车系统等多个设备模块，支持实时监控和历史数据回放。'''
        },
        {
            'title': '镜头4：智能问答交互（1:00 - 1:30，30秒）',
            'content': '''这是智能问答界面，采用了对话式交互设计。

聊天区域显示了用户消息和AI回复，界面清晰直观。输入框支持Enter发送、Shift+Enter换行。

页面下方提供了示例问题，包括设备分析、能耗计算、报警规则等常见查询场景，方便用户快速上手。

系统通过WebSocket与后端建立实时连接，可以接收后端日志信息，方便调试和监控。'''
        },
        {
            'title': '镜头5：核心技术介绍（1:30 - 2:00，30秒）',
            'content': '''核心技术页面介绍了系统的技术架构。

系统采用了多智能体协作架构，包括Planner规划器、Actor执行器和Critic评估器，形成完整的决策闭环。

使用RAG技术构建知识库，结合向量数据库实现精准的知识检索。

数据处理模块对船舰的时序数据进行清洗和分析，支持设备状态监控和能耗计算。

整个系统采用模块化设计，各个组件可以独立开发和测试。'''
        },
        {
            'title': '镜头6：智能体思考过程展示（2:00 - 2:20，20秒）',
            'content': '''现在让我们看看智能体是如何思考并回答问题的。当用户输入问题后，智能体首先启动Planner规划器，分析问题类型并制定解答策略。

接着Actor执行器根据规划，调用相应的工具和知识库，比如查询时序数据、计算设备参数或检索技术文档。

最后Critic评估器对答案进行验证和优化，确保信息准确可靠。整个过程体现了多智能体协作的智能决策机制，为船舶作业提供精准的技术支持。'''
        },
        {
            'title': '镜头7：团队与总结（2:20 - 3:00，40秒）',
            'content': '''About页面提供了详细的使用指南和常见问题解答，这里列举了多个真实的业务场景，比如查询设备开机时间、计算能耗占比、分析数据缺失情况等。

整个项目采用了前后端分离架构，前端使用HTML、CSS、JavaScript开发，可视化系统支持多日期数据切换和实时监控。

项目已经实现了智能问答、设备监控、报警管理和数据规范查询等完整功能，为深海船舶作业提供了智能化的决策支持工具。'''
        }
    ]
    
    # 添加每个镜头的台词
    for script in scripts:
        # 添加镜头标题
        heading = doc.add_heading(script['title'], level=1)
        
        # 添加台词内容
        content_para = doc.add_paragraph(script['content'])
        content_para.paragraph_format.line_spacing = 1.5  # 1.5倍行距
        content_para.paragraph_format.space_after = Inches(0.2)  # 段后间距
        
        # 添加分隔线（除了最后一个）
        if script != scripts[-1]:
            doc.add_paragraph('—' * 50).alignment = 1
            doc.add_paragraph()  # 空行
    
    # 添加录制要点
    doc.add_page_break()  # 分页
    doc.add_heading('录制要点提示', level=1)
    
    recording_tips = '''
语速控制：保持语速平稳，不需要激昂的情绪，维持专业介绍的语调

节奏控制：每个镜头严格控制在规定时间内，避免拖沓

发音建议：
- 专业术语要发音清晰，如"智能体"、"RAG技术"、"多智能体协作"
- 设备名称要准确，如"A架"、"门架主液压泵"、"绞车系统"
- 数字时间要清楚，如"0:00到0:30"、"1440个时间点"

停顿建议：
- 每个功能介绍之间可以稍作停顿
- 重要信息前后适当停顿，便于观众理解
- 转场时自然停顿，等待页面加载

注意事项：
- 保持自然的语调，避免机械化朗读
- 关键功能点可以适当重读
- 确保每个镜头的时间控制准确
'''
    
    tips_para = doc.add_paragraph(recording_tips)
    tips_para.paragraph_format.line_spacing = 1.2
    
    # 保存文档
    output_path = '/Users/shicheng/Desktop/AIC-2025-47991530-AC4-深海远航船舶作业智能体/AIC-2025-47991530-AC4--/深海远航船舶作业智能体-视频台词.docx'
    doc.save(output_path)
    
    print(f"台词文档已保存到: {output_path}")
    print("\n文档内容包括:")
    print("- 6个镜头的完整台词")
    print("- 录制要点和语速控制建议")
    print("- 专业术语发音提示")
    print("- 总时长约3分钟的完整台词稿")

if __name__ == "__main__":
    extract_scripts_to_docx()
