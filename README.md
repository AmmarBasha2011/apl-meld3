# مكتبة meld3 للغة APL

مكتبة meld3 للغة APL. كلمات عربية للغة APL تلف حزمة Python الحقيقية `meld3`.

## التثبيت

```
عمار مكتبة تحميل meld3
```

أو من داخل مشروعك:

```apl
استورد meld3
```

## الاستخدام

المكتبة بتلف حزمة Python اسمها `meld3`، فلازم تكون متسطبة:

```
pip install meld3
```

## الكلمات اللي بتضيفها

**131 عنصراً عربياً** (الدوال: 130، الثوابت: 1).

| الكلمة | تقابل في Python | النوع |
|---|---|---|
| `ميلد_3_HTML_ميلد_بارسير` | `meld3.HTMLMeldParser` | دالة |
| `ميلد_3_HTML_ميلد_بارسير_أغلق` | `meld3.HTMLMeldParser.close` | دالة |
| `ميلد_3_HTML_ميلد_بارسير_هاندل_بيانات` | `meld3.HTMLMeldParser.handle_data` | دالة |
| `ميلد_3_HTML_ميلد_بارسير_هاندل_تشاريف` | `meld3.HTMLMeldParser.handle_charref` | دالة |
| `ميلد_3_HTML_ميلد_بارسير_هاندل_ستارتاج` | `meld3.HTMLMeldParser.handle_starttag` | دالة |
| `ميلد_3_HTML_ميلد_بارسير_هاندل_كومينت` | `meld3.HTMLMeldParser.handle_comment` | دالة |
| `ميلد_3_HTML_ميلد_بارسير_هاندل_ينتيتيريف` | `meld3.HTMLMeldParser.handle_entityref` | دالة |
| `ميلد_3_HTML_ميلد_بارسير_هاندل_يندتاج` | `meld3.HTMLMeldParser.handle_endtag` | دالة |
| `ميلد_3_HTML_ميلد_بارسير_ونكنون_ينتيتيريف` | `meld3.HTMLMeldParser.unknown_entityref` | دالة |
| `ميلد_3_أدرج_دوكتيب` | `meld3.insert_doctype` | دالة |
| `ميلد_3_أدرج_ميلد_نس_ديكل` | `meld3.insert_meld_ns_decl` | دالة |
| `ميلد_3_بارس_كسمل` | `meld3.parse_xml` | دالة |
| `ميلد_3_بارس_كسملسترينج` | `meld3.parse_xmlstring` | دالة |
| `ميلد_3_بارس_هتمل` | `meld3.parse_html` | دالة |
| `ميلد_3_بارس_هتملسترينج` | `meld3.parse_htmlstring` | دالة |
| `ميلد_3_بريفيد` | `meld3.prefeed` | دالة |
| `ميلد_3_بي_هيلبير` | `meld3.PyHelper` | دالة |
| `ميلد_3_بي_هيلبير_بفكلون` | `meld3.PyHelper.bfclone` | دالة |
| `ميلد_3_بي_هيلبير_جيتيتيراتور` | `meld3.PyHelper.getiterator` | دالة |
| `ميلد_3_بي_هيلبير_فيندميلد` | `meld3.PyHelper.findmeld` | دالة |
| `ميلد_3_بي_هيلبير_كلون` | `meld3.PyHelper.clone` | دالة |
| `ميلد_3_بي_هيلبير_كونتينت` | `meld3.PyHelper.content` | دالة |
| `ميلد_3_تقاطع` | `meld3.intersection` | دالة |
| `ميلد_3_تيست_ميلد_3_بارسير_تيستس` | `meld3.test_meld3.ParserTests` | دالة |
| `ميلد_3_تيست_ميلد_3_بارسير_تيستس_تيست_بارس_سيمبل_كسمل` | `meld3.test_meld3.ParserTests.test_parse_simple_xml` | دالة |
| `ميلد_3_تيست_ميلد_3_بارسير_تيستس_تيست_بارس_سيمبل_كسهتمل` | `meld3.test_meld3.ParserTests.test_parse_simple_xhtml` | دالة |
| `ميلد_3_تيست_ميلد_3_بارسير_تيستس_تيست_بارس_كومبليكس_كسهتمل` | `meld3.test_meld3.ParserTests.test_parse_complex_xhtml` | دالة |
| `ميلد_3_تيست_ميلد_3_بارسير_تيستس_تيست_دوب_ميلديدس_فيلس_بارس_كسمل` | `meld3.test_meld3.ParserTests.test_dupe_meldids_fails_parse_xml` | دالة |
| `ميلد_3_تيست_ميلد_3_بارسير_تيستس_تيست_دوب_ميلديدس_فيلس_بارس_هتمل` | `meld3.test_meld3.ParserTests.test_dupe_meldids_fails_parse_html` | دالة |
| `ميلد_3_تيست_ميلد_3_بارسير_تيستس_تيست_نفو_هتمل` | `meld3.test_meld3.ParserTests.test_nvu_html` | دالة |
| `ميلد_3_تيست_ميلد_3_تيست_سويت` | `meld3.test_meld3.test_suite` | دالة |
| `ميلد_3_تيست_ميلد_3_ميلد_API_تيستس` | `meld3.test_meld3.MeldAPITests` | دالة |
| `ميلد_3_تيست_ميلد_3_ميلد_API_تيستس_تيست_اتريبوتيس` | `meld3.test_meld3.MeldAPITests.test_attributes` | دالة |
| `ميلد_3_تيست_ميلد_3_ميلد_API_تيستس_تيست_اتريبوتيس_نونسترينجتيب_ريسيس` | `meld3.test_meld3.MeldAPITests.test_attributes_nonstringtype_raises` | دالة |
| `ميلد_3_تيست_ميلد_3_ميلد_API_تيستس_تيست_اتريبوتيس_ونيكود` | `meld3.test_meld3.MeldAPITests.test_attributes_unicode` | دالة |
| `ميلد_3_تيست_ميلد_3_ميلد_API_تيستس_تيست_ريبلاك_ريبلاسيس_ث_يمين_يليمينت` | `meld3.test_meld3.MeldAPITests.test_replace_replaces_the_right_element` | دالة |
| `ميلد_3_تيست_ميلد_3_ميلد_API_تيستس_تيست_ريبلاك_ريموفيس_كل_يليمينتس` | `meld3.test_meld3.MeldAPITests.test_replace_removes_all_elements` | دالة |
| `ميلد_3_تيست_ميلد_3_ميلد_API_تيستس_تيست_فيلميلدس` | `meld3.test_meld3.MeldAPITests.test_fillmelds` | دالة |
| `ميلد_3_تيست_ميلد_3_ميلد_API_تيستس_تيست_فيلميلدهتملفورم` | `meld3.test_meld3.MeldAPITests.test_fillmeldhtmlform` | دالة |
| `ميلد_3_تيست_ميلد_3_ميلد_API_تيستس_تيست_فيندميلد` | `meld3.test_meld3.MeldAPITests.test_findmeld` | دالة |
| `ميلد_3_تيست_ميلد_3_ميلد_API_تيستس_تيست_فيندميلد_افتراضي` | `meld3.test_meld3.MeldAPITests.test_findmeld_default` | دالة |
| `ميلد_3_تيست_ميلد_3_ميلد_API_تيستس_تيست_كرر_تشيلد` | `meld3.test_meld3.MeldAPITests.test_repeat_child` | دالة |
| `ميلد_3_تيست_ميلد_3_ميلد_API_تيستس_تيست_كرر_نوتشيلد` | `meld3.test_meld3.MeldAPITests.test_repeat_nochild` | دالة |
| `ميلد_3_تيست_ميلد_3_ميلد_API_تيستس_تيست_كونتينت` | `meld3.test_meld3.MeldAPITests.test_content` | دالة |
| `ميلد_3_تيست_ميلد_3_ميلد_API_تيستس_تيست_مود` | `meld3.test_meld3.MeldAPITests.test_mod` | دالة |
| `ميلد_3_تيست_ميلد_3_ميلد_يليمينت_ينتيرفاك_تيستس` | `meld3.test_meld3.MeldElementInterfaceTests` | دالة |
| `ميلد_3_تيست_ميلد_3_ميلد_يليمينت_ينتيرفاك_تيستس_تيست_أدرج` | `meld3.test_meld3.MeldElementInterfaceTests.test_insert` | دالة |
| `ميلد_3_تيست_ميلد_3_ميلد_يليمينت_ينتيرفاك_تيستس_تيست_ألحق` | `meld3.test_meld3.MeldElementInterfaceTests.test_append` | دالة |
| `ميلد_3_تيست_ميلد_3_ميلد_يليمينت_ينتيرفاك_تيستس_تيست_احذف` | `meld3.test_meld3.MeldElementInterfaceTests.test_remove` | دالة |
| `ميلد_3_تيست_ميلد_3_ميلد_يليمينت_ينتيرفاك_تيستس_تيست_جيتيتيراتور` | `meld3.test_meld3.MeldElementInterfaceTests.test_getiterator` | دالة |
| `ميلد_3_تيست_ميلد_3_ميلد_يليمينت_ينتيرفاك_تيستس_تيست_جيتيتيراتور_تاج_يجنوريد` | `meld3.test_meld3.MeldElementInterfaceTests.test_getiterator_tag_ignored` | دالة |
| `ميلد_3_تيست_ميلد_3_ميلد_يليمينت_ينتيرفاك_تيستس_تيست_جيتيتيراتور_سيمبل` | `meld3.test_meld3.MeldElementInterfaceTests.test_getiterator_simple` | دالة |
| `ميلد_3_تيست_ميلد_3_ميلد_يليمينت_ينتيرفاك_تيستس_تيست_ديبارينت_نوبارينت` | `meld3.test_meld3.MeldElementInterfaceTests.test_deparent_noparent` | دالة |
| `ميلد_3_تيست_ميلد_3_ميلد_يليمينت_ينتيرفاك_تيستس_تيست_ديبارينت_ويثبارينت` | `meld3.test_meld3.MeldElementInterfaceTests.test_deparent_withparent` | دالة |
| `ميلد_3_تيست_ميلد_3_ميلد_يليمينت_ينتيرفاك_تيستس_تيست_ديفميلد_1` | `meld3.test_meld3.MeldElementInterfaceTests.test_diffmeld1` | دالة |
| `ميلد_3_تيست_ميلد_3_ميلد_يليمينت_ينتيرفاك_تيستس_تيست_ديفميلد_2` | `meld3.test_meld3.MeldElementInterfaceTests.test_diffmeld2` | دالة |
| `ميلد_3_تيست_ميلد_3_ميلد_يليمينت_ينتيرفاك_تيستس_تيست_ديفميلد_3` | `meld3.test_meld3.MeldElementInterfaceTests.test_diffmeld3` | دالة |
| `ميلد_3_تيست_ميلد_3_ميلد_يليمينت_ينتيرفاك_تيستس_تيست_ديفميلد_4` | `meld3.test_meld3.MeldElementInterfaceTests.test_diffmeld4` | دالة |
| `ميلد_3_تيست_ميلد_3_ميلد_يليمينت_ينتيرفاك_تيستس_تيست_ديفميلد_5` | `meld3.test_meld3.MeldElementInterfaceTests.test_diffmeld5` | دالة |
| `ميلد_3_تيست_ميلد_3_ميلد_يليمينت_ينتيرفاك_تيستس_تيست_ديلسليك` | `meld3.test_meld3.MeldElementInterfaceTests.test_delslice` | دالة |
| `ميلد_3_تيست_ميلد_3_ميلد_يليمينت_ينتيرفاك_تيستس_تيست_سيتسليك` | `meld3.test_meld3.MeldElementInterfaceTests.test_setslice` | دالة |
| `ميلد_3_تيست_ميلد_3_ميلد_يليمينت_ينتيرفاك_تيستس_تيست_سيتيتيم` | `meld3.test_meld3.MeldElementInterfaceTests.test__setitem__` | دالة |
| `ميلد_3_تيست_ميلد_3_ميلد_يليمينت_ينتيرفاك_تيستس_تيست_شورتريبر` | `meld3.test_meld3.MeldElementInterfaceTests.test_shortrepr` | دالة |
| `ميلد_3_تيست_ميلد_3_ميلد_يليمينت_ينتيرفاك_تيستس_تيست_شورتريبر_2` | `meld3.test_meld3.MeldElementInterfaceTests.test_shortrepr2` | دالة |
| `ميلد_3_تيست_ميلد_3_ميلد_يليمينت_ينتيرفاك_تيستس_تيست_فيندميلد_سيمبل` | `meld3.test_meld3.MeldElementInterfaceTests.test_findmeld_simple` | دالة |
| `ميلد_3_تيست_ميلد_3_ميلد_يليمينت_ينتيرفاك_تيستس_تيست_فيندميلد_سيمبل_توليفيلسدون` | `meld3.test_meld3.MeldElementInterfaceTests.test_findmeld_simple_twolevelsdown` | دالة |
| `ميلد_3_تيست_ميلد_3_ميلد_يليمينت_ينتيرفاك_تيستس_تيست_فيندميلد_سيمبل_ونيليفيلدون` | `meld3.test_meld3.MeldElementInterfaceTests.test_findmeld_simple_oneleveldown` | دالة |
| `ميلد_3_تيست_ميلد_3_ميلد_يليمينت_ينتيرفاك_تيستس_تيست_كتور` | `meld3.test_meld3.MeldElementInterfaceTests.test_ctor` | دالة |
| `ميلد_3_تيست_ميلد_3_ميلد_يليمينت_ينتيرفاك_تيستس_تيست_كرر` | `meld3.test_meld3.MeldElementInterfaceTests.test_repeat` | دالة |
| `ميلد_3_تيست_ميلد_3_ميلد_يليمينت_ينتيرفاك_تيستس_تيست_كلون` | `meld3.test_meld3.MeldElementInterfaceTests.test_clone` | دالة |
| `ميلد_3_تيست_ميلد_3_ميلد_يليمينت_ينتيرفاك_تيستس_تيست_كلون_سيمبل` | `meld3.test_meld3.MeldElementInterfaceTests.test_clone_simple` | دالة |
| `ميلد_3_تيست_ميلد_3_ميلد_يليمينت_ينتيرفاك_تيستس_تيست_كونتينت_سيمبل_ستروكتور` | `meld3.test_meld3.MeldElementInterfaceTests.test_content_simple_structure` | دالة |
| `ميلد_3_تيست_ميلد_3_ميلد_يليمينت_ينتيرفاك_تيستس_تيست_كونتينت_سيمبل_نوستروكتور` | `meld3.test_meld3.MeldElementInterfaceTests.test_content_simple_nostructure` | دالة |
| `ميلد_3_تيست_ميلد_3_ميلد_يليمينت_ينتيرفاك_تيستس_تيست_لينيج` | `meld3.test_meld3.MeldElementInterfaceTests.test_lineage` | دالة |
| `ميلد_3_تيست_ميلد_3_مين` | `meld3.test_meld3.main` | دالة |
| `ميلد_3_تيست_ميلد_3_نورماليز_كسمل` | `meld3.test_meld3.normalize_xml` | دالة |
| `ميلد_3_تيست_ميلد_3_نورماليز_هتمل` | `meld3.test_meld3.normalize_html` | دالة |
| `ميلد_3_تيست_ميلد_3_وتيل_تيستس` | `meld3.test_meld3.UtilTests` | دالة |
| `ميلد_3_تيست_ميلد_3_وتيل_تيستس_تيست_أدرج_دوكتيب_بعد_كسملديكل` | `meld3.test_meld3.UtilTests.test_insert_doctype_after_xmldecl` | دالة |
| `ميلد_3_تيست_ميلد_3_وتيل_تيستس_تيست_أدرج_كسهتمل_دوكتيب` | `meld3.test_meld3.UtilTests.test_insert_xhtml_doctype` | دالة |
| `ميلد_3_تيست_ميلد_3_وتيل_تيستس_تيست_أدرج_ميلد_نس_ديكل` | `meld3.test_meld3.UtilTests.test_insert_meld_ns_decl` | دالة |
| `ميلد_3_تيست_ميلد_3_وتيل_تيستس_تيست_بريفيد_بريسيرفيس_يكسيستينج_دوكتيب` | `meld3.test_meld3.UtilTests.test_prefeed_preserves_existing_doctype` | دالة |
| `ميلد_3_تيست_ميلد_3_وتيل_تيستس_تيست_بريفيد_بريسيرفيس_يكسيستينج_ميلد_نس` | `meld3.test_meld3.UtilTests.test_prefeed_preserves_existing_meld_ns` | دالة |
| `ميلد_3_تيست_ميلد_3_وريتير_تيستس` | `meld3.test_meld3.WriterTests` | دالة |
| `ميلد_3_تيست_ميلد_3_وريتير_تيستس_اسيرت_نورماليزيد_HTML_يكوال` | `meld3.test_meld3.WriterTests.assertNormalizedHTMLEqual` | دالة |
| `ميلد_3_تيست_ميلد_3_وريتير_تيستس_اسيرت_نورماليزيد_XML_يكوال` | `meld3.test_meld3.WriterTests.assertNormalizedXMLEqual` | دالة |
| `ميلد_3_تيست_ميلد_3_وريتير_تيستس_تيست_اكتب_بوليناترس_كسهتمل_اس_هتمل` | `meld3.test_meld3.WriterTests.test_write_booleanattrs_xhtml_as_html` | دالة |
| `ميلد_3_تيست_ميلد_3_وريتير_تيستس_تيست_اكتب_سيمبل_كسمل` | `meld3.test_meld3.WriterTests.test_write_simple_xml` | دالة |
| `ميلد_3_تيست_ميلد_3_وريتير_تيستس_تيست_اكتب_سيمبل_كسمل_اس_فراجمينت` | `meld3.test_meld3.WriterTests.test_write_simple_xml_as_fragment` | دالة |
| `ميلد_3_تيست_ميلد_3_وريتير_تيستس_تيست_اكتب_سيمبل_كسمل_بيبيلين` | `meld3.test_meld3.WriterTests.test_write_simple_xml_pipeline` | دالة |
| `ميلد_3_تيست_ميلد_3_وريتير_تيستس_تيست_اكتب_سيمبل_كسمل_دوكتيب_نوديكلاراتيون` | `meld3.test_meld3.WriterTests.test_write_simple_xml_doctype_nodeclaration` | دالة |
| `ميلد_3_تيست_ميلد_3_وريتير_تيستس_تيست_اكتب_سيمبل_كسمل_فراجمينت_كيلس_دوكتيب_اند_ديكلاراتيون` | `meld3.test_meld3.WriterTests.test_write_simple_xml_fragment_kills_doctype_and_declaration` | دالة |
| `ميلد_3_تيست_ميلد_3_وريتير_تيستس_تيست_اكتب_سيمبل_كسمل_وفيريد_ينكودينج` | `meld3.test_meld3.WriterTests.test_write_simple_xml_override_encoding` | دالة |
| `ميلد_3_تيست_ميلد_3_وريتير_تيستس_تيست_اكتب_سيمبل_كسمل_ويث_دوكتيب` | `meld3.test_meld3.WriterTests.test_write_simple_xml_with_doctype` | دالة |
| `ميلد_3_تيست_ميلد_3_وريتير_تيستس_تيست_اكتب_سيمبل_كسهتمل` | `meld3.test_meld3.WriterTests.test_write_simple_xhtml` | دالة |
| `ميلد_3_تيست_ميلد_3_وريتير_تيستس_تيست_اكتب_سيمبل_كسهتمل_اس_فراجمينت` | `meld3.test_meld3.WriterTests.test_write_simple_xhtml_as_fragment` | دالة |
| `ميلد_3_تيست_ميلد_3_وريتير_تيستس_تيست_اكتب_سيمبل_كسهتمل_اس_هتمل` | `meld3.test_meld3.WriterTests.test_write_simple_xhtml_as_html` | دالة |
| `ميلد_3_تيست_ميلد_3_وريتير_تيستس_تيست_اكتب_سيمبل_كسهتمل_اس_هتمل_جديد_دوكتيب` | `meld3.test_meld3.WriterTests.test_write_simple_xhtml_as_html_new_doctype` | دالة |
| `ميلد_3_تيست_ميلد_3_وريتير_تيستس_تيست_اكتب_سيمبل_كسهتمل_اس_هتمل_فراجمينت` | `meld3.test_meld3.WriterTests.test_write_simple_xhtml_as_html_fragment` | دالة |
| `ميلد_3_تيست_ميلد_3_وريتير_تيستس_تيست_اكتب_سيمبل_كسهتمل_بيبيلين` | `meld3.test_meld3.WriterTests.test_write_simple_xhtml_pipeline` | دالة |
| `ميلد_3_تيست_ميلد_3_وريتير_تيستس_تيست_اكتب_سيمبل_كسهتمل_دوكتيب_نوديكلاراتيون` | `meld3.test_meld3.WriterTests.test_write_simple_xhtml_doctype_nodeclaration` | دالة |
| `ميلد_3_تيست_ميلد_3_وريتير_تيستس_تيست_اكتب_سيمبل_كسهتمل_فراجمينت_كيلس_دوكتيب_اند_ديكلاراتيون` | `meld3.test_meld3.WriterTests.test_write_simple_xhtml_fragment_kills_doctype_and_declaration` | دالة |
| `ميلد_3_تيست_ميلد_3_وريتير_تيستس_تيست_اكتب_سيمبل_كسهتمل_وفيريد_ينكودينج` | `meld3.test_meld3.WriterTests.test_write_simple_xhtml_override_encoding` | دالة |
| `ميلد_3_تيست_ميلد_3_وريتير_تيستس_تيست_اكتب_سيمبل_كسهتمل_ويث_دوكتيب` | `meld3.test_meld3.WriterTests.test_write_simple_xhtml_with_doctype` | دالة |
| `ميلد_3_تيست_ميلد_3_وريتير_تيستس_تيست_اكتب_سيمبل_كسهتمل_ويث_دوكتيب_اس_هتمل` | `meld3.test_meld3.WriterTests.test_write_simple_xhtml_with_doctype_as_html` | دالة |
| `ميلد_3_تيست_ميلد_3_وريتير_تيستس_تيست_اكتب_كومبليكس_كسهتمل_اس_كسهتمل` | `meld3.test_meld3.WriterTests.test_write_complex_xhtml_as_xhtml` | دالة |
| `ميلد_3_تيست_ميلد_3_وريتير_تيستس_تيست_اكتب_كومبليكس_كسهتمل_اس_هتمل` | `meld3.test_meld3.WriterTests.test_write_complex_xhtml_as_html` | دالة |
| `ميلد_3_تيست_ميلد_3_وريتير_تيستس_تيست_اكتب_يمبتيتاجس_هتمل` | `meld3.test_meld3.WriterTests.test_write_emptytags_html` | دالة |
| `ميلد_3_تيست_ميلد_3_وريتير_تيستس_تيست_اكتب_ينتيتيس_كسهتمل_نو_دوكتيب` | `meld3.test_meld3.WriterTests.test_write_entities_xhtml_no_doctype` | دالة |
| `ميلد_3_تيست_ميلد_3_وريتير_تيستس_تيست_اكتب_ينتيتيس_كسهتمل_ويث_دوكتيب` | `meld3.test_meld3.WriterTests.test_write_entities_xhtml_with_doctype` | دالة |
| `ميلد_3_تيست_ميلد_3_وريتير_تيستس_تيست_ريبلاك_ستروكتور` | `meld3.test_meld3.WriterTests.test_replace_structure` | دالة |
| `ميلد_3_تيست_ميلد_3_وريتير_تيستس_تيست_ريبلاك_نوستروكتور` | `meld3.test_meld3.WriterTests.test_replace_nostructure` | دالة |
| `ميلد_3_تيست_ميلد_3_وريتير_تيستس_تيست_كونتينت_ستروكتور` | `meld3.test_meld3.WriterTests.test_content_structure` | دالة |
| `ميلد_3_تيست_ميلد_3_وريتير_تيستس_تيست_كونتينت_نوستروكتور` | `meld3.test_meld3.WriterTests.test_content_nostructure` | دالة |
| `ميلد_3_تيست_ميلد_3_وريتير_تيستس_تيست_ونكنون_ينتيتي` | `meld3.test_meld3.WriterTests.test_unknown_entity` | دالة |
| `ميلد_3_تيست_ميلد_3_وريتير_تيستس_تيست_يسكاب_اتريب` | `meld3.test_meld3.WriterTests.test_escape_attrib` | دالة |
| `ميلد_3_تيست_ميلد_3_وريتير_تيستس_تيست_يسكاب_اتريب_ونيكوديرور` | `meld3.test_meld3.WriterTests.test_escape_attrib_unicodeerror` | دالة |
| `ميلد_3_تيست_ميلد_3_وريتير_تيستس_تيست_يسكاب_كداتا` | `meld3.test_meld3.WriterTests.test_escape_cdata` | دالة |
| `ميلد_3_تيست_ميلد_3_وريتير_تيستس_تيست_يسكاب_كداتا_ونيكوديرور` | `meld3.test_meld3.WriterTests.test_escape_cdata_unicodeerror` | دالة |
| `ميلد_3_دو_بارس` | `meld3.do_parse` | دالة |
| `ميلد_3_دوكتيب` | `meld3.doctype` | دالة |
| `ميلد_3_ديفريدوك` | `meld3.diffreduce` | دالة |
| `ميلد_3_ريبلاك` | `meld3.Replace` | دالة |
| `ميلد_3_شاريدلينيج` | `meld3.sharedlineage` | دالة |
| `ميلد_3_ميلد_تري_بويلدير` | `meld3.MeldTreeBuilder` | دالة |
| `ميلد_3_ميلد_تري_بويلدير_بدء` | `meld3.MeldTreeBuilder.start` | دالة |
| `ميلد_3_ميلد_تري_بويلدير_دوكتيب` | `meld3.MeldTreeBuilder.doctype` | دالة |
| `ميلد_3_ميلد_تري_بويلدير_كومينت` | `meld3.MeldTreeBuilder.comment` | دالة |
| `ميلد_3_ميلديتيراتور` | `meld3.melditerator` | دالة |
| `ميلد_3_ينكود` | `meld3.encode` | دالة |
| `ميلد_3_PY3` | `meld3.PY3` | ثابت |
