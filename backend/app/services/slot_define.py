"""槽位定义领域服务：字段、状态和动作来自业务配置，数据处理骨架由基类复用。"""
from __future__ import annotations

from app.services.base import BaseModuleService


class SlotDefineService(BaseModuleService):
    MODULE = "slot_define"
    ENTITY = "槽位模板"
    OPERATION_TERM = "启用槽位"
    ACTION_HOLD = None
    LIST_FIELDS = ["槽位名称", "槽位类型", "取值约束", "是否必填", "关联意图", "枚举值", "创建人", "更新时间"]
    REQUIRED_FIELDS = ["槽位名称", "槽位类型", "取值约束"]
    STATUS_ORDER = ["草稿", "已启用", "已停用"]
    ACTION_RULES = {"启用槽位": "已启用", "停用槽位": "已停用", "更新约束": "已启用"}
    NEGATIVE_ACTIONS = ["停用槽位"]
