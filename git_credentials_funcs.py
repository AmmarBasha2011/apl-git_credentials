"""مولّد تلقائياً — مكتبة git_credentials لـ APL.

مكتبة git_credentials للغة APL.

كل الأسماء وُلّدت آلياً من معرّفات الحزمة الحقيقية git_credentials، وتُرجم كل اسم إلى مسار
Python كامل. كل عنصر يشير إلى كائن Python حقيقي في الحزمة.
"""

import re

GIT_CREDENTIALS_FUNCS = {
    "جيت_كريدينتيالس_كريدينتيالس_جيت_كريدينتيال_خطأ": "git_credentials.credentials.GitCredentialError",
    "جيت_كريدينتيالس_كريدينتيالس_جيت_كريدينتيال_ديسكريبتيون": "git_credentials.credentials.GitCredentialDescription",
    "جيت_كريدينتيالس_كريدينتيالس_جيت_كريدينتيال_نوت_ستوريد_خطأ": "git_credentials.credentials.GitCredentialNotStoredError",
    "جيت_كريدينتيالس_كريدينتيالس_جيت_كريدينتيالس": "git_credentials.credentials.GitCredentials",
    "جيت_كريدينتيالس_كريدينتيالس_جيت_كريدينتيالس_ابروف": "git_credentials.credentials.GitCredentials.approve",
    "جيت_كريدينتيالس_كريدينتيالس_جيت_كريدينتيالس_ريجيكت": "git_credentials.credentials.GitCredentials.reject",
    "جيت_كريدينتيالس_كريدينتيالس_جيت_كريدينتيالس_فيل": "git_credentials.credentials.GitCredentials.fill",
}

GIT_CREDENTIALS_CONSTS = {
}

IMPORT_MODULES = ['git_credentials', 'git_credentials.credentials']
IMPORT_CHECK = r"(?<![\w.])(?:git_credentials)\."
IMPORT_STATEMENT = "import " + ", ".join(IMPORT_MODULES)

GIT_CREDENTIALS_HELP = [
    "# git_credentials - مكتبة git_credentials للغة APL",
]

_GIT_CREDENTIALS_TOKEN = re.compile(
    r"(?P<dot>\.)?"
    r"(?P<word>(?!\d)[\w\u064B-\u065F\u0670]+)"
    r"(?P<open>\s*\()?"
)

USER_NAMES = set()


def _git_credentials_replace(match):
    dot = match.group("dot")
    word = match.group("word")
    open_paren = match.group("open")
    if word in USER_NAMES:
        return match.group(0)
    if dot:
        return match.group(0)
    if word in GIT_CREDENTIALS_CONSTS:
        return GIT_CREDENTIALS_CONSTS[word]
    if word in GIT_CREDENTIALS_FUNCS:
        return GIT_CREDENTIALS_FUNCS[word] + (open_paren or "")
    return match.group(0)


def GIT_CREDENTIALS_SUBSTITUTE(text):
    """يترجم كلمات المكتبة في نص واحد ويُرجع المترجم."""
    if not text:
        return text
    return _GIT_CREDENTIALS_TOKEN.sub(_git_credentials_replace, text)
