"""مولّد تلقائياً — مكتبة biszx_pylint_odoo لـ APL.

مكتبة biszx_pylint_odoo للغة APL.

كل الأسماء وُلّدت آلياً من معرّفات الحزمة الحقيقية biszx_pylint_odoo، وتُرجم كل اسم إلى مسار
Python كامل. كل عنصر يشير إلى كائن Python حقيقي في الحزمة.
"""

import re

BISZX_PYLINT_ODOO_FUNCS = {
    "بيسزكس_بيلينت_ودو_تشيكير_أساس_تشيكير_أساس_تشيكير": "biszx_pylint_odoo.checker.base_checker.BaseChecker",
    "بيسزكس_بيلينت_ودو_تشيكير_فونكتيون_تشيكير_فونكتيون_تشيكير": "biszx_pylint_odoo.checker.function_checker.FunctionChecker",
    "بيسزكس_بيلينت_ودو_تشيكير_فونكتيون_تشيكير_فونكتيون_تشيكير_فيسيت_اسيجن": "biszx_pylint_odoo.checker.function_checker.FunctionChecker.visit_assign",
    "بيسزكس_بيلينت_ودو_تشيكير_فونكتيون_تشيكير_فونكتيون_تشيكير_فيسيت_فونكتيونديف": "biszx_pylint_odoo.checker.function_checker.FunctionChecker.visit_functiondef",
    "بيسزكس_بيلينت_ودو_تشيكير_فيلد_تشيكير_فيلد_تشيكير": "biszx_pylint_odoo.checker.field_checker.FieldChecker",
    "بيسزكس_بيلينت_ودو_تشيكير_فيلد_تشيكير_فيلد_تشيكير_فيسيت_اسيجن": "biszx_pylint_odoo.checker.field_checker.FieldChecker.visit_assign",
    "بيسزكس_بيلينت_ودو_جلب_كل_ميساجيس": "biszx_pylint_odoo.get_all_messages",
    "بيسزكس_بيلينت_ودو_ريجيستير": "biszx_pylint_odoo.register",
    "بيسزكس_بيلينت_ودو_ميساجيس_2_مد": "biszx_pylint_odoo.messages2md",
}

BISZX_PYLINT_ODOO_CONSTS = {
    "بيسزكس_بيلينت_ودو_سيتينجس_FIELD_MSG_ID": "biszx_pylint_odoo.settings.FIELD_MSG_ID",
    "بيسزكس_بيلينت_ودو_سيتينجس_MSG_ديسكريبتيون": "biszx_pylint_odoo.settings.MSG_DESCRIPTION",
    "بيسزكس_بيلينت_ودو_سيتينجس_تشيكير_NAME": "biszx_pylint_odoo.settings.CHECKER_NAME",
    "بيسزكس_بيلينت_ودو_سيتينجس_فونكتيون_MSG_ID": "biszx_pylint_odoo.settings.FUNCTION_MSG_ID",
}

IMPORT_MODULES = ['biszx_pylint_odoo', 'biszx_pylint_odoo.checker.base_checker', 'biszx_pylint_odoo.checker.field_checker', 'biszx_pylint_odoo.checker.function_checker', 'biszx_pylint_odoo.settings']
IMPORT_CHECK = r"(?<![\w.])(?:biszx_pylint_odoo)\."
IMPORT_STATEMENT = "import " + ", ".join(IMPORT_MODULES)

BISZX_PYLINT_ODOO_HELP = [
    "# biszx_pylint_odoo - مكتبة biszx_pylint_odoo للغة APL",
]

_BISZX_PYLINT_ODOO_TOKEN = re.compile(
    r"(?P<dot>\.)?"
    r"(?P<word>(?!\d)[\w\u064B-\u065F\u0670]+)"
    r"(?P<open>\s*\()?"
)

USER_NAMES = set()


def _biszx_pylint_odoo_replace(match):
    dot = match.group("dot")
    word = match.group("word")
    open_paren = match.group("open")
    if word in USER_NAMES:
        return match.group(0)
    if dot:
        return match.group(0)
    if word in BISZX_PYLINT_ODOO_CONSTS:
        return BISZX_PYLINT_ODOO_CONSTS[word]
    if word in BISZX_PYLINT_ODOO_FUNCS:
        return BISZX_PYLINT_ODOO_FUNCS[word] + (open_paren or "")
    return match.group(0)


def BISZX_PYLINT_ODOO_SUBSTITUTE(text):
    """يترجم كلمات المكتبة في نص واحد ويُرجع المترجم."""
    if not text:
        return text
    return _BISZX_PYLINT_ODOO_TOKEN.sub(_biszx_pylint_odoo_replace, text)
