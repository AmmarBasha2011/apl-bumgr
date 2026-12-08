# مكتبة bumgr للغة APL

مكتبة bumgr للغة APL. كلمات عربية للغة APL تلف حزمة Python الحقيقية `bumgr`.

## التثبيت

```
عمار مكتبة تحميل bumgr
```

أو من داخل مشروعك:

```apl
استورد bumgr
```

## الاستخدام

المكتبة بتلف حزمة Python اسمها `bumgr`، فلازم تكون متسطبة:

```
pip install bumgr
```

## الكلمات اللي بتضيفها

**35 عنصراً عربياً** (الدوال: 30، الثوابت: 5).

| الكلمة | تقابل في Python | النوع |
|---|---|---|
| `بومجر_إعداد_إعداد_خطأ` | `bumgr.config.ConfigError` | دالة |
| `بومجر_إعداد_جلب_إعداد` | `bumgr.config.get_config` | دالة |
| `بومجر_إعداد_كونفيجورابل` | `bumgr.config.Configurable` | دالة |
| `بومجر_إعداد_كونفيجورابل_تشيك_إعداد` | `bumgr.config.Configurable.check_config` | دالة |
| `بومجر_باكوب_باكوب` | `bumgr.backup.Backup` | دالة |
| `بومجر_باكوب_باكوب_باكوب` | `bumgr.backup.Backup.backup` | دالة |
| `بومجر_باكوب_باكوب_تشيك_إعداد` | `bumgr.backup.Backup.check_config` | دالة |
| `بومجر_باكوب_باكوب_شغّل_كوماند` | `bumgr.backup.Backup.run_command` | دالة |
| `بومجر_باكوب_باكوب_فورجيت` | `bumgr.backup.Backup.forget` | دالة |
| `بومجر_باكوب_باكوب_كلي_ينف` | `bumgr.backup.Backup.cli_env` | دالة |
| `بومجر_باكوب_باكوب_ماونت` | `bumgr.backup.Backup.mount` | دالة |
| `بومجر_باكوب_باكوب_ينيت` | `bumgr.backup.Backup.init` | دالة |
| `بومجر_كونتريب_بلوجين_سكيب_خطأ` | `bumgr.contrib.PluginSkipError` | دالة |
| `بومجر_كونتريب_بلوجين_لودير` | `bumgr.contrib.plugin_loader` | دالة |
| `بومجر_كونتريب_بومجر_بلوجين` | `bumgr.contrib.BumgrPlugin` | دالة |
| `بومجر_كونتريب_بوير_بوير` | `bumgr.contrib.power.Power` | دالة |
| `بومجر_كونتريب_بوير_بوير_تشيك_إعداد` | `bumgr.contrib.power.Power.check_config` | دالة |
| `بومجر_كونتريب_بوير_بوير_جلب_تشارجير_كونيكتيد` | `bumgr.contrib.power.Power.get_charger_connected` | دالة |
| `بومجر_كونتريب_تيلسكال_تيلسكال` | `bumgr.contrib.tailscale.Tailscale` | دالة |
| `بومجر_كونتريب_تيلسكال_تيلسكال_تشيك_إعداد` | `bumgr.contrib.tailscale.Tailscale.check_config` | دالة |
| `بومجر_كونتريب_تيلسكال_تيلسكال_جلب_تيلسكال_ستاتوس` | `bumgr.contrib.tailscale.Tailscale.get_tailscale_status` | دالة |
| `بومجر_كونتريب_تيلسكال_تيلسكال_جلب_كونيكتيون_ستاتوس` | `bumgr.contrib.tailscale.Tailscale.get_connection_status` | دالة |
| `بومجر_كونتريب_تيلسكال_تيلسكال_جلب_يكسيت_نود_ستاتوس` | `bumgr.contrib.tailscale.Tailscale.get_exit_node_status` | دالة |
| `بومجر_كونتريب_تيلسكال_تيلسكال_دون` | `bumgr.contrib.tailscale.Tailscale.down` | دالة |
| `بومجر_كونتريب_تيلسكال_تيلسكال_ضبط_كونيكتيد` | `bumgr.contrib.tailscale.Tailscale.set_connected` | دالة |
| `بومجر_كونتريب_تيلسكال_تيلسكال_ضبط_يكسيت_نود` | `bumgr.contrib.tailscale.Tailscale.set_exit_node` | دالة |
| `بومجر_كونتريب_تيلسكال_تيلسكال_وب` | `bumgr.contrib.tailscale.Tailscale.up` | دالة |
| `بومجر_كونتريب_سكيبابل_يكسيت_ستاك` | `bumgr.contrib.SkippableExitStack` | دالة |
| `بومجر_كونتريب_سكيبابل_يكسيت_ستاك_ينتير_بلوجين_كونتيكست` | `bumgr.contrib.SkippableExitStack.enter_plugin_context` | دالة |
| `بومجر_يكسيكوتابل_يكسيكوتابل` | `bumgr.executable.Executable` | دالة |
| `بومجر_باكوب_باكوب_ريستيك_بروجريس_FPS` | `bumgr.backup.Backup.RESTIC_PROGRESS_FPS` | ثابت |
| `بومجر_باكوب_باكوب_يكسيكوتابل` | `bumgr.backup.Backup.EXECUTABLE` | ثابت |
| `بومجر_كونتريب_بوير_بوير_يكسيكوتابل_داروين` | `bumgr.contrib.power.Power.EXECUTABLE_DARWIN` | ثابت |
| `بومجر_كونتريب_تيلسكال_تيلسكال_يكسيكوتابل_LINUX` | `bumgr.contrib.tailscale.Tailscale.EXECUTABLE_LINUX` | ثابت |
| `بومجر_كونتريب_تيلسكال_تيلسكال_يكسيكوتابل_داروين` | `bumgr.contrib.tailscale.Tailscale.EXECUTABLE_DARWIN` | ثابت |
