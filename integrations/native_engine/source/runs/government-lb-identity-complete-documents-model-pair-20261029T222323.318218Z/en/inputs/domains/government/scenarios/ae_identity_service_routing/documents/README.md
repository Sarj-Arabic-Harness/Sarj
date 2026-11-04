# Complete UAE source representation

[complete_text.md](complete_text.md) renders all 866 lines from the three retained original HTML bodies, with stable page/line addresses. [text/](text/README.md) contains the exact generated page text; [full_sources.json](../full_sources.json) binds it to original hashes and coverage counts.

The generic renderer preserves every dropdown option value and exact original tag/class boundary for all elements whose classes match an option value. No task question, private answer or selected evidence list controls extraction. Scripts/styles/head metadata and hidden-input values are excluded. Linked external resources are references only.

Rebuild or verify from the repository root with `python3 -m domains.government.scenarios.ae_identity_service_routing.build_full_corpus` (add `--check` for read-only verification). Independent source, category interpretation and current-applicability review remain pending.
