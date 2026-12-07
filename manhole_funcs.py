"""مولّد تلقائياً — مكتبة manhole لـ APL.

مكتبة manhole للغة APL.

كل الأسماء وُلّدت آلياً من معرّفات الحزمة الحقيقية manhole، وتُرجم كل اسم إلى مسار
Python كامل. كل عنصر يشير إلى كائن Python حقيقي في الحزمة.
"""

import re

MANHOLE_FUNCS = {
    "مانهول_الريدي_ينستاليد": "manhole.AlreadyInstalled",
    "مانهول_بثريد_سيتنام_نب": "manhole.pthread_setname_np",
    "مانهول_تشيك_كريدينتيالس": "manhole.check_credentials",
    "مانهول_جلب_بيركريد": "manhole.get_peercred",
    "مانهول_سوسبيسياوس_كلينت": "manhole.SuspiciousClient",
    "مانهول_فرّغ_ستاكتراسيس": "manhole.dump_stacktraces",
    "مانهول_فورك_وريجينال_سوكيت": "manhole.force_original_socket",
    "مانهول_كلي_بارس_بيد": "manhole.cli.parse_pid",
    "مانهول_كلي_بارس_سيجنال": "manhole.cli.parse_signal",
    "مانهول_كلي_كونيكتيون_هاندلير": "manhole.cli.ConnectionHandler",
    "مانهول_كلي_كونيكتيون_هاندلير_شغّل": "manhole.cli.ConnectionHandler.run",
    "مانهول_كلي_مين": "manhole.cli.main",
    "مانهول_كونفيجوراتيون_كونفليكت": "manhole.ConfigurationConflict",
    "مانهول_لوجير": "manhole.Logger",
    "مانهول_لوجير_ريليس": "manhole.Logger.release",
    "مانهول_لوجير_كونفيجور": "manhole.Logger.configure",
    "مانهول_لوجير_وقت": "manhole.Logger.time",
    "مانهول_مانهول": "manhole.Manhole",
    "مانهول_مانهول_احذف_مانهول_ودس": "manhole.Manhole.remove_manhole_uds",
    "مانهول_مانهول_باتش_وس_فورك_فونكتيونس": "manhole.Manhole.patch_os_fork_functions",
    "مانهول_مانهول_باتشيد_فورك": "manhole.Manhole.patched_fork",
    "مانهول_مانهول_باتشيد_فوركبتي": "manhole.Manhole.patched_forkpty",
    "مانهول_مانهول_ثريد": "manhole.ManholeThread",
    "مانهول_مانهول_ثريد_إيقاف": "manhole.ManholeThread.stop",
    "مانهول_مانهول_ثريد_بدء": "manhole.ManholeThread.start",
    "مانهول_مانهول_ثريد_شغّل": "manhole.ManholeThread.run",
    "مانهول_مانهول_ثريد_كلون": "manhole.ManholeThread.clone",
    "مانهول_مانهول_جلب_سوكيت": "manhole.Manhole.get_socket",
    "مانهول_مانهول_ريستور_وس_فورك_فونكتيونس": "manhole.Manhole.restore_os_fork_functions",
    "مانهول_مانهول_ريليس": "manhole.Manhole.release",
    "مانهول_مانهول_رينستال": "manhole.Manhole.reinstall",
    "مانهول_مانهول_فعّل_عند_سيجنال": "manhole.Manhole.activate_on_signal",
    "مانهول_مانهول_كونسول": "manhole.ManholeConsole",
    "مانهول_مانهول_كونسول_اكتب": "manhole.ManholeConsole.write",
    "مانهول_مانهول_كونفيجور": "manhole.Manhole.configure",
    "مانهول_مانهول_كونيكتيون_ثريد": "manhole.ManholeConnectionThread",
    "مانهول_مانهول_كونيكتيون_ثريد_شغّل": "manhole.ManholeConnectionThread.run",
    "مانهول_مانهول_هاندل_ونيشوت": "manhole.Manhole.handle_oneshot",
    "مانهول_نوت_ينستاليد": "manhole.NotInstalled",
    "مانهول_هاندل_ريبل": "manhole.handle_repl",
    "مانهول_هاندل_كونيكتيون_ريبل": "manhole.handle_connection_repl",
    "مانهول_هاندل_كونيكتيون_يكسيك": "manhole.handle_connection_exec",
    "مانهول_ينستال": "manhole.install",
}

MANHOLE_CONSTS = {
}

IMPORT_MODULES = ['manhole', 'manhole.cli']
IMPORT_CHECK = r"(?<![\w.])(?:manhole)\."
IMPORT_STATEMENT = "import " + ", ".join(IMPORT_MODULES)

MANHOLE_HELP = [
    "# manhole - مكتبة manhole للغة APL",
]

_MANHOLE_TOKEN = re.compile(
    r"(?P<dot>\.)?"
    r"(?P<word>(?!\d)[\w\u064B-\u065F\u0670]+)"
    r"(?P<open>\s*\()?"
)

USER_NAMES = set()


def _manhole_replace(match):
    dot = match.group("dot")
    word = match.group("word")
    open_paren = match.group("open")
    if word in USER_NAMES:
        return match.group(0)
    if dot:
        return match.group(0)
    if word in MANHOLE_CONSTS:
        return MANHOLE_CONSTS[word]
    if word in MANHOLE_FUNCS:
        return MANHOLE_FUNCS[word] + (open_paren or "")
    return match.group(0)


def MANHOLE_SUBSTITUTE(text):
    """يترجم كلمات المكتبة في نص واحد ويُرجع المترجم."""
    if not text:
        return text
    return _MANHOLE_TOKEN.sub(_manhole_replace, text)
