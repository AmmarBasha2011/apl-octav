"""مولّد تلقائياً — مكتبة octav لـ APL.

مكتبة octav للغة APL.

كل الأسماء وُلّدت آلياً من معرّفات الحزمة الحقيقية octav، وتُرجم كل اسم إلى مسار
Python كامل. كل عنصر يشير إلى كائن Python حقيقي في الحزمة.
"""

import re

OCTAV_FUNCS = {
    "وكتاف_ستيل_وكتاف": "octav.style.octav",
    "وكتاف_ستيل_وكتاف_بلينك": "octav.style.octav.blink",
    "وكتاف_ستيل_وكتاف_بولد": "octav.style.octav.bold",
    "وكتاف_ستيل_وكتاف_ستريكيثراوغ": "octav.style.octav.strikethrough",
    "وكتاف_ستيل_وكتاف_ونديرلين": "octav.style.octav.underline",
    "وكتاف_ستيل_وكتاف_يتاليك": "octav.style.octav.italic",
    "وكتاف_ستيل_وكتاف_ينفيرت": "octav.style.octav.invert",
    "وكتاف_كولور_وكتاف": "octav.color.octav",
    "وكتاف_كولور_وكتاف_بلوي": "octav.color.octav.blue",
    "وكتاف_كولور_وكتاف_جرين": "octav.color.octav.green",
    "وكتاف_كولور_وكتاف_ريد": "octav.color.octav.red",
    "وكتاف_كولور_وكتاف_سيان": "octav.color.octav.cyan",
    "وكتاف_كولور_وكتاف_ماجينتا": "octav.color.octav.magenta",
    "وكتاف_كولور_وكتاف_يلو": "octav.color.octav.yellow",
}

OCTAV_CONSTS = {
    "وكتاف_ستيل_وكتاف_BLINK": "octav.style.octav.BLINK",
    "وكتاف_ستيل_وكتاف_BOLD": "octav.style.octav.BOLD",
    "وكتاف_ستيل_وكتاف_END": "octav.style.octav.END",
    "وكتاف_ستيل_وكتاف_ستريكيثراوغ_2": "octav.style.octav.STRIKETHROUGH",
    "وكتاف_ستيل_وكتاف_ونديرلين_2": "octav.style.octav.UNDERLINE",
    "وكتاف_ستيل_وكتاف_يتاليك_2": "octav.style.octav.ITALIC",
    "وكتاف_ستيل_وكتاف_ينفيرت_2": "octav.style.octav.INVERT",
    "وكتاف_كولور_وكتاف_BLUE": "octav.color.octav.BLUE",
    "وكتاف_كولور_وكتاف_CYAN": "octav.color.octav.CYAN",
    "وكتاف_كولور_وكتاف_END": "octav.color.octav.END",
    "وكتاف_كولور_وكتاف_GREEN": "octav.color.octav.GREEN",
    "وكتاف_كولور_وكتاف_RED": "octav.color.octav.RED",
    "وكتاف_كولور_وكتاف_ماجينتا_2": "octav.color.octav.MAGENTA",
    "وكتاف_كولور_وكتاف_يلو_2": "octav.color.octav.YELLOW",
}

IMPORT_MODULES = ['octav', 'octav.color', 'octav.style']
IMPORT_CHECK = r"(?<![\w.])(?:octav)\."
IMPORT_STATEMENT = "import " + ", ".join(IMPORT_MODULES)

OCTAV_HELP = [
    "# octav - مكتبة octav للغة APL",
]

_OCTAV_TOKEN = re.compile(
    r"(?P<dot>\.)?"
    r"(?P<word>(?!\d)[\w\u064B-\u065F\u0670]+)"
    r"(?P<open>\s*\()?"
)

USER_NAMES = set()


def _octav_replace(match):
    dot = match.group("dot")
    word = match.group("word")
    open_paren = match.group("open")
    if word in USER_NAMES:
        return match.group(0)
    if dot:
        return match.group(0)
    if word in OCTAV_CONSTS:
        return OCTAV_CONSTS[word]
    if word in OCTAV_FUNCS:
        return OCTAV_FUNCS[word] + (open_paren or "")
    return match.group(0)


def OCTAV_SUBSTITUTE(text):
    """يترجم كلمات المكتبة في نص واحد ويُرجع المترجم."""
    if not text:
        return text
    return _OCTAV_TOKEN.sub(_octav_replace, text)
