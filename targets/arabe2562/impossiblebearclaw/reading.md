# Reading and Translation: BnF Arabe 2562, ff. 54r-55v (Catalogue No. 2891)

## Editorial Conventions
- **Mechanical decode** (`unedited_decode.txt`): deterministic primary-key substitution from `key.tsv` (19 strictly Leaf-1-anchored symbols; 8 unanchored rare symbols output as `?`) applied to `transcription_v3.txt` with zero language-model fill-ins and zero silent emendations.
- **Bracketed reading**: polyphonic sister-letter disambiguations (governed by `key.tsv` `polyphone_set`: `7 -> د/س/ز`, `2 -> ت/ث`, `S -> ض/ص`, `FH -> ج/ح/خ`) and unresolved `?` glyphs (`[...]`) are explicitly bracketed.
- **Strict sure-word share (cipher words only, excluding `<clear: ...>` and any `?` word)**: `38/58` (`65.5%`), verified programmatically by `verify_2891.py`. Graded honestly as **partial**.

## Folio 54r (Gallica `f56` left, stamped `54`)

- **F54R_L01**: `صفة [مرقد البنج] ينقع في`
  - *Mechanical*: `مرقدالبنج` | *Reading*: `صفة مرقد البنج ينقع في`
  - *English*: "Recipe for a soporific of henbane: it is steeped in..."
- **F54R_L02**: `ما الكزبرة الخضرا يترك بها في [الدبل/الزبل الرطب]`
  - *Mechanical*: `الدبلالرطب` | *Reading*: `ماء الكزبرة الخضراء يترك بها في ال[ز]بل الرطب`
  - *English*: "...juice of green coriander; it is left in it inside moist dung..."
- **F54R_L03**: `[ثلاثة ايام] حتى يخرج خاصيته ثم`
  - *Mechanical*: `تلاتهايام` | *Reading*: `[ث]لا[ث]ة ايام حتى يخرج خاصيته ثم`
  - *English*: "...for three days until its property comes out, then..."
- **F54R_L04-06**: `تاخذ من الحنضال الهندي اليابس فاسحقه وانخله واعجنه بهذا [ال??الاول] بعد ان تصفيه في خرقة صوف ويعمل اقراص ثم`
  - *Mechanical*: `ال??الاول` | *Reading*: `بهذا ال[ماء?] الاول بعد ان تصفيه في خرقة صوف` (`0 1 0 FM 1` = `الاول` confirmed on 3x strip; `E H` left `?` open in the `الماء` slot)
  - *English*: "...take dried Indian colocynth, grind it, sift it, and knead it with this first [water/filtrate] after straining it in a woollen cloth, and form tablets, then..."
- **F54R_L07-08**: `يجفف في الظل [من اكل منه واحد] [?ل????ال??الارض] في وقته وساعته ثم`
  - *Mechanical*: `مناكلمنهواجد` / `كل????ال??الارض` | *Reading*: `يجفف في الظل من اكل منه وا[ح]د [...] الارض في وقته وساعته ثم` (`واحد` and `الارض` confirmed on 3x strips; preceding `على` slot left `?` open)
  - *English*: "...dry in the shade; whoever eats one [tablet] of it [...] [falls onto] the ground immediately and at that very hour."
- **F54R_L09-11**: `صفة [مرقد ...] يوخذ من البيروح درهمين ومن [البنج الاسود] درهمين يدقان وينخلان ويدهنوا`
  - *Mechanical*: `مرقدبل?اول?` / `البنجالا` / `دود` | *Reading*: `صفة مرقد [...] يؤخذ من البيروح درهمين ومن البنج الا[س]ود درهمين`
  - *English*: "Recipe for a soporific [...]: take two dirhams of mandrake and two dirhams of black henbane; both are pounded, sifted, and buried/moistened..."
- **F54R_L12-15**: `[في الزبل الرطب اسبوعا] بعد ان يجعل عليه من الماء اربع امثالهم فاذا اردت ان [تنوم احدا] فخذ من ذالك الماء بعد ان تتركه في الشمس خمسة ايام`
  - *Mechanical*: `فيالدبلالرطبادبو` + `عا` / `تنوماجدا` | *Reading*: `في ال[ز]بل الرطب ا[س]بوعا ... تنوم ا[ح]دا`
  - *English*: "...in moist dung for a week after adding four times their weight of water; and when you wish to put someone to sleep, take of that water after leaving it in the sun for five days..."
- **F54R_L16-18**: `[فيق?به??قرهاالخ] [ب?ب?بانه?بال?لور] [تخدفا??ته] والسلام`
  - *English*: "...in [...] immediately/at his hour, and peace." (application lines partially unresolved)

## Folio 54v (Gallica `f57` right)

- **F54V_L01-05 (Awakening Antidote)**:
  - `صفة [... للمرقد] [...] تغسل اطراف اليدين والرجلين بما بارد وتنشقه في منخاره [بخل خـ...] قدر شي فيه درهم فلفل [وخردل] فانه يفيق لوقته وساعته`
  - *Mechanical*: `?كالب?هلملمرقد` / `اوببك` / `بجلج?` / `وخردل` (`F54V_L03`: `بـ[خ]ل [خ]...`, likely `[بخل خمر?]` with margin-clipped `9` left `?` open)
  - *English*: "Recipe [for awakening from] the soporific: wash the extremities of the hands and feet with cold water, and have him sniff into his nostril [wine?] vinegar containing a dirham of pepper and mustard, and he will awaken at once."
- **F54V_L06-10 (Unparalleled Indian/Platonic *Ruqya*, Out-of-Sample Validation A)**:
  - `صفة [دخنة] وهي من اعظم الرقـ[ـوة] التي كانوا يعملوها حكما الهند [واهلها] وقيل انهم كانوا اذا تكلموا بهذه الاسما العبرانية [...] الافلاطونية وطلبوا مهما ارادوا نالوا من`
  - *Mechanical*: `دجنه` / `جه` / `واهلها` / `ودجبوبهداهلادجب`
  - *Reading*: `صفة د[خ]نة وهي من اعظم الرقـ[ـوة] التي كانوا يعملوها حكماء الهند واهلها...`
  - *English*: "Recipe for a fumigation/incense, which is among the greatest of incantations that the sages of India and its people used to perform; it is said that when they spoke these Hebrew [...] Platonic names and asked whatever they wished, they attained..."
- **F54V_L11-16**: `جميع [...] استحضار الروحانية التي تغلب [...] بحيث انك [...] اردت من تسخير السحاب والهوا والمطر وتخريب الجماد واظهار النار والرعد والبرق وقهر كل حيوان اذا اردت ذالك فتاخذ`
  - *English*: "...all [...] summoning of the spiritual beings that overcome [...] such that you [...] whatever you wish of subjugating clouds, wind, and rain, destroying inanimate things, manifesting fire, thunder, and lightning, and subduing every animal. When you wish that, take..."
- **F54V_L17-18**: `[بيروح ...] ومثله [...] و [...] و [سمسم ابيض] و [...]`
  - *Mechanical*: `بيروجضبمي` / `ي` / `دمي` / `دمدمابيض` / `?`
  - *Reading*: `بيرو[ح] [...] و [س]م[س]م ابيض`
  - *English*: "...mandrake [...] and the like of it [...] and white sesame and..."

## Folio 55r (Gallica `f57` left, stamped `55`)

- **F55R_L01-03**: `[... ابيض] ودم [هدهد] دم [امراة] بكر ودم [...] [...] ومن الشيرج ما يعجنهم واصنع منهم اقراصا`
  - *Mechanical*: `جلمابيض` / `هدهد` / `امرات` / `وض?اده` / `وردف`
  - *English*: "...[white ...] and blood of a hoopoe, blood of a virgin woman, and blood of [...], and enough sesame oil to knead them, and make tablets from them."
- **F55R_L04-07**: `فاذا اردت ان تعمل العجايب والغرايب قدام من سالك فقل له [...] وحول وجهك و[دخن بقرص] وتكلم بالاسما تبتدي بالكلام وهذه الاسما تقول`
  - *Mechanical*: `??مض???ي?بي?` / `دجنبقرض` -> *Reading*: `د[خ]ن بقر[ص]`
  - *English*: "When you wish to perform wonders and marvels before one who asks you, say to him [...], turn your face away, fumigate with a tablet, and speak the Names..."
- **F55R_L08-15**: Clear Arabic invocation (`خصيطا منطا ينجا عليون هاينط...` ending `والسلام`).
- **F55R_L15-17 (Leaf 2 Recipe 5, Out-of-Sample Validation B)**:
  - `صفة [مرقد] [...] يوخذ [... وبنج] [...] وعاقر قرحا وقمع الخشخاش وسمسم ابيض`
  - *Mechanical*: `مرقد` / `جل` / `ا?يجب وبنج` / `?يضلكفجد` (Note: `0 M B FH 5` occupies the al-Antaki `افيون` slot, but `M`, `FH`, and empty `5` are kept as visually seen on `F55R_L16.png` without forcing `افيون`.)
  - *English*: "Recipe for a soporific [...]: take [... and henbane ...] and pellitory, poppy capsules, and white sesame..."

## Folio 55v (Gallica `f58` right)

- **F55V_L01-04**: Clear Arabic preparation (`اجزا سوا ويدقوا وينخلوا ويعجنوا بما الصفصاف الاخضر فانه غاية الشربة منه دانقا في خمر فانه غاية والسلام`).
- **F55V_L04-10 (Leaf 2 Recipe 6, Out-of-Sample Validation B)**:
  - `صفة [مرقد] يوخذ افيون مصري و [سوسن] وقشر الخشخاش من كل واحد جزو ويدقوا وينخلوا ويعجن بما الصفصاف الاخضر واتركه عندك ويعمل اقراصا بنصف درهم يعمل في خمر ويسقى فانه [يرقد ...] [وقته وساعته] والله اعلم بالصواب`
  - *Mechanical*: `مرقد` / `دجدن` / `يرق??ربو` / `وقتهودا?ته`
  - *Reading*: `صفة مرقد يؤخذ افيون مصري و [س]و[س]ن وقشر الخشخاش ... فانه يرقد ... وقته و[س]ا[ع]ته والله اعلم بالصواب`
  - *English*: "Recipe for a soporific: take Egyptian opium, iris/lily (*susan*), and poppy rind, one part each; pound, sift, knead with green willow water, keep by you, make half-dirham tablets, dissolve in wine and give to drink, and he will sleep [...] immediately and at that very hour. And God knows best what is right."
