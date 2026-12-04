"""مولّد تلقائياً — مكتبة html_for_docx لـ APL.

مكتبة html4docx للغة APL.

كل الأسماء وُلّدت آلياً من معرّفات الحزمة الحقيقية html4docx، وتُرجم كل اسم إلى مسار
Python كامل. كل عنصر يشير إلى كائن Python حقيقي في الحزمة.
"""

import re

HTML_FOR_DOCX_FUNCS = {
    "هتمل_4_دوكس_ريساورسيس_بلوكيد_ريساورك_خطأ": "html4docx.resources.BlockedResourceError",
    "هتمل_4_دوكس_ريساورسيس_ريساورك_بوليسي": "html4docx.resources.ResourcePolicy",
    "هتمل_4_دوكس_ريساورسيس_ريساورك_بوليسي_فروم_خيارات": "html4docx.resources.ResourcePolicy.from_options",
    "هتمل_4_دوكس_ريساورسيس_فيتش_ريساورك_بايتات": "html4docx.resources.fetch_resource_bytes",
    "هتمل_4_دوكس_ريساورسيس_فيتش_يكستيرنال_كس": "html4docx.resources.fetch_external_css",
    "هتمل_4_دوكس_ريساورسيس_فيتش_يماج": "html4docx.resources.fetch_image",
    "هتمل_4_دوكس_ريساورسيس_فيتش_يماج_بيانات": "html4docx.resources.fetch_image_data",
    "هتمل_4_دوكس_كس_بارسير_CSS_بارسير": "html4docx.css_parser.CSSParser",
    "هتمل_4_دوكس_كس_بارسير_CSS_بارسير_أضف_ينلين_ستيليس": "html4docx.css_parser.CSSParser.add_inline_styles",
    "هتمل_4_دوكس_كس_بارسير_CSS_بارسير_احذف_ينلين_ستيليس": "html4docx.css_parser.CSSParser.remove_inline_styles",
    "هتمل_4_دوكس_كس_بارسير_CSS_بارسير_امسح": "html4docx.css_parser.CSSParser.clear",
    "هتمل_4_دوكس_كس_بارسير_CSS_بارسير_امسح_وسيد_يليمينتس": "html4docx.css_parser.CSSParser.clear_used_elements",
    "هتمل_4_دوكس_كس_بارسير_CSS_بارسير_بارس_كس": "html4docx.css_parser.CSSParser.parse_css",
    "هتمل_4_دوكس_كس_بارسير_CSS_بارسير_جلب_ستيليس_فور_يليمينت": "html4docx.css_parser.CSSParser.get_styles_for_element",
    "هتمل_4_دوكس_كس_بارسير_CSS_بارسير_جلب_ستيليس_فور_يليمينت_ويث_يمبورتانت": "html4docx.css_parser.CSSParser.get_styles_for_element_with_important",
    "هتمل_4_دوكس_كس_بارسير_CSS_بارسير_مارك_يليمينت_وسيد": "html4docx.css_parser.CSSParser.mark_element_used",
    "هتمل_4_دوكس_كس_بارسير_CSS_بارسير_يملك_روليس": "html4docx.css_parser.CSSParser.has_rules",
    "هتمل_4_دوكس_كس_بارسير_CSS_بارسير_يملك_روليس_فور_يليمينت": "html4docx.css_parser.CSSParser.has_rules_for_element",
    "هتمل_4_دوكس_كولورس_كولور": "html4docx.colors.Color",
    "هتمل_4_دوكس_كونستانتس_افتراضي_بورديرس": "html4docx.constants.default_borders",
    "هتمل_4_دوكس_ميتاداتا_ميتاداتا": "html4docx.metadata.Metadata",
    "هتمل_4_دوكس_ميتاداتا_ميتاداتا_جلب_ميتاداتا": "html4docx.metadata.Metadata.get_metadata",
    "هتمل_4_دوكس_ميتاداتا_ميتاداتا_ضبط_ميتاداتا": "html4docx.metadata.Metadata.set_metadata",
    "هتمل_4_دوكس_ه_4_د_هتمل_إلى_دوكس": "html4docx.h4d.HtmlToDocx",
    "هتمل_4_دوكس_ه_4_د_هتمل_إلى_دوكس_أضف_بوكمارك": "html4docx.h4d.HtmlToDocx.add_bookmark",
    "هتمل_4_دوكس_ه_4_د_هتمل_إلى_دوكس_أضف_ستيليس_إلى_تابل_سيل": "html4docx.h4d.HtmlToDocx.add_styles_to_table_cell",
    "هتمل_4_دوكس_ه_4_د_هتمل_إلى_دوكس_أضف_ستيليس_إلى_شغّل": "html4docx.h4d.HtmlToDocx.add_styles_to_run",
    "هتمل_4_دوكس_ه_4_د_هتمل_إلى_دوكس_أضف_نص_اليجن_ور_مارجين_إلى": "html4docx.h4d.HtmlToDocx.add_text_align_or_margin_to",
    "هتمل_4_دوكس_ه_4_د_هتمل_إلى_دوكس_أضف_هتمل_إلى_دوكومينت": "html4docx.h4d.HtmlToDocx.add_html_to_document",
    "هتمل_4_دوكس_ه_4_د_هتمل_إلى_دوكس_أضف_هتمل_إلى_سيل": "html4docx.h4d.HtmlToDocx.add_html_to_cell",
    "هتمل_4_دوكس_ه_4_د_هتمل_إلى_دوكس_أضف_يماج_إلى_سيل": "html4docx.h4d.HtmlToDocx.add_image_to_cell",
    "هتمل_4_دوكس_ه_4_د_هتمل_إلى_دوكس_ابلي_ستيل_إلى_باراجراف": "html4docx.h4d.HtmlToDocx.apply_style_to_paragraph",
    "هتمل_4_دوكس_ه_4_د_هتمل_إلى_دوكس_ابلي_ستيل_إلى_شغّل": "html4docx.h4d.HtmlToDocx.apply_style_to_run",
    "هتمل_4_دوكس_ه_4_د_هتمل_إلى_دوكس_ابلي_ستيليس_إلى_باراجراف": "html4docx.h4d.HtmlToDocx.apply_styles_to_paragraph",
    "هتمل_4_دوكس_ه_4_د_هتمل_إلى_دوكس_ابلي_ستيليس_إلى_شغّل": "html4docx.h4d.HtmlToDocx.apply_styles_to_run",
    "هتمل_4_دوكس_ه_4_د_هتمل_إلى_دوكس_ابلي_ينلين_ستيليس_إلى_شغّل": "html4docx.h4d.HtmlToDocx.apply_inline_styles_to_run",
    "هتمل_4_دوكس_ه_4_د_هتمل_إلى_دوكس_انسخ_سيتينجس_فروم": "html4docx.h4d.HtmlToDocx.copy_settings_from",
    "هتمل_4_دوكس_ه_4_د_هتمل_إلى_دوكس_بارس_هتمل_ملف": "html4docx.h4d.HtmlToDocx.parse_html_file",
    "هتمل_4_دوكس_ه_4_د_هتمل_إلى_دوكس_بارس_هتمل_نص": "html4docx.h4d.HtmlToDocx.parse_html_string",
    "هتمل_4_دوكس_ه_4_د_هتمل_إلى_دوكس_بارس_ينلين_ستيليس": "html4docx.h4d.HtmlToDocx.parse_inline_styles",
    "هتمل_4_دوكس_ه_4_د_هتمل_إلى_دوكس_جلب_تابل_ديمينسيونس": "html4docx.h4d.HtmlToDocx.get_table_dimensions",
    "هتمل_4_دوكس_ه_4_د_هتمل_إلى_دوكس_جلب_تابل_روس": "html4docx.h4d.HtmlToDocx.get_table_rows",
    "هتمل_4_دوكس_ه_4_د_هتمل_إلى_دوكس_جلب_تابل_كولومنس": "html4docx.h4d.HtmlToDocx.get_table_columns",
    "هتمل_4_دوكس_ه_4_د_هتمل_إلى_دوكس_جلب_تابليس": "html4docx.h4d.HtmlToDocx.get_tables",
    "هتمل_4_دوكس_ه_4_د_هتمل_إلى_دوكس_جلب_سيل_هتمل": "html4docx.h4d.HtmlToDocx.get_cell_html",
    "هتمل_4_دوكس_ه_4_د_هتمل_إلى_دوكس_جلب_كلمة_ستيل_فور_يليمينت": "html4docx.h4d.HtmlToDocx.get_word_style_for_element",
    "هتمل_4_دوكس_ه_4_د_هتمل_إلى_دوكس_ساف": "html4docx.h4d.HtmlToDocx.save",
    "هتمل_4_دوكس_ه_4_د_هتمل_إلى_دوكس_شغّل_بروسيس": "html4docx.h4d.HtmlToDocx.run_process",
    "هتمل_4_دوكس_ه_4_د_هتمل_إلى_دوكس_ضبط_سيل_باكجراوند": "html4docx.h4d.HtmlToDocx.set_cell_background",
    "هتمل_4_دوكس_ه_4_د_هتمل_إلى_دوكس_ضبط_سيل_بورديرس": "html4docx.h4d.HtmlToDocx.set_cell_borders",
    "هتمل_4_دوكس_ه_4_د_هتمل_إلى_دوكس_ضبط_ينيتيال_اترس": "html4docx.h4d.HtmlToDocx.set_initial_attrs",
    "هتمل_4_دوكس_ه_4_د_هتمل_إلى_دوكس_هاندل_بيانات": "html4docx.h4d.HtmlToDocx.handle_data",
    "هتمل_4_دوكس_ه_4_د_هتمل_إلى_دوكس_هاندل_تابل": "html4docx.h4d.HtmlToDocx.handle_table",
    "هتمل_4_دوكس_ه_4_د_هتمل_إلى_دوكس_هاندل_ديف": "html4docx.h4d.HtmlToDocx.handle_div",
    "هتمل_4_دوكس_ه_4_د_هتمل_إلى_دوكس_هاندل_ستارتاج": "html4docx.h4d.HtmlToDocx.handle_starttag",
    "هتمل_4_دوكس_ه_4_د_هتمل_إلى_دوكس_هاندل_كوستوم_تاج_ستيليس": "html4docx.h4d.HtmlToDocx.handle_custom_tag_styles",
    "هتمل_4_دوكس_ه_4_د_هتمل_إلى_دوكس_هاندل_كومينت": "html4docx.h4d.HtmlToDocx.handle_comment",
    "هتمل_4_دوكس_ه_4_د_هتمل_إلى_دوكس_هاندل_لي": "html4docx.h4d.HtmlToDocx.handle_li",
    "هتمل_4_دوكس_ه_4_د_هتمل_إلى_دوكس_هاندل_لينك": "html4docx.h4d.HtmlToDocx.handle_link",
    "هتمل_4_دوكس_ه_4_د_هتمل_إلى_دوكس_هاندل_مارك": "html4docx.h4d.HtmlToDocx.handle_mark",
    "هتمل_4_دوكس_ه_4_د_هتمل_إلى_دوكس_هاندل_هر": "html4docx.h4d.HtmlToDocx.handle_hr",
    "هتمل_4_دوكس_ه_4_د_هتمل_إلى_دوكس_هاندل_يمج": "html4docx.h4d.HtmlToDocx.handle_img",
    "هتمل_4_دوكس_ه_4_د_هتمل_إلى_دوكس_هاندل_يندتاج": "html4docx.h4d.HtmlToDocx.handle_endtag",
    "هتمل_4_دوكس_ه_4_د_هتمل_إلى_دوكس_يجنور_نيستيد_تابليس": "html4docx.h4d.HtmlToDocx.ignore_nested_tables",
    "هتمل_4_دوكس_وتيلس_أضف_بكس": "html4docx.utils.add_px",
    "هتمل_4_دوكس_وتيلس_احذف_آخر_وكورينك": "html4docx.utils.remove_last_occurence",
    "هتمل_4_دوكس_وتيلس_احذف_باراجراف": "html4docx.utils.delete_paragraph",
    "هتمل_4_دوكس_وتيلس_احذف_وهيتيسباك": "html4docx.utils.remove_whitespace",
    "هتمل_4_دوكس_وتيلس_احذف_يمبورتانت_فروم_ستيل": "html4docx.utils.remove_important_from_style",
    "هتمل_4_دوكس_وتيلس_ادابت_فونت_حجم": "html4docx.utils.adapt_font_size",
    "هتمل_4_دوكس_وتيلس_بارس_قاموس_نص": "html4docx.utils.parse_dict_string",
    "هتمل_4_دوكس_وتيلس_بارس_كولور": "html4docx.utils.parse_color",
    "هتمل_4_دوكس_وتيلس_بارس_نص_ديكوراتيون": "html4docx.utils.parse_text_decoration",
    "هتمل_4_دوكس_وتيلس_بارس_ينلين_ستيليس": "html4docx.utils.parse_inline_styles",
    "هتمل_4_دوكس_وتيلس_تشيك_ستيل_يكسيستس": "html4docx.utils.check_style_exists",
    "هتمل_4_دوكس_وتيلس_جلب_فيلينام_فروم_ورل": "html4docx.utils.get_filename_from_url",
    "هتمل_4_دوكس_وتيلس_جلب_يماج_اليجنمينت": "html4docx.utils.get_image_alignment",
    "هتمل_4_دوكس_وتيلس_رجب_إلى_هيكس": "html4docx.utils.rgb_to_hex",
    "هتمل_4_دوكس_وتيلس_ساف_صحيح": "html4docx.utils.safe_int",
    "هتمل_4_دوكس_وتيلس_قاموس_إلى_ستيل_نص": "html4docx.utils.dict_to_style_string",
    "هتمل_4_دوكس_وتيلس_نورماليز_رجب_سباسيس": "html4docx.utils.normalize_rgb_spaces",
    "هتمل_4_دوكس_وتيلس_هل_كولور": "html4docx.utils.is_color",
    "هتمل_4_دوكس_وتيلس_هل_ورل": "html4docx.utils.is_url",
    "هتمل_4_دوكس_وتيلس_ونيت_كونفيرتير": "html4docx.utils.unit_converter",
    "هتمل_4_دوكس_وتيلس_يماج_اليجنمينت": "html4docx.utils.ImageAlignment",
}

HTML_FOR_DOCX_CONSTS = {
    "هتمل_4_دوكس_كونستانتس_LIST_يندينت": "html4docx.constants.LIST_INDENT",
    "هتمل_4_دوكس_كونستانتس_MAX_يندينت": "html4docx.constants.MAX_INDENT",
    "هتمل_4_دوكس_كونستانتس_افتراضي_MAX_ريساورك_BYTES": "html4docx.constants.DEFAULT_MAX_RESOURCE_BYTES",
    "هتمل_4_دوكس_كونستانتس_افتراضي_باراجراف_STYLE": "html4docx.constants.DEFAULT_PARAGRAPH_STYLE",
    "هتمل_4_دوكس_كونستانتس_افتراضي_بوردير_COLOR": "html4docx.constants.DEFAULT_BORDER_COLOR",
    "هتمل_4_دوكس_كونستانتس_افتراضي_بوردير_SIZE": "html4docx.constants.DEFAULT_BORDER_SIZE",
    "هتمل_4_دوكس_كونستانتس_افتراضي_بوردير_STYLE": "html4docx.constants.DEFAULT_BORDER_STYLE",
    "هتمل_4_دوكس_كونستانتس_يندينت": "html4docx.constants.INDENT",
    "هتمل_4_دوكس_وتيلس_HTML_وهيتيسباك": "html4docx.utils.HTML_WHITESPACE",
}

IMPORT_MODULES = ['html4docx', 'html4docx.colors', 'html4docx.constants', 'html4docx.css_parser', 'html4docx.h4d', 'html4docx.metadata', 'html4docx.resources', 'html4docx.utils']
IMPORT_CHECK = r"(?<![\w.])(?:html4docx)\."
IMPORT_STATEMENT = "import " + ", ".join(IMPORT_MODULES)

HTML_FOR_DOCX_HELP = [
    "# html_for_docx - مكتبة html4docx للغة APL",
]

_HTML_FOR_DOCX_TOKEN = re.compile(
    r"(?P<dot>\.)?"
    r"(?P<word>(?!\d)[\w\u064B-\u065F\u0670]+)"
    r"(?P<open>\s*\()?"
)

USER_NAMES = set()


def _html_for_docx_replace(match):
    dot = match.group("dot")
    word = match.group("word")
    open_paren = match.group("open")
    if word in USER_NAMES:
        return match.group(0)
    if dot:
        return match.group(0)
    if word in HTML_FOR_DOCX_CONSTS:
        return HTML_FOR_DOCX_CONSTS[word]
    if word in HTML_FOR_DOCX_FUNCS:
        return HTML_FOR_DOCX_FUNCS[word] + (open_paren or "")
    return match.group(0)


def HTML_FOR_DOCX_SUBSTITUTE(text):
    """يترجم كلمات المكتبة في نص واحد ويُرجع المترجم."""
    if not text:
        return text
    return _HTML_FOR_DOCX_TOKEN.sub(_html_for_docx_replace, text)
