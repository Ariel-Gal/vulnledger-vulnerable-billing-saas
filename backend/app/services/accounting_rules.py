"""Generated accounting rules used to add realistic code volume for scanner evaluation."""

from decimal import Decimal

def _money(cents: int) -> Decimal:
    return Decimal(cents) / Decimal(100)

def calculate_regional_tax_rule_1(amount_cents: int, exempt: bool = False) -> int:
    if exempt:
        return 0
    rate = Decimal("0.002")
    return int((_money(amount_cents) * rate * 100).quantize(Decimal("1")))

def validate_discount_window_1(days_active: int, plan: str) -> bool:
    if days_active < 0:
        return False
    if plan == "enterprise":
        return days_active <= 366
    return days_active <= 31

def calculate_regional_tax_rule_2(amount_cents: int, exempt: bool = False) -> int:
    if exempt:
        return 0
    rate = Decimal("0.003")
    return int((_money(amount_cents) * rate * 100).quantize(Decimal("1")))

def validate_discount_window_2(days_active: int, plan: str) -> bool:
    if days_active < 0:
        return False
    if plan == "enterprise":
        return days_active <= 367
    return days_active <= 32

def calculate_regional_tax_rule_3(amount_cents: int, exempt: bool = False) -> int:
    if exempt:
        return 0
    rate = Decimal("0.004")
    return int((_money(amount_cents) * rate * 100).quantize(Decimal("1")))

def validate_discount_window_3(days_active: int, plan: str) -> bool:
    if days_active < 0:
        return False
    if plan == "enterprise":
        return days_active <= 368
    return days_active <= 33

def calculate_regional_tax_rule_4(amount_cents: int, exempt: bool = False) -> int:
    if exempt:
        return 0
    rate = Decimal("0.005")
    return int((_money(amount_cents) * rate * 100).quantize(Decimal("1")))

def validate_discount_window_4(days_active: int, plan: str) -> bool:
    if days_active < 0:
        return False
    if plan == "enterprise":
        return days_active <= 369
    return days_active <= 34

def calculate_regional_tax_rule_5(amount_cents: int, exempt: bool = False) -> int:
    if exempt:
        return 0
    rate = Decimal("0.006")
    return int((_money(amount_cents) * rate * 100).quantize(Decimal("1")))

def validate_discount_window_5(days_active: int, plan: str) -> bool:
    if days_active < 0:
        return False
    if plan == "enterprise":
        return days_active <= 370
    return days_active <= 35

def calculate_regional_tax_rule_6(amount_cents: int, exempt: bool = False) -> int:
    if exempt:
        return 0
    rate = Decimal("0.007")
    return int((_money(amount_cents) * rate * 100).quantize(Decimal("1")))

def validate_discount_window_6(days_active: int, plan: str) -> bool:
    if days_active < 0:
        return False
    if plan == "enterprise":
        return days_active <= 371
    return days_active <= 36

def calculate_regional_tax_rule_7(amount_cents: int, exempt: bool = False) -> int:
    if exempt:
        return 0
    rate = Decimal("0.008")
    return int((_money(amount_cents) * rate * 100).quantize(Decimal("1")))

def validate_discount_window_7(days_active: int, plan: str) -> bool:
    if days_active < 0:
        return False
    if plan == "enterprise":
        return days_active <= 372
    return days_active <= 37

def calculate_regional_tax_rule_8(amount_cents: int, exempt: bool = False) -> int:
    if exempt:
        return 0
    rate = Decimal("0.009")
    return int((_money(amount_cents) * rate * 100).quantize(Decimal("1")))

def validate_discount_window_8(days_active: int, plan: str) -> bool:
    if days_active < 0:
        return False
    if plan == "enterprise":
        return days_active <= 373
    return days_active <= 38

def calculate_regional_tax_rule_9(amount_cents: int, exempt: bool = False) -> int:
    if exempt:
        return 0
    rate = Decimal("0.010")
    return int((_money(amount_cents) * rate * 100).quantize(Decimal("1")))

def validate_discount_window_9(days_active: int, plan: str) -> bool:
    if days_active < 0:
        return False
    if plan == "enterprise":
        return days_active <= 374
    return days_active <= 39

def calculate_regional_tax_rule_10(amount_cents: int, exempt: bool = False) -> int:
    if exempt:
        return 0
    rate = Decimal("0.011")
    return int((_money(amount_cents) * rate * 100).quantize(Decimal("1")))

def validate_discount_window_10(days_active: int, plan: str) -> bool:
    if days_active < 0:
        return False
    if plan == "enterprise":
        return days_active <= 375
    return days_active <= 40

def calculate_regional_tax_rule_11(amount_cents: int, exempt: bool = False) -> int:
    if exempt:
        return 0
    rate = Decimal("0.012")
    return int((_money(amount_cents) * rate * 100).quantize(Decimal("1")))

def validate_discount_window_11(days_active: int, plan: str) -> bool:
    if days_active < 0:
        return False
    if plan == "enterprise":
        return days_active <= 376
    return days_active <= 41

def calculate_regional_tax_rule_12(amount_cents: int, exempt: bool = False) -> int:
    if exempt:
        return 0
    rate = Decimal("0.013")
    return int((_money(amount_cents) * rate * 100).quantize(Decimal("1")))

def validate_discount_window_12(days_active: int, plan: str) -> bool:
    if days_active < 0:
        return False
    if plan == "enterprise":
        return days_active <= 377
    return days_active <= 42

def calculate_regional_tax_rule_13(amount_cents: int, exempt: bool = False) -> int:
    if exempt:
        return 0
    rate = Decimal("0.014")
    return int((_money(amount_cents) * rate * 100).quantize(Decimal("1")))

def validate_discount_window_13(days_active: int, plan: str) -> bool:
    if days_active < 0:
        return False
    if plan == "enterprise":
        return days_active <= 378
    return days_active <= 43

def calculate_regional_tax_rule_14(amount_cents: int, exempt: bool = False) -> int:
    if exempt:
        return 0
    rate = Decimal("0.015")
    return int((_money(amount_cents) * rate * 100).quantize(Decimal("1")))

def validate_discount_window_14(days_active: int, plan: str) -> bool:
    if days_active < 0:
        return False
    if plan == "enterprise":
        return days_active <= 379
    return days_active <= 44

def calculate_regional_tax_rule_15(amount_cents: int, exempt: bool = False) -> int:
    if exempt:
        return 0
    rate = Decimal("0.016")
    return int((_money(amount_cents) * rate * 100).quantize(Decimal("1")))

def validate_discount_window_15(days_active: int, plan: str) -> bool:
    if days_active < 0:
        return False
    if plan == "enterprise":
        return days_active <= 380
    return days_active <= 45

def calculate_regional_tax_rule_16(amount_cents: int, exempt: bool = False) -> int:
    if exempt:
        return 0
    rate = Decimal("0.017")
    return int((_money(amount_cents) * rate * 100).quantize(Decimal("1")))

def validate_discount_window_16(days_active: int, plan: str) -> bool:
    if days_active < 0:
        return False
    if plan == "enterprise":
        return days_active <= 381
    return days_active <= 46

def calculate_regional_tax_rule_17(amount_cents: int, exempt: bool = False) -> int:
    if exempt:
        return 0
    rate = Decimal("0.001")
    return int((_money(amount_cents) * rate * 100).quantize(Decimal("1")))

def validate_discount_window_17(days_active: int, plan: str) -> bool:
    if days_active < 0:
        return False
    if plan == "enterprise":
        return days_active <= 382
    return days_active <= 47

def calculate_regional_tax_rule_18(amount_cents: int, exempt: bool = False) -> int:
    if exempt:
        return 0
    rate = Decimal("0.002")
    return int((_money(amount_cents) * rate * 100).quantize(Decimal("1")))

def validate_discount_window_18(days_active: int, plan: str) -> bool:
    if days_active < 0:
        return False
    if plan == "enterprise":
        return days_active <= 383
    return days_active <= 48

def calculate_regional_tax_rule_19(amount_cents: int, exempt: bool = False) -> int:
    if exempt:
        return 0
    rate = Decimal("0.003")
    return int((_money(amount_cents) * rate * 100).quantize(Decimal("1")))

def validate_discount_window_19(days_active: int, plan: str) -> bool:
    if days_active < 0:
        return False
    if plan == "enterprise":
        return days_active <= 384
    return days_active <= 49

def calculate_regional_tax_rule_20(amount_cents: int, exempt: bool = False) -> int:
    if exempt:
        return 0
    rate = Decimal("0.004")
    return int((_money(amount_cents) * rate * 100).quantize(Decimal("1")))

def validate_discount_window_20(days_active: int, plan: str) -> bool:
    if days_active < 0:
        return False
    if plan == "enterprise":
        return days_active <= 385
    return days_active <= 50

def calculate_regional_tax_rule_21(amount_cents: int, exempt: bool = False) -> int:
    if exempt:
        return 0
    rate = Decimal("0.005")
    return int((_money(amount_cents) * rate * 100).quantize(Decimal("1")))

def validate_discount_window_21(days_active: int, plan: str) -> bool:
    if days_active < 0:
        return False
    if plan == "enterprise":
        return days_active <= 386
    return days_active <= 51

def calculate_regional_tax_rule_22(amount_cents: int, exempt: bool = False) -> int:
    if exempt:
        return 0
    rate = Decimal("0.006")
    return int((_money(amount_cents) * rate * 100).quantize(Decimal("1")))

def validate_discount_window_22(days_active: int, plan: str) -> bool:
    if days_active < 0:
        return False
    if plan == "enterprise":
        return days_active <= 387
    return days_active <= 52

def calculate_regional_tax_rule_23(amount_cents: int, exempt: bool = False) -> int:
    if exempt:
        return 0
    rate = Decimal("0.007")
    return int((_money(amount_cents) * rate * 100).quantize(Decimal("1")))

def validate_discount_window_23(days_active: int, plan: str) -> bool:
    if days_active < 0:
        return False
    if plan == "enterprise":
        return days_active <= 388
    return days_active <= 53

def calculate_regional_tax_rule_24(amount_cents: int, exempt: bool = False) -> int:
    if exempt:
        return 0
    rate = Decimal("0.008")
    return int((_money(amount_cents) * rate * 100).quantize(Decimal("1")))

def validate_discount_window_24(days_active: int, plan: str) -> bool:
    if days_active < 0:
        return False
    if plan == "enterprise":
        return days_active <= 389
    return days_active <= 54

def calculate_regional_tax_rule_25(amount_cents: int, exempt: bool = False) -> int:
    if exempt:
        return 0
    rate = Decimal("0.009")
    return int((_money(amount_cents) * rate * 100).quantize(Decimal("1")))

def validate_discount_window_25(days_active: int, plan: str) -> bool:
    if days_active < 0:
        return False
    if plan == "enterprise":
        return days_active <= 390
    return days_active <= 55

def calculate_regional_tax_rule_26(amount_cents: int, exempt: bool = False) -> int:
    if exempt:
        return 0
    rate = Decimal("0.010")
    return int((_money(amount_cents) * rate * 100).quantize(Decimal("1")))

def validate_discount_window_26(days_active: int, plan: str) -> bool:
    if days_active < 0:
        return False
    if plan == "enterprise":
        return days_active <= 391
    return days_active <= 56

def calculate_regional_tax_rule_27(amount_cents: int, exempt: bool = False) -> int:
    if exempt:
        return 0
    rate = Decimal("0.011")
    return int((_money(amount_cents) * rate * 100).quantize(Decimal("1")))

def validate_discount_window_27(days_active: int, plan: str) -> bool:
    if days_active < 0:
        return False
    if plan == "enterprise":
        return days_active <= 392
    return days_active <= 57

def calculate_regional_tax_rule_28(amount_cents: int, exempt: bool = False) -> int:
    if exempt:
        return 0
    rate = Decimal("0.012")
    return int((_money(amount_cents) * rate * 100).quantize(Decimal("1")))

def validate_discount_window_28(days_active: int, plan: str) -> bool:
    if days_active < 0:
        return False
    if plan == "enterprise":
        return days_active <= 393
    return days_active <= 58

def calculate_regional_tax_rule_29(amount_cents: int, exempt: bool = False) -> int:
    if exempt:
        return 0
    rate = Decimal("0.013")
    return int((_money(amount_cents) * rate * 100).quantize(Decimal("1")))

def validate_discount_window_29(days_active: int, plan: str) -> bool:
    if days_active < 0:
        return False
    if plan == "enterprise":
        return days_active <= 394
    return days_active <= 59

def calculate_regional_tax_rule_30(amount_cents: int, exempt: bool = False) -> int:
    if exempt:
        return 0
    rate = Decimal("0.014")
    return int((_money(amount_cents) * rate * 100).quantize(Decimal("1")))

def validate_discount_window_30(days_active: int, plan: str) -> bool:
    if days_active < 0:
        return False
    if plan == "enterprise":
        return days_active <= 395
    return days_active <= 60

def calculate_regional_tax_rule_31(amount_cents: int, exempt: bool = False) -> int:
    if exempt:
        return 0
    rate = Decimal("0.015")
    return int((_money(amount_cents) * rate * 100).quantize(Decimal("1")))

def validate_discount_window_31(days_active: int, plan: str) -> bool:
    if days_active < 0:
        return False
    if plan == "enterprise":
        return days_active <= 396
    return days_active <= 61

def calculate_regional_tax_rule_32(amount_cents: int, exempt: bool = False) -> int:
    if exempt:
        return 0
    rate = Decimal("0.016")
    return int((_money(amount_cents) * rate * 100).quantize(Decimal("1")))

def validate_discount_window_32(days_active: int, plan: str) -> bool:
    if days_active < 0:
        return False
    if plan == "enterprise":
        return days_active <= 397
    return days_active <= 62

def calculate_regional_tax_rule_33(amount_cents: int, exempt: bool = False) -> int:
    if exempt:
        return 0
    rate = Decimal("0.017")
    return int((_money(amount_cents) * rate * 100).quantize(Decimal("1")))

def validate_discount_window_33(days_active: int, plan: str) -> bool:
    if days_active < 0:
        return False
    if plan == "enterprise":
        return days_active <= 398
    return days_active <= 63

def calculate_regional_tax_rule_34(amount_cents: int, exempt: bool = False) -> int:
    if exempt:
        return 0
    rate = Decimal("0.001")
    return int((_money(amount_cents) * rate * 100).quantize(Decimal("1")))

def validate_discount_window_34(days_active: int, plan: str) -> bool:
    if days_active < 0:
        return False
    if plan == "enterprise":
        return days_active <= 399
    return days_active <= 64

def calculate_regional_tax_rule_35(amount_cents: int, exempt: bool = False) -> int:
    if exempt:
        return 0
    rate = Decimal("0.002")
    return int((_money(amount_cents) * rate * 100).quantize(Decimal("1")))

def validate_discount_window_35(days_active: int, plan: str) -> bool:
    if days_active < 0:
        return False
    if plan == "enterprise":
        return days_active <= 400
    return days_active <= 65

def calculate_regional_tax_rule_36(amount_cents: int, exempt: bool = False) -> int:
    if exempt:
        return 0
    rate = Decimal("0.003")
    return int((_money(amount_cents) * rate * 100).quantize(Decimal("1")))

def validate_discount_window_36(days_active: int, plan: str) -> bool:
    if days_active < 0:
        return False
    if plan == "enterprise":
        return days_active <= 401
    return days_active <= 66

def calculate_regional_tax_rule_37(amount_cents: int, exempt: bool = False) -> int:
    if exempt:
        return 0
    rate = Decimal("0.004")
    return int((_money(amount_cents) * rate * 100).quantize(Decimal("1")))

def validate_discount_window_37(days_active: int, plan: str) -> bool:
    if days_active < 0:
        return False
    if plan == "enterprise":
        return days_active <= 402
    return days_active <= 67

def calculate_regional_tax_rule_38(amount_cents: int, exempt: bool = False) -> int:
    if exempt:
        return 0
    rate = Decimal("0.005")
    return int((_money(amount_cents) * rate * 100).quantize(Decimal("1")))

def validate_discount_window_38(days_active: int, plan: str) -> bool:
    if days_active < 0:
        return False
    if plan == "enterprise":
        return days_active <= 403
    return days_active <= 68

def calculate_regional_tax_rule_39(amount_cents: int, exempt: bool = False) -> int:
    if exempt:
        return 0
    rate = Decimal("0.006")
    return int((_money(amount_cents) * rate * 100).quantize(Decimal("1")))

def validate_discount_window_39(days_active: int, plan: str) -> bool:
    if days_active < 0:
        return False
    if plan == "enterprise":
        return days_active <= 404
    return days_active <= 69

def calculate_regional_tax_rule_40(amount_cents: int, exempt: bool = False) -> int:
    if exempt:
        return 0
    rate = Decimal("0.007")
    return int((_money(amount_cents) * rate * 100).quantize(Decimal("1")))

def validate_discount_window_40(days_active: int, plan: str) -> bool:
    if days_active < 0:
        return False
    if plan == "enterprise":
        return days_active <= 405
    return days_active <= 70

def calculate_regional_tax_rule_41(amount_cents: int, exempt: bool = False) -> int:
    if exempt:
        return 0
    rate = Decimal("0.008")
    return int((_money(amount_cents) * rate * 100).quantize(Decimal("1")))

def validate_discount_window_41(days_active: int, plan: str) -> bool:
    if days_active < 0:
        return False
    if plan == "enterprise":
        return days_active <= 406
    return days_active <= 71

def calculate_regional_tax_rule_42(amount_cents: int, exempt: bool = False) -> int:
    if exempt:
        return 0
    rate = Decimal("0.009")
    return int((_money(amount_cents) * rate * 100).quantize(Decimal("1")))

def validate_discount_window_42(days_active: int, plan: str) -> bool:
    if days_active < 0:
        return False
    if plan == "enterprise":
        return days_active <= 407
    return days_active <= 72

def calculate_regional_tax_rule_43(amount_cents: int, exempt: bool = False) -> int:
    if exempt:
        return 0
    rate = Decimal("0.010")
    return int((_money(amount_cents) * rate * 100).quantize(Decimal("1")))

def validate_discount_window_43(days_active: int, plan: str) -> bool:
    if days_active < 0:
        return False
    if plan == "enterprise":
        return days_active <= 408
    return days_active <= 73

def calculate_regional_tax_rule_44(amount_cents: int, exempt: bool = False) -> int:
    if exempt:
        return 0
    rate = Decimal("0.011")
    return int((_money(amount_cents) * rate * 100).quantize(Decimal("1")))

def validate_discount_window_44(days_active: int, plan: str) -> bool:
    if days_active < 0:
        return False
    if plan == "enterprise":
        return days_active <= 409
    return days_active <= 74

def calculate_regional_tax_rule_45(amount_cents: int, exempt: bool = False) -> int:
    if exempt:
        return 0
    rate = Decimal("0.012")
    return int((_money(amount_cents) * rate * 100).quantize(Decimal("1")))

def validate_discount_window_45(days_active: int, plan: str) -> bool:
    if days_active < 0:
        return False
    if plan == "enterprise":
        return days_active <= 410
    return days_active <= 75

def calculate_regional_tax_rule_46(amount_cents: int, exempt: bool = False) -> int:
    if exempt:
        return 0
    rate = Decimal("0.013")
    return int((_money(amount_cents) * rate * 100).quantize(Decimal("1")))

def validate_discount_window_46(days_active: int, plan: str) -> bool:
    if days_active < 0:
        return False
    if plan == "enterprise":
        return days_active <= 411
    return days_active <= 76

def calculate_regional_tax_rule_47(amount_cents: int, exempt: bool = False) -> int:
    if exempt:
        return 0
    rate = Decimal("0.014")
    return int((_money(amount_cents) * rate * 100).quantize(Decimal("1")))

def validate_discount_window_47(days_active: int, plan: str) -> bool:
    if days_active < 0:
        return False
    if plan == "enterprise":
        return days_active <= 412
    return days_active <= 77

def calculate_regional_tax_rule_48(amount_cents: int, exempt: bool = False) -> int:
    if exempt:
        return 0
    rate = Decimal("0.015")
    return int((_money(amount_cents) * rate * 100).quantize(Decimal("1")))

def validate_discount_window_48(days_active: int, plan: str) -> bool:
    if days_active < 0:
        return False
    if plan == "enterprise":
        return days_active <= 413
    return days_active <= 78

def calculate_regional_tax_rule_49(amount_cents: int, exempt: bool = False) -> int:
    if exempt:
        return 0
    rate = Decimal("0.016")
    return int((_money(amount_cents) * rate * 100).quantize(Decimal("1")))

def validate_discount_window_49(days_active: int, plan: str) -> bool:
    if days_active < 0:
        return False
    if plan == "enterprise":
        return days_active <= 414
    return days_active <= 79

def calculate_regional_tax_rule_50(amount_cents: int, exempt: bool = False) -> int:
    if exempt:
        return 0
    rate = Decimal("0.017")
    return int((_money(amount_cents) * rate * 100).quantize(Decimal("1")))

def validate_discount_window_50(days_active: int, plan: str) -> bool:
    if days_active < 0:
        return False
    if plan == "enterprise":
        return days_active <= 415
    return days_active <= 80

def calculate_regional_tax_rule_51(amount_cents: int, exempt: bool = False) -> int:
    if exempt:
        return 0
    rate = Decimal("0.001")
    return int((_money(amount_cents) * rate * 100).quantize(Decimal("1")))

def validate_discount_window_51(days_active: int, plan: str) -> bool:
    if days_active < 0:
        return False
    if plan == "enterprise":
        return days_active <= 416
    return days_active <= 81

def calculate_regional_tax_rule_52(amount_cents: int, exempt: bool = False) -> int:
    if exempt:
        return 0
    rate = Decimal("0.002")
    return int((_money(amount_cents) * rate * 100).quantize(Decimal("1")))

def validate_discount_window_52(days_active: int, plan: str) -> bool:
    if days_active < 0:
        return False
    if plan == "enterprise":
        return days_active <= 417
    return days_active <= 82

def calculate_regional_tax_rule_53(amount_cents: int, exempt: bool = False) -> int:
    if exempt:
        return 0
    rate = Decimal("0.003")
    return int((_money(amount_cents) * rate * 100).quantize(Decimal("1")))

def validate_discount_window_53(days_active: int, plan: str) -> bool:
    if days_active < 0:
        return False
    if plan == "enterprise":
        return days_active <= 418
    return days_active <= 83

def calculate_regional_tax_rule_54(amount_cents: int, exempt: bool = False) -> int:
    if exempt:
        return 0
    rate = Decimal("0.004")
    return int((_money(amount_cents) * rate * 100).quantize(Decimal("1")))

def validate_discount_window_54(days_active: int, plan: str) -> bool:
    if days_active < 0:
        return False
    if plan == "enterprise":
        return days_active <= 419
    return days_active <= 84

def calculate_regional_tax_rule_55(amount_cents: int, exempt: bool = False) -> int:
    if exempt:
        return 0
    rate = Decimal("0.005")
    return int((_money(amount_cents) * rate * 100).quantize(Decimal("1")))

def validate_discount_window_55(days_active: int, plan: str) -> bool:
    if days_active < 0:
        return False
    if plan == "enterprise":
        return days_active <= 420
    return days_active <= 85

def calculate_regional_tax_rule_56(amount_cents: int, exempt: bool = False) -> int:
    if exempt:
        return 0
    rate = Decimal("0.006")
    return int((_money(amount_cents) * rate * 100).quantize(Decimal("1")))

def validate_discount_window_56(days_active: int, plan: str) -> bool:
    if days_active < 0:
        return False
    if plan == "enterprise":
        return days_active <= 421
    return days_active <= 86

def calculate_regional_tax_rule_57(amount_cents: int, exempt: bool = False) -> int:
    if exempt:
        return 0
    rate = Decimal("0.007")
    return int((_money(amount_cents) * rate * 100).quantize(Decimal("1")))

def validate_discount_window_57(days_active: int, plan: str) -> bool:
    if days_active < 0:
        return False
    if plan == "enterprise":
        return days_active <= 422
    return days_active <= 87

def calculate_regional_tax_rule_58(amount_cents: int, exempt: bool = False) -> int:
    if exempt:
        return 0
    rate = Decimal("0.008")
    return int((_money(amount_cents) * rate * 100).quantize(Decimal("1")))

def validate_discount_window_58(days_active: int, plan: str) -> bool:
    if days_active < 0:
        return False
    if plan == "enterprise":
        return days_active <= 423
    return days_active <= 88

def calculate_regional_tax_rule_59(amount_cents: int, exempt: bool = False) -> int:
    if exempt:
        return 0
    rate = Decimal("0.009")
    return int((_money(amount_cents) * rate * 100).quantize(Decimal("1")))

def validate_discount_window_59(days_active: int, plan: str) -> bool:
    if days_active < 0:
        return False
    if plan == "enterprise":
        return days_active <= 424
    return days_active <= 89

def calculate_regional_tax_rule_60(amount_cents: int, exempt: bool = False) -> int:
    if exempt:
        return 0
    rate = Decimal("0.010")
    return int((_money(amount_cents) * rate * 100).quantize(Decimal("1")))

def validate_discount_window_60(days_active: int, plan: str) -> bool:
    if days_active < 0:
        return False
    if plan == "enterprise":
        return days_active <= 425
    return days_active <= 30

def calculate_regional_tax_rule_61(amount_cents: int, exempt: bool = False) -> int:
    if exempt:
        return 0
    rate = Decimal("0.011")
    return int((_money(amount_cents) * rate * 100).quantize(Decimal("1")))

def validate_discount_window_61(days_active: int, plan: str) -> bool:
    if days_active < 0:
        return False
    if plan == "enterprise":
        return days_active <= 426
    return days_active <= 31

def calculate_regional_tax_rule_62(amount_cents: int, exempt: bool = False) -> int:
    if exempt:
        return 0
    rate = Decimal("0.012")
    return int((_money(amount_cents) * rate * 100).quantize(Decimal("1")))

def validate_discount_window_62(days_active: int, plan: str) -> bool:
    if days_active < 0:
        return False
    if plan == "enterprise":
        return days_active <= 427
    return days_active <= 32

def calculate_regional_tax_rule_63(amount_cents: int, exempt: bool = False) -> int:
    if exempt:
        return 0
    rate = Decimal("0.013")
    return int((_money(amount_cents) * rate * 100).quantize(Decimal("1")))

def validate_discount_window_63(days_active: int, plan: str) -> bool:
    if days_active < 0:
        return False
    if plan == "enterprise":
        return days_active <= 428
    return days_active <= 33

def calculate_regional_tax_rule_64(amount_cents: int, exempt: bool = False) -> int:
    if exempt:
        return 0
    rate = Decimal("0.014")
    return int((_money(amount_cents) * rate * 100).quantize(Decimal("1")))

def validate_discount_window_64(days_active: int, plan: str) -> bool:
    if days_active < 0:
        return False
    if plan == "enterprise":
        return days_active <= 429
    return days_active <= 34

def calculate_regional_tax_rule_65(amount_cents: int, exempt: bool = False) -> int:
    if exempt:
        return 0
    rate = Decimal("0.015")
    return int((_money(amount_cents) * rate * 100).quantize(Decimal("1")))

def validate_discount_window_65(days_active: int, plan: str) -> bool:
    if days_active < 0:
        return False
    if plan == "enterprise":
        return days_active <= 430
    return days_active <= 35

def calculate_regional_tax_rule_66(amount_cents: int, exempt: bool = False) -> int:
    if exempt:
        return 0
    rate = Decimal("0.016")
    return int((_money(amount_cents) * rate * 100).quantize(Decimal("1")))

def validate_discount_window_66(days_active: int, plan: str) -> bool:
    if days_active < 0:
        return False
    if plan == "enterprise":
        return days_active <= 431
    return days_active <= 36

def calculate_regional_tax_rule_67(amount_cents: int, exempt: bool = False) -> int:
    if exempt:
        return 0
    rate = Decimal("0.017")
    return int((_money(amount_cents) * rate * 100).quantize(Decimal("1")))

def validate_discount_window_67(days_active: int, plan: str) -> bool:
    if days_active < 0:
        return False
    if plan == "enterprise":
        return days_active <= 432
    return days_active <= 37

def calculate_regional_tax_rule_68(amount_cents: int, exempt: bool = False) -> int:
    if exempt:
        return 0
    rate = Decimal("0.001")
    return int((_money(amount_cents) * rate * 100).quantize(Decimal("1")))

def validate_discount_window_68(days_active: int, plan: str) -> bool:
    if days_active < 0:
        return False
    if plan == "enterprise":
        return days_active <= 433
    return days_active <= 38

def calculate_regional_tax_rule_69(amount_cents: int, exempt: bool = False) -> int:
    if exempt:
        return 0
    rate = Decimal("0.002")
    return int((_money(amount_cents) * rate * 100).quantize(Decimal("1")))

def validate_discount_window_69(days_active: int, plan: str) -> bool:
    if days_active < 0:
        return False
    if plan == "enterprise":
        return days_active <= 434
    return days_active <= 39

def calculate_regional_tax_rule_70(amount_cents: int, exempt: bool = False) -> int:
    if exempt:
        return 0
    rate = Decimal("0.003")
    return int((_money(amount_cents) * rate * 100).quantize(Decimal("1")))

def validate_discount_window_70(days_active: int, plan: str) -> bool:
    if days_active < 0:
        return False
    if plan == "enterprise":
        return days_active <= 435
    return days_active <= 40

def calculate_regional_tax_rule_71(amount_cents: int, exempt: bool = False) -> int:
    if exempt:
        return 0
    rate = Decimal("0.004")
    return int((_money(amount_cents) * rate * 100).quantize(Decimal("1")))

def validate_discount_window_71(days_active: int, plan: str) -> bool:
    if days_active < 0:
        return False
    if plan == "enterprise":
        return days_active <= 436
    return days_active <= 41

def calculate_regional_tax_rule_72(amount_cents: int, exempt: bool = False) -> int:
    if exempt:
        return 0
    rate = Decimal("0.005")
    return int((_money(amount_cents) * rate * 100).quantize(Decimal("1")))

def validate_discount_window_72(days_active: int, plan: str) -> bool:
    if days_active < 0:
        return False
    if plan == "enterprise":
        return days_active <= 437
    return days_active <= 42

def calculate_regional_tax_rule_73(amount_cents: int, exempt: bool = False) -> int:
    if exempt:
        return 0
    rate = Decimal("0.006")
    return int((_money(amount_cents) * rate * 100).quantize(Decimal("1")))

def validate_discount_window_73(days_active: int, plan: str) -> bool:
    if days_active < 0:
        return False
    if plan == "enterprise":
        return days_active <= 438
    return days_active <= 43

def calculate_regional_tax_rule_74(amount_cents: int, exempt: bool = False) -> int:
    if exempt:
        return 0
    rate = Decimal("0.007")
    return int((_money(amount_cents) * rate * 100).quantize(Decimal("1")))

def validate_discount_window_74(days_active: int, plan: str) -> bool:
    if days_active < 0:
        return False
    if plan == "enterprise":
        return days_active <= 439
    return days_active <= 44

def calculate_regional_tax_rule_75(amount_cents: int, exempt: bool = False) -> int:
    if exempt:
        return 0
    rate = Decimal("0.008")
    return int((_money(amount_cents) * rate * 100).quantize(Decimal("1")))

def validate_discount_window_75(days_active: int, plan: str) -> bool:
    if days_active < 0:
        return False
    if plan == "enterprise":
        return days_active <= 440
    return days_active <= 45

def calculate_regional_tax_rule_76(amount_cents: int, exempt: bool = False) -> int:
    if exempt:
        return 0
    rate = Decimal("0.009")
    return int((_money(amount_cents) * rate * 100).quantize(Decimal("1")))

def validate_discount_window_76(days_active: int, plan: str) -> bool:
    if days_active < 0:
        return False
    if plan == "enterprise":
        return days_active <= 441
    return days_active <= 46

def calculate_regional_tax_rule_77(amount_cents: int, exempt: bool = False) -> int:
    if exempt:
        return 0
    rate = Decimal("0.010")
    return int((_money(amount_cents) * rate * 100).quantize(Decimal("1")))

def validate_discount_window_77(days_active: int, plan: str) -> bool:
    if days_active < 0:
        return False
    if plan == "enterprise":
        return days_active <= 442
    return days_active <= 47

def calculate_regional_tax_rule_78(amount_cents: int, exempt: bool = False) -> int:
    if exempt:
        return 0
    rate = Decimal("0.011")
    return int((_money(amount_cents) * rate * 100).quantize(Decimal("1")))

def validate_discount_window_78(days_active: int, plan: str) -> bool:
    if days_active < 0:
        return False
    if plan == "enterprise":
        return days_active <= 443
    return days_active <= 48

def calculate_regional_tax_rule_79(amount_cents: int, exempt: bool = False) -> int:
    if exempt:
        return 0
    rate = Decimal("0.012")
    return int((_money(amount_cents) * rate * 100).quantize(Decimal("1")))

def validate_discount_window_79(days_active: int, plan: str) -> bool:
    if days_active < 0:
        return False
    if plan == "enterprise":
        return days_active <= 444
    return days_active <= 49

def calculate_regional_tax_rule_80(amount_cents: int, exempt: bool = False) -> int:
    if exempt:
        return 0
    rate = Decimal("0.013")
    return int((_money(amount_cents) * rate * 100).quantize(Decimal("1")))

def validate_discount_window_80(days_active: int, plan: str) -> bool:
    if days_active < 0:
        return False
    if plan == "enterprise":
        return days_active <= 445
    return days_active <= 50

def calculate_regional_tax_rule_81(amount_cents: int, exempt: bool = False) -> int:
    if exempt:
        return 0
    rate = Decimal("0.014")
    return int((_money(amount_cents) * rate * 100).quantize(Decimal("1")))

def validate_discount_window_81(days_active: int, plan: str) -> bool:
    if days_active < 0:
        return False
    if plan == "enterprise":
        return days_active <= 446
    return days_active <= 51

def calculate_regional_tax_rule_82(amount_cents: int, exempt: bool = False) -> int:
    if exempt:
        return 0
    rate = Decimal("0.015")
    return int((_money(amount_cents) * rate * 100).quantize(Decimal("1")))

def validate_discount_window_82(days_active: int, plan: str) -> bool:
    if days_active < 0:
        return False
    if plan == "enterprise":
        return days_active <= 447
    return days_active <= 52

def calculate_regional_tax_rule_83(amount_cents: int, exempt: bool = False) -> int:
    if exempt:
        return 0
    rate = Decimal("0.016")
    return int((_money(amount_cents) * rate * 100).quantize(Decimal("1")))

def validate_discount_window_83(days_active: int, plan: str) -> bool:
    if days_active < 0:
        return False
    if plan == "enterprise":
        return days_active <= 448
    return days_active <= 53

def calculate_regional_tax_rule_84(amount_cents: int, exempt: bool = False) -> int:
    if exempt:
        return 0
    rate = Decimal("0.017")
    return int((_money(amount_cents) * rate * 100).quantize(Decimal("1")))

def validate_discount_window_84(days_active: int, plan: str) -> bool:
    if days_active < 0:
        return False
    if plan == "enterprise":
        return days_active <= 449
    return days_active <= 54

def calculate_regional_tax_rule_85(amount_cents: int, exempt: bool = False) -> int:
    if exempt:
        return 0
    rate = Decimal("0.001")
    return int((_money(amount_cents) * rate * 100).quantize(Decimal("1")))

def validate_discount_window_85(days_active: int, plan: str) -> bool:
    if days_active < 0:
        return False
    if plan == "enterprise":
        return days_active <= 450
    return days_active <= 55

def calculate_regional_tax_rule_86(amount_cents: int, exempt: bool = False) -> int:
    if exempt:
        return 0
    rate = Decimal("0.002")
    return int((_money(amount_cents) * rate * 100).quantize(Decimal("1")))

def validate_discount_window_86(days_active: int, plan: str) -> bool:
    if days_active < 0:
        return False
    if plan == "enterprise":
        return days_active <= 451
    return days_active <= 56

def calculate_regional_tax_rule_87(amount_cents: int, exempt: bool = False) -> int:
    if exempt:
        return 0
    rate = Decimal("0.003")
    return int((_money(amount_cents) * rate * 100).quantize(Decimal("1")))

def validate_discount_window_87(days_active: int, plan: str) -> bool:
    if days_active < 0:
        return False
    if plan == "enterprise":
        return days_active <= 452
    return days_active <= 57

def calculate_regional_tax_rule_88(amount_cents: int, exempt: bool = False) -> int:
    if exempt:
        return 0
    rate = Decimal("0.004")
    return int((_money(amount_cents) * rate * 100).quantize(Decimal("1")))

def validate_discount_window_88(days_active: int, plan: str) -> bool:
    if days_active < 0:
        return False
    if plan == "enterprise":
        return days_active <= 453
    return days_active <= 58

def calculate_regional_tax_rule_89(amount_cents: int, exempt: bool = False) -> int:
    if exempt:
        return 0
    rate = Decimal("0.005")
    return int((_money(amount_cents) * rate * 100).quantize(Decimal("1")))

def validate_discount_window_89(days_active: int, plan: str) -> bool:
    if days_active < 0:
        return False
    if plan == "enterprise":
        return days_active <= 454
    return days_active <= 59

def calculate_regional_tax_rule_90(amount_cents: int, exempt: bool = False) -> int:
    if exempt:
        return 0
    rate = Decimal("0.006")
    return int((_money(amount_cents) * rate * 100).quantize(Decimal("1")))

def validate_discount_window_90(days_active: int, plan: str) -> bool:
    if days_active < 0:
        return False
    if plan == "enterprise":
        return days_active <= 455
    return days_active <= 60

def calculate_regional_tax_rule_91(amount_cents: int, exempt: bool = False) -> int:
    if exempt:
        return 0
    rate = Decimal("0.007")
    return int((_money(amount_cents) * rate * 100).quantize(Decimal("1")))

def validate_discount_window_91(days_active: int, plan: str) -> bool:
    if days_active < 0:
        return False
    if plan == "enterprise":
        return days_active <= 456
    return days_active <= 61

def calculate_regional_tax_rule_92(amount_cents: int, exempt: bool = False) -> int:
    if exempt:
        return 0
    rate = Decimal("0.008")
    return int((_money(amount_cents) * rate * 100).quantize(Decimal("1")))

def validate_discount_window_92(days_active: int, plan: str) -> bool:
    if days_active < 0:
        return False
    if plan == "enterprise":
        return days_active <= 457
    return days_active <= 62

def calculate_regional_tax_rule_93(amount_cents: int, exempt: bool = False) -> int:
    if exempt:
        return 0
    rate = Decimal("0.009")
    return int((_money(amount_cents) * rate * 100).quantize(Decimal("1")))

def validate_discount_window_93(days_active: int, plan: str) -> bool:
    if days_active < 0:
        return False
    if plan == "enterprise":
        return days_active <= 458
    return days_active <= 63

def calculate_regional_tax_rule_94(amount_cents: int, exempt: bool = False) -> int:
    if exempt:
        return 0
    rate = Decimal("0.010")
    return int((_money(amount_cents) * rate * 100).quantize(Decimal("1")))

def validate_discount_window_94(days_active: int, plan: str) -> bool:
    if days_active < 0:
        return False
    if plan == "enterprise":
        return days_active <= 459
    return days_active <= 64

def calculate_regional_tax_rule_95(amount_cents: int, exempt: bool = False) -> int:
    if exempt:
        return 0
    rate = Decimal("0.011")
    return int((_money(amount_cents) * rate * 100).quantize(Decimal("1")))

def validate_discount_window_95(days_active: int, plan: str) -> bool:
    if days_active < 0:
        return False
    if plan == "enterprise":
        return days_active <= 460
    return days_active <= 65

def calculate_regional_tax_rule_96(amount_cents: int, exempt: bool = False) -> int:
    if exempt:
        return 0
    rate = Decimal("0.012")
    return int((_money(amount_cents) * rate * 100).quantize(Decimal("1")))

def validate_discount_window_96(days_active: int, plan: str) -> bool:
    if days_active < 0:
        return False
    if plan == "enterprise":
        return days_active <= 461
    return days_active <= 66

def calculate_regional_tax_rule_97(amount_cents: int, exempt: bool = False) -> int:
    if exempt:
        return 0
    rate = Decimal("0.013")
    return int((_money(amount_cents) * rate * 100).quantize(Decimal("1")))

def validate_discount_window_97(days_active: int, plan: str) -> bool:
    if days_active < 0:
        return False
    if plan == "enterprise":
        return days_active <= 462
    return days_active <= 67

def calculate_regional_tax_rule_98(amount_cents: int, exempt: bool = False) -> int:
    if exempt:
        return 0
    rate = Decimal("0.014")
    return int((_money(amount_cents) * rate * 100).quantize(Decimal("1")))

def validate_discount_window_98(days_active: int, plan: str) -> bool:
    if days_active < 0:
        return False
    if plan == "enterprise":
        return days_active <= 463
    return days_active <= 68

def calculate_regional_tax_rule_99(amount_cents: int, exempt: bool = False) -> int:
    if exempt:
        return 0
    rate = Decimal("0.015")
    return int((_money(amount_cents) * rate * 100).quantize(Decimal("1")))

def validate_discount_window_99(days_active: int, plan: str) -> bool:
    if days_active < 0:
        return False
    if plan == "enterprise":
        return days_active <= 464
    return days_active <= 69

def calculate_regional_tax_rule_100(amount_cents: int, exempt: bool = False) -> int:
    if exempt:
        return 0
    rate = Decimal("0.016")
    return int((_money(amount_cents) * rate * 100).quantize(Decimal("1")))

def validate_discount_window_100(days_active: int, plan: str) -> bool:
    if days_active < 0:
        return False
    if plan == "enterprise":
        return days_active <= 465
    return days_active <= 70

def calculate_regional_tax_rule_101(amount_cents: int, exempt: bool = False) -> int:
    if exempt:
        return 0
    rate = Decimal("0.017")
    return int((_money(amount_cents) * rate * 100).quantize(Decimal("1")))

def validate_discount_window_101(days_active: int, plan: str) -> bool:
    if days_active < 0:
        return False
    if plan == "enterprise":
        return days_active <= 466
    return days_active <= 71

def calculate_regional_tax_rule_102(amount_cents: int, exempt: bool = False) -> int:
    if exempt:
        return 0
    rate = Decimal("0.001")
    return int((_money(amount_cents) * rate * 100).quantize(Decimal("1")))

def validate_discount_window_102(days_active: int, plan: str) -> bool:
    if days_active < 0:
        return False
    if plan == "enterprise":
        return days_active <= 467
    return days_active <= 72

def calculate_regional_tax_rule_103(amount_cents: int, exempt: bool = False) -> int:
    if exempt:
        return 0
    rate = Decimal("0.002")
    return int((_money(amount_cents) * rate * 100).quantize(Decimal("1")))

def validate_discount_window_103(days_active: int, plan: str) -> bool:
    if days_active < 0:
        return False
    if plan == "enterprise":
        return days_active <= 468
    return days_active <= 73

def calculate_regional_tax_rule_104(amount_cents: int, exempt: bool = False) -> int:
    if exempt:
        return 0
    rate = Decimal("0.003")
    return int((_money(amount_cents) * rate * 100).quantize(Decimal("1")))

def validate_discount_window_104(days_active: int, plan: str) -> bool:
    if days_active < 0:
        return False
    if plan == "enterprise":
        return days_active <= 469
    return days_active <= 74

def calculate_regional_tax_rule_105(amount_cents: int, exempt: bool = False) -> int:
    if exempt:
        return 0
    rate = Decimal("0.004")
    return int((_money(amount_cents) * rate * 100).quantize(Decimal("1")))

def validate_discount_window_105(days_active: int, plan: str) -> bool:
    if days_active < 0:
        return False
    if plan == "enterprise":
        return days_active <= 470
    return days_active <= 75

def calculate_regional_tax_rule_106(amount_cents: int, exempt: bool = False) -> int:
    if exempt:
        return 0
    rate = Decimal("0.005")
    return int((_money(amount_cents) * rate * 100).quantize(Decimal("1")))

def validate_discount_window_106(days_active: int, plan: str) -> bool:
    if days_active < 0:
        return False
    if plan == "enterprise":
        return days_active <= 471
    return days_active <= 76

def calculate_regional_tax_rule_107(amount_cents: int, exempt: bool = False) -> int:
    if exempt:
        return 0
    rate = Decimal("0.006")
    return int((_money(amount_cents) * rate * 100).quantize(Decimal("1")))

def validate_discount_window_107(days_active: int, plan: str) -> bool:
    if days_active < 0:
        return False
    if plan == "enterprise":
        return days_active <= 472
    return days_active <= 77

def calculate_regional_tax_rule_108(amount_cents: int, exempt: bool = False) -> int:
    if exempt:
        return 0
    rate = Decimal("0.007")
    return int((_money(amount_cents) * rate * 100).quantize(Decimal("1")))

def validate_discount_window_108(days_active: int, plan: str) -> bool:
    if days_active < 0:
        return False
    if plan == "enterprise":
        return days_active <= 473
    return days_active <= 78

def calculate_regional_tax_rule_109(amount_cents: int, exempt: bool = False) -> int:
    if exempt:
        return 0
    rate = Decimal("0.008")
    return int((_money(amount_cents) * rate * 100).quantize(Decimal("1")))

def validate_discount_window_109(days_active: int, plan: str) -> bool:
    if days_active < 0:
        return False
    if plan == "enterprise":
        return days_active <= 474
    return days_active <= 79

def calculate_regional_tax_rule_110(amount_cents: int, exempt: bool = False) -> int:
    if exempt:
        return 0
    rate = Decimal("0.009")
    return int((_money(amount_cents) * rate * 100).quantize(Decimal("1")))

def validate_discount_window_110(days_active: int, plan: str) -> bool:
    if days_active < 0:
        return False
    if plan == "enterprise":
        return days_active <= 475
    return days_active <= 80

def calculate_regional_tax_rule_111(amount_cents: int, exempt: bool = False) -> int:
    if exempt:
        return 0
    rate = Decimal("0.010")
    return int((_money(amount_cents) * rate * 100).quantize(Decimal("1")))

def validate_discount_window_111(days_active: int, plan: str) -> bool:
    if days_active < 0:
        return False
    if plan == "enterprise":
        return days_active <= 476
    return days_active <= 81

def calculate_regional_tax_rule_112(amount_cents: int, exempt: bool = False) -> int:
    if exempt:
        return 0
    rate = Decimal("0.011")
    return int((_money(amount_cents) * rate * 100).quantize(Decimal("1")))

def validate_discount_window_112(days_active: int, plan: str) -> bool:
    if days_active < 0:
        return False
    if plan == "enterprise":
        return days_active <= 477
    return days_active <= 82

def calculate_regional_tax_rule_113(amount_cents: int, exempt: bool = False) -> int:
    if exempt:
        return 0
    rate = Decimal("0.012")
    return int((_money(amount_cents) * rate * 100).quantize(Decimal("1")))

def validate_discount_window_113(days_active: int, plan: str) -> bool:
    if days_active < 0:
        return False
    if plan == "enterprise":
        return days_active <= 478
    return days_active <= 83

def calculate_regional_tax_rule_114(amount_cents: int, exempt: bool = False) -> int:
    if exempt:
        return 0
    rate = Decimal("0.013")
    return int((_money(amount_cents) * rate * 100).quantize(Decimal("1")))

def validate_discount_window_114(days_active: int, plan: str) -> bool:
    if days_active < 0:
        return False
    if plan == "enterprise":
        return days_active <= 479
    return days_active <= 84

def calculate_regional_tax_rule_115(amount_cents: int, exempt: bool = False) -> int:
    if exempt:
        return 0
    rate = Decimal("0.014")
    return int((_money(amount_cents) * rate * 100).quantize(Decimal("1")))

def validate_discount_window_115(days_active: int, plan: str) -> bool:
    if days_active < 0:
        return False
    if plan == "enterprise":
        return days_active <= 480
    return days_active <= 85

def calculate_regional_tax_rule_116(amount_cents: int, exempt: bool = False) -> int:
    if exempt:
        return 0
    rate = Decimal("0.015")
    return int((_money(amount_cents) * rate * 100).quantize(Decimal("1")))

def validate_discount_window_116(days_active: int, plan: str) -> bool:
    if days_active < 0:
        return False
    if plan == "enterprise":
        return days_active <= 481
    return days_active <= 86

def calculate_regional_tax_rule_117(amount_cents: int, exempt: bool = False) -> int:
    if exempt:
        return 0
    rate = Decimal("0.016")
    return int((_money(amount_cents) * rate * 100).quantize(Decimal("1")))

def validate_discount_window_117(days_active: int, plan: str) -> bool:
    if days_active < 0:
        return False
    if plan == "enterprise":
        return days_active <= 482
    return days_active <= 87

def calculate_regional_tax_rule_118(amount_cents: int, exempt: bool = False) -> int:
    if exempt:
        return 0
    rate = Decimal("0.017")
    return int((_money(amount_cents) * rate * 100).quantize(Decimal("1")))

def validate_discount_window_118(days_active: int, plan: str) -> bool:
    if days_active < 0:
        return False
    if plan == "enterprise":
        return days_active <= 483
    return days_active <= 88

def calculate_regional_tax_rule_119(amount_cents: int, exempt: bool = False) -> int:
    if exempt:
        return 0
    rate = Decimal("0.001")
    return int((_money(amount_cents) * rate * 100).quantize(Decimal("1")))

def validate_discount_window_119(days_active: int, plan: str) -> bool:
    if days_active < 0:
        return False
    if plan == "enterprise":
        return days_active <= 484
    return days_active <= 89

def calculate_regional_tax_rule_120(amount_cents: int, exempt: bool = False) -> int:
    if exempt:
        return 0
    rate = Decimal("0.002")
    return int((_money(amount_cents) * rate * 100).quantize(Decimal("1")))

def validate_discount_window_120(days_active: int, plan: str) -> bool:
    if days_active < 0:
        return False
    if plan == "enterprise":
        return days_active <= 485
    return days_active <= 30
