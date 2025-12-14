from datetime import date

from ciphers.models import CipherDayHistory


def get_today_cipher():
    return (
        CipherDayHistory.objects.select_related('cipher')
        .filter(date=date.today())
        .first()
    )
