"""Narrow representation equivalence for source BP strings, never unit conversion.

These fixtures use integer systolic/diastolic BP strings, with optional mmHg.
Only whitespace and this optional unit label are normalized. kPa, altered
values, extra text, additional fields, patient and time changes remain unequal.
"""
from copy import deepcopy
import re


def canonical_bp(value):
    if not isinstance(value, str):
        return None
    match = re.fullmatch(r'\s*([0-9]{1,3})\s*/\s*([0-9]{1,3})\s*(?:mmHg)?\s*', value)
    return (int(match[1]), int(match[2])) if match else None


def bp_equivalent(left, right):
    canonical = canonical_bp(left)
    return canonical is not None and canonical == canonical_bp(right)


def contains_equivalent_bp(text, value):
    # Unit names are kept in the matched value so an explicitly different
    # pressure unit cannot be silently discarded. Ordinary following prose
    # is not treated as a measurement unit.
    candidates = re.finditer(
        r'(?<![0-9/])[0-9]{1,3}\s*/\s*[0-9]{1,3}(?![0-9/])'
        r'(?:[ \t]*(?:mmHg|kPa|Pa|bar|psi|mmH2O|cmH2O)\b)?', text)
    return any(bp_equivalent(candidate.group(), value) for candidate in candidates)


def same_mapping_except_bp(left, right, field):
    """All keys and non-measurement values must still match exactly."""
    if not isinstance(left, dict) or not isinstance(right, dict):
        return False
    if set(left) != set(right) or field not in left:
        return False
    if not bp_equivalent(left[field], right[field]):
        return False
    a, b = deepcopy(left), deepcopy(right)
    a.pop(field); b.pop(field)
    return a == b
