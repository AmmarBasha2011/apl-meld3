"""مولّد تلقائياً — مكتبة meld3 لـ APL.

مكتبة meld3 للغة APL.

كل الأسماء وُلّدت آلياً من معرّفات الحزمة الحقيقية meld3، وتُرجم كل اسم إلى مسار
Python كامل. كل عنصر يشير إلى كائن Python حقيقي في الحزمة.
"""

import re

MELD3_FUNCS = {
    "ميلد_3_HTML_ميلد_بارسير": "meld3.HTMLMeldParser",
    "ميلد_3_HTML_ميلد_بارسير_أغلق": "meld3.HTMLMeldParser.close",
    "ميلد_3_HTML_ميلد_بارسير_هاندل_بيانات": "meld3.HTMLMeldParser.handle_data",
    "ميلد_3_HTML_ميلد_بارسير_هاندل_تشاريف": "meld3.HTMLMeldParser.handle_charref",
    "ميلد_3_HTML_ميلد_بارسير_هاندل_ستارتاج": "meld3.HTMLMeldParser.handle_starttag",
    "ميلد_3_HTML_ميلد_بارسير_هاندل_كومينت": "meld3.HTMLMeldParser.handle_comment",
    "ميلد_3_HTML_ميلد_بارسير_هاندل_ينتيتيريف": "meld3.HTMLMeldParser.handle_entityref",
    "ميلد_3_HTML_ميلد_بارسير_هاندل_يندتاج": "meld3.HTMLMeldParser.handle_endtag",
    "ميلد_3_HTML_ميلد_بارسير_ونكنون_ينتيتيريف": "meld3.HTMLMeldParser.unknown_entityref",
    "ميلد_3_أدرج_دوكتيب": "meld3.insert_doctype",
    "ميلد_3_أدرج_ميلد_نس_ديكل": "meld3.insert_meld_ns_decl",
    "ميلد_3_بارس_كسمل": "meld3.parse_xml",
    "ميلد_3_بارس_كسملسترينج": "meld3.parse_xmlstring",
    "ميلد_3_بارس_هتمل": "meld3.parse_html",
    "ميلد_3_بارس_هتملسترينج": "meld3.parse_htmlstring",
    "ميلد_3_بريفيد": "meld3.prefeed",
    "ميلد_3_بي_هيلبير": "meld3.PyHelper",
    "ميلد_3_بي_هيلبير_بفكلون": "meld3.PyHelper.bfclone",
    "ميلد_3_بي_هيلبير_جيتيتيراتور": "meld3.PyHelper.getiterator",
    "ميلد_3_بي_هيلبير_فيندميلد": "meld3.PyHelper.findmeld",
    "ميلد_3_بي_هيلبير_كلون": "meld3.PyHelper.clone",
    "ميلد_3_بي_هيلبير_كونتينت": "meld3.PyHelper.content",
    "ميلد_3_تقاطع": "meld3.intersection",
    "ميلد_3_تيست_ميلد_3_بارسير_تيستس": "meld3.test_meld3.ParserTests",
    "ميلد_3_تيست_ميلد_3_بارسير_تيستس_تيست_بارس_سيمبل_كسمل": "meld3.test_meld3.ParserTests.test_parse_simple_xml",
    "ميلد_3_تيست_ميلد_3_بارسير_تيستس_تيست_بارس_سيمبل_كسهتمل": "meld3.test_meld3.ParserTests.test_parse_simple_xhtml",
    "ميلد_3_تيست_ميلد_3_بارسير_تيستس_تيست_بارس_كومبليكس_كسهتمل": "meld3.test_meld3.ParserTests.test_parse_complex_xhtml",
    "ميلد_3_تيست_ميلد_3_بارسير_تيستس_تيست_دوب_ميلديدس_فيلس_بارس_كسمل": "meld3.test_meld3.ParserTests.test_dupe_meldids_fails_parse_xml",
    "ميلد_3_تيست_ميلد_3_بارسير_تيستس_تيست_دوب_ميلديدس_فيلس_بارس_هتمل": "meld3.test_meld3.ParserTests.test_dupe_meldids_fails_parse_html",
    "ميلد_3_تيست_ميلد_3_بارسير_تيستس_تيست_نفو_هتمل": "meld3.test_meld3.ParserTests.test_nvu_html",
    "ميلد_3_تيست_ميلد_3_تيست_سويت": "meld3.test_meld3.test_suite",
    "ميلد_3_تيست_ميلد_3_ميلد_API_تيستس": "meld3.test_meld3.MeldAPITests",
    "ميلد_3_تيست_ميلد_3_ميلد_API_تيستس_تيست_اتريبوتيس": "meld3.test_meld3.MeldAPITests.test_attributes",
    "ميلد_3_تيست_ميلد_3_ميلد_API_تيستس_تيست_اتريبوتيس_نونسترينجتيب_ريسيس": "meld3.test_meld3.MeldAPITests.test_attributes_nonstringtype_raises",
    "ميلد_3_تيست_ميلد_3_ميلد_API_تيستس_تيست_اتريبوتيس_ونيكود": "meld3.test_meld3.MeldAPITests.test_attributes_unicode",
    "ميلد_3_تيست_ميلد_3_ميلد_API_تيستس_تيست_ريبلاك_ريبلاسيس_ث_يمين_يليمينت": "meld3.test_meld3.MeldAPITests.test_replace_replaces_the_right_element",
    "ميلد_3_تيست_ميلد_3_ميلد_API_تيستس_تيست_ريبلاك_ريموفيس_كل_يليمينتس": "meld3.test_meld3.MeldAPITests.test_replace_removes_all_elements",
    "ميلد_3_تيست_ميلد_3_ميلد_API_تيستس_تيست_فيلميلدس": "meld3.test_meld3.MeldAPITests.test_fillmelds",
    "ميلد_3_تيست_ميلد_3_ميلد_API_تيستس_تيست_فيلميلدهتملفورم": "meld3.test_meld3.MeldAPITests.test_fillmeldhtmlform",
    "ميلد_3_تيست_ميلد_3_ميلد_API_تيستس_تيست_فيندميلد": "meld3.test_meld3.MeldAPITests.test_findmeld",
    "ميلد_3_تيست_ميلد_3_ميلد_API_تيستس_تيست_فيندميلد_افتراضي": "meld3.test_meld3.MeldAPITests.test_findmeld_default",
    "ميلد_3_تيست_ميلد_3_ميلد_API_تيستس_تيست_كرر_تشيلد": "meld3.test_meld3.MeldAPITests.test_repeat_child",
    "ميلد_3_تيست_ميلد_3_ميلد_API_تيستس_تيست_كرر_نوتشيلد": "meld3.test_meld3.MeldAPITests.test_repeat_nochild",
    "ميلد_3_تيست_ميلد_3_ميلد_API_تيستس_تيست_كونتينت": "meld3.test_meld3.MeldAPITests.test_content",
    "ميلد_3_تيست_ميلد_3_ميلد_API_تيستس_تيست_مود": "meld3.test_meld3.MeldAPITests.test_mod",
    "ميلد_3_تيست_ميلد_3_ميلد_يليمينت_ينتيرفاك_تيستس": "meld3.test_meld3.MeldElementInterfaceTests",
    "ميلد_3_تيست_ميلد_3_ميلد_يليمينت_ينتيرفاك_تيستس_تيست_أدرج": "meld3.test_meld3.MeldElementInterfaceTests.test_insert",
    "ميلد_3_تيست_ميلد_3_ميلد_يليمينت_ينتيرفاك_تيستس_تيست_ألحق": "meld3.test_meld3.MeldElementInterfaceTests.test_append",
    "ميلد_3_تيست_ميلد_3_ميلد_يليمينت_ينتيرفاك_تيستس_تيست_احذف": "meld3.test_meld3.MeldElementInterfaceTests.test_remove",
    "ميلد_3_تيست_ميلد_3_ميلد_يليمينت_ينتيرفاك_تيستس_تيست_جيتيتيراتور": "meld3.test_meld3.MeldElementInterfaceTests.test_getiterator",
    "ميلد_3_تيست_ميلد_3_ميلد_يليمينت_ينتيرفاك_تيستس_تيست_جيتيتيراتور_تاج_يجنوريد": "meld3.test_meld3.MeldElementInterfaceTests.test_getiterator_tag_ignored",
    "ميلد_3_تيست_ميلد_3_ميلد_يليمينت_ينتيرفاك_تيستس_تيست_جيتيتيراتور_سيمبل": "meld3.test_meld3.MeldElementInterfaceTests.test_getiterator_simple",
    "ميلد_3_تيست_ميلد_3_ميلد_يليمينت_ينتيرفاك_تيستس_تيست_ديبارينت_نوبارينت": "meld3.test_meld3.MeldElementInterfaceTests.test_deparent_noparent",
    "ميلد_3_تيست_ميلد_3_ميلد_يليمينت_ينتيرفاك_تيستس_تيست_ديبارينت_ويثبارينت": "meld3.test_meld3.MeldElementInterfaceTests.test_deparent_withparent",
    "ميلد_3_تيست_ميلد_3_ميلد_يليمينت_ينتيرفاك_تيستس_تيست_ديفميلد_1": "meld3.test_meld3.MeldElementInterfaceTests.test_diffmeld1",
    "ميلد_3_تيست_ميلد_3_ميلد_يليمينت_ينتيرفاك_تيستس_تيست_ديفميلد_2": "meld3.test_meld3.MeldElementInterfaceTests.test_diffmeld2",
    "ميلد_3_تيست_ميلد_3_ميلد_يليمينت_ينتيرفاك_تيستس_تيست_ديفميلد_3": "meld3.test_meld3.MeldElementInterfaceTests.test_diffmeld3",
    "ميلد_3_تيست_ميلد_3_ميلد_يليمينت_ينتيرفاك_تيستس_تيست_ديفميلد_4": "meld3.test_meld3.MeldElementInterfaceTests.test_diffmeld4",
    "ميلد_3_تيست_ميلد_3_ميلد_يليمينت_ينتيرفاك_تيستس_تيست_ديفميلد_5": "meld3.test_meld3.MeldElementInterfaceTests.test_diffmeld5",
    "ميلد_3_تيست_ميلد_3_ميلد_يليمينت_ينتيرفاك_تيستس_تيست_ديلسليك": "meld3.test_meld3.MeldElementInterfaceTests.test_delslice",
    "ميلد_3_تيست_ميلد_3_ميلد_يليمينت_ينتيرفاك_تيستس_تيست_سيتسليك": "meld3.test_meld3.MeldElementInterfaceTests.test_setslice",
    "ميلد_3_تيست_ميلد_3_ميلد_يليمينت_ينتيرفاك_تيستس_تيست_سيتيتيم": "meld3.test_meld3.MeldElementInterfaceTests.test__setitem__",
    "ميلد_3_تيست_ميلد_3_ميلد_يليمينت_ينتيرفاك_تيستس_تيست_شورتريبر": "meld3.test_meld3.MeldElementInterfaceTests.test_shortrepr",
    "ميلد_3_تيست_ميلد_3_ميلد_يليمينت_ينتيرفاك_تيستس_تيست_شورتريبر_2": "meld3.test_meld3.MeldElementInterfaceTests.test_shortrepr2",
    "ميلد_3_تيست_ميلد_3_ميلد_يليمينت_ينتيرفاك_تيستس_تيست_فيندميلد_سيمبل": "meld3.test_meld3.MeldElementInterfaceTests.test_findmeld_simple",
    "ميلد_3_تيست_ميلد_3_ميلد_يليمينت_ينتيرفاك_تيستس_تيست_فيندميلد_سيمبل_توليفيلسدون": "meld3.test_meld3.MeldElementInterfaceTests.test_findmeld_simple_twolevelsdown",
    "ميلد_3_تيست_ميلد_3_ميلد_يليمينت_ينتيرفاك_تيستس_تيست_فيندميلد_سيمبل_ونيليفيلدون": "meld3.test_meld3.MeldElementInterfaceTests.test_findmeld_simple_oneleveldown",
    "ميلد_3_تيست_ميلد_3_ميلد_يليمينت_ينتيرفاك_تيستس_تيست_كتور": "meld3.test_meld3.MeldElementInterfaceTests.test_ctor",
    "ميلد_3_تيست_ميلد_3_ميلد_يليمينت_ينتيرفاك_تيستس_تيست_كرر": "meld3.test_meld3.MeldElementInterfaceTests.test_repeat",
    "ميلد_3_تيست_ميلد_3_ميلد_يليمينت_ينتيرفاك_تيستس_تيست_كلون": "meld3.test_meld3.MeldElementInterfaceTests.test_clone",
    "ميلد_3_تيست_ميلد_3_ميلد_يليمينت_ينتيرفاك_تيستس_تيست_كلون_سيمبل": "meld3.test_meld3.MeldElementInterfaceTests.test_clone_simple",
    "ميلد_3_تيست_ميلد_3_ميلد_يليمينت_ينتيرفاك_تيستس_تيست_كونتينت_سيمبل_ستروكتور": "meld3.test_meld3.MeldElementInterfaceTests.test_content_simple_structure",
    "ميلد_3_تيست_ميلد_3_ميلد_يليمينت_ينتيرفاك_تيستس_تيست_كونتينت_سيمبل_نوستروكتور": "meld3.test_meld3.MeldElementInterfaceTests.test_content_simple_nostructure",
    "ميلد_3_تيست_ميلد_3_ميلد_يليمينت_ينتيرفاك_تيستس_تيست_لينيج": "meld3.test_meld3.MeldElementInterfaceTests.test_lineage",
    "ميلد_3_تيست_ميلد_3_مين": "meld3.test_meld3.main",
    "ميلد_3_تيست_ميلد_3_نورماليز_كسمل": "meld3.test_meld3.normalize_xml",
    "ميلد_3_تيست_ميلد_3_نورماليز_هتمل": "meld3.test_meld3.normalize_html",
    "ميلد_3_تيست_ميلد_3_وتيل_تيستس": "meld3.test_meld3.UtilTests",
    "ميلد_3_تيست_ميلد_3_وتيل_تيستس_تيست_أدرج_دوكتيب_بعد_كسملديكل": "meld3.test_meld3.UtilTests.test_insert_doctype_after_xmldecl",
    "ميلد_3_تيست_ميلد_3_وتيل_تيستس_تيست_أدرج_كسهتمل_دوكتيب": "meld3.test_meld3.UtilTests.test_insert_xhtml_doctype",
    "ميلد_3_تيست_ميلد_3_وتيل_تيستس_تيست_أدرج_ميلد_نس_ديكل": "meld3.test_meld3.UtilTests.test_insert_meld_ns_decl",
    "ميلد_3_تيست_ميلد_3_وتيل_تيستس_تيست_بريفيد_بريسيرفيس_يكسيستينج_دوكتيب": "meld3.test_meld3.UtilTests.test_prefeed_preserves_existing_doctype",
    "ميلد_3_تيست_ميلد_3_وتيل_تيستس_تيست_بريفيد_بريسيرفيس_يكسيستينج_ميلد_نس": "meld3.test_meld3.UtilTests.test_prefeed_preserves_existing_meld_ns",
    "ميلد_3_تيست_ميلد_3_وريتير_تيستس": "meld3.test_meld3.WriterTests",
    "ميلد_3_تيست_ميلد_3_وريتير_تيستس_اسيرت_نورماليزيد_HTML_يكوال": "meld3.test_meld3.WriterTests.assertNormalizedHTMLEqual",
    "ميلد_3_تيست_ميلد_3_وريتير_تيستس_اسيرت_نورماليزيد_XML_يكوال": "meld3.test_meld3.WriterTests.assertNormalizedXMLEqual",
    "ميلد_3_تيست_ميلد_3_وريتير_تيستس_تيست_اكتب_بوليناترس_كسهتمل_اس_هتمل": "meld3.test_meld3.WriterTests.test_write_booleanattrs_xhtml_as_html",
    "ميلد_3_تيست_ميلد_3_وريتير_تيستس_تيست_اكتب_سيمبل_كسمل": "meld3.test_meld3.WriterTests.test_write_simple_xml",
    "ميلد_3_تيست_ميلد_3_وريتير_تيستس_تيست_اكتب_سيمبل_كسمل_اس_فراجمينت": "meld3.test_meld3.WriterTests.test_write_simple_xml_as_fragment",
    "ميلد_3_تيست_ميلد_3_وريتير_تيستس_تيست_اكتب_سيمبل_كسمل_بيبيلين": "meld3.test_meld3.WriterTests.test_write_simple_xml_pipeline",
    "ميلد_3_تيست_ميلد_3_وريتير_تيستس_تيست_اكتب_سيمبل_كسمل_دوكتيب_نوديكلاراتيون": "meld3.test_meld3.WriterTests.test_write_simple_xml_doctype_nodeclaration",
    "ميلد_3_تيست_ميلد_3_وريتير_تيستس_تيست_اكتب_سيمبل_كسمل_فراجمينت_كيلس_دوكتيب_اند_ديكلاراتيون": "meld3.test_meld3.WriterTests.test_write_simple_xml_fragment_kills_doctype_and_declaration",
    "ميلد_3_تيست_ميلد_3_وريتير_تيستس_تيست_اكتب_سيمبل_كسمل_وفيريد_ينكودينج": "meld3.test_meld3.WriterTests.test_write_simple_xml_override_encoding",
    "ميلد_3_تيست_ميلد_3_وريتير_تيستس_تيست_اكتب_سيمبل_كسمل_ويث_دوكتيب": "meld3.test_meld3.WriterTests.test_write_simple_xml_with_doctype",
    "ميلد_3_تيست_ميلد_3_وريتير_تيستس_تيست_اكتب_سيمبل_كسهتمل": "meld3.test_meld3.WriterTests.test_write_simple_xhtml",
    "ميلد_3_تيست_ميلد_3_وريتير_تيستس_تيست_اكتب_سيمبل_كسهتمل_اس_فراجمينت": "meld3.test_meld3.WriterTests.test_write_simple_xhtml_as_fragment",
    "ميلد_3_تيست_ميلد_3_وريتير_تيستس_تيست_اكتب_سيمبل_كسهتمل_اس_هتمل": "meld3.test_meld3.WriterTests.test_write_simple_xhtml_as_html",
    "ميلد_3_تيست_ميلد_3_وريتير_تيستس_تيست_اكتب_سيمبل_كسهتمل_اس_هتمل_جديد_دوكتيب": "meld3.test_meld3.WriterTests.test_write_simple_xhtml_as_html_new_doctype",
    "ميلد_3_تيست_ميلد_3_وريتير_تيستس_تيست_اكتب_سيمبل_كسهتمل_اس_هتمل_فراجمينت": "meld3.test_meld3.WriterTests.test_write_simple_xhtml_as_html_fragment",
    "ميلد_3_تيست_ميلد_3_وريتير_تيستس_تيست_اكتب_سيمبل_كسهتمل_بيبيلين": "meld3.test_meld3.WriterTests.test_write_simple_xhtml_pipeline",
    "ميلد_3_تيست_ميلد_3_وريتير_تيستس_تيست_اكتب_سيمبل_كسهتمل_دوكتيب_نوديكلاراتيون": "meld3.test_meld3.WriterTests.test_write_simple_xhtml_doctype_nodeclaration",
    "ميلد_3_تيست_ميلد_3_وريتير_تيستس_تيست_اكتب_سيمبل_كسهتمل_فراجمينت_كيلس_دوكتيب_اند_ديكلاراتيون": "meld3.test_meld3.WriterTests.test_write_simple_xhtml_fragment_kills_doctype_and_declaration",
    "ميلد_3_تيست_ميلد_3_وريتير_تيستس_تيست_اكتب_سيمبل_كسهتمل_وفيريد_ينكودينج": "meld3.test_meld3.WriterTests.test_write_simple_xhtml_override_encoding",
    "ميلد_3_تيست_ميلد_3_وريتير_تيستس_تيست_اكتب_سيمبل_كسهتمل_ويث_دوكتيب": "meld3.test_meld3.WriterTests.test_write_simple_xhtml_with_doctype",
    "ميلد_3_تيست_ميلد_3_وريتير_تيستس_تيست_اكتب_سيمبل_كسهتمل_ويث_دوكتيب_اس_هتمل": "meld3.test_meld3.WriterTests.test_write_simple_xhtml_with_doctype_as_html",
    "ميلد_3_تيست_ميلد_3_وريتير_تيستس_تيست_اكتب_كومبليكس_كسهتمل_اس_كسهتمل": "meld3.test_meld3.WriterTests.test_write_complex_xhtml_as_xhtml",
    "ميلد_3_تيست_ميلد_3_وريتير_تيستس_تيست_اكتب_كومبليكس_كسهتمل_اس_هتمل": "meld3.test_meld3.WriterTests.test_write_complex_xhtml_as_html",
    "ميلد_3_تيست_ميلد_3_وريتير_تيستس_تيست_اكتب_يمبتيتاجس_هتمل": "meld3.test_meld3.WriterTests.test_write_emptytags_html",
    "ميلد_3_تيست_ميلد_3_وريتير_تيستس_تيست_اكتب_ينتيتيس_كسهتمل_نو_دوكتيب": "meld3.test_meld3.WriterTests.test_write_entities_xhtml_no_doctype",
    "ميلد_3_تيست_ميلد_3_وريتير_تيستس_تيست_اكتب_ينتيتيس_كسهتمل_ويث_دوكتيب": "meld3.test_meld3.WriterTests.test_write_entities_xhtml_with_doctype",
    "ميلد_3_تيست_ميلد_3_وريتير_تيستس_تيست_ريبلاك_ستروكتور": "meld3.test_meld3.WriterTests.test_replace_structure",
    "ميلد_3_تيست_ميلد_3_وريتير_تيستس_تيست_ريبلاك_نوستروكتور": "meld3.test_meld3.WriterTests.test_replace_nostructure",
    "ميلد_3_تيست_ميلد_3_وريتير_تيستس_تيست_كونتينت_ستروكتور": "meld3.test_meld3.WriterTests.test_content_structure",
    "ميلد_3_تيست_ميلد_3_وريتير_تيستس_تيست_كونتينت_نوستروكتور": "meld3.test_meld3.WriterTests.test_content_nostructure",
    "ميلد_3_تيست_ميلد_3_وريتير_تيستس_تيست_ونكنون_ينتيتي": "meld3.test_meld3.WriterTests.test_unknown_entity",
    "ميلد_3_تيست_ميلد_3_وريتير_تيستس_تيست_يسكاب_اتريب": "meld3.test_meld3.WriterTests.test_escape_attrib",
    "ميلد_3_تيست_ميلد_3_وريتير_تيستس_تيست_يسكاب_اتريب_ونيكوديرور": "meld3.test_meld3.WriterTests.test_escape_attrib_unicodeerror",
    "ميلد_3_تيست_ميلد_3_وريتير_تيستس_تيست_يسكاب_كداتا": "meld3.test_meld3.WriterTests.test_escape_cdata",
    "ميلد_3_تيست_ميلد_3_وريتير_تيستس_تيست_يسكاب_كداتا_ونيكوديرور": "meld3.test_meld3.WriterTests.test_escape_cdata_unicodeerror",
    "ميلد_3_دو_بارس": "meld3.do_parse",
    "ميلد_3_دوكتيب": "meld3.doctype",
    "ميلد_3_ديفريدوك": "meld3.diffreduce",
    "ميلد_3_ريبلاك": "meld3.Replace",
    "ميلد_3_شاريدلينيج": "meld3.sharedlineage",
    "ميلد_3_ميلد_تري_بويلدير": "meld3.MeldTreeBuilder",
    "ميلد_3_ميلد_تري_بويلدير_بدء": "meld3.MeldTreeBuilder.start",
    "ميلد_3_ميلد_تري_بويلدير_دوكتيب": "meld3.MeldTreeBuilder.doctype",
    "ميلد_3_ميلد_تري_بويلدير_كومينت": "meld3.MeldTreeBuilder.comment",
    "ميلد_3_ميلديتيراتور": "meld3.melditerator",
    "ميلد_3_ينكود": "meld3.encode",
}

MELD3_CONSTS = {
    "ميلد_3_PY3": "meld3.PY3",
}

IMPORT_MODULES = ['meld3', 'meld3.test_meld3']
IMPORT_CHECK = r"(?<![\w.])(?:meld3)\."
IMPORT_STATEMENT = "import " + ", ".join(IMPORT_MODULES)

MELD3_HELP = [
    "# meld3 - مكتبة meld3 للغة APL",
]

_MELD3_TOKEN = re.compile(
    r"(?P<dot>\.)?"
    r"(?P<word>(?!\d)[\w\u064B-\u065F\u0670]+)"
    r"(?P<open>\s*\()?"
)

USER_NAMES = set()


def _meld3_replace(match):
    dot = match.group("dot")
    word = match.group("word")
    open_paren = match.group("open")
    if word in USER_NAMES:
        return match.group(0)
    if dot:
        return match.group(0)
    if word in MELD3_CONSTS:
        return MELD3_CONSTS[word]
    if word in MELD3_FUNCS:
        return MELD3_FUNCS[word] + (open_paren or "")
    return match.group(0)


def MELD3_SUBSTITUTE(text):
    """يترجم كلمات المكتبة في نص واحد ويُرجع المترجم."""
    if not text:
        return text
    return _MELD3_TOKEN.sub(_meld3_replace, text)
