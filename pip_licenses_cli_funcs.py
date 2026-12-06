"""مولّد تلقائياً — مكتبة pip_licenses_cli لـ APL.

مكتبة piplicenses للغة APL.

كل الأسماء وُلّدت آلياً من معرّفات الحزمة الحقيقية piplicenses، وتُرجم كل اسم إلى مسار
Python كامل. كل عنصر يشير إلى كائن Python حقيقي في الحزمة.
"""

import re

PIP_LICENSES_CLI_FUNCS = {
    "بيبليسينسيس_اوتبوت_CSV_بريتي_تابل": "piplicenses.output.CSVPrettyTable",
    "بيبليسينسيس_اوتبوت_CSV_بريتي_تابل_جلب_نص": "piplicenses.output.CSVPrettyTable.get_string",
    "بيبليسينسيس_اوتبوت_إنشاء_سوماري_تابل": "piplicenses.output.create_summary_table",
    "بيبليسينسيس_اوتبوت_إنشاء_ليسينسيس_تابل": "piplicenses.output.create_licenses_table",
    "بيبليسينسيس_اوتبوت_بلين_فيرتيكال_تابل": "piplicenses.output.PlainVerticalTable",
    "بيبليسينسيس_اوتبوت_بلين_فيرتيكال_تابل_جلب_نص": "piplicenses.output.PlainVerticalTable.get_string",
    "بيبليسينسيس_اوتبوت_جسون_بريتي_تابل": "piplicenses.output.JsonPrettyTable",
    "بيبليسينسيس_اوتبوت_جسون_بريتي_تابل_جلب_نص": "piplicenses.output.JsonPrettyTable.get_string",
    "بيبليسينسيس_اوتبوت_جسون_بريتي_تابل_فورمات_رو": "piplicenses.output.JsonPrettyTable.format_row",
    "بيبليسينسيس_اوتبوت_جسون_ليسينس_فيندير_تابل": "piplicenses.output.JsonLicenseFinderTable",
    "بيبليسينسيس_اوتبوت_جسون_ليسينس_فيندير_تابل_جلب_نص": "piplicenses.output.JsonLicenseFinderTable.get_string",
    "بيبليسينسيس_اوتبوت_جسون_ليسينس_فيندير_تابل_فورمات_رو": "piplicenses.output.JsonLicenseFinderTable.format_row",
    "بيبليسينسيس_اوتبوت_فاكتوري_ستيليد_تابل_ويث_ارجس": "piplicenses.output.factory_styled_table_with_args",
    "بيبليسينسيس_سبدكس_سبدكس_بارسير": "piplicenses.spdx.SpdxParser",
    "بيبليسينسيس_كلي_إنشاء_اوتبوت_نص": "piplicenses.cli.create_output_string",
    "بيبليسينسيس_كلي_إنشاء_بارسير": "piplicenses.cli.create_parser",
    "بيبليسينسيس_كلي_إنشاء_وارن_نص": "piplicenses.cli.create_warn_string",
    "بيبليسينسيس_كلي_اوتبوت_كولوريد": "piplicenses.cli.output_colored",
    "بيبليسينسيس_كلي_تشويسيس_فروم_ينوم": "piplicenses.cli.choices_from_enum",
    "بيبليسينسيس_كلي_جلب_اوتبوت_فيلدس": "piplicenses.cli.get_output_fields",
    "بيبليسينسيس_كلي_جلب_سورتبي": "piplicenses.cli.get_sortby",
    "بيبليسينسيس_كلي_جلب_قيمة_فروم_ينوم": "piplicenses.cli.get_value_from_enum",
    "بيبليسينسيس_كلي_حمّل_إعداد_فروم_ملف": "piplicenses.cli.load_config_from_file",
    "بيبليسينسيس_كلي_ساف_يف_نيدس": "piplicenses.cli.save_if_needs",
    "بيبليسينسيس_كلي_سيليكت_اكتيون": "piplicenses.cli.SelectAction",
    "بيبليسينسيس_كلي_فورمات_ارج": "piplicenses.cli.FormatArg",
    "بيبليسينسيس_كلي_قيمة_إلى_ينوم_مفتاح": "piplicenses.cli.value_to_enum_key",
    "بيبليسينسيس_كلي_كوستوم_ناميسباك": "piplicenses.cli.CustomNamespace",
    "بيبليسينسيس_كلي_كوستوم_هيلب_فورماتير": "piplicenses.cli.CustomHelpFormatter",
    "بيبليسينسيس_كلي_كومباتيبل_ارجومينت_بارسير": "piplicenses.cli.CompatibleArgumentParser",
    "بيبليسينسيس_كلي_كومباتيبل_ارجومينت_بارسير_بارس_ارجس": "piplicenses.cli.CompatibleArgumentParser.parse_args",
    "بيبليسينسيس_كلي_مين": "piplicenses.cli.main",
    "بيبليسينسيس_كلي_وردير_ارج": "piplicenses.cli.OrderArg",
    "بيبليسينسيس_كلي_ينوم_مفتاح_إلى_قيمة": "piplicenses.cli.enum_key_to_value",
    "بيبليسينسيس_كوليكتور_بارس_ليسينسيس_قائمة": "piplicenses.collector.parse_licenses_list",
    "بيبليسينسيس_كوليكتور_جلب_باكاجيس": "piplicenses.collector.get_packages",
    "بيبليسينسيس_كوليكتور_كاس_ينسينسيتيف_بارتيال_طابق_ضبط_ديف": "piplicenses.collector.case_insensitive_partial_match_set_diff",
    "بيبليسينسيس_كوليكتور_كاس_ينسينسيتيف_بارتيال_طابق_ضبط_ينتيرسيكت": "piplicenses.collector.case_insensitive_partial_match_set_intersect",
    "بيبليسينسيس_كوليكتور_كاس_ينسينسيتيف_ضبط_ديف": "piplicenses.collector.case_insensitive_set_diff",
    "بيبليسينسيس_كوليكتور_كاس_ينسينسيتيف_ضبط_ينتيرسيكت": "piplicenses.collector.case_insensitive_set_intersect",
    "بيبليسينسيس_يرورس_بيب_ليسينسيس_وارنينج": "piplicenses.errors.PipLicensesWarning",
}

PIP_LICENSES_CLI_CONSTS = {
    "بيبليسينسيس_اوتبوت_TYPE_تشيكينج": "piplicenses.output.TYPE_CHECKING",
    "بيبليسينسيس_اوتبوت_ليسينس_ونكنون": "piplicenses.output.LICENSE_UNKNOWN",
    "بيبليسينسيس_كلي_TOML_سيكتيون_NAME": "piplicenses.cli.TOML_SECTION_NAME",
    "بيبليسينسيس_كلي_TYPE_تشيكينج": "piplicenses.cli.TYPE_CHECKING",
    "بيبليسينسيس_كوليكتور_TYPE_تشيكينج": "piplicenses.collector.TYPE_CHECKING",
    "بيبليسينسيس_كونستانتس_TOML_سيكتيون_NAME": "piplicenses.constants.TOML_SECTION_NAME",
}

IMPORT_MODULES = ['piplicenses', 'piplicenses.cli', 'piplicenses.collector', 'piplicenses.constants', 'piplicenses.errors', 'piplicenses.output', 'piplicenses.spdx']
IMPORT_CHECK = r"(?<![\w.])(?:piplicenses)\."
IMPORT_STATEMENT = "import " + ", ".join(IMPORT_MODULES)

PIP_LICENSES_CLI_HELP = [
    "# pip_licenses_cli - مكتبة piplicenses للغة APL",
]

_PIP_LICENSES_CLI_TOKEN = re.compile(
    r"(?P<dot>\.)?"
    r"(?P<word>(?!\d)[\w\u064B-\u065F\u0670]+)"
    r"(?P<open>\s*\()?"
)

USER_NAMES = set()


def _pip_licenses_cli_replace(match):
    dot = match.group("dot")
    word = match.group("word")
    open_paren = match.group("open")
    if word in USER_NAMES:
        return match.group(0)
    if dot:
        return match.group(0)
    if word in PIP_LICENSES_CLI_CONSTS:
        return PIP_LICENSES_CLI_CONSTS[word]
    if word in PIP_LICENSES_CLI_FUNCS:
        return PIP_LICENSES_CLI_FUNCS[word] + (open_paren or "")
    return match.group(0)


def PIP_LICENSES_CLI_SUBSTITUTE(text):
    """يترجم كلمات المكتبة في نص واحد ويُرجع المترجم."""
    if not text:
        return text
    return _PIP_LICENSES_CLI_TOKEN.sub(_pip_licenses_cli_replace, text)
