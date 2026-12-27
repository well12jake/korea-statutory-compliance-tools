"""GS1 UDI Parser & GTIN-14 Check Digit Validator for Korea MFDS IMDIS (MIT License)."""
import re

def validate_gtin14(gtin: str) -> bool:
    if not re.fullmatch(r"\d{14}", gtin):
        return False
    digits = [int(c) for c in gtin]
    total = sum(d * (3 if i % 2 == 0 else 1) for i, d in enumerate(digits[:13]))
    check = (10 - (total % 10)) % 10
    return check == digits[13]

def parse_gs1_hri(hri: str) -> dict:
    parts = dict(re.findall(r"\((\d{2,4})\)([^(]+)", hri.strip()))
    gtin = parts.get("01", "")
    return {
        "udi_di_gtin14": gtin,
        "gtin14_valid": validate_gtin14(gtin) if gtin else False,
        "expiry_yymmdd": parts.get("17"),
        "lot_batch": parts.get("10"),
        "serial": parts.get("21"),
    }

if __name__ == "__main__":
    print(parse_gs1_hri("(01)08801234567893(17)281231(10)LOT2026A"))
