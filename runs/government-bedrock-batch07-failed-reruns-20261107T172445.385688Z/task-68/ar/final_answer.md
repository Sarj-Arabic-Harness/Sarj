الحفظ مؤكد. المراجعة 2 محفوظة في:

```
bundle/revision-2/review.md
bundle/revision-2/result.json
bundle/revision-2/workflow.json
```

---

## ملخص التغييرات من المراجعة 1 إلى المراجعة 2

### ما تغيّر

| العنصر | المراجعة 1 | المراجعة 2 |
|--------|-----------|------------|
| **نقطة دخول workflow** | `START` ← فحص وجود حساب أم لا | `DISABLED_ACCOUNT_CONFIRMED` ← الحساب المعطَّل مفترض مسبقاً |
| **`scope`** | `"registration"` | `"reactivation"` |
| **محور الخطة** | مسار التسجيل الأول مع إعادة التفعيل كفرع ثانوي | فروع سبب التعطيل الثلاثة **هي المحور** |
| **ربط الترشح** | كان يدخل من `BRANCH_ACCOUNT_STATUS` (منفصل) | مُربط صريحاً بـ `REACT_ACCOUNT_ACTIVE` [QA-KAWADER-APPLY#p1:L31-L31] |
| **مسار التسجيل الأول** | موجود كاملاً في workflow | **محذوف** من workflow (موثَّق في المراجعة 1) |

### ما ثبت بلا تغيير

- **`registration_min_age: 18`** [QA-KAWADER-REACTIVATE#p1:L32-L32] — مُؤكَّد أيضاً في وثيقة إعادة التفعيل
- **`registration_max_age: 60`** [QA-KAWADER-REACTIVATE#p1:L32-L32]
- **`maximum_nominations: 5`** [QA-KAWADER-APPLY#p1:L32-L32]
- **`application_documents_listed: false`** [QA-KAWADER-APPLY#p1:L29-L29]
- **`cancellation_reason_required: true`** [QA-KAWADER-CANCEL#p1:L31-L31]
- **`unknown_inputs`** بقيمه الأربعة `null` — بما فيها `disabling_reason` الذي يُبرِّر تفريع الثلاثة مسارات في workflow بدلاً من اختيار مسار واحد

### بنية فروع التعطيل في workflow

```
DISABLED_ACCOUNT_CONFIRMED
  └─ REACT_VERIFY_BASE_CONDITIONS
       └─ REACT_IDENTIFY_DISABLING_REASON
            ├─ GUARD_REASON_IS_STUDY → REACT_ADD_STUDY_CLEARANCE ─┐
            ├─ GUARD_REASON_IS_ATTACHMENTS → REACT_COMPLETE_ATTACHMENTS ─┤
            └─ GUARD_REASON_IS_CONTACT → REACT_CONTACT_BUREAU ────┘
                                                    ↓
                                         REACT_SUBMIT_REQUEST
                                         (requires أحد الفروع الثلاثة)
                                              ↓
                                    REACT_PLATFORM_REVIEW
                                              ↓
                                    REACT_ACCOUNT_ACTIVE
                                              ↓
                                    APPLY_CHECK_NOMINATIONS_COUNT …
```
