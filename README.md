Last updated: 2026-12-04

# مكتبة courts_db للغة APL

مكتبة courts_db للغة APL. كلمات عربية للغة APL تلف حزمة Python الحقيقية `courts_db`.

## التثبيت

```
عمار مكتبة تحميل courts_db
```

أو من داخل مشروعك:

```apl
استورد courts_db
```

## الاستخدام

المكتبة بتلف حزمة Python اسمها `courts_db`، فلازم تكون متسطبة:

```
pip install courts-db
```

## الكلمات اللي بتضيفها

**12 عنصراً عربياً** (الدوال: 12، الثوابت: 0).

| الكلمة | تقابل في Python | النوع |
|---|---|---|
| `كاورتس_دب_جد_كاورت` | `courts_db.find_court` | دالة |
| `كاورتس_دب_جد_كاورت_حسب_يد` | `courts_db.find_court_by_id` | دالة |
| `كاورتس_دب_جد_كاورت_يدس_حسب_اسم` | `courts_db.find_court_ids_by_name` | دالة |
| `كاورتس_دب_ريدوك_كاورت_قائمة` | `courts_db.reduce_court_list` | دالة |
| `كاورتس_دب_صفّي_كاورتس_حسب_بانكروبتسي` | `courts_db.filter_courts_by_bankruptcy` | دالة |
| `كاورتس_دب_صفّي_كاورتس_حسب_تاريخ` | `courts_db.filter_courts_by_date` | دالة |
| `كاورتس_دب_موديلس_تاريخ_مدى` | `courts_db.models.DateRange` | دالة |
| `كاورتس_دب_موديلس_كاورت_قاموس` | `courts_db.models.CourtDict` | دالة |
| `كاورتس_دب_نص_وتيلس_ستريب_بونك` | `courts_db.text_utils.strip_punc` | دالة |
| `كاورتس_دب_وتيلس_جاثير_ريجيكسيس` | `courts_db.utils.gather_regexes` | دالة |
| `كاورتس_دب_وتيلس_حمّل_كاورتس_دب` | `courts_db.utils.load_courts_db` | دالة |
| `كاورتس_دب_وتيلس_ماك_كاورت_ديكتيوناري` | `courts_db.utils.make_court_dictionary` | دالة |
