# مكتبة timed_pypi_uploader للغة APL

مكتبة timed_pypi_uploader للغة APL. كلمات عربية للغة APL تلف حزمة Python الحقيقية `timed_pypi_uploader`.

## التثبيت

```
عمار مكتبة تحميل timed_pypi_uploader
```

أو من داخل مشروعك:

```apl
استورد timed_pypi_uploader
```

## الاستخدام

المكتبة بتلف حزمة Python اسمها `timed_pypi_uploader`، فلازم تكون متسطبة:

```
pip install timed-pypi-uploader
```

## الكلمات اللي بتضيفها

**75 عنصراً عربياً** (الدوال: 64، الثوابت: 11).

| الكلمة | تقابل في Python | النوع |
|---|---|---|
| `تيميد_بيبي_وبلودير_إعداد_إعداد` | `timed_pypi_uploader.config.Config` | دالة |
| `تيميد_بيبي_وبلودير_إعداد_إعداد_حمّل` | `timed_pypi_uploader.config.Config.load` | دالة |
| `تيميد_بيبي_وبلودير_إعداد_إعداد_ساف` | `timed_pypi_uploader.config.Config.save` | دالة |
| `تيميد_بيبي_وبلودير_إعداد_احذف_توكين` | `timed_pypi_uploader.config.delete_token` | دالة |
| `تيميد_بيبي_وبلودير_إعداد_جلب_توكين` | `timed_pypi_uploader.config.get_token` | دالة |
| `تيميد_بيبي_وبلودير_إعداد_ستشيدول_إعداد` | `timed_pypi_uploader.config.ScheduleConfig` | دالة |
| `تيميد_بيبي_وبلودير_إعداد_ستور_توكين` | `timed_pypi_uploader.config.store_token` | دالة |
| `تيميد_بيبي_وبلودير_بويلدير_بويلد_باكاج` | `timed_pypi_uploader.builder.build_package` | دالة |
| `تيميد_بيبي_وبلودير_بويلدير_بويلد_خطأ` | `timed_pypi_uploader.builder.BuildError` | دالة |
| `تيميد_بيبي_وبلودير_ستشيدولير_ستشيدول_ريليس` | `timed_pypi_uploader.scheduler.schedule_release` | دالة |
| `تيميد_بيبي_وبلودير_ستشيدولير_ستشيدولير_خطأ` | `timed_pypi_uploader.scheduler.SchedulerError` | دالة |
| `تيميد_بيبي_وبلودير_ستشيدولير_شغّل_ريليس` | `timed_pypi_uploader.scheduler.run_release` | دالة |
| `تيميد_بيبي_وبلودير_كلي_إنشاء_اب` | `timed_pypi_uploader.cli.create_app` | دالة |
| `تيميد_بيبي_وبلودير_نوتيفيكاتيونس_ريليس_يفينت` | `timed_pypi_uploader.notifications.ReleaseEvent` | دالة |
| `تيميد_بيبي_وبلودير_نوتيفيكاتيونس_ريليس_يفينت_إلى_قاموس` | `timed_pypi_uploader.notifications.ReleaseEvent.to_dict` | دالة |
| `تيميد_بيبي_وبلودير_نوتيفيكاتيونس_نوتيفيكاتيون_ماناجير` | `timed_pypi_uploader.notifications.NotificationManager` | دالة |
| `تيميد_بيبي_وبلودير_نوتيفيكاتيونس_نوتيفيكاتيون_ماناجير_أضف_ويبهوك` | `timed_pypi_uploader.notifications.NotificationManager.add_webhook` | دالة |
| `تيميد_بيبي_وبلودير_نوتيفيكاتيونس_نوتيفيكاتيون_ماناجير_أضف_يميل` | `timed_pypi_uploader.notifications.NotificationManager.add_email` | دالة |
| `تيميد_بيبي_وبلودير_نوتيفيكاتيونس_نوتيفيكاتيون_ماناجير_نوتيفي` | `timed_pypi_uploader.notifications.NotificationManager.notify` | دالة |
| `تيميد_بيبي_وبلودير_نوتيفيكاتيونس_ويبهوك_نوتيفير` | `timed_pypi_uploader.notifications.WebhookNotifier` | دالة |
| `تيميد_بيبي_وبلودير_نوتيفيكاتيونس_ويبهوك_نوتيفير_ستور_ورل` | `timed_pypi_uploader.notifications.WebhookNotifier.store_url` | دالة |
| `تيميد_بيبي_وبلودير_نوتيفيكاتيونس_ويبهوك_نوتيفير_سيند` | `timed_pypi_uploader.notifications.WebhookNotifier.send` | دالة |
| `تيميد_بيبي_وبلودير_نوتيفيكاتيونس_يميل_نوتيفير` | `timed_pypi_uploader.notifications.EmailNotifier` | دالة |
| `تيميد_بيبي_وبلودير_نوتيفيكاتيونس_يميل_نوتيفير_ستور_سمتب_باسورد` | `timed_pypi_uploader.notifications.EmailNotifier.store_smtp_password` | دالة |
| `تيميد_بيبي_وبلودير_نوتيفيكاتيونس_يميل_نوتيفير_سيند` | `timed_pypi_uploader.notifications.EmailNotifier.send` | دالة |
| `تيميد_بيبي_وبلودير_هوكس_إنشاء_افتراضي_هوكس` | `timed_pypi_uploader.hooks.create_default_hooks` | دالة |
| `تيميد_بيبي_وبلودير_هوكس_هوك_إعداد` | `timed_pypi_uploader.hooks.HookConfig` | دالة |
| `تيميد_بيبي_وبلودير_هوكس_هوك_إعداد_إنشاء_رونير` | `timed_pypi_uploader.hooks.HookConfig.create_runner` | دالة |
| `تيميد_بيبي_وبلودير_هوكس_هوك_إعداد_فروم_قاموس` | `timed_pypi_uploader.hooks.HookConfig.from_dict` | دالة |
| `تيميد_بيبي_وبلودير_هوكس_هوك_خطأ` | `timed_pypi_uploader.hooks.HookError` | دالة |
| `تيميد_بيبي_وبلودير_هوكس_هوك_رونير` | `timed_pypi_uploader.hooks.HookRunner` | دالة |
| `تيميد_بيبي_وبلودير_هوكس_هوك_رونير_أضف_بلاك_تشيك` | `timed_pypi_uploader.hooks.HookRunner.add_black_check` | دالة |
| `تيميد_بيبي_وبلودير_هوكس_هوك_رونير_أضف_بيتيست` | `timed_pypi_uploader.hooks.HookRunner.add_pytest` | دالة |
| `تيميد_بيبي_وبلودير_هوكس_هوك_رونير_أضف_روف` | `timed_pypi_uploader.hooks.HookRunner.add_ruff` | دالة |
| `تيميد_بيبي_وبلودير_هوكس_هوك_رونير_أضف_ميبي` | `timed_pypi_uploader.hooks.HookRunner.add_mypy` | دالة |
| `تيميد_بيبي_وبلودير_هوكس_هوك_رونير_أضف_هوك` | `timed_pypi_uploader.hooks.HookRunner.add_hook` | دالة |
| `تيميد_بيبي_وبلودير_هوكس_هوك_رونير_امسح_هوكس` | `timed_pypi_uploader.hooks.HookRunner.clear_hooks` | دالة |
| `تيميد_بيبي_وبلودير_هوكس_هوك_رونير_شغّل_كل` | `timed_pypi_uploader.hooks.HookRunner.run_all` | دالة |
| `تيميد_بيبي_وبلودير_هوكس_هوك_نتيجة` | `timed_pypi_uploader.hooks.HookResult` | دالة |
| `تيميد_بيبي_وبلودير_وبلودير_تشيك_باكاج_يكسيستس` | `timed_pypi_uploader.uploader.check_package_exists` | دالة |
| `تيميد_بيبي_وبلودير_وبلودير_تشيك_توين_ينستاليد` | `timed_pypi_uploader.uploader.check_twine_installed` | دالة |
| `تيميد_بيبي_وبلودير_وبلودير_فيريفي_ديستريبوتيونس` | `timed_pypi_uploader.uploader.verify_distributions` | دالة |
| `تيميد_بيبي_وبلودير_وبلودير_كونيكتيفيتي_خطأ` | `timed_pypi_uploader.uploader.ConnectivityError` | دالة |
| `تيميد_بيبي_وبلودير_وبلودير_وبلود_باكاج` | `timed_pypi_uploader.uploader.upload_package` | دالة |
| `تيميد_بيبي_وبلودير_وبلودير_وبلود_خطأ` | `timed_pypi_uploader.uploader.UploadError` | دالة |
| `تيميد_بيبي_وبلودير_وتيلس_إعادة_محاولة` | `timed_pypi_uploader.utils.retry` | دالة |
| `تيميد_بيبي_وبلودير_وتيلس_بروسيس_قفل` | `timed_pypi_uploader.utils.ProcessLock` | دالة |
| `تيميد_بيبي_وبلودير_وتيلس_تشيك_بيبي_كونيكتيفيتي` | `timed_pypi_uploader.utils.check_pypi_connectivity` | دالة |
| `تيميد_بيبي_وبلودير_وتيلس_جلب_باكاج_فيرسيون` | `timed_pypi_uploader.utils.get_package_version` | دالة |
| `تيميد_بيبي_وبلودير_وتيلس_جلب_لوجير` | `timed_pypi_uploader.utils.get_logger` | دالة |
| `تيميد_بيبي_وبلودير_وتيلس_حالة_ماناجير` | `timed_pypi_uploader.utils.StateManager` | دالة |
| `تيميد_بيبي_وبلودير_وتيلس_حالة_ماناجير_احذف_ستشيدوليد_جوب` | `timed_pypi_uploader.utils.StateManager.remove_scheduled_job` | دالة |
| `تيميد_بيبي_وبلودير_وتيلس_حالة_ماناجير_جلب_آخر_شغّل` | `timed_pypi_uploader.utils.StateManager.get_last_run` | دالة |
| `تيميد_بيبي_وبلودير_وتيلس_حالة_ماناجير_جلب_ستشيدوليد_جوبس` | `timed_pypi_uploader.utils.StateManager.get_scheduled_jobs` | دالة |
| `تيميد_بيبي_وبلودير_وتيلس_حالة_ماناجير_جلب_شغّل_هيستوري` | `timed_pypi_uploader.utils.StateManager.get_run_history` | دالة |
| `تيميد_بيبي_وبلودير_وتيلس_حالة_ماناجير_ريكورد_شغّل` | `timed_pypi_uploader.utils.StateManager.record_run` | دالة |
| `تيميد_بيبي_وبلودير_وتيلس_حالة_ماناجير_ضبط_ستشيدوليد_جوب` | `timed_pypi_uploader.utils.StateManager.set_scheduled_job` | دالة |
| `تيميد_بيبي_وبلودير_وتيلس_ديتيكت_بويلد_باكيند` | `timed_pypi_uploader.utils.detect_build_backend` | دالة |
| `تيميد_بيبي_وبلودير_وتيلس_سيتوب_تسجيل` | `timed_pypi_uploader.utils.setup_logging` | دالة |
| `تيميد_بيبي_وبلودير_وتيلس_فاليدات_بيبروجيكت` | `timed_pypi_uploader.utils.validate_pyproject` | دالة |
| `تيميد_بيبي_وبلودير_وتيلس_قفل_خطأ` | `timed_pypi_uploader.utils.LockError` | دالة |
| `تيميد_بيبي_وبلودير_وتيلس_كلين_ديست` | `timed_pypi_uploader.utils.clean_dist` | دالة |
| `تيميد_بيبي_وبلودير_وتيلس_كومبوت_ملف_هاش` | `timed_pypi_uploader.utils.compute_file_hash` | دالة |
| `تيميد_بيبي_وبلودير_وتيلس_يملك_جيت_تشانجيس` | `timed_pypi_uploader.utils.has_git_changes` | دالة |
| `تيميد_بيبي_وبلودير_إعداد_إعداد_فيلينام` | `timed_pypi_uploader.config.CONFIG_FILENAME` | ثابت |
| `تيميد_بيبي_وبلودير_إعداد_كيرينج_افيلابل` | `timed_pypi_uploader.config.KEYRING_AVAILABLE` | ثابت |
| `تيميد_بيبي_وبلودير_إعداد_كيرينج_سيرفيك_PYPI` | `timed_pypi_uploader.config.KEYRING_SERVICE_PYPI` | ثابت |
| `تيميد_بيبي_وبلودير_إعداد_كيرينج_سيرفيك_TEST_PYPI` | `timed_pypi_uploader.config.KEYRING_SERVICE_TEST_PYPI` | ثابت |
| `تيميد_بيبي_وبلودير_ستشيدولير_ابستشيدولير_افيلابل` | `timed_pypi_uploader.scheduler.APSCHEDULER_AVAILABLE` | ثابت |
| `تيميد_بيبي_وبلودير_كلي_TYPER_افيلابل` | `timed_pypi_uploader.cli.TYPER_AVAILABLE` | ثابت |
| `تيميد_بيبي_وبلودير_نوتيفيكاتيونس_كيرينج_افيلابل` | `timed_pypi_uploader.notifications.KEYRING_AVAILABLE` | ثابت |
| `تيميد_بيبي_وبلودير_نوتيفيكاتيونس_كيرينج_سيرفيك_SMTP` | `timed_pypi_uploader.notifications.KEYRING_SERVICE_SMTP` | ثابت |
| `تيميد_بيبي_وبلودير_نوتيفيكاتيونس_كيرينج_سيرفيك_ويبهوك` | `timed_pypi_uploader.notifications.KEYRING_SERVICE_WEBHOOK` | ثابت |
| `تيميد_بيبي_وبلودير_وبلودير_PYPI_URL` | `timed_pypi_uploader.uploader.PYPI_URL` | ثابت |
| `تيميد_بيبي_وبلودير_وبلودير_TEST_PYPI_URL` | `timed_pypi_uploader.uploader.TEST_PYPI_URL` | ثابت |
