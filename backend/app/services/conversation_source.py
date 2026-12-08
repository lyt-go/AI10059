"""对话源管理领域服务：字段、状态和动作来自业务配置，数据处理骨架由基类复用。"""
from __future__ import annotations

from app.services.base import BaseModuleService


class ConversationSourceService(BaseModuleService):
    MODULE = "conversation_source"
    ENTITY = "对话来源"
    OPERATION_TERM = "启用接入"
    ACTION_HOLD = None
    LIST_FIELDS = ["来源名称", "接入渠道", "数据格式", "接入状态", "数据量", "最后导入", "负责人", "创建时间"]
    REQUIRED_FIELDS = ["来源名称", "接入渠道", "数据格式"]
    STATUS_ORDER = ["已接入", "暂停", "已归档"]
    ACTION_RULES = {"启用接入": "已接入", "暂停接入": "暂停", "归档": "已归档"}
    NEGATIVE_ACTIONS = []
