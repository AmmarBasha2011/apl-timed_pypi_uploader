"""مولّد تلقائياً — مكتبة timed_pypi_uploader لـ APL.

مكتبة timed_pypi_uploader للغة APL.

كل الأسماء وُلّدت آلياً من معرّفات الحزمة الحقيقية timed_pypi_uploader، وتُرجم كل اسم إلى مسار
Python كامل. كل عنصر يشير إلى كائن Python حقيقي في الحزمة.
"""

import re

TIMED_PYPI_UPLOADER_FUNCS = {
    "تيميد_بيبي_وبلودير_إعداد_إعداد": "timed_pypi_uploader.config.Config",
    "تيميد_بيبي_وبلودير_إعداد_إعداد_حمّل": "timed_pypi_uploader.config.Config.load",
    "تيميد_بيبي_وبلودير_إعداد_إعداد_ساف": "timed_pypi_uploader.config.Config.save",
    "تيميد_بيبي_وبلودير_إعداد_احذف_توكين": "timed_pypi_uploader.config.delete_token",
    "تيميد_بيبي_وبلودير_إعداد_جلب_توكين": "timed_pypi_uploader.config.get_token",
    "تيميد_بيبي_وبلودير_إعداد_ستشيدول_إعداد": "timed_pypi_uploader.config.ScheduleConfig",
    "تيميد_بيبي_وبلودير_إعداد_ستور_توكين": "timed_pypi_uploader.config.store_token",
    "تيميد_بيبي_وبلودير_بويلدير_بويلد_باكاج": "timed_pypi_uploader.builder.build_package",
    "تيميد_بيبي_وبلودير_بويلدير_بويلد_خطأ": "timed_pypi_uploader.builder.BuildError",
    "تيميد_بيبي_وبلودير_ستشيدولير_ستشيدول_ريليس": "timed_pypi_uploader.scheduler.schedule_release",
    "تيميد_بيبي_وبلودير_ستشيدولير_ستشيدولير_خطأ": "timed_pypi_uploader.scheduler.SchedulerError",
    "تيميد_بيبي_وبلودير_ستشيدولير_شغّل_ريليس": "timed_pypi_uploader.scheduler.run_release",
    "تيميد_بيبي_وبلودير_كلي_إنشاء_اب": "timed_pypi_uploader.cli.create_app",
    "تيميد_بيبي_وبلودير_نوتيفيكاتيونس_ريليس_يفينت": "timed_pypi_uploader.notifications.ReleaseEvent",
    "تيميد_بيبي_وبلودير_نوتيفيكاتيونس_ريليس_يفينت_إلى_قاموس": "timed_pypi_uploader.notifications.ReleaseEvent.to_dict",
    "تيميد_بيبي_وبلودير_نوتيفيكاتيونس_نوتيفيكاتيون_ماناجير": "timed_pypi_uploader.notifications.NotificationManager",
    "تيميد_بيبي_وبلودير_نوتيفيكاتيونس_نوتيفيكاتيون_ماناجير_أضف_ويبهوك": "timed_pypi_uploader.notifications.NotificationManager.add_webhook",
    "تيميد_بيبي_وبلودير_نوتيفيكاتيونس_نوتيفيكاتيون_ماناجير_أضف_يميل": "timed_pypi_uploader.notifications.NotificationManager.add_email",
    "تيميد_بيبي_وبلودير_نوتيفيكاتيونس_نوتيفيكاتيون_ماناجير_نوتيفي": "timed_pypi_uploader.notifications.NotificationManager.notify",
    "تيميد_بيبي_وبلودير_نوتيفيكاتيونس_ويبهوك_نوتيفير": "timed_pypi_uploader.notifications.WebhookNotifier",
    "تيميد_بيبي_وبلودير_نوتيفيكاتيونس_ويبهوك_نوتيفير_ستور_ورل": "timed_pypi_uploader.notifications.WebhookNotifier.store_url",
    "تيميد_بيبي_وبلودير_نوتيفيكاتيونس_ويبهوك_نوتيفير_سيند": "timed_pypi_uploader.notifications.WebhookNotifier.send",
    "تيميد_بيبي_وبلودير_نوتيفيكاتيونس_يميل_نوتيفير": "timed_pypi_uploader.notifications.EmailNotifier",
    "تيميد_بيبي_وبلودير_نوتيفيكاتيونس_يميل_نوتيفير_ستور_سمتب_باسورد": "timed_pypi_uploader.notifications.EmailNotifier.store_smtp_password",
    "تيميد_بيبي_وبلودير_نوتيفيكاتيونس_يميل_نوتيفير_سيند": "timed_pypi_uploader.notifications.EmailNotifier.send",
    "تيميد_بيبي_وبلودير_هوكس_إنشاء_افتراضي_هوكس": "timed_pypi_uploader.hooks.create_default_hooks",
    "تيميد_بيبي_وبلودير_هوكس_هوك_إعداد": "timed_pypi_uploader.hooks.HookConfig",
    "تيميد_بيبي_وبلودير_هوكس_هوك_إعداد_إنشاء_رونير": "timed_pypi_uploader.hooks.HookConfig.create_runner",
    "تيميد_بيبي_وبلودير_هوكس_هوك_إعداد_فروم_قاموس": "timed_pypi_uploader.hooks.HookConfig.from_dict",
    "تيميد_بيبي_وبلودير_هوكس_هوك_خطأ": "timed_pypi_uploader.hooks.HookError",
    "تيميد_بيبي_وبلودير_هوكس_هوك_رونير": "timed_pypi_uploader.hooks.HookRunner",
    "تيميد_بيبي_وبلودير_هوكس_هوك_رونير_أضف_بلاك_تشيك": "timed_pypi_uploader.hooks.HookRunner.add_black_check",
    "تيميد_بيبي_وبلودير_هوكس_هوك_رونير_أضف_بيتيست": "timed_pypi_uploader.hooks.HookRunner.add_pytest",
    "تيميد_بيبي_وبلودير_هوكس_هوك_رونير_أضف_روف": "timed_pypi_uploader.hooks.HookRunner.add_ruff",
    "تيميد_بيبي_وبلودير_هوكس_هوك_رونير_أضف_ميبي": "timed_pypi_uploader.hooks.HookRunner.add_mypy",
    "تيميد_بيبي_وبلودير_هوكس_هوك_رونير_أضف_هوك": "timed_pypi_uploader.hooks.HookRunner.add_hook",
    "تيميد_بيبي_وبلودير_هوكس_هوك_رونير_امسح_هوكس": "timed_pypi_uploader.hooks.HookRunner.clear_hooks",
    "تيميد_بيبي_وبلودير_هوكس_هوك_رونير_شغّل_كل": "timed_pypi_uploader.hooks.HookRunner.run_all",
    "تيميد_بيبي_وبلودير_هوكس_هوك_نتيجة": "timed_pypi_uploader.hooks.HookResult",
    "تيميد_بيبي_وبلودير_وبلودير_تشيك_باكاج_يكسيستس": "timed_pypi_uploader.uploader.check_package_exists",
    "تيميد_بيبي_وبلودير_وبلودير_تشيك_توين_ينستاليد": "timed_pypi_uploader.uploader.check_twine_installed",
    "تيميد_بيبي_وبلودير_وبلودير_فيريفي_ديستريبوتيونس": "timed_pypi_uploader.uploader.verify_distributions",
    "تيميد_بيبي_وبلودير_وبلودير_كونيكتيفيتي_خطأ": "timed_pypi_uploader.uploader.ConnectivityError",
    "تيميد_بيبي_وبلودير_وبلودير_وبلود_باكاج": "timed_pypi_uploader.uploader.upload_package",
    "تيميد_بيبي_وبلودير_وبلودير_وبلود_خطأ": "timed_pypi_uploader.uploader.UploadError",
    "تيميد_بيبي_وبلودير_وتيلس_إعادة_محاولة": "timed_pypi_uploader.utils.retry",
    "تيميد_بيبي_وبلودير_وتيلس_بروسيس_قفل": "timed_pypi_uploader.utils.ProcessLock",
    "تيميد_بيبي_وبلودير_وتيلس_تشيك_بيبي_كونيكتيفيتي": "timed_pypi_uploader.utils.check_pypi_connectivity",
    "تيميد_بيبي_وبلودير_وتيلس_جلب_باكاج_فيرسيون": "timed_pypi_uploader.utils.get_package_version",
    "تيميد_بيبي_وبلودير_وتيلس_جلب_لوجير": "timed_pypi_uploader.utils.get_logger",
    "تيميد_بيبي_وبلودير_وتيلس_حالة_ماناجير": "timed_pypi_uploader.utils.StateManager",
    "تيميد_بيبي_وبلودير_وتيلس_حالة_ماناجير_احذف_ستشيدوليد_جوب": "timed_pypi_uploader.utils.StateManager.remove_scheduled_job",
    "تيميد_بيبي_وبلودير_وتيلس_حالة_ماناجير_جلب_آخر_شغّل": "timed_pypi_uploader.utils.StateManager.get_last_run",
    "تيميد_بيبي_وبلودير_وتيلس_حالة_ماناجير_جلب_ستشيدوليد_جوبس": "timed_pypi_uploader.utils.StateManager.get_scheduled_jobs",
    "تيميد_بيبي_وبلودير_وتيلس_حالة_ماناجير_جلب_شغّل_هيستوري": "timed_pypi_uploader.utils.StateManager.get_run_history",
    "تيميد_بيبي_وبلودير_وتيلس_حالة_ماناجير_ريكورد_شغّل": "timed_pypi_uploader.utils.StateManager.record_run",
    "تيميد_بيبي_وبلودير_وتيلس_حالة_ماناجير_ضبط_ستشيدوليد_جوب": "timed_pypi_uploader.utils.StateManager.set_scheduled_job",
    "تيميد_بيبي_وبلودير_وتيلس_ديتيكت_بويلد_باكيند": "timed_pypi_uploader.utils.detect_build_backend",
    "تيميد_بيبي_وبلودير_وتيلس_سيتوب_تسجيل": "timed_pypi_uploader.utils.setup_logging",
    "تيميد_بيبي_وبلودير_وتيلس_فاليدات_بيبروجيكت": "timed_pypi_uploader.utils.validate_pyproject",
    "تيميد_بيبي_وبلودير_وتيلس_قفل_خطأ": "timed_pypi_uploader.utils.LockError",
    "تيميد_بيبي_وبلودير_وتيلس_كلين_ديست": "timed_pypi_uploader.utils.clean_dist",
    "تيميد_بيبي_وبلودير_وتيلس_كومبوت_ملف_هاش": "timed_pypi_uploader.utils.compute_file_hash",
    "تيميد_بيبي_وبلودير_وتيلس_يملك_جيت_تشانجيس": "timed_pypi_uploader.utils.has_git_changes",
}

TIMED_PYPI_UPLOADER_CONSTS = {
    "تيميد_بيبي_وبلودير_إعداد_إعداد_فيلينام": "timed_pypi_uploader.config.CONFIG_FILENAME",
    "تيميد_بيبي_وبلودير_إعداد_كيرينج_افيلابل": "timed_pypi_uploader.config.KEYRING_AVAILABLE",
    "تيميد_بيبي_وبلودير_إعداد_كيرينج_سيرفيك_PYPI": "timed_pypi_uploader.config.KEYRING_SERVICE_PYPI",
    "تيميد_بيبي_وبلودير_إعداد_كيرينج_سيرفيك_TEST_PYPI": "timed_pypi_uploader.config.KEYRING_SERVICE_TEST_PYPI",
    "تيميد_بيبي_وبلودير_ستشيدولير_ابستشيدولير_افيلابل": "timed_pypi_uploader.scheduler.APSCHEDULER_AVAILABLE",
    "تيميد_بيبي_وبلودير_كلي_TYPER_افيلابل": "timed_pypi_uploader.cli.TYPER_AVAILABLE",
    "تيميد_بيبي_وبلودير_نوتيفيكاتيونس_كيرينج_افيلابل": "timed_pypi_uploader.notifications.KEYRING_AVAILABLE",
    "تيميد_بيبي_وبلودير_نوتيفيكاتيونس_كيرينج_سيرفيك_SMTP": "timed_pypi_uploader.notifications.KEYRING_SERVICE_SMTP",
    "تيميد_بيبي_وبلودير_نوتيفيكاتيونس_كيرينج_سيرفيك_ويبهوك": "timed_pypi_uploader.notifications.KEYRING_SERVICE_WEBHOOK",
    "تيميد_بيبي_وبلودير_وبلودير_PYPI_URL": "timed_pypi_uploader.uploader.PYPI_URL",
    "تيميد_بيبي_وبلودير_وبلودير_TEST_PYPI_URL": "timed_pypi_uploader.uploader.TEST_PYPI_URL",
}

IMPORT_MODULES = ['timed_pypi_uploader', 'timed_pypi_uploader.builder', 'timed_pypi_uploader.cli', 'timed_pypi_uploader.config', 'timed_pypi_uploader.hooks', 'timed_pypi_uploader.notifications', 'timed_pypi_uploader.scheduler', 'timed_pypi_uploader.uploader', 'timed_pypi_uploader.utils']
IMPORT_CHECK = r"(?<![\w.])(?:timed_pypi_uploader)\."
IMPORT_STATEMENT = "import " + ", ".join(IMPORT_MODULES)

TIMED_PYPI_UPLOADER_HELP = [
    "# timed_pypi_uploader - مكتبة timed_pypi_uploader للغة APL",
]

_TIMED_PYPI_UPLOADER_TOKEN = re.compile(
    r"(?P<dot>\.)?"
    r"(?P<word>(?!\d)[\w\u064B-\u065F\u0670]+)"
    r"(?P<open>\s*\()?"
)

USER_NAMES = set()


def _timed_pypi_uploader_replace(match):
    dot = match.group("dot")
    word = match.group("word")
    open_paren = match.group("open")
    if word in USER_NAMES:
        return match.group(0)
    if dot:
        return match.group(0)
    if word in TIMED_PYPI_UPLOADER_CONSTS:
        return TIMED_PYPI_UPLOADER_CONSTS[word]
    if word in TIMED_PYPI_UPLOADER_FUNCS:
        return TIMED_PYPI_UPLOADER_FUNCS[word] + (open_paren or "")
    return match.group(0)


def TIMED_PYPI_UPLOADER_SUBSTITUTE(text):
    """يترجم كلمات المكتبة في نص واحد ويُرجع المترجم."""
    if not text:
        return text
    return _TIMED_PYPI_UPLOADER_TOKEN.sub(_timed_pypi_uploader_replace, text)
