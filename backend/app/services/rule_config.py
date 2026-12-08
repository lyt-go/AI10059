"""规则配置领域服务：字段、状态和动作来自业务配置，数据处理骨架由基类复用。"""
from __future__ import annotations

from app.services.base import BaseModuleService


class RuleConfigService(BaseModuleService):
    MODULE = "rule_config"
    ENTITY = "业务规则"
    OPERATION_TERM = "启用规则"
    ACTION_HOLD = None
    LIST_FIELDS = ["规则名称", "适用意图", "触发条件", "对应动作", "优先级", "启用状态", "创建人", "更新时间"]
    REQUIRED_FIELDS = ["规则名称", "适用意图", "触发条件"]
    STATUS_ORDER = ["草稿", "已启用", "已停用"]
    ACTION_RULES = {"启用规则": "已启用", "停用规则": "已停用", "测试规则": "已启用"}
    NEGATIVE_ACTIONS = ["停用规则"]
