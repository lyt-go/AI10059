"""意图服务领域服务：字段、状态和动作来自业务配置，数据处理骨架由基类复用。"""
from __future__ import annotations

from app.services.base import BaseModuleService


class IntentServiceService(BaseModuleService):
    MODULE = "intent_service"
    ENTITY = "识别请求"
    OPERATION_TERM = "重新识别"
    ACTION_HOLD = None
    LIST_FIELDS = ["请求编号", "原始对话", "识别结果", "置信度", "识别耗时", "识别时间", "调用方", "反馈状态"]
    REQUIRED_FIELDS = ["请求编号", "原始对话", "识别结果"]
    STATUS_ORDER = ["已完成", "待人工", "识别失败"]
    ACTION_RULES = {"重新识别": "已完成", "提交人工": "待人工", "收集反馈": "已完成"}
    NEGATIVE_ACTIONS = []
