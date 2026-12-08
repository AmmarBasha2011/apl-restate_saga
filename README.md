# مكتبة restate_saga للغة APL

مكتبة restate_saga للغة APL. كلمات عربية للغة APL تلف حزمة Python الحقيقية `restate_saga`.

## التثبيت

```
عمار مكتبة تحميل restate_saga
```

أو من داخل مشروعك:

```apl
استورد restate_saga
```

## الاستخدام

المكتبة بتلف حزمة Python اسمها `restate_saga`، فلازم تكون متسطبة:

```
pip install restate-saga
```

## الكلمات اللي بتضيفها

**32 عنصراً عربياً** (الدوال: 30، الثوابت: 2).

| الكلمة | تقابل في Python | النوع |
|---|---|---|
| `ريستات_ساجا_أنواع_ساجا_ستيب_خيارات` | `restate_saga.types.SagaStepOptions` | دالة |
| `ريستات_ساجا_أنواع_ساجا_كونتيكست` | `restate_saga.types.SagaContext` | دالة |
| `ريستات_ساجا_أنواع_ساجا_وركفلو_خيارات` | `restate_saga.types.SagaWorkflowOptions` | دالة |
| `ريستات_ساجا_أنواع_ستيب_إعادة_محاولة_بوليسي` | `restate_saga.types.StepRetryPolicy` | دالة |
| `ريستات_ساجا_أنواع_وركفلو_إعادة_محاولة_بوليسي` | `restate_saga.types.WorkflowRetryPolicy` | دالة |
| `ريستات_ساجا_خطأ_ريجيستري_امسح_تيرمينال_يرورس` | `restate_saga.error_registry.clear_terminal_errors` | دالة |
| `ريستات_ساجا_خطأ_ريجيستري_جلب_جلوبال_خطأ_مابير` | `restate_saga.error_registry.get_global_error_mapper` | دالة |
| `ريستات_ساجا_خطأ_ريجيستري_ريجيستير_تيرمينال_يرورس` | `restate_saga.error_registry.register_terminal_errors` | دالة |
| `ريستات_ساجا_خطأ_ريجيستري_ريسولف_تيرمينال_خطأ` | `restate_saga.error_registry.resolve_terminal_error` | دالة |
| `ريستات_ساجا_خطأ_ريجيستري_ضبط_جلوبال_خطأ_مابير` | `restate_saga.error_registry.set_global_error_mapper` | دالة |
| `ريستات_ساجا_خطأ_ريجيستري_ونريجيستير_تيرمينال_يرورس` | `restate_saga.error_registry.unregister_terminal_errors` | دالة |
| `ريستات_ساجا_ريستات_وركفلوس_إنشاء_ساجا_ريستات_وركفلو` | `restate_saga.restate_workflows.create_saga_restate_workflow` | دالة |
| `ريستات_ساجا_ريستات_وركفلوس_ساجا_ريستات_وركفلو` | `restate_saga.restate_workflows.SagaRestateWorkflow` | دالة |
| `ريستات_ساجا_ريستات_وركفلوس_ساجا_ريستات_وركفلو_شغّل_اس_ستيب` | `restate_saga.restate_workflows.SagaRestateWorkflow.run_as_step` | دالة |
| `ريستات_ساجا_ريستات_وركفلوس_ساجا_ريستات_وركفلو_مين` | `restate_saga.restate_workflows.SagaRestateWorkflow.main` | دالة |
| `ريستات_ساجا_ستيب_ريسبونس_ستيب_ريسبونس` | `restate_saga.step_response.StepResponse` | دالة |
| `ريستات_ساجا_ستيب_ريسبونس_ستيب_ريسبونس_بيرمانينت_فيلور` | `restate_saga.step_response.StepResponse.permanent_failure` | دالة |
| `ريستات_ساجا_ستيبس_إنشاء_ساجا_ستيب` | `restate_saga.steps.create_saga_step` | دالة |
| `ريستات_ساجا_ستيبس_إنشاء_ساجا_ستيب_صارم` | `restate_saga.steps.create_saga_step_strict` | دالة |
| `ريستات_ساجا_ستيبس_ساجا_ستيب` | `restate_saga.steps.saga_step` | دالة |
| `ريستات_ساجا_ستيبس_ساجا_ستيب_صارم` | `restate_saga.steps.saga_step_strict` | دالة |
| `ريستات_ساجا_فيرتوال_وبجيكتس_إنشاء_ساجا_فيرتوال_وبجيكت` | `restate_saga.virtual_objects.create_saga_virtual_object` | دالة |
| `ريستات_ساجا_فيرتوال_وبجيكتس_ساجا_فيرتوال_وبجيكت` | `restate_saga.virtual_objects.SagaVirtualObject` | دالة |
| `ريستات_ساجا_فيرتوال_وبجيكتس_ساجا_فيرتوال_وبجيكت_هاندلير` | `restate_saga.virtual_objects.SagaVirtualObject.handler` | دالة |
| `ريستات_ساجا_نيستيد_إنشاء_ساجا_مودول` | `restate_saga.nested.create_saga_module` | دالة |
| `ريستات_ساجا_نيستيد_شغّل_نيستيد_ساجا` | `restate_saga.nested.run_nested_saga` | دالة |
| `ريستات_ساجا_وركفلوس_إنشاء_ساجا_وركفلو` | `restate_saga.workflows.create_saga_workflow` | دالة |
| `ريستات_ساجا_وركفلوس_ساجا_وركفلو` | `restate_saga.workflows.saga_workflow` | دالة |
| `ريستات_ساجا_وركفلوس_ساجا_وركفلو_سيرفيك` | `restate_saga.workflows.SagaWorkflowService` | دالة |
| `ريستات_ساجا_وركفلوس_ساجا_وركفلو_سيرفيك_شغّل_اس_ستيب` | `restate_saga.workflows.SagaWorkflowService.run_as_step` | دالة |
| `ريستات_ساجا_أنواع_TYPE_تشيكينج` | `restate_saga.types.TYPE_CHECKING` | ثابت |
| `ريستات_ساجا_خطأ_ريجيستري_TYPE_تشيكينج` | `restate_saga.error_registry.TYPE_CHECKING` | ثابت |
