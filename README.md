Last updated: 2026-12-06

# مكتبة socid_extractor للغة APL

مكتبة socid_extractor للغة APL. كلمات عربية للغة APL تلف حزمة Python الحقيقية `socid_extractor`.

## التثبيت

```
عمار مكتبة تحميل socid_extractor
```

أو من داخل مشروعك:

```apl
استورد socid_extractor
```

## الاستخدام

المكتبة بتلف حزمة Python اسمها `socid_extractor`، فلازم تكون متسطبة:

```
pip install socid-extractor
```

## الكلمات اللي بتضيفها

**55 عنصراً عربياً** (الدوال: 51، الثوابت: 4).

| الكلمة | تقابل في Python | النوع |
|---|---|---|
| `سوسيد_يكستراكتور_اكتيفاتيون_جلب_تويتير_هيديرس` | `socid_extractor.activation.get_twitter_headers` | دالة |
| `سوسيد_يكستراكتور_اكتيفاتيون_جلب_فيميو_هيديرس` | `socid_extractor.activation.get_vimeo_headers` | دالة |
| `سوسيد_يكستراكتور_بلوجينس_حمّل_بلوجينس` | `socid_extractor.plugins.load_plugins` | دالة |
| `سوسيد_يكستراكتور_بوستبروسيسور_جرافاتار` | `socid_extractor.postprocessor.Gravatar` | دالة |
| `سوسيد_يكستراكتور_بوستبروسيسور_جرافاتار_بروسيس` | `socid_extractor.postprocessor.Gravatar.process` | دالة |
| `سوسيد_يكستراكتور_بوستبروسيسور_جرافاتار_ماك_مين_ورل` | `socid_extractor.postprocessor.Gravatar.make_main_url` | دالة |
| `سوسيد_يكستراكتور_بوستبروسيسور_جرافاتار_يكستراكت_يميل_هاش` | `socid_extractor.postprocessor.Gravatar.extract_email_hash` | دالة |
| `سوسيد_يكستراكتور_بوستبروسيسور_ستريب_ينفاليد_جرافاتار_ورلس` | `socid_extractor.postprocessor.StripInvalidGravatarUrls` | دالة |
| `سوسيد_يكستراكتور_بوستبروسيسور_ستريب_ينفاليد_جرافاتار_ورلس_بروسيس` | `socid_extractor.postprocessor.StripInvalidGravatarUrls.process` | دالة |
| `سوسيد_يكستراكتور_بوستبروسيسور_نورماليز_داتيس` | `socid_extractor.postprocessor.NormalizeDates` | دالة |
| `سوسيد_يكستراكتور_بوستبروسيسور_نورماليز_داتيس_بروسيس` | `socid_extractor.postprocessor.NormalizeDates.process` | دالة |
| `سوسيد_يكستراكتور_بوستبروسيسور_يانديكس_وسيرنام_إلى_يميل` | `socid_extractor.postprocessor.YandexUsernameToEmail` | دالة |
| `سوسيد_يكستراكتور_بوستبروسيسور_يانديكس_وسيرنام_إلى_يميل_بروسيس` | `socid_extractor.postprocessor.YandexUsernameToEmail.process` | دالة |
| `سوسيد_يكستراكتور_بوستبروسيسور_يميل_إلى_وسيرنام` | `socid_extractor.postprocessor.EmailToUsername` | دالة |
| `سوسيد_يكستراكتور_بوستبروسيسور_يميل_إلى_وسيرنام_بروسيس` | `socid_extractor.postprocessor.EmailToUsername.process` | دالة |
| `سوسيد_يكستراكتور_كلي_برينت_معلومات` | `socid_extractor.cli.print_info` | دالة |
| `سوسيد_يكستراكتور_كلي_جسونيفي_معلومات` | `socid_extractor.cli.jsonify_info` | دالة |
| `سوسيد_يكستراكتور_كلي_جلب_سيت_ريسبونس` | `socid_extractor.cli.get_site_response` | دالة |
| `سوسيد_يكستراكتور_كلي_شغّل` | `socid_extractor.cli.run` | دالة |
| `سوسيد_يكستراكتور_مين_بارس` | `socid_extractor.main.parse` | دالة |
| `سوسيد_يكستراكتور_مين_ترانسفورم` | `socid_extractor.main.transform` | دالة |
| `سوسيد_يكستراكتور_مين_طبّق_فيلدس` | `socid_extractor.main.map_fields` | دالة |
| `سوسيد_يكستراكتور_مين_موتات_ورل` | `socid_extractor.main.mutate_url` | دالة |
| `سوسيد_يكستراكتور_مين_يكستراكت` | `socid_extractor.main.extract` | دالة |
| `سوسيد_يكستراكتور_وتيلس_اربط_كوكيس` | `socid_extractor.utils.join_cookies` | دالة |
| `سوسيد_يكستراكتور_وتيلس_التالي_بيانات_باج_بروبس` | `socid_extractor.utils.next_data_page_props` | دالة |
| `سوسيد_يكستراكتور_وتيلس_بارس_تاريخ_ووقت` | `socid_extractor.utils.parse_datetime` | دالة |
| `سوسيد_يكستراكتور_وتيلس_بارس_كوكيس` | `socid_extractor.utils.parse_cookies` | دالة |
| `سوسيد_يكستراكتور_وتيلس_تشيك_يمبتي_وبجيكت` | `socid_extractor.utils.check_empty_object` | دالة |
| `سوسيد_يكستراكتور_وتيلس_جلب_ميميل_ويد` | `socid_extractor.utils.get_mymail_uid` | دالة |
| `سوسيد_يكستراكتور_وتيلس_جلب_وكوز_دومين` | `socid_extractor.utils.get_ucoz_domain` | دالة |
| `سوسيد_يكستراكتور_وتيلس_جلب_وكوز_وسيرلينك` | `socid_extractor.utils.get_ucoz_userlink` | دالة |
| `سوسيد_يكستراكتور_وتيلس_جلب_وكوز_ويد_نود` | `socid_extractor.utils.get_ucoz_uid_node` | دالة |
| `سوسيد_يكستراكتور_وتيلس_جلب_وكوز_يماج` | `socid_extractor.utils.get_ucoz_image` | دالة |
| `سوسيد_يكستراكتور_وتيلس_جلب_وكوز_يميل` | `socid_extractor.utils.get_ucoz_email` | دالة |
| `سوسيد_يكستراكتور_وتيلس_جلب_يانديكس_بروفيل_بيك` | `socid_extractor.utils.get_yandex_profile_pic` | دالة |
| `سوسيد_يكستراكتور_وتيلس_ديكود_يا_نص` | `socid_extractor.utils.decode_ya_str` | دالة |
| `سوسيد_يكستراكتور_وتيلس_ساف_ديب_جلب` | `socid_extractor.utils.safe_deep_get` | دالة |
| `سوسيد_يكستراكتور_وتيلس_لنك_بيو_التالي_بروبس` | `socid_extractor.utils.lnk_bio_next_props` | دالة |
| `سوسيد_يكستراكتور_وتيلس_هل_بار_جرافاتار_روت_ورل` | `socid_extractor.utils.is_bare_gravatar_root_url` | دالة |
| `سوسيد_يكستراكتور_وتيلس_هل_فاليد_جرافاتار_يميل_هاش` | `socid_extractor.utils.is_valid_gravatar_email_hash` | دالة |
| `سوسيد_يكستراكتور_وتيلس_يكستراكت_التالي_بيانات` | `socid_extractor.utils.extract_next_data` | دالة |
| `سوسيد_يكستراكتور_وتيلس_يكستراكت_بيريسكوب_ويد` | `socid_extractor.utils.extract_periscope_uid` | دالة |
| `سوسيد_يكستراكتور_وتيلس_يكستراكت_ديجيتس` | `socid_extractor.utils.extract_digits` | دالة |
| `سوسيد_يكستراكتور_وتيلس_يكستراكت_فاسيبوك_ويد` | `socid_extractor.utils.extract_facebook_uid` | دالة |
| `سوسيد_يكستراكتور_وتيلس_يمبورت_كوكيجار` | `socid_extractor.utils.import_cookiejar` | دالة |
| `سوسيد_يكستراكتور_وتيلس_يمجور_بروفيل_افاتار_ورل` | `socid_extractor.utils.imgur_profile_avatar_url` | دالة |
| `سوسيد_يكستراكتور_وتيلس_ينريتش_لينك` | `socid_extractor.utils.enrich_link` | دالة |
| `سوسيد_يكستراكتور_ورل_ريليفانك_تشيك_ورل_ريليفانك` | `socid_extractor.url_relevance.check_url_relevance` | دالة |
| `سوسيد_يكستراكتور_ي_فالباك_ريدوك_باج` | `socid_extractor.ai_fallback.reduce_page` | دالة |
| `سوسيد_يكستراكتور_ي_فالباك_يكستراكت_ويث_ي` | `socid_extractor.ai_fallback.extract_with_ai` | دالة |
| `سوسيد_يكستراكتور_ي_فالباك_MIN_CHARS` | `socid_extractor.ai_fallback.MIN_CHARS` | ثابت |
| `سوسيد_يكستراكتور_ي_فالباك_MODEL` | `socid_extractor.ai_fallback.MODEL` | ثابت |
| `سوسيد_يكستراكتور_ي_فالباك_بودجيت` | `socid_extractor.ai_fallback.BUDGET` | ثابت |
| `سوسيد_يكستراكتور_ي_فالباك_سيستيم_برومبت` | `socid_extractor.ai_fallback.SYSTEM_PROMPT` | ثابت |
