"""مولّد تلقائياً — مكتبة kopf لـ APL.

مكتبة kopf للغة APL.

كل الأسماء وُلّدت آلياً من معرّفات الحزمة الحقيقية kopf، وتُرجم كل اسم إلى مسار
Python كامل. كل عنصر يشير إلى كائن Python حقيقي في الحزمة.
"""

import re

KOPF_FUNCS = {
    "كوبف_عند_إنشاء": "kopf.on.create",
    "كوبف_عند_احذف": "kopf.on.delete",
    "كوبف_عند_بروب": "kopf.on.probe",
    "كوبف_عند_تيمير": "kopf.on.timer",
    "كوبف_عند_حدّث": "kopf.on.update",
    "كوبف_عند_دايمون": "kopf.on.daemon",
    "كوبف_عند_ريجيستير": "kopf.on.register",
    "كوبف_عند_ريسوم": "kopf.on.resume",
    "كوبف_عند_ستارتوب": "kopf.on.startup",
    "كوبف_عند_سوبهاندلير": "kopf.on.subhandler",
    "كوبف_عند_فاليدات": "kopf.on.validate",
    "كوبف_عند_فهرس": "kopf.on.index",
    "كوبف_عند_فيلد": "kopf.on.field",
    "كوبف_عند_كلينوب": "kopf.on.cleanup",
    "كوبف_عند_لوجين": "kopf.on.login",
    "كوبف_عند_موتات": "kopf.on.mutate",
    "كوبف_عند_يفينت": "kopf.on.event",
    "كوبف_كلي_CLI_كونترولس": "kopf.cli.CLIControls",
    "كوبف_كلي_تسجيل_خيارات": "kopf.cli.logging_options",
}

KOPF_CONSTS = {
}

IMPORT_MODULES = ['kopf', 'kopf.cli', 'kopf.on']
IMPORT_CHECK = r"(?<![\w.])(?:kopf)\."
IMPORT_STATEMENT = "import " + ", ".join(IMPORT_MODULES)

KOPF_HELP = [
    "# kopf - مكتبة kopf للغة APL",
]

_KOPF_TOKEN = re.compile(
    r"(?P<dot>\.)?"
    r"(?P<word>(?!\d)[\w\u064B-\u065F\u0670]+)"
    r"(?P<open>\s*\()?"
)

USER_NAMES = set()


def _kopf_replace(match):
    dot = match.group("dot")
    word = match.group("word")
    open_paren = match.group("open")
    if word in USER_NAMES:
        return match.group(0)
    if dot:
        return match.group(0)
    if word in KOPF_CONSTS:
        return KOPF_CONSTS[word]
    if word in KOPF_FUNCS:
        return KOPF_FUNCS[word] + (open_paren or "")
    return match.group(0)


def KOPF_SUBSTITUTE(text):
    """يترجم كلمات المكتبة في نص واحد ويُرجع المترجم."""
    if not text:
        return text
    return _KOPF_TOKEN.sub(_kopf_replace, text)
