import pytz
from django.utils import timezone


def tz_data(request):
    context = {
        'current_time': timezone.now(),
        'timezones': pytz.common_timezones,
    }
    return context