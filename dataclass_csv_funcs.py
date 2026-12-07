"""مولّد تلقائياً — مكتبة dataclass_csv لـ APL.

مكتبة dataclass_csv للغة APL.

كل الأسماء وُلّدت آلياً من معرّفات الحزمة الحقيقية dataclass_csv، وتُرجم كل اسم إلى مسار
Python كامل. كل عنصر يشير إلى كائن Python حقيقي في الحزمة.
"""

import re

DATACLASS_CSV_FUNCS = {
    "داتاكلاس_كسف_داتاكلاس_ريدير_جلب_ارجس": "dataclass_csv.dataclass_reader.get_args",
    "داتاكلاس_كسف_داتاكلاس_ريدير_داتاكلاس_ريدير": "dataclass_csv.dataclass_reader.DataclassReader",
    "داتاكلاس_كسف_داتاكلاس_ريدير_داتاكلاس_ريدير_طبّق": "dataclass_csv.dataclass_reader.DataclassReader.map",
    "داتاكلاس_كسف_داتاكلاس_ريدير_سترتوبول": "dataclass_csv.dataclass_reader.strtobool",
    "داتاكلاس_كسف_داتاكلاس_ريدير_هل_اتحاد_نوع": "dataclass_csv.dataclass_reader.is_union_type",
    "داتاكلاس_كسف_داتاكلاس_وريتير_داتاكلاس_وريتير": "dataclass_csv.dataclass_writer.DataclassWriter",
    "داتاكلاس_كسف_داتاكلاس_وريتير_داتاكلاس_وريتير_اكتب": "dataclass_csv.dataclass_writer.DataclassWriter.write",
    "داتاكلاس_كسف_داتاكلاس_وريتير_داتاكلاس_وريتير_طبّق": "dataclass_csv.dataclass_writer.DataclassWriter.map",
    "داتاكلاس_كسف_ديكوراتورس_اكسيبت_وهيتيسباسيس": "dataclass_csv.decorators.accept_whitespaces",
    "داتاكلاس_كسف_ديكوراتورس_داتيفورمات": "dataclass_csv.decorators.dateformat",
    "داتاكلاس_كسف_فيلد_مابير_فيلد_مابير": "dataclass_csv.field_mapper.FieldMapper",
    "داتاكلاس_كسف_هيدير_مابير_هيدير_مابير": "dataclass_csv.header_mapper.HeaderMapper",
    "داتاكلاس_كسف_يكسيبتيونس_كسف_قيمة_خطأ": "dataclass_csv.exceptions.CsvValueError",
}

DATACLASS_CSV_CONSTS = {
}

IMPORT_MODULES = ['dataclass_csv', 'dataclass_csv.dataclass_reader', 'dataclass_csv.dataclass_writer', 'dataclass_csv.decorators', 'dataclass_csv.exceptions', 'dataclass_csv.field_mapper', 'dataclass_csv.header_mapper']
IMPORT_CHECK = r"(?<![\w.])(?:dataclass_csv)\."
IMPORT_STATEMENT = "import " + ", ".join(IMPORT_MODULES)

DATACLASS_CSV_HELP = [
    "# dataclass_csv - مكتبة dataclass_csv للغة APL",
]

_DATACLASS_CSV_TOKEN = re.compile(
    r"(?P<dot>\.)?"
    r"(?P<word>(?!\d)[\w\u064B-\u065F\u0670]+)"
    r"(?P<open>\s*\()?"
)

USER_NAMES = set()


def _dataclass_csv_replace(match):
    dot = match.group("dot")
    word = match.group("word")
    open_paren = match.group("open")
    if word in USER_NAMES:
        return match.group(0)
    if dot:
        return match.group(0)
    if word in DATACLASS_CSV_CONSTS:
        return DATACLASS_CSV_CONSTS[word]
    if word in DATACLASS_CSV_FUNCS:
        return DATACLASS_CSV_FUNCS[word] + (open_paren or "")
    return match.group(0)


def DATACLASS_CSV_SUBSTITUTE(text):
    """يترجم كلمات المكتبة في نص واحد ويُرجع المترجم."""
    if not text:
        return text
    return _DATACLASS_CSV_TOKEN.sub(_dataclass_csv_replace, text)
