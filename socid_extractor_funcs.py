"""مولّد تلقائياً — مكتبة socid_extractor لـ APL.

مكتبة socid_extractor للغة APL.

كل الأسماء وُلّدت آلياً من معرّفات الحزمة الحقيقية socid_extractor، وتُرجم كل اسم إلى مسار
Python كامل. كل عنصر يشير إلى كائن Python حقيقي في الحزمة.
"""

import re

SOCID_EXTRACTOR_FUNCS = {
    "سوسيد_يكستراكتور_اكتيفاتيون_جلب_تويتير_هيديرس": "socid_extractor.activation.get_twitter_headers",
    "سوسيد_يكستراكتور_اكتيفاتيون_جلب_فيميو_هيديرس": "socid_extractor.activation.get_vimeo_headers",
    "سوسيد_يكستراكتور_بلوجينس_حمّل_بلوجينس": "socid_extractor.plugins.load_plugins",
    "سوسيد_يكستراكتور_بوستبروسيسور_جرافاتار": "socid_extractor.postprocessor.Gravatar",
    "سوسيد_يكستراكتور_بوستبروسيسور_جرافاتار_بروسيس": "socid_extractor.postprocessor.Gravatar.process",
    "سوسيد_يكستراكتور_بوستبروسيسور_جرافاتار_ماك_مين_ورل": "socid_extractor.postprocessor.Gravatar.make_main_url",
    "سوسيد_يكستراكتور_بوستبروسيسور_جرافاتار_يكستراكت_يميل_هاش": "socid_extractor.postprocessor.Gravatar.extract_email_hash",
    "سوسيد_يكستراكتور_بوستبروسيسور_ستريب_ينفاليد_جرافاتار_ورلس": "socid_extractor.postprocessor.StripInvalidGravatarUrls",
    "سوسيد_يكستراكتور_بوستبروسيسور_ستريب_ينفاليد_جرافاتار_ورلس_بروسيس": "socid_extractor.postprocessor.StripInvalidGravatarUrls.process",
    "سوسيد_يكستراكتور_بوستبروسيسور_نورماليز_داتيس": "socid_extractor.postprocessor.NormalizeDates",
    "سوسيد_يكستراكتور_بوستبروسيسور_نورماليز_داتيس_بروسيس": "socid_extractor.postprocessor.NormalizeDates.process",
    "سوسيد_يكستراكتور_بوستبروسيسور_يانديكس_وسيرنام_إلى_يميل": "socid_extractor.postprocessor.YandexUsernameToEmail",
    "سوسيد_يكستراكتور_بوستبروسيسور_يانديكس_وسيرنام_إلى_يميل_بروسيس": "socid_extractor.postprocessor.YandexUsernameToEmail.process",
    "سوسيد_يكستراكتور_بوستبروسيسور_يميل_إلى_وسيرنام": "socid_extractor.postprocessor.EmailToUsername",
    "سوسيد_يكستراكتور_بوستبروسيسور_يميل_إلى_وسيرنام_بروسيس": "socid_extractor.postprocessor.EmailToUsername.process",
    "سوسيد_يكستراكتور_كلي_برينت_معلومات": "socid_extractor.cli.print_info",
    "سوسيد_يكستراكتور_كلي_جسونيفي_معلومات": "socid_extractor.cli.jsonify_info",
    "سوسيد_يكستراكتور_كلي_جلب_سيت_ريسبونس": "socid_extractor.cli.get_site_response",
    "سوسيد_يكستراكتور_كلي_شغّل": "socid_extractor.cli.run",
    "سوسيد_يكستراكتور_مين_بارس": "socid_extractor.main.parse",
    "سوسيد_يكستراكتور_مين_ترانسفورم": "socid_extractor.main.transform",
    "سوسيد_يكستراكتور_مين_طبّق_فيلدس": "socid_extractor.main.map_fields",
    "سوسيد_يكستراكتور_مين_موتات_ورل": "socid_extractor.main.mutate_url",
    "سوسيد_يكستراكتور_مين_يكستراكت": "socid_extractor.main.extract",
    "سوسيد_يكستراكتور_وتيلس_اربط_كوكيس": "socid_extractor.utils.join_cookies",
    "سوسيد_يكستراكتور_وتيلس_التالي_بيانات_باج_بروبس": "socid_extractor.utils.next_data_page_props",
    "سوسيد_يكستراكتور_وتيلس_بارس_تاريخ_ووقت": "socid_extractor.utils.parse_datetime",
    "سوسيد_يكستراكتور_وتيلس_بارس_كوكيس": "socid_extractor.utils.parse_cookies",
    "سوسيد_يكستراكتور_وتيلس_تشيك_يمبتي_وبجيكت": "socid_extractor.utils.check_empty_object",
    "سوسيد_يكستراكتور_وتيلس_جلب_ميميل_ويد": "socid_extractor.utils.get_mymail_uid",
    "سوسيد_يكستراكتور_وتيلس_جلب_وكوز_دومين": "socid_extractor.utils.get_ucoz_domain",
    "سوسيد_يكستراكتور_وتيلس_جلب_وكوز_وسيرلينك": "socid_extractor.utils.get_ucoz_userlink",
    "سوسيد_يكستراكتور_وتيلس_جلب_وكوز_ويد_نود": "socid_extractor.utils.get_ucoz_uid_node",
    "سوسيد_يكستراكتور_وتيلس_جلب_وكوز_يماج": "socid_extractor.utils.get_ucoz_image",
    "سوسيد_يكستراكتور_وتيلس_جلب_وكوز_يميل": "socid_extractor.utils.get_ucoz_email",
    "سوسيد_يكستراكتور_وتيلس_جلب_يانديكس_بروفيل_بيك": "socid_extractor.utils.get_yandex_profile_pic",
    "سوسيد_يكستراكتور_وتيلس_ديكود_يا_نص": "socid_extractor.utils.decode_ya_str",
    "سوسيد_يكستراكتور_وتيلس_ساف_ديب_جلب": "socid_extractor.utils.safe_deep_get",
    "سوسيد_يكستراكتور_وتيلس_لنك_بيو_التالي_بروبس": "socid_extractor.utils.lnk_bio_next_props",
    "سوسيد_يكستراكتور_وتيلس_هل_بار_جرافاتار_روت_ورل": "socid_extractor.utils.is_bare_gravatar_root_url",
    "سوسيد_يكستراكتور_وتيلس_هل_فاليد_جرافاتار_يميل_هاش": "socid_extractor.utils.is_valid_gravatar_email_hash",
    "سوسيد_يكستراكتور_وتيلس_يكستراكت_التالي_بيانات": "socid_extractor.utils.extract_next_data",
    "سوسيد_يكستراكتور_وتيلس_يكستراكت_بيريسكوب_ويد": "socid_extractor.utils.extract_periscope_uid",
    "سوسيد_يكستراكتور_وتيلس_يكستراكت_ديجيتس": "socid_extractor.utils.extract_digits",
    "سوسيد_يكستراكتور_وتيلس_يكستراكت_فاسيبوك_ويد": "socid_extractor.utils.extract_facebook_uid",
    "سوسيد_يكستراكتور_وتيلس_يمبورت_كوكيجار": "socid_extractor.utils.import_cookiejar",
    "سوسيد_يكستراكتور_وتيلس_يمجور_بروفيل_افاتار_ورل": "socid_extractor.utils.imgur_profile_avatar_url",
    "سوسيد_يكستراكتور_وتيلس_ينريتش_لينك": "socid_extractor.utils.enrich_link",
    "سوسيد_يكستراكتور_ورل_ريليفانك_تشيك_ورل_ريليفانك": "socid_extractor.url_relevance.check_url_relevance",
    "سوسيد_يكستراكتور_ي_فالباك_ريدوك_باج": "socid_extractor.ai_fallback.reduce_page",
    "سوسيد_يكستراكتور_ي_فالباك_يكستراكت_ويث_ي": "socid_extractor.ai_fallback.extract_with_ai",
}

SOCID_EXTRACTOR_CONSTS = {
    "سوسيد_يكستراكتور_ي_فالباك_MIN_CHARS": "socid_extractor.ai_fallback.MIN_CHARS",
    "سوسيد_يكستراكتور_ي_فالباك_MODEL": "socid_extractor.ai_fallback.MODEL",
    "سوسيد_يكستراكتور_ي_فالباك_بودجيت": "socid_extractor.ai_fallback.BUDGET",
    "سوسيد_يكستراكتور_ي_فالباك_سيستيم_برومبت": "socid_extractor.ai_fallback.SYSTEM_PROMPT",
}

IMPORT_MODULES = ['socid_extractor', 'socid_extractor.activation', 'socid_extractor.ai_fallback', 'socid_extractor.cli', 'socid_extractor.main', 'socid_extractor.plugins', 'socid_extractor.postprocessor', 'socid_extractor.url_relevance', 'socid_extractor.utils']
IMPORT_CHECK = r"(?<![\w.])(?:socid_extractor)\."
IMPORT_STATEMENT = "import " + ", ".join(IMPORT_MODULES)

SOCID_EXTRACTOR_HELP = [
    "# socid_extractor - مكتبة socid_extractor للغة APL",
]

_SOCID_EXTRACTOR_TOKEN = re.compile(
    r"(?P<dot>\.)?"
    r"(?P<word>(?!\d)[\w\u064B-\u065F\u0670]+)"
    r"(?P<open>\s*\()?"
)

USER_NAMES = set()


def _socid_extractor_replace(match):
    dot = match.group("dot")
    word = match.group("word")
    open_paren = match.group("open")
    if word in USER_NAMES:
        return match.group(0)
    if dot:
        return match.group(0)
    if word in SOCID_EXTRACTOR_CONSTS:
        return SOCID_EXTRACTOR_CONSTS[word]
    if word in SOCID_EXTRACTOR_FUNCS:
        return SOCID_EXTRACTOR_FUNCS[word] + (open_paren or "")
    return match.group(0)


def SOCID_EXTRACTOR_SUBSTITUTE(text):
    """يترجم كلمات المكتبة في نص واحد ويُرجع المترجم."""
    if not text:
        return text
    return _SOCID_EXTRACTOR_TOKEN.sub(_socid_extractor_replace, text)
