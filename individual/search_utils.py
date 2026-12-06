from django.db.models import Q

MAX_SEARCH_LEN = 100


def build_search_q(term, fields, json_fields=None):
    """OR icontains across standard fields and json_ext keys; AND across whitespace tokens."""
    term = (term or "").strip()[:MAX_SEARCH_LEN]
    if not term:
        return Q()
    q = Q()
    for token in term.split():
        tq = Q()
        for f in fields:
            tq |= Q(**{f"{f}__icontains": token})
        for json_col, keys in (json_fields or {}).items():
            for k in keys:
                tq |= Q(**{f"{json_col}__{k}__icontains": token})
        q &= tq
    return q
