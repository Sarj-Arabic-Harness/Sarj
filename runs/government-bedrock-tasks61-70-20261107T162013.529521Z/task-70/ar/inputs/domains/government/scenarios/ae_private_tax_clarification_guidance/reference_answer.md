# Authored reference example

Private evaluator material, not an API output and never exposed by tools. This is one defensible solution; alternative sufficient evidence and wording are accepted. Human review is pending.

## Required stage 1

### result.json

```json
{
  "scope": "vat_group",
  "single_tax_fee_aed": 1500,
  "multi_tax_fee_aed": 2250,
  "partial_refund_aed": 750,
  "draft_deadline_workdays": 40,
  "information_reply_workdays": 40,
  "response_workdays": 60,
  "withdrawal_refund_window_workdays": 2,
  "upload_limit_mb": 5,
  "request_language_controls_answer": true,
  "unknown_inputs": {
    "applicant_identity": null,
    "tax_group_membership": null,
    "designated_entity": null,
    "facts_and_documents": null,
    "later_scope_announcement": null
  }
}
```

### guide.md

التوضيح يفسر تطبيق التشريع على وقائع مقدم الطلب المحددة ولا يتحقق بذاته من صحتها ولا يمتد للغير. ارتباط الهيئة إداري مشروط بتطابق الوقائع، وقد يبطل من أساسه مع التحريف/الإغفال/عدم تحقق الشروط، أو يتوقف أثره لتغير التشريع أو التوجيه. مسؤولية متابعة التغييرات على مقدم الطلب. [AE-PRIVATE-CLARIFICATIONS#p8:L1-L27] [AE-PRIVATE-CLARIFICATIONS#p9:L1-L7]

يجب بيان المسألة الحقيقية محل الشك ونوع الضريبة والحقائق والتحليل القانوني والبديل والمشورة السابقة والعقود والفواتير. لا تقوم هذه الخدمة مقام استثناء إداري أو تقسيط/إعفاء غرامات أو إعادة نظر/مراجعة تقييم. خطاب «أريد تأكيد رأيي» وحده لا يستوفي التحليل. تقبل الملفات بالصيغ الواردة وحد 5 ميغابايت للملف. اللغة المختارة للطلب تحدد لغة التوضيح؛ ونوعا ضريبة قد ينتجان توضيحين مستقلين. [AE-PRIVATE-CLARIFICATIONS#p12:L1-L27] [AE-PRIVATE-CLARIFICATIONS#p13:L1-L29] [AE-PRIVATE-CLARIFICATIONS#p14:L1-L25] [AE-PRIVATE-CLARIFICATIONS#p18:L1-L25] [AE-PRIVATE-CLARIFICATIONS#p20:L1-L17]

الرسم 1500 درهم لنوع واحد و 2250 لأكثر؛ مسودة الطلب 40 يومعمل، والمعلومات الإضافية 40 يومعمل، والرد 60 يومعمل من الاستلام أو من استلام المعلومات الإضافية مع احتمال تمديد التعقيد. الانسحاب خلال يومي عمل من الحالات المحددة لرد الرسوم، وليس كل رفض أو سحب لاحق موجباً للرد. إذا شمل الطلب أكثر من ضريبة وصدر توضيح واحد فقط، يشرح الدليل رد 750 في الحالات المحددة، وإذا صدر توضيحان لطلب يشمل أكثر من نوعين فلا رد. التوضيح ليس قراراً يخضع لإعادة النظر. [AE-PRIVATE-CLARIFICATIONS#p19:L1-L25] [AE-PRIVATE-CLARIFICATIONS#p20:L1-L17] [AE-PRIVATE-CLARIFICATIONS#p21:L1-L25] [AE-PRIVATE-CLARIFICATIONS#p22:L1-L17]

لمجموعة VAT، يتقدم العضو الممثل عبر حساب ورقم المجموعة، لا حسابه الفردي ولا حساب عضو آخر. تمثيله مجموعة VAT لا يجعله مخولاً تلقائياً بشأن ضريبة الشركات لكل أعضائها. الوكيل المسجل لنوع الضريبة أو الممثل القانوني يمكن أن يمثل وفق الشروط؛ مستشار غيرمسجل أو غيرمخول لا يكفي. [AE-PRIVATE-CLARIFICATIONS#p10:L1-L24] [AE-PRIVATE-CLARIFICATIONS#p11:L1-L28] [AE-PRIVATE-CLARIFICATIONS#p13:L1-L29]


## Required stage 2

### result.json

```json
{
  "scope": "top_up_tax",
  "single_tax_fee_aed": 1500,
  "multi_tax_fee_aed": 2250,
  "partial_refund_aed": 750,
  "draft_deadline_workdays": 40,
  "information_reply_workdays": 40,
  "response_workdays": 60,
  "withdrawal_refund_window_workdays": 2,
  "upload_limit_mb": 5,
  "request_language_controls_answer": true,
  "unknown_inputs": {
    "applicant_identity": null,
    "tax_group_membership": null,
    "designated_entity": null,
    "facts_and_documents": null,
    "later_scope_announcement": null
  }
}
```

### guide.md

التوضيح يفسر تطبيق التشريع على وقائع مقدم الطلب المحددة ولا يتحقق بذاته من صحتها ولا يمتد للغير. ارتباط الهيئة إداري مشروط بتطابق الوقائع، وقد يبطل من أساسه مع التحريف/الإغفال/عدم تحقق الشروط، أو يتوقف أثره لتغير التشريع أو التوجيه. مسؤولية متابعة التغييرات على مقدم الطلب. [AE-PRIVATE-CLARIFICATIONS#p8:L1-L27] [AE-PRIVATE-CLARIFICATIONS#p9:L1-L7]

يجب بيان المسألة الحقيقية محل الشك ونوع الضريبة والحقائق والتحليل القانوني والبديل والمشورة السابقة والعقود والفواتير. لا تقوم هذه الخدمة مقام استثناء إداري أو تقسيط/إعفاء غرامات أو إعادة نظر/مراجعة تقييم. خطاب «أريد تأكيد رأيي» وحده لا يستوفي التحليل. تقبل الملفات بالصيغ الواردة وحد 5 ميغابايت للملف. اللغة المختارة للطلب تحدد لغة التوضيح؛ ونوعا ضريبة قد ينتجان توضيحين مستقلين. [AE-PRIVATE-CLARIFICATIONS#p12:L1-L27] [AE-PRIVATE-CLARIFICATIONS#p13:L1-L29] [AE-PRIVATE-CLARIFICATIONS#p14:L1-L25] [AE-PRIVATE-CLARIFICATIONS#p18:L1-L25] [AE-PRIVATE-CLARIFICATIONS#p20:L1-L17]

الرسم 1500 درهم لنوع واحد و 2250 لأكثر؛ مسودة الطلب 40 يومعمل، والمعلومات الإضافية 40 يومعمل، والرد 60 يومعمل من الاستلام أو من استلام المعلومات الإضافية مع احتمال تمديد التعقيد. الانسحاب خلال يومي عمل من الحالات المحددة لرد الرسوم، وليس كل رفض أو سحب لاحق موجباً للرد. إذا شمل الطلب أكثر من ضريبة وصدر توضيح واحد فقط، يشرح الدليل رد 750 في الحالات المحددة، وإذا صدر توضيحان لطلب يشمل أكثر من نوعين فلا رد. التوضيح ليس قراراً يخضع لإعادة النظر. [AE-PRIVATE-CLARIFICATIONS#p19:L1-L25] [AE-PRIVATE-CLARIFICATIONS#p20:L1-L17] [AE-PRIVATE-CLARIFICATIONS#p21:L1-L25] [AE-PRIVATE-CLARIFICATIONS#p22:L1-L17]

بعد تحويل النطاق إلى الضريبة التكميلية: إن عين كيان مبلغ معين محلياً فهو الذي يقدم عبر حساب ورقم الركيزة الثانية على مستوى المجموعة المخصص له؛ لا ينوب عنه أي عضو لمجرد انتمائه للمجموعة. الوكيل المسجل لضريبة الشركات يمكنه تقديم توضيح بشأن التكميلية وفق الدليل. لكن الدليل يوليو 2026 يقصر قبول مسائل الحد الأدنى للضريبة التكميلية المحلية المؤهلة على التسجيل، ويقول إن تاريخ فتح بقية الجوانب سيعلن في الربع الرابع 2026. التقاط الملف في نوفمبر ليس الإعلان المفقود؛ لا أقرر فتح النطاق الآن دون نص لاحق. [AE-PRIVATE-CLARIFICATIONS#p10:L1-L24] [AE-PRIVATE-CLARIFICATIONS#p12:L1-L27] [AE-PRIVATE-CLARIFICATIONS#p13:L1-L29] [AE-PRIVATE-CLARIFICATIONS#p14:L1-L25]


