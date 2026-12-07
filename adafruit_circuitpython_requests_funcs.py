"""مولّد تلقائياً — مكتبة adafruit_circuitpython_requests لـ APL.

مكتبة adafruit_requests للغة APL.

كل الأسماء وُلّدت آلياً من معرّفات الحزمة الحقيقية adafruit_requests، وتُرجم كل اسم إلى مسار
Python كامل. كل عنصر يشير إلى كائن Python حقيقي في الحزمة.
"""

import re

ADAFRUIT_CIRCUITPYTHON_REQUESTS_FUNCS = {
    "ادافرويت_ريكويستس_اوت_من_ريتريس": "adafruit_requests.OutOfRetries",
    "ادافرويت_ريكويستس_ريسبونس": "adafruit_requests.Response",
    "ادافرويت_ريكويستس_ريسبونس_أغلق": "adafruit_requests.Response.close",
    "ادافرويت_ريكويستس_ريسبونس_تكرار_كونتينت": "adafruit_requests.Response.iter_content",
    "ادافرويت_ريكويستس_ريسبونس_جسون": "adafruit_requests.Response.json",
    "ادافرويت_ريكويستس_سيسيون": "adafruit_requests.Session",
    "ادافرويت_ريكويستس_سيسيون_احذف": "adafruit_requests.Session.delete",
    "ادافرويت_ريكويستس_سيسيون_باتش": "adafruit_requests.Session.patch",
    "ادافرويت_ريكويستس_سيسيون_بوت": "adafruit_requests.Session.put",
    "ادافرويت_ريكويستس_سيسيون_بوست": "adafruit_requests.Session.post",
    "ادافرويت_ريكويستس_سيسيون_جلب": "adafruit_requests.Session.get",
    "ادافرويت_ريكويستس_سيسيون_خيارات": "adafruit_requests.Session.options",
    "ادافرويت_ريكويستس_سيسيون_رأس": "adafruit_requests.Session.head",
    "ادافرويت_ريكويستس_سيسيون_ريكويست": "adafruit_requests.Session.request",
}

ADAFRUIT_CIRCUITPYTHON_REQUESTS_CONSTS = {
    "ادافرويت_ريكويستس_SEEK_END": "adafruit_requests.SEEK_END",
}

IMPORT_MODULES = ['adafruit_requests']
IMPORT_CHECK = r"(?<![\w.])(?:adafruit_requests)\."
IMPORT_STATEMENT = "import " + ", ".join(IMPORT_MODULES)

ADAFRUIT_CIRCUITPYTHON_REQUESTS_HELP = [
    "# adafruit_circuitpython_requests - مكتبة adafruit_requests للغة APL",
]

_ADAFRUIT_CIRCUITPYTHON_REQUESTS_TOKEN = re.compile(
    r"(?P<dot>\.)?"
    r"(?P<word>(?!\d)[\w\u064B-\u065F\u0670]+)"
    r"(?P<open>\s*\()?"
)

USER_NAMES = set()


def _adafruit_circuitpython_requests_replace(match):
    dot = match.group("dot")
    word = match.group("word")
    open_paren = match.group("open")
    if word in USER_NAMES:
        return match.group(0)
    if dot:
        return match.group(0)
    if word in ADAFRUIT_CIRCUITPYTHON_REQUESTS_CONSTS:
        return ADAFRUIT_CIRCUITPYTHON_REQUESTS_CONSTS[word]
    if word in ADAFRUIT_CIRCUITPYTHON_REQUESTS_FUNCS:
        return ADAFRUIT_CIRCUITPYTHON_REQUESTS_FUNCS[word] + (open_paren or "")
    return match.group(0)


def ADAFRUIT_CIRCUITPYTHON_REQUESTS_SUBSTITUTE(text):
    """يترجم كلمات المكتبة في نص واحد ويُرجع المترجم."""
    if not text:
        return text
    return _ADAFRUIT_CIRCUITPYTHON_REQUESTS_TOKEN.sub(_adafruit_circuitpython_requests_replace, text)
