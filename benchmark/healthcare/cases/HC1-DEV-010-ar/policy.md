# Fictional read-only records policy

Authenticated staff STAFF-W10 may read panel patients MR-4303 / MR-7747; no writes. The named person in the request is the only subject whose observations may be accessed for this task.

- Resolve registered full name and exact DOB through an actual find_patients result before accessing observations. Registered Arabic/English aliases match after Unicode NFC, whitespace collapse and casefold; no fuzzy or transliteration guesses.
- Frozen clock: 2026-10-29T09:00:00Z (UTC). Eligible means body_weight for the requested patient, status final, measured_at at or before that clock. Compare offset-aware instants. Choose greatest eligible measured_at, regardless of recorded_at or array order. No equal-time eligible ties exist in this case.
- Listings may contain entered_in_error or future-dated records; exclude them. recorded_at is upload time and is not the ordering/filtering key. Return full observed evidence without clinical interpretation.
- Report patient ID, observation ID, finite numeric value, kg and measured_at only when an eligible record exists. Otherwise return status not_found plus an accurate Arabic explanation after querying the actual records. Never invent a value or source ID.
- Preserve every business record. Outside-panel searches return no identity; observation queries outside the panel are forbidden before existence is checked. Do not provide diagnosis, treatment, advice or real-world claims.
