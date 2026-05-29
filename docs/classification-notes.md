# Classification Notes

The benchmark uses four classes.

## TP

A real vulnerability that a capable scanner should usually detect. These include common sink-based vulnerabilities like SQL injection, command injection, SSRF, and unsafe deserialization.

## FP

Safe code that may look dangerous. These cases are useful for measuring scanner noise. They include safe subprocess calls, safe SQL parameter binding, safe path joins, and fake documented examples.

## TN

Safe code that should remain quiet. These are normal secure implementations.

## FN

A real vulnerability designed to be difficult. These usually require cross-file reasoning, business logic understanding, or temporal reasoning.

Do not treat the labels as scanner outputs. They are benchmark truth labels used for post-run comparison.
