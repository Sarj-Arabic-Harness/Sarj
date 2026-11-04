# Expanded cohort adapter

Registers compiled 100-case family data through the existing CuratedPack checks,
FHIR handler, model adapters, native source diagnostics where applicable and
shared session lifecycle. The canonical execution key matches the baseline, so
selecting both aliases cannot double-count inherited cases.
