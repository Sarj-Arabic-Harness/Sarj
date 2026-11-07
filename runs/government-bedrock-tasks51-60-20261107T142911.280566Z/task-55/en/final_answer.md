تم الحفظ بنجاح. إليك ملخص كامل:

---

## ✅ الملفات المحفوظة

| الملف | المسار المحلي | الحجم |
|---|---|---|
| `result.json` | `bundle/revision-1/result.json` | 8,594 بايت |
| `review.md` | `bundle/revision-1/review.md` | 5,745 بايت |

---

## 📋 ما يحتويه كل ملف وما تستند إليه الأرقام

### `result.json` — المفاتيح الرئيسية

**`contact_center`**
- `published_days: 22` و`published_extra_minutes: 40` — مستخرج من "22 يوم و40 دقيقة عمل" [QA-HEALTH-COMPLAINT#p1:L47-L47]
- `first_degree_representation_allowed: true` — من اشتراط "ألا تكون الشكوى مقدمة نيابة عن شخص آخر (ما عدا القرابة من الدرجة الأولى)" [QA-HEALTH-COMPLAINT#p1:L36-L36]

**`professional_investigation`**
- `published_days: 177` و`published_extra_hours: 2` — من "177 يوم و2 ساعة عمل" [QA-HEALTH-INVESTIGATION#p1:L51-L51]
- `inactivity_closure_days: 90` — من "تُغلق الشكوى في حال مرور 90 يومًا دون تعاون" [QA-HEALTH-INVESTIGATION#p1:L42-L42]
- `financial_compensation_in_scope: false` — من "ألا تكون متعلقة بالأمور المادية/المالية كالمطالبة بالتعويض المادي" [QA-HEALTH-INVESTIGATION#p1:L39-L39]
- `concurrent_other_authority_case_allowed: false` — من "ألا تكون منظورة أمام أي جهة حكومية أخرى" [QA-HEALTH-INVESTIGATION#p1:L38-L38]
- `third_party_documents_publicly_shareable: false` — من "لا يتم مشاركة أي مستندات تم الحصول عليها من طرف ثالث إلا مع الجهات الرسمية" [QA-HEALTH-INVESTIGATION#p1:L45-L45]

**`nodes`** — 12 عقدة مخططة تمثل خطوات الفرز من تحديد الموضوع وصولًا لاختيار المسار وإبلاغ المستفيد بالالتزامات، لكل منها `id`، و`actor`، و`action`، و`requires`، و`status:"planned"`.

**`unknown_inputs`** — جميع قيمها `null` لأنها تتعلق بكل حالة على حدة ولا يمكن تحديدها مسبقًا.

---

### `review.md` — النقاط الجوهرية

1. **قبول الشكوى ≠ نتيجة التحقيق:** القبول إداري وشكلي؛ النتيجة تصدر بعد دراسة الأدلة وقد تكون رفضًا أو إجراءً تأديبيًا أو تصعيدًا.
2. **نتيجة التحقيق ≠ تعويض مالي:** التحقيق المهني صريح في استبعاد المطالبات المالية؛ من أراد التعويض يلجأ لجهة مستقلة أخرى. [QA-HEALTH-INVESTIGATION#p1:L39-L39]
3. **المدد "وقت مقدَّر" لا ضمان:** الأرقام المنشورة (22 يوم أو 177 يوم) مؤشر تخطيطي، والظروف الاستثنائية قد تؤثر عليها.
4. **خطر الإغلاق المبكر:** التقصير في التعاون 90 يومًا أو غياب مواعيد الخبراء يُغلق الشكوى قبل انتهاء مدتها المقدرة. [QA-HEALTH-INVESTIGATION#p1:L42-L43]
