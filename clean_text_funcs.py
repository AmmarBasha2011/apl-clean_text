"""مولّد تلقائياً — مكتبة clean_text لـ APL.

مكتبة cleantext للغة APL.

كل الأسماء وُلّدت آلياً من معرّفات الحزمة الحقيقية cleantext، وتُرجم كل اسم إلى مسار
Python كامل. كل عنصر يشير إلى كائن Python حقيقي في الحزمة.
"""

import re

CLEAN_TEXT_FUNCS = {
    "كلينتيكست_سبيسيالس_ساف_ريبلاك": "cleantext.specials.save_replace",
    "كلينتيكست_سبيسيالس_نورم": "cleantext.specials.norm",
    "كلينتيكست_سكليرن_كلين_ترانسفورمير": "cleantext.sklearn.CleanTransformer",
    "كلينتيكست_سكليرن_كلين_ترانسفورمير_بارتيال_فيت": "cleantext.sklearn.CleanTransformer.partial_fit",
    "كلينتيكست_سكليرن_كلين_ترانسفورمير_ترانسفورم": "cleantext.sklearn.CleanTransformer.transform",
    "كلينتيكست_سكليرن_كلين_ترانسفورمير_جلب_فيتور_ناميس_اوت": "cleantext.sklearn.CleanTransformer.get_feature_names_out",
    "كلينتيكست_سكليرن_كلين_ترانسفورمير_فيت": "cleantext.sklearn.CleanTransformer.fit",
    "كلينتيكست_وتيلس_احذف_سوبسترينجس": "cleantext.utils.remove_substrings",
}

CLEAN_TEXT_CONSTS = {
}

IMPORT_MODULES = ['cleantext', 'cleantext.clean', 'cleantext.sklearn', 'cleantext.specials', 'cleantext.utils']
IMPORT_CHECK = r"(?<![\w.])(?:cleantext)\."
IMPORT_STATEMENT = "import " + ", ".join(IMPORT_MODULES)

CLEAN_TEXT_HELP = [
    "# clean_text - مكتبة cleantext للغة APL",
]

_CLEAN_TEXT_TOKEN = re.compile(
    r"(?P<dot>\.)?"
    r"(?P<word>(?!\d)[\w\u064B-\u065F\u0670]+)"
    r"(?P<open>\s*\()?"
)

USER_NAMES = set()


def _clean_text_replace(match):
    dot = match.group("dot")
    word = match.group("word")
    open_paren = match.group("open")
    if word in USER_NAMES:
        return match.group(0)
    if dot:
        return match.group(0)
    if word in CLEAN_TEXT_CONSTS:
        return CLEAN_TEXT_CONSTS[word]
    if word in CLEAN_TEXT_FUNCS:
        return CLEAN_TEXT_FUNCS[word] + (open_paren or "")
    return match.group(0)


def CLEAN_TEXT_SUBSTITUTE(text):
    """يترجم كلمات المكتبة في نص واحد ويُرجع المترجم."""
    if not text:
        return text
    return _CLEAN_TEXT_TOKEN.sub(_clean_text_replace, text)
