"""领域服务注册表：通用资源路由按模块 key 分派到独立业务服务。"""
from __future__ import annotations

from app.services.base import BaseModuleService
from app.services.conversation_source import ConversationSourceService
from app.services.intent_taxonomy import IntentTaxonomyService
from app.services.slot_define import SlotDefineService
from app.services.annotation_task import AnnotationTaskService
from app.services.annotation_audit import AnnotationAuditService
from app.services.training_corpus import TrainingCorpusService
from app.services.model_registry import ModelRegistryService
from app.services.training_pipeline import TrainingPipelineService
from app.services.model_evaluation import ModelEvaluationService
from app.services.intent_service import IntentServiceService
from app.services.service_review import ServiceReviewService
from app.services.feedback_loop import FeedbackLoopService
from app.services.intent_dashboard import IntentDashboardService
from app.services.rule_config import RuleConfigService
from app.services.alert_notify import AlertNotifyService
from app.services.data_report import DataReportService
from app.services.model_ab_test import ModelAbTestService
from app.services.corpus_export import CorpusExportService
from app.services.system_settings import SystemSettingsService
from app.services.data_cleanup import DataCleanupService

SERVICES: dict[str, BaseModuleService] = {
    "conversation_source": ConversationSourceService(),
    "intent_taxonomy": IntentTaxonomyService(),
    "slot_define": SlotDefineService(),
    "annotation_task": AnnotationTaskService(),
    "annotation_audit": AnnotationAuditService(),
    "training_corpus": TrainingCorpusService(),
    "model_registry": ModelRegistryService(),
    "training_pipeline": TrainingPipelineService(),
    "model_evaluation": ModelEvaluationService(),
    "intent_service": IntentServiceService(),
    "service_review": ServiceReviewService(),
    "feedback_loop": FeedbackLoopService(),
    "intent_dashboard": IntentDashboardService(),
    "rule_config": RuleConfigService(),
    "alert_notify": AlertNotifyService(),
    "data_report": DataReportService(),
    "model_ab_test": ModelAbTestService(),
    "corpus_export": CorpusExportService(),
    "system_settings": SystemSettingsService(),
    "data_cleanup": DataCleanupService(),
}


def service_for(module: str) -> BaseModuleService | None:
    return SERVICES.get(module)
