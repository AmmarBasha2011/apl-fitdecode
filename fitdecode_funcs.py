"""مولّد تلقائياً — مكتبة fitdecode لـ APL.

مكتبة fitdecode للغة APL.

كل الأسماء وُلّدت آلياً من معرّفات الحزمة الحقيقية fitdecode، وتُرجم كل اسم إلى مسار
Python كامل. كل عنصر يشير إلى كائن Python حقيقي في الحزمة.
"""

import re

FITDECODE_FUNCS = {
    "فيتديكود_أنواع_أساس_نوع": "fitdecode.types.BaseType",
    "فيتديكود_أنواع_بارس_نص": "fitdecode.types.parse_string",
    "فيتديكود_أنواع_ديف_فيلد": "fitdecode.types.DevField",
    "فيتديكود_أنواع_ديف_فيلد_ديفينيتيون": "fitdecode.types.DevFieldDefinition",
    "فيتديكود_أنواع_ريفيرينك_فيلد": "fitdecode.types.ReferenceField",
    "فيتديكود_أنواع_سوب_فيلد": "fitdecode.types.SubField",
    "فيتديكود_أنواع_فيلد": "fitdecode.types.Field",
    "فيتديكود_أنواع_فيلد_بيانات": "fitdecode.types.FieldData",
    "فيتديكود_أنواع_فيلد_بيانات_هل_ناميد": "fitdecode.types.FieldData.is_named",
    "فيتديكود_أنواع_فيلد_ديفينيتيون": "fitdecode.types.FieldDefinition",
    "فيتديكود_أنواع_فيلد_نوع": "fitdecode.types.FieldType",
    "فيتديكود_أنواع_كومبونينت_فيلد": "fitdecode.types.ComponentField",
    "فيتديكود_أنواع_كومبونينت_فيلد_ريندير": "fitdecode.types.ComponentField.render",
    "فيتديكود_أنواع_ميساج_نوع": "fitdecode.types.MessageType",
    "فيتديكود_بروسيسورس_افتراضي_بيانات_بروسيسور": "fitdecode.processors.DefaultDataProcessor",
    "فيتديكود_بروسيسورس_افتراضي_بيانات_بروسيسور_بروسيس_ميساج_هر": "fitdecode.processors.DefaultDataProcessor.process_message_hr",
    "فيتديكود_بروسيسورس_افتراضي_بيانات_بروسيسور_بروسيس_نوع_تاريخ_وقت": "fitdecode.processors.DefaultDataProcessor.process_type_date_time",
    "فيتديكود_بروسيسورس_افتراضي_بيانات_بروسيسور_بروسيس_نوع_لوكال_تاريخ_وقت": "fitdecode.processors.DefaultDataProcessor.process_type_local_date_time",
    "فيتديكود_بروسيسورس_افتراضي_بيانات_بروسيسور_بروسيس_نوع_لوكالتيم_ينتو_يوم": "fitdecode.processors.DefaultDataProcessor.process_type_localtime_into_day",
    "فيتديكود_بروسيسورس_افتراضي_بيانات_بروسيسور_بروسيس_نوع_منطقي": "fitdecode.processors.DefaultDataProcessor.process_type_bool",
    "فيتديكود_بروسيسورس_بيانات_بروسيسور_أساس": "fitdecode.processors.DataProcessorBase",
    "فيتديكود_بروسيسورس_بيانات_بروسيسور_أساس_عند_بروسيس_فيلد": "fitdecode.processors.DataProcessorBase.on_process_field",
    "فيتديكود_بروسيسورس_بيانات_بروسيسور_أساس_عند_بروسيس_ميساج": "fitdecode.processors.DataProcessorBase.on_process_message",
    "فيتديكود_بروسيسورس_بيانات_بروسيسور_أساس_عند_بروسيس_نوع": "fitdecode.processors.DataProcessorBase.on_process_type",
    "فيتديكود_بروسيسورس_بيانات_بروسيسور_أساس_عند_بروسيس_ونيت": "fitdecode.processors.DataProcessorBase.on_process_unit",
    "فيتديكود_بروسيسورس_بيانات_بروسيسور_أساس_عند_كرك": "fitdecode.processors.DataProcessorBase.on_crc",
    "فيتديكود_بروسيسورس_بيانات_بروسيسور_أساس_عند_هيدير": "fitdecode.processors.DataProcessorBase.on_header",
    "فيتديكود_بروسيسورس_ستاندارد_ونيتس_بيانات_بروسيسور": "fitdecode.processors.StandardUnitsDataProcessor",
    "فيتديكود_بروسيسورس_ستاندارد_ونيتس_بيانات_بروسيسور_بروسيس_فيلد_إجمالي_ديستانك": "fitdecode.processors.StandardUnitsDataProcessor.process_field_total_distance",
    "فيتديكود_بروسيسورس_ستاندارد_ونيتس_بيانات_بروسيسور_بروسيس_فيلد_ديستانك": "fitdecode.processors.StandardUnitsDataProcessor.process_field_distance",
    "فيتديكود_بروسيسورس_ستاندارد_ونيتس_بيانات_بروسيسور_بروسيس_فيلد_سبيد": "fitdecode.processors.StandardUnitsDataProcessor.process_field_speed",
    "فيتديكود_بروسيسورس_ستاندارد_ونيتس_بيانات_بروسيسور_بروسيس_ونيتس_سيميسيركليس": "fitdecode.processors.StandardUnitsDataProcessor.process_units_semicircles",
    "فيتديكود_بروسيسورس_ستاندارد_ونيتس_بيانات_بروسيسور_عند_بروسيس_فيلد": "fitdecode.processors.StandardUnitsDataProcessor.on_process_field",
    "فيتديكود_ريدير_خطأ_هاندلينج": "fitdecode.reader.ErrorHandling",
    "فيتديكود_ريدير_ريكورد_هيدير": "fitdecode.reader.RecordHeader",
    "فيتديكود_ريدير_فيت_ريدير": "fitdecode.reader.FitReader",
    "فيتديكود_ريدير_فيت_ريدير_أغلق": "fitdecode.reader.FitReader.close",
    "فيتديكود_ريدير_كرك_تشيك": "fitdecode.reader.CrcCheck",
    "فيتديكود_ريكوردس_فيت_CRC": "fitdecode.records.FitCRC",
    "فيتديكود_ريكوردس_فيت_بيانات_ميساج": "fitdecode.records.FitDataMessage",
    "فيتديكود_ريكوردس_فيت_بيانات_ميساج_جلب_راو_قيمة": "fitdecode.records.FitDataMessage.get_raw_value",
    "فيتديكود_ريكوردس_فيت_بيانات_ميساج_جلب_فيلد": "fitdecode.records.FitDataMessage.get_field",
    "فيتديكود_ريكوردس_فيت_بيانات_ميساج_جلب_فيلدس": "fitdecode.records.FitDataMessage.get_fields",
    "فيتديكود_ريكوردس_فيت_بيانات_ميساج_جلب_قيم": "fitdecode.records.FitDataMessage.get_values",
    "فيتديكود_ريكوردس_فيت_بيانات_ميساج_جلب_قيمة": "fitdecode.records.FitDataMessage.get_value",
    "فيتديكود_ريكوردس_فيت_بيانات_ميساج_يملك_فيلد": "fitdecode.records.FitDataMessage.has_field",
    "فيتديكود_ريكوردس_فيت_ديفينيتيون_ميساج": "fitdecode.records.FitDefinitionMessage",
    "فيتديكود_ريكوردس_فيت_مقطع": "fitdecode.records.FitChunk",
    "فيتديكود_ريكوردس_فيت_هيدير": "fitdecode.records.FitHeader",
    "فيتديكود_كمد_فيتجسون_بارس_ارجس": "fitdecode.cmd.fitjson.parse_args",
    "فيتديكود_كمد_فيتجسون_بارس_صفّي_ارجس": "fitdecode.cmd.fitjson.parse_filter_args",
    "فيتديكود_كمد_فيتجسون_ريكورد_JSON_ينكودير": "fitdecode.cmd.fitjson.RecordJSONEncoder",
    "فيتديكود_كمد_فيتجسون_ريكورد_JSON_ينكودير_افتراضي": "fitdecode.cmd.fitjson.RecordJSONEncoder.default",
    "فيتديكود_كمد_فيتجسون_مين": "fitdecode.cmd.fitjson.main",
    "فيتديكود_كمد_فيتكست_بارس_ارجس": "fitdecode.cmd.fittxt.parse_args",
    "فيتديكود_كمد_فيتكست_بارس_صفّي_ارجس": "fitdecode.cmd.fittxt.parse_filter_args",
    "فيتديكود_كمد_فيتكست_برينتابل_وبجيكت": "fitdecode.cmd.fittxt.PrintableObject",
    "فيتديكود_كمد_فيتكست_تكست_برينت": "fitdecode.cmd.fittxt.txt_print",
    "فيتديكود_كمد_فيتكست_تكست_ينكود": "fitdecode.cmd.fittxt.txt_encode",
    "فيتديكود_كمد_فيتكست_جلوبال_إحصاءات": "fitdecode.cmd.fittxt.global_stats",
    "فيتديكود_كمد_فيتكست_مين": "fitdecode.cmd.fittxt.main",
    "فيتديكود_وتيلس_بلوكينج_اقرأ": "fitdecode.utils.blocking_read",
    "فيتديكود_وتيلس_جلب_فيلد_نوع": "fitdecode.utils.get_field_type",
    "فيتديكود_وتيلس_جلب_ميسج_فيلد": "fitdecode.utils.get_mesg_field",
    "فيتديكود_وتيلس_جلب_ميسج_فيلد_نوم": "fitdecode.utils.get_mesg_field_num",
    "فيتديكود_وتيلس_جلب_ميسج_نوع": "fitdecode.utils.get_mesg_type",
    "فيتديكود_وتيلس_جلب_ميسج_نوم": "fitdecode.utils.get_mesg_num",
    "فيتديكود_وتيلس_سكروب_ميثود_اسم": "fitdecode.utils.scrub_method_name",
    "فيتديكود_وتيلس_كومبوت_كرك": "fitdecode.utils.compute_crc",
    "فيتديكود_يكسيبتيونس_فيت_CRC_خطأ": "fitdecode.exceptions.FitCRCError",
    "فيتديكود_يكسيبتيونس_فيت_EOF_خطأ": "fitdecode.exceptions.FitEOFError",
    "فيتديكود_يكسيبتيونس_فيت_بارس_خطأ": "fitdecode.exceptions.FitParseError",
    "فيتديكود_يكسيبتيونس_فيت_خطأ": "fitdecode.exceptions.FitError",
    "فيتديكود_يكسيبتيونس_فيت_هيدير_خطأ": "fitdecode.exceptions.FitHeaderError",
}

FITDECODE_CONSTS = {
    "فيتديكود_FIT_FRAME_CRC": "fitdecode.FIT_FRAME_CRC",
    "فيتديكود_FIT_FRAME_DATA": "fitdecode.FIT_FRAME_DATA",
    "فيتديكود_FIT_FRAME_داتاميسج": "fitdecode.FIT_FRAME_DATAMESG",
    "فيتديكود_FIT_FRAME_ديفميسج": "fitdecode.FIT_FRAME_DEFMESG",
    "فيتديكود_FIT_FRAME_ديفينيتيون": "fitdecode.FIT_FRAME_DEFINITION",
    "فيتديكود_FIT_FRAME_هيدير": "fitdecode.FIT_FRAME_HEADER",
    "فيتديكود_FIT_UTC_ريفيرينك": "fitdecode.FIT_UTC_REFERENCE",
    "فيتديكود_FIT_تاريخ_ووقت_MIN": "fitdecode.FIT_DATETIME_MIN",
    "فيتديكود_بروسيسورس_FIT_UTC_ريفيرينك": "fitdecode.processors.FIT_UTC_REFERENCE",
    "فيتديكود_بروسيسورس_FIT_تاريخ_ووقت_MIN": "fitdecode.processors.FIT_DATETIME_MIN",
    "فيتديكود_بروفيل_FIELD_NUM_HR_EVENT_تيميستامب": "fitdecode.profile.FIELD_NUM_HR_EVENT_TIMESTAMP",
    "فيتديكود_بروفيل_FIELD_NUM_HR_EVENT_تيميستامب_12": "fitdecode.profile.FIELD_NUM_HR_EVENT_TIMESTAMP_12",
    "فيتديكود_بروفيل_FIELD_NUM_تيميستامب": "fitdecode.profile.FIELD_NUM_TIMESTAMP",
    "فيتديكود_بروفيل_MESG_NUM_FIELD_ديسكريبتيون": "fitdecode.profile.MESG_NUM_FIELD_DESCRIPTION",
    "فيتديكود_بروفيل_MESG_NUM_FILE_ID": "fitdecode.profile.MESG_NUM_FILE_ID",
    "فيتديكود_بروفيل_MESG_NUM_HR": "fitdecode.profile.MESG_NUM_HR",
    "فيتديكود_بروفيل_MESG_NUM_ديفيلوبير_DATA_ID": "fitdecode.profile.MESG_NUM_DEVELOPER_DATA_ID",
    "فيتديكود_ريكوردس_FIT_FRAME_CRC": "fitdecode.records.FIT_FRAME_CRC",
    "فيتديكود_ريكوردس_FIT_FRAME_DATA": "fitdecode.records.FIT_FRAME_DATA",
    "فيتديكود_ريكوردس_FIT_FRAME_داتاميسج": "fitdecode.records.FIT_FRAME_DATAMESG",
    "فيتديكود_ريكوردس_FIT_FRAME_ديفميسج": "fitdecode.records.FIT_FRAME_DEFMESG",
    "فيتديكود_ريكوردس_FIT_FRAME_ديفينيتيون": "fitdecode.records.FIT_FRAME_DEFINITION",
    "فيتديكود_ريكوردس_FIT_FRAME_هيدير": "fitdecode.records.FIT_FRAME_HEADER",
    "فيتديكود_وتيلس_CRC_START": "fitdecode.utils.CRC_START",
}

IMPORT_MODULES = ['fitdecode', 'fitdecode.cmd.fitjson', 'fitdecode.cmd.fittxt', 'fitdecode.exceptions', 'fitdecode.processors', 'fitdecode.profile', 'fitdecode.reader', 'fitdecode.records', 'fitdecode.types', 'fitdecode.utils']
IMPORT_CHECK = r"(?<![\w.])(?:fitdecode)\."
IMPORT_STATEMENT = "import " + ", ".join(IMPORT_MODULES)

FITDECODE_HELP = [
    "# fitdecode - مكتبة fitdecode للغة APL",
]

_FITDECODE_TOKEN = re.compile(
    r"(?P<dot>\.)?"
    r"(?P<word>(?!\d)[\w\u064B-\u065F\u0670]+)"
    r"(?P<open>\s*\()?"
)

USER_NAMES = set()


def _fitdecode_replace(match):
    dot = match.group("dot")
    word = match.group("word")
    open_paren = match.group("open")
    if word in USER_NAMES:
        return match.group(0)
    if dot:
        return match.group(0)
    if word in FITDECODE_CONSTS:
        return FITDECODE_CONSTS[word]
    if word in FITDECODE_FUNCS:
        return FITDECODE_FUNCS[word] + (open_paren or "")
    return match.group(0)


def FITDECODE_SUBSTITUTE(text):
    """يترجم كلمات المكتبة في نص واحد ويُرجع المترجم."""
    if not text:
        return text
    return _FITDECODE_TOKEN.sub(_fitdecode_replace, text)
