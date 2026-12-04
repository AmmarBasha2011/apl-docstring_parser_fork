"""مولّد تلقائياً — مكتبة docstring_parser_fork لـ APL.

مكتبة docstring_parser للغة APL.

كل الأسماء وُلّدت آلياً من معرّفات الحزمة الحقيقية docstring_parser، وتُرجم كل اسم إلى مسار
Python كامل. كل عنصر يشير إلى كائن Python حقيقي في الحزمة.
"""

import re

DOCSTRING_PARSER_FORK_FUNCS = {
    "دوكسترينج_بارسير_اتردوك_أضف_اتريبوت_دوكسترينجس": "docstring_parser.attrdoc.add_attribute_docstrings",
    "دوكسترينج_بارسير_اتردوك_اتريبوت_دوكسترينجس": "docstring_parser.attrdoc.AttributeDocstrings",
    "دوكسترينج_بارسير_اتردوك_اتريبوت_دوكسترينجس_جلب_اتر_دوكس": "docstring_parser.attrdoc.AttributeDocstrings.get_attr_docs",
    "دوكسترينج_بارسير_اتردوك_اتريبوت_دوكسترينجس_فيسيت": "docstring_parser.attrdoc.AttributeDocstrings.visit",
    "دوكسترينج_بارسير_اتردوك_است_جلب_اتريبوت": "docstring_parser.attrdoc.ast_get_attribute",
    "دوكسترينج_بارسير_اتردوك_است_جلب_كونستانت_قيمة": "docstring_parser.attrdoc.ast_get_constant_value",
    "دوكسترينج_بارسير_اتردوك_است_هل_ليتيرال_نص": "docstring_parser.attrdoc.ast_is_literal_str",
    "دوكسترينج_بارسير_اتردوك_است_ونبارس": "docstring_parser.attrdoc.ast_unparse",
    "دوكسترينج_بارسير_بارسير_بارس": "docstring_parser.parser.parse",
    "دوكسترينج_بارسير_بارسير_بارس_فروم_وبجيكت": "docstring_parser.parser.parse_from_object",
    "دوكسترينج_بارسير_بارسير_كومبوس": "docstring_parser.parser.compose",
    "دوكسترينج_بارسير_جوجل_بارس": "docstring_parser.google.parse",
    "دوكسترينج_بارسير_جوجل_جوجل_بارسير": "docstring_parser.google.GoogleParser",
    "دوكسترينج_بارسير_جوجل_جوجل_بارسير_أضف_سيكتيون": "docstring_parser.google.GoogleParser.add_section",
    "دوكسترينج_بارسير_جوجل_جوجل_بارسير_بارس": "docstring_parser.google.GoogleParser.parse",
    "دوكسترينج_بارسير_جوجل_سيكتيون": "docstring_parser.google.Section",
    "دوكسترينج_بارسير_جوجل_سيكتيون_نوع": "docstring_parser.google.SectionType",
    "دوكسترينج_بارسير_جوجل_كومبوس": "docstring_parser.google.compose",
    "دوكسترينج_بارسير_ريست_اتر_بارسير_اتريبوت": "docstring_parser.rest_attr_parser.Attribute",
    "دوكسترينج_بارسير_ريست_اتر_بارسير_بارس_اتريبوت_بلوك": "docstring_parser.rest_attr_parser.parse_attribute_block",
    "دوكسترينج_بارسير_ريست_اتر_بارسير_بارس_اتريبوتيس": "docstring_parser.rest_attr_parser.parse_attributes",
    "دوكسترينج_بارسير_ريست_بارس": "docstring_parser.rest.parse",
    "دوكسترينج_بارسير_ريست_كومبوس": "docstring_parser.rest.compose",
    "دوكسترينج_بارسير_كومون_بارس_خطأ": "docstring_parser.common.ParseError",
    "دوكسترينج_بارسير_كومون_دوكسترينج": "docstring_parser.common.Docstring",
    "دوكسترينج_بارسير_كومون_دوكسترينج_اتر": "docstring_parser.common.DocstringAttr",
    "دوكسترينج_بارسير_كومون_دوكسترينج_بارام": "docstring_parser.common.DocstringParam",
    "دوكسترينج_بارسير_كومون_دوكسترينج_ديبريكاتيد": "docstring_parser.common.DocstringDeprecated",
    "دوكسترينج_بارسير_كومون_دوكسترينج_ريتورنس": "docstring_parser.common.DocstringReturns",
    "دوكسترينج_بارسير_كومون_دوكسترينج_ريسيس": "docstring_parser.common.DocstringRaises",
    "دوكسترينج_بارسير_كومون_دوكسترينج_ستيل": "docstring_parser.common.DocstringStyle",
    "دوكسترينج_بارسير_كومون_دوكسترينج_ميتا": "docstring_parser.common.DocstringMeta",
    "دوكسترينج_بارسير_كومون_دوكسترينج_يكسامبل": "docstring_parser.common.DocstringExample",
    "دوكسترينج_بارسير_كومون_دوكسترينج_يلدس": "docstring_parser.common.DocstringYields",
    "دوكسترينج_بارسير_كومون_رينديرينج_ستيل": "docstring_parser.common.RenderingStyle",
    "دوكسترينج_بارسير_نومبيدوك_اتر_سيكتيون": "docstring_parser.numpydoc.AttrSection",
    "دوكسترينج_بارسير_نومبيدوك_بارام_سيكتيون": "docstring_parser.numpydoc.ParamSection",
    "دوكسترينج_بارسير_نومبيدوك_بارس": "docstring_parser.numpydoc.parse",
    "دوكسترينج_بارسير_نومبيدوك_ديبريكاتيون_سيكتيون": "docstring_parser.numpydoc.DeprecationSection",
    "دوكسترينج_بارسير_نومبيدوك_ديبريكاتيون_سيكتيون_بارس": "docstring_parser.numpydoc.DeprecationSection.parse",
    "دوكسترينج_بارسير_نومبيدوك_ريتورنس_سيكتيون": "docstring_parser.numpydoc.ReturnsSection",
    "دوكسترينج_بارسير_نومبيدوك_ريسيس_سيكتيون": "docstring_parser.numpydoc.RaisesSection",
    "دوكسترينج_بارسير_نومبيدوك_سيكتيون": "docstring_parser.numpydoc.Section",
    "دوكسترينج_بارسير_نومبيدوك_سيكتيون_بارس": "docstring_parser.numpydoc.Section.parse",
    "دوكسترينج_بارسير_نومبيدوك_كومبوس": "docstring_parser.numpydoc.compose",
    "دوكسترينج_بارسير_نومبيدوك_نومبيدوك_بارسير": "docstring_parser.numpydoc.NumpydocParser",
    "دوكسترينج_بارسير_نومبيدوك_نومبيدوك_بارسير_أضف_سيكتيون": "docstring_parser.numpydoc.NumpydocParser.add_section",
    "دوكسترينج_بارسير_نومبيدوك_نومبيدوك_بارسير_بارس": "docstring_parser.numpydoc.NumpydocParser.parse",
    "دوكسترينج_بارسير_نومبيدوك_يكسامبليس_سيكتيون": "docstring_parser.numpydoc.ExamplesSection",
    "دوكسترينج_بارسير_نومبيدوك_يكسامبليس_سيكتيون_بارس": "docstring_parser.numpydoc.ExamplesSection.parse",
    "دوكسترينج_بارسير_نومبيدوك_يلدس_سيكتيون": "docstring_parser.numpydoc.YieldsSection",
    "دوكسترينج_بارسير_وتيل_كومبين_دوكسترينجس": "docstring_parser.util.combine_docstrings",
    "دوكسترينج_بارسير_يبيدوك_بارس": "docstring_parser.epydoc.parse",
    "دوكسترينج_بارسير_يبيدوك_كومبوس": "docstring_parser.epydoc.compose",
}

DOCSTRING_PARSER_FORK_CONSTS = {
    "دوكسترينج_بارسير_جوجل_سيكتيون_نوع_سينجولار": "docstring_parser.google.SectionType.SINGULAR",
    "دوكسترينج_بارسير_جوجل_سيكتيون_نوع_سينجولار_OR_مولتيبل": "docstring_parser.google.SectionType.SINGULAR_OR_MULTIPLE",
    "دوكسترينج_بارسير_جوجل_سيكتيون_نوع_مولتيبل": "docstring_parser.google.SectionType.MULTIPLE",
}

IMPORT_MODULES = ['docstring_parser', 'docstring_parser.attrdoc', 'docstring_parser.common', 'docstring_parser.epydoc', 'docstring_parser.google', 'docstring_parser.numpydoc', 'docstring_parser.parser', 'docstring_parser.rest', 'docstring_parser.rest_attr_parser', 'docstring_parser.util']
IMPORT_CHECK = r"(?<![\w.])(?:docstring_parser)\."
IMPORT_STATEMENT = "import " + ", ".join(IMPORT_MODULES)

DOCSTRING_PARSER_FORK_HELP = [
    "# docstring_parser_fork - مكتبة docstring_parser للغة APL",
]

_DOCSTRING_PARSER_FORK_TOKEN = re.compile(
    r"(?P<dot>\.)?"
    r"(?P<word>(?!\d)[\w\u064B-\u065F\u0670]+)"
    r"(?P<open>\s*\()?"
)

USER_NAMES = set()


def _docstring_parser_fork_replace(match):
    dot = match.group("dot")
    word = match.group("word")
    open_paren = match.group("open")
    if word in USER_NAMES:
        return match.group(0)
    if dot:
        return match.group(0)
    if word in DOCSTRING_PARSER_FORK_CONSTS:
        return DOCSTRING_PARSER_FORK_CONSTS[word]
    if word in DOCSTRING_PARSER_FORK_FUNCS:
        return DOCSTRING_PARSER_FORK_FUNCS[word] + (open_paren or "")
    return match.group(0)


def DOCSTRING_PARSER_FORK_SUBSTITUTE(text):
    """يترجم كلمات المكتبة في نص واحد ويُرجع المترجم."""
    if not text:
        return text
    return _DOCSTRING_PARSER_FORK_TOKEN.sub(_docstring_parser_fork_replace, text)
