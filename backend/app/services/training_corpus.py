"""训练语料领域服务：字段、状态和动作来自业务配置，数据处理骨架由基类复用。"""
from __future__ import annotations

from app.services.base import BaseModuleService


class TrainingCorpusService(BaseModuleService):
    MODULE = "training_corpus"
    ENTITY = "训练样本"
    OPERATION_TERM = "锁定样本"
    ACTION_HOLD = None
    LIST_FIELDS = ["样本ID", "对话摘要", "意图标签", "槽位标注", "来源批次", "标注人", "审核状态", "使用次数"]
    REQUIRED_FIELDS = ["样本ID", "对话摘要", "意图标签"]
    STATUS_ORDER = ["已入库", "已锁定", "已淘汰"]
    ACTION_RULES = {"锁定样本": "已锁定", "淘汰样本": "已淘汰", "恢复样本": "已入库"}
    NEGATIVE_ACTIONS = []
