"""数据报告领域服务：字段、状态和动作来自业务配置，数据处理骨架由基类复用。"""
from __future__ import annotations

from app.services.base import BaseModuleService


class DataReportService(BaseModuleService):
    MODULE = "data_report"
    ENTITY = "分析报告"
    OPERATION_TERM = "生成报告"
    ACTION_HOLD = None
    LIST_FIELDS = ["报告名称", "覆盖周期", "意图分布", "准确率趋势", "热点意图", "改进建议", "报告状态", "生成时间"]
    REQUIRED_FIELDS = ["报告名称", "覆盖周期", "意图分布"]
    STATUS_ORDER = ["生成中", "已生成", "已发布", "已归档"]
    ACTION_RULES = {"生成报告": "生成中", "发布报告": "已发布", "导出": "生成中"}
    NEGATIVE_ACTIONS = []
