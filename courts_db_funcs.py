"""مولّد تلقائياً — مكتبة courts_db لـ APL.

مكتبة courts_db للغة APL.

كل الأسماء وُلّدت آلياً من معرّفات الحزمة الحقيقية courts_db، وتُرجم كل اسم إلى مسار
Python كامل. كل عنصر يشير إلى كائن Python حقيقي في الحزمة.
"""

import re

COURTS_DB_FUNCS = {
    "كاورتس_دب_جد_كاورت": "courts_db.find_court",
    "كاورتس_دب_جد_كاورت_حسب_يد": "courts_db.find_court_by_id",
    "كاورتس_دب_جد_كاورت_يدس_حسب_اسم": "courts_db.find_court_ids_by_name",
    "كاورتس_دب_ريدوك_كاورت_قائمة": "courts_db.reduce_court_list",
    "كاورتس_دب_صفّي_كاورتس_حسب_بانكروبتسي": "courts_db.filter_courts_by_bankruptcy",
    "كاورتس_دب_صفّي_كاورتس_حسب_تاريخ": "courts_db.filter_courts_by_date",
    "كاورتس_دب_موديلس_تاريخ_مدى": "courts_db.models.DateRange",
    "كاورتس_دب_موديلس_كاورت_قاموس": "courts_db.models.CourtDict",
    "كاورتس_دب_نص_وتيلس_ستريب_بونك": "courts_db.text_utils.strip_punc",
    "كاورتس_دب_وتيلس_جاثير_ريجيكسيس": "courts_db.utils.gather_regexes",
    "كاورتس_دب_وتيلس_حمّل_كاورتس_دب": "courts_db.utils.load_courts_db",
    "كاورتس_دب_وتيلس_ماك_كاورت_ديكتيوناري": "courts_db.utils.make_court_dictionary",
}

COURTS_DB_CONSTS = {
}

IMPORT_MODULES = ['courts_db', 'courts_db.models', 'courts_db.text_utils', 'courts_db.utils']
IMPORT_CHECK = r"(?<![\w.])(?:courts_db)\."
IMPORT_STATEMENT = "import " + ", ".join(IMPORT_MODULES)

COURTS_DB_HELP = [
    "# courts_db - مكتبة courts_db للغة APL",
]

_COURTS_DB_TOKEN = re.compile(
    r"(?P<dot>\.)?"
    r"(?P<word>(?!\d)[\w\u064B-\u065F\u0670]+)"
    r"(?P<open>\s*\()?"
)

USER_NAMES = set()


def _courts_db_replace(match):
    dot = match.group("dot")
    word = match.group("word")
    open_paren = match.group("open")
    if word in USER_NAMES:
        return match.group(0)
    if dot:
        return match.group(0)
    if word in COURTS_DB_CONSTS:
        return COURTS_DB_CONSTS[word]
    if word in COURTS_DB_FUNCS:
        return COURTS_DB_FUNCS[word] + (open_paren or "")
    return match.group(0)


def COURTS_DB_SUBSTITUTE(text):
    """يترجم كلمات المكتبة في نص واحد ويُرجع المترجم."""
    if not text:
        return text
    return _COURTS_DB_TOKEN.sub(_courts_db_replace, text)
