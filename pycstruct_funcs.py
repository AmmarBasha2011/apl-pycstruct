"""مولّد تلقائياً — مكتبة pycstruct لـ APL.

مكتبة pycstruct للغة APL.

كل الأسماء وُلّدت آلياً من معرّفات الحزمة الحقيقية pycstruct، وتُرجم كل اسم إلى مسار
Python كامل. كل عنصر يشير إلى كائن Python حقيقي في الحزمة.
"""

import re

PYCSTRUCT_FUNCS = {
    "بيكستروكت_بيكستروكت_اري_ديف": "pycstruct.pycstruct.ArrayDef",
    "بيكستروكت_بيكستروكت_اري_ديف_حجم": "pycstruct.pycstruct.ArrayDef.size",
    "بيكستروكت_بيكستروكت_اري_ديف_دتيب": "pycstruct.pycstruct.ArrayDef.dtype",
    "بيكستروكت_بيكستروكت_اري_ديف_ديسيرياليز": "pycstruct.pycstruct.ArrayDef.deserialize",
    "بيكستروكت_بيكستروكت_اري_ديف_سيرياليز": "pycstruct.pycstruct.ArrayDef.serialize",
    "بيكستروكت_بيكستروكت_اري_ديف_ينستانك": "pycstruct.pycstruct.ArrayDef.instance",
    "بيكستروكت_بيكستروكت_باسيك_نوع_ديف": "pycstruct.pycstruct.BasicTypeDef",
    "بيكستروكت_بيكستروكت_باسيك_نوع_ديف_حجم": "pycstruct.pycstruct.BasicTypeDef.size",
    "بيكستروكت_بيكستروكت_باسيك_نوع_ديف_دتيب": "pycstruct.pycstruct.BasicTypeDef.dtype",
    "بيكستروكت_بيكستروكت_باسيك_نوع_ديف_ديسيرياليز": "pycstruct.pycstruct.BasicTypeDef.deserialize",
    "بيكستروكت_بيكستروكت_باسيك_نوع_ديف_سيرياليز": "pycstruct.pycstruct.BasicTypeDef.serialize",
    "بيكستروكت_بيكستروكت_بيتفيلد_ديف": "pycstruct.pycstruct.BitfieldDef",
    "بيكستروكت_بيكستروكت_بيتفيلد_ديف_أضف": "pycstruct.pycstruct.BitfieldDef.add",
    "بيكستروكت_بيكستروكت_بيتفيلد_ديف_إنشاء_يمبتي_بيانات": "pycstruct.pycstruct.BitfieldDef.create_empty_data",
    "بيكستروكت_بيكستروكت_بيتفيلد_ديف_اسيجنيد_بيتس": "pycstruct.pycstruct.BitfieldDef.assigned_bits",
    "بيكستروكت_بيكستروكت_بيتفيلد_ديف_حجم": "pycstruct.pycstruct.BitfieldDef.size",
    "بيكستروكت_بيكستروكت_بيتفيلد_ديف_ديسيرياليز": "pycstruct.pycstruct.BitfieldDef.deserialize",
    "بيكستروكت_بيكستروكت_بيتفيلد_ديف_سيرياليز": "pycstruct.pycstruct.BitfieldDef.serialize",
    "بيكستروكت_بيكستروكت_بيتفيلد_ديف_ينستانك": "pycstruct.pycstruct.BitfieldDef.instance",
    "بيكستروكت_بيكستروكت_ستروكت_ديف": "pycstruct.pycstruct.StructDef",
    "بيكستروكت_بيكستروكت_ستروكت_ديف_أضف": "pycstruct.pycstruct.StructDef.add",
    "بيكستروكت_بيكستروكت_ستروكت_ديف_إنشاء_يمبتي_بيانات": "pycstruct.pycstruct.StructDef.create_empty_data",
    "بيكستروكت_بيكستروكت_ستروكت_ديف_احذف_إلى": "pycstruct.pycstruct.StructDef.remove_to",
    "بيكستروكت_بيكستروكت_ستروكت_ديف_احذف_فروم": "pycstruct.pycstruct.StructDef.remove_from",
    "بيكستروكت_بيكستروكت_ستروكت_ديف_جلب_فيلد_نوع": "pycstruct.pycstruct.StructDef.get_field_type",
    "بيكستروكت_بيكستروكت_ستروكت_ديف_حجم": "pycstruct.pycstruct.StructDef.size",
    "بيكستروكت_بيكستروكت_ستروكت_ديف_دتيب": "pycstruct.pycstruct.StructDef.dtype",
    "بيكستروكت_بيكستروكت_ستروكت_ديف_ديسيرياليز": "pycstruct.pycstruct.StructDef.deserialize",
    "بيكستروكت_بيكستروكت_ستروكت_ديف_سيرياليز": "pycstruct.pycstruct.StructDef.serialize",
    "بيكستروكت_بيكستروكت_ستروكت_ديف_ينستانك": "pycstruct.pycstruct.StructDef.instance",
    "بيكستروكت_بيكستروكت_نص_ديف": "pycstruct.pycstruct.StringDef",
    "بيكستروكت_بيكستروكت_نص_ديف_حجم": "pycstruct.pycstruct.StringDef.size",
    "بيكستروكت_بيكستروكت_نص_ديف_دتيب": "pycstruct.pycstruct.StringDef.dtype",
    "بيكستروكت_بيكستروكت_نص_ديف_ديسيرياليز": "pycstruct.pycstruct.StringDef.deserialize",
    "بيكستروكت_بيكستروكت_نص_ديف_سيرياليز": "pycstruct.pycstruct.StringDef.serialize",
    "بيكستروكت_بيكستروكت_ينوم_ديف": "pycstruct.pycstruct.EnumDef",
    "بيكستروكت_بيكستروكت_ينوم_ديف_أضف": "pycstruct.pycstruct.EnumDef.add",
    "بيكستروكت_بيكستروكت_ينوم_ديف_جلب_اسم": "pycstruct.pycstruct.EnumDef.get_name",
    "بيكستروكت_بيكستروكت_ينوم_ديف_جلب_قيمة": "pycstruct.pycstruct.EnumDef.get_value",
    "بيكستروكت_بيكستروكت_ينوم_ديف_حجم": "pycstruct.pycstruct.EnumDef.size",
    "بيكستروكت_بيكستروكت_ينوم_ديف_ديسيرياليز": "pycstruct.pycstruct.EnumDef.deserialize",
    "بيكستروكت_بيكستروكت_ينوم_ديف_سيرياليز": "pycstruct.pycstruct.EnumDef.serialize",
    "بيكستروكت_كبارسير_بارس_ملف": "pycstruct.cparser.parse_file",
    "بيكستروكت_كبارسير_بارس_نص": "pycstruct.cparser.parse_str",
    "بيكستروكت_ينستانك_ينستانك": "pycstruct.instance.Instance",
}

PYCSTRUCT_CONSTS = {
}

IMPORT_MODULES = ['pycstruct', 'pycstruct.cparser', 'pycstruct.instance', 'pycstruct.pycstruct']
IMPORT_CHECK = r"(?<![\w.])(?:pycstruct)\."
IMPORT_STATEMENT = "import " + ", ".join(IMPORT_MODULES)

PYCSTRUCT_HELP = [
    "# pycstruct - مكتبة pycstruct للغة APL",
]

_PYCSTRUCT_TOKEN = re.compile(
    r"(?P<dot>\.)?"
    r"(?P<word>(?!\d)[\w\u064B-\u065F\u0670]+)"
    r"(?P<open>\s*\()?"
)

USER_NAMES = set()


def _pycstruct_replace(match):
    dot = match.group("dot")
    word = match.group("word")
    open_paren = match.group("open")
    if word in USER_NAMES:
        return match.group(0)
    if dot:
        return match.group(0)
    if word in PYCSTRUCT_CONSTS:
        return PYCSTRUCT_CONSTS[word]
    if word in PYCSTRUCT_FUNCS:
        return PYCSTRUCT_FUNCS[word] + (open_paren or "")
    return match.group(0)


def PYCSTRUCT_SUBSTITUTE(text):
    """يترجم كلمات المكتبة في نص واحد ويُرجع المترجم."""
    if not text:
        return text
    return _PYCSTRUCT_TOKEN.sub(_pycstruct_replace, text)
