"""告警通知领域服务：字段、状态和动作来自业务配置，数据处理骨架由基类复用。"""
from __future__ import annotations

from app.services.base import BaseModuleService


class AlertNotifyService(BaseModuleService):
    MODULE = "alert_notify"
    ENTITY = "告警记录"
    OPERATION_TERM = "确认告警"
    ACTION_HOLD = None
    LIST_FIELDS = ["告警级别", "关联意图", "告警内容", "接收人", "发送渠道", "发送时间", "处理状态", "处理人"]
    REQUIRED_FIELDS = ["告警级别", "关联意图", "告警内容"]
    STATUS_ORDER = ["待处理", "处理中", "已关闭"]
    ACTION_RULES = {"确认告警": "处理中", "指派处理": "处理中", "关闭告警": "已关闭"}
    NEGATIVE_ACTIONS = []
