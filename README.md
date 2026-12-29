Last updated: 2026-12-01

# مكتبة pendulum للغة APL

التواريخ والأوقات. كلمات عربية للغة APL تلف حزمة Python الحقيقية `pendulum`.

## التثبيت

```
عمار مكتبة تحميل pendulum
```

أو من داخل مشروعك:

```apl
استورد pendulum
```

## الاستخدام

المكتبة بتلف حزمة Python اسمها `pendulum`، فلازم تكون متسطبة:

```
pip install pendulum
```

## الكلمات اللي بتضيفها

**171 عنصراً عربياً** (الدوال: 69، الثوابت: 102).

| الكلمة | تقابل في Python | النوع |
|---|---|---|
| `بندولم_بارسير_بارس` | `pendulum.parser.parse` | دالة |
| `بندولم_بارسينج_بارس` | `pendulum.parsing.parse` | دالة |
| `بندولم_بارسينج_يسو_8601_بارس_يسو_8601` | `pendulum.parsing.iso8601.parse_iso8601` | دالة |
| `بندولم_بارسينج_يكسيبتيونس_بارسير_خطأ` | `pendulum.parsing.exceptions.ParserError` | دالة |
| `بندولم_تاريخ` | `pendulum.date` | دالة |
| `بندولم_تاريخ_ووقت` | `pendulum.datetime` | دالة |
| `بندولم_ترافيل` | `pendulum.travel` | دالة |
| `بندولم_ترافيل_إلى` | `pendulum.travel_to` | دالة |
| `بندولم_ترافيل_باك` | `pendulum.travel_back` | دالة |
| `بندولم_تز_تيميزون_بيندولوم_تيميزون` | `pendulum.tz.timezone.PendulumTimezone` | دالة |
| `بندولم_تز_تيميزون_بيندولوم_تيميزون_تاريخ_ووقت` | `pendulum.tz.timezone.PendulumTimezone.datetime` | دالة |
| `بندولم_تز_تيميزون_بيندولوم_تيميزون_كونفيرت` | `pendulum.tz.timezone.PendulumTimezone.convert` | دالة |
| `بندولم_تز_تيميزون_تيميزون` | `pendulum.tz.timezone.Timezone` | دالة |
| `بندولم_تز_تيميزون_تيميزون_تاريخ_ووقت` | `pendulum.tz.timezone.Timezone.datetime` | دالة |
| `بندولم_تز_تيميزون_تيميزون_فروم_ملف` | `pendulum.tz.timezone.Timezone.from_file` | دالة |
| `بندولم_تز_تيميزون_تيميزون_كونفيرت` | `pendulum.tz.timezone.Timezone.convert` | دالة |
| `بندولم_تز_تيميزون_ثابت_تيميزون` | `pendulum.tz.timezone.FixedTimezone` | دالة |
| `بندولم_تز_تيميزون_ثابت_تيميزون_تاريخ_ووقت` | `pendulum.tz.timezone.FixedTimezone.datetime` | دالة |
| `بندولم_تز_تيميزون_ثابت_تيميزون_تزنام` | `pendulum.tz.timezone.FixedTimezone.tzname` | دالة |
| `بندولم_تز_تيميزون_ثابت_تيميزون_دست` | `pendulum.tz.timezone.FixedTimezone.dst` | دالة |
| `بندولم_تز_تيميزون_ثابت_تيميزون_فروموتك` | `pendulum.tz.timezone.FixedTimezone.fromutc` | دالة |
| `بندولم_تز_تيميزون_ثابت_تيميزون_كونفيرت` | `pendulum.tz.timezone.FixedTimezone.convert` | دالة |
| `بندولم_تز_تيميزون_ثابت_تيميزون_وتكوفسيت` | `pendulum.tz.timezone.FixedTimezone.utcoffset` | دالة |
| `بندولم_تز_ثابت_تيميزون` | `pendulum.tz.fixed_timezone` | دالة |
| `بندولم_تز_لوكال_تيميزون` | `pendulum.tz.local_timezone` | دالة |
| `بندولم_تز_يكسيبتيونس_امبيجواوس_وقت` | `pendulum.tz.exceptions.AmbiguousTime` | دالة |
| `بندولم_تز_يكسيبتيونس_تيميزون_خطأ` | `pendulum.tz.exceptions.TimezoneError` | دالة |
| `بندولم_تز_يكسيبتيونس_نون_يكسيستينج_وقت` | `pendulum.tz.exceptions.NonExistingTime` | دالة |
| `بندولم_تز_يكسيبتيونس_ينفاليد_تيميزون` | `pendulum.tz.exceptions.InvalidTimezone` | دالة |
| `بندولم_تودي` | `pendulum.today` | دالة |
| `بندولم_تومورو` | `pendulum.tomorrow` | دالة |
| `بندولم_تيميزون` | `pendulum.timezone` | دالة |
| `بندولم_دوراتيون` | `pendulum.duration` | دالة |
| `بندولم_فروم_تيميستامب` | `pendulum.from_timestamp` | دالة |
| `بندولم_فروم_فورمات` | `pendulum.from_format` | دالة |
| `بندولم_فريز` | `pendulum.freeze` | دالة |
| `بندولم_فورماتينج_فرق_فورماتير_فرق_فورماتير` | `pendulum.formatting.difference_formatter.DifferenceFormatter` | دالة |
| `بندولم_فورماتينج_فرق_فورماتير_فرق_فورماتير_فورمات` | `pendulum.formatting.difference_formatter.DifferenceFormatter.format` | دالة |
| `بندولم_فورماتينج_فورماتير_فورماتير` | `pendulum.formatting.formatter.Formatter` | دالة |
| `بندولم_فورماتينج_فورماتير_فورماتير_بارس` | `pendulum.formatting.formatter.Formatter.parse` | دالة |
| `بندولم_فورماتينج_فورماتير_فورماتير_فورمات` | `pendulum.formatting.formatter.Formatter.format` | دالة |
| `بندولم_لوكال` | `pendulum.local` | دالة |
| `بندولم_لوكاليس_لغة_لغة` | `pendulum.locales.locale.Locale` | دالة |
| `بندولم_لوكاليس_لغة_لغة_بلورال` | `pendulum.locales.locale.Locale.plural` | دالة |
| `بندولم_لوكاليس_لغة_لغة_ترتيبي` | `pendulum.locales.locale.Locale.ordinal` | دالة |
| `بندولم_لوكاليس_لغة_لغة_ترجمة` | `pendulum.locales.locale.Locale.translation` | دالة |
| `بندولم_لوكاليس_لغة_لغة_جلب` | `pendulum.locales.locale.Locale.get` | دالة |
| `بندولم_لوكاليس_لغة_لغة_حمّل` | `pendulum.locales.locale.Locale.load` | دالة |
| `بندولم_لوكاليس_لغة_لغة_طابق_ترجمة` | `pendulum.locales.locale.Locale.match_translation` | دالة |
| `بندولم_لوكاليس_لغة_لغة_نورماليز_لغة` | `pendulum.locales.locale.Locale.normalize_locale` | دالة |
| `بندولم_لوكاليس_لغة_لغة_ورديناليز` | `pendulum.locales.locale.Locale.ordinalize` | دالة |
| `بندولم_ميكسينس_افتراضي_فورماتابل_ميكسين` | `pendulum.mixins.default.FormattableMixin` | دالة |
| `بندولم_ميكسينس_افتراضي_فورماتابل_ميكسين_فور_جسون` | `pendulum.mixins.default.FormattableMixin.for_json` | دالة |
| `بندولم_ميكسينس_افتراضي_فورماتابل_ميكسين_فورمات` | `pendulum.mixins.default.FormattableMixin.format` | دالة |
| `بندولم_نو` | `pendulum.now` | دالة |
| `بندولم_نيف` | `pendulum.naive` | دالة |
| `بندولم_هيلبيرس_أسبوع_ستارتس_عند` | `pendulum.helpers.week_starts_at` | دالة |
| `بندولم_هيلبيرس_أسبوع_نهاية_عند` | `pendulum.helpers.week_ends_at` | دالة |
| `بندولم_هيلبيرس_أضف_دوراتيون` | `pendulum.helpers.add_duration` | دالة |
| `بندولم_هيلبيرس_جلب_لغة` | `pendulum.helpers.get_locale` | دالة |
| `بندولم_هيلبيرس_ضبط_لغة` | `pendulum.helpers.set_locale` | دالة |
| `بندولم_هيلبيرس_فورمات_ديف` | `pendulum.helpers.format_diff` | دالة |
| `بندولم_هيلبيرس_لغة` | `pendulum.helpers.locale` | دالة |
| `بندولم_وقت` | `pendulum.time` | دالة |
| `بندولم_يستيردي` | `pendulum.yesterday` | دالة |
| `بندولم_يكسيبتيونس_بيندولوم_استثناء` | `pendulum.exceptions.PendulumException` | دالة |
| `بندولم_ينتيرفال` | `pendulum.interval` | دالة |
| `بندولم_ينستانك` | `pendulum.instance` | دالة |
| `بندولم_يوم_أسبوع_يوم` | `pendulum.day.WeekDay` | دالة |
| `بندولم_DAYS_PER_WEEK` | `pendulum.DAYS_PER_WEEK` | ثابت |
| `بندولم_HOURS_PER_DAY` | `pendulum.HOURS_PER_DAY` | ثابت |
| `بندولم_TYPE_تشيكينج` | `pendulum.TYPE_CHECKING` | ثابت |
| `بندولم_WEEKS_PER_YEAR` | `pendulum.WEEKS_PER_YEAR` | ثابت |
| `بندولم_YEARS_PER_ديكاد` | `pendulum.YEARS_PER_DECADE` | ثابت |
| `بندولم_YEARS_PER_سينتوري` | `pendulum.YEARS_PER_CENTURY` | ثابت |
| `بندولم_بارسينج_يسو_8601_HOURS_PER_DAY` | `pendulum.parsing.iso8601.HOURS_PER_DAY` | ثابت |
| `بندولم_بارسينج_يسو_8601_ثوانٍ_PER_دقيقة` | `pendulum.parsing.iso8601.SECONDS_PER_MINUTE` | ثابت |
| `بندولم_بارسينج_يسو_8601_دقائق_PER_HOUR` | `pendulum.parsing.iso8601.MINUTES_PER_HOUR` | ثابت |
| `بندولم_تز_POST_ترانسيتيون` | `pendulum.tz.POST_TRANSITION` | ثابت |
| `بندولم_تز_PRE_ترانسيتيون` | `pendulum.tz.PRE_TRANSITION` | ثابت |
| `بندولم_تز_ترانسيتيون_ERROR` | `pendulum.tz.TRANSITION_ERROR` | ثابت |
| `بندولم_تز_تيميزون_POST_ترانسيتيون` | `pendulum.tz.timezone.POST_TRANSITION` | ثابت |
| `بندولم_تز_تيميزون_PRE_ترانسيتيون` | `pendulum.tz.timezone.PRE_TRANSITION` | ثابت |
| `بندولم_تز_تيميزون_TYPE_تشيكينج` | `pendulum.tz.timezone.TYPE_CHECKING` | ثابت |
| `بندولم_تز_تيميزون_ترانسيتيون_ERROR` | `pendulum.tz.timezone.TRANSITION_ERROR` | ثابت |
| `بندولم_تز_يكسيبتيونس_TYPE_تشيكينج` | `pendulum.tz.exceptions.TYPE_CHECKING` | ثابت |
| `بندولم_تويسدي` | `pendulum.TUESDAY` | ثابت |
| `بندولم_ثوانٍ_PER_DAY` | `pendulum.SECONDS_PER_DAY` | ثابت |
| `بندولم_ثوانٍ_PER_HOUR` | `pendulum.SECONDS_PER_HOUR` | ثابت |
| `بندولم_ثوانٍ_PER_دقيقة` | `pendulum.SECONDS_PER_MINUTE` | ثابت |
| `بندولم_ثورسدي` | `pendulum.THURSDAY` | ثابت |
| `بندولم_دقائق_PER_HOUR` | `pendulum.MINUTES_PER_HOUR` | ثابت |
| `بندولم_ساتوردي` | `pendulum.SATURDAY` | ثابت |
| `بندولم_سوندي` | `pendulum.SUNDAY` | ثابت |
| `بندولم_فريدي` | `pendulum.FRIDAY` | ثابت |
| `بندولم_فورماتينج_فرق_فورماتير_DAYS_IN_نيرلي_A_MONTH` | `pendulum.formatting.difference_formatter.DAYS_IN_NEARLY_A_MONTH` | ثابت |
| `بندولم_فورماتينج_فرق_فورماتير_DAYS_OF_WEEK` | `pendulum.formatting.difference_formatter.DAYS_OF_WEEK` | ثابت |
| `بندولم_فورماتينج_فرق_فورماتير_DAYS_ثريشولد_FOR_HALF_MONTH` | `pendulum.formatting.difference_formatter.DAYS_THRESHOLD_FOR_HALF_MONTH` | ثابت |
| `بندولم_فورماتينج_فرق_فورماتير_DAYS_ثريشولد_FOR_HALF_WEEK` | `pendulum.formatting.difference_formatter.DAYS_THRESHOLD_FOR_HALF_WEEK` | ثابت |
| `بندولم_فورماتينج_فرق_فورماتير_FEW_ثوانٍ_MAX` | `pendulum.formatting.difference_formatter.FEW_SECONDS_MAX` | ثابت |
| `بندولم_فورماتينج_فرق_فورماتير_HOURS_IN_نيرلي_A_DAY` | `pendulum.formatting.difference_formatter.HOURS_IN_NEARLY_A_DAY` | ثابت |
| `بندولم_فورماتينج_فرق_فورماتير_KEY_AFTER` | `pendulum.formatting.difference_formatter.KEY_AFTER` | ثابت |
| `بندولم_فورماتينج_فرق_فورماتير_KEY_PAST` | `pendulum.formatting.difference_formatter.KEY_PAST` | ثابت |
| `بندولم_فورماتينج_فرق_فورماتير_KEY_فوتور` | `pendulum.formatting.difference_formatter.KEY_FUTURE` | ثابت |
| `بندولم_فورماتينج_فرق_فورماتير_KEY_قبل` | `pendulum.formatting.difference_formatter.KEY_BEFORE` | ثابت |
| `بندولم_فورماتينج_فرق_فورماتير_ثوانٍ_OF_دقيقة` | `pendulum.formatting.difference_formatter.SECONDS_OF_MINUTE` | ثابت |
| `بندولم_فورماتينج_فرق_فورماتير_مونثس_IN_نيرلي_A_YEAR` | `pendulum.formatting.difference_formatter.MONTHS_IN_NEARLY_A_YEAR` | ثابت |
| `بندولم_فورماتينج_فرق_فورماتير_مونثس_ثريشولد_FOR_HALF_YEAR` | `pendulum.formatting.difference_formatter.MONTHS_THRESHOLD_FOR_HALF_YEAR` | ثابت |
| `بندولم_فورماتينج_فورماتير_TYPE_تشيكينج` | `pendulum.formatting.formatter.TYPE_CHECKING` | ثابت |
| `بندولم_كونستانتس_ATOM` | `pendulum.constants.ATOM` | ثابت |
| `بندولم_كونستانتس_DAYS_PER_L_YEAR` | `pendulum.constants.DAYS_PER_L_YEAR` | ثابت |
| `بندولم_كونستانتس_DAYS_PER_N_YEAR` | `pendulum.constants.DAYS_PER_N_YEAR` | ثابت |
| `بندولم_كونستانتس_DAYS_PER_WEEK` | `pendulum.constants.DAYS_PER_WEEK` | ثابت |
| `بندولم_كونستانتس_EPOCH_YEAR` | `pendulum.constants.EPOCH_YEAR` | ثابت |
| `بندولم_كونستانتس_HOURS_PER_DAY` | `pendulum.constants.HOURS_PER_DAY` | ثابت |
| `بندولم_كونستانتس_RSS` | `pendulum.constants.RSS` | ثابت |
| `بندولم_كونستانتس_SECS_PER_400_YEARS` | `pendulum.constants.SECS_PER_400_YEARS` | ثابت |
| `بندولم_كونستانتس_SECS_PER_DAY` | `pendulum.constants.SECS_PER_DAY` | ثابت |
| `بندولم_كونستانتس_SECS_PER_HOUR` | `pendulum.constants.SECS_PER_HOUR` | ثابت |
| `بندولم_كونستانتس_SECS_PER_MIN` | `pendulum.constants.SECS_PER_MIN` | ثابت |
| `بندولم_كونستانتس_TM_APRIL` | `pendulum.constants.TM_APRIL` | ثابت |
| `بندولم_كونستانتس_TM_JULY` | `pendulum.constants.TM_JULY` | ثابت |
| `بندولم_كونستانتس_TM_JUNE` | `pendulum.constants.TM_JUNE` | ثابت |
| `بندولم_كونستانتس_TM_MARCH` | `pendulum.constants.TM_MARCH` | ثابت |
| `بندولم_كونستانتس_TM_MAY` | `pendulum.constants.TM_MAY` | ثابت |
| `بندولم_كونستانتس_TM_اوجوست` | `pendulum.constants.TM_AUGUST` | ثابت |
| `بندولم_كونستانتس_TM_تويسدي` | `pendulum.constants.TM_TUESDAY` | ثابت |
| `بندولم_كونستانتس_TM_ثورسدي` | `pendulum.constants.TM_THURSDAY` | ثابت |
| `بندولم_كونستانتس_TM_جانواري` | `pendulum.constants.TM_JANUARY` | ثابت |
| `بندولم_كونستانتس_TM_ديسيمبير` | `pendulum.constants.TM_DECEMBER` | ثابت |
| `بندولم_كونستانتس_TM_ساتوردي` | `pendulum.constants.TM_SATURDAY` | ثابت |
| `بندولم_كونستانتس_TM_سوندي` | `pendulum.constants.TM_SUNDAY` | ثابت |
| `بندولم_كونستانتس_TM_سيبتيمبير` | `pendulum.constants.TM_SEPTEMBER` | ثابت |
| `بندولم_كونستانتس_TM_فريدي` | `pendulum.constants.TM_FRIDAY` | ثابت |
| `بندولم_كونستانتس_TM_فيبرواري` | `pendulum.constants.TM_FEBRUARY` | ثابت |
| `بندولم_كونستانتس_TM_موندي` | `pendulum.constants.TM_MONDAY` | ثابت |
| `بندولم_كونستانتس_TM_نوفيمبير` | `pendulum.constants.TM_NOVEMBER` | ثابت |
| `بندولم_كونستانتس_TM_وكتوبير` | `pendulum.constants.TM_OCTOBER` | ثابت |
| `بندولم_كونستانتس_TM_ويدنيسدي` | `pendulum.constants.TM_WEDNESDAY` | ثابت |
| `بندولم_كونستانتس_USECS_PER_SEC` | `pendulum.constants.USECS_PER_SEC` | ثابت |
| `بندولم_كونستانتس_US_PER_ثانية` | `pendulum.constants.US_PER_SECOND` | ثابت |
| `بندولم_كونستانتس_W3C` | `pendulum.constants.W3C` | ثابت |
| `بندولم_كونستانتس_WEEKS_PER_YEAR` | `pendulum.constants.WEEKS_PER_YEAR` | ثابت |
| `بندولم_كونستانتس_YEARS_PER_ديكاد` | `pendulum.constants.YEARS_PER_DECADE` | ثابت |
| `بندولم_كونستانتس_YEARS_PER_سينتوري` | `pendulum.constants.YEARS_PER_CENTURY` | ثابت |
| `بندولم_كونستانتس_ثوانٍ_PER_DAY` | `pendulum.constants.SECONDS_PER_DAY` | ثابت |
| `بندولم_كونستانتس_ثوانٍ_PER_HOUR` | `pendulum.constants.SECONDS_PER_HOUR` | ثابت |
| `بندولم_كونستانتس_ثوانٍ_PER_دقيقة` | `pendulum.constants.SECONDS_PER_MINUTE` | ثابت |
| `بندولم_كونستانتس_دقائق_PER_HOUR` | `pendulum.constants.MINUTES_PER_HOUR` | ثابت |
| `بندولم_كونستانتس_رفك1036` | `pendulum.constants.RFC1036` | ثابت |
| `بندولم_كونستانتس_رفك123` | `pendulum.constants.RFC1123` | ثابت |
| `بندولم_كونستانتس_رفك282` | `pendulum.constants.RFC2822` | ثابت |
| `بندولم_كونستانتس_رفك39` | `pendulum.constants.RFC3339` | ثابت |
| `بندولم_كونستانتس_رفك39_يكستينديد` | `pendulum.constants.RFC3339_EXTENDED` | ثابت |
| `بندولم_كونستانتس_رفك82` | `pendulum.constants.RFC822` | ثابت |
| `بندولم_كونستانتس_رفك850` | `pendulum.constants.RFC850` | ثابت |
| `بندولم_كونستانتس_كوكي` | `pendulum.constants.COOKIE` | ثابت |
| `بندولم_كونستانتس_مونثس_PER_YEAR` | `pendulum.constants.MONTHS_PER_YEAR` | ثابت |
| `بندولم_كونستانتس_يسو8601` | `pendulum.constants.ISO8601` | ثابت |
| `بندولم_كونستانتس_يسو8601_يكستينديد` | `pendulum.constants.ISO8601_EXTENDED` | ثابت |
| `بندولم_مونثس_PER_YEAR` | `pendulum.MONTHS_PER_YEAR` | ثابت |
| `بندولم_موندي` | `pendulum.MONDAY` | ثابت |
| `بندولم_هيلبيرس_TYPE_تشيكينج` | `pendulum.helpers.TYPE_CHECKING` | ثابت |
| `بندولم_ويدنيسدي` | `pendulum.WEDNESDAY` | ثابت |
| `بندولم_يوم_أسبوع_يوم_تويسدي` | `pendulum.day.WeekDay.TUESDAY` | ثابت |
| `بندولم_يوم_أسبوع_يوم_ثورسدي` | `pendulum.day.WeekDay.THURSDAY` | ثابت |
| `بندولم_يوم_أسبوع_يوم_ساتوردي` | `pendulum.day.WeekDay.SATURDAY` | ثابت |
| `بندولم_يوم_أسبوع_يوم_سوندي` | `pendulum.day.WeekDay.SUNDAY` | ثابت |
| `بندولم_يوم_أسبوع_يوم_فريدي` | `pendulum.day.WeekDay.FRIDAY` | ثابت |
| `بندولم_يوم_أسبوع_يوم_موندي` | `pendulum.day.WeekDay.MONDAY` | ثابت |
| `بندولم_يوم_أسبوع_يوم_ويدنيسدي` | `pendulum.day.WeekDay.WEDNESDAY` | ثابت |
