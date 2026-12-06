"""مولّد تلقائياً — مكتبة pytdigest لـ APL.

مكتبة pytdigest للغة APL.

كل الأسماء وُلّدت آلياً من معرّفات الحزمة الحقيقية pytdigest، وتُرجم كل اسم إلى مسار
Python كامل. كل عنصر يشير إلى كائن Python حقيقي في الحزمة.
"""

import re

PYTDIGEST_FUNCS = {
    "بيتديجيست_بيتديجيست_T_ديجيست": "pytdigest.pytdigest.TDigest",
    "بيتديجيست_بيتديجيست_T_ديجيست_جلب_سينترويد": "pytdigest.pytdigest.TDigest.get_centroid",
    "بيتديجيست_بيتديجيست_T_ديجيست_جلب_سينترويدس": "pytdigest.pytdigest.TDigest.get_centroids",
    "بيتديجيست_بيتديجيست_T_ديجيست_حدّث": "pytdigest.pytdigest.TDigest.update",
    "بيتديجيست_بيتديجيست_T_ديجيست_سكال_ويغت": "pytdigest.pytdigest.TDigest.scale_weight",
    "بيتديجيست_بيتديجيست_T_ديجيست_فورك_ميرج": "pytdigest.pytdigest.TDigest.force_merge",
    "بيتديجيست_بيتديجيست_T_ديجيست_كدف": "pytdigest.pytdigest.TDigest.cdf",
    "بيتديجيست_بيتديجيست_T_ديجيست_كومبوت": "pytdigest.pytdigest.TDigest.compute",
    "بيتديجيست_بيتديجيست_T_ديجيست_كومبين": "pytdigest.pytdigest.TDigest.combine",
    "بيتديجيست_بيتديجيست_T_ديجيست_من_سينترويدس": "pytdigest.pytdigest.TDigest.of_centroids",
    "بيتديجيست_بيتديجيست_T_ديجيست_ينفيرس_كدف": "pytdigest.pytdigest.TDigest.inverse_cdf",
    "بيتديجيست_بيتديجيست_هاندلينج_ينفاليد": "pytdigest.pytdigest.HandlingInvalid",
}

PYTDIGEST_CONSTS = {
}

IMPORT_MODULES = ['pytdigest', 'pytdigest.pytdigest']
IMPORT_CHECK = r"(?<![\w.])(?:pytdigest)\."
IMPORT_STATEMENT = "import " + ", ".join(IMPORT_MODULES)

PYTDIGEST_HELP = [
    "# pytdigest - مكتبة pytdigest للغة APL",
]

_PYTDIGEST_TOKEN = re.compile(
    r"(?P<dot>\.)?"
    r"(?P<word>(?!\d)[\w\u064B-\u065F\u0670]+)"
    r"(?P<open>\s*\()?"
)

USER_NAMES = set()


def _pytdigest_replace(match):
    dot = match.group("dot")
    word = match.group("word")
    open_paren = match.group("open")
    if word in USER_NAMES:
        return match.group(0)
    if dot:
        return match.group(0)
    if word in PYTDIGEST_CONSTS:
        return PYTDIGEST_CONSTS[word]
    if word in PYTDIGEST_FUNCS:
        return PYTDIGEST_FUNCS[word] + (open_paren or "")
    return match.group(0)


def PYTDIGEST_SUBSTITUTE(text):
    """يترجم كلمات المكتبة في نص واحد ويُرجع المترجم."""
    if not text:
        return text
    return _PYTDIGEST_TOKEN.sub(_pytdigest_replace, text)
