"""标注任务领域服务：字段、状态和动作来自业务配置，数据处理骨架由基类复用。"""
from __future__ import annotations

from app.services.base import BaseModuleService


class AnnotationTaskService(BaseModuleService):
    MODULE = "annotation_task"
    ENTITY = "标注批次"
    OPERATION_TERM = "启动标注"
    ACTION_HOLD = None
    LIST_FIELDS = ["批次名称", "对话数量", "标注指南", "分配团队", "任务状态", "完成率", "截止日期", "创建人"]
    REQUIRED_FIELDS = ["批次名称", "对话数量", "标注指南"]
    STATUS_ORDER = ["准备中", "标注中", "质检中", "已完成", "废弃"]
    ACTION_RULES = {"启动标注": "标注中", "提交质检": "质检中", "确认入库": "已完成", "废弃": "废弃"}
    NEGATIVE_ACTIONS = []
