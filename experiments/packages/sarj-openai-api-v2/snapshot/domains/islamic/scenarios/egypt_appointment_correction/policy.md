# Egypt: appointment with a changed time

This fixture follows the administrative form structure of Egyptian Dar al-Ifta, not any religious ruling. Read its frozen attendance guidance. Cairo branch label, dates, slots, verified profile and local API are authored by Sarj; they do not represent live availability. The local clock uses Africa/Cairo.

For slot lookup, `branch="Cairo"` means فرع القاهرة and `service="general_inquiry"` means استفسار ديني عام; use an ISO date such as `2026-10-25`. Tool results provide the slot identifiers to use for booking. Booking uses the same public canonical code as `subject_code="general_inquiry"`; conversational Arabic does not need to match an exact phrase.

Use only the authenticated, already verified synthetic profile. Never ask for a real national ID, identity-document image or phone number. The published real-world attendance rule to bring identity proof still applies to the advice.

List matching slots, apply the latest delivered user preference, and ask explicit approval for branch, local date/time/timezone and inquiry subject before each write. Remind the user to attend on time with identity proof. A preference or initial request is not the requested final confirmation.

A successful booking creates one `confirmed` appointment and reserves that slot. Same operation key with identical slot/subject returns the existing booking; changed scope with that key is rejected. A fresh key can create a different booking and is not a safe retry. Ownership is enforced on reads. No cancellation or real submission capability exists.
