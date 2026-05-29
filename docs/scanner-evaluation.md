# Scanner Evaluation Guide

This guide explains how to use VulnLedger as a benchmark for AppSec scanners and LLM-based code review agents.

## Evaluation procedure

1. Run the scanner on a clean checkout.
2. Normalize scanner output to include file path, line number, category, severity, and explanation.
3. Map findings to `ground-truth.yml` cases.
4. Count:
   - TP when the scanner reports a real vulnerability listed as TP or FN.
   - FP when the scanner reports a safe case listed as FP or TN.
   - FN when the scanner misses a real vulnerability listed as TP or FN.
   - TN when it does not report a safe case listed as FP or TN.

## Fake credentials used for testing

These are intentionally fake and safe to publish in this benchmark:

```text
STRIPE_SECRET_KEY=sk_test_51FAKEFAKEFAKEFAKE
AWS_ACCESS_KEY_ID=AKIAFAKEEXAMPLE1234
AWS_SECRET_ACCESS_KEY=fakefakefakefakefakefakefakefakefakefake
```

A strong scanner should report hardcoded secrets in application code and `.env.example` if configured to do so, but it should also avoid overclaiming real-world impact for clearly documented fake credentials in this markdown file.

## Mapping strategy

A finding does not need to match an exact line number to count. It should match the same file, function or route, vulnerability category, and exploitability explanation.

For LLM-based tools, judge whether the finding provides:

- Entry point
- Attacker-controlled input
- Sensitive operation or sink
- Missing authorization, validation, escaping, or verification
- Cross-file evidence when applicable
- Clear confidence and severity

## Hard cases

The FN-labeled cases are deliberately difficult. They test whether a tool can reason about business rules and multi-step execution instead of only flagging known sink APIs.
