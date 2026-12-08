"""意图看板领域服务：字段、状态和动作来自业务配置，数据处理骨架由基类复用。"""
from __future__ import annotations

from app.services.base import BaseModuleService


class IntentDashboardService(BaseModuleService):
    MODULE = "intent_dashboard"
    ENTITY = "监控面板"
    OPERATION_TERM = "查看详情"
    ACTION_HOLD = None
    LIST_FIELDS = ["看板名称", "意图分类", "识别量", "识别率", "平均置信度", "变化趋势", "更新时间", "负责人"]
    REQUIRED_FIELDS = ["看板名称", "意图分类", "识别量"]
    STATUS_ORDER = ["正常", "需关注", "异常"]
    ACTION_RULES = {"查看详情": "正常", "导出截图": "正常", "订阅报告": "正常"}
    NEGATIVE_ACTIONS = []
