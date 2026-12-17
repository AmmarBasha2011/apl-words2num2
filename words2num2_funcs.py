"""مولّد تلقائياً — مكتبة words2num2 لـ APL.

مكتبة words2num2 للغة APL.

كل الأسماء وُلّدت آلياً من معرّفات الحزمة الحقيقية words2num2، وتُرجم كل اسم إلى مسار
Python كامل. كل عنصر يشير إلى كائن Python حقيقي في الحزمة.
"""

import re

WORDS2NUM2_FUNCS = {
    "كلمات_2_نوم_2_أساس_كلمات_2_نوم_خطأ": "words2num2.base.Words2NumError",
    "كلمات_2_نوم_2_اوتو_بارس": "words2num2.auto_parse",
    "كلمات_2_نوم_2_اوتو_بارس_سينتينك": "words2num2.auto_parse_sentence",
    "كلمات_2_نوم_2_بارس_رقم_نص": "words2num2.parse_number_string",
    "كلمات_2_نوم_2_سوبورتيد_لانجس": "words2num2.supported_langs",
    "كلمات_2_نوم_2_كلمات_2_نوم": "words2num2.words2num",
    "كلمات_2_نوم_2_كلمات_2_نوم_سينتينك": "words2num2.words2num_sentence",
    "كلمات_2_نوم_2_كونفيرتيرس_اوتو_بلوراليز": "words2num2.converters.auto.pluralize",
    "كلمات_2_نوم_2_كونفيرتيرس_اوتو_كوانتيتي": "words2num2.converters.auto.Quantity",
    "كلمات_2_نوم_2_نورماليز": "words2num2.normalize",
}

WORDS2NUM2_CONSTS = {
}

IMPORT_MODULES = ['words2num2', 'words2num2.base', 'words2num2.converters.auto']
IMPORT_CHECK = r"(?<![\w.])(?:words2num2)\."
IMPORT_STATEMENT = "import " + ", ".join(IMPORT_MODULES)

WORDS2NUM2_HELP = [
    "# words2num2 - مكتبة words2num2 للغة APL",
]

_WORDS2NUM2_TOKEN = re.compile(
    r"(?P<dot>\.)?"
    r"(?P<word>(?!\d)[\w\u064B-\u065F\u0670]+)"
    r"(?P<open>\s*\()?"
)

USER_NAMES = set()


def _words2num2_replace(match):
    dot = match.group("dot")
    word = match.group("word")
    open_paren = match.group("open")
    if word in USER_NAMES:
        return match.group(0)
    if dot:
        return match.group(0)
    if word in WORDS2NUM2_CONSTS:
        return WORDS2NUM2_CONSTS[word]
    if word in WORDS2NUM2_FUNCS:
        return WORDS2NUM2_FUNCS[word] + (open_paren or "")
    return match.group(0)


def WORDS2NUM2_SUBSTITUTE(text):
    """يترجم كلمات المكتبة في نص واحد ويُرجع المترجم."""
    if not text:
        return text
    return _WORDS2NUM2_TOKEN.sub(_words2num2_replace, text)
