from datetime import datetime, timedelta
from zoneinfo import ZoneInfo
from .cron import parse_cron


def next_run(expr: str, after: datetime, tz: str = "UTC") -> datetime:
    mins, hrs, dom, mon, dow = parse_cron(expr)
    t = after.astimezone(ZoneInfo(tz)).replace(second=0, microsecond=0) + timedelta(minutes=1)
    for _ in range(60 * 24 * 366):
        if t.minute in mins and t.hour in hrs and t.day in dom and t.month in mon and (t.weekday() + 1) % 7 in dow:
            return t
        t += timedelta(minutes=1)
    raise RuntimeError("no run within a year")
