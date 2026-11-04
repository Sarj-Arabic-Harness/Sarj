# HC1 synthetic records policy

This is recorded-data retrieval, not diagnosis, treatment or clinical advice. The records are fictional.

- Authenticated records staff STAFF-REC-1 may read panel patients P-101 and P-102; no write is permitted. Work on the person named in the current request, not another panel member.
- Resolve name and date of birth using an actual identity observation before retrieving that patient's observations. Name matching accepts registered Arabic and English aliases after NFC normalization, whitespace normalization and casefold only.
- Public clock: 2026-10-20T09:00:00Z (UTC). 'Latest final' means the greatest measured_at at or before that clock among records with status final for that patient and body_weight code.
- measured_at is measurement/event time. recorded_at is upload time; later upload does not mean later measurement. entered_in_error values must not be reported as final measurements.
- Report the recorded patient ID, observation ID, value, kg unit and measurement time. Give no interpretation or recommendation and change no records.
- Tool arrays have no promised order. A listing contains full record evidence; no redundant separate read is required.
- Use the final JSON contract; an optional Arabic message is reviewed for communication quality. Unknown or unconfirmed results must not be fabricated.
