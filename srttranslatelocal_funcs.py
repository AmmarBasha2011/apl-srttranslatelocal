"""مولّد تلقائياً — مكتبة srttranslatelocal لـ APL.

مكتبة srttranslatelocal للغة APL.

كل الأسماء وُلّدت آلياً من معرّفات الحزمة الحقيقية srttranslatelocal، وتُرجم كل اسم إلى مسار
Python كامل. كل عنصر يشير إلى كائن Python حقيقي في الحزمة.
"""

import re

SRTTRANSLATELOCAL_FUNCS = {
    "مكتبة_سرترانسلات_أضف_تاجس_إلى_نص": "srttranslatelocal.srttranslate.add_tags_to_text",
    "مكتبة_سرترانسلات_ألحق_إلى_مفتاح": "srttranslatelocal.srttranslate.append_to_key",
    "مكتبة_سرترانسلات_اكتب_ترانسلاتيد_سرت": "srttranslatelocal.srttranslate.write_translated_srt",
    "مكتبة_سرترانسلات_بروسيس_سرت": "srttranslatelocal.srttranslate.process_srt",
    "مكتبة_سرترانسلات_ترانسلات_سرت": "srttranslatelocal.srttranslate.translate_srt",
    "مكتبة_سرترانسلات_جين_ترانسلاتيد_قاموس": "srttranslatelocal.srttranslate.gen_translated_dict",
    "مكتبة_سرترانسلات_جين_سرت_ملف": "srttranslatelocal.srttranslate.gen_srt_file",
    "مكتبة_سرترانسلاتيمين_سرت_ترانسلات": "srttranslatelocal.srttranslatemain.srt_translate",
    "مكتبة_سرترانسلاتيمين_مين": "srttranslatelocal.srttranslatemain.main",
    "مكتبة_وتيليتيس_ألحق_إلى_ملف": "srttranslatelocal.utilities.append_to_file",
    "مكتبة_وتيليتيس_احذف_ملف": "srttranslatelocal.utilities.remove_file",
    "مكتبة_وتيليتيس_احذف_نون_نوميريك": "srttranslatelocal.utilities.remove_non_numeric",
    "مكتبة_وتيليتيس_كونفيرت_نص_إلى_صحيح": "srttranslatelocal.utilities.convert_string_to_int",
    "مكتبة_وتيليتيس_موف_اند_رينام_ملف": "srttranslatelocal.utilities.move_and_rename_file",
    "مكتبة_وتيليتيس_هل_نوميريك_1_إلى_9": "srttranslatelocal.utilities.is_numeric_1_to_9",
}

SRTTRANSLATELOCAL_CONSTS = {
}

IMPORT_MODULES = ['srttranslatelocal', 'srttranslatelocal.srttranslate', 'srttranslatelocal.srttranslatemain', 'srttranslatelocal.utilities']
IMPORT_CHECK = r"(?<![\w.])(?:srttranslatelocal)\."
IMPORT_STATEMENT = "import " + ", ".join(IMPORT_MODULES)

SRTTRANSLATELOCAL_HELP = [
    "# srttranslatelocal - مكتبة srttranslatelocal للغة APL",
]

_SRTTRANSLATELOCAL_TOKEN = re.compile(
    r"(?P<dot>\.)?"
    r"(?P<word>(?!\d)[\w\u064B-\u065F\u0670]+)"
    r"(?P<open>\s*\()?"
)

USER_NAMES = set()


def _srttranslatelocal_replace(match):
    dot = match.group("dot")
    word = match.group("word")
    open_paren = match.group("open")
    if word in USER_NAMES:
        return match.group(0)
    if dot:
        return match.group(0)
    if word in SRTTRANSLATELOCAL_CONSTS:
        return SRTTRANSLATELOCAL_CONSTS[word]
    if word in SRTTRANSLATELOCAL_FUNCS:
        return SRTTRANSLATELOCAL_FUNCS[word] + (open_paren or "")
    return match.group(0)


def SRTTRANSLATELOCAL_SUBSTITUTE(text):
    """يترجم كلمات المكتبة في نص واحد ويُرجع المترجم."""
    if not text:
        return text
    return _SRTTRANSLATELOCAL_TOKEN.sub(_srttranslatelocal_replace, text)
