"""South Korea Statutory Severance Pay (퇴직금) Calculator — MOEL Formula (MIT License)."""
from datetime import date

def calc_korea_severance(
    start_date: date,
    last_working_day: date,
    last_3_months_wages: float,
    last_3_months_days: int = 92,
    annual_bonus_12m: float = 0.0,
    prior_year_unused_leave_allowance: float = 0.0,
    daily_ordinary_wage: float = 0.0,
) -> dict:
    service_days = (last_working_day - start_date).days + 1
    if service_days < 365:
        return {"eligible": False, "service_days": service_days, "severance_krw": 0}
    numerator = (
        last_3_months_wages
        + (annual_bonus_12m * 3.0 / 12.0)
        + (prior_year_unused_leave_allowance * 3.0 / 12.0)
    )
    daily_avg = numerator / last_3_months_days
    effective_daily = max(daily_avg, daily_ordinary_wage)
    severance = round(effective_daily * 30.0 * (service_days / 365.0))
    return {
        "eligible": True,
        "service_days": service_days,
        "daily_average_wage_krw": round(daily_avg),
        "effective_daily_wage_krw": round(effective_daily),
        "severance_krw": severance,
    }

if __name__ == "__main__":
    sample = calc_korea_severance(
        start_date=date(2023, 1, 1),
        last_working_day=date(2026, 12, 31),
        last_3_months_wages=12_000_000,
        last_3_months_days=92,
        annual_bonus_12m=4_000_000,
    )
    print("Sample Korea Severance Result:", sample)
