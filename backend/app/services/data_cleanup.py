"""数据清理领域服务：字段、状态和动作来自业务配置，数据处理骨架由基类复用。"""
from __future__ import annotations

from app.services.base import BaseModuleService


class DataCleanupService(BaseModuleService):
    MODULE = "data_cleanup"
    ENTITY = "清理任务"
    OPERATION_TERM = "启动清理"
    ACTION_HOLD = None
    LIST_FIELDS = ["任务名称", "清理类型", "数据范围", "数据量", "清理策略", "清理状态", "操作人", "操作时间"]
    REQUIRED_FIELDS = ["任务名称", "清理类型", "数据范围"]
    STATUS_ORDER = ["等待中", "清理中", "已完成", "已恢复"]
    ACTION_RULES = {"启动清理": "清理中", "恢复数据": "已恢复", "彻底删除": "已完成"}
    NEGATIVE_ACTIONS = []
