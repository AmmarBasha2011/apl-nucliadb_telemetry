"""مولّد تلقائياً — مكتبة nucliadb_telemetry لـ APL.

مكتبة nucliadb_telemetry للغة APL.

كل الأسماء وُلّدت آلياً من معرّفات الحزمة الحقيقية nucliadb_telemetry، وتُرجم كل اسم إلى مسار
Python كامل. كل عنصر يشير إلى كائن Python حقيقي في الحزمة.
"""

import re

NUCLIADB_TELEMETRY_FUNCS = {
    "نوكليادب_تيليميتري_جربك_GRPC_تيليميتري": "nucliadb_telemetry.grpc.GRPCTelemetry",
    "نوكليادب_تيليميتري_جربك_GRPC_تيليميتري_ينيت_سيرفير": "nucliadb_telemetry.grpc.GRPCTelemetry.init_server",
    "نوكليادب_تيليميتري_جربك_GRPC_تيليميتري_ينيت_كلينت": "nucliadb_telemetry.grpc.GRPCTelemetry.init_client",
    "نوكليادب_تيليميتري_جربك_افتح_تيليميتري_سيرفير_ينتيرسيبتور": "nucliadb_telemetry.grpc.OpenTelemetryServerInterceptor",
    "نوكليادب_تيليميتري_جربك_افتح_تيليميتري_سيرفير_ينتيرسيبتور_بدء_سبان_سيرفير": "nucliadb_telemetry.grpc.OpenTelemetryServerInterceptor.start_span_server",
    "نوكليادب_تيليميتري_جربك_افتح_تيليميتري_سيرفير_ينتيرسيبتور_ينتيرسيبت_سيرفيك": "nucliadb_telemetry.grpc.OpenTelemetryServerInterceptor.intercept_service",
    "نوكليادب_تيليميتري_جربك_بدء_سبان_كلينت": "nucliadb_telemetry.grpc.start_span_client",
    "نوكليادب_تيليميتري_جربك_تدفق_تدفق_كلينت_ينتيرسيبتور": "nucliadb_telemetry.grpc.StreamStreamClientInterceptor",
    "نوكليادب_تيليميتري_جربك_تدفق_تدفق_كلينت_ينتيرسيبتور_ينتيرسيبت_تدفق_تدفق": "nucliadb_telemetry.grpc.StreamStreamClientInterceptor.intercept_stream_stream",
    "نوكليادب_تيليميتري_جربك_تدفق_وناري_كلينت_ينتيرسيبتور": "nucliadb_telemetry.grpc.StreamUnaryClientInterceptor",
    "نوكليادب_تيليميتري_جربك_تدفق_وناري_كلينت_ينتيرسيبتور_ينتيرسيبت_تدفق_وناري": "nucliadb_telemetry.grpc.StreamUnaryClientInterceptor.intercept_stream_unary",
    "نوكليادب_تيليميتري_جربك_جلب_سيرفير_ينتيرسيبتورس": "nucliadb_telemetry.grpc.get_server_interceptors",
    "نوكليادب_تيليميتري_جربك_جلب_كلينت_ينتيرسيبتورس": "nucliadb_telemetry.grpc.get_client_interceptors",
    "نوكليادب_تيليميتري_جربك_سينتري_سينتري_ينتيرسيبتور": "nucliadb_telemetry.grpc_sentry.SentryInterceptor",
    "نوكليادب_تيليميتري_جربك_سينتري_سينتري_ينتيرسيبتور_ينتيرسيبت_سيرفيك": "nucliadb_telemetry.grpc_sentry.SentryInterceptor.intercept_service",
    "نوكليادب_تيليميتري_جربك_فينيش_سبان_جربك": "nucliadb_telemetry.grpc.finish_span_grpc",
    "نوكليادب_تيليميتري_جربك_ميتريكس_تدفق_تدفق_كلينت_ينتيرسيبتور": "nucliadb_telemetry.grpc_metrics.StreamStreamClientInterceptor",
    "نوكليادب_تيليميتري_جربك_ميتريكس_تدفق_تدفق_كلينت_ينتيرسيبتور_ينتيرسيبت_تدفق_تدفق": "nucliadb_telemetry.grpc_metrics.StreamStreamClientInterceptor.intercept_stream_stream",
    "نوكليادب_تيليميتري_جربك_ميتريكس_تدفق_وناري_كلينت_ينتيرسيبتور": "nucliadb_telemetry.grpc_metrics.StreamUnaryClientInterceptor",
    "نوكليادب_تيليميتري_جربك_ميتريكس_تدفق_وناري_كلينت_ينتيرسيبتور_ينتيرسيبت_تدفق_وناري": "nucliadb_telemetry.grpc_metrics.StreamUnaryClientInterceptor.intercept_stream_unary",
    "نوكليادب_تيليميتري_جربك_ميتريكس_فينيش_متري_جربك": "nucliadb_telemetry.grpc_metrics.finish_metric_grpc",
    "نوكليادب_تيليميتري_جربك_ميتريكس_ميتريكس_سيرفير_ينتيرسيبتور": "nucliadb_telemetry.grpc_metrics.MetricsServerInterceptor",
    "نوكليادب_تيليميتري_جربك_ميتريكس_ميتريكس_سيرفير_ينتيرسيبتور_ينتيرسيبت_سيرفيك": "nucliadb_telemetry.grpc_metrics.MetricsServerInterceptor.intercept_service",
    "نوكليادب_تيليميتري_جربك_ميتريكس_وناري_تدفق_كلينت_ينتيرسيبتور": "nucliadb_telemetry.grpc_metrics.UnaryStreamClientInterceptor",
    "نوكليادب_تيليميتري_جربك_ميتريكس_وناري_تدفق_كلينت_ينتيرسيبتور_ينتيرسيبت_وناري_تدفق": "nucliadb_telemetry.grpc_metrics.UnaryStreamClientInterceptor.intercept_unary_stream",
    "نوكليادب_تيليميتري_جربك_ميتريكس_وناري_وناري_كلينت_ينتيرسيبتور": "nucliadb_telemetry.grpc_metrics.UnaryUnaryClientInterceptor",
    "نوكليادب_تيليميتري_جربك_ميتريكس_وناري_وناري_كلينت_ينتيرسيبتور_ينتيرسيبت_وناري_وناري": "nucliadb_telemetry.grpc_metrics.UnaryUnaryClientInterceptor.intercept_unary_unary",
    "نوكليادب_تيليميتري_جربك_وناري_تدفق_كلينت_ينتيرسيبتور": "nucliadb_telemetry.grpc.UnaryStreamClientInterceptor",
    "نوكليادب_تيليميتري_جربك_وناري_تدفق_كلينت_ينتيرسيبتور_ينتيرسيبت_وناري_تدفق": "nucliadb_telemetry.grpc.UnaryStreamClientInterceptor.intercept_unary_stream",
    "نوكليادب_تيليميتري_جربك_وناري_وناري_كلينت_ينتيرسيبتور": "nucliadb_telemetry.grpc.UnaryUnaryClientInterceptor",
    "نوكليادب_تيليميتري_جربك_وناري_وناري_كلينت_ينتيرسيبتور_ينتيرسيبت_وناري_وناري": "nucliadb_telemetry.grpc.UnaryUnaryClientInterceptor.intercept_unary_unary",
    "نوكليادب_تيليميتري_سيتينجس_تيليميتري_سيتينجس": "nucliadb_telemetry.settings.TelemetrySettings",
    "نوكليادب_تيليميتري_سيتينجس_تيليميتري_سيتينجس_تراسينج_ينابليد": "nucliadb_telemetry.settings.TelemetrySettings.tracing_enabled",
    "نوكليادب_تيليميتري_سيتينجس_سجل_اوتبوت_نوع": "nucliadb_telemetry.settings.LogOutputType",
    "نوكليادب_تيليميتري_سيتينجس_سجل_سيتينجس": "nucliadb_telemetry.settings.LogSettings",
    "نوكليادب_تيليميتري_سيتينجس_سجل_فورمات_نوع": "nucliadb_telemetry.settings.LogFormatType",
    "نوكليادب_تيليميتري_سيتينجس_سجل_ليفيل": "nucliadb_telemetry.settings.LogLevel",
    "نوكليادب_تيليميتري_كومون_ضبط_سبان_استثناء": "nucliadb_telemetry.common.set_span_exception",
    "نوكليادب_تيليميتري_كونتيكست_أضف_كونتيكست": "nucliadb_telemetry.context.add_context",
    "نوكليادب_تيليميتري_كونتيكست_امسح_كونتيكست": "nucliadb_telemetry.context.clear_context",
    "نوكليادب_تيليميتري_كونتيكست_جلب_كونتيكست": "nucliadb_telemetry.context.get_context",
    "نوكليادب_تيليميتري_كونتيكست_ضبط_معلومات_عند_سبان": "nucliadb_telemetry.context.set_info_on_span",
    "نوكليادب_تيليميتري_لوجس_JSON_فورماتير": "nucliadb_telemetry.logs.JSONFormatter",
    "نوكليادب_تيليميتري_لوجس_JSON_فورماتير_فورمات": "nucliadb_telemetry.logs.JSONFormatter.format",
    "نوكليادب_تيليميتري_لوجس_JSON_فورماتير_فيل_سجل_بيانات": "nucliadb_telemetry.logs.JSONFormatter.fill_log_data",
    "نوكليادب_تيليميتري_لوجس_سيتوب_اكسيس_تسجيل": "nucliadb_telemetry.logs.setup_access_logging",
    "نوكليادب_تيليميتري_لوجس_سيتوب_تسجيل": "nucliadb_telemetry.logs.setup_logging",
    "نوكليادب_تيليميتري_لوجس_وفيكورن_اكسيس_فورماتير": "nucliadb_telemetry.logs.UvicornAccessFormatter",
    "نوكليادب_تيليميتري_لوجس_وفيكورن_اكسيس_فورماتير_فورمات": "nucliadb_telemetry.logs.UvicornAccessFormatter.format",
    "نوكليادب_تيليميتري_لوجس_يكسترا_فروم_ريكورد": "nucliadb_telemetry.logs.extra_from_record",
    "نوكليادب_تيليميتري_لوجس_يكسترا_فورماتير": "nucliadb_telemetry.logs.ExtraFormatter",
    "نوكليادب_تيليميتري_لوجس_يكسترا_فورماتير_فورمات": "nucliadb_telemetry.logs.ExtraFormatter.format",
    "نوكليادب_تيليميتري_ميتريكس_جارباج_كوليكتور_وبسيرفير": "nucliadb_telemetry.metrics.GarbageCollectorObserver",
    "نوكليادب_تيليميتري_ميتريكس_جارباج_كوليكتور_وبسيرفير_رد_نداء": "nucliadb_telemetry.metrics.GarbageCollectorObserver.callback",
    "نوكليادب_تيليميتري_ميتريكس_جاوج": "nucliadb_telemetry.metrics.Gauge",
    "نوكليادب_تيليميتري_ميتريكس_جاوج_احذف": "nucliadb_telemetry.metrics.Gauge.remove",
    "نوكليادب_تيليميتري_ميتريكس_جاوج_ديك": "nucliadb_telemetry.metrics.Gauge.dec",
    "نوكليادب_تيليميتري_ميتريكس_جاوج_ضبط": "nucliadb_telemetry.metrics.Gauge.set",
    "نوكليادب_تيليميتري_ميتريكس_جاوج_ينك": "nucliadb_telemetry.metrics.Gauge.inc",
    "نوكليادب_تيليميتري_ميتريكس_كاونتير": "nucliadb_telemetry.metrics.Counter",
    "نوكليادب_تيليميتري_ميتريكس_كاونتير_ينك": "nucliadb_telemetry.metrics.Counter.inc",
    "نوكليادب_تيليميتري_ميتريكس_هيستوجرام": "nucliadb_telemetry.metrics.Histogram",
    "نوكليادب_تيليميتري_ميتريكس_هيستوجرام_وبسيرف": "nucliadb_telemetry.metrics.Histogram.observe",
    "نوكليادب_تيليميتري_ميتريكس_وبسيرفير": "nucliadb_telemetry.metrics.Observer",
    "نوكليادب_تيليميتري_ميتريكس_وبسيرفير_ريكوردير": "nucliadb_telemetry.metrics.ObserverRecorder",
    "نوكليادب_تيليميتري_ميتريكس_وبسيرفير_ريكوردير_بدء": "nucliadb_telemetry.metrics.ObserverRecorder.start",
    "نوكليادب_تيليميتري_ميتريكس_وبسيرفير_ريكوردير_ضبط_ستاتوس": "nucliadb_telemetry.metrics.ObserverRecorder.set_status",
    "نوكليادب_تيليميتري_ميتريكس_وبسيرفير_ريكوردير_نهاية": "nucliadb_telemetry.metrics.ObserverRecorder.end",
    "نوكليادب_تيليميتري_ميتريكس_وبسيرفير_وراب": "nucliadb_telemetry.metrics.Observer.wrap",
    "نوكليادب_تيليميتري_ميتريكس_ينسترومينت_جارباج_كوليكتور": "nucliadb_telemetry.metrics.instrument_garbage_collector",
    "نوكليادب_تيليميتري_يرورس_بوش_سكوب": "nucliadb_telemetry.errors.push_scope",
    "نوكليادب_تيليميتري_يرورس_خطأ_هاندلينج_سيتينجس": "nucliadb_telemetry.errors.ErrorHandlingSettings",
    "نوكليادب_تيليميتري_يرورس_سيتوب_خطأ_هاندلينج": "nucliadb_telemetry.errors.setup_error_handling",
    "نوكليادب_تيليميتري_يرورس_سيتوب_سينتري_تسجيل_ينتيجراتيون": "nucliadb_telemetry.errors.setup_sentry_logging_integration",
    "نوكليادب_تيليميتري_يرورس_سينتري_تسجيل_ينتيجراتيون": "nucliadb_telemetry.errors.SentryLoggingIntegration",
    "نوكليادب_تيليميتري_يرورس_سينتري_هاندلير": "nucliadb_telemetry.errors.SentryHandler",
    "نوكليادب_تيليميتري_يرورس_سينتري_هاندلير_يميت": "nucliadb_telemetry.errors.SentryHandler.emit",
    "نوكليادب_تيليميتري_يرورس_كابتور_استثناء": "nucliadb_telemetry.errors.capture_exception",
    "نوكليادب_تيليميتري_يرورس_كابتور_ميساج": "nucliadb_telemetry.errors.capture_message",
    "نوكليادب_تيليميتري_يرورس_نوب_سكوب": "nucliadb_telemetry.errors.NoopScope",
    "نوكليادب_تيليميتري_يرورس_نوب_سكوب_ضبط_يكسترا": "nucliadb_telemetry.errors.NoopScope.set_extra",
    "نوكليادب_تيليميتري_يوهتب_ينسترومينتيد_كلينت_سيسيون": "nucliadb_telemetry.aiohttp.InstrumentedClientSession",
}

NUCLIADB_TELEMETRY_CONSTS = {
    "نوكليادب_تيليميتري_لوجس_اكسيس_LOG_FMT": "nucliadb_telemetry.logs.ACCESS_LOG_FMT",
    "نوكليادب_تيليميتري_لوجس_اكسيس_LOG_داتيفمت": "nucliadb_telemetry.logs.ACCESS_LOG_DATEFMT",
    "نوكليادب_تيليميتري_ميتريكس_ERROR": "nucliadb_telemetry.metrics.ERROR",
    "نوكليادب_تيليميتري_ميتريكس_INF": "nucliadb_telemetry.metrics.INF",
    "نوكليادب_تيليميتري_ميتريكس_OK": "nucliadb_telemetry.metrics.OK",
    "نوكليادب_تيليميتري_ميتريكس_TYPE_تشيكينج": "nucliadb_telemetry.metrics.TYPE_CHECKING",
    "نوكليادب_تيليميتري_يرورس_سينتري": "nucliadb_telemetry.errors.SENTRY",
    "نوكليادب_تيليميتري_يوهتب_INF": "nucliadb_telemetry.aiohttp.INF",
}

IMPORT_MODULES = ['nucliadb_telemetry', 'nucliadb_telemetry.aiohttp', 'nucliadb_telemetry.common', 'nucliadb_telemetry.context', 'nucliadb_telemetry.errors', 'nucliadb_telemetry.grpc', 'nucliadb_telemetry.grpc_metrics', 'nucliadb_telemetry.grpc_sentry', 'nucliadb_telemetry.logs', 'nucliadb_telemetry.metrics', 'nucliadb_telemetry.settings']
IMPORT_CHECK = r"(?<![\w.])(?:nucliadb_telemetry)\."
IMPORT_STATEMENT = "import " + ", ".join(IMPORT_MODULES)

NUCLIADB_TELEMETRY_HELP = [
    "# nucliadb_telemetry - مكتبة nucliadb_telemetry للغة APL",
]

_NUCLIADB_TELEMETRY_TOKEN = re.compile(
    r"(?P<dot>\.)?"
    r"(?P<word>(?!\d)[\w\u064B-\u065F\u0670]+)"
    r"(?P<open>\s*\()?"
)

USER_NAMES = set()


def _nucliadb_telemetry_replace(match):
    dot = match.group("dot")
    word = match.group("word")
    open_paren = match.group("open")
    if word in USER_NAMES:
        return match.group(0)
    if dot:
        return match.group(0)
    if word in NUCLIADB_TELEMETRY_CONSTS:
        return NUCLIADB_TELEMETRY_CONSTS[word]
    if word in NUCLIADB_TELEMETRY_FUNCS:
        return NUCLIADB_TELEMETRY_FUNCS[word] + (open_paren or "")
    return match.group(0)


def NUCLIADB_TELEMETRY_SUBSTITUTE(text):
    """يترجم كلمات المكتبة في نص واحد ويُرجع المترجم."""
    if not text:
        return text
    return _NUCLIADB_TELEMETRY_TOKEN.sub(_nucliadb_telemetry_replace, text)
