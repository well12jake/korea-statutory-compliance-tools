"""South Korea E-Tax Invoice (전자세금계산서) VAT Penalty Estimator (MIT License)."""

def estimate_etax_penalty(supply_value_krw: float, violation: str) -> dict:
    rates = {
        "late_issuance_seller": 0.01,
        "late_issuance_buyer": 0.005,
        "non_issuance_seller": 0.02,
        "late_transmission_seller": 0.003,
        "non_transmission_seller": 0.005,
    }
    if violation not in rates:
        raise ValueError(f"Choose one of: {list(rates.keys())}")
    rate = rates[violation]
    return {
        "violation": violation,
        "rate_pct": rate * 100,
        "penalty_krw": round(supply_value_krw * rate),
    }

if __name__ == "__main__":
    print(estimate_etax_penalty(50_000_000, "late_issuance_seller"))
