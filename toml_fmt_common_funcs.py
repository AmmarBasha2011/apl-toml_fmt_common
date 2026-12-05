"""مولّد تلقائياً — مكتبة toml_fmt_common لـ APL.

مكتبة toml_fmt_common للغة APL.

كل الأسماء وُلّدت آلياً من معرّفات الحزمة الحقيقية toml_fmt_common، وتُرجم كل اسم إلى مسار
Python كامل. كل عنصر يشير إلى كائن Python حقيقي في الحزمة.
"""

import re

TOML_FMT_COMMON_FUNCS = {
    "تومل_فمت_كومون_TOML_فورماتير": "toml_fmt_common.TOMLFormatter",
    "تومل_فمت_كومون_TOML_فورماتير_أضف_فورمات_أعلام": "toml_fmt_common.TOMLFormatter.add_format_flags",
    "تومل_فمت_كومون_TOML_فورماتير_فورمات": "toml_fmt_common.TOMLFormatter.format",
    "تومل_فمت_كومون_بويلد_كلي": "toml_fmt_common.build_cli",
    "تومل_فمت_كومون_سباسينج_ارجومينت": "toml_fmt_common.spacing_argument",
    "تومل_فمت_كومون_شغّل": "toml_fmt_common.run",
    "تومل_فمت_كومون_فمت_ناميسباك": "toml_fmt_common.FmtNamespace",
    "تومل_فمت_كومون_قائمة_ارجومينت": "toml_fmt_common.list_argument",
}

TOML_FMT_COMMON_CONSTS = {
    "تومل_فمت_كومون_GREEN": "toml_fmt_common.GREEN",
    "تومل_فمت_كومون_RED": "toml_fmt_common.RED",
    "تومل_فمت_كومون_RESET": "toml_fmt_common.RESET",
    "تومل_فمت_كومون_TYPE_تشيكينج": "toml_fmt_common.TYPE_CHECKING",
}

IMPORT_MODULES = ['toml_fmt_common']
IMPORT_CHECK = r"(?<![\w.])(?:toml_fmt_common)\."
IMPORT_STATEMENT = "import " + ", ".join(IMPORT_MODULES)

TOML_FMT_COMMON_HELP = [
    "# toml_fmt_common - مكتبة toml_fmt_common للغة APL",
]

_TOML_FMT_COMMON_TOKEN = re.compile(
    r"(?P<dot>\.)?"
    r"(?P<word>(?!\d)[\w\u064B-\u065F\u0670]+)"
    r"(?P<open>\s*\()?"
)

USER_NAMES = set()


def _toml_fmt_common_replace(match):
    dot = match.group("dot")
    word = match.group("word")
    open_paren = match.group("open")
    if word in USER_NAMES:
        return match.group(0)
    if dot:
        return match.group(0)
    if word in TOML_FMT_COMMON_CONSTS:
        return TOML_FMT_COMMON_CONSTS[word]
    if word in TOML_FMT_COMMON_FUNCS:
        return TOML_FMT_COMMON_FUNCS[word] + (open_paren or "")
    return match.group(0)


def TOML_FMT_COMMON_SUBSTITUTE(text):
    """يترجم كلمات المكتبة في نص واحد ويُرجع المترجم."""
    if not text:
        return text
    return _TOML_FMT_COMMON_TOKEN.sub(_toml_fmt_common_replace, text)
