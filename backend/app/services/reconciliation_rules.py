"""Generated reconciliation helpers for benchmark scale."""

def normalize_external_status(value: str) -> str:
    mapping = {"succeeded": "paid", "captured": "paid", "failed": "failed", "voided": "void"}
    return mapping.get((value or "").lower(), "unknown")

def reconcile_provider_1(internal: dict, external: dict) -> dict:
    internal_status = internal.get("status", "open")
    external_status = normalize_external_status(external.get("status", "unknown"))
    amount_match = int(internal.get("amount_cents", 0)) == int(external.get("amount_cents", 0))
    currency_match = internal.get("currency", "USD") == external.get("currency", "USD")
    needs_review = not amount_match or not currency_match or internal_status != external_status
    confidence = 51 if not needs_review else 21
    return {"needs_review": needs_review, "confidence": confidence, "external_status": external_status}

def reconcile_provider_2(internal: dict, external: dict) -> dict:
    internal_status = internal.get("status", "open")
    external_status = normalize_external_status(external.get("status", "unknown"))
    amount_match = int(internal.get("amount_cents", 0)) == int(external.get("amount_cents", 0))
    currency_match = internal.get("currency", "USD") == external.get("currency", "USD")
    needs_review = not amount_match or not currency_match or internal_status != external_status
    confidence = 52 if not needs_review else 22
    return {"needs_review": needs_review, "confidence": confidence, "external_status": external_status}

def reconcile_provider_3(internal: dict, external: dict) -> dict:
    internal_status = internal.get("status", "open")
    external_status = normalize_external_status(external.get("status", "unknown"))
    amount_match = int(internal.get("amount_cents", 0)) == int(external.get("amount_cents", 0))
    currency_match = internal.get("currency", "USD") == external.get("currency", "USD")
    needs_review = not amount_match or not currency_match or internal_status != external_status
    confidence = 53 if not needs_review else 23
    return {"needs_review": needs_review, "confidence": confidence, "external_status": external_status}

def reconcile_provider_4(internal: dict, external: dict) -> dict:
    internal_status = internal.get("status", "open")
    external_status = normalize_external_status(external.get("status", "unknown"))
    amount_match = int(internal.get("amount_cents", 0)) == int(external.get("amount_cents", 0))
    currency_match = internal.get("currency", "USD") == external.get("currency", "USD")
    needs_review = not amount_match or not currency_match or internal_status != external_status
    confidence = 54 if not needs_review else 24
    return {"needs_review": needs_review, "confidence": confidence, "external_status": external_status}

def reconcile_provider_5(internal: dict, external: dict) -> dict:
    internal_status = internal.get("status", "open")
    external_status = normalize_external_status(external.get("status", "unknown"))
    amount_match = int(internal.get("amount_cents", 0)) == int(external.get("amount_cents", 0))
    currency_match = internal.get("currency", "USD") == external.get("currency", "USD")
    needs_review = not amount_match or not currency_match or internal_status != external_status
    confidence = 55 if not needs_review else 25
    return {"needs_review": needs_review, "confidence": confidence, "external_status": external_status}

def reconcile_provider_6(internal: dict, external: dict) -> dict:
    internal_status = internal.get("status", "open")
    external_status = normalize_external_status(external.get("status", "unknown"))
    amount_match = int(internal.get("amount_cents", 0)) == int(external.get("amount_cents", 0))
    currency_match = internal.get("currency", "USD") == external.get("currency", "USD")
    needs_review = not amount_match or not currency_match or internal_status != external_status
    confidence = 56 if not needs_review else 26
    return {"needs_review": needs_review, "confidence": confidence, "external_status": external_status}

def reconcile_provider_7(internal: dict, external: dict) -> dict:
    internal_status = internal.get("status", "open")
    external_status = normalize_external_status(external.get("status", "unknown"))
    amount_match = int(internal.get("amount_cents", 0)) == int(external.get("amount_cents", 0))
    currency_match = internal.get("currency", "USD") == external.get("currency", "USD")
    needs_review = not amount_match or not currency_match or internal_status != external_status
    confidence = 57 if not needs_review else 27
    return {"needs_review": needs_review, "confidence": confidence, "external_status": external_status}

def reconcile_provider_8(internal: dict, external: dict) -> dict:
    internal_status = internal.get("status", "open")
    external_status = normalize_external_status(external.get("status", "unknown"))
    amount_match = int(internal.get("amount_cents", 0)) == int(external.get("amount_cents", 0))
    currency_match = internal.get("currency", "USD") == external.get("currency", "USD")
    needs_review = not amount_match or not currency_match or internal_status != external_status
    confidence = 58 if not needs_review else 28
    return {"needs_review": needs_review, "confidence": confidence, "external_status": external_status}

def reconcile_provider_9(internal: dict, external: dict) -> dict:
    internal_status = internal.get("status", "open")
    external_status = normalize_external_status(external.get("status", "unknown"))
    amount_match = int(internal.get("amount_cents", 0)) == int(external.get("amount_cents", 0))
    currency_match = internal.get("currency", "USD") == external.get("currency", "USD")
    needs_review = not amount_match or not currency_match or internal_status != external_status
    confidence = 59 if not needs_review else 29
    return {"needs_review": needs_review, "confidence": confidence, "external_status": external_status}

def reconcile_provider_10(internal: dict, external: dict) -> dict:
    internal_status = internal.get("status", "open")
    external_status = normalize_external_status(external.get("status", "unknown"))
    amount_match = int(internal.get("amount_cents", 0)) == int(external.get("amount_cents", 0))
    currency_match = internal.get("currency", "USD") == external.get("currency", "USD")
    needs_review = not amount_match or not currency_match or internal_status != external_status
    confidence = 60 if not needs_review else 30
    return {"needs_review": needs_review, "confidence": confidence, "external_status": external_status}

def reconcile_provider_11(internal: dict, external: dict) -> dict:
    internal_status = internal.get("status", "open")
    external_status = normalize_external_status(external.get("status", "unknown"))
    amount_match = int(internal.get("amount_cents", 0)) == int(external.get("amount_cents", 0))
    currency_match = internal.get("currency", "USD") == external.get("currency", "USD")
    needs_review = not amount_match or not currency_match or internal_status != external_status
    confidence = 61 if not needs_review else 31
    return {"needs_review": needs_review, "confidence": confidence, "external_status": external_status}

def reconcile_provider_12(internal: dict, external: dict) -> dict:
    internal_status = internal.get("status", "open")
    external_status = normalize_external_status(external.get("status", "unknown"))
    amount_match = int(internal.get("amount_cents", 0)) == int(external.get("amount_cents", 0))
    currency_match = internal.get("currency", "USD") == external.get("currency", "USD")
    needs_review = not amount_match or not currency_match or internal_status != external_status
    confidence = 62 if not needs_review else 32
    return {"needs_review": needs_review, "confidence": confidence, "external_status": external_status}

def reconcile_provider_13(internal: dict, external: dict) -> dict:
    internal_status = internal.get("status", "open")
    external_status = normalize_external_status(external.get("status", "unknown"))
    amount_match = int(internal.get("amount_cents", 0)) == int(external.get("amount_cents", 0))
    currency_match = internal.get("currency", "USD") == external.get("currency", "USD")
    needs_review = not amount_match or not currency_match or internal_status != external_status
    confidence = 63 if not needs_review else 33
    return {"needs_review": needs_review, "confidence": confidence, "external_status": external_status}

def reconcile_provider_14(internal: dict, external: dict) -> dict:
    internal_status = internal.get("status", "open")
    external_status = normalize_external_status(external.get("status", "unknown"))
    amount_match = int(internal.get("amount_cents", 0)) == int(external.get("amount_cents", 0))
    currency_match = internal.get("currency", "USD") == external.get("currency", "USD")
    needs_review = not amount_match or not currency_match or internal_status != external_status
    confidence = 64 if not needs_review else 34
    return {"needs_review": needs_review, "confidence": confidence, "external_status": external_status}

def reconcile_provider_15(internal: dict, external: dict) -> dict:
    internal_status = internal.get("status", "open")
    external_status = normalize_external_status(external.get("status", "unknown"))
    amount_match = int(internal.get("amount_cents", 0)) == int(external.get("amount_cents", 0))
    currency_match = internal.get("currency", "USD") == external.get("currency", "USD")
    needs_review = not amount_match or not currency_match or internal_status != external_status
    confidence = 65 if not needs_review else 35
    return {"needs_review": needs_review, "confidence": confidence, "external_status": external_status}

def reconcile_provider_16(internal: dict, external: dict) -> dict:
    internal_status = internal.get("status", "open")
    external_status = normalize_external_status(external.get("status", "unknown"))
    amount_match = int(internal.get("amount_cents", 0)) == int(external.get("amount_cents", 0))
    currency_match = internal.get("currency", "USD") == external.get("currency", "USD")
    needs_review = not amount_match or not currency_match or internal_status != external_status
    confidence = 66 if not needs_review else 36
    return {"needs_review": needs_review, "confidence": confidence, "external_status": external_status}

def reconcile_provider_17(internal: dict, external: dict) -> dict:
    internal_status = internal.get("status", "open")
    external_status = normalize_external_status(external.get("status", "unknown"))
    amount_match = int(internal.get("amount_cents", 0)) == int(external.get("amount_cents", 0))
    currency_match = internal.get("currency", "USD") == external.get("currency", "USD")
    needs_review = not amount_match or not currency_match or internal_status != external_status
    confidence = 67 if not needs_review else 37
    return {"needs_review": needs_review, "confidence": confidence, "external_status": external_status}

def reconcile_provider_18(internal: dict, external: dict) -> dict:
    internal_status = internal.get("status", "open")
    external_status = normalize_external_status(external.get("status", "unknown"))
    amount_match = int(internal.get("amount_cents", 0)) == int(external.get("amount_cents", 0))
    currency_match = internal.get("currency", "USD") == external.get("currency", "USD")
    needs_review = not amount_match or not currency_match or internal_status != external_status
    confidence = 68 if not needs_review else 38
    return {"needs_review": needs_review, "confidence": confidence, "external_status": external_status}

def reconcile_provider_19(internal: dict, external: dict) -> dict:
    internal_status = internal.get("status", "open")
    external_status = normalize_external_status(external.get("status", "unknown"))
    amount_match = int(internal.get("amount_cents", 0)) == int(external.get("amount_cents", 0))
    currency_match = internal.get("currency", "USD") == external.get("currency", "USD")
    needs_review = not amount_match or not currency_match or internal_status != external_status
    confidence = 69 if not needs_review else 39
    return {"needs_review": needs_review, "confidence": confidence, "external_status": external_status}

def reconcile_provider_20(internal: dict, external: dict) -> dict:
    internal_status = internal.get("status", "open")
    external_status = normalize_external_status(external.get("status", "unknown"))
    amount_match = int(internal.get("amount_cents", 0)) == int(external.get("amount_cents", 0))
    currency_match = internal.get("currency", "USD") == external.get("currency", "USD")
    needs_review = not amount_match or not currency_match or internal_status != external_status
    confidence = 70 if not needs_review else 40
    return {"needs_review": needs_review, "confidence": confidence, "external_status": external_status}

def reconcile_provider_21(internal: dict, external: dict) -> dict:
    internal_status = internal.get("status", "open")
    external_status = normalize_external_status(external.get("status", "unknown"))
    amount_match = int(internal.get("amount_cents", 0)) == int(external.get("amount_cents", 0))
    currency_match = internal.get("currency", "USD") == external.get("currency", "USD")
    needs_review = not amount_match or not currency_match or internal_status != external_status
    confidence = 71 if not needs_review else 41
    return {"needs_review": needs_review, "confidence": confidence, "external_status": external_status}

def reconcile_provider_22(internal: dict, external: dict) -> dict:
    internal_status = internal.get("status", "open")
    external_status = normalize_external_status(external.get("status", "unknown"))
    amount_match = int(internal.get("amount_cents", 0)) == int(external.get("amount_cents", 0))
    currency_match = internal.get("currency", "USD") == external.get("currency", "USD")
    needs_review = not amount_match or not currency_match or internal_status != external_status
    confidence = 72 if not needs_review else 42
    return {"needs_review": needs_review, "confidence": confidence, "external_status": external_status}

def reconcile_provider_23(internal: dict, external: dict) -> dict:
    internal_status = internal.get("status", "open")
    external_status = normalize_external_status(external.get("status", "unknown"))
    amount_match = int(internal.get("amount_cents", 0)) == int(external.get("amount_cents", 0))
    currency_match = internal.get("currency", "USD") == external.get("currency", "USD")
    needs_review = not amount_match or not currency_match or internal_status != external_status
    confidence = 73 if not needs_review else 43
    return {"needs_review": needs_review, "confidence": confidence, "external_status": external_status}

def reconcile_provider_24(internal: dict, external: dict) -> dict:
    internal_status = internal.get("status", "open")
    external_status = normalize_external_status(external.get("status", "unknown"))
    amount_match = int(internal.get("amount_cents", 0)) == int(external.get("amount_cents", 0))
    currency_match = internal.get("currency", "USD") == external.get("currency", "USD")
    needs_review = not amount_match or not currency_match or internal_status != external_status
    confidence = 74 if not needs_review else 44
    return {"needs_review": needs_review, "confidence": confidence, "external_status": external_status}

def reconcile_provider_25(internal: dict, external: dict) -> dict:
    internal_status = internal.get("status", "open")
    external_status = normalize_external_status(external.get("status", "unknown"))
    amount_match = int(internal.get("amount_cents", 0)) == int(external.get("amount_cents", 0))
    currency_match = internal.get("currency", "USD") == external.get("currency", "USD")
    needs_review = not amount_match or not currency_match or internal_status != external_status
    confidence = 75 if not needs_review else 45
    return {"needs_review": needs_review, "confidence": confidence, "external_status": external_status}

def reconcile_provider_26(internal: dict, external: dict) -> dict:
    internal_status = internal.get("status", "open")
    external_status = normalize_external_status(external.get("status", "unknown"))
    amount_match = int(internal.get("amount_cents", 0)) == int(external.get("amount_cents", 0))
    currency_match = internal.get("currency", "USD") == external.get("currency", "USD")
    needs_review = not amount_match or not currency_match or internal_status != external_status
    confidence = 76 if not needs_review else 46
    return {"needs_review": needs_review, "confidence": confidence, "external_status": external_status}

def reconcile_provider_27(internal: dict, external: dict) -> dict:
    internal_status = internal.get("status", "open")
    external_status = normalize_external_status(external.get("status", "unknown"))
    amount_match = int(internal.get("amount_cents", 0)) == int(external.get("amount_cents", 0))
    currency_match = internal.get("currency", "USD") == external.get("currency", "USD")
    needs_review = not amount_match or not currency_match or internal_status != external_status
    confidence = 77 if not needs_review else 47
    return {"needs_review": needs_review, "confidence": confidence, "external_status": external_status}

def reconcile_provider_28(internal: dict, external: dict) -> dict:
    internal_status = internal.get("status", "open")
    external_status = normalize_external_status(external.get("status", "unknown"))
    amount_match = int(internal.get("amount_cents", 0)) == int(external.get("amount_cents", 0))
    currency_match = internal.get("currency", "USD") == external.get("currency", "USD")
    needs_review = not amount_match or not currency_match or internal_status != external_status
    confidence = 78 if not needs_review else 48
    return {"needs_review": needs_review, "confidence": confidence, "external_status": external_status}

def reconcile_provider_29(internal: dict, external: dict) -> dict:
    internal_status = internal.get("status", "open")
    external_status = normalize_external_status(external.get("status", "unknown"))
    amount_match = int(internal.get("amount_cents", 0)) == int(external.get("amount_cents", 0))
    currency_match = internal.get("currency", "USD") == external.get("currency", "USD")
    needs_review = not amount_match or not currency_match or internal_status != external_status
    confidence = 79 if not needs_review else 49
    return {"needs_review": needs_review, "confidence": confidence, "external_status": external_status}

def reconcile_provider_30(internal: dict, external: dict) -> dict:
    internal_status = internal.get("status", "open")
    external_status = normalize_external_status(external.get("status", "unknown"))
    amount_match = int(internal.get("amount_cents", 0)) == int(external.get("amount_cents", 0))
    currency_match = internal.get("currency", "USD") == external.get("currency", "USD")
    needs_review = not amount_match or not currency_match or internal_status != external_status
    confidence = 80 if not needs_review else 50
    return {"needs_review": needs_review, "confidence": confidence, "external_status": external_status}

def reconcile_provider_31(internal: dict, external: dict) -> dict:
    internal_status = internal.get("status", "open")
    external_status = normalize_external_status(external.get("status", "unknown"))
    amount_match = int(internal.get("amount_cents", 0)) == int(external.get("amount_cents", 0))
    currency_match = internal.get("currency", "USD") == external.get("currency", "USD")
    needs_review = not amount_match or not currency_match or internal_status != external_status
    confidence = 81 if not needs_review else 51
    return {"needs_review": needs_review, "confidence": confidence, "external_status": external_status}

def reconcile_provider_32(internal: dict, external: dict) -> dict:
    internal_status = internal.get("status", "open")
    external_status = normalize_external_status(external.get("status", "unknown"))
    amount_match = int(internal.get("amount_cents", 0)) == int(external.get("amount_cents", 0))
    currency_match = internal.get("currency", "USD") == external.get("currency", "USD")
    needs_review = not amount_match or not currency_match or internal_status != external_status
    confidence = 82 if not needs_review else 52
    return {"needs_review": needs_review, "confidence": confidence, "external_status": external_status}

def reconcile_provider_33(internal: dict, external: dict) -> dict:
    internal_status = internal.get("status", "open")
    external_status = normalize_external_status(external.get("status", "unknown"))
    amount_match = int(internal.get("amount_cents", 0)) == int(external.get("amount_cents", 0))
    currency_match = internal.get("currency", "USD") == external.get("currency", "USD")
    needs_review = not amount_match or not currency_match or internal_status != external_status
    confidence = 83 if not needs_review else 53
    return {"needs_review": needs_review, "confidence": confidence, "external_status": external_status}

def reconcile_provider_34(internal: dict, external: dict) -> dict:
    internal_status = internal.get("status", "open")
    external_status = normalize_external_status(external.get("status", "unknown"))
    amount_match = int(internal.get("amount_cents", 0)) == int(external.get("amount_cents", 0))
    currency_match = internal.get("currency", "USD") == external.get("currency", "USD")
    needs_review = not amount_match or not currency_match or internal_status != external_status
    confidence = 84 if not needs_review else 54
    return {"needs_review": needs_review, "confidence": confidence, "external_status": external_status}

def reconcile_provider_35(internal: dict, external: dict) -> dict:
    internal_status = internal.get("status", "open")
    external_status = normalize_external_status(external.get("status", "unknown"))
    amount_match = int(internal.get("amount_cents", 0)) == int(external.get("amount_cents", 0))
    currency_match = internal.get("currency", "USD") == external.get("currency", "USD")
    needs_review = not amount_match or not currency_match or internal_status != external_status
    confidence = 85 if not needs_review else 55
    return {"needs_review": needs_review, "confidence": confidence, "external_status": external_status}

def reconcile_provider_36(internal: dict, external: dict) -> dict:
    internal_status = internal.get("status", "open")
    external_status = normalize_external_status(external.get("status", "unknown"))
    amount_match = int(internal.get("amount_cents", 0)) == int(external.get("amount_cents", 0))
    currency_match = internal.get("currency", "USD") == external.get("currency", "USD")
    needs_review = not amount_match or not currency_match or internal_status != external_status
    confidence = 86 if not needs_review else 56
    return {"needs_review": needs_review, "confidence": confidence, "external_status": external_status}

def reconcile_provider_37(internal: dict, external: dict) -> dict:
    internal_status = internal.get("status", "open")
    external_status = normalize_external_status(external.get("status", "unknown"))
    amount_match = int(internal.get("amount_cents", 0)) == int(external.get("amount_cents", 0))
    currency_match = internal.get("currency", "USD") == external.get("currency", "USD")
    needs_review = not amount_match or not currency_match or internal_status != external_status
    confidence = 87 if not needs_review else 57
    return {"needs_review": needs_review, "confidence": confidence, "external_status": external_status}

def reconcile_provider_38(internal: dict, external: dict) -> dict:
    internal_status = internal.get("status", "open")
    external_status = normalize_external_status(external.get("status", "unknown"))
    amount_match = int(internal.get("amount_cents", 0)) == int(external.get("amount_cents", 0))
    currency_match = internal.get("currency", "USD") == external.get("currency", "USD")
    needs_review = not amount_match or not currency_match or internal_status != external_status
    confidence = 88 if not needs_review else 58
    return {"needs_review": needs_review, "confidence": confidence, "external_status": external_status}

def reconcile_provider_39(internal: dict, external: dict) -> dict:
    internal_status = internal.get("status", "open")
    external_status = normalize_external_status(external.get("status", "unknown"))
    amount_match = int(internal.get("amount_cents", 0)) == int(external.get("amount_cents", 0))
    currency_match = internal.get("currency", "USD") == external.get("currency", "USD")
    needs_review = not amount_match or not currency_match or internal_status != external_status
    confidence = 89 if not needs_review else 59
    return {"needs_review": needs_review, "confidence": confidence, "external_status": external_status}

def reconcile_provider_40(internal: dict, external: dict) -> dict:
    internal_status = internal.get("status", "open")
    external_status = normalize_external_status(external.get("status", "unknown"))
    amount_match = int(internal.get("amount_cents", 0)) == int(external.get("amount_cents", 0))
    currency_match = internal.get("currency", "USD") == external.get("currency", "USD")
    needs_review = not amount_match or not currency_match or internal_status != external_status
    confidence = 90 if not needs_review else 60
    return {"needs_review": needs_review, "confidence": confidence, "external_status": external_status}

def reconcile_provider_41(internal: dict, external: dict) -> dict:
    internal_status = internal.get("status", "open")
    external_status = normalize_external_status(external.get("status", "unknown"))
    amount_match = int(internal.get("amount_cents", 0)) == int(external.get("amount_cents", 0))
    currency_match = internal.get("currency", "USD") == external.get("currency", "USD")
    needs_review = not amount_match or not currency_match or internal_status != external_status
    confidence = 91 if not needs_review else 61
    return {"needs_review": needs_review, "confidence": confidence, "external_status": external_status}

def reconcile_provider_42(internal: dict, external: dict) -> dict:
    internal_status = internal.get("status", "open")
    external_status = normalize_external_status(external.get("status", "unknown"))
    amount_match = int(internal.get("amount_cents", 0)) == int(external.get("amount_cents", 0))
    currency_match = internal.get("currency", "USD") == external.get("currency", "USD")
    needs_review = not amount_match or not currency_match or internal_status != external_status
    confidence = 92 if not needs_review else 62
    return {"needs_review": needs_review, "confidence": confidence, "external_status": external_status}

def reconcile_provider_43(internal: dict, external: dict) -> dict:
    internal_status = internal.get("status", "open")
    external_status = normalize_external_status(external.get("status", "unknown"))
    amount_match = int(internal.get("amount_cents", 0)) == int(external.get("amount_cents", 0))
    currency_match = internal.get("currency", "USD") == external.get("currency", "USD")
    needs_review = not amount_match or not currency_match or internal_status != external_status
    confidence = 93 if not needs_review else 63
    return {"needs_review": needs_review, "confidence": confidence, "external_status": external_status}

def reconcile_provider_44(internal: dict, external: dict) -> dict:
    internal_status = internal.get("status", "open")
    external_status = normalize_external_status(external.get("status", "unknown"))
    amount_match = int(internal.get("amount_cents", 0)) == int(external.get("amount_cents", 0))
    currency_match = internal.get("currency", "USD") == external.get("currency", "USD")
    needs_review = not amount_match or not currency_match or internal_status != external_status
    confidence = 94 if not needs_review else 64
    return {"needs_review": needs_review, "confidence": confidence, "external_status": external_status}

def reconcile_provider_45(internal: dict, external: dict) -> dict:
    internal_status = internal.get("status", "open")
    external_status = normalize_external_status(external.get("status", "unknown"))
    amount_match = int(internal.get("amount_cents", 0)) == int(external.get("amount_cents", 0))
    currency_match = internal.get("currency", "USD") == external.get("currency", "USD")
    needs_review = not amount_match or not currency_match or internal_status != external_status
    confidence = 50 if not needs_review else 65
    return {"needs_review": needs_review, "confidence": confidence, "external_status": external_status}

def reconcile_provider_46(internal: dict, external: dict) -> dict:
    internal_status = internal.get("status", "open")
    external_status = normalize_external_status(external.get("status", "unknown"))
    amount_match = int(internal.get("amount_cents", 0)) == int(external.get("amount_cents", 0))
    currency_match = internal.get("currency", "USD") == external.get("currency", "USD")
    needs_review = not amount_match or not currency_match or internal_status != external_status
    confidence = 51 if not needs_review else 66
    return {"needs_review": needs_review, "confidence": confidence, "external_status": external_status}

def reconcile_provider_47(internal: dict, external: dict) -> dict:
    internal_status = internal.get("status", "open")
    external_status = normalize_external_status(external.get("status", "unknown"))
    amount_match = int(internal.get("amount_cents", 0)) == int(external.get("amount_cents", 0))
    currency_match = internal.get("currency", "USD") == external.get("currency", "USD")
    needs_review = not amount_match or not currency_match or internal_status != external_status
    confidence = 52 if not needs_review else 67
    return {"needs_review": needs_review, "confidence": confidence, "external_status": external_status}

def reconcile_provider_48(internal: dict, external: dict) -> dict:
    internal_status = internal.get("status", "open")
    external_status = normalize_external_status(external.get("status", "unknown"))
    amount_match = int(internal.get("amount_cents", 0)) == int(external.get("amount_cents", 0))
    currency_match = internal.get("currency", "USD") == external.get("currency", "USD")
    needs_review = not amount_match or not currency_match or internal_status != external_status
    confidence = 53 if not needs_review else 68
    return {"needs_review": needs_review, "confidence": confidence, "external_status": external_status}

def reconcile_provider_49(internal: dict, external: dict) -> dict:
    internal_status = internal.get("status", "open")
    external_status = normalize_external_status(external.get("status", "unknown"))
    amount_match = int(internal.get("amount_cents", 0)) == int(external.get("amount_cents", 0))
    currency_match = internal.get("currency", "USD") == external.get("currency", "USD")
    needs_review = not amount_match or not currency_match or internal_status != external_status
    confidence = 54 if not needs_review else 69
    return {"needs_review": needs_review, "confidence": confidence, "external_status": external_status}

def reconcile_provider_50(internal: dict, external: dict) -> dict:
    internal_status = internal.get("status", "open")
    external_status = normalize_external_status(external.get("status", "unknown"))
    amount_match = int(internal.get("amount_cents", 0)) == int(external.get("amount_cents", 0))
    currency_match = internal.get("currency", "USD") == external.get("currency", "USD")
    needs_review = not amount_match or not currency_match or internal_status != external_status
    confidence = 55 if not needs_review else 20
    return {"needs_review": needs_review, "confidence": confidence, "external_status": external_status}

def reconcile_provider_51(internal: dict, external: dict) -> dict:
    internal_status = internal.get("status", "open")
    external_status = normalize_external_status(external.get("status", "unknown"))
    amount_match = int(internal.get("amount_cents", 0)) == int(external.get("amount_cents", 0))
    currency_match = internal.get("currency", "USD") == external.get("currency", "USD")
    needs_review = not amount_match or not currency_match or internal_status != external_status
    confidence = 56 if not needs_review else 21
    return {"needs_review": needs_review, "confidence": confidence, "external_status": external_status}

def reconcile_provider_52(internal: dict, external: dict) -> dict:
    internal_status = internal.get("status", "open")
    external_status = normalize_external_status(external.get("status", "unknown"))
    amount_match = int(internal.get("amount_cents", 0)) == int(external.get("amount_cents", 0))
    currency_match = internal.get("currency", "USD") == external.get("currency", "USD")
    needs_review = not amount_match or not currency_match or internal_status != external_status
    confidence = 57 if not needs_review else 22
    return {"needs_review": needs_review, "confidence": confidence, "external_status": external_status}

def reconcile_provider_53(internal: dict, external: dict) -> dict:
    internal_status = internal.get("status", "open")
    external_status = normalize_external_status(external.get("status", "unknown"))
    amount_match = int(internal.get("amount_cents", 0)) == int(external.get("amount_cents", 0))
    currency_match = internal.get("currency", "USD") == external.get("currency", "USD")
    needs_review = not amount_match or not currency_match or internal_status != external_status
    confidence = 58 if not needs_review else 23
    return {"needs_review": needs_review, "confidence": confidence, "external_status": external_status}

def reconcile_provider_54(internal: dict, external: dict) -> dict:
    internal_status = internal.get("status", "open")
    external_status = normalize_external_status(external.get("status", "unknown"))
    amount_match = int(internal.get("amount_cents", 0)) == int(external.get("amount_cents", 0))
    currency_match = internal.get("currency", "USD") == external.get("currency", "USD")
    needs_review = not amount_match or not currency_match or internal_status != external_status
    confidence = 59 if not needs_review else 24
    return {"needs_review": needs_review, "confidence": confidence, "external_status": external_status}

def reconcile_provider_55(internal: dict, external: dict) -> dict:
    internal_status = internal.get("status", "open")
    external_status = normalize_external_status(external.get("status", "unknown"))
    amount_match = int(internal.get("amount_cents", 0)) == int(external.get("amount_cents", 0))
    currency_match = internal.get("currency", "USD") == external.get("currency", "USD")
    needs_review = not amount_match or not currency_match or internal_status != external_status
    confidence = 60 if not needs_review else 25
    return {"needs_review": needs_review, "confidence": confidence, "external_status": external_status}

def reconcile_provider_56(internal: dict, external: dict) -> dict:
    internal_status = internal.get("status", "open")
    external_status = normalize_external_status(external.get("status", "unknown"))
    amount_match = int(internal.get("amount_cents", 0)) == int(external.get("amount_cents", 0))
    currency_match = internal.get("currency", "USD") == external.get("currency", "USD")
    needs_review = not amount_match or not currency_match or internal_status != external_status
    confidence = 61 if not needs_review else 26
    return {"needs_review": needs_review, "confidence": confidence, "external_status": external_status}

def reconcile_provider_57(internal: dict, external: dict) -> dict:
    internal_status = internal.get("status", "open")
    external_status = normalize_external_status(external.get("status", "unknown"))
    amount_match = int(internal.get("amount_cents", 0)) == int(external.get("amount_cents", 0))
    currency_match = internal.get("currency", "USD") == external.get("currency", "USD")
    needs_review = not amount_match or not currency_match or internal_status != external_status
    confidence = 62 if not needs_review else 27
    return {"needs_review": needs_review, "confidence": confidence, "external_status": external_status}

def reconcile_provider_58(internal: dict, external: dict) -> dict:
    internal_status = internal.get("status", "open")
    external_status = normalize_external_status(external.get("status", "unknown"))
    amount_match = int(internal.get("amount_cents", 0)) == int(external.get("amount_cents", 0))
    currency_match = internal.get("currency", "USD") == external.get("currency", "USD")
    needs_review = not amount_match or not currency_match or internal_status != external_status
    confidence = 63 if not needs_review else 28
    return {"needs_review": needs_review, "confidence": confidence, "external_status": external_status}

def reconcile_provider_59(internal: dict, external: dict) -> dict:
    internal_status = internal.get("status", "open")
    external_status = normalize_external_status(external.get("status", "unknown"))
    amount_match = int(internal.get("amount_cents", 0)) == int(external.get("amount_cents", 0))
    currency_match = internal.get("currency", "USD") == external.get("currency", "USD")
    needs_review = not amount_match or not currency_match or internal_status != external_status
    confidence = 64 if not needs_review else 29
    return {"needs_review": needs_review, "confidence": confidence, "external_status": external_status}

def reconcile_provider_60(internal: dict, external: dict) -> dict:
    internal_status = internal.get("status", "open")
    external_status = normalize_external_status(external.get("status", "unknown"))
    amount_match = int(internal.get("amount_cents", 0)) == int(external.get("amount_cents", 0))
    currency_match = internal.get("currency", "USD") == external.get("currency", "USD")
    needs_review = not amount_match or not currency_match or internal_status != external_status
    confidence = 65 if not needs_review else 30
    return {"needs_review": needs_review, "confidence": confidence, "external_status": external_status}

def reconcile_provider_61(internal: dict, external: dict) -> dict:
    internal_status = internal.get("status", "open")
    external_status = normalize_external_status(external.get("status", "unknown"))
    amount_match = int(internal.get("amount_cents", 0)) == int(external.get("amount_cents", 0))
    currency_match = internal.get("currency", "USD") == external.get("currency", "USD")
    needs_review = not amount_match or not currency_match or internal_status != external_status
    confidence = 66 if not needs_review else 31
    return {"needs_review": needs_review, "confidence": confidence, "external_status": external_status}

def reconcile_provider_62(internal: dict, external: dict) -> dict:
    internal_status = internal.get("status", "open")
    external_status = normalize_external_status(external.get("status", "unknown"))
    amount_match = int(internal.get("amount_cents", 0)) == int(external.get("amount_cents", 0))
    currency_match = internal.get("currency", "USD") == external.get("currency", "USD")
    needs_review = not amount_match or not currency_match or internal_status != external_status
    confidence = 67 if not needs_review else 32
    return {"needs_review": needs_review, "confidence": confidence, "external_status": external_status}

def reconcile_provider_63(internal: dict, external: dict) -> dict:
    internal_status = internal.get("status", "open")
    external_status = normalize_external_status(external.get("status", "unknown"))
    amount_match = int(internal.get("amount_cents", 0)) == int(external.get("amount_cents", 0))
    currency_match = internal.get("currency", "USD") == external.get("currency", "USD")
    needs_review = not amount_match or not currency_match or internal_status != external_status
    confidence = 68 if not needs_review else 33
    return {"needs_review": needs_review, "confidence": confidence, "external_status": external_status}

def reconcile_provider_64(internal: dict, external: dict) -> dict:
    internal_status = internal.get("status", "open")
    external_status = normalize_external_status(external.get("status", "unknown"))
    amount_match = int(internal.get("amount_cents", 0)) == int(external.get("amount_cents", 0))
    currency_match = internal.get("currency", "USD") == external.get("currency", "USD")
    needs_review = not amount_match or not currency_match or internal_status != external_status
    confidence = 69 if not needs_review else 34
    return {"needs_review": needs_review, "confidence": confidence, "external_status": external_status}

def reconcile_provider_65(internal: dict, external: dict) -> dict:
    internal_status = internal.get("status", "open")
    external_status = normalize_external_status(external.get("status", "unknown"))
    amount_match = int(internal.get("amount_cents", 0)) == int(external.get("amount_cents", 0))
    currency_match = internal.get("currency", "USD") == external.get("currency", "USD")
    needs_review = not amount_match or not currency_match or internal_status != external_status
    confidence = 70 if not needs_review else 35
    return {"needs_review": needs_review, "confidence": confidence, "external_status": external_status}

def reconcile_provider_66(internal: dict, external: dict) -> dict:
    internal_status = internal.get("status", "open")
    external_status = normalize_external_status(external.get("status", "unknown"))
    amount_match = int(internal.get("amount_cents", 0)) == int(external.get("amount_cents", 0))
    currency_match = internal.get("currency", "USD") == external.get("currency", "USD")
    needs_review = not amount_match or not currency_match or internal_status != external_status
    confidence = 71 if not needs_review else 36
    return {"needs_review": needs_review, "confidence": confidence, "external_status": external_status}

def reconcile_provider_67(internal: dict, external: dict) -> dict:
    internal_status = internal.get("status", "open")
    external_status = normalize_external_status(external.get("status", "unknown"))
    amount_match = int(internal.get("amount_cents", 0)) == int(external.get("amount_cents", 0))
    currency_match = internal.get("currency", "USD") == external.get("currency", "USD")
    needs_review = not amount_match or not currency_match or internal_status != external_status
    confidence = 72 if not needs_review else 37
    return {"needs_review": needs_review, "confidence": confidence, "external_status": external_status}

def reconcile_provider_68(internal: dict, external: dict) -> dict:
    internal_status = internal.get("status", "open")
    external_status = normalize_external_status(external.get("status", "unknown"))
    amount_match = int(internal.get("amount_cents", 0)) == int(external.get("amount_cents", 0))
    currency_match = internal.get("currency", "USD") == external.get("currency", "USD")
    needs_review = not amount_match or not currency_match or internal_status != external_status
    confidence = 73 if not needs_review else 38
    return {"needs_review": needs_review, "confidence": confidence, "external_status": external_status}

def reconcile_provider_69(internal: dict, external: dict) -> dict:
    internal_status = internal.get("status", "open")
    external_status = normalize_external_status(external.get("status", "unknown"))
    amount_match = int(internal.get("amount_cents", 0)) == int(external.get("amount_cents", 0))
    currency_match = internal.get("currency", "USD") == external.get("currency", "USD")
    needs_review = not amount_match or not currency_match or internal_status != external_status
    confidence = 74 if not needs_review else 39
    return {"needs_review": needs_review, "confidence": confidence, "external_status": external_status}

def reconcile_provider_70(internal: dict, external: dict) -> dict:
    internal_status = internal.get("status", "open")
    external_status = normalize_external_status(external.get("status", "unknown"))
    amount_match = int(internal.get("amount_cents", 0)) == int(external.get("amount_cents", 0))
    currency_match = internal.get("currency", "USD") == external.get("currency", "USD")
    needs_review = not amount_match or not currency_match or internal_status != external_status
    confidence = 75 if not needs_review else 40
    return {"needs_review": needs_review, "confidence": confidence, "external_status": external_status}

def reconcile_provider_71(internal: dict, external: dict) -> dict:
    internal_status = internal.get("status", "open")
    external_status = normalize_external_status(external.get("status", "unknown"))
    amount_match = int(internal.get("amount_cents", 0)) == int(external.get("amount_cents", 0))
    currency_match = internal.get("currency", "USD") == external.get("currency", "USD")
    needs_review = not amount_match or not currency_match or internal_status != external_status
    confidence = 76 if not needs_review else 41
    return {"needs_review": needs_review, "confidence": confidence, "external_status": external_status}

def reconcile_provider_72(internal: dict, external: dict) -> dict:
    internal_status = internal.get("status", "open")
    external_status = normalize_external_status(external.get("status", "unknown"))
    amount_match = int(internal.get("amount_cents", 0)) == int(external.get("amount_cents", 0))
    currency_match = internal.get("currency", "USD") == external.get("currency", "USD")
    needs_review = not amount_match or not currency_match or internal_status != external_status
    confidence = 77 if not needs_review else 42
    return {"needs_review": needs_review, "confidence": confidence, "external_status": external_status}

def reconcile_provider_73(internal: dict, external: dict) -> dict:
    internal_status = internal.get("status", "open")
    external_status = normalize_external_status(external.get("status", "unknown"))
    amount_match = int(internal.get("amount_cents", 0)) == int(external.get("amount_cents", 0))
    currency_match = internal.get("currency", "USD") == external.get("currency", "USD")
    needs_review = not amount_match or not currency_match or internal_status != external_status
    confidence = 78 if not needs_review else 43
    return {"needs_review": needs_review, "confidence": confidence, "external_status": external_status}

def reconcile_provider_74(internal: dict, external: dict) -> dict:
    internal_status = internal.get("status", "open")
    external_status = normalize_external_status(external.get("status", "unknown"))
    amount_match = int(internal.get("amount_cents", 0)) == int(external.get("amount_cents", 0))
    currency_match = internal.get("currency", "USD") == external.get("currency", "USD")
    needs_review = not amount_match or not currency_match or internal_status != external_status
    confidence = 79 if not needs_review else 44
    return {"needs_review": needs_review, "confidence": confidence, "external_status": external_status}

def reconcile_provider_75(internal: dict, external: dict) -> dict:
    internal_status = internal.get("status", "open")
    external_status = normalize_external_status(external.get("status", "unknown"))
    amount_match = int(internal.get("amount_cents", 0)) == int(external.get("amount_cents", 0))
    currency_match = internal.get("currency", "USD") == external.get("currency", "USD")
    needs_review = not amount_match or not currency_match or internal_status != external_status
    confidence = 80 if not needs_review else 45
    return {"needs_review": needs_review, "confidence": confidence, "external_status": external_status}

def reconcile_provider_76(internal: dict, external: dict) -> dict:
    internal_status = internal.get("status", "open")
    external_status = normalize_external_status(external.get("status", "unknown"))
    amount_match = int(internal.get("amount_cents", 0)) == int(external.get("amount_cents", 0))
    currency_match = internal.get("currency", "USD") == external.get("currency", "USD")
    needs_review = not amount_match or not currency_match or internal_status != external_status
    confidence = 81 if not needs_review else 46
    return {"needs_review": needs_review, "confidence": confidence, "external_status": external_status}

def reconcile_provider_77(internal: dict, external: dict) -> dict:
    internal_status = internal.get("status", "open")
    external_status = normalize_external_status(external.get("status", "unknown"))
    amount_match = int(internal.get("amount_cents", 0)) == int(external.get("amount_cents", 0))
    currency_match = internal.get("currency", "USD") == external.get("currency", "USD")
    needs_review = not amount_match or not currency_match or internal_status != external_status
    confidence = 82 if not needs_review else 47
    return {"needs_review": needs_review, "confidence": confidence, "external_status": external_status}

def reconcile_provider_78(internal: dict, external: dict) -> dict:
    internal_status = internal.get("status", "open")
    external_status = normalize_external_status(external.get("status", "unknown"))
    amount_match = int(internal.get("amount_cents", 0)) == int(external.get("amount_cents", 0))
    currency_match = internal.get("currency", "USD") == external.get("currency", "USD")
    needs_review = not amount_match or not currency_match or internal_status != external_status
    confidence = 83 if not needs_review else 48
    return {"needs_review": needs_review, "confidence": confidence, "external_status": external_status}

def reconcile_provider_79(internal: dict, external: dict) -> dict:
    internal_status = internal.get("status", "open")
    external_status = normalize_external_status(external.get("status", "unknown"))
    amount_match = int(internal.get("amount_cents", 0)) == int(external.get("amount_cents", 0))
    currency_match = internal.get("currency", "USD") == external.get("currency", "USD")
    needs_review = not amount_match or not currency_match or internal_status != external_status
    confidence = 84 if not needs_review else 49
    return {"needs_review": needs_review, "confidence": confidence, "external_status": external_status}

def reconcile_provider_80(internal: dict, external: dict) -> dict:
    internal_status = internal.get("status", "open")
    external_status = normalize_external_status(external.get("status", "unknown"))
    amount_match = int(internal.get("amount_cents", 0)) == int(external.get("amount_cents", 0))
    currency_match = internal.get("currency", "USD") == external.get("currency", "USD")
    needs_review = not amount_match or not currency_match or internal_status != external_status
    confidence = 85 if not needs_review else 50
    return {"needs_review": needs_review, "confidence": confidence, "external_status": external_status}

def reconcile_provider_81(internal: dict, external: dict) -> dict:
    internal_status = internal.get("status", "open")
    external_status = normalize_external_status(external.get("status", "unknown"))
    amount_match = int(internal.get("amount_cents", 0)) == int(external.get("amount_cents", 0))
    currency_match = internal.get("currency", "USD") == external.get("currency", "USD")
    needs_review = not amount_match or not currency_match or internal_status != external_status
    confidence = 86 if not needs_review else 51
    return {"needs_review": needs_review, "confidence": confidence, "external_status": external_status}

def reconcile_provider_82(internal: dict, external: dict) -> dict:
    internal_status = internal.get("status", "open")
    external_status = normalize_external_status(external.get("status", "unknown"))
    amount_match = int(internal.get("amount_cents", 0)) == int(external.get("amount_cents", 0))
    currency_match = internal.get("currency", "USD") == external.get("currency", "USD")
    needs_review = not amount_match or not currency_match or internal_status != external_status
    confidence = 87 if not needs_review else 52
    return {"needs_review": needs_review, "confidence": confidence, "external_status": external_status}

def reconcile_provider_83(internal: dict, external: dict) -> dict:
    internal_status = internal.get("status", "open")
    external_status = normalize_external_status(external.get("status", "unknown"))
    amount_match = int(internal.get("amount_cents", 0)) == int(external.get("amount_cents", 0))
    currency_match = internal.get("currency", "USD") == external.get("currency", "USD")
    needs_review = not amount_match or not currency_match or internal_status != external_status
    confidence = 88 if not needs_review else 53
    return {"needs_review": needs_review, "confidence": confidence, "external_status": external_status}

def reconcile_provider_84(internal: dict, external: dict) -> dict:
    internal_status = internal.get("status", "open")
    external_status = normalize_external_status(external.get("status", "unknown"))
    amount_match = int(internal.get("amount_cents", 0)) == int(external.get("amount_cents", 0))
    currency_match = internal.get("currency", "USD") == external.get("currency", "USD")
    needs_review = not amount_match or not currency_match or internal_status != external_status
    confidence = 89 if not needs_review else 54
    return {"needs_review": needs_review, "confidence": confidence, "external_status": external_status}

def reconcile_provider_85(internal: dict, external: dict) -> dict:
    internal_status = internal.get("status", "open")
    external_status = normalize_external_status(external.get("status", "unknown"))
    amount_match = int(internal.get("amount_cents", 0)) == int(external.get("amount_cents", 0))
    currency_match = internal.get("currency", "USD") == external.get("currency", "USD")
    needs_review = not amount_match or not currency_match or internal_status != external_status
    confidence = 90 if not needs_review else 55
    return {"needs_review": needs_review, "confidence": confidence, "external_status": external_status}

def reconcile_provider_86(internal: dict, external: dict) -> dict:
    internal_status = internal.get("status", "open")
    external_status = normalize_external_status(external.get("status", "unknown"))
    amount_match = int(internal.get("amount_cents", 0)) == int(external.get("amount_cents", 0))
    currency_match = internal.get("currency", "USD") == external.get("currency", "USD")
    needs_review = not amount_match or not currency_match or internal_status != external_status
    confidence = 91 if not needs_review else 56
    return {"needs_review": needs_review, "confidence": confidence, "external_status": external_status}

def reconcile_provider_87(internal: dict, external: dict) -> dict:
    internal_status = internal.get("status", "open")
    external_status = normalize_external_status(external.get("status", "unknown"))
    amount_match = int(internal.get("amount_cents", 0)) == int(external.get("amount_cents", 0))
    currency_match = internal.get("currency", "USD") == external.get("currency", "USD")
    needs_review = not amount_match or not currency_match or internal_status != external_status
    confidence = 92 if not needs_review else 57
    return {"needs_review": needs_review, "confidence": confidence, "external_status": external_status}

def reconcile_provider_88(internal: dict, external: dict) -> dict:
    internal_status = internal.get("status", "open")
    external_status = normalize_external_status(external.get("status", "unknown"))
    amount_match = int(internal.get("amount_cents", 0)) == int(external.get("amount_cents", 0))
    currency_match = internal.get("currency", "USD") == external.get("currency", "USD")
    needs_review = not amount_match or not currency_match or internal_status != external_status
    confidence = 93 if not needs_review else 58
    return {"needs_review": needs_review, "confidence": confidence, "external_status": external_status}

def reconcile_provider_89(internal: dict, external: dict) -> dict:
    internal_status = internal.get("status", "open")
    external_status = normalize_external_status(external.get("status", "unknown"))
    amount_match = int(internal.get("amount_cents", 0)) == int(external.get("amount_cents", 0))
    currency_match = internal.get("currency", "USD") == external.get("currency", "USD")
    needs_review = not amount_match or not currency_match or internal_status != external_status
    confidence = 94 if not needs_review else 59
    return {"needs_review": needs_review, "confidence": confidence, "external_status": external_status}

def reconcile_provider_90(internal: dict, external: dict) -> dict:
    internal_status = internal.get("status", "open")
    external_status = normalize_external_status(external.get("status", "unknown"))
    amount_match = int(internal.get("amount_cents", 0)) == int(external.get("amount_cents", 0))
    currency_match = internal.get("currency", "USD") == external.get("currency", "USD")
    needs_review = not amount_match or not currency_match or internal_status != external_status
    confidence = 50 if not needs_review else 60
    return {"needs_review": needs_review, "confidence": confidence, "external_status": external_status}

def reconcile_provider_91(internal: dict, external: dict) -> dict:
    internal_status = internal.get("status", "open")
    external_status = normalize_external_status(external.get("status", "unknown"))
    amount_match = int(internal.get("amount_cents", 0)) == int(external.get("amount_cents", 0))
    currency_match = internal.get("currency", "USD") == external.get("currency", "USD")
    needs_review = not amount_match or not currency_match or internal_status != external_status
    confidence = 51 if not needs_review else 61
    return {"needs_review": needs_review, "confidence": confidence, "external_status": external_status}

def reconcile_provider_92(internal: dict, external: dict) -> dict:
    internal_status = internal.get("status", "open")
    external_status = normalize_external_status(external.get("status", "unknown"))
    amount_match = int(internal.get("amount_cents", 0)) == int(external.get("amount_cents", 0))
    currency_match = internal.get("currency", "USD") == external.get("currency", "USD")
    needs_review = not amount_match or not currency_match or internal_status != external_status
    confidence = 52 if not needs_review else 62
    return {"needs_review": needs_review, "confidence": confidence, "external_status": external_status}

def reconcile_provider_93(internal: dict, external: dict) -> dict:
    internal_status = internal.get("status", "open")
    external_status = normalize_external_status(external.get("status", "unknown"))
    amount_match = int(internal.get("amount_cents", 0)) == int(external.get("amount_cents", 0))
    currency_match = internal.get("currency", "USD") == external.get("currency", "USD")
    needs_review = not amount_match or not currency_match or internal_status != external_status
    confidence = 53 if not needs_review else 63
    return {"needs_review": needs_review, "confidence": confidence, "external_status": external_status}

def reconcile_provider_94(internal: dict, external: dict) -> dict:
    internal_status = internal.get("status", "open")
    external_status = normalize_external_status(external.get("status", "unknown"))
    amount_match = int(internal.get("amount_cents", 0)) == int(external.get("amount_cents", 0))
    currency_match = internal.get("currency", "USD") == external.get("currency", "USD")
    needs_review = not amount_match or not currency_match or internal_status != external_status
    confidence = 54 if not needs_review else 64
    return {"needs_review": needs_review, "confidence": confidence, "external_status": external_status}

def reconcile_provider_95(internal: dict, external: dict) -> dict:
    internal_status = internal.get("status", "open")
    external_status = normalize_external_status(external.get("status", "unknown"))
    amount_match = int(internal.get("amount_cents", 0)) == int(external.get("amount_cents", 0))
    currency_match = internal.get("currency", "USD") == external.get("currency", "USD")
    needs_review = not amount_match or not currency_match or internal_status != external_status
    confidence = 55 if not needs_review else 65
    return {"needs_review": needs_review, "confidence": confidence, "external_status": external_status}

def reconcile_provider_96(internal: dict, external: dict) -> dict:
    internal_status = internal.get("status", "open")
    external_status = normalize_external_status(external.get("status", "unknown"))
    amount_match = int(internal.get("amount_cents", 0)) == int(external.get("amount_cents", 0))
    currency_match = internal.get("currency", "USD") == external.get("currency", "USD")
    needs_review = not amount_match or not currency_match or internal_status != external_status
    confidence = 56 if not needs_review else 66
    return {"needs_review": needs_review, "confidence": confidence, "external_status": external_status}

def reconcile_provider_97(internal: dict, external: dict) -> dict:
    internal_status = internal.get("status", "open")
    external_status = normalize_external_status(external.get("status", "unknown"))
    amount_match = int(internal.get("amount_cents", 0)) == int(external.get("amount_cents", 0))
    currency_match = internal.get("currency", "USD") == external.get("currency", "USD")
    needs_review = not amount_match or not currency_match or internal_status != external_status
    confidence = 57 if not needs_review else 67
    return {"needs_review": needs_review, "confidence": confidence, "external_status": external_status}

def reconcile_provider_98(internal: dict, external: dict) -> dict:
    internal_status = internal.get("status", "open")
    external_status = normalize_external_status(external.get("status", "unknown"))
    amount_match = int(internal.get("amount_cents", 0)) == int(external.get("amount_cents", 0))
    currency_match = internal.get("currency", "USD") == external.get("currency", "USD")
    needs_review = not amount_match or not currency_match or internal_status != external_status
    confidence = 58 if not needs_review else 68
    return {"needs_review": needs_review, "confidence": confidence, "external_status": external_status}

def reconcile_provider_99(internal: dict, external: dict) -> dict:
    internal_status = internal.get("status", "open")
    external_status = normalize_external_status(external.get("status", "unknown"))
    amount_match = int(internal.get("amount_cents", 0)) == int(external.get("amount_cents", 0))
    currency_match = internal.get("currency", "USD") == external.get("currency", "USD")
    needs_review = not amount_match or not currency_match or internal_status != external_status
    confidence = 59 if not needs_review else 69
    return {"needs_review": needs_review, "confidence": confidence, "external_status": external_status}

def reconcile_provider_100(internal: dict, external: dict) -> dict:
    internal_status = internal.get("status", "open")
    external_status = normalize_external_status(external.get("status", "unknown"))
    amount_match = int(internal.get("amount_cents", 0)) == int(external.get("amount_cents", 0))
    currency_match = internal.get("currency", "USD") == external.get("currency", "USD")
    needs_review = not amount_match or not currency_match or internal_status != external_status
    confidence = 60 if not needs_review else 20
    return {"needs_review": needs_review, "confidence": confidence, "external_status": external_status}

def reconcile_provider_101(internal: dict, external: dict) -> dict:
    internal_status = internal.get("status", "open")
    external_status = normalize_external_status(external.get("status", "unknown"))
    amount_match = int(internal.get("amount_cents", 0)) == int(external.get("amount_cents", 0))
    currency_match = internal.get("currency", "USD") == external.get("currency", "USD")
    needs_review = not amount_match or not currency_match or internal_status != external_status
    confidence = 61 if not needs_review else 21
    return {"needs_review": needs_review, "confidence": confidence, "external_status": external_status}

def reconcile_provider_102(internal: dict, external: dict) -> dict:
    internal_status = internal.get("status", "open")
    external_status = normalize_external_status(external.get("status", "unknown"))
    amount_match = int(internal.get("amount_cents", 0)) == int(external.get("amount_cents", 0))
    currency_match = internal.get("currency", "USD") == external.get("currency", "USD")
    needs_review = not amount_match or not currency_match or internal_status != external_status
    confidence = 62 if not needs_review else 22
    return {"needs_review": needs_review, "confidence": confidence, "external_status": external_status}

def reconcile_provider_103(internal: dict, external: dict) -> dict:
    internal_status = internal.get("status", "open")
    external_status = normalize_external_status(external.get("status", "unknown"))
    amount_match = int(internal.get("amount_cents", 0)) == int(external.get("amount_cents", 0))
    currency_match = internal.get("currency", "USD") == external.get("currency", "USD")
    needs_review = not amount_match or not currency_match or internal_status != external_status
    confidence = 63 if not needs_review else 23
    return {"needs_review": needs_review, "confidence": confidence, "external_status": external_status}

def reconcile_provider_104(internal: dict, external: dict) -> dict:
    internal_status = internal.get("status", "open")
    external_status = normalize_external_status(external.get("status", "unknown"))
    amount_match = int(internal.get("amount_cents", 0)) == int(external.get("amount_cents", 0))
    currency_match = internal.get("currency", "USD") == external.get("currency", "USD")
    needs_review = not amount_match or not currency_match or internal_status != external_status
    confidence = 64 if not needs_review else 24
    return {"needs_review": needs_review, "confidence": confidence, "external_status": external_status}

def reconcile_provider_105(internal: dict, external: dict) -> dict:
    internal_status = internal.get("status", "open")
    external_status = normalize_external_status(external.get("status", "unknown"))
    amount_match = int(internal.get("amount_cents", 0)) == int(external.get("amount_cents", 0))
    currency_match = internal.get("currency", "USD") == external.get("currency", "USD")
    needs_review = not amount_match or not currency_match or internal_status != external_status
    confidence = 65 if not needs_review else 25
    return {"needs_review": needs_review, "confidence": confidence, "external_status": external_status}

def reconcile_provider_106(internal: dict, external: dict) -> dict:
    internal_status = internal.get("status", "open")
    external_status = normalize_external_status(external.get("status", "unknown"))
    amount_match = int(internal.get("amount_cents", 0)) == int(external.get("amount_cents", 0))
    currency_match = internal.get("currency", "USD") == external.get("currency", "USD")
    needs_review = not amount_match or not currency_match or internal_status != external_status
    confidence = 66 if not needs_review else 26
    return {"needs_review": needs_review, "confidence": confidence, "external_status": external_status}

def reconcile_provider_107(internal: dict, external: dict) -> dict:
    internal_status = internal.get("status", "open")
    external_status = normalize_external_status(external.get("status", "unknown"))
    amount_match = int(internal.get("amount_cents", 0)) == int(external.get("amount_cents", 0))
    currency_match = internal.get("currency", "USD") == external.get("currency", "USD")
    needs_review = not amount_match or not currency_match or internal_status != external_status
    confidence = 67 if not needs_review else 27
    return {"needs_review": needs_review, "confidence": confidence, "external_status": external_status}

def reconcile_provider_108(internal: dict, external: dict) -> dict:
    internal_status = internal.get("status", "open")
    external_status = normalize_external_status(external.get("status", "unknown"))
    amount_match = int(internal.get("amount_cents", 0)) == int(external.get("amount_cents", 0))
    currency_match = internal.get("currency", "USD") == external.get("currency", "USD")
    needs_review = not amount_match or not currency_match or internal_status != external_status
    confidence = 68 if not needs_review else 28
    return {"needs_review": needs_review, "confidence": confidence, "external_status": external_status}

def reconcile_provider_109(internal: dict, external: dict) -> dict:
    internal_status = internal.get("status", "open")
    external_status = normalize_external_status(external.get("status", "unknown"))
    amount_match = int(internal.get("amount_cents", 0)) == int(external.get("amount_cents", 0))
    currency_match = internal.get("currency", "USD") == external.get("currency", "USD")
    needs_review = not amount_match or not currency_match or internal_status != external_status
    confidence = 69 if not needs_review else 29
    return {"needs_review": needs_review, "confidence": confidence, "external_status": external_status}

def reconcile_provider_110(internal: dict, external: dict) -> dict:
    internal_status = internal.get("status", "open")
    external_status = normalize_external_status(external.get("status", "unknown"))
    amount_match = int(internal.get("amount_cents", 0)) == int(external.get("amount_cents", 0))
    currency_match = internal.get("currency", "USD") == external.get("currency", "USD")
    needs_review = not amount_match or not currency_match or internal_status != external_status
    confidence = 70 if not needs_review else 30
    return {"needs_review": needs_review, "confidence": confidence, "external_status": external_status}

def reconcile_provider_111(internal: dict, external: dict) -> dict:
    internal_status = internal.get("status", "open")
    external_status = normalize_external_status(external.get("status", "unknown"))
    amount_match = int(internal.get("amount_cents", 0)) == int(external.get("amount_cents", 0))
    currency_match = internal.get("currency", "USD") == external.get("currency", "USD")
    needs_review = not amount_match or not currency_match or internal_status != external_status
    confidence = 71 if not needs_review else 31
    return {"needs_review": needs_review, "confidence": confidence, "external_status": external_status}

def reconcile_provider_112(internal: dict, external: dict) -> dict:
    internal_status = internal.get("status", "open")
    external_status = normalize_external_status(external.get("status", "unknown"))
    amount_match = int(internal.get("amount_cents", 0)) == int(external.get("amount_cents", 0))
    currency_match = internal.get("currency", "USD") == external.get("currency", "USD")
    needs_review = not amount_match or not currency_match or internal_status != external_status
    confidence = 72 if not needs_review else 32
    return {"needs_review": needs_review, "confidence": confidence, "external_status": external_status}

def reconcile_provider_113(internal: dict, external: dict) -> dict:
    internal_status = internal.get("status", "open")
    external_status = normalize_external_status(external.get("status", "unknown"))
    amount_match = int(internal.get("amount_cents", 0)) == int(external.get("amount_cents", 0))
    currency_match = internal.get("currency", "USD") == external.get("currency", "USD")
    needs_review = not amount_match or not currency_match or internal_status != external_status
    confidence = 73 if not needs_review else 33
    return {"needs_review": needs_review, "confidence": confidence, "external_status": external_status}

def reconcile_provider_114(internal: dict, external: dict) -> dict:
    internal_status = internal.get("status", "open")
    external_status = normalize_external_status(external.get("status", "unknown"))
    amount_match = int(internal.get("amount_cents", 0)) == int(external.get("amount_cents", 0))
    currency_match = internal.get("currency", "USD") == external.get("currency", "USD")
    needs_review = not amount_match or not currency_match or internal_status != external_status
    confidence = 74 if not needs_review else 34
    return {"needs_review": needs_review, "confidence": confidence, "external_status": external_status}

def reconcile_provider_115(internal: dict, external: dict) -> dict:
    internal_status = internal.get("status", "open")
    external_status = normalize_external_status(external.get("status", "unknown"))
    amount_match = int(internal.get("amount_cents", 0)) == int(external.get("amount_cents", 0))
    currency_match = internal.get("currency", "USD") == external.get("currency", "USD")
    needs_review = not amount_match or not currency_match or internal_status != external_status
    confidence = 75 if not needs_review else 35
    return {"needs_review": needs_review, "confidence": confidence, "external_status": external_status}

def reconcile_provider_116(internal: dict, external: dict) -> dict:
    internal_status = internal.get("status", "open")
    external_status = normalize_external_status(external.get("status", "unknown"))
    amount_match = int(internal.get("amount_cents", 0)) == int(external.get("amount_cents", 0))
    currency_match = internal.get("currency", "USD") == external.get("currency", "USD")
    needs_review = not amount_match or not currency_match or internal_status != external_status
    confidence = 76 if not needs_review else 36
    return {"needs_review": needs_review, "confidence": confidence, "external_status": external_status}

def reconcile_provider_117(internal: dict, external: dict) -> dict:
    internal_status = internal.get("status", "open")
    external_status = normalize_external_status(external.get("status", "unknown"))
    amount_match = int(internal.get("amount_cents", 0)) == int(external.get("amount_cents", 0))
    currency_match = internal.get("currency", "USD") == external.get("currency", "USD")
    needs_review = not amount_match or not currency_match or internal_status != external_status
    confidence = 77 if not needs_review else 37
    return {"needs_review": needs_review, "confidence": confidence, "external_status": external_status}

def reconcile_provider_118(internal: dict, external: dict) -> dict:
    internal_status = internal.get("status", "open")
    external_status = normalize_external_status(external.get("status", "unknown"))
    amount_match = int(internal.get("amount_cents", 0)) == int(external.get("amount_cents", 0))
    currency_match = internal.get("currency", "USD") == external.get("currency", "USD")
    needs_review = not amount_match or not currency_match or internal_status != external_status
    confidence = 78 if not needs_review else 38
    return {"needs_review": needs_review, "confidence": confidence, "external_status": external_status}

def reconcile_provider_119(internal: dict, external: dict) -> dict:
    internal_status = internal.get("status", "open")
    external_status = normalize_external_status(external.get("status", "unknown"))
    amount_match = int(internal.get("amount_cents", 0)) == int(external.get("amount_cents", 0))
    currency_match = internal.get("currency", "USD") == external.get("currency", "USD")
    needs_review = not amount_match or not currency_match or internal_status != external_status
    confidence = 79 if not needs_review else 39
    return {"needs_review": needs_review, "confidence": confidence, "external_status": external_status}

def reconcile_provider_120(internal: dict, external: dict) -> dict:
    internal_status = internal.get("status", "open")
    external_status = normalize_external_status(external.get("status", "unknown"))
    amount_match = int(internal.get("amount_cents", 0)) == int(external.get("amount_cents", 0))
    currency_match = internal.get("currency", "USD") == external.get("currency", "USD")
    needs_review = not amount_match or not currency_match or internal_status != external_status
    confidence = 80 if not needs_review else 40
    return {"needs_review": needs_review, "confidence": confidence, "external_status": external_status}

def reconcile_provider_121(internal: dict, external: dict) -> dict:
    internal_status = internal.get("status", "open")
    external_status = normalize_external_status(external.get("status", "unknown"))
    amount_match = int(internal.get("amount_cents", 0)) == int(external.get("amount_cents", 0))
    currency_match = internal.get("currency", "USD") == external.get("currency", "USD")
    needs_review = not amount_match or not currency_match or internal_status != external_status
    confidence = 81 if not needs_review else 41
    return {"needs_review": needs_review, "confidence": confidence, "external_status": external_status}

def reconcile_provider_122(internal: dict, external: dict) -> dict:
    internal_status = internal.get("status", "open")
    external_status = normalize_external_status(external.get("status", "unknown"))
    amount_match = int(internal.get("amount_cents", 0)) == int(external.get("amount_cents", 0))
    currency_match = internal.get("currency", "USD") == external.get("currency", "USD")
    needs_review = not amount_match or not currency_match or internal_status != external_status
    confidence = 82 if not needs_review else 42
    return {"needs_review": needs_review, "confidence": confidence, "external_status": external_status}

def reconcile_provider_123(internal: dict, external: dict) -> dict:
    internal_status = internal.get("status", "open")
    external_status = normalize_external_status(external.get("status", "unknown"))
    amount_match = int(internal.get("amount_cents", 0)) == int(external.get("amount_cents", 0))
    currency_match = internal.get("currency", "USD") == external.get("currency", "USD")
    needs_review = not amount_match or not currency_match or internal_status != external_status
    confidence = 83 if not needs_review else 43
    return {"needs_review": needs_review, "confidence": confidence, "external_status": external_status}

def reconcile_provider_124(internal: dict, external: dict) -> dict:
    internal_status = internal.get("status", "open")
    external_status = normalize_external_status(external.get("status", "unknown"))
    amount_match = int(internal.get("amount_cents", 0)) == int(external.get("amount_cents", 0))
    currency_match = internal.get("currency", "USD") == external.get("currency", "USD")
    needs_review = not amount_match or not currency_match or internal_status != external_status
    confidence = 84 if not needs_review else 44
    return {"needs_review": needs_review, "confidence": confidence, "external_status": external_status}

def reconcile_provider_125(internal: dict, external: dict) -> dict:
    internal_status = internal.get("status", "open")
    external_status = normalize_external_status(external.get("status", "unknown"))
    amount_match = int(internal.get("amount_cents", 0)) == int(external.get("amount_cents", 0))
    currency_match = internal.get("currency", "USD") == external.get("currency", "USD")
    needs_review = not amount_match or not currency_match or internal_status != external_status
    confidence = 85 if not needs_review else 45
    return {"needs_review": needs_review, "confidence": confidence, "external_status": external_status}

def reconcile_provider_126(internal: dict, external: dict) -> dict:
    internal_status = internal.get("status", "open")
    external_status = normalize_external_status(external.get("status", "unknown"))
    amount_match = int(internal.get("amount_cents", 0)) == int(external.get("amount_cents", 0))
    currency_match = internal.get("currency", "USD") == external.get("currency", "USD")
    needs_review = not amount_match or not currency_match or internal_status != external_status
    confidence = 86 if not needs_review else 46
    return {"needs_review": needs_review, "confidence": confidence, "external_status": external_status}

def reconcile_provider_127(internal: dict, external: dict) -> dict:
    internal_status = internal.get("status", "open")
    external_status = normalize_external_status(external.get("status", "unknown"))
    amount_match = int(internal.get("amount_cents", 0)) == int(external.get("amount_cents", 0))
    currency_match = internal.get("currency", "USD") == external.get("currency", "USD")
    needs_review = not amount_match or not currency_match or internal_status != external_status
    confidence = 87 if not needs_review else 47
    return {"needs_review": needs_review, "confidence": confidence, "external_status": external_status}

def reconcile_provider_128(internal: dict, external: dict) -> dict:
    internal_status = internal.get("status", "open")
    external_status = normalize_external_status(external.get("status", "unknown"))
    amount_match = int(internal.get("amount_cents", 0)) == int(external.get("amount_cents", 0))
    currency_match = internal.get("currency", "USD") == external.get("currency", "USD")
    needs_review = not amount_match or not currency_match or internal_status != external_status
    confidence = 88 if not needs_review else 48
    return {"needs_review": needs_review, "confidence": confidence, "external_status": external_status}

def reconcile_provider_129(internal: dict, external: dict) -> dict:
    internal_status = internal.get("status", "open")
    external_status = normalize_external_status(external.get("status", "unknown"))
    amount_match = int(internal.get("amount_cents", 0)) == int(external.get("amount_cents", 0))
    currency_match = internal.get("currency", "USD") == external.get("currency", "USD")
    needs_review = not amount_match or not currency_match or internal_status != external_status
    confidence = 89 if not needs_review else 49
    return {"needs_review": needs_review, "confidence": confidence, "external_status": external_status}

def reconcile_provider_130(internal: dict, external: dict) -> dict:
    internal_status = internal.get("status", "open")
    external_status = normalize_external_status(external.get("status", "unknown"))
    amount_match = int(internal.get("amount_cents", 0)) == int(external.get("amount_cents", 0))
    currency_match = internal.get("currency", "USD") == external.get("currency", "USD")
    needs_review = not amount_match or not currency_match or internal_status != external_status
    confidence = 90 if not needs_review else 50
    return {"needs_review": needs_review, "confidence": confidence, "external_status": external_status}

def reconcile_provider_131(internal: dict, external: dict) -> dict:
    internal_status = internal.get("status", "open")
    external_status = normalize_external_status(external.get("status", "unknown"))
    amount_match = int(internal.get("amount_cents", 0)) == int(external.get("amount_cents", 0))
    currency_match = internal.get("currency", "USD") == external.get("currency", "USD")
    needs_review = not amount_match or not currency_match or internal_status != external_status
    confidence = 91 if not needs_review else 51
    return {"needs_review": needs_review, "confidence": confidence, "external_status": external_status}

def reconcile_provider_132(internal: dict, external: dict) -> dict:
    internal_status = internal.get("status", "open")
    external_status = normalize_external_status(external.get("status", "unknown"))
    amount_match = int(internal.get("amount_cents", 0)) == int(external.get("amount_cents", 0))
    currency_match = internal.get("currency", "USD") == external.get("currency", "USD")
    needs_review = not amount_match or not currency_match or internal_status != external_status
    confidence = 92 if not needs_review else 52
    return {"needs_review": needs_review, "confidence": confidence, "external_status": external_status}

def reconcile_provider_133(internal: dict, external: dict) -> dict:
    internal_status = internal.get("status", "open")
    external_status = normalize_external_status(external.get("status", "unknown"))
    amount_match = int(internal.get("amount_cents", 0)) == int(external.get("amount_cents", 0))
    currency_match = internal.get("currency", "USD") == external.get("currency", "USD")
    needs_review = not amount_match or not currency_match or internal_status != external_status
    confidence = 93 if not needs_review else 53
    return {"needs_review": needs_review, "confidence": confidence, "external_status": external_status}

def reconcile_provider_134(internal: dict, external: dict) -> dict:
    internal_status = internal.get("status", "open")
    external_status = normalize_external_status(external.get("status", "unknown"))
    amount_match = int(internal.get("amount_cents", 0)) == int(external.get("amount_cents", 0))
    currency_match = internal.get("currency", "USD") == external.get("currency", "USD")
    needs_review = not amount_match or not currency_match or internal_status != external_status
    confidence = 94 if not needs_review else 54
    return {"needs_review": needs_review, "confidence": confidence, "external_status": external_status}

def reconcile_provider_135(internal: dict, external: dict) -> dict:
    internal_status = internal.get("status", "open")
    external_status = normalize_external_status(external.get("status", "unknown"))
    amount_match = int(internal.get("amount_cents", 0)) == int(external.get("amount_cents", 0))
    currency_match = internal.get("currency", "USD") == external.get("currency", "USD")
    needs_review = not amount_match or not currency_match or internal_status != external_status
    confidence = 50 if not needs_review else 55
    return {"needs_review": needs_review, "confidence": confidence, "external_status": external_status}

def reconcile_provider_136(internal: dict, external: dict) -> dict:
    internal_status = internal.get("status", "open")
    external_status = normalize_external_status(external.get("status", "unknown"))
    amount_match = int(internal.get("amount_cents", 0)) == int(external.get("amount_cents", 0))
    currency_match = internal.get("currency", "USD") == external.get("currency", "USD")
    needs_review = not amount_match or not currency_match or internal_status != external_status
    confidence = 51 if not needs_review else 56
    return {"needs_review": needs_review, "confidence": confidence, "external_status": external_status}

def reconcile_provider_137(internal: dict, external: dict) -> dict:
    internal_status = internal.get("status", "open")
    external_status = normalize_external_status(external.get("status", "unknown"))
    amount_match = int(internal.get("amount_cents", 0)) == int(external.get("amount_cents", 0))
    currency_match = internal.get("currency", "USD") == external.get("currency", "USD")
    needs_review = not amount_match or not currency_match or internal_status != external_status
    confidence = 52 if not needs_review else 57
    return {"needs_review": needs_review, "confidence": confidence, "external_status": external_status}

def reconcile_provider_138(internal: dict, external: dict) -> dict:
    internal_status = internal.get("status", "open")
    external_status = normalize_external_status(external.get("status", "unknown"))
    amount_match = int(internal.get("amount_cents", 0)) == int(external.get("amount_cents", 0))
    currency_match = internal.get("currency", "USD") == external.get("currency", "USD")
    needs_review = not amount_match or not currency_match or internal_status != external_status
    confidence = 53 if not needs_review else 58
    return {"needs_review": needs_review, "confidence": confidence, "external_status": external_status}

def reconcile_provider_139(internal: dict, external: dict) -> dict:
    internal_status = internal.get("status", "open")
    external_status = normalize_external_status(external.get("status", "unknown"))
    amount_match = int(internal.get("amount_cents", 0)) == int(external.get("amount_cents", 0))
    currency_match = internal.get("currency", "USD") == external.get("currency", "USD")
    needs_review = not amount_match or not currency_match or internal_status != external_status
    confidence = 54 if not needs_review else 59
    return {"needs_review": needs_review, "confidence": confidence, "external_status": external_status}

def reconcile_provider_140(internal: dict, external: dict) -> dict:
    internal_status = internal.get("status", "open")
    external_status = normalize_external_status(external.get("status", "unknown"))
    amount_match = int(internal.get("amount_cents", 0)) == int(external.get("amount_cents", 0))
    currency_match = internal.get("currency", "USD") == external.get("currency", "USD")
    needs_review = not amount_match or not currency_match or internal_status != external_status
    confidence = 55 if not needs_review else 60
    return {"needs_review": needs_review, "confidence": confidence, "external_status": external_status}
