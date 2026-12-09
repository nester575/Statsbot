"""Регрессия: в пятницу бот не присылал напоминание.

python-telegram-bot 20+ нумерует дни для run_daily как 0=воскресенье … 6=суббота.
Стояло days=(0,1,2,3,4) в расчёте на пн–пт, а по факту было вс–чт.
Теперь job запускается каждый день, а выходные отсекает is_working_day().
"""
from datetime import date, timedelta

import bot
import tg_bot


def _ptb_day(d):
    """Номер дня в нумерации PTB 20+ (0=вс)."""
    return (d.weekday() + 1) % 7


def test_reminder_scheduled_every_day():
    assert set(tg_bot.REMINDER_DAYS) == set(range(7))


def test_every_working_day_gets_reminder():
    """Пн–пт (неделя 4–8 мая 2026) — job стартует и is_working_day пропускает."""
    monday = date(2026, 5, 4)
    for i in range(5):
        d = monday + timedelta(days=i)
        assert _ptb_day(d) in tg_bot.REMINDER_DAYS, d.strftime("%A")
        assert bot.is_working_day(d), d.strftime("%A")


def test_friday_explicitly():
    friday = date(2026, 12, 11)
    assert friday.weekday() == 4
    assert _ptb_day(friday) in tg_bot.REMINDER_DAYS
    assert bot.is_working_day(friday)


def test_weekend_filtered_by_working_day():
    assert not bot.is_working_day(date(2026, 12, 12))  # сб
    assert not bot.is_working_day(date(2026, 12, 13))  # вс
