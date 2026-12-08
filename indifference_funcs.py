"""مولّد تلقائياً — مكتبة indifference لـ APL.

مكتبة indifference للغة APL.

كل الأسماء وُلّدت آلياً من معرّفات الحزمة الحقيقية indifference، وتُرجم كل اسم إلى مسار
Python كامل. كل عنصر يشير إلى كائن Python حقيقي في الحزمة.
"""

import re

INDIFFERENCE_FUNCS = {
    "ينديفيرينك_كور_اسيرت_أبداً": "indifference.core.assert_never",
    "ينديفيرينك_كور_اسيرت_يكويفالينت_ترانسفورماتيونس": "indifference.core.assert_equivalent_transformations",
    "ينديفيرينك_كور_تشانج": "indifference.core.Change",
    "ينديفيرينك_كور_تشانج_كيند": "indifference.core.ChangeKind",
    "ينديفيرينك_كور_تشانجيد": "indifference.core.Changed",
    "ينديفيرينك_كور_ديف": "indifference.core.Diff",
    "ينديفيرينك_كور_ديف_2": "indifference.core.diff",
    "ينديفيرينك_كور_ستوري_كومباريسون": "indifference.core.StoryComparison",
    "ينديفيرينك_كور_ستوري_كومباريسون_احذف_يكسبيكتيد": "indifference.core.StoryComparison.remove_expected",
    "ينديفيرينك_كور_كومبار_ستوريس": "indifference.core.compare_stories",
    "ينديفيرينك_كور_مسار": "indifference.core.Path",
}

INDIFFERENCE_CONSTS = {
    "ينديفيرينك_كور_TYPE_تشيكينج": "indifference.core.TYPE_CHECKING",
}

IMPORT_MODULES = ['indifference', 'indifference.core']
IMPORT_CHECK = r"(?<![\w.])(?:indifference)\."
IMPORT_STATEMENT = "import " + ", ".join(IMPORT_MODULES)

INDIFFERENCE_HELP = [
    "# indifference - مكتبة indifference للغة APL",
]

_INDIFFERENCE_TOKEN = re.compile(
    r"(?P<dot>\.)?"
    r"(?P<word>(?!\d)[\w\u064B-\u065F\u0670]+)"
    r"(?P<open>\s*\()?"
)

USER_NAMES = set()


def _indifference_replace(match):
    dot = match.group("dot")
    word = match.group("word")
    open_paren = match.group("open")
    if word in USER_NAMES:
        return match.group(0)
    if dot:
        return match.group(0)
    if word in INDIFFERENCE_CONSTS:
        return INDIFFERENCE_CONSTS[word]
    if word in INDIFFERENCE_FUNCS:
        return INDIFFERENCE_FUNCS[word] + (open_paren or "")
    return match.group(0)


def INDIFFERENCE_SUBSTITUTE(text):
    """يترجم كلمات المكتبة في نص واحد ويُرجع المترجم."""
    if not text:
        return text
    return _INDIFFERENCE_TOKEN.sub(_indifference_replace, text)
