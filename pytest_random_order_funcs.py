"""مولّد تلقائياً — مكتبة pytest_random_order لـ APL.

مكتبة random_order للغة APL.

كل الأسماء وُلّدت آلياً من معرّفات الحزمة الحقيقية random_order، وتُرجم كل اسم إلى مسار
Python كامل. كل عنصر يشير إلى كائن Python حقيقي في الحزمة.
"""

import re

PYTEST_RANDOM_ORDER_FUNCS = {
    "عشوائي_وردير_إعداد_إعداد": "random_order.config.Config",
    "عشوائي_وردير_إعداد_إعداد_افتراضي_قيمة": "random_order.config.Config.default_value",
    "عشوائي_وردير_بلوجين_بيتيست_ادوبتيون": "random_order.plugin.pytest_addoption",
    "عشوائي_وردير_بلوجين_بيتيست_ريبورت_هيدير": "random_order.plugin.pytest_report_header",
    "عشوائي_وردير_بلوجين_بيتيست_كوليكتيون_موديفيتيمس": "random_order.plugin.pytest_collection_modifyitems",
    "عشوائي_وردير_بلوجين_بيتيست_كونفيجور": "random_order.plugin.pytest_configure",
    "عشوائي_وردير_بوكيت_أنواع_بوكيت_نوع_مفتاح": "random_order.bucket_types.bucket_type_key",
    "عشوائي_وردير_بوكيت_أنواع_جلب_بارينت_مفتاح": "random_order.bucket_types.get_parent_key",
    "عشوائي_وردير_بوكيت_أنواع_جلب_باكاج_مفتاح": "random_order.bucket_types.get_package_key",
    "عشوائي_وردير_بوكيت_أنواع_جلب_جراندبارينت_مفتاح": "random_order.bucket_types.get_grandparent_key",
    "عشوائي_وردير_بوكيت_أنواع_جلب_جلوبال_مفتاح": "random_order.bucket_types.get_global_key",
    "عشوائي_وردير_بوكيت_أنواع_جلب_كلاس_مفتاح": "random_order.bucket_types.get_class_key",
    "عشوائي_وردير_بوكيت_أنواع_جلب_لاشيء_مفتاح": "random_order.bucket_types.get_none_key",
    "عشوائي_وردير_بوكيت_أنواع_جلب_مودول_مفتاح": "random_order.bucket_types.get_module_key",
    "عشوائي_وردير_ذاكرة_مؤقتة_بروسيس_فيليد_أول_آخر_فيليد": "random_order.cache.process_failed_first_last_failed",
    "عشوائي_وردير_شوفلير_عنصر_مفتاح": "random_order.shuffler.ItemKey",
    "عشوائي_وردير_كسديست_كسديست_هوكس": "random_order.xdist.XdistHooks",
    "عشوائي_وردير_كسديست_كسديست_هوكس_بيتيست_كونفيجور_نود": "random_order.xdist.XdistHooks.pytest_configure_node",
}

PYTEST_RANDOM_ORDER_CONSTS = {
    "عشوائي_وردير_ذاكرة_مؤقتة_فيليد_FIRST_LAST_فيليد_بوكيت_KEY": "random_order.cache.FAILED_FIRST_LAST_FAILED_BUCKET_KEY",
    "عشوائي_وردير_شوفلير_فيليد_FIRST_LAST_فيليد_بوكيت_KEY": "random_order.shuffler.FAILED_FIRST_LAST_FAILED_BUCKET_KEY",
}

IMPORT_MODULES = ['random_order', 'random_order.bucket_types', 'random_order.cache', 'random_order.config', 'random_order.plugin', 'random_order.shuffler', 'random_order.xdist']
IMPORT_CHECK = r"(?<![\w.])(?:random_order)\."
IMPORT_STATEMENT = "import " + ", ".join(IMPORT_MODULES)

PYTEST_RANDOM_ORDER_HELP = [
    "# pytest_random_order - مكتبة random_order للغة APL",
]

_PYTEST_RANDOM_ORDER_TOKEN = re.compile(
    r"(?P<dot>\.)?"
    r"(?P<word>(?!\d)[\w\u064B-\u065F\u0670]+)"
    r"(?P<open>\s*\()?"
)

USER_NAMES = set()


def _pytest_random_order_replace(match):
    dot = match.group("dot")
    word = match.group("word")
    open_paren = match.group("open")
    if word in USER_NAMES:
        return match.group(0)
    if dot:
        return match.group(0)
    if word in PYTEST_RANDOM_ORDER_CONSTS:
        return PYTEST_RANDOM_ORDER_CONSTS[word]
    if word in PYTEST_RANDOM_ORDER_FUNCS:
        return PYTEST_RANDOM_ORDER_FUNCS[word] + (open_paren or "")
    return match.group(0)


def PYTEST_RANDOM_ORDER_SUBSTITUTE(text):
    """يترجم كلمات المكتبة في نص واحد ويُرجع المترجم."""
    if not text:
        return text
    return _PYTEST_RANDOM_ORDER_TOKEN.sub(_pytest_random_order_replace, text)
