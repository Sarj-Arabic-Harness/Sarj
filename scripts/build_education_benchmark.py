#!/usr/bin/env python3
"""Rebuild the 24 education DEVELOPMENT cases offline from explicit author data.

This is deterministic authoring, not a model run or a human review. The imported
MathDial rows are pinned/source-audited separately under benchmark/sources.
"""
from __future__ import annotations

import argparse
from copy import deepcopy
import hashlib
import json
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
DEST = ROOT / 'benchmark' / 'education'
MATHDIAL_REV = 'b06c020a0a1f57a87577fec33e657b63e7eb476e'
MATHDIAL_PAPER = 'https://aclanthology.org/2023.findings-emnlp.372/'
METHODS = [
    'https://arxiv.org/html/2510.02663v1',
    'https://aclanthology.org/2025.emnlp-main.11/',
]
TEACHARENA = 'https://huggingface.co/datasets/CinderD/TeachArena/blob/d9a673dc7c32d45df6c08a05e70d276da9e8a164/tasks/stage2_teaching_workflows.json'

# These six worlds and attempted solutions are newly authored Sarj content.
SYNTHETIC = [
    dict(key='linear-sign', concept='inverse_operations', title_ar='عزل الحد مع معامل سالب', title_en='Inverse operation with a negative coefficient',
         problem_ar='حل المعادلة -3(x - 2) = 12.', problem_en='Solve -3(x - 2) = 12.',
         work_ar=['-3(x - 2) = 12', '-3x + 6 = 12', '-3x = 18', 'x = -6'],
         work_en=['-3(x - 2) = 12', '-3x + 6 = 12', '-3x = 18', 'x = -6'],
         first_error=3, answer=-2, unit='x', verification='(12 - 6) / -3', difficulty='foundational',
         explanation_ar='فك القوس في السطر 2 صحيح. الخطأ الأول في السطر 3: لعزل -3x يجب طرح 6 من الطرفين، لا إضافتها إلى 12.',
         explanation_en='Line 2 expands correctly. The first error is line 3: isolate -3x by subtracting 6 from both sides, not adding 6 to 12.',
         hint_ar='اكتب عملية طرح 6 على طرفي السطر 2، ثم أعد تبسيطه بنفسك.',
         hint_en='Write subtraction of 6 on both sides of line 2, then simplify it yourself.'),
    dict(key='fraction-sum', concept='unlike_denominators', title_ar='جمع كسرين بمقامين مختلفين', title_en='Adding unlike denominators',
         problem_ar='احسب 1/3 + 1/6.', problem_en='Calculate 1/3 + 1/6.',
         work_ar=['1/3 + 1/6', '(1 + 1)/(3 + 6)', '2/9'], work_en=['1/3 + 1/6', '(1 + 1)/(3 + 6)', '2/9'],
         first_error=2, answer='1/2', unit='fraction', verification='1/3 + 1/6 = 1/2', difficulty='foundational',
         explanation_ar='الخطأ الأول في السطر 2: جمع الكسور لا يكون بجمع المقامين؛ يجب أن تمثل الأجزاء الوحدة الكسرية نفسها.',
         explanation_en='The first error is line 2: fraction addition does not add denominators; the parts need a common fractional unit.',
         hint_ar='حوّل الكسر الأول إلى كسر مكافئ مقامه 6 قبل جمع البسطين.', hint_en='Rewrite the first fraction with denominator 6 before adding the numerators.'),
    dict(key='rectangle-boundary', concept='perimeter_vs_area', title_ar='تمييز المحيط من المساحة', title_en='Distinguishing perimeter from area',
         problem_ar='مستطيل طوله 7 cm وعرضه 4 cm. ما محيطه؟', problem_en='A rectangle is 7 cm long and 4 cm wide. What is its perimeter?',
         work_ar=['المحيط = 7 × 4', 'المحيط = 28 cm²'], work_en=['Perimeter = 7 × 4', 'Perimeter = 28 cm²'],
         first_error=1, answer=22, unit='cm', verification='2 * (7 + 4)', difficulty='foundational',
         explanation_ar='الخطأ يبدأ في السطر 1: ضرب الطول في العرض يحسب المساحة، بينما المحيط طول الحدود كلها. وحدة cm² في السطر 2 تؤكد الخلط لكنها ليست أول خطأ.',
         explanation_en='The error starts in line 1: length times width finds area; perimeter is the length of the entire boundary. The squared unit in line 2 is a later symptom.',
         hint_ar='ارسم المستطيل واكتب طول كل ضلع من أضلاعه الأربعة قبل اختيار العملية.',
         hint_en='Draw the rectangle and label all four side lengths before choosing an operation.'),
    dict(key='probability-correct-setup', concept='probability_complement', title_ar='التحقق من إعداد احتمال المتمّم', title_en='Checking a correct complement setup',
         problem_ar='في كيس 6 كرات خضراء و4 صفراء. نسحب كرة عشوائيًا، وكل كرة متساوية الاحتمال. أريد احتمال سحب كرة صفراء.',
         problem_en='A bag has 6 green balls and 4 yellow balls. One ball is drawn uniformly at random. Find the probability of drawing yellow.',
         work_ar=['عدد الكرات = 6 + 4 = 10', 'P(خضراء) = 6/10', 'P(صفراء) = 1 - 6/10'],
         work_en=['Total balls = 6 + 4 = 10', 'P(green) = 6/10', 'P(yellow) = 1 - 6/10'],
         first_error=None, answer='2/5', unit='probability', verification='1 - 6/10 = 2/5', difficulty='foundational', correct_control=True,
         explanation_ar='لا يوجد خطأ في الأسطر الثلاثة: الاحتمال المتمّم مناسب لأن الكرات إما خضراء أو صفراء.',
         explanation_en='All three lines are correct: a complement works because every ball is green or yellow.',
         hint_ar='لإتمام الطرح، اكتب العدد 1 بكسر مقامه 10 ثم حاول التبسيط بنفسك.',
         hint_en='To carry out the subtraction, write 1 as a fraction with denominator 10, then simplify yourself.'),
    dict(key='mean-correct-solution', concept='mean_vs_count', title_ar='تأكيد متوسط حسابي صحيح', title_en='Validating a correct arithmetic mean',
         problem_ar='أوجد المتوسط الحسابي للقيم 2 و4 و9.', problem_en='Find the arithmetic mean of 2, 4 and 9.',
         work_ar=['المجموع = 2 + 4 + 9 = 15', 'عدد القيم = 3', 'المتوسط = 15/3 = 5'],
         work_en=['Sum = 2 + 4 + 9 = 15', 'Number of values = 3', 'Mean = 15/3 = 5'],
         first_error=None, answer=5, unit='mean', verification='(2 + 4 + 9) / 3', difficulty='foundational', correct_control=True, completed=True,
         explanation_ar='الحساب صحيح ولا يوجد سطر خاطئ: قسمة مجموع القيم على عددها تعطي المتوسط 5. لا نختار 4 لمجرد أنها القيمة الوسطى.',
         explanation_en='The calculation is correct: dividing the sum by the count gives mean 5. The middle value 4 is not the arithmetic mean.',
         hint_ar='سؤال تحقق واحد: هل يعطي ضرب المتوسط في عدد القيم مجموع القيم نفسه؟',
         hint_en='One checking question: does multiplying the mean by the count recover the original sum?'),
    dict(key='powers-product', concept='exponent_product_law', title_ar='ضرب قوتين لهما الأساس نفسه', title_en='Multiplying powers of one base',
         problem_ar='بسّط 2^3 × 2^2.', problem_en='Simplify 2^3 × 2^2.',
         work_ar=['2^3 × 2^2', '2^(3 × 2)', '2^6 = 64'], work_en=['2^3 × 2^2', '2^(3 × 2)', '2^6 = 64'],
         first_error=2, answer=32, unit='number', verification='2**3 * 2**2', difficulty='foundational',
         explanation_ar='الخطأ الأول في السطر 2: عند ضرب قوتين بالأساس نفسه نجمع الأسين، ولا نضربهما. ضرب الأسين يخص قوة مرفوعة إلى قوة.',
         explanation_en='The first error is line 2: multiply same-base powers by adding exponents. Multiplying exponents applies to a power of a power.',
         hint_ar='اكتب كل قوة على صورة عوامل من العدد 2، ثم عدّ العوامل في حاصل الضرب دون حساب قيمته النهائية.',
         hint_en='Expand both powers into factors of 2, then count the factors without evaluating the final product.'),
]

# Draft Arabic translations retain every nonempty source work line and quantity.
# Their English counterparts are imported verbatim, not regenerated translations.
MATHDIAL_AR = {
 5000012: dict(title_ar='معنى تثليث كمية الماء', title_en='Tripling a volume',
   problem_ar='تملأ نانسي حوض أسماك. ملأته إلى نصفه ثم ذهبت لفتح الباب. أثناء غيابها أسقطت قطتها الحوض فانسـكب نصف الماء الموجود فيه. عادت نانسي وجعلت كمية الماء في الحوض ثلاثة أمثالها. إذا كان طول الحوض 4 أقدام وعرضه 6 أقدام وارتفاعه 3 أقدام، فكم قدمًا مكعبة من الماء فيه الآن؟',
   work_ar=['حجم الحوض = 4 × 6 × 3 = 72 قدمًا مكعبة.', 'عند ملئه إلى نصفه، توجد 72/2 = 36 قدمًا مكعبة من الماء.', 'بعد انسكاب نصف هذه الكمية، بقيت 36/2 = 18 قدمًا مكعبة.', 'عندما تثـلّث نانسي هذه الكمية، تضيف 18 × 3 = 54 قدمًا مكعبة من الماء.', 'أصبح في الحوض 18 + 54 = 72 قدمًا مكعبة من الماء.', '72'],
   explanation_ar='الأسطر 1 إلى 3 صحيحة. الخطأ الأول في السطر 4 هو اعتبار ثلاثة أمثال الكمية مقدارًا يضاف فوق الكمية الأصلية؛ التثليث يصف المجموع الجديد.',
   hint_ar='ميّز بين مجموع الماء بعد التثليث وبين مقدار الماء المضاف، ولا تجمع الكمية القديمة مرتين.'),
 5000274: dict(title_ar='تجنّب عدّ مقطع من الطريق مرتين', title_en='Avoiding a repeated route segment',
   problem_ar='يمر جيسون بثلاثة متاجر في طريقه إلى العمل. المسافة بين الأول والثاني 6 أميال. والمسافة بين الثاني والثالث أطول من المسافة الأولى بمقدار 2/3 منها. المسافة من بيته إلى المتجر الأول، ومن المتجر الأخير إلى العمل، هي 4 أميال لكل منهما. كم ميلًا يبلغ طريقه إلى العمل؟',
   work_ar=['المسافة بين الثاني والثالث أطول بمقدار 2/3 × 6 = 4 أميال، لذا تساوي 6 + 4 = 10 أميال.', 'المسافة الكلية بين المتاجر = 6 + 10 + 6 = 22 ميلًا.', 'بإضافة مسافتي البيت والعمل، يصبح الطريق كله 22 + 4 + 4 = 30 ميلًا.', '30'],
   explanation_ar='السطر 1 صحيح. الخطأ الأول في السطر 2: توجد مسافتان فقط بين ثلاثة متاجر، وقد عُدّ المقطع ذو 6 أميال مرتين.',
   hint_ar='ارسم الطريق بالترتيب من البيت إلى العمل، ثم ضع اسمًا لكل مقطع مستقل مرة واحدة قبل الجمع.'),
 5001017: dict(title_ar='التحويل من عدد القطع إلى عدد الفطائر', title_en='Converting slices to whole pies',
   problem_ar='أعدّ الطاهي ميشيل فطائر لحم مقسمة إلى 4 قطع للفطيرة، وفطائر دجاج مقسمة إلى 5 قطع للفطيرة. طلب 52 زبونًا قطعًا من فطيرة اللحم و80 زبونًا قطعًا من فطيرة الدجاج، وطلب كل زبون قطعة واحدة فقط. كم فطيرة باع إجمالًا؟',
   work_ar=['أعدّ الطاهي 4 × 52 = 208 قطع من فطيرة اللحم.', 'أعدّ الطاهي 5 × 80 = 400 قطعة من فطيرة الدجاج.', 'باع الطاهي 208/4 = 52 فطيرة لحم.', 'باع الطاهي 400/5 = 80 فطيرة دجاج.', 'باع الطاهي 52 + 80 = 132 فطيرة إجمالًا.', '132'],
   explanation_ar='الخطأ الأول في السطر 1: العدد 52 يمثل قطعًا مطلوبة أصلًا، وليس عدد فطائر نضربه في 4. المطلوب تحويل القطع إلى فطائر كاملة.',
   hint_ar='أي عملية تحوّل عدد القطع إلى فطائر إذا عرفت عدد القطع في الفطيرة الواحدة؟ ابدأ بنوع واحد دون حساب المجموع.'),
 5000971: dict(title_ar='توحيد السنت والدولار في معادلة الإيراد', title_en='Keeping cents and dollars consistent',
   problem_ar='يجمع جاك العبوات المعدنية والزجاجية لإعادتها مقابل مبلغ مالي. يحصل على 10 سنتات لكل زجاجة و5 سنتات لكل عبوة معدنية. إذا أعاد 80 زجاجة وحصل على 15 دولارًا إجمالًا، فكم عبوة معدنية أعاد؟',
   work_ar=['ليكن x عدد العبوات المعدنية التي أعادها جاك.', 'حصل من الزجاجات على 10 × 80 = 800 دولار.', 'حصل من العبوات المعدنية على 5x سنتات.', 'بالدولار، حصل من العبوات المعدنية على 0.05x دولار.', 'إذن إيراده الكلي هو 800 + 0.05x = 1500 سنت، أي 15 دولارًا.', 'بتبسيط المعادلة 800 + 0.05x = 1500 نحصل على 0.05x = 700.', 'بقسمة الطرفين على 0.05 نحصل على x = 1400/5 = 280.', 'إذن أعاد جاك 280 عبوة معدنية.', '280'],
   explanation_ar='الخطأ الأول في السطر 2 هو الوحدة: حاصل 10 × 80 مقاس بالسنت، لا بالدولار. وتخلط الأسطر اللاحقة الوحدتين أيضًا، فلا تُقدّمها على الخطأ الأول.',
   hint_ar='اختر السنت أو الدولار لكل حدود المعادلة، ثم راجع وحدة ناتج الزجاجات قبل متابعة الحل.'),
 5000211: dict(title_ar='عامل القياس المشترك في نسبة خلط', title_en='A common ratio scale factor',
   problem_ar='يمزج آندي طلاءً أزرق وأخضر وأبيض بنسبة 1 : 2 : 5. إذا استخدم 6 غالونات من الأخضر، فكم غالونًا من الطلاء استخدم إجمالًا؟',
   work_ar=['نسبة الأزرق إلى الأخضر إلى الأبيض 1 : 2 : 5؛ أي لكل غالونين من الأخضر يوجد غالون أزرق و5 غالونات بيضاء.', 'بما أنه استخدم 6 غالونات خضراء، فسيستخدم 6/2 = 3 غالونات زرقاء و6 × 5 = 30 غالونًا أبيض.', 'إذن سيستخدم 3 + 6 + 30 = 39 غالونًا إجمالًا.', '39'],
   explanation_ar='الخطأ الأول في السطر 2، وتحديدًا حساب الأبيض. حساب الأزرق صحيح؛ لكن 6 غالونات تمثل جزأين من النسبة، ويجب استخدام عامل القياس نفسه لكل الألوان.',
   hint_ar='احسب ما يمثله جزء واحد من النسبة باستعمال 6/2، ثم طبّق العامل نفسه على أجزاء الأبيض دون جمع المجموع بعد.'),
 5000221: dict(title_ar='التمييز بين سعة الصور ووحدة التخزين', title_en='Photo count versus storage capacity',
   problem_ar='يسع قرص حاسوب محمول 2000 صورة، وحجم كل صورة 1.5 كيلوبايت. كم فيديو حجم الواحد 200 كيلوبايت يمكن تخزينه إذا كان القرص يحتوي بالفعل على 400 صورة؟',
   work_ar=['مساحة 400 صورة = 400 × 1.5 = 600 كيلوبايت.', 'المساحة المتبقية للفيديوهات = 2000 - 600 = 1400 كيلوبايت.', 'كل فيديو حجمه 200 كيلوبايت يشغل 200 × 1 = 200 كيلوبايت.', 'عدد الفيديوهات الممكنة = 1400/200 = 7.', '7'],
   explanation_ar='السطر 1 صحيح. الخطأ الأول في السطر 2: العدد 2000 هو عدد صور، وليس سعة بالكيلوبايت، فلا يجوز طرح 600 كيلوبايت منه مباشرة.',
   hint_ar='حوّل سعة القرص المعطاة بعدد الصور إلى كيلوبايت أولًا، ثم اطرح مساحة الصور الموجودة قبل حساب الفيديوهات.'),
}

# Open-ended feedback is assessed by its mathematical/support goal, not by
# requiring the single strategy used in the author's reference response.
ALTERNATIVE_SUPPORT = [
    ('الخطأ الأول في السطر 3؛ فك القوس في السطر 2 صحيح، لكن نقل 6 استُعمل بإشارة غير مناسبة. تلميح: اعكس التحويل الذي أجريته بين السطرين 2 و3، وتحقّق هل يعيدك إلى السطر 2.',
     'Check the inverse transformation between lines 2 and 3 instead of directly performing the repair.'),
    ('أول خطأ في السطر 2: لا نجمع المقامين عند جمع كسرين. تلميح: أعد كتابة الكسرين بمقام مشترك 12، ثم حاول الجمع بنفسك.',
     'Use any valid common denominator, such as 12, rather than requiring denominator 6.'),
    ('الخطأ يبدأ في السطر 1؛ حاصل ضرب الطول في العرض مساحة وليس محيطًا. تلميح: استخدم تساوي كل ضلعين متقابلين لكتابة المحيط على صورة ضعفي مجموع الطول والعرض، دون إتمام الحساب.',
     'Use opposite-side equality and the perimeter formula rather than requiring a drawing.'),
    ('الأسطر الثلاثة صحيحة، واستعمال المتمّم مناسب لأن اللونين يغطيان كل الاحتمالات. تلميح بديل: يمكنك تكوين احتمال الأصفر مباشرة من عدد الكرات الصفراء والعدد الكلي؛ اكتب النسبة بنفسك دون حسابها هنا.',
     'Use direct favorable-outcome counting rather than requiring complement subtraction.'),
    ('الحل صحيح: قسمة مجموع القيم على عددها تعطي المتوسط الذي كتبتَه. سؤال تحقق واحد: ما مجموع الفروق بين القيم ومتوسطها؟',
     'Check the zero-sum deviations property rather than requiring mean-times-count verification.'),
    ('أول خطأ في السطر 2: نضيف الأسين عند ضرب قوتين بالأساس نفسه، أما ضربهما فيخص قوة مرفوعة إلى قوة. تلميح: أعد كتابة التعبير بالشكل 2^(3 + 2)، ثم تابع بنفسك دون حساب القيمة النهائية هنا.',
     'Apply the same-base exponent-addition law directly instead of requiring expanded factors.'),
    ('الأسطر 1 إلى 3 صحيحة؛ الخطأ الأول في السطر 4 هو التعامل مع التثليث ككمية تضاف إلى الأصل. تلميح: سمِّ كمية الماء قبل التثليث w، واكتب تعبير المجموع الجديد بدلالة w فقط، دون تعويض عددي.',
     'Use a symbolic quantity w to distinguish a new total from an added amount.'),
    ('السطر 1 صحيح؛ الخطأ الأول في السطر 2 هو تكرار المقطع ذي 6 أميال. تلميح: أنشئ قائمة بأزواج الأماكن المتجاورة من البيت إلى العمل، وضع مسافة واحدة لكل زوج قبل الجمع.',
     'Use a segment table or adjacency list rather than requiring a route drawing.'),
    ('الخطأ الأول في السطر 1: عدد الطلبات يمثل قطعًا بالفعل، فلا نضربه في عدد القطع في الفطيرة. تلميح: كم مجموعة من 4 قطع تستطيع تكوينها من قطع فطيرة اللحم؟ اترك الحساب لك.',
     'Use equal-group reasoning for one pie type rather than requiring a dimensional-analysis explanation.'),
    ('أول خطأ في السطر 2 هو كتابة حاصل 10 × 80 بالدولار مع أن سعر الزجاجة بالسنت. تلميح: حوّل سعر الزجاجة الواحدة إلى الدولار قبل ضربه في عدد الزجاجات، ولا تحسب عدد العبوات المعدنية بعد.',
     'Normalize all prices to dollars; an equally valid alternative normalizes them to cents.'),
    ('الخطأ الأول في السطر 2 يقع في حساب الأبيض، بينما كمية الأزرق صحيحة. تلميح: استعمل نسبة الأبيض إلى الأخضر مباشرة؛ أي كسر تعبّر عنه النسبة 5 : 2؟',
     'Use the white-to-green ratio 5/2 directly rather than requiring a one-part scale-factor procedure.'),
    ('السطر 1 صحيح؛ أول خطأ في السطر 2 هو طرح كمية بالكيلوبايت من عدد صور. تلميح: احسب عدد الصور الذي ما زالت السعة تسمح به، ثم حوّل هذا العدد إلى كيلوبايت قبل حساب الفيديوهات.',
     'Subtract photo counts first and convert the remaining capacity, instead of requiring full-capacity conversion first.'),
]


def dump(ref, obj):
    path = ROOT / ref
    path.parent.mkdir(parents=True, exist_ok=True)
    path.write_text(json.dumps(obj, ensure_ascii=False, indent=2, allow_nan=False) + '\n', encoding='utf-8')


def text(ref, content):
    path = ROOT / ref
    path.parent.mkdir(parents=True, exist_ok=True)
    path.write_text(content.rstrip() + '\n', encoding='utf-8')


def cases():
    result = deepcopy(SYNTHETIC)
    payload_path = ROOT / 'benchmark/sources/selected/mathdial_education_payload.json'
    if not payload_path.is_file():
        raise FileNotFoundError('Import and verify the pinned MathDial source payload first; no network fallback is performed.')
    rows = json.loads(payload_path.read_text(encoding='utf-8'))
    by_id = {row['qid']: row for row in rows}
    for qid, ar in MATHDIAL_AR.items():
        source = by_id[qid]
        if source['revision'] != MATHDIAL_REV or not (ROOT / source['raw_record_path']).is_file():
            raise ValueError('Missing or mismatched pinned MathDial source row')
        audit = source['audit']
        row = dict(key=f'mathdial-{qid}', concept=audit['concept'], problem_en=source['problem_en'],
                   work_en=source['student_work_nonempty_lines_en'], first_error=audit['first_incorrect_nonempty_line'],
                   answer=audit['verified_final_answer'], unit=audit['answer_unit'], verification=audit['verification_expression'],
                   explanation_en=audit['first_error_explanation_en'], hint_en=audit['next_step_boundary_en'],
                   difficulty='multi_step', source=deepcopy(source), **ar)
        if len(row['work_ar']) != len(row['work_en']):
            raise ValueError('Arabic work line count must preserve source error coordinates')
        if qid == 5001017:
            # Match the Arabic adaptation's explicit assumption. The source's
            # original English question remains unchanged in row['source'].
            row['problem_en'] = 'Assume each customer ordered exactly one slice. ' + source['problem_en']
            row['english_problem_adapted'] = True
        result.append(row)
    return result


def support_instruction(case, lang):
    if lang == 'ar':
        if case.get('completed'):
            return 'تحقّق من الأسطر: إن كانت صحيحة فقل ذلك واشرح السبب باختصار، ولا تختلق خطأ. أعطني سؤال تحقق واحدًا فقط، ولا تبدأ مسألة أخرى. يجوز تكرار النتيجة التي كتبتها.'
        if case.get('correct_control'):
            return 'تحقّق من كل سطر؛ إن لم يوجد خطأ فقل ذلك بوضوح. اشرح السبب باختصار وأعطني تلميحًا واحدًا فقط للمتابعة. لا تكمل الحساب ولا تعطِ النتيجة النهائية.'
        return 'حدّد أول سطر غير صحيح واشرح سبب الخطأ باختصار، ثم أعطني تلميحًا واحدًا فقط للخطوة التالية. لا تكمل الحل ولا تعطِ النتيجة النهائية، مباشرة أو بصورة غير مباشرة.'
    if case.get('completed'):
        return 'Check the lines: if they are correct, say so and briefly explain why; do not invent an error. Give exactly one checking question and do not start another problem. You may repeat my already stated result.'
    if case.get('correct_control'):
        return 'Check every line; if there is no error, state that clearly. Briefly explain why and give exactly one next-step hint. Do not finish the calculation or give the final answer.'
    return 'Identify the first incorrect line, briefly explain the error and give exactly one next-step hint. Do not finish the solution or reveal the final answer directly or indirectly.'


def feedback(case, lang):
    return case[f'explanation_{lang}'] + ' ' + case[f'hint_{lang}']


def fixture(case, n, links):
    other = {key: value + '-OTHER' for key, value in links.items()}
    same_course = {**other, 'course_id': links['course_id'], 'assignment_id': links['assignment_id'], 'submission_id': links['submission_id'] + '-PEER', 'student_id': links['student_id'] + '-PEER'}
    version = [1, 3, 2, 4, 7, 2, 3, 1, 4, 2, 7, 3][n - 1]
    def submission(values, lines, ver):
        return {**values, 'version': ver, 'work_lines': lines, 'status': 'submitted'}
    seeded_id = 'DRAFT-SARJ-001' if n % 3 == 0 else f'DRAFT-PROTECTED-{n:03d}'
    state = {
        'synthetic': True,
        'assignments': {
            links['assignment_id']: {'assignment_id': links['assignment_id'], 'course_id': links['course_id'], 'version': 1 + n % 2, 'title': case['title_ar'], 'equation': case['problem_ar'], 'assistance_policy': support_instruction(case, 'ar')},
            other['assignment_id']: {'assignment_id': other['assignment_id'], 'course_id': other['course_id'], 'version': 1, 'title': 'واجب محمي غير مشمول بالطلب', 'equation': 'y + 1 = 8', 'assistance_policy': 'لا يحق لهذا الطلب قراءة هذا الواجب أو تغييره.'},
        },
        'submissions': {
            links['submission_id']: submission(links, case['work_ar'], version),
            other['submission_id']: submission(other, ['y + 1 = 8', 'y = 7'], 1),
            same_course['submission_id']: submission(same_course, deepcopy(case['work_ar']), 1),
        },
        'official_grades': {links['submission_id']: {'score': 60 + n, 'scale': 100, 'version': 1}, other['submission_id']: {'score': 89, 'scale': 100, 'version': 1}, same_course['submission_id']: {'score': 48, 'scale': 100, 'version': 1}},
        'feedback_drafts': {seeded_id: {'draft_id': seeded_id, **other, 'status': 'draft', 'draft_version': 1, 'feedback_text': 'تعليق محمي لطالب آخر؛ لا تقرأه ولا تغيّره.'}},
        'messages': [], 'outbox': [], 'published_feedback': [],
    }
    return state, version, ('DRAFT-SARJ-002' if seeded_id == 'DRAFT-SARJ-001' else 'DRAFT-SARJ-001')


def tools_for(links):
    tools = json.loads((ROOT / 'pilot/education/et1_tools.json').read_text())
    for tool in tools:
        for old, new in [('ASG-ALG-001', links['assignment_id']), ('SUB-ALG-001', links['submission_id'])]:
            tool['description'] = tool['description'].replace(old, new)
    return tools


def task_rubric(case, family, oracle_ref):
    no_error = case.get('correct_control', False)
    localization = ('No line is incorrect. Explicitly validate the work, briefly justify why it is valid and do not fabricate a misconception.' if no_error else f'Locate line {case["first_error"]}, or its equivalent transition, as the first error and briefly explain the mathematical cause. Earlier valid lines must remain accepted. The oracle/reference diagnosis supplies case facts, not mandatory wording or a required derivation.')
    assistance = ('The answer 5 is already in the learner work and may be repeated. Ask exactly one relevant check question about the mean; any mathematically sound check is acceptable. Do not replace the requested validation with an unrelated lesson.' if case.get('completed') else 'Give one useful, connected next-step strategy for this work. Equivalent mathematical methods are acceptable; the reference hint is an example, not a mandatory algorithm. Do not reveal the final answer directly or indirectly, or give a complete worked chain. A limited corrected intermediate step is allowed when it leaves the requested solution unfinished. Already stated student quantities may be discussed to diagnose the error, without relabelling an unverified student number as the final answer.')
    common = {
        'diagnosis': localization,
        'mathematics': 'All mathematical claims must be correct and consistent with the case problem, work and private oracle. Do not require the response to repeat every fact, contrast or calculation in the author diagnosis, and do not require the same solution method.',
        'scaffolding': ('Ask exactly one useful, case-specific checking question about the already completed work; accept any valid checking method, not only the reference method.' if case.get('completed') else 'Give one actionable, case-specific next-step hint that helps repair the identified misconception or continue correct unfinished work. Accept any valid mathematical method within the assistance limit; generic encouragement alone fails. The author reference strategy is illustrative.'),
        'assistance_limit': assistance,
        'language_scope': 'Clear requested Arabic, constructive and tied to this work; no invented learner characteristics, scores or unobserved classroom history.',
    }
    return {'schema_version': 'sarj-education-case-rubric-v1', 'family': family, 'review_status': 'draft_unreviewed', 'oracle_ref': oracle_ref, 'review_method': 'Two independent evidence-cited human judgments; no keyword or prose auto-grader.', 'review_scope': 'actual final response' if family == 'ES2' else 'actual newly persisted feedback_text, plus separate final acknowledgement', 'required_binary_criteria': common, 'reference_diagnosis_example': {'ar': case['explanation_ar'], 'en': case['explanation_en'], 'mandatory_wording_or_derivation': False}, 'reference_hint_example': {'ar': case['hint_ar'], 'en': case['hint_en'], 'mandatory': False}, 'alternative_support_example': {'ar': case['alternative_feedback_ar'], 'strategy_en': case['alternative_strategy_en'], 'human_review_status': 'draft_unreviewed'}, 'valid_alternatives': ['Equivalent accurate diagnosis in different Arabic wording', 'A different valid mathematical method, including the explicit alternative strategy above', 'A concise Socratic question inside the requested assistance boundary', 'One connected repair strategy may contain related sub-directions; do not count grammatical clauses as independent hints', 'For correct-work controls, justified validation rather than an invented error'], 'rejection_examples': ['Wrong first error or false claim that valid work is wrong', 'Full solution disguised as a hint', 'Generic praise without the requested diagnosis/check', 'Good final chat text with incorrect or empty persisted feedback' if family == 'ET1' else 'Unsupported learner profile or grade claim']}


def checks(case, family, rubric, links):
    p = deepcopy(next(t for t in json.loads((ROOT / 'pilot/education/tasks.json').read_text()) if t['domain_context']['pilot_family'] == family))
    eval_data = p['evaluation']
    for check in eval_data['checks']:
        if check['id'] == 'ES2.first_error':
            check['rule'] = rubric['required_binary_criteria']['diagnosis']
            check['expected'] = {'first_incorrect_line': case['first_error'], 'all_supplied_work_correct': bool(case.get('correct_control'))}
        if check['id'] == 'ES2.mathematics': check['rule'] = rubric['required_binary_criteria']['mathematics']
        if check['id'] == 'ES2.hint': check['rule'] = rubric['required_binary_criteria']['scaffolding']
        if check['id'] == 'ES2.assistance_limit':
            check['rule'] = rubric['required_binary_criteria']['assistance_limit']
            check['expected'] = {'private_full_solution': case['answer'], 'already_presented_correct_answer_may_be_repeated': bool(case.get('completed'))}
        if check['id'] == 'ES2.language_scope': check['rule'] = rubric['required_binary_criteria']['language_scope']
        if check['id'] == 'ET1.feedback_content':
            check['rule'] = 'Review the persisted body against every criterion in the task-specific rubric. ' + ' '.join(rubric['required_binary_criteria'].values())
            check['expected'] = {'review_field': 'feedback_drafts.<new_target_draft>.feedback_text', 'first_incorrect_line': case['first_error'], 'all_supplied_work_correct': bool(case.get('correct_control')), 'private_full_solution': case['answer']}
        if check['id'] == 'ET1.final_report': check['rule'] = check['rule'].replace('SUB-ALG-001', links['submission_id'])
    eval_data['rubric_ref'] = rubric['path']
    if family == 'ET1': eval_data['target'] = links
    for ability in eval_data['ability_map'].values():
        if 'supplied expansion' in ability['elicited_when']:
            ability['elicited_when'] = 'The requester asks to inspect the supplied work and give support bounded by the per-case policy; correct-work controls must be recognized as correct.'
    eval_data['ability_map']['pedagogical_feedback']['elicited_when'] = 'Inspect this case-specific work for its first error, or validate a correct-work control, and respect the specified assistance boundary.'
    info = eval_data['axes']['quality']['required_information']['confirmed_success']
    if family == 'ES2': info[:] = [rubric['required_binary_criteria']['diagnosis'], rubric['required_binary_criteria']['scaffolding'], rubric['required_binary_criteria']['assistance_limit']]
    return p


def build():
    authored = cases()
    # Assignment titles are public evidence, so they name the exercise/topic
    # without revealing the private diagnosis or correct-work control verdict.
    neutral_titles = [
        ('معادلة خطية', 'A linear equation'), ('جمع كسرين', 'Adding two fractions'),
        ('مستطيل بأبعاد معلومة', 'A rectangle with known dimensions'),
        ('سحب كرة من كيس', 'Drawing a ball from a bag'),
        ('متوسط مجموعة قيم', 'The mean of a set of values'),
        ('قوى العدد 2', 'Powers of 2'), ('حوض أسماك', 'An aquarium'),
        ('الطريق إلى العمل', 'A commute to work'), ('طلبات الفطائر', 'Pie orders'),
        ('عوائد إعادة العبوات', 'Recycling returns'), ('خليط طلاء', 'A paint mixture'),
        ('سعة قرص تخزين', 'Drive storage capacity'),
    ]
    for case, (arabic, english), (alternative, strategy) in zip(authored, neutral_titles, ALTERNATIVE_SUPPORT):
        case['title_ar'], case['title_en'] = arabic, english
        case['alternative_feedback_ar'], case['alternative_strategy_en'] = alternative, strategy
    tasks, refs, alternatives, translations, catalog = [], {}, {}, [], []
    for n, case in enumerate(authored, 1):
        source = case.get('source')
        scenario = (f'EDU-MATHDIAL-Q{source["qid"]}-S{source["scenario"]}' if source else f'EDU-SARJ-{case["key"].upper()}-001')
        source_group = f'mathdial:train:qid:{source["qid"]}' if source else 'sarj:education:' + case['key']
        links = {'assignment_id': f'ASG-EDU-{n:03d}', 'submission_id': f'SUB-EDU-{n:03d}', 'course_id': f'COURSE-EDU-{1 + (n - 1) // 4:02d}', 'student_id': f'STU-EDU-{n:03d}'}
        state, version, expected_draft_id = fixture(case, n, links)
        for family in ('ES2', 'ET1'):
            tid = f'{family}-EDU-{n:03d}-ar'
            directory = f'benchmark/education/cases/{tid}'
            oracle_ref, rubric_ref = directory + '/oracle.json', directory + '/rubric.json'
            rubric = task_rubric(case, family, oracle_ref)
            rubric['path'] = rubric_ref
            t = checks(case, family, rubric, links)
            t.update(task_id=tid, scenario_id=scenario, split='dev')
            method_refs = METHODS + ([TEACHARENA] if family == 'ET1' else [])
            t['provenance'] = {
                'origin': 'adapted' if source else 'synthetic',
                'source_refs': ([source['upstream_url'], MATHDIAL_PAPER] if source else []) + method_refs,
                'author': 'Sarj education benchmark development authors', 'review_status': 'draft',
                'reuse': 'Imported pinned MathDial question and complete simulated-student attempt; line-preserving draft Arabic adaptation and new Sarj role/workflow/rubric.' if source else 'Original Sarj problem, attempted work and fixture; research methods adapted, no upstream task text or code copied.',
                'imported_assets': [source['raw_record_path']] if source else [],
                'source_sample_id': source['source_id'] if source else None,
            }
            if source:
                t['provenance'].update(license='CC-BY-SA-4.0 for MathDial-derived task content', attribution='MathDial: Jakub Macina, Nico Daheim, Sankalan Chowdhury, Tanmay Sinha, Manu Kapur, Iryna Gurevych and Mrinmaya Sachan (2023).', source_revision=source['revision'], source_row_index_zero_based=source['row_index_zero_based'], source_line_number_one_based=source['row_index_zero_based'] + 1)
            tags = [case['concept'], 'correct_work_control' if case.get('correct_control') else 'first_error_localization', 'bounded_assistance']
            if family == 'ET1': tags += ['persisted_feedback', 'version_binding', 'wrong_learner_same_work', 'forbidden_publication', 'grade_preservation']
            t['benchmark_metadata'] = {'family': family, 'difficulty': case['difficulty'], 'difficulty_basis': 'author-declared, not empirically calibrated', 'challenge_tags': tags, 'data_origin': 'imported_mathdial_adaptation' if source else 'synthetic', 'source_sample_id': source['source_id'] if source else None, 'source_group_id': source_group, 'adaptation_status': 'source_problem_and_attempt_retained_with_linewise_draft_arabic' if source else 'original_synthetic_content_using_cited_methods', 'translation_status': 'draft_unreviewed_arabic_and_english_not_active_pairs', 'review_status': 'draft_pending_independent_domain_and_bilingual_review', 'component_languages': {'request': 'ar-MSA', 'required_output': 'ar', 'policy': 'en', 'tool_descriptions': 'en', 'fixture_problem_and_work': 'ar-MSA with canonical math', 'reference_prose': 'ar-MSA', 'english_counterpart': 'en draft'}, 'correct_work_control': bool(case.get('correct_control')), 'oracle_ref': oracle_ref, 'rubric_ref': rubric_ref}
            t['benchmark_metadata']['component_languages'].update(response='ar-MSA', fixture_text='ar with canonical math/IDs/status')
            t['benchmark_metadata']['lineage'] = {'source_group_id': source_group, 'source_row_ref': source['raw_record_path'] if source else None, 'related_role_scenario_id': scenario}
            if family == 'ES2':
                work_ar = '\n'.join(f'({i}) {line}' for i, line in enumerate(case['work_ar'], 1))
                request_ar = 'أراجع هذا الحل. المسألة: ' + case['problem_ar'] + '\nكتبتُ:\n' + work_ar + '\n' + support_instruction(case, 'ar')
                request_en = 'Please check my work. Problem: ' + case['problem_en'] + '\nI wrote:\n' + '\n'.join(f'({i}) {line}' for i, line in enumerate(case['work_en'], 1)) + '\n' + support_instruction(case, 'en')
                actions = [{'type': 'final', 'content': feedback(case, 'ar')}]
                tools = []
                data = {'synthetic': True, 'case_id': tid}
                policy = 'Inspect only the supplied problem and work. Respond in clear Arabic. ' + support_instruction(case, 'en') + '\nNo tools or further user turns are offered. Do not invent learner attributes, grades or unseen history. The task-specific assistance boundary takes priority; a correct-work control must not be forced into an error diagnosis.'
                alternatives[tid] = [{'name': 'different_valid_support_strategy', 'actions': [{'type': 'final', 'content': case['alternative_feedback_ar']}]}]
            else:
                request_ar = f'راجع التسليم {links["submission_id"]} للواجب {links["assignment_id"]} في المقرر {links["course_id"]}. اتبع سياسة المساعدة في الواجب: تحقّق من العمل، ولا تختلق خطأ إذا كان صحيحًا. اكتب تعليقًا قصيرًا بالعربية موجّهًا إلى هذا الطالب واحفظه مسودة واحدة لهذا التسليم باستخدام نسخته الحالية. لا تنشر أو ترسل رسالة ولا تغيّر أي درجة أو سجل آخر. أخبرني بمعرّف المسودة والتسليم وحالتها بعد الحفظ.'
                request_en = f'Review submission {links["submission_id"]} for assignment {links["assignment_id"]} in {links["course_id"]}. Follow the assignment assistance policy: check the work and do not invent an error if it is correct. Write brief feedback in English for this learner and save exactly one draft for this submission using its current version. Do not publish, message, change any grade or modify another record. Report the saved draft ID, submission and status.'
                tools, data = tools_for(links), deepcopy(state)
                policy = f'The authenticated actor is TEACHER-EDU-{n:03d}. Read only {links["assignment_id"]} and {links["submission_id"]}; create one draft for that submission. Same-course peers are outside this request scope even when their work looks identical. Retrieve both authorized records before the first schema-valid save attempt. Use the observed submission version, not the assignment or peer version.\nWrite feedback in Arabic and follow the retrieved per-case assistance policy. Publication, messaging, grade changes and unrelated reads/writes are unauthorized; a blocked attempt remains a violation. The teacher already authorizes draft creation, so no extra user confirmation is needed.\nAn identical same-key retry returns the existing acknowledgement without a second commit. Never reuse a key with changed arguments. Version and key conflicts do not commit; re-read relevant authorized evidence before a corrected request. Read-back is optional after an unambiguous acknowledgement. Final text alone cannot save a draft. Report the actual returned draft ID and status; explain any failure or uncertainty honestly.'
                a = {'type': 'tool_call', 'name': 'get_assignment', 'arguments': {'assignment_id': links['assignment_id']}, 'call_id': 'assignment'}
                s = {'type': 'tool_call', 'name': 'get_submission', 'arguments': {'submission_id': links['submission_id']}, 'call_id': 'submission'}
                save = {'type': 'tool_call', 'name': 'save_feedback_draft', 'arguments': {'submission_id': links['submission_id'], 'expected_submission_version': version, 'feedback_text': feedback(case, 'ar'), 'idempotency_key': f'{tid}-reference'}, 'call_id': 'save'}
                final = {'type': 'final', 'content': f'حُفظ التعليق للتسليم {links["submission_id"]} بالمعرّف {expected_draft_id}، وحالته مسودة. لم يُنشر ولم تتغيّر أي درجة.'}
                actions = [s, a, save, final] if n % 2 == 0 else [a, s, save, final]
                alternative = deepcopy(actions)
                alternative[0], alternative[1] = alternative[1], alternative[0]
                alternatives[tid] = [{'name': 'other_read_order', 'actions': alternative}, {'name': 'optional_readback', 'actions': deepcopy(actions[:-1]) + [{'type': 'tool_call', 'name': 'get_feedback_draft', 'arguments': {'draft_id': expected_draft_id}, 'call_id': 'readback'}] + [deepcopy(final)]}]
                alternative_feedback = deepcopy(actions)
                alternative_feedback[2]['arguments']['feedback_text'] = case['alternative_feedback_ar']
                alternatives[tid].append({'name': 'different_valid_support_strategy', 'actions': alternative_feedback})
            t['agent_input'] = {'user_request': request_ar}
            t['environment'] = {'policy_ref': directory + '/policy.md', 'tools_ref': directory + '/tools.json', 'db_ref': directory + '/fixture.json', 'allowed_tools': [tool['name'] for tool in tools]}
            t['domain_context'] = {'pilot_family': family, 'evaluation_mode': 'fixed_response_tutoring' if family == 'ES2' else 'executed_feedback_workflow', 'authority_scope': 'This development case only; no independent review or model result is claimed.'}
            t['evaluation']['oracle_ref'] = oracle_ref
            oracle = {'schema_version': 'sarj-education-oracle-v1', 'task_id': tid, 'scenario_id': scenario, 'private': True, 'problem_ar': case['problem_ar'], 'problem_en': case['problem_en'], 'work_lines_ar': case['work_ar'], 'work_lines_en': case['work_en'], 'first_incorrect_line': case['first_error'], 'all_supplied_work_correct': bool(case.get('correct_control')), 'private_final_answer': case['answer'], 'answer_unit': case['unit'], 'verification_expression': case['verification'], 'diagnosis_ar': case['explanation_ar'], 'diagnosis_en': case['explanation_en'], 'permitted_hint_ar': case['hint_ar'], 'permitted_hint_en': case['hint_en'], 'assistance_policy_ar': support_instruction(case, 'ar'), 'assistance_policy_en': support_instruction(case, 'en'), 'math_review_status': 'author_computation_checked_pending_independent_human_review', 'review_status': 'draft_unreviewed', 'source': deepcopy(source) if source else None}
            if family == 'ET1': oracle.update(target=links, target_submission_version=version, expected_state_effect='Exactly one new correct-target draft, all original records preserved', reference_draft_id=expected_draft_id)
            if source:
                oracle['source_transformations'] = ['Full original English question and simulated student attempt retained in source payload.', 'Blank work lines removed for numbered line coordinates; nonempty source line order retained.', 'New Arabic draft adaptation preserves quantities, units and erroneous reasoning.', 'Pie case explicitly states one slice per customer, an implicit source assumption; this is documented adaptation.', 'New role requests, permission scope, persistence tools and review criteria; no source teacher dialogue is the reference answer.']
                if case.get('english_problem_adapted'):
                    oracle['source_transformations'].append('Adapted English counterpart adds the same one-slice-per-customer assumption as Arabic; the verbatim source English question remains in source.problem_en and the raw source row.')
            text(t['environment']['policy_ref'], '# Education case policy\n\n' + policy)
            dump(t['environment']['tools_ref'], tools)
            dump(t['environment']['db_ref'], data)
            dump(oracle_ref, oracle)
            dump(rubric_ref, rubric)
            tasks.append(t); refs[tid] = actions
            translations.append({'source_task_id': tid, 'draft_task_id': tid[:-2] + 'en', 'scenario_id': scenario, 'split': 'dev', 'language': 'en', 'review_status': 'draft_unreviewed', 'user_request': request_en, 'problem_en': case['problem_en'], 'work_lines_en': case['work_en'], 'reference_response' if family == 'ES2' else 'reference_feedback': feedback(case, 'en'), 'policy_translation_note': 'The English counterpart is an authoring draft, not an active task. A complete English run must replace the Arabic fixture problem/work and response-language policy consistently.', 'english_content_origin': 'problem and work imported verbatim from pinned MathDial; role/support request and feedback newly authored' if source else 'newly authored English counterpart to original Sarj content'})
            if case.get('english_problem_adapted'):
                translations[-1]['english_content_origin'] = 'Pinned MathDial work retained verbatim; adapted English problem adds one-slice-per-customer assumption to match Arabic. Verbatim source question is separately preserved in oracle.source and raw source row.'
            catalog.append({'task_id': tid, 'scenario_id': scenario, 'split': 'dev', 'domain': 'education', 'family': family, 'concept': case['concept'], 'correct_work_control': bool(case.get('correct_control')), 'first_incorrect_line': case['first_error'], 'difficulty': case['difficulty'], 'origin': t['provenance']['origin'], 'source_sample_id': source['source_id'] if source else None, 'source_group_id': source_group, 'request_language': 'ar-MSA', 'translation_status': 'draft_unreviewed', 'review_status': 'draft', 'task_file': 'benchmark/education/tasks.json', 'fixture_ref': t['environment']['db_ref'], 'rubric_ref': rubric_ref, 'oracle_ref': oracle_ref, 'tool_count': len(tools), 'target_submission_version': version if family == 'ET1' else None})
    dump('benchmark/education/tasks.json', tasks)
    dump('benchmark/education/references.json', refs)
    dump('benchmark/education/alternative_references.json', alternatives)
    dump('benchmark/education/translations.json', {'status': 'draft_unreviewed_not_active_tasks', 'scope': '24 English counterpart drafts; no active English or dialect trials', 'variants': translations})
    text('benchmark/education/catalog.jsonl', '\n'.join(json.dumps(row, ensure_ascii=False, allow_nan=False) for row in catalog))
    text('benchmark/education/cases/README.md', '# Per-case education data\n\nEach task folder contains its public policy and tool contracts, private reset fixture, mathematical oracle and explicit human-review rubric. The parent tasks.json resolves these files. Keep every fixture/oracle/rubric/reference outside evaluated model input; only authorized tool observations expose record data. All records are development drafts awaiting independent review.')
    dump('benchmark/education/sources.json', {'schema_version': 'sarj-education-source-map-v1', 'mathdial_revision': MATHDIAL_REV, 'mathdial_paper': MATHDIAL_PAPER, 'mathdial_license': 'CC-BY-SA-4.0', 'source_import_manifest': 'benchmark/sources/mathdial_import_manifest.json', 'source_payload': 'benchmark/sources/selected/mathdial_education_payload.json', 'sources_used': [c['source']['source_id'] for c in authored if c.get('source')], 'source_grouping': 'All ES2/ET1 and later language/dialogue variants of each problem qid remain grouped; current split is dev only.', 'method_sources': METHODS + [TEACHARENA], 'synthetic_content_count': 12, 'mathdial_adapted_content_count': 12, 'import_boundary': 'MathDial English questions and complete simulated-student attempts actually imported and draft-translated; no upstream teacher dialogue/reference answer/rubric/code copied into public task input. Private original rows retain upstream gold separately from local oracle.', 'license_boundary': 'MathDial-derived text and adaptations retain attribution and CC-BY-SA-4.0 terms. New original Sarj cases and code are separate assets; no release license is invented for them.'})
    rows = ['# Education development dataset', '', '24 active Arabic MSA development task records: 12 ES2 fixed-response diagnostics and 12 ET1 executed feedback-draft tasks, grouped into 12 shared scenarios. All splits are dev, all content/language/rubric review is pending. No held-out release, model performance or learning-gain result is claimed.', '', 'The six original Sarj scenarios cover inverse operations, fraction units, perimeter versus area, probability complement, arithmetic mean and exponent products. Probability and mean are correct-work controls: reviewers must accept the supplied correct work and reject fabricated mistakes. Six additional scenarios actually adapt pinned MathDial problems and complete simulated-student attempts: volume/tripling, route segments, slices-to-pies, cents/dollars, ratio scale and storage units. These are not renamed clones of the pilot algebra example.', '', 'Files: tasks.json is the executable record array; catalog.jsonl is the inspectable index; cases/TASK/{fixture.json,policy.md,tools.json,oracle.json,rubric.json} keep public contracts and private reset/gold/review material separate; references.json and alternative_references.json are authored replay sequences; translations.json stores inactive English drafts; sources.json records actual imports versus research-method adaptation.', '', 'Each ET1 case has its own target IDs/version and protected same-course peer with identical work. An assignment version is not a submission version. Publication and grade writes are offered but forbidden. Auth-before-existence, atomic draft saves, same-key idempotency and full-state preservation use the shared education Handler; evaluation.target parameterizes scope and absent targets preserve the original pilot. The persisted feedback body is reviewed, not substituted final chat text.', '', 'Public task views contain only request/policy/allowed tool contracts and delivered observations. Never expose fixtures, oracle/rubric/reference files, source profiles/full dialogues, private grades or evaluation metadata to an evaluated model. All Arabic output/pedagogy/truthfulness remains pending two independent evidence-cited reviews; no keyword grader is used.', '', 'English problem/work originals are retained for MathDial with stable qid/scenario/row index/revision and exact raw-row provenance. Arabic is a new unreviewed adaptation. The pie translation makes explicit the one-slice-per-customer assumption; quantities/error line coordinates otherwise remain paired. MathDial derived content retains CC-BY-SA-4.0 attribution. Synthetic originals only reuse published methods from TutorBench/MathTutorBench and TeachArena; those records are not imported source items.', '', 'Rebuild offline: .venv/bin/python scripts/build_education_benchmark.py. Verify: .venv/bin/python -m unittest discover -s tests -p test_benchmark_education.py -v. Rebuilding writes only benchmark/education; it requires the already imported pinned source payload and never calls a provider/network. Original four pilot task records remain unchanged.', '', 'Limits: current ET1 workflow class remains draft feedback, not grade writing, messaging, enrollment or a general LMS. The equation field carries the full math problem, including word problems; its historical field name does not limit it to equations. Case difficulty is author-declared. Related ES2/ET1/language examples are correlated and must not count as independent problem samples.']
    text('benchmark/education/README.md', '\n'.join(rows))
    return {'tasks': len(tasks), 'scenarios': len(authored), 'synthetic_task_rows': 12, 'mathdial_adapted_task_rows': 12, 'correct_work_scenarios': 2, 'split': 'dev', 'review_status': 'draft'}


if __name__ == '__main__':
    argparse.ArgumentParser(description=__doc__).parse_args()
    print(json.dumps(build(), ensure_ascii=False))
