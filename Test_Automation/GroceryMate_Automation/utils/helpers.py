"""
Small helper functions shared by the tests.
"""
import uuid
from datetime import date, timedelta


def _years_ago(years: int) -> date:
    today = date.today()
    try:
        return today.replace(year=today.year - years)
    except ValueError:  # when today is 29 Feb and the target year is not a leap year
        return today.replace(year=today.year - years, day=28)


def dob_string(years_old: int, extra_days: int = 0) -> str:
    """
    Return a date of birth in DD-MM-YYYY for someone who is `years_old` today.

    Extra_days > 0 makes the person younger by that many days (e.g.,
    17-year-old + 1 day => turns 18 tomorrow... use with years_old=18 to get
    'turns 18 tomorrow'). Extra_days < 0 makes them older.
    """
    born = _years_ago(years_old) + timedelta(days=extra_days)
    return born.strftime("%d-%m-%Y")


def unique_email(prefix: str = "tester") -> str:
    """
    Return a unique e-mail address so registration tests can be re-run.
    """
    return f"{prefix}_{uuid.uuid4().hex[:8]}@testdomain.com"


def unique_name(prefix: str = "Tester") -> str:
    """
    Return a unique full name. The webpage treats the full name as the username
    and rejects a name that already exists.
    """
    return f"{prefix} {uuid.uuid4().hex[:8]}"