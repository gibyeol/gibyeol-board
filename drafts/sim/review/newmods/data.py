# Source registry. opened: how the text was read.
#  "curl-today"   = article text fetched 2026-11-26 in this run and the quoted line matched
#  "staged"       = text saved earlier today in wondu-archive staging/shop-trends-2026-11-26, line matched by grep in this run
#  "owner-screen" = 원두 휴대폰 화면 (대화 원문 위치 표기)
S = {}
def src(id, url, publisher, date, opened, took, quote=""):
    S[id] = dict(url=url, publisher=publisher, date=date, opened=opened, took=took, quote=quote)

DEALS = {}
def deal(id, buys=(), brands=(), gaps=(), na=None, leads=(), interest=(), context=()):
    DEALS[id] = dict(buys=list(buys), brands=list(brands), search_interest=list(interest), context=list(context), gaps=list(gaps), not_applicable=na, unverified_leads=list(leads))

def B(item, source, date, certainty, kind):
    return dict(item=item, source=source, date=date, certainty=certainty, kind=kind)
def R(cat, brand, reason, source, date, certainty, note=None):
    d = dict(category_from_source=cat, brand=brand, reason=reason, source=source, date=date, certainty=certainty)
    if note: d["note"] = note
    return d
