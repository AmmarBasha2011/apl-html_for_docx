# مكتبة html_for_docx للغة APL

مكتبة html4docx للغة APL. كلمات عربية للغة APL تلف حزمة Python الحقيقية `html4docx`.

## التثبيت

```
عمار مكتبة تحميل html_for_docx
```

أو من داخل مشروعك:

```apl
استورد html4docx
```

## الاستخدام

المكتبة بتلف حزمة Python اسمها `html4docx`، فلازم تكون متسطبة:

```
pip install html-for-docx
```

## الكلمات اللي بتضيفها

**94 عنصراً عربياً** (الدوال: 85، الثوابت: 9).

| الكلمة | تقابل في Python | النوع |
|---|---|---|
| `هتمل_4_دوكس_ريساورسيس_بلوكيد_ريساورك_خطأ` | `html4docx.resources.BlockedResourceError` | دالة |
| `هتمل_4_دوكس_ريساورسيس_ريساورك_بوليسي` | `html4docx.resources.ResourcePolicy` | دالة |
| `هتمل_4_دوكس_ريساورسيس_ريساورك_بوليسي_فروم_خيارات` | `html4docx.resources.ResourcePolicy.from_options` | دالة |
| `هتمل_4_دوكس_ريساورسيس_فيتش_ريساورك_بايتات` | `html4docx.resources.fetch_resource_bytes` | دالة |
| `هتمل_4_دوكس_ريساورسيس_فيتش_يكستيرنال_كس` | `html4docx.resources.fetch_external_css` | دالة |
| `هتمل_4_دوكس_ريساورسيس_فيتش_يماج` | `html4docx.resources.fetch_image` | دالة |
| `هتمل_4_دوكس_ريساورسيس_فيتش_يماج_بيانات` | `html4docx.resources.fetch_image_data` | دالة |
| `هتمل_4_دوكس_كس_بارسير_CSS_بارسير` | `html4docx.css_parser.CSSParser` | دالة |
| `هتمل_4_دوكس_كس_بارسير_CSS_بارسير_أضف_ينلين_ستيليس` | `html4docx.css_parser.CSSParser.add_inline_styles` | دالة |
| `هتمل_4_دوكس_كس_بارسير_CSS_بارسير_احذف_ينلين_ستيليس` | `html4docx.css_parser.CSSParser.remove_inline_styles` | دالة |
| `هتمل_4_دوكس_كس_بارسير_CSS_بارسير_امسح` | `html4docx.css_parser.CSSParser.clear` | دالة |
| `هتمل_4_دوكس_كس_بارسير_CSS_بارسير_امسح_وسيد_يليمينتس` | `html4docx.css_parser.CSSParser.clear_used_elements` | دالة |
| `هتمل_4_دوكس_كس_بارسير_CSS_بارسير_بارس_كس` | `html4docx.css_parser.CSSParser.parse_css` | دالة |
| `هتمل_4_دوكس_كس_بارسير_CSS_بارسير_جلب_ستيليس_فور_يليمينت` | `html4docx.css_parser.CSSParser.get_styles_for_element` | دالة |
| `هتمل_4_دوكس_كس_بارسير_CSS_بارسير_جلب_ستيليس_فور_يليمينت_ويث_يمبورتانت` | `html4docx.css_parser.CSSParser.get_styles_for_element_with_important` | دالة |
| `هتمل_4_دوكس_كس_بارسير_CSS_بارسير_مارك_يليمينت_وسيد` | `html4docx.css_parser.CSSParser.mark_element_used` | دالة |
| `هتمل_4_دوكس_كس_بارسير_CSS_بارسير_يملك_روليس` | `html4docx.css_parser.CSSParser.has_rules` | دالة |
| `هتمل_4_دوكس_كس_بارسير_CSS_بارسير_يملك_روليس_فور_يليمينت` | `html4docx.css_parser.CSSParser.has_rules_for_element` | دالة |
| `هتمل_4_دوكس_كولورس_كولور` | `html4docx.colors.Color` | دالة |
| `هتمل_4_دوكس_كونستانتس_افتراضي_بورديرس` | `html4docx.constants.default_borders` | دالة |
| `هتمل_4_دوكس_ميتاداتا_ميتاداتا` | `html4docx.metadata.Metadata` | دالة |
| `هتمل_4_دوكس_ميتاداتا_ميتاداتا_جلب_ميتاداتا` | `html4docx.metadata.Metadata.get_metadata` | دالة |
| `هتمل_4_دوكس_ميتاداتا_ميتاداتا_ضبط_ميتاداتا` | `html4docx.metadata.Metadata.set_metadata` | دالة |
| `هتمل_4_دوكس_ه_4_د_هتمل_إلى_دوكس` | `html4docx.h4d.HtmlToDocx` | دالة |
| `هتمل_4_دوكس_ه_4_د_هتمل_إلى_دوكس_أضف_بوكمارك` | `html4docx.h4d.HtmlToDocx.add_bookmark` | دالة |
| `هتمل_4_دوكس_ه_4_د_هتمل_إلى_دوكس_أضف_ستيليس_إلى_تابل_سيل` | `html4docx.h4d.HtmlToDocx.add_styles_to_table_cell` | دالة |
| `هتمل_4_دوكس_ه_4_د_هتمل_إلى_دوكس_أضف_ستيليس_إلى_شغّل` | `html4docx.h4d.HtmlToDocx.add_styles_to_run` | دالة |
| `هتمل_4_دوكس_ه_4_د_هتمل_إلى_دوكس_أضف_نص_اليجن_ور_مارجين_إلى` | `html4docx.h4d.HtmlToDocx.add_text_align_or_margin_to` | دالة |
| `هتمل_4_دوكس_ه_4_د_هتمل_إلى_دوكس_أضف_هتمل_إلى_دوكومينت` | `html4docx.h4d.HtmlToDocx.add_html_to_document` | دالة |
| `هتمل_4_دوكس_ه_4_د_هتمل_إلى_دوكس_أضف_هتمل_إلى_سيل` | `html4docx.h4d.HtmlToDocx.add_html_to_cell` | دالة |
| `هتمل_4_دوكس_ه_4_د_هتمل_إلى_دوكس_أضف_يماج_إلى_سيل` | `html4docx.h4d.HtmlToDocx.add_image_to_cell` | دالة |
| `هتمل_4_دوكس_ه_4_د_هتمل_إلى_دوكس_ابلي_ستيل_إلى_باراجراف` | `html4docx.h4d.HtmlToDocx.apply_style_to_paragraph` | دالة |
| `هتمل_4_دوكس_ه_4_د_هتمل_إلى_دوكس_ابلي_ستيل_إلى_شغّل` | `html4docx.h4d.HtmlToDocx.apply_style_to_run` | دالة |
| `هتمل_4_دوكس_ه_4_د_هتمل_إلى_دوكس_ابلي_ستيليس_إلى_باراجراف` | `html4docx.h4d.HtmlToDocx.apply_styles_to_paragraph` | دالة |
| `هتمل_4_دوكس_ه_4_د_هتمل_إلى_دوكس_ابلي_ستيليس_إلى_شغّل` | `html4docx.h4d.HtmlToDocx.apply_styles_to_run` | دالة |
| `هتمل_4_دوكس_ه_4_د_هتمل_إلى_دوكس_ابلي_ينلين_ستيليس_إلى_شغّل` | `html4docx.h4d.HtmlToDocx.apply_inline_styles_to_run` | دالة |
| `هتمل_4_دوكس_ه_4_د_هتمل_إلى_دوكس_انسخ_سيتينجس_فروم` | `html4docx.h4d.HtmlToDocx.copy_settings_from` | دالة |
| `هتمل_4_دوكس_ه_4_د_هتمل_إلى_دوكس_بارس_هتمل_ملف` | `html4docx.h4d.HtmlToDocx.parse_html_file` | دالة |
| `هتمل_4_دوكس_ه_4_د_هتمل_إلى_دوكس_بارس_هتمل_نص` | `html4docx.h4d.HtmlToDocx.parse_html_string` | دالة |
| `هتمل_4_دوكس_ه_4_د_هتمل_إلى_دوكس_بارس_ينلين_ستيليس` | `html4docx.h4d.HtmlToDocx.parse_inline_styles` | دالة |
| `هتمل_4_دوكس_ه_4_د_هتمل_إلى_دوكس_جلب_تابل_ديمينسيونس` | `html4docx.h4d.HtmlToDocx.get_table_dimensions` | دالة |
| `هتمل_4_دوكس_ه_4_د_هتمل_إلى_دوكس_جلب_تابل_روس` | `html4docx.h4d.HtmlToDocx.get_table_rows` | دالة |
| `هتمل_4_دوكس_ه_4_د_هتمل_إلى_دوكس_جلب_تابل_كولومنس` | `html4docx.h4d.HtmlToDocx.get_table_columns` | دالة |
| `هتمل_4_دوكس_ه_4_د_هتمل_إلى_دوكس_جلب_تابليس` | `html4docx.h4d.HtmlToDocx.get_tables` | دالة |
| `هتمل_4_دوكس_ه_4_د_هتمل_إلى_دوكس_جلب_سيل_هتمل` | `html4docx.h4d.HtmlToDocx.get_cell_html` | دالة |
| `هتمل_4_دوكس_ه_4_د_هتمل_إلى_دوكس_جلب_كلمة_ستيل_فور_يليمينت` | `html4docx.h4d.HtmlToDocx.get_word_style_for_element` | دالة |
| `هتمل_4_دوكس_ه_4_د_هتمل_إلى_دوكس_ساف` | `html4docx.h4d.HtmlToDocx.save` | دالة |
| `هتمل_4_دوكس_ه_4_د_هتمل_إلى_دوكس_شغّل_بروسيس` | `html4docx.h4d.HtmlToDocx.run_process` | دالة |
| `هتمل_4_دوكس_ه_4_د_هتمل_إلى_دوكس_ضبط_سيل_باكجراوند` | `html4docx.h4d.HtmlToDocx.set_cell_background` | دالة |
| `هتمل_4_دوكس_ه_4_د_هتمل_إلى_دوكس_ضبط_سيل_بورديرس` | `html4docx.h4d.HtmlToDocx.set_cell_borders` | دالة |
| `هتمل_4_دوكس_ه_4_د_هتمل_إلى_دوكس_ضبط_ينيتيال_اترس` | `html4docx.h4d.HtmlToDocx.set_initial_attrs` | دالة |
| `هتمل_4_دوكس_ه_4_د_هتمل_إلى_دوكس_هاندل_بيانات` | `html4docx.h4d.HtmlToDocx.handle_data` | دالة |
| `هتمل_4_دوكس_ه_4_د_هتمل_إلى_دوكس_هاندل_تابل` | `html4docx.h4d.HtmlToDocx.handle_table` | دالة |
| `هتمل_4_دوكس_ه_4_د_هتمل_إلى_دوكس_هاندل_ديف` | `html4docx.h4d.HtmlToDocx.handle_div` | دالة |
| `هتمل_4_دوكس_ه_4_د_هتمل_إلى_دوكس_هاندل_ستارتاج` | `html4docx.h4d.HtmlToDocx.handle_starttag` | دالة |
| `هتمل_4_دوكس_ه_4_د_هتمل_إلى_دوكس_هاندل_كوستوم_تاج_ستيليس` | `html4docx.h4d.HtmlToDocx.handle_custom_tag_styles` | دالة |
| `هتمل_4_دوكس_ه_4_د_هتمل_إلى_دوكس_هاندل_كومينت` | `html4docx.h4d.HtmlToDocx.handle_comment` | دالة |
| `هتمل_4_دوكس_ه_4_د_هتمل_إلى_دوكس_هاندل_لي` | `html4docx.h4d.HtmlToDocx.handle_li` | دالة |
| `هتمل_4_دوكس_ه_4_د_هتمل_إلى_دوكس_هاندل_لينك` | `html4docx.h4d.HtmlToDocx.handle_link` | دالة |
| `هتمل_4_دوكس_ه_4_د_هتمل_إلى_دوكس_هاندل_مارك` | `html4docx.h4d.HtmlToDocx.handle_mark` | دالة |
| `هتمل_4_دوكس_ه_4_د_هتمل_إلى_دوكس_هاندل_هر` | `html4docx.h4d.HtmlToDocx.handle_hr` | دالة |
| `هتمل_4_دوكس_ه_4_د_هتمل_إلى_دوكس_هاندل_يمج` | `html4docx.h4d.HtmlToDocx.handle_img` | دالة |
| `هتمل_4_دوكس_ه_4_د_هتمل_إلى_دوكس_هاندل_يندتاج` | `html4docx.h4d.HtmlToDocx.handle_endtag` | دالة |
| `هتمل_4_دوكس_ه_4_د_هتمل_إلى_دوكس_يجنور_نيستيد_تابليس` | `html4docx.h4d.HtmlToDocx.ignore_nested_tables` | دالة |
| `هتمل_4_دوكس_وتيلس_أضف_بكس` | `html4docx.utils.add_px` | دالة |
| `هتمل_4_دوكس_وتيلس_احذف_آخر_وكورينك` | `html4docx.utils.remove_last_occurence` | دالة |
| `هتمل_4_دوكس_وتيلس_احذف_باراجراف` | `html4docx.utils.delete_paragraph` | دالة |
| `هتمل_4_دوكس_وتيلس_احذف_وهيتيسباك` | `html4docx.utils.remove_whitespace` | دالة |
| `هتمل_4_دوكس_وتيلس_احذف_يمبورتانت_فروم_ستيل` | `html4docx.utils.remove_important_from_style` | دالة |
| `هتمل_4_دوكس_وتيلس_ادابت_فونت_حجم` | `html4docx.utils.adapt_font_size` | دالة |
| `هتمل_4_دوكس_وتيلس_بارس_قاموس_نص` | `html4docx.utils.parse_dict_string` | دالة |
| `هتمل_4_دوكس_وتيلس_بارس_كولور` | `html4docx.utils.parse_color` | دالة |
| `هتمل_4_دوكس_وتيلس_بارس_نص_ديكوراتيون` | `html4docx.utils.parse_text_decoration` | دالة |
| `هتمل_4_دوكس_وتيلس_بارس_ينلين_ستيليس` | `html4docx.utils.parse_inline_styles` | دالة |
| `هتمل_4_دوكس_وتيلس_تشيك_ستيل_يكسيستس` | `html4docx.utils.check_style_exists` | دالة |
| `هتمل_4_دوكس_وتيلس_جلب_فيلينام_فروم_ورل` | `html4docx.utils.get_filename_from_url` | دالة |
| `هتمل_4_دوكس_وتيلس_جلب_يماج_اليجنمينت` | `html4docx.utils.get_image_alignment` | دالة |
| `هتمل_4_دوكس_وتيلس_رجب_إلى_هيكس` | `html4docx.utils.rgb_to_hex` | دالة |
| `هتمل_4_دوكس_وتيلس_ساف_صحيح` | `html4docx.utils.safe_int` | دالة |
| `هتمل_4_دوكس_وتيلس_قاموس_إلى_ستيل_نص` | `html4docx.utils.dict_to_style_string` | دالة |
| `هتمل_4_دوكس_وتيلس_نورماليز_رجب_سباسيس` | `html4docx.utils.normalize_rgb_spaces` | دالة |
| `هتمل_4_دوكس_وتيلس_هل_كولور` | `html4docx.utils.is_color` | دالة |
| `هتمل_4_دوكس_وتيلس_هل_ورل` | `html4docx.utils.is_url` | دالة |
| `هتمل_4_دوكس_وتيلس_ونيت_كونفيرتير` | `html4docx.utils.unit_converter` | دالة |
| `هتمل_4_دوكس_وتيلس_يماج_اليجنمينت` | `html4docx.utils.ImageAlignment` | دالة |
| `هتمل_4_دوكس_كونستانتس_LIST_يندينت` | `html4docx.constants.LIST_INDENT` | ثابت |
| `هتمل_4_دوكس_كونستانتس_MAX_يندينت` | `html4docx.constants.MAX_INDENT` | ثابت |
| `هتمل_4_دوكس_كونستانتس_افتراضي_MAX_ريساورك_BYTES` | `html4docx.constants.DEFAULT_MAX_RESOURCE_BYTES` | ثابت |
| `هتمل_4_دوكس_كونستانتس_افتراضي_باراجراف_STYLE` | `html4docx.constants.DEFAULT_PARAGRAPH_STYLE` | ثابت |
| `هتمل_4_دوكس_كونستانتس_افتراضي_بوردير_COLOR` | `html4docx.constants.DEFAULT_BORDER_COLOR` | ثابت |
| `هتمل_4_دوكس_كونستانتس_افتراضي_بوردير_SIZE` | `html4docx.constants.DEFAULT_BORDER_SIZE` | ثابت |
| `هتمل_4_دوكس_كونستانتس_افتراضي_بوردير_STYLE` | `html4docx.constants.DEFAULT_BORDER_STYLE` | ثابت |
| `هتمل_4_دوكس_كونستانتس_يندينت` | `html4docx.constants.INDENT` | ثابت |
| `هتمل_4_دوكس_وتيلس_HTML_وهيتيسباك` | `html4docx.utils.HTML_WHITESPACE` | ثابت |
