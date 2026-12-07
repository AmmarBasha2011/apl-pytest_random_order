# مكتبة pytest_random_order للغة APL

مكتبة random_order للغة APL. كلمات عربية للغة APL تلف حزمة Python الحقيقية `random_order`.

## التثبيت

```
عمار مكتبة تحميل pytest_random_order
```

أو من داخل مشروعك:

```apl
استورد random_order
```

## الاستخدام

المكتبة بتلف حزمة Python اسمها `random_order`، فلازم تكون متسطبة:

```
pip install pytest-random-order
```

## الكلمات اللي بتضيفها

**20 عنصراً عربياً** (الدوال: 18، الثوابت: 2).

| الكلمة | تقابل في Python | النوع |
|---|---|---|
| `عشوائي_وردير_إعداد_إعداد` | `random_order.config.Config` | دالة |
| `عشوائي_وردير_إعداد_إعداد_افتراضي_قيمة` | `random_order.config.Config.default_value` | دالة |
| `عشوائي_وردير_بلوجين_بيتيست_ادوبتيون` | `random_order.plugin.pytest_addoption` | دالة |
| `عشوائي_وردير_بلوجين_بيتيست_ريبورت_هيدير` | `random_order.plugin.pytest_report_header` | دالة |
| `عشوائي_وردير_بلوجين_بيتيست_كوليكتيون_موديفيتيمس` | `random_order.plugin.pytest_collection_modifyitems` | دالة |
| `عشوائي_وردير_بلوجين_بيتيست_كونفيجور` | `random_order.plugin.pytest_configure` | دالة |
| `عشوائي_وردير_بوكيت_أنواع_بوكيت_نوع_مفتاح` | `random_order.bucket_types.bucket_type_key` | دالة |
| `عشوائي_وردير_بوكيت_أنواع_جلب_بارينت_مفتاح` | `random_order.bucket_types.get_parent_key` | دالة |
| `عشوائي_وردير_بوكيت_أنواع_جلب_باكاج_مفتاح` | `random_order.bucket_types.get_package_key` | دالة |
| `عشوائي_وردير_بوكيت_أنواع_جلب_جراندبارينت_مفتاح` | `random_order.bucket_types.get_grandparent_key` | دالة |
| `عشوائي_وردير_بوكيت_أنواع_جلب_جلوبال_مفتاح` | `random_order.bucket_types.get_global_key` | دالة |
| `عشوائي_وردير_بوكيت_أنواع_جلب_كلاس_مفتاح` | `random_order.bucket_types.get_class_key` | دالة |
| `عشوائي_وردير_بوكيت_أنواع_جلب_لاشيء_مفتاح` | `random_order.bucket_types.get_none_key` | دالة |
| `عشوائي_وردير_بوكيت_أنواع_جلب_مودول_مفتاح` | `random_order.bucket_types.get_module_key` | دالة |
| `عشوائي_وردير_ذاكرة_مؤقتة_بروسيس_فيليد_أول_آخر_فيليد` | `random_order.cache.process_failed_first_last_failed` | دالة |
| `عشوائي_وردير_شوفلير_عنصر_مفتاح` | `random_order.shuffler.ItemKey` | دالة |
| `عشوائي_وردير_كسديست_كسديست_هوكس` | `random_order.xdist.XdistHooks` | دالة |
| `عشوائي_وردير_كسديست_كسديست_هوكس_بيتيست_كونفيجور_نود` | `random_order.xdist.XdistHooks.pytest_configure_node` | دالة |
| `عشوائي_وردير_ذاكرة_مؤقتة_فيليد_FIRST_LAST_فيليد_بوكيت_KEY` | `random_order.cache.FAILED_FIRST_LAST_FAILED_BUCKET_KEY` | ثابت |
| `عشوائي_وردير_شوفلير_فيليد_FIRST_LAST_فيليد_بوكيت_KEY` | `random_order.shuffler.FAILED_FIRST_LAST_FAILED_BUCKET_KEY` | ثابت |
