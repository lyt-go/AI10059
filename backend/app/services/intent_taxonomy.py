"""意图分类领域服务：字段、状态和动作来自业务配置，数据处理骨架由基类复用。"""
from __future__ import annotations

from app.services.base import BaseModuleService


class IntentTaxonomyService(BaseModuleService):
    MODULE = "intent_taxonomy"
    ENTITY = "意图类别"
    OPERATION_TERM = "发布生效"
    ACTION_HOLD = None
    LIST_FIELDS = ["类别编码", "意图名称", "父级类别", "分类层级", "业务描述", "分析要求", "适用场景", "启用状态"]
    REQUIRED_FIELDS = ["类别编码", "意图名称", "父级类别"]
    STATUS_ORDER = ["草稿", "已生效", "已停用"]
    ACTION_RULES = {"发布生效": "已生效", "停用": "已停用", "合并类别": "已生效"}
    NEGATIVE_ACTIONS = ["停用"]
