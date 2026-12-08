"""مولّد تلقائياً — مكتبة bumgr لـ APL.

مكتبة bumgr للغة APL.

كل الأسماء وُلّدت آلياً من معرّفات الحزمة الحقيقية bumgr، وتُرجم كل اسم إلى مسار
Python كامل. كل عنصر يشير إلى كائن Python حقيقي في الحزمة.
"""

import re

BUMGR_FUNCS = {
    "بومجر_إعداد_إعداد_خطأ": "bumgr.config.ConfigError",
    "بومجر_إعداد_جلب_إعداد": "bumgr.config.get_config",
    "بومجر_إعداد_كونفيجورابل": "bumgr.config.Configurable",
    "بومجر_إعداد_كونفيجورابل_تشيك_إعداد": "bumgr.config.Configurable.check_config",
    "بومجر_باكوب_باكوب": "bumgr.backup.Backup",
    "بومجر_باكوب_باكوب_باكوب": "bumgr.backup.Backup.backup",
    "بومجر_باكوب_باكوب_تشيك_إعداد": "bumgr.backup.Backup.check_config",
    "بومجر_باكوب_باكوب_شغّل_كوماند": "bumgr.backup.Backup.run_command",
    "بومجر_باكوب_باكوب_فورجيت": "bumgr.backup.Backup.forget",
    "بومجر_باكوب_باكوب_كلي_ينف": "bumgr.backup.Backup.cli_env",
    "بومجر_باكوب_باكوب_ماونت": "bumgr.backup.Backup.mount",
    "بومجر_باكوب_باكوب_ينيت": "bumgr.backup.Backup.init",
    "بومجر_كونتريب_بلوجين_سكيب_خطأ": "bumgr.contrib.PluginSkipError",
    "بومجر_كونتريب_بلوجين_لودير": "bumgr.contrib.plugin_loader",
    "بومجر_كونتريب_بومجر_بلوجين": "bumgr.contrib.BumgrPlugin",
    "بومجر_كونتريب_بوير_بوير": "bumgr.contrib.power.Power",
    "بومجر_كونتريب_بوير_بوير_تشيك_إعداد": "bumgr.contrib.power.Power.check_config",
    "بومجر_كونتريب_بوير_بوير_جلب_تشارجير_كونيكتيد": "bumgr.contrib.power.Power.get_charger_connected",
    "بومجر_كونتريب_تيلسكال_تيلسكال": "bumgr.contrib.tailscale.Tailscale",
    "بومجر_كونتريب_تيلسكال_تيلسكال_تشيك_إعداد": "bumgr.contrib.tailscale.Tailscale.check_config",
    "بومجر_كونتريب_تيلسكال_تيلسكال_جلب_تيلسكال_ستاتوس": "bumgr.contrib.tailscale.Tailscale.get_tailscale_status",
    "بومجر_كونتريب_تيلسكال_تيلسكال_جلب_كونيكتيون_ستاتوس": "bumgr.contrib.tailscale.Tailscale.get_connection_status",
    "بومجر_كونتريب_تيلسكال_تيلسكال_جلب_يكسيت_نود_ستاتوس": "bumgr.contrib.tailscale.Tailscale.get_exit_node_status",
    "بومجر_كونتريب_تيلسكال_تيلسكال_دون": "bumgr.contrib.tailscale.Tailscale.down",
    "بومجر_كونتريب_تيلسكال_تيلسكال_ضبط_كونيكتيد": "bumgr.contrib.tailscale.Tailscale.set_connected",
    "بومجر_كونتريب_تيلسكال_تيلسكال_ضبط_يكسيت_نود": "bumgr.contrib.tailscale.Tailscale.set_exit_node",
    "بومجر_كونتريب_تيلسكال_تيلسكال_وب": "bumgr.contrib.tailscale.Tailscale.up",
    "بومجر_كونتريب_سكيبابل_يكسيت_ستاك": "bumgr.contrib.SkippableExitStack",
    "بومجر_كونتريب_سكيبابل_يكسيت_ستاك_ينتير_بلوجين_كونتيكست": "bumgr.contrib.SkippableExitStack.enter_plugin_context",
    "بومجر_يكسيكوتابل_يكسيكوتابل": "bumgr.executable.Executable",
}

BUMGR_CONSTS = {
    "بومجر_باكوب_باكوب_ريستيك_بروجريس_FPS": "bumgr.backup.Backup.RESTIC_PROGRESS_FPS",
    "بومجر_باكوب_باكوب_يكسيكوتابل": "bumgr.backup.Backup.EXECUTABLE",
    "بومجر_كونتريب_بوير_بوير_يكسيكوتابل_داروين": "bumgr.contrib.power.Power.EXECUTABLE_DARWIN",
    "بومجر_كونتريب_تيلسكال_تيلسكال_يكسيكوتابل_LINUX": "bumgr.contrib.tailscale.Tailscale.EXECUTABLE_LINUX",
    "بومجر_كونتريب_تيلسكال_تيلسكال_يكسيكوتابل_داروين": "bumgr.contrib.tailscale.Tailscale.EXECUTABLE_DARWIN",
}

IMPORT_MODULES = ['bumgr', 'bumgr.backup', 'bumgr.cli', 'bumgr.config', 'bumgr.contrib', 'bumgr.contrib.power', 'bumgr.contrib.tailscale', 'bumgr.executable']
IMPORT_CHECK = r"(?<![\w.])(?:bumgr)\."
IMPORT_STATEMENT = "import " + ", ".join(IMPORT_MODULES)

BUMGR_HELP = [
    "# bumgr - مكتبة bumgr للغة APL",
]

_BUMGR_TOKEN = re.compile(
    r"(?P<dot>\.)?"
    r"(?P<word>(?!\d)[\w\u064B-\u065F\u0670]+)"
    r"(?P<open>\s*\()?"
)

USER_NAMES = set()


def _bumgr_replace(match):
    dot = match.group("dot")
    word = match.group("word")
    open_paren = match.group("open")
    if word in USER_NAMES:
        return match.group(0)
    if dot:
        return match.group(0)
    if word in BUMGR_CONSTS:
        return BUMGR_CONSTS[word]
    if word in BUMGR_FUNCS:
        return BUMGR_FUNCS[word] + (open_paren or "")
    return match.group(0)


def BUMGR_SUBSTITUTE(text):
    """يترجم كلمات المكتبة في نص واحد ويُرجع المترجم."""
    if not text:
        return text
    return _BUMGR_TOKEN.sub(_bumgr_replace, text)
