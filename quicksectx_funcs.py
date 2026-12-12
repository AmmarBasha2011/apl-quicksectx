"""مولّد تلقائياً — مكتبة quicksectx لـ APL.

مكتبة quicksectx للغة APL.

كل الأسماء وُلّدت آلياً من معرّفات الحزمة الحقيقية quicksect، وتُرجم كل اسم إلى مسار
Python كامل. كل عنصر يشير إلى كائن Python حقيقي في الحزمة.
"""

import re

QUICKSECTX_FUNCS = {
    "كويكسيكت_كويكسيكت_ينتيرفال": "quicksect.quicksect.Interval",
    "كويكسيكت_كويكسيكت_ينتيرفال_تري": "quicksect.quicksect.IntervalTree",
    "كويكسيكت_كويكسيكت_ينتيرفال_تري_أدرج": "quicksect.quicksect.IntervalTree.insert",
    "كويكسيكت_كويكسيكت_ينتيرفال_تري_أضف": "quicksect.quicksect.IntervalTree.add",
    "كويكسيكت_كويكسيكت_ينتيرفال_تري_بريتي_برينت": "quicksect.quicksect.IntervalTree.pretty_print",
    "كويكسيكت_كويكسيكت_ينتيرفال_تري_جد": "quicksect.quicksect.IntervalTree.find",
    "كويكسيكت_كويكسيكت_ينتيرفال_تري_حمّل": "quicksect.quicksect.IntervalTree.load",
    "كويكسيكت_كويكسيكت_ينتيرفال_تري_سيرتش": "quicksect.quicksect.IntervalTree.search",
    "كويكسيكت_كويكسيكت_ينتيرفال_تري_فرّغ": "quicksect.quicksect.IntervalTree.dump",
    "كويكسيكت_كويكسيكت_ينتيرفال_تري_يسار": "quicksect.quicksect.IntervalTree.left",
    "كويكسيكت_كويكسيكت_ينتيرفال_تري_يمين": "quicksect.quicksect.IntervalTree.right",
    "كويكسيكت_كويكسيكت_ينتيرفال_نود": "quicksect.quicksect.IntervalNode",
    "كويكسيكت_كويكسيكت_ينتيرفال_نود_أدرج": "quicksect.quicksect.IntervalNode.insert",
    "كويكسيكت_كويكسيكت_ينتيرفال_نود_ترافيرس": "quicksect.quicksect.IntervalNode.traverse",
    "كويكسيكت_كويكسيكت_ينتيرفال_نود_جد": "quicksect.quicksect.IntervalNode.find",
    "كويكسيكت_كويكسيكت_ينتيرفال_نود_نيغبورس": "quicksect.quicksect.IntervalNode.neighbors",
    "كويكسيكت_كويكسيكت_ينتيرفال_نود_يسار": "quicksect.quicksect.IntervalNode.left",
    "كويكسيكت_كويكسيكت_ينتيرفال_نود_يمين": "quicksect.quicksect.IntervalNode.right",
    "كويكسيكت_كويكسيكت_ينتيرفال_نود_ينتيرسيكت": "quicksect.quicksect.IntervalNode.intersect",
}

QUICKSECTX_CONSTS = {
}

IMPORT_MODULES = ['quicksect', 'quicksect.quicksect']
IMPORT_CHECK = r"(?<![\w.])(?:quicksect)\."
IMPORT_STATEMENT = "import " + ", ".join(IMPORT_MODULES)

QUICKSECTX_HELP = [
    "# quicksectx - مكتبة quicksectx للغة APL",
]

_QUICKSECTX_TOKEN = re.compile(
    r"(?P<dot>\.)?"
    r"(?P<word>(?!\d)[\w\u064B-\u065F\u0670]+)"
    r"(?P<open>\s*\()?"
)

USER_NAMES = set()


def _quicksectx_replace(match):
    dot = match.group("dot")
    word = match.group("word")
    open_paren = match.group("open")
    if word in USER_NAMES:
        return match.group(0)
    if dot:
        return match.group(0)
    if word in QUICKSECTX_CONSTS:
        return QUICKSECTX_CONSTS[word]
    if word in QUICKSECTX_FUNCS:
        return QUICKSECTX_FUNCS[word] + (open_paren or "")
    return match.group(0)


def QUICKSECTX_SUBSTITUTE(text):
    """يترجم كلمات المكتبة في نص واحد ويُرجع المترجم."""
    if not text:
        return text
    return _QUICKSECTX_TOKEN.sub(_quicksectx_replace, text)
