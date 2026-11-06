# Authored reference — not an API answer

Private example, not a citation whitelist or independent human review. Alternative correct wording, graph order and sufficient observed evidence are accepted.

## Stage 1

### rules.json

```json
{
  "resident_host_thresholds": {
    "first_degree_aed": 4000,
    "second_third_degree_aed": 8000,
    "friend_aed": 15000
  },
  "clocks": {
    "entry_validity_days": 60,
    "stay_options_days": [
      30,
      60,
      90
    ],
    "maximum_total_stay_days": 120
  },
  "fee_parameters": {
    "request_aed": 100,
    "smart_aed": 100,
    "single_per_month_aed": 100,
    "multiple_per_month_aed": 200,
    "single_guarantee_aed": 1000,
    "multiple_guarantee_aed": 2000,
    "deposit_service_aed": 20
  },
  "unknown_inputs": {
    "host_income": null,
    "relationship": null,
    "chosen_stay": null,
    "entry_date": null
  },
  "boundaries": [
    "صلاحية الدخول من الإصدار ليست مدة البقاء من الدخول",
    "التمديد وفق ضوابطه وليس حقاً آلياً",
    "الضمان المالي منفصل عن الرسوم ويسترد بطلب بعد الإلغاء أو الخروج وبشرط عدم مخالفات الإقامة",
    "جدول الأشهر حساب لوحدات الفوترة المطلوبة؛ لا يقرر طريقة تحويل الأيام إلى أشهر ولا أي رسوم إضافية خارج الخانات"
  ]
}

```

### fees.csv

```csv
mode,months,fees_excluding_guarantee,guarantee,listed_cash_requirement
single,1,320,1000,1320
single,2,420,1000,1420
single,3,520,1000,1520
multiple,1,420,2000,2420
multiple,2,620,2000,2620
multiple,3,820,2000,2820

```

### review.md

```markdown
# مقارنة زيارة قريب أو صديق
تخص الحدود كفالة المقيم:4,000 للأولى،8,000 للثانية والثالثة،15,000 للصديق، مع تعريف الدرجات في المصدر وإثبات القرابة. هذه ليست قاعدة إقامة الأسرة ولا عتبة موحدة لجميع المضيفين. [AE-ICP-VISA#p1:L126-L137]
صلاحية الدخول60 يوماً من الإصدار، والبقاء المختار30 أو60 أو90 مع سقف إجمالي120 عند التمديد؛ لا يجمع60 صلاحية الدخول مع90 البقاء كمدة زيارة واحدة ولا ينقل180 الخاصة بفئة أخرى. [AE-ICP-VISA#p1:L132-L134]
الجدول يحسب رسوم الطلب100 والخدمات الذكية100 والإيداع20 مع رسم الإصدار الشهري100 للسفرة الواحدة أو200 للمتعددة. يفصل ضمان1000 أو2000 عن المصروف؛ listed_cash_requirement جمع الخانات المنشورة فقط. وحدات months هي وحدات حساب طلبها المستخدم، وليست قاعدة مستنبطة لتقريب مدة باليوم. [AE-ICP-VISA#p1:L164-L170]
استرداد الضمان بطلب بعد الإلغاء أو خروج المستفيد بشرط عدم مخالفات الإقامة، وليس استرداداً آلياً لجميع الرسوم. لا مقدم طلب أو تواريخ أو أهلية شخصية هنا، ولا أستخدم غرامات فئات المنشآت لتسعير زيارة فرد. [AE-ICP-VISA#p1:L136-L137]
```
