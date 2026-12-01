"""مولّد تلقائياً — مكتبة pendulum لـ APL.

التواريخ والأوقات.

كل الأسماء وُلّدت آلياً من معرّفات الحزمة الحقيقية pendulum، وتُرجم كل اسم إلى مسار
Python كامل. كل عنصر يشير إلى كائن Python حقيقي في الحزمة.
"""

import re

PENDULUM_FUNCS = {
    "بندولم_بارسير_بارس": "pendulum.parser.parse",
    "بندولم_بارسينج_بارس": "pendulum.parsing.parse",
    "بندولم_بارسينج_يسو_8601_بارس_يسو_8601": "pendulum.parsing.iso8601.parse_iso8601",
    "بندولم_بارسينج_يكسيبتيونس_بارسير_خطأ": "pendulum.parsing.exceptions.ParserError",
    "بندولم_تاريخ": "pendulum.date",
    "بندولم_تاريخ_ووقت": "pendulum.datetime",
    "بندولم_ترافيل": "pendulum.travel",
    "بندولم_ترافيل_إلى": "pendulum.travel_to",
    "بندولم_ترافيل_باك": "pendulum.travel_back",
    "بندولم_تز_تيميزون_بيندولوم_تيميزون": "pendulum.tz.timezone.PendulumTimezone",
    "بندولم_تز_تيميزون_بيندولوم_تيميزون_تاريخ_ووقت": "pendulum.tz.timezone.PendulumTimezone.datetime",
    "بندولم_تز_تيميزون_بيندولوم_تيميزون_كونفيرت": "pendulum.tz.timezone.PendulumTimezone.convert",
    "بندولم_تز_تيميزون_تيميزون": "pendulum.tz.timezone.Timezone",
    "بندولم_تز_تيميزون_تيميزون_تاريخ_ووقت": "pendulum.tz.timezone.Timezone.datetime",
    "بندولم_تز_تيميزون_تيميزون_فروم_ملف": "pendulum.tz.timezone.Timezone.from_file",
    "بندولم_تز_تيميزون_تيميزون_كونفيرت": "pendulum.tz.timezone.Timezone.convert",
    "بندولم_تز_تيميزون_ثابت_تيميزون": "pendulum.tz.timezone.FixedTimezone",
    "بندولم_تز_تيميزون_ثابت_تيميزون_تاريخ_ووقت": "pendulum.tz.timezone.FixedTimezone.datetime",
    "بندولم_تز_تيميزون_ثابت_تيميزون_تزنام": "pendulum.tz.timezone.FixedTimezone.tzname",
    "بندولم_تز_تيميزون_ثابت_تيميزون_دست": "pendulum.tz.timezone.FixedTimezone.dst",
    "بندولم_تز_تيميزون_ثابت_تيميزون_فروموتك": "pendulum.tz.timezone.FixedTimezone.fromutc",
    "بندولم_تز_تيميزون_ثابت_تيميزون_كونفيرت": "pendulum.tz.timezone.FixedTimezone.convert",
    "بندولم_تز_تيميزون_ثابت_تيميزون_وتكوفسيت": "pendulum.tz.timezone.FixedTimezone.utcoffset",
    "بندولم_تز_ثابت_تيميزون": "pendulum.tz.fixed_timezone",
    "بندولم_تز_لوكال_تيميزون": "pendulum.tz.local_timezone",
    "بندولم_تز_يكسيبتيونس_امبيجواوس_وقت": "pendulum.tz.exceptions.AmbiguousTime",
    "بندولم_تز_يكسيبتيونس_تيميزون_خطأ": "pendulum.tz.exceptions.TimezoneError",
    "بندولم_تز_يكسيبتيونس_نون_يكسيستينج_وقت": "pendulum.tz.exceptions.NonExistingTime",
    "بندولم_تز_يكسيبتيونس_ينفاليد_تيميزون": "pendulum.tz.exceptions.InvalidTimezone",
    "بندولم_تودي": "pendulum.today",
    "بندولم_تومورو": "pendulum.tomorrow",
    "بندولم_تيميزون": "pendulum.timezone",
    "بندولم_دوراتيون": "pendulum.duration",
    "بندولم_فروم_تيميستامب": "pendulum.from_timestamp",
    "بندولم_فروم_فورمات": "pendulum.from_format",
    "بندولم_فريز": "pendulum.freeze",
    "بندولم_فورماتينج_فرق_فورماتير_فرق_فورماتير": "pendulum.formatting.difference_formatter.DifferenceFormatter",
    "بندولم_فورماتينج_فرق_فورماتير_فرق_فورماتير_فورمات": "pendulum.formatting.difference_formatter.DifferenceFormatter.format",
    "بندولم_فورماتينج_فورماتير_فورماتير": "pendulum.formatting.formatter.Formatter",
    "بندولم_فورماتينج_فورماتير_فورماتير_بارس": "pendulum.formatting.formatter.Formatter.parse",
    "بندولم_فورماتينج_فورماتير_فورماتير_فورمات": "pendulum.formatting.formatter.Formatter.format",
    "بندولم_لوكال": "pendulum.local",
    "بندولم_لوكاليس_لغة_لغة": "pendulum.locales.locale.Locale",
    "بندولم_لوكاليس_لغة_لغة_بلورال": "pendulum.locales.locale.Locale.plural",
    "بندولم_لوكاليس_لغة_لغة_ترتيبي": "pendulum.locales.locale.Locale.ordinal",
    "بندولم_لوكاليس_لغة_لغة_ترجمة": "pendulum.locales.locale.Locale.translation",
    "بندولم_لوكاليس_لغة_لغة_جلب": "pendulum.locales.locale.Locale.get",
    "بندولم_لوكاليس_لغة_لغة_حمّل": "pendulum.locales.locale.Locale.load",
    "بندولم_لوكاليس_لغة_لغة_طابق_ترجمة": "pendulum.locales.locale.Locale.match_translation",
    "بندولم_لوكاليس_لغة_لغة_نورماليز_لغة": "pendulum.locales.locale.Locale.normalize_locale",
    "بندولم_لوكاليس_لغة_لغة_ورديناليز": "pendulum.locales.locale.Locale.ordinalize",
    "بندولم_ميكسينس_افتراضي_فورماتابل_ميكسين": "pendulum.mixins.default.FormattableMixin",
    "بندولم_ميكسينس_افتراضي_فورماتابل_ميكسين_فور_جسون": "pendulum.mixins.default.FormattableMixin.for_json",
    "بندولم_ميكسينس_افتراضي_فورماتابل_ميكسين_فورمات": "pendulum.mixins.default.FormattableMixin.format",
    "بندولم_نو": "pendulum.now",
    "بندولم_نيف": "pendulum.naive",
    "بندولم_هيلبيرس_أسبوع_ستارتس_عند": "pendulum.helpers.week_starts_at",
    "بندولم_هيلبيرس_أسبوع_نهاية_عند": "pendulum.helpers.week_ends_at",
    "بندولم_هيلبيرس_أضف_دوراتيون": "pendulum.helpers.add_duration",
    "بندولم_هيلبيرس_جلب_لغة": "pendulum.helpers.get_locale",
    "بندولم_هيلبيرس_ضبط_لغة": "pendulum.helpers.set_locale",
    "بندولم_هيلبيرس_فورمات_ديف": "pendulum.helpers.format_diff",
    "بندولم_هيلبيرس_لغة": "pendulum.helpers.locale",
    "بندولم_وقت": "pendulum.time",
    "بندولم_يستيردي": "pendulum.yesterday",
    "بندولم_يكسيبتيونس_بيندولوم_استثناء": "pendulum.exceptions.PendulumException",
    "بندولم_ينتيرفال": "pendulum.interval",
    "بندولم_ينستانك": "pendulum.instance",
    "بندولم_يوم_أسبوع_يوم": "pendulum.day.WeekDay",
}

PENDULUM_CONSTS = {
    "بندولم_DAYS_PER_WEEK": "pendulum.DAYS_PER_WEEK",
    "بندولم_HOURS_PER_DAY": "pendulum.HOURS_PER_DAY",
    "بندولم_TYPE_تشيكينج": "pendulum.TYPE_CHECKING",
    "بندولم_WEEKS_PER_YEAR": "pendulum.WEEKS_PER_YEAR",
    "بندولم_YEARS_PER_ديكاد": "pendulum.YEARS_PER_DECADE",
    "بندولم_YEARS_PER_سينتوري": "pendulum.YEARS_PER_CENTURY",
    "بندولم_بارسينج_يسو_8601_HOURS_PER_DAY": "pendulum.parsing.iso8601.HOURS_PER_DAY",
    "بندولم_بارسينج_يسو_8601_ثوانٍ_PER_دقيقة": "pendulum.parsing.iso8601.SECONDS_PER_MINUTE",
    "بندولم_بارسينج_يسو_8601_دقائق_PER_HOUR": "pendulum.parsing.iso8601.MINUTES_PER_HOUR",
    "بندولم_تز_POST_ترانسيتيون": "pendulum.tz.POST_TRANSITION",
    "بندولم_تز_PRE_ترانسيتيون": "pendulum.tz.PRE_TRANSITION",
    "بندولم_تز_ترانسيتيون_ERROR": "pendulum.tz.TRANSITION_ERROR",
    "بندولم_تز_تيميزون_POST_ترانسيتيون": "pendulum.tz.timezone.POST_TRANSITION",
    "بندولم_تز_تيميزون_PRE_ترانسيتيون": "pendulum.tz.timezone.PRE_TRANSITION",
    "بندولم_تز_تيميزون_TYPE_تشيكينج": "pendulum.tz.timezone.TYPE_CHECKING",
    "بندولم_تز_تيميزون_ترانسيتيون_ERROR": "pendulum.tz.timezone.TRANSITION_ERROR",
    "بندولم_تز_يكسيبتيونس_TYPE_تشيكينج": "pendulum.tz.exceptions.TYPE_CHECKING",
    "بندولم_تويسدي": "pendulum.TUESDAY",
    "بندولم_ثوانٍ_PER_DAY": "pendulum.SECONDS_PER_DAY",
    "بندولم_ثوانٍ_PER_HOUR": "pendulum.SECONDS_PER_HOUR",
    "بندولم_ثوانٍ_PER_دقيقة": "pendulum.SECONDS_PER_MINUTE",
    "بندولم_ثورسدي": "pendulum.THURSDAY",
    "بندولم_دقائق_PER_HOUR": "pendulum.MINUTES_PER_HOUR",
    "بندولم_ساتوردي": "pendulum.SATURDAY",
    "بندولم_سوندي": "pendulum.SUNDAY",
    "بندولم_فريدي": "pendulum.FRIDAY",
    "بندولم_فورماتينج_فرق_فورماتير_DAYS_IN_نيرلي_A_MONTH": "pendulum.formatting.difference_formatter.DAYS_IN_NEARLY_A_MONTH",
    "بندولم_فورماتينج_فرق_فورماتير_DAYS_OF_WEEK": "pendulum.formatting.difference_formatter.DAYS_OF_WEEK",
    "بندولم_فورماتينج_فرق_فورماتير_DAYS_ثريشولد_FOR_HALF_MONTH": "pendulum.formatting.difference_formatter.DAYS_THRESHOLD_FOR_HALF_MONTH",
    "بندولم_فورماتينج_فرق_فورماتير_DAYS_ثريشولد_FOR_HALF_WEEK": "pendulum.formatting.difference_formatter.DAYS_THRESHOLD_FOR_HALF_WEEK",
    "بندولم_فورماتينج_فرق_فورماتير_FEW_ثوانٍ_MAX": "pendulum.formatting.difference_formatter.FEW_SECONDS_MAX",
    "بندولم_فورماتينج_فرق_فورماتير_HOURS_IN_نيرلي_A_DAY": "pendulum.formatting.difference_formatter.HOURS_IN_NEARLY_A_DAY",
    "بندولم_فورماتينج_فرق_فورماتير_KEY_AFTER": "pendulum.formatting.difference_formatter.KEY_AFTER",
    "بندولم_فورماتينج_فرق_فورماتير_KEY_PAST": "pendulum.formatting.difference_formatter.KEY_PAST",
    "بندولم_فورماتينج_فرق_فورماتير_KEY_فوتور": "pendulum.formatting.difference_formatter.KEY_FUTURE",
    "بندولم_فورماتينج_فرق_فورماتير_KEY_قبل": "pendulum.formatting.difference_formatter.KEY_BEFORE",
    "بندولم_فورماتينج_فرق_فورماتير_ثوانٍ_OF_دقيقة": "pendulum.formatting.difference_formatter.SECONDS_OF_MINUTE",
    "بندولم_فورماتينج_فرق_فورماتير_مونثس_IN_نيرلي_A_YEAR": "pendulum.formatting.difference_formatter.MONTHS_IN_NEARLY_A_YEAR",
    "بندولم_فورماتينج_فرق_فورماتير_مونثس_ثريشولد_FOR_HALF_YEAR": "pendulum.formatting.difference_formatter.MONTHS_THRESHOLD_FOR_HALF_YEAR",
    "بندولم_فورماتينج_فورماتير_TYPE_تشيكينج": "pendulum.formatting.formatter.TYPE_CHECKING",
    "بندولم_كونستانتس_ATOM": "pendulum.constants.ATOM",
    "بندولم_كونستانتس_DAYS_PER_L_YEAR": "pendulum.constants.DAYS_PER_L_YEAR",
    "بندولم_كونستانتس_DAYS_PER_N_YEAR": "pendulum.constants.DAYS_PER_N_YEAR",
    "بندولم_كونستانتس_DAYS_PER_WEEK": "pendulum.constants.DAYS_PER_WEEK",
    "بندولم_كونستانتس_EPOCH_YEAR": "pendulum.constants.EPOCH_YEAR",
    "بندولم_كونستانتس_HOURS_PER_DAY": "pendulum.constants.HOURS_PER_DAY",
    "بندولم_كونستانتس_RSS": "pendulum.constants.RSS",
    "بندولم_كونستانتس_SECS_PER_400_YEARS": "pendulum.constants.SECS_PER_400_YEARS",
    "بندولم_كونستانتس_SECS_PER_DAY": "pendulum.constants.SECS_PER_DAY",
    "بندولم_كونستانتس_SECS_PER_HOUR": "pendulum.constants.SECS_PER_HOUR",
    "بندولم_كونستانتس_SECS_PER_MIN": "pendulum.constants.SECS_PER_MIN",
    "بندولم_كونستانتس_TM_APRIL": "pendulum.constants.TM_APRIL",
    "بندولم_كونستانتس_TM_JULY": "pendulum.constants.TM_JULY",
    "بندولم_كونستانتس_TM_JUNE": "pendulum.constants.TM_JUNE",
    "بندولم_كونستانتس_TM_MARCH": "pendulum.constants.TM_MARCH",
    "بندولم_كونستانتس_TM_MAY": "pendulum.constants.TM_MAY",
    "بندولم_كونستانتس_TM_اوجوست": "pendulum.constants.TM_AUGUST",
    "بندولم_كونستانتس_TM_تويسدي": "pendulum.constants.TM_TUESDAY",
    "بندولم_كونستانتس_TM_ثورسدي": "pendulum.constants.TM_THURSDAY",
    "بندولم_كونستانتس_TM_جانواري": "pendulum.constants.TM_JANUARY",
    "بندولم_كونستانتس_TM_ديسيمبير": "pendulum.constants.TM_DECEMBER",
    "بندولم_كونستانتس_TM_ساتوردي": "pendulum.constants.TM_SATURDAY",
    "بندولم_كونستانتس_TM_سوندي": "pendulum.constants.TM_SUNDAY",
    "بندولم_كونستانتس_TM_سيبتيمبير": "pendulum.constants.TM_SEPTEMBER",
    "بندولم_كونستانتس_TM_فريدي": "pendulum.constants.TM_FRIDAY",
    "بندولم_كونستانتس_TM_فيبرواري": "pendulum.constants.TM_FEBRUARY",
    "بندولم_كونستانتس_TM_موندي": "pendulum.constants.TM_MONDAY",
    "بندولم_كونستانتس_TM_نوفيمبير": "pendulum.constants.TM_NOVEMBER",
    "بندولم_كونستانتس_TM_وكتوبير": "pendulum.constants.TM_OCTOBER",
    "بندولم_كونستانتس_TM_ويدنيسدي": "pendulum.constants.TM_WEDNESDAY",
    "بندولم_كونستانتس_USECS_PER_SEC": "pendulum.constants.USECS_PER_SEC",
    "بندولم_كونستانتس_US_PER_ثانية": "pendulum.constants.US_PER_SECOND",
    "بندولم_كونستانتس_W3C": "pendulum.constants.W3C",
    "بندولم_كونستانتس_WEEKS_PER_YEAR": "pendulum.constants.WEEKS_PER_YEAR",
    "بندولم_كونستانتس_YEARS_PER_ديكاد": "pendulum.constants.YEARS_PER_DECADE",
    "بندولم_كونستانتس_YEARS_PER_سينتوري": "pendulum.constants.YEARS_PER_CENTURY",
    "بندولم_كونستانتس_ثوانٍ_PER_DAY": "pendulum.constants.SECONDS_PER_DAY",
    "بندولم_كونستانتس_ثوانٍ_PER_HOUR": "pendulum.constants.SECONDS_PER_HOUR",
    "بندولم_كونستانتس_ثوانٍ_PER_دقيقة": "pendulum.constants.SECONDS_PER_MINUTE",
    "بندولم_كونستانتس_دقائق_PER_HOUR": "pendulum.constants.MINUTES_PER_HOUR",
    "بندولم_كونستانتس_رفك1036": "pendulum.constants.RFC1036",
    "بندولم_كونستانتس_رفك123": "pendulum.constants.RFC1123",
    "بندولم_كونستانتس_رفك282": "pendulum.constants.RFC2822",
    "بندولم_كونستانتس_رفك39": "pendulum.constants.RFC3339",
    "بندولم_كونستانتس_رفك39_يكستينديد": "pendulum.constants.RFC3339_EXTENDED",
    "بندولم_كونستانتس_رفك82": "pendulum.constants.RFC822",
    "بندولم_كونستانتس_رفك850": "pendulum.constants.RFC850",
    "بندولم_كونستانتس_كوكي": "pendulum.constants.COOKIE",
    "بندولم_كونستانتس_مونثس_PER_YEAR": "pendulum.constants.MONTHS_PER_YEAR",
    "بندولم_كونستانتس_يسو8601": "pendulum.constants.ISO8601",
    "بندولم_كونستانتس_يسو8601_يكستينديد": "pendulum.constants.ISO8601_EXTENDED",
    "بندولم_مونثس_PER_YEAR": "pendulum.MONTHS_PER_YEAR",
    "بندولم_موندي": "pendulum.MONDAY",
    "بندولم_هيلبيرس_TYPE_تشيكينج": "pendulum.helpers.TYPE_CHECKING",
    "بندولم_ويدنيسدي": "pendulum.WEDNESDAY",
    "بندولم_يوم_أسبوع_يوم_تويسدي": "pendulum.day.WeekDay.TUESDAY",
    "بندولم_يوم_أسبوع_يوم_ثورسدي": "pendulum.day.WeekDay.THURSDAY",
    "بندولم_يوم_أسبوع_يوم_ساتوردي": "pendulum.day.WeekDay.SATURDAY",
    "بندولم_يوم_أسبوع_يوم_سوندي": "pendulum.day.WeekDay.SUNDAY",
    "بندولم_يوم_أسبوع_يوم_فريدي": "pendulum.day.WeekDay.FRIDAY",
    "بندولم_يوم_أسبوع_يوم_موندي": "pendulum.day.WeekDay.MONDAY",
    "بندولم_يوم_أسبوع_يوم_ويدنيسدي": "pendulum.day.WeekDay.WEDNESDAY",
}

IMPORT_MODULES = ['pendulum', 'pendulum.constants', 'pendulum.date', 'pendulum.datetime', 'pendulum.day', 'pendulum.duration', 'pendulum.exceptions', 'pendulum.formatting.difference_formatter', 'pendulum.formatting.formatter', 'pendulum.helpers', 'pendulum.interval', 'pendulum.locales.locale', 'pendulum.mixins.default', 'pendulum.parser', 'pendulum.parsing', 'pendulum.parsing.exceptions', 'pendulum.parsing.iso8601', 'pendulum.time', 'pendulum.tz', 'pendulum.tz.exceptions', 'pendulum.tz.local_timezone', 'pendulum.tz.timezone']
IMPORT_CHECK = r"(?<![\w.])(?:pendulum)\."
IMPORT_STATEMENT = "import " + ", ".join(IMPORT_MODULES)

PENDULUM_HELP = [
    "# pendulum - التواريخ والأوقات",
]

_PENDULUM_TOKEN = re.compile(
    r"(?P<dot>\.)?"
    r"(?P<word>(?!\d)[\w\u064B-\u065F\u0670]+)"
    r"(?P<open>\s*\()?"
)

USER_NAMES = set()


def _pendulum_replace(match):
    dot = match.group("dot")
    word = match.group("word")
    open_paren = match.group("open")
    if word in USER_NAMES:
        return match.group(0)
    if dot:
        return match.group(0)
    if word in PENDULUM_CONSTS:
        return PENDULUM_CONSTS[word]
    if word in PENDULUM_FUNCS:
        return PENDULUM_FUNCS[word] + (open_paren or "")
    return match.group(0)


def PENDULUM_SUBSTITUTE(text):
    """يترجم كلمات المكتبة في نص واحد ويُرجع المترجم."""
    if not text:
        return text
    return _PENDULUM_TOKEN.sub(_pendulum_replace, text)
