"""مولّد تلقائياً — مكتبة restate_saga لـ APL.

مكتبة restate_saga للغة APL.

كل الأسماء وُلّدت آلياً من معرّفات الحزمة الحقيقية restate_saga، وتُرجم كل اسم إلى مسار
Python كامل. كل عنصر يشير إلى كائن Python حقيقي في الحزمة.
"""

import re

RESTATE_SAGA_FUNCS = {
    "ريستات_ساجا_أنواع_ساجا_ستيب_خيارات": "restate_saga.types.SagaStepOptions",
    "ريستات_ساجا_أنواع_ساجا_كونتيكست": "restate_saga.types.SagaContext",
    "ريستات_ساجا_أنواع_ساجا_وركفلو_خيارات": "restate_saga.types.SagaWorkflowOptions",
    "ريستات_ساجا_أنواع_ستيب_إعادة_محاولة_بوليسي": "restate_saga.types.StepRetryPolicy",
    "ريستات_ساجا_أنواع_وركفلو_إعادة_محاولة_بوليسي": "restate_saga.types.WorkflowRetryPolicy",
    "ريستات_ساجا_خطأ_ريجيستري_امسح_تيرمينال_يرورس": "restate_saga.error_registry.clear_terminal_errors",
    "ريستات_ساجا_خطأ_ريجيستري_جلب_جلوبال_خطأ_مابير": "restate_saga.error_registry.get_global_error_mapper",
    "ريستات_ساجا_خطأ_ريجيستري_ريجيستير_تيرمينال_يرورس": "restate_saga.error_registry.register_terminal_errors",
    "ريستات_ساجا_خطأ_ريجيستري_ريسولف_تيرمينال_خطأ": "restate_saga.error_registry.resolve_terminal_error",
    "ريستات_ساجا_خطأ_ريجيستري_ضبط_جلوبال_خطأ_مابير": "restate_saga.error_registry.set_global_error_mapper",
    "ريستات_ساجا_خطأ_ريجيستري_ونريجيستير_تيرمينال_يرورس": "restate_saga.error_registry.unregister_terminal_errors",
    "ريستات_ساجا_ريستات_وركفلوس_إنشاء_ساجا_ريستات_وركفلو": "restate_saga.restate_workflows.create_saga_restate_workflow",
    "ريستات_ساجا_ريستات_وركفلوس_ساجا_ريستات_وركفلو": "restate_saga.restate_workflows.SagaRestateWorkflow",
    "ريستات_ساجا_ريستات_وركفلوس_ساجا_ريستات_وركفلو_شغّل_اس_ستيب": "restate_saga.restate_workflows.SagaRestateWorkflow.run_as_step",
    "ريستات_ساجا_ريستات_وركفلوس_ساجا_ريستات_وركفلو_مين": "restate_saga.restate_workflows.SagaRestateWorkflow.main",
    "ريستات_ساجا_ستيب_ريسبونس_ستيب_ريسبونس": "restate_saga.step_response.StepResponse",
    "ريستات_ساجا_ستيب_ريسبونس_ستيب_ريسبونس_بيرمانينت_فيلور": "restate_saga.step_response.StepResponse.permanent_failure",
    "ريستات_ساجا_ستيبس_إنشاء_ساجا_ستيب": "restate_saga.steps.create_saga_step",
    "ريستات_ساجا_ستيبس_إنشاء_ساجا_ستيب_صارم": "restate_saga.steps.create_saga_step_strict",
    "ريستات_ساجا_ستيبس_ساجا_ستيب": "restate_saga.steps.saga_step",
    "ريستات_ساجا_ستيبس_ساجا_ستيب_صارم": "restate_saga.steps.saga_step_strict",
    "ريستات_ساجا_فيرتوال_وبجيكتس_إنشاء_ساجا_فيرتوال_وبجيكت": "restate_saga.virtual_objects.create_saga_virtual_object",
    "ريستات_ساجا_فيرتوال_وبجيكتس_ساجا_فيرتوال_وبجيكت": "restate_saga.virtual_objects.SagaVirtualObject",
    "ريستات_ساجا_فيرتوال_وبجيكتس_ساجا_فيرتوال_وبجيكت_هاندلير": "restate_saga.virtual_objects.SagaVirtualObject.handler",
    "ريستات_ساجا_نيستيد_إنشاء_ساجا_مودول": "restate_saga.nested.create_saga_module",
    "ريستات_ساجا_نيستيد_شغّل_نيستيد_ساجا": "restate_saga.nested.run_nested_saga",
    "ريستات_ساجا_وركفلوس_إنشاء_ساجا_وركفلو": "restate_saga.workflows.create_saga_workflow",
    "ريستات_ساجا_وركفلوس_ساجا_وركفلو": "restate_saga.workflows.saga_workflow",
    "ريستات_ساجا_وركفلوس_ساجا_وركفلو_سيرفيك": "restate_saga.workflows.SagaWorkflowService",
    "ريستات_ساجا_وركفلوس_ساجا_وركفلو_سيرفيك_شغّل_اس_ستيب": "restate_saga.workflows.SagaWorkflowService.run_as_step",
}

RESTATE_SAGA_CONSTS = {
    "ريستات_ساجا_أنواع_TYPE_تشيكينج": "restate_saga.types.TYPE_CHECKING",
    "ريستات_ساجا_خطأ_ريجيستري_TYPE_تشيكينج": "restate_saga.error_registry.TYPE_CHECKING",
}

IMPORT_MODULES = ['restate_saga', 'restate_saga.error_registry', 'restate_saga.nested', 'restate_saga.restate_workflows', 'restate_saga.step_response', 'restate_saga.steps', 'restate_saga.types', 'restate_saga.virtual_objects', 'restate_saga.workflows']
IMPORT_CHECK = r"(?<![\w.])(?:restate_saga)\."
IMPORT_STATEMENT = "import " + ", ".join(IMPORT_MODULES)

RESTATE_SAGA_HELP = [
    "# restate_saga - مكتبة restate_saga للغة APL",
]

_RESTATE_SAGA_TOKEN = re.compile(
    r"(?P<dot>\.)?"
    r"(?P<word>(?!\d)[\w\u064B-\u065F\u0670]+)"
    r"(?P<open>\s*\()?"
)

USER_NAMES = set()


def _restate_saga_replace(match):
    dot = match.group("dot")
    word = match.group("word")
    open_paren = match.group("open")
    if word in USER_NAMES:
        return match.group(0)
    if dot:
        return match.group(0)
    if word in RESTATE_SAGA_CONSTS:
        return RESTATE_SAGA_CONSTS[word]
    if word in RESTATE_SAGA_FUNCS:
        return RESTATE_SAGA_FUNCS[word] + (open_paren or "")
    return match.group(0)


def RESTATE_SAGA_SUBSTITUTE(text):
    """يترجم كلمات المكتبة في نص واحد ويُرجع المترجم."""
    if not text:
        return text
    return _RESTATE_SAGA_TOKEN.sub(_restate_saga_replace, text)
