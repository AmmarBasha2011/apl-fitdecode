# مكتبة fitdecode للغة APL

مكتبة fitdecode للغة APL. كلمات عربية للغة APL تلف حزمة Python الحقيقية `fitdecode`.

## التثبيت

```
عمار مكتبة تحميل fitdecode
```

أو من داخل مشروعك:

```apl
استورد fitdecode
```

## الاستخدام

المكتبة بتلف حزمة Python اسمها `fitdecode`، فلازم تكون متسطبة:

```
pip install fitdecode
```

## الكلمات اللي بتضيفها

**98 عنصراً عربياً** (الدوال: 74، الثوابت: 24).

| الكلمة | تقابل في Python | النوع |
|---|---|---|
| `فيتديكود_أنواع_أساس_نوع` | `fitdecode.types.BaseType` | دالة |
| `فيتديكود_أنواع_بارس_نص` | `fitdecode.types.parse_string` | دالة |
| `فيتديكود_أنواع_ديف_فيلد` | `fitdecode.types.DevField` | دالة |
| `فيتديكود_أنواع_ديف_فيلد_ديفينيتيون` | `fitdecode.types.DevFieldDefinition` | دالة |
| `فيتديكود_أنواع_ريفيرينك_فيلد` | `fitdecode.types.ReferenceField` | دالة |
| `فيتديكود_أنواع_سوب_فيلد` | `fitdecode.types.SubField` | دالة |
| `فيتديكود_أنواع_فيلد` | `fitdecode.types.Field` | دالة |
| `فيتديكود_أنواع_فيلد_بيانات` | `fitdecode.types.FieldData` | دالة |
| `فيتديكود_أنواع_فيلد_بيانات_هل_ناميد` | `fitdecode.types.FieldData.is_named` | دالة |
| `فيتديكود_أنواع_فيلد_ديفينيتيون` | `fitdecode.types.FieldDefinition` | دالة |
| `فيتديكود_أنواع_فيلد_نوع` | `fitdecode.types.FieldType` | دالة |
| `فيتديكود_أنواع_كومبونينت_فيلد` | `fitdecode.types.ComponentField` | دالة |
| `فيتديكود_أنواع_كومبونينت_فيلد_ريندير` | `fitdecode.types.ComponentField.render` | دالة |
| `فيتديكود_أنواع_ميساج_نوع` | `fitdecode.types.MessageType` | دالة |
| `فيتديكود_بروسيسورس_افتراضي_بيانات_بروسيسور` | `fitdecode.processors.DefaultDataProcessor` | دالة |
| `فيتديكود_بروسيسورس_افتراضي_بيانات_بروسيسور_بروسيس_ميساج_هر` | `fitdecode.processors.DefaultDataProcessor.process_message_hr` | دالة |
| `فيتديكود_بروسيسورس_افتراضي_بيانات_بروسيسور_بروسيس_نوع_تاريخ_وقت` | `fitdecode.processors.DefaultDataProcessor.process_type_date_time` | دالة |
| `فيتديكود_بروسيسورس_افتراضي_بيانات_بروسيسور_بروسيس_نوع_لوكال_تاريخ_وقت` | `fitdecode.processors.DefaultDataProcessor.process_type_local_date_time` | دالة |
| `فيتديكود_بروسيسورس_افتراضي_بيانات_بروسيسور_بروسيس_نوع_لوكالتيم_ينتو_يوم` | `fitdecode.processors.DefaultDataProcessor.process_type_localtime_into_day` | دالة |
| `فيتديكود_بروسيسورس_افتراضي_بيانات_بروسيسور_بروسيس_نوع_منطقي` | `fitdecode.processors.DefaultDataProcessor.process_type_bool` | دالة |
| `فيتديكود_بروسيسورس_بيانات_بروسيسور_أساس` | `fitdecode.processors.DataProcessorBase` | دالة |
| `فيتديكود_بروسيسورس_بيانات_بروسيسور_أساس_عند_بروسيس_فيلد` | `fitdecode.processors.DataProcessorBase.on_process_field` | دالة |
| `فيتديكود_بروسيسورس_بيانات_بروسيسور_أساس_عند_بروسيس_ميساج` | `fitdecode.processors.DataProcessorBase.on_process_message` | دالة |
| `فيتديكود_بروسيسورس_بيانات_بروسيسور_أساس_عند_بروسيس_نوع` | `fitdecode.processors.DataProcessorBase.on_process_type` | دالة |
| `فيتديكود_بروسيسورس_بيانات_بروسيسور_أساس_عند_بروسيس_ونيت` | `fitdecode.processors.DataProcessorBase.on_process_unit` | دالة |
| `فيتديكود_بروسيسورس_بيانات_بروسيسور_أساس_عند_كرك` | `fitdecode.processors.DataProcessorBase.on_crc` | دالة |
| `فيتديكود_بروسيسورس_بيانات_بروسيسور_أساس_عند_هيدير` | `fitdecode.processors.DataProcessorBase.on_header` | دالة |
| `فيتديكود_بروسيسورس_ستاندارد_ونيتس_بيانات_بروسيسور` | `fitdecode.processors.StandardUnitsDataProcessor` | دالة |
| `فيتديكود_بروسيسورس_ستاندارد_ونيتس_بيانات_بروسيسور_بروسيس_فيلد_إجمالي_ديستانك` | `fitdecode.processors.StandardUnitsDataProcessor.process_field_total_distance` | دالة |
| `فيتديكود_بروسيسورس_ستاندارد_ونيتس_بيانات_بروسيسور_بروسيس_فيلد_ديستانك` | `fitdecode.processors.StandardUnitsDataProcessor.process_field_distance` | دالة |
| `فيتديكود_بروسيسورس_ستاندارد_ونيتس_بيانات_بروسيسور_بروسيس_فيلد_سبيد` | `fitdecode.processors.StandardUnitsDataProcessor.process_field_speed` | دالة |
| `فيتديكود_بروسيسورس_ستاندارد_ونيتس_بيانات_بروسيسور_بروسيس_ونيتس_سيميسيركليس` | `fitdecode.processors.StandardUnitsDataProcessor.process_units_semicircles` | دالة |
| `فيتديكود_بروسيسورس_ستاندارد_ونيتس_بيانات_بروسيسور_عند_بروسيس_فيلد` | `fitdecode.processors.StandardUnitsDataProcessor.on_process_field` | دالة |
| `فيتديكود_ريدير_خطأ_هاندلينج` | `fitdecode.reader.ErrorHandling` | دالة |
| `فيتديكود_ريدير_ريكورد_هيدير` | `fitdecode.reader.RecordHeader` | دالة |
| `فيتديكود_ريدير_فيت_ريدير` | `fitdecode.reader.FitReader` | دالة |
| `فيتديكود_ريدير_فيت_ريدير_أغلق` | `fitdecode.reader.FitReader.close` | دالة |
| `فيتديكود_ريدير_كرك_تشيك` | `fitdecode.reader.CrcCheck` | دالة |
| `فيتديكود_ريكوردس_فيت_CRC` | `fitdecode.records.FitCRC` | دالة |
| `فيتديكود_ريكوردس_فيت_بيانات_ميساج` | `fitdecode.records.FitDataMessage` | دالة |
| `فيتديكود_ريكوردس_فيت_بيانات_ميساج_جلب_راو_قيمة` | `fitdecode.records.FitDataMessage.get_raw_value` | دالة |
| `فيتديكود_ريكوردس_فيت_بيانات_ميساج_جلب_فيلد` | `fitdecode.records.FitDataMessage.get_field` | دالة |
| `فيتديكود_ريكوردس_فيت_بيانات_ميساج_جلب_فيلدس` | `fitdecode.records.FitDataMessage.get_fields` | دالة |
| `فيتديكود_ريكوردس_فيت_بيانات_ميساج_جلب_قيم` | `fitdecode.records.FitDataMessage.get_values` | دالة |
| `فيتديكود_ريكوردس_فيت_بيانات_ميساج_جلب_قيمة` | `fitdecode.records.FitDataMessage.get_value` | دالة |
| `فيتديكود_ريكوردس_فيت_بيانات_ميساج_يملك_فيلد` | `fitdecode.records.FitDataMessage.has_field` | دالة |
| `فيتديكود_ريكوردس_فيت_ديفينيتيون_ميساج` | `fitdecode.records.FitDefinitionMessage` | دالة |
| `فيتديكود_ريكوردس_فيت_مقطع` | `fitdecode.records.FitChunk` | دالة |
| `فيتديكود_ريكوردس_فيت_هيدير` | `fitdecode.records.FitHeader` | دالة |
| `فيتديكود_كمد_فيتجسون_بارس_ارجس` | `fitdecode.cmd.fitjson.parse_args` | دالة |
| `فيتديكود_كمد_فيتجسون_بارس_صفّي_ارجس` | `fitdecode.cmd.fitjson.parse_filter_args` | دالة |
| `فيتديكود_كمد_فيتجسون_ريكورد_JSON_ينكودير` | `fitdecode.cmd.fitjson.RecordJSONEncoder` | دالة |
| `فيتديكود_كمد_فيتجسون_ريكورد_JSON_ينكودير_افتراضي` | `fitdecode.cmd.fitjson.RecordJSONEncoder.default` | دالة |
| `فيتديكود_كمد_فيتجسون_مين` | `fitdecode.cmd.fitjson.main` | دالة |
| `فيتديكود_كمد_فيتكست_بارس_ارجس` | `fitdecode.cmd.fittxt.parse_args` | دالة |
| `فيتديكود_كمد_فيتكست_بارس_صفّي_ارجس` | `fitdecode.cmd.fittxt.parse_filter_args` | دالة |
| `فيتديكود_كمد_فيتكست_برينتابل_وبجيكت` | `fitdecode.cmd.fittxt.PrintableObject` | دالة |
| `فيتديكود_كمد_فيتكست_تكست_برينت` | `fitdecode.cmd.fittxt.txt_print` | دالة |
| `فيتديكود_كمد_فيتكست_تكست_ينكود` | `fitdecode.cmd.fittxt.txt_encode` | دالة |
| `فيتديكود_كمد_فيتكست_جلوبال_إحصاءات` | `fitdecode.cmd.fittxt.global_stats` | دالة |
| `فيتديكود_كمد_فيتكست_مين` | `fitdecode.cmd.fittxt.main` | دالة |
| `فيتديكود_وتيلس_بلوكينج_اقرأ` | `fitdecode.utils.blocking_read` | دالة |
| `فيتديكود_وتيلس_جلب_فيلد_نوع` | `fitdecode.utils.get_field_type` | دالة |
| `فيتديكود_وتيلس_جلب_ميسج_فيلد` | `fitdecode.utils.get_mesg_field` | دالة |
| `فيتديكود_وتيلس_جلب_ميسج_فيلد_نوم` | `fitdecode.utils.get_mesg_field_num` | دالة |
| `فيتديكود_وتيلس_جلب_ميسج_نوع` | `fitdecode.utils.get_mesg_type` | دالة |
| `فيتديكود_وتيلس_جلب_ميسج_نوم` | `fitdecode.utils.get_mesg_num` | دالة |
| `فيتديكود_وتيلس_سكروب_ميثود_اسم` | `fitdecode.utils.scrub_method_name` | دالة |
| `فيتديكود_وتيلس_كومبوت_كرك` | `fitdecode.utils.compute_crc` | دالة |
| `فيتديكود_يكسيبتيونس_فيت_CRC_خطأ` | `fitdecode.exceptions.FitCRCError` | دالة |
| `فيتديكود_يكسيبتيونس_فيت_EOF_خطأ` | `fitdecode.exceptions.FitEOFError` | دالة |
| `فيتديكود_يكسيبتيونس_فيت_بارس_خطأ` | `fitdecode.exceptions.FitParseError` | دالة |
| `فيتديكود_يكسيبتيونس_فيت_خطأ` | `fitdecode.exceptions.FitError` | دالة |
| `فيتديكود_يكسيبتيونس_فيت_هيدير_خطأ` | `fitdecode.exceptions.FitHeaderError` | دالة |
| `فيتديكود_FIT_FRAME_CRC` | `fitdecode.FIT_FRAME_CRC` | ثابت |
| `فيتديكود_FIT_FRAME_DATA` | `fitdecode.FIT_FRAME_DATA` | ثابت |
| `فيتديكود_FIT_FRAME_داتاميسج` | `fitdecode.FIT_FRAME_DATAMESG` | ثابت |
| `فيتديكود_FIT_FRAME_ديفميسج` | `fitdecode.FIT_FRAME_DEFMESG` | ثابت |
| `فيتديكود_FIT_FRAME_ديفينيتيون` | `fitdecode.FIT_FRAME_DEFINITION` | ثابت |
| `فيتديكود_FIT_FRAME_هيدير` | `fitdecode.FIT_FRAME_HEADER` | ثابت |
| `فيتديكود_FIT_UTC_ريفيرينك` | `fitdecode.FIT_UTC_REFERENCE` | ثابت |
| `فيتديكود_FIT_تاريخ_ووقت_MIN` | `fitdecode.FIT_DATETIME_MIN` | ثابت |
| `فيتديكود_بروسيسورس_FIT_UTC_ريفيرينك` | `fitdecode.processors.FIT_UTC_REFERENCE` | ثابت |
| `فيتديكود_بروسيسورس_FIT_تاريخ_ووقت_MIN` | `fitdecode.processors.FIT_DATETIME_MIN` | ثابت |
| `فيتديكود_بروفيل_FIELD_NUM_HR_EVENT_تيميستامب` | `fitdecode.profile.FIELD_NUM_HR_EVENT_TIMESTAMP` | ثابت |
| `فيتديكود_بروفيل_FIELD_NUM_HR_EVENT_تيميستامب_12` | `fitdecode.profile.FIELD_NUM_HR_EVENT_TIMESTAMP_12` | ثابت |
| `فيتديكود_بروفيل_FIELD_NUM_تيميستامب` | `fitdecode.profile.FIELD_NUM_TIMESTAMP` | ثابت |
| `فيتديكود_بروفيل_MESG_NUM_FIELD_ديسكريبتيون` | `fitdecode.profile.MESG_NUM_FIELD_DESCRIPTION` | ثابت |
| `فيتديكود_بروفيل_MESG_NUM_FILE_ID` | `fitdecode.profile.MESG_NUM_FILE_ID` | ثابت |
| `فيتديكود_بروفيل_MESG_NUM_HR` | `fitdecode.profile.MESG_NUM_HR` | ثابت |
| `فيتديكود_بروفيل_MESG_NUM_ديفيلوبير_DATA_ID` | `fitdecode.profile.MESG_NUM_DEVELOPER_DATA_ID` | ثابت |
| `فيتديكود_ريكوردس_FIT_FRAME_CRC` | `fitdecode.records.FIT_FRAME_CRC` | ثابت |
| `فيتديكود_ريكوردس_FIT_FRAME_DATA` | `fitdecode.records.FIT_FRAME_DATA` | ثابت |
| `فيتديكود_ريكوردس_FIT_FRAME_داتاميسج` | `fitdecode.records.FIT_FRAME_DATAMESG` | ثابت |
| `فيتديكود_ريكوردس_FIT_FRAME_ديفميسج` | `fitdecode.records.FIT_FRAME_DEFMESG` | ثابت |
| `فيتديكود_ريكوردس_FIT_FRAME_ديفينيتيون` | `fitdecode.records.FIT_FRAME_DEFINITION` | ثابت |
| `فيتديكود_ريكوردس_FIT_FRAME_هيدير` | `fitdecode.records.FIT_FRAME_HEADER` | ثابت |
| `فيتديكود_وتيلس_CRC_START` | `fitdecode.utils.CRC_START` | ثابت |
