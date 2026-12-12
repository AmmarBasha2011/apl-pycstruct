# مكتبة pycstruct للغة APL

مكتبة pycstruct للغة APL. كلمات عربية للغة APL تلف حزمة Python الحقيقية `pycstruct`.

## التثبيت

```
عمار مكتبة تحميل pycstruct
```

أو من داخل مشروعك:

```apl
استورد pycstruct
```

## الاستخدام

المكتبة بتلف حزمة Python اسمها `pycstruct`، فلازم تكون متسطبة:

```
pip install pycstruct
```

## الكلمات اللي بتضيفها

**45 عنصراً عربياً** (الدوال: 45، الثوابت: 0).

| الكلمة | تقابل في Python | النوع |
|---|---|---|
| `بيكستروكت_بيكستروكت_اري_ديف` | `pycstruct.pycstruct.ArrayDef` | دالة |
| `بيكستروكت_بيكستروكت_اري_ديف_حجم` | `pycstruct.pycstruct.ArrayDef.size` | دالة |
| `بيكستروكت_بيكستروكت_اري_ديف_دتيب` | `pycstruct.pycstruct.ArrayDef.dtype` | دالة |
| `بيكستروكت_بيكستروكت_اري_ديف_ديسيرياليز` | `pycstruct.pycstruct.ArrayDef.deserialize` | دالة |
| `بيكستروكت_بيكستروكت_اري_ديف_سيرياليز` | `pycstruct.pycstruct.ArrayDef.serialize` | دالة |
| `بيكستروكت_بيكستروكت_اري_ديف_ينستانك` | `pycstruct.pycstruct.ArrayDef.instance` | دالة |
| `بيكستروكت_بيكستروكت_باسيك_نوع_ديف` | `pycstruct.pycstruct.BasicTypeDef` | دالة |
| `بيكستروكت_بيكستروكت_باسيك_نوع_ديف_حجم` | `pycstruct.pycstruct.BasicTypeDef.size` | دالة |
| `بيكستروكت_بيكستروكت_باسيك_نوع_ديف_دتيب` | `pycstruct.pycstruct.BasicTypeDef.dtype` | دالة |
| `بيكستروكت_بيكستروكت_باسيك_نوع_ديف_ديسيرياليز` | `pycstruct.pycstruct.BasicTypeDef.deserialize` | دالة |
| `بيكستروكت_بيكستروكت_باسيك_نوع_ديف_سيرياليز` | `pycstruct.pycstruct.BasicTypeDef.serialize` | دالة |
| `بيكستروكت_بيكستروكت_بيتفيلد_ديف` | `pycstruct.pycstruct.BitfieldDef` | دالة |
| `بيكستروكت_بيكستروكت_بيتفيلد_ديف_أضف` | `pycstruct.pycstruct.BitfieldDef.add` | دالة |
| `بيكستروكت_بيكستروكت_بيتفيلد_ديف_إنشاء_يمبتي_بيانات` | `pycstruct.pycstruct.BitfieldDef.create_empty_data` | دالة |
| `بيكستروكت_بيكستروكت_بيتفيلد_ديف_اسيجنيد_بيتس` | `pycstruct.pycstruct.BitfieldDef.assigned_bits` | دالة |
| `بيكستروكت_بيكستروكت_بيتفيلد_ديف_حجم` | `pycstruct.pycstruct.BitfieldDef.size` | دالة |
| `بيكستروكت_بيكستروكت_بيتفيلد_ديف_ديسيرياليز` | `pycstruct.pycstruct.BitfieldDef.deserialize` | دالة |
| `بيكستروكت_بيكستروكت_بيتفيلد_ديف_سيرياليز` | `pycstruct.pycstruct.BitfieldDef.serialize` | دالة |
| `بيكستروكت_بيكستروكت_بيتفيلد_ديف_ينستانك` | `pycstruct.pycstruct.BitfieldDef.instance` | دالة |
| `بيكستروكت_بيكستروكت_ستروكت_ديف` | `pycstruct.pycstruct.StructDef` | دالة |
| `بيكستروكت_بيكستروكت_ستروكت_ديف_أضف` | `pycstruct.pycstruct.StructDef.add` | دالة |
| `بيكستروكت_بيكستروكت_ستروكت_ديف_إنشاء_يمبتي_بيانات` | `pycstruct.pycstruct.StructDef.create_empty_data` | دالة |
| `بيكستروكت_بيكستروكت_ستروكت_ديف_احذف_إلى` | `pycstruct.pycstruct.StructDef.remove_to` | دالة |
| `بيكستروكت_بيكستروكت_ستروكت_ديف_احذف_فروم` | `pycstruct.pycstruct.StructDef.remove_from` | دالة |
| `بيكستروكت_بيكستروكت_ستروكت_ديف_جلب_فيلد_نوع` | `pycstruct.pycstruct.StructDef.get_field_type` | دالة |
| `بيكستروكت_بيكستروكت_ستروكت_ديف_حجم` | `pycstruct.pycstruct.StructDef.size` | دالة |
| `بيكستروكت_بيكستروكت_ستروكت_ديف_دتيب` | `pycstruct.pycstruct.StructDef.dtype` | دالة |
| `بيكستروكت_بيكستروكت_ستروكت_ديف_ديسيرياليز` | `pycstruct.pycstruct.StructDef.deserialize` | دالة |
| `بيكستروكت_بيكستروكت_ستروكت_ديف_سيرياليز` | `pycstruct.pycstruct.StructDef.serialize` | دالة |
| `بيكستروكت_بيكستروكت_ستروكت_ديف_ينستانك` | `pycstruct.pycstruct.StructDef.instance` | دالة |
| `بيكستروكت_بيكستروكت_نص_ديف` | `pycstruct.pycstruct.StringDef` | دالة |
| `بيكستروكت_بيكستروكت_نص_ديف_حجم` | `pycstruct.pycstruct.StringDef.size` | دالة |
| `بيكستروكت_بيكستروكت_نص_ديف_دتيب` | `pycstruct.pycstruct.StringDef.dtype` | دالة |
| `بيكستروكت_بيكستروكت_نص_ديف_ديسيرياليز` | `pycstruct.pycstruct.StringDef.deserialize` | دالة |
| `بيكستروكت_بيكستروكت_نص_ديف_سيرياليز` | `pycstruct.pycstruct.StringDef.serialize` | دالة |
| `بيكستروكت_بيكستروكت_ينوم_ديف` | `pycstruct.pycstruct.EnumDef` | دالة |
| `بيكستروكت_بيكستروكت_ينوم_ديف_أضف` | `pycstruct.pycstruct.EnumDef.add` | دالة |
| `بيكستروكت_بيكستروكت_ينوم_ديف_جلب_اسم` | `pycstruct.pycstruct.EnumDef.get_name` | دالة |
| `بيكستروكت_بيكستروكت_ينوم_ديف_جلب_قيمة` | `pycstruct.pycstruct.EnumDef.get_value` | دالة |
| `بيكستروكت_بيكستروكت_ينوم_ديف_حجم` | `pycstruct.pycstruct.EnumDef.size` | دالة |
| `بيكستروكت_بيكستروكت_ينوم_ديف_ديسيرياليز` | `pycstruct.pycstruct.EnumDef.deserialize` | دالة |
| `بيكستروكت_بيكستروكت_ينوم_ديف_سيرياليز` | `pycstruct.pycstruct.EnumDef.serialize` | دالة |
| `بيكستروكت_كبارسير_بارس_ملف` | `pycstruct.cparser.parse_file` | دالة |
| `بيكستروكت_كبارسير_بارس_نص` | `pycstruct.cparser.parse_str` | دالة |
| `بيكستروكت_ينستانك_ينستانك` | `pycstruct.instance.Instance` | دالة |
