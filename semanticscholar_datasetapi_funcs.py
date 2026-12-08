"""مولّد تلقائياً — مكتبة semanticscholar_datasetapi لـ APL.

مكتبة semanticscholar_datasetapi للغة APL.

كل الأسماء وُلّدت آلياً من معرّفات الحزمة الحقيقية semanticscholar_datasetapi، وتُرجم كل اسم إلى مسار
Python كامل. كل عنصر يشير إلى كائن Python حقيقي في الحزمة.
"""

import re

SEMANTICSCHOLAR_DATASETAPI_FUNCS = {
    "سيمانتيكستشولار_داتاسيتابي_ابي_سيمانتيك_ستشولار_داتاسيت": "semanticscholar_datasetapi.api.SemanticScholarDataset",
    "سيمانتيكستشولار_داتاسيتابي_ابي_سيمانتيك_ستشولار_داتاسيت_جلب_افيلابل_داتاسيتس": "semanticscholar_datasetapi.api.SemanticScholarDataset.get_available_datasets",
    "سيمانتيكستشولار_داتاسيتابي_ابي_سيمانتيك_ستشولار_داتاسيت_جلب_افيلابل_ريليسيس": "semanticscholar_datasetapi.api.SemanticScholarDataset.get_available_releases",
    "سيمانتيكستشولار_داتاسيتابي_ابي_سيمانتيك_ستشولار_داتاسيت_جلب_دونلود_ورلس_فروم_ديفس": "semanticscholar_datasetapi.api.SemanticScholarDataset.get_download_urls_from_diffs",
    "سيمانتيكستشولار_داتاسيتابي_ابي_سيمانتيك_ستشولار_داتاسيت_جلب_دونلود_ورلس_فروم_ريليس": "semanticscholar_datasetapi.api.SemanticScholarDataset.get_download_urls_from_release",
    "سيمانتيكستشولار_داتاسيتابي_ابي_سيمانتيك_ستشولار_داتاسيت_دونلود_باست_ريليس": "semanticscholar_datasetapi.api.SemanticScholarDataset.download_past_release",
    "سيمانتيكستشولار_داتاسيتابي_ابي_سيمانتيك_ستشولار_داتاسيت_دونلود_ديفس": "semanticscholar_datasetapi.api.SemanticScholarDataset.download_diffs",
    "سيمانتيكستشولار_داتاسيتابي_ابي_سيمانتيك_ستشولار_داتاسيت_دونلود_لاتيست_ريليس": "semanticscholar_datasetapi.api.SemanticScholarDataset.download_latest_release",
}

SEMANTICSCHOLAR_DATASETAPI_CONSTS = {
    "سيمانتيكستشولار_داتاسيتابي_ابي_سيمانتيك_ستشولار_داتاسيت_BASE_URL": "semanticscholar_datasetapi.api.SemanticScholarDataset.BASE_URL",
    "سيمانتيكستشولار_داتاسيتابي_ابي_سيمانتيك_ستشولار_داتاسيت_CHUNK_SIZE": "semanticscholar_datasetapi.api.SemanticScholarDataset.CHUNK_SIZE",
    "سيمانتيكستشولار_داتاسيتابي_ابي_سيمانتيك_ستشولار_داتاسيت_RETRY_TOTAL": "semanticscholar_datasetapi.api.SemanticScholarDataset.RETRY_TOTAL",
    "سيمانتيكستشولار_داتاسيتابي_ابي_سيمانتيك_ستشولار_داتاسيت_RETRY_باكوف_عامل": "semanticscholar_datasetapi.api.SemanticScholarDataset.RETRY_BACKOFF_FACTOR",
    "سيمانتيكستشولار_داتاسيتابي_ابي_سيمانتيك_ستشولار_داتاسيت_SAVE_DIR": "semanticscholar_datasetapi.api.SemanticScholarDataset.SAVE_DIR",
    "سيمانتيكستشولار_داتاسيتابي_ابي_سيمانتيك_ستشولار_داتاسيت_ريكويست_مهلة": "semanticscholar_datasetapi.api.SemanticScholarDataset.REQUEST_TIMEOUT",
}

IMPORT_MODULES = ['semanticscholar_datasetapi', 'semanticscholar_datasetapi.api']
IMPORT_CHECK = r"(?<![\w.])(?:semanticscholar_datasetapi)\."
IMPORT_STATEMENT = "import " + ", ".join(IMPORT_MODULES)

SEMANTICSCHOLAR_DATASETAPI_HELP = [
    "# semanticscholar_datasetapi - مكتبة semanticscholar_datasetapi للغة APL",
]

_SEMANTICSCHOLAR_DATASETAPI_TOKEN = re.compile(
    r"(?P<dot>\.)?"
    r"(?P<word>(?!\d)[\w\u064B-\u065F\u0670]+)"
    r"(?P<open>\s*\()?"
)

USER_NAMES = set()


def _semanticscholar_datasetapi_replace(match):
    dot = match.group("dot")
    word = match.group("word")
    open_paren = match.group("open")
    if word in USER_NAMES:
        return match.group(0)
    if dot:
        return match.group(0)
    if word in SEMANTICSCHOLAR_DATASETAPI_CONSTS:
        return SEMANTICSCHOLAR_DATASETAPI_CONSTS[word]
    if word in SEMANTICSCHOLAR_DATASETAPI_FUNCS:
        return SEMANTICSCHOLAR_DATASETAPI_FUNCS[word] + (open_paren or "")
    return match.group(0)


def SEMANTICSCHOLAR_DATASETAPI_SUBSTITUTE(text):
    """يترجم كلمات المكتبة في نص واحد ويُرجع المترجم."""
    if not text:
        return text
    return _SEMANTICSCHOLAR_DATASETAPI_TOKEN.sub(_semanticscholar_datasetapi_replace, text)
