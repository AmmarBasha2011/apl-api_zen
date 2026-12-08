"""مولّد تلقائياً — مكتبة api_zen لـ APL.

مكتبة api_zen للغة APL.

كل الأسماء وُلّدت آلياً من معرّفات الحزمة الحقيقية api_zen، وتُرجم كل اسم إلى مسار
Python كامل. كل عنصر يشير إلى كائن Python حقيقي في الحزمة.
"""

import re

API_ZEN_FUNCS = {
    "ابي_زين_كور_أساس_ابي_زين": "api_zen.core.BaseApiZen",
    "ابي_زين_كور_ابي_زين": "api_zen.core.ApiZen",
    "ابي_زين_كور_ابي_زين_إعداد": "api_zen.core.ApiZenConfig",
    "ابي_زين_كور_ابي_زين_احذف": "api_zen.core.ApiZen.delete",
    "ابي_زين_كور_ابي_زين_باتش": "api_zen.core.ApiZen.patch",
    "ابي_زين_كور_ابي_زين_بوت": "api_zen.core.ApiZen.put",
    "ابي_زين_كور_ابي_زين_بوست": "api_zen.core.ApiZen.post",
    "ابي_زين_كور_ابي_زين_جلب": "api_zen.core.ApiZen.get",
    "ابي_زين_كور_ابي_زين_خطأ": "api_zen.core.ApiZenError",
    "ابي_زين_كور_ابي_زين_خيارات": "api_zen.core.ApiZen.options",
    "ابي_زين_كور_ابي_زين_رأس": "api_zen.core.ApiZen.head",
    "ابي_زين_كور_ابي_زين_ضبط_توكين": "api_zen.core.ApiZen.set_token",
    "ابي_زين_كور_ابي_زين_هتب_خطأ": "api_zen.core.ApiZenHttpError",
    "ابي_زين_كور_اسينك_ابي_زين": "api_zen.core.AsyncApiZen",
    "ابي_زين_كور_اسينك_ابي_زين_احذف": "api_zen.core.AsyncApiZen.delete",
    "ابي_زين_كور_اسينك_ابي_زين_باتش": "api_zen.core.AsyncApiZen.patch",
    "ابي_زين_كور_اسينك_ابي_زين_بوت": "api_zen.core.AsyncApiZen.put",
    "ابي_زين_كور_اسينك_ابي_زين_بوست": "api_zen.core.AsyncApiZen.post",
    "ابي_زين_كور_اسينك_ابي_زين_جلب": "api_zen.core.AsyncApiZen.get",
    "ابي_زين_كور_ريكويست_ابي": "api_zen.core.request_api",
}

API_ZEN_CONSTS = {
}

IMPORT_MODULES = ['api_zen', 'api_zen.core']
IMPORT_CHECK = r"(?<![\w.])(?:api_zen)\."
IMPORT_STATEMENT = "import " + ", ".join(IMPORT_MODULES)

API_ZEN_HELP = [
    "# api_zen - مكتبة api_zen للغة APL",
]

_API_ZEN_TOKEN = re.compile(
    r"(?P<dot>\.)?"
    r"(?P<word>(?!\d)[\w\u064B-\u065F\u0670]+)"
    r"(?P<open>\s*\()?"
)

USER_NAMES = set()


def _api_zen_replace(match):
    dot = match.group("dot")
    word = match.group("word")
    open_paren = match.group("open")
    if word in USER_NAMES:
        return match.group(0)
    if dot:
        return match.group(0)
    if word in API_ZEN_CONSTS:
        return API_ZEN_CONSTS[word]
    if word in API_ZEN_FUNCS:
        return API_ZEN_FUNCS[word] + (open_paren or "")
    return match.group(0)


def API_ZEN_SUBSTITUTE(text):
    """يترجم كلمات المكتبة في نص واحد ويُرجع المترجم."""
    if not text:
        return text
    return _API_ZEN_TOKEN.sub(_api_zen_replace, text)
