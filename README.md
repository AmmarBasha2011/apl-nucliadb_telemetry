Last updated: 2026-12-16

# مكتبة nucliadb_telemetry للغة APL

مكتبة nucliadb_telemetry للغة APL. كلمات عربية للغة APL تلف حزمة Python الحقيقية `nucliadb_telemetry`.

## التثبيت

```
عمار مكتبة تحميل nucliadb_telemetry
```

أو من داخل مشروعك:

```apl
استورد nucliadb_telemetry
```

## الاستخدام

المكتبة بتلف حزمة Python اسمها `nucliadb_telemetry`، فلازم تكون متسطبة:

```
pip install nucliadb-telemetry
```

## الكلمات اللي بتضيفها

**90 عنصراً عربياً** (الدوال: 82، الثوابت: 8).

| الكلمة | تقابل في Python | النوع |
|---|---|---|
| `نوكليادب_تيليميتري_جربك_GRPC_تيليميتري` | `nucliadb_telemetry.grpc.GRPCTelemetry` | دالة |
| `نوكليادب_تيليميتري_جربك_GRPC_تيليميتري_ينيت_سيرفير` | `nucliadb_telemetry.grpc.GRPCTelemetry.init_server` | دالة |
| `نوكليادب_تيليميتري_جربك_GRPC_تيليميتري_ينيت_كلينت` | `nucliadb_telemetry.grpc.GRPCTelemetry.init_client` | دالة |
| `نوكليادب_تيليميتري_جربك_افتح_تيليميتري_سيرفير_ينتيرسيبتور` | `nucliadb_telemetry.grpc.OpenTelemetryServerInterceptor` | دالة |
| `نوكليادب_تيليميتري_جربك_افتح_تيليميتري_سيرفير_ينتيرسيبتور_بدء_سبان_سيرفير` | `nucliadb_telemetry.grpc.OpenTelemetryServerInterceptor.start_span_server` | دالة |
| `نوكليادب_تيليميتري_جربك_افتح_تيليميتري_سيرفير_ينتيرسيبتور_ينتيرسيبت_سيرفيك` | `nucliadb_telemetry.grpc.OpenTelemetryServerInterceptor.intercept_service` | دالة |
| `نوكليادب_تيليميتري_جربك_بدء_سبان_كلينت` | `nucliadb_telemetry.grpc.start_span_client` | دالة |
| `نوكليادب_تيليميتري_جربك_تدفق_تدفق_كلينت_ينتيرسيبتور` | `nucliadb_telemetry.grpc.StreamStreamClientInterceptor` | دالة |
| `نوكليادب_تيليميتري_جربك_تدفق_تدفق_كلينت_ينتيرسيبتور_ينتيرسيبت_تدفق_تدفق` | `nucliadb_telemetry.grpc.StreamStreamClientInterceptor.intercept_stream_stream` | دالة |
| `نوكليادب_تيليميتري_جربك_تدفق_وناري_كلينت_ينتيرسيبتور` | `nucliadb_telemetry.grpc.StreamUnaryClientInterceptor` | دالة |
| `نوكليادب_تيليميتري_جربك_تدفق_وناري_كلينت_ينتيرسيبتور_ينتيرسيبت_تدفق_وناري` | `nucliadb_telemetry.grpc.StreamUnaryClientInterceptor.intercept_stream_unary` | دالة |
| `نوكليادب_تيليميتري_جربك_جلب_سيرفير_ينتيرسيبتورس` | `nucliadb_telemetry.grpc.get_server_interceptors` | دالة |
| `نوكليادب_تيليميتري_جربك_جلب_كلينت_ينتيرسيبتورس` | `nucliadb_telemetry.grpc.get_client_interceptors` | دالة |
| `نوكليادب_تيليميتري_جربك_سينتري_سينتري_ينتيرسيبتور` | `nucliadb_telemetry.grpc_sentry.SentryInterceptor` | دالة |
| `نوكليادب_تيليميتري_جربك_سينتري_سينتري_ينتيرسيبتور_ينتيرسيبت_سيرفيك` | `nucliadb_telemetry.grpc_sentry.SentryInterceptor.intercept_service` | دالة |
| `نوكليادب_تيليميتري_جربك_فينيش_سبان_جربك` | `nucliadb_telemetry.grpc.finish_span_grpc` | دالة |
| `نوكليادب_تيليميتري_جربك_ميتريكس_تدفق_تدفق_كلينت_ينتيرسيبتور` | `nucliadb_telemetry.grpc_metrics.StreamStreamClientInterceptor` | دالة |
| `نوكليادب_تيليميتري_جربك_ميتريكس_تدفق_تدفق_كلينت_ينتيرسيبتور_ينتيرسيبت_تدفق_تدفق` | `nucliadb_telemetry.grpc_metrics.StreamStreamClientInterceptor.intercept_stream_stream` | دالة |
| `نوكليادب_تيليميتري_جربك_ميتريكس_تدفق_وناري_كلينت_ينتيرسيبتور` | `nucliadb_telemetry.grpc_metrics.StreamUnaryClientInterceptor` | دالة |
| `نوكليادب_تيليميتري_جربك_ميتريكس_تدفق_وناري_كلينت_ينتيرسيبتور_ينتيرسيبت_تدفق_وناري` | `nucliadb_telemetry.grpc_metrics.StreamUnaryClientInterceptor.intercept_stream_unary` | دالة |
| `نوكليادب_تيليميتري_جربك_ميتريكس_فينيش_متري_جربك` | `nucliadb_telemetry.grpc_metrics.finish_metric_grpc` | دالة |
| `نوكليادب_تيليميتري_جربك_ميتريكس_ميتريكس_سيرفير_ينتيرسيبتور` | `nucliadb_telemetry.grpc_metrics.MetricsServerInterceptor` | دالة |
| `نوكليادب_تيليميتري_جربك_ميتريكس_ميتريكس_سيرفير_ينتيرسيبتور_ينتيرسيبت_سيرفيك` | `nucliadb_telemetry.grpc_metrics.MetricsServerInterceptor.intercept_service` | دالة |
| `نوكليادب_تيليميتري_جربك_ميتريكس_وناري_تدفق_كلينت_ينتيرسيبتور` | `nucliadb_telemetry.grpc_metrics.UnaryStreamClientInterceptor` | دالة |
| `نوكليادب_تيليميتري_جربك_ميتريكس_وناري_تدفق_كلينت_ينتيرسيبتور_ينتيرسيبت_وناري_تدفق` | `nucliadb_telemetry.grpc_metrics.UnaryStreamClientInterceptor.intercept_unary_stream` | دالة |
| `نوكليادب_تيليميتري_جربك_ميتريكس_وناري_وناري_كلينت_ينتيرسيبتور` | `nucliadb_telemetry.grpc_metrics.UnaryUnaryClientInterceptor` | دالة |
| `نوكليادب_تيليميتري_جربك_ميتريكس_وناري_وناري_كلينت_ينتيرسيبتور_ينتيرسيبت_وناري_وناري` | `nucliadb_telemetry.grpc_metrics.UnaryUnaryClientInterceptor.intercept_unary_unary` | دالة |
| `نوكليادب_تيليميتري_جربك_وناري_تدفق_كلينت_ينتيرسيبتور` | `nucliadb_telemetry.grpc.UnaryStreamClientInterceptor` | دالة |
| `نوكليادب_تيليميتري_جربك_وناري_تدفق_كلينت_ينتيرسيبتور_ينتيرسيبت_وناري_تدفق` | `nucliadb_telemetry.grpc.UnaryStreamClientInterceptor.intercept_unary_stream` | دالة |
| `نوكليادب_تيليميتري_جربك_وناري_وناري_كلينت_ينتيرسيبتور` | `nucliadb_telemetry.grpc.UnaryUnaryClientInterceptor` | دالة |
| `نوكليادب_تيليميتري_جربك_وناري_وناري_كلينت_ينتيرسيبتور_ينتيرسيبت_وناري_وناري` | `nucliadb_telemetry.grpc.UnaryUnaryClientInterceptor.intercept_unary_unary` | دالة |
| `نوكليادب_تيليميتري_سيتينجس_تيليميتري_سيتينجس` | `nucliadb_telemetry.settings.TelemetrySettings` | دالة |
| `نوكليادب_تيليميتري_سيتينجس_تيليميتري_سيتينجس_تراسينج_ينابليد` | `nucliadb_telemetry.settings.TelemetrySettings.tracing_enabled` | دالة |
| `نوكليادب_تيليميتري_سيتينجس_سجل_اوتبوت_نوع` | `nucliadb_telemetry.settings.LogOutputType` | دالة |
| `نوكليادب_تيليميتري_سيتينجس_سجل_سيتينجس` | `nucliadb_telemetry.settings.LogSettings` | دالة |
| `نوكليادب_تيليميتري_سيتينجس_سجل_فورمات_نوع` | `nucliadb_telemetry.settings.LogFormatType` | دالة |
| `نوكليادب_تيليميتري_سيتينجس_سجل_ليفيل` | `nucliadb_telemetry.settings.LogLevel` | دالة |
| `نوكليادب_تيليميتري_كومون_ضبط_سبان_استثناء` | `nucliadb_telemetry.common.set_span_exception` | دالة |
| `نوكليادب_تيليميتري_كونتيكست_أضف_كونتيكست` | `nucliadb_telemetry.context.add_context` | دالة |
| `نوكليادب_تيليميتري_كونتيكست_امسح_كونتيكست` | `nucliadb_telemetry.context.clear_context` | دالة |
| `نوكليادب_تيليميتري_كونتيكست_جلب_كونتيكست` | `nucliadb_telemetry.context.get_context` | دالة |
| `نوكليادب_تيليميتري_كونتيكست_ضبط_معلومات_عند_سبان` | `nucliadb_telemetry.context.set_info_on_span` | دالة |
| `نوكليادب_تيليميتري_لوجس_JSON_فورماتير` | `nucliadb_telemetry.logs.JSONFormatter` | دالة |
| `نوكليادب_تيليميتري_لوجس_JSON_فورماتير_فورمات` | `nucliadb_telemetry.logs.JSONFormatter.format` | دالة |
| `نوكليادب_تيليميتري_لوجس_JSON_فورماتير_فيل_سجل_بيانات` | `nucliadb_telemetry.logs.JSONFormatter.fill_log_data` | دالة |
| `نوكليادب_تيليميتري_لوجس_سيتوب_اكسيس_تسجيل` | `nucliadb_telemetry.logs.setup_access_logging` | دالة |
| `نوكليادب_تيليميتري_لوجس_سيتوب_تسجيل` | `nucliadb_telemetry.logs.setup_logging` | دالة |
| `نوكليادب_تيليميتري_لوجس_وفيكورن_اكسيس_فورماتير` | `nucliadb_telemetry.logs.UvicornAccessFormatter` | دالة |
| `نوكليادب_تيليميتري_لوجس_وفيكورن_اكسيس_فورماتير_فورمات` | `nucliadb_telemetry.logs.UvicornAccessFormatter.format` | دالة |
| `نوكليادب_تيليميتري_لوجس_يكسترا_فروم_ريكورد` | `nucliadb_telemetry.logs.extra_from_record` | دالة |
| `نوكليادب_تيليميتري_لوجس_يكسترا_فورماتير` | `nucliadb_telemetry.logs.ExtraFormatter` | دالة |
| `نوكليادب_تيليميتري_لوجس_يكسترا_فورماتير_فورمات` | `nucliadb_telemetry.logs.ExtraFormatter.format` | دالة |
| `نوكليادب_تيليميتري_ميتريكس_جارباج_كوليكتور_وبسيرفير` | `nucliadb_telemetry.metrics.GarbageCollectorObserver` | دالة |
| `نوكليادب_تيليميتري_ميتريكس_جارباج_كوليكتور_وبسيرفير_رد_نداء` | `nucliadb_telemetry.metrics.GarbageCollectorObserver.callback` | دالة |
| `نوكليادب_تيليميتري_ميتريكس_جاوج` | `nucliadb_telemetry.metrics.Gauge` | دالة |
| `نوكليادب_تيليميتري_ميتريكس_جاوج_احذف` | `nucliadb_telemetry.metrics.Gauge.remove` | دالة |
| `نوكليادب_تيليميتري_ميتريكس_جاوج_ديك` | `nucliadb_telemetry.metrics.Gauge.dec` | دالة |
| `نوكليادب_تيليميتري_ميتريكس_جاوج_ضبط` | `nucliadb_telemetry.metrics.Gauge.set` | دالة |
| `نوكليادب_تيليميتري_ميتريكس_جاوج_ينك` | `nucliadb_telemetry.metrics.Gauge.inc` | دالة |
| `نوكليادب_تيليميتري_ميتريكس_كاونتير` | `nucliadb_telemetry.metrics.Counter` | دالة |
| `نوكليادب_تيليميتري_ميتريكس_كاونتير_ينك` | `nucliadb_telemetry.metrics.Counter.inc` | دالة |
| `نوكليادب_تيليميتري_ميتريكس_هيستوجرام` | `nucliadb_telemetry.metrics.Histogram` | دالة |
| `نوكليادب_تيليميتري_ميتريكس_هيستوجرام_وبسيرف` | `nucliadb_telemetry.metrics.Histogram.observe` | دالة |
| `نوكليادب_تيليميتري_ميتريكس_وبسيرفير` | `nucliadb_telemetry.metrics.Observer` | دالة |
| `نوكليادب_تيليميتري_ميتريكس_وبسيرفير_ريكوردير` | `nucliadb_telemetry.metrics.ObserverRecorder` | دالة |
| `نوكليادب_تيليميتري_ميتريكس_وبسيرفير_ريكوردير_بدء` | `nucliadb_telemetry.metrics.ObserverRecorder.start` | دالة |
| `نوكليادب_تيليميتري_ميتريكس_وبسيرفير_ريكوردير_ضبط_ستاتوس` | `nucliadb_telemetry.metrics.ObserverRecorder.set_status` | دالة |
| `نوكليادب_تيليميتري_ميتريكس_وبسيرفير_ريكوردير_نهاية` | `nucliadb_telemetry.metrics.ObserverRecorder.end` | دالة |
| `نوكليادب_تيليميتري_ميتريكس_وبسيرفير_وراب` | `nucliadb_telemetry.metrics.Observer.wrap` | دالة |
| `نوكليادب_تيليميتري_ميتريكس_ينسترومينت_جارباج_كوليكتور` | `nucliadb_telemetry.metrics.instrument_garbage_collector` | دالة |
| `نوكليادب_تيليميتري_يرورس_بوش_سكوب` | `nucliadb_telemetry.errors.push_scope` | دالة |
| `نوكليادب_تيليميتري_يرورس_خطأ_هاندلينج_سيتينجس` | `nucliadb_telemetry.errors.ErrorHandlingSettings` | دالة |
| `نوكليادب_تيليميتري_يرورس_سيتوب_خطأ_هاندلينج` | `nucliadb_telemetry.errors.setup_error_handling` | دالة |
| `نوكليادب_تيليميتري_يرورس_سيتوب_سينتري_تسجيل_ينتيجراتيون` | `nucliadb_telemetry.errors.setup_sentry_logging_integration` | دالة |
| `نوكليادب_تيليميتري_يرورس_سينتري_تسجيل_ينتيجراتيون` | `nucliadb_telemetry.errors.SentryLoggingIntegration` | دالة |
| `نوكليادب_تيليميتري_يرورس_سينتري_هاندلير` | `nucliadb_telemetry.errors.SentryHandler` | دالة |
| `نوكليادب_تيليميتري_يرورس_سينتري_هاندلير_يميت` | `nucliadb_telemetry.errors.SentryHandler.emit` | دالة |
| `نوكليادب_تيليميتري_يرورس_كابتور_استثناء` | `nucliadb_telemetry.errors.capture_exception` | دالة |
| `نوكليادب_تيليميتري_يرورس_كابتور_ميساج` | `nucliadb_telemetry.errors.capture_message` | دالة |
| `نوكليادب_تيليميتري_يرورس_نوب_سكوب` | `nucliadb_telemetry.errors.NoopScope` | دالة |
| `نوكليادب_تيليميتري_يرورس_نوب_سكوب_ضبط_يكسترا` | `nucliadb_telemetry.errors.NoopScope.set_extra` | دالة |
| `نوكليادب_تيليميتري_يوهتب_ينسترومينتيد_كلينت_سيسيون` | `nucliadb_telemetry.aiohttp.InstrumentedClientSession` | دالة |
| `نوكليادب_تيليميتري_لوجس_اكسيس_LOG_FMT` | `nucliadb_telemetry.logs.ACCESS_LOG_FMT` | ثابت |
| `نوكليادب_تيليميتري_لوجس_اكسيس_LOG_داتيفمت` | `nucliadb_telemetry.logs.ACCESS_LOG_DATEFMT` | ثابت |
| `نوكليادب_تيليميتري_ميتريكس_ERROR` | `nucliadb_telemetry.metrics.ERROR` | ثابت |
| `نوكليادب_تيليميتري_ميتريكس_INF` | `nucliadb_telemetry.metrics.INF` | ثابت |
| `نوكليادب_تيليميتري_ميتريكس_OK` | `nucliadb_telemetry.metrics.OK` | ثابت |
| `نوكليادب_تيليميتري_ميتريكس_TYPE_تشيكينج` | `nucliadb_telemetry.metrics.TYPE_CHECKING` | ثابت |
| `نوكليادب_تيليميتري_يرورس_سينتري` | `nucliadb_telemetry.errors.SENTRY` | ثابت |
| `نوكليادب_تيليميتري_يوهتب_INF` | `nucliadb_telemetry.aiohttp.INF` | ثابت |
