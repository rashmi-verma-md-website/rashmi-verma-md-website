"""Patient-education pages for individual conditions.

Each entry: slug -> dict(title, card_title, description, summary, sections, urgent).
sections is a list of (heading, html) pairs. HTML is trusted (written here).
build.py turns each entry into <slug>.html and links the matching cards to it.
"""

CONDITION_PAGES = {
    "optic-neuritis": dict(
        title="Optic Neuritis",
        description="Optic neuritis explained: symptoms, causes including multiple sclerosis, NMOSD and MOGAD, testing, treatment and recovery. Neuro-ophthalmologist Dr. Rashmi Verma, Long Island.",
        summary="Optic neuritis is inflammation of the optic nerve, the cable that carries what the eye sees to the brain. It usually affects one eye and vision often improves over weeks to months, but finding the cause helps prevent further damage, protecting your vision and your long-term health.",
        sections=[
            ("Common symptoms", """<ul>
  <li>Blurred, dim or lost vision in one or both eyes that develops over hours to a few days</li>
  <li>Pain behind the eye, often worse when you move your eye</li>
  <li>Colors, especially red, looking faded or washed out</li>
  <li>A dark or blurry spot in the center of your vision</li>
</ul>
<p>In children, optic neuritis more often affects both eyes and may follow a viral illness.</p>"""),
            ("What causes it?", """<p>Optic neuritis happens when the immune system attacks the coating (myelin) around the optic nerve. It can be:</p>
<ul>
  <li><strong>Linked to multiple sclerosis (MS).</strong> Optic neuritis is sometimes the first sign of MS.</li>
  <li><strong>Part of another demyelinating disease,</strong> such as neuromyelitis optica spectrum disorder (NMOSD) or MOG antibody–associated disease (MOGAD). These need different treatment, so telling them apart is important.</li>
  <li><strong>Related to infection or other inflammatory conditions,</strong> such as cat scratch disease, Lyme disease, tuberculosis (TB) and sarcoidosis, to name a few.</li>
</ul>"""),
            ("How it is diagnosed", """<p>Dr. Verma checks your vision, color vision, pupils and the optic nerve, and may order:</p>
<ul>
  <li><strong>Visual field testing</strong> to map any blind spots</li>
  <li><strong>OCT imaging</strong> to measure swelling or thinning of the optic nerve</li>
  <li><strong>MRI of the brain and eye sockets</strong> to look for inflammation and signs of MS</li>
  <li><strong>Blood tests</strong> for antibodies linked to NMOSD and MOGAD, and other conditions, when appropriate</li>
</ul>"""),
            ("Treatment and recovery", """<p>Many people recover much of their vision over several weeks to months. High-dose steroids may be recommended to speed recovery, and prompt treatment is especially important when NMOSD or MOGAD is suspected. Some people notice that colors or contrast stay slightly different after recovery.</p>
<p>If tests suggest MS or another demyelinating disease, Dr. Verma works with your neurologist so you can start long-term treatment that lowers the risk of future attacks.</p>"""),
        ],
        urgent="Sudden vision loss needs to be checked the same day. If vision loss is accompanied by eye pain, weakness, numbness, trouble speaking or a severe headache, call 911.",
    ),
    "papilledema-iih": dict(
        title="Papilledema and Idiopathic Intracranial Hypertension (IIH)",
        description="Papilledema and idiopathic intracranial hypertension (IIH) explained: symptoms, causes, testing, treatment and vision monitoring. Neuro-ophthalmologist Dr. Rashmi Verma, Long Island.",
        summary="Papilledema is swelling of the optic nerves caused by raised pressure inside the skull. Idiopathic intracranial hypertension (IIH) is one of its most common causes. Without treatment, the pressure can permanently damage vision, often without warning.",
        sections=[
            ("Common symptoms", """<ul>
  <li>Headaches, often daily and sometimes worse when lying down, sleeping or in the morning</li>
  <li>Brief episodes of dimmed or lost vision lasting seconds, often when standing up or bending over</li>
  <li>A whooshing sound in the ears that pulses with the heartbeat, or ringing in your ears</li>
  <li>Double vision in some patients</li>
  <li>Blurred vision, a blind spot in your vision or loss of peripheral vision</li>
</ul>
<p>Some people have no symptoms, and the swelling is found during a routine eye exam.</p>"""),
            ("What causes it?", """<p>Papilledema can be caused by brain tumors, blood clots in the brain's veins, infections, bleeding or other conditions, so it always needs prompt brain imaging.</p>
<p>When no other cause is found, the diagnosis is <strong>idiopathic intracranial hypertension (IIH)</strong>. IIH is most common in young women, especially after recent weight gain, but it can also occur in older women, men and children. Some medicines, such as tetracycline antibiotics and high doses of vitamin A, can contribute.</p>"""),
            ("How it is diagnosed", """<ul>
  <li><strong>Dilated eye exam</strong> to see and grade the optic nerve swelling</li>
  <li><strong>OCT imaging</strong> to measure the swelling precisely</li>
  <li><strong>Visual field testing</strong> to check for loss of side vision</li>
  <li><strong>MRI of the brain and orbits and MR venography</strong> of the brain to look for other causes</li>
  <li><strong>Lumbar puncture (spinal tap)</strong> to measure the pressure of the fluid around the brain and send the fluid for lab testing</li>
</ul>"""),
            ("Treatment", """<ul>
  <li><strong>Medication</strong> called acetazolamide, which reduces the fluid that builds up pressure</li>
  <li><strong>Weight management,</strong> which can lower the pressure for many patients, in coordination with your nutritionist</li>
  <li><strong>Headache treatment,</strong> in coordination with your neurologist</li>
  <li><strong>Surgery when vision is at risk,</strong> such as a brain shunt, venous sinus stenting, or optic nerve sheath fenestration, performed by surgical colleagues</li>
</ul>
<p>Because vision can worsen without obvious symptoms, regular visits with visual field testing and OCT are an important part of care.</p>"""),
        ],
        urgent="If your vision is getting worse quickly, or you have a sudden severe headache, go to the nearest emergency room or call 911.",
    ),
    "double-vision": dict(
        title="Double Vision (Diplopia)",
        description="Double vision (diplopia) explained: one eye versus both eyes, causes such as cranial nerve palsies and myasthenia gravis, testing and treatment. Neuro-ophthalmologist Dr. Rashmi Verma, Long Island.",
        summary="Double vision, or diplopia, means seeing two images of one object. The images may be side by side, one above the other, or tilted. Finding the cause is important, because double vision can be the first sign of a nerve, muscle or brain problem.",
        sections=[
            ("One eye or both eyes?", """<p>Cover one eye, then the other.</p>
<ul>
  <li><strong>If the double vision goes away when either eye is covered,</strong> the eyes are not lined up. This is called binocular double vision, and it is the type a neuro-ophthalmologist evaluates.</li>
  <li><strong>If you still have double vision when you look with only one eye,</strong> the cause is usually in the eye itself, such as dry eye, cataract or a glasses prescription. Your regular eye doctor can help with this.</li>
</ul>"""),
            ("What causes it?", """<ul>
  <li><strong>Cranial nerve palsies:</strong> diabetes, high blood pressure, aneurysm, trauma, tumor or stroke can cause weakness of the nerves that move the eyes</li>
  <li><strong>Myasthenia gravis:</strong> an autoimmune condition that causes double vision and droopy eyelids that often worsen in the afternoon, evening and with fatigue</li>
  <li><strong>Thyroid eye disease:</strong> swelling and tightening of the eye muscles</li>
  <li><strong>Childhood eye misalignment (strabismus)</strong> that becomes harder to control over time</li>
  <li><strong>Conditions affecting the brainstem,</strong> such as stroke, tumor or multiple sclerosis</li>
</ul>"""),
            ("How it is diagnosed", """<p>Dr. Verma measures how your eyes line up in different directions using prisms, examines eye movements, eyelids and pupils, and checks for fatigue. Depending on the findings, blood tests or brain imaging may be needed.</p>"""),
            ("Treatment", """<ul>
  <li><strong>Treating the cause,</strong> such as myasthenia gravis or thyroid eye disease, along with other specialists as needed</li>
  <li><strong>Watchful waiting:</strong> many nerve palsies from diabetes or high blood pressure improve within about three months, with control of these medical conditions</li>
  <li><strong>Relief while you recover:</strong> patching one eye or temporary stick-on prism lenses</li>
  <li><strong>Prism glasses</strong> for long-term double vision</li>
  <li><strong>Referral for eye muscle surgery</strong> when double vision is stable and does not resolve</li>
</ul>"""),
        ],
        urgent="Call 911 if double vision starts suddenly together with a droopy eyelid, a severe headache, weakness, numbness, slurred speech or trouble swallowing.",
    ),
    "visual-field-loss": dict(
        title="Visual Field Loss",
        description="Visual field loss explained: patterns of side and central vision loss, causes such as stroke, pituitary tumors and optic nerve disease, testing and rehabilitation. Neuro-ophthalmologist Dr. Rashmi Verma, Long Island.",
        summary="Your visual field is everything you can see while looking straight ahead, including your peripheral vision. Loss of part of the visual field can come from damage anywhere along the pathway from the eye to the back of the brain. The pattern of loss helps recognize the underlying problem.",
        sections=[
            ("Signs you may notice", """<ul>
  <li>Bumping into things or people on one side</li>
  <li>Missing words or losing your place when reading</li>
  <li>People or cars seeming to appear out of nowhere</li>
  <li>Trouble driving or judging your surroundings</li>
</ul>
<p>If the vision changes are caused by a pituitary tumor, you may also have headaches or hormonal changes, such as changes in skin pigmentation or breast discharge.</p>
<p>Many people do not notice the loss at first, because the brain fills in the gaps.</p>"""),
            ("Common patterns and causes", """<ul>
  <li><strong>Loss in one eye:</strong> usually a problem with the retina or optic nerve, such as optic neuritis, glaucoma or reduced blood flow to the optic nerve</li>
  <li><strong>Loss of the outer side of vision in both eyes:</strong> often from pressure on the optic chiasm, where the optic nerves cross, most commonly by a pituitary tumor</li>
  <li><strong>Loss of the same side of vision in both eyes (hemianopia):</strong> from damage behind the optic chiasm, such as stroke, tumor or head injury</li>
</ul>"""),
            ("How it is diagnosed", """<ul>
  <li><strong>Automated visual field testing</strong> to map exactly which areas are affected</li>
  <li><strong>OCT imaging</strong> of the optic nerve and retina</li>
  <li><strong>A complete neuro-ophthalmic exam</strong></li>
  <li><strong>MRI of the brain and orbits</strong> plus any other imaging as needed to find the cause</li>
</ul>"""),
            ("Treatment and rehabilitation", """<p>Treatment focuses on the cause. For example, vision may improve after treatment of a pituitary tumor, and some loss after stroke improves in the first months.</p>
<p>When loss is permanent, rehabilitation can help you make the most of the vision you have: scanning techniques, reading strategies, prism glasses and referral to low vision and occupational therapy services. Dr. Verma can also advise you about driving safety.</p>"""),
        ],
        urgent="Sudden loss of vision in one or both eyes can be a sign of stroke. Call 911 right away.",
    ),
    "optic-neuropathies": dict(
        title="Ischemic and Other Optic Neuropathies",
        description="Optic neuropathies explained: ischemic optic neuropathy (NAION), giant cell arteritis, compressive, traumatic, hereditary (LHON) and toxic or nutritional causes, testing and treatment. Neuro-ophthalmologist Dr. Rashmi Verma, Long Island.",
        summary="An optic neuropathy is damage to the optic nerve, the cable that carries visual information from the eye to the brain. The damage can come from reduced or obstructed blood flow, pressure on the nerve, injury, inherited conditions, toxins or a lack of certain vitamins. Finding the cause quickly can protect the other eye and sometimes help in stabilizing vision in the affected eye.",
        sections=[
            ("Common symptoms", """<ul>
  <li>Sudden, painless vision loss in one eye (rarely both eyes), often noticed on waking</li>
  <li>Loss of the upper or lower half of vision, or complete loss of vision, in one eye</li>
  <li>Colors looking faded or washed out</li>
  <li>Slowly worsening vision in one or both eyes</li>
</ul>
<p>If you are over 50, watch for headache, scalp tenderness, jaw pain when chewing, fatigue, fever or weight loss. These can be signs of <strong>giant cell arteritis</strong>, which needs treatment right away.</p>"""),
            ("Types and causes", """<ul>
  <li><strong>Non-arteritic ischemic optic neuropathy (NAION):</strong> the most common cause of sudden optic nerve damage in adults over 50. It is linked to diabetes, high blood pressure, high cholesterol, sleep apnea, certain medications, and a small, crowded optic nerve.</li>
  <li><strong>Arteritic ischemic optic neuropathy:</strong> caused by giant cell arteritis, an inflammation of blood vessels. Without prompt treatment it can cause blindness in both eyes.</li>
  <li><strong>Posterior ischemic optic neuropathy (PION):</strong> reduced blood flow farther back along the nerve, sometimes after major surgery, severe blood loss or giant cell arteritis.</li>
  <li><strong>Compressive optic neuropathy:</strong> pressure on the nerve from a tumor, an aneurysm or swollen eye muscles in thyroid eye disease.</li>
  <li><strong>Traumatic optic neuropathy:</strong> injury to the nerve from a blow to the head or face.</li>
  <li><strong>Hereditary optic neuropathies,</strong> such as Leber's hereditary optic neuropathy (LHON) and dominant optic atrophy.</li>
  <li><strong>Toxic and nutritional optic neuropathies:</strong> from heavy alcohol or tobacco use, methanol, low vitamin B12, folate or copper, or certain medicines such as ethambutol and amiodarone.</li>
</ul>"""),
            ("How it is diagnosed", """<ul>
  <li><strong>A complete neuro-ophthalmic exam</strong> of vision, color vision, pupils and the optic nerve</li>
  <li><strong>Visual field testing</strong> and <strong>OCT imaging</strong> to measure the damage and follow it over time</li>
  <li><strong>Blood tests,</strong> including inflammation markers when giant cell arteritis is a concern, and vitamin levels when needed</li>
  <li><strong>Temporal artery biopsy or ultrasound</strong> to confirm giant cell arteritis</li>
  <li><strong>MRI</strong> to look for compression or inflammation</li>
  <li><strong>Genetic testing</strong> when a hereditary cause is suspected</li>
</ul>"""),
            ("Treatment", """<ul>
  <li><strong>Giant cell arteritis:</strong> high-dose IV steroids started right away, in the emergency room or hospital, to protect the other eye, with long-term care coordinated with rheumatology</li>
  <li><strong>NAION:</strong> there is no proven treatment to restore vision, but some people improve on their own. Controlling blood pressure, diabetes, cholesterol and sleep apnea helps protect the other eye.</li>
  <li><strong>Compressive causes:</strong> treating the tumor, aneurysm or thyroid eye disease, often with neurosurgery or other specialists</li>
  <li><strong>Toxic and nutritional causes:</strong> stopping the cause and replacing missing vitamins, which can allow vision to recover</li>
  <li><strong>Hereditary causes:</strong> genetic counseling, support and low vision services</li>
</ul>"""),
        ],
        urgent="If you are over 50 and have new vision loss, especially with headache, scalp tenderness or jaw pain when chewing, go to the emergency room the same day. Giant cell arteritis can cause rapid and permanent vision loss in both eyes within days.",
    ),
    "cranial-nerve-palsies": dict(
        title="Cranial Nerve Palsies",
        description="Third, fourth and sixth cranial nerve palsies explained: double vision, droopy eyelid, causes such as diabetes, high blood pressure and aneurysm, testing and treatment. Neuro-ophthalmologist Dr. Rashmi Verma, Long Island.",
        summary="Three cranial nerves, the 3rd, 4th and 6th, control the muscles that move your eyes. When one of them is weak (a palsy), the eyes no longer line up, which causes double vision. A 3rd nerve palsy can also cause a droopy eyelid and a large pupil.",
        sections=[
            ("Which nerve is affected?", """<ul>
  <li><strong>3rd nerve palsy:</strong> a droopy eyelid, the eye turned out and sometimes down, double vision, and sometimes a large pupil</li>
  <li><strong>4th nerve palsy:</strong> double vision with one image above the other or tilted, often worse when looking down or reading. People often tilt their head to make it better.</li>
  <li><strong>6th nerve palsy:</strong> side-by-side double vision that is worse when looking into the distance or toward the affected side</li>
</ul>"""),
            ("What causes it?", """<ul>
  <li><strong>Reduced blood flow to the nerve</strong> in people with diabetes, high blood pressure or high cholesterol. This is the most common cause in adults over 50.</li>
  <li><strong>Brain aneurysm,</strong> especially in a 3rd nerve palsy with a large pupil</li>
  <li><strong>Head injury</strong></li>
  <li><strong>Tumors</strong> or other masses pressing on the nerve</li>
  <li><strong>Raised pressure inside the skull,</strong> which can cause a 6th nerve palsy</li>
  <li><strong>Stroke, inflammation, infection or giant cell arteritis</strong></li>
  <li><strong>A long-standing 4th nerve weakness from birth</strong> that becomes harder to control later in life</li>
</ul>"""),
            ("How it is diagnosed", """<p>Dr. Verma examines your eye movements, eyelids and pupils, and measures how your eyes line up in different directions using prisms. Depending on your age, symptoms and findings, she may order blood tests or brain and blood vessel imaging, such as MRI, MRA or CT angiography.</p>"""),
            ("Treatment", """<ul>
  <li><strong>Treating the cause,</strong> such as controlling blood sugar and blood pressure, or treating an aneurysm or tumor with neurosurgery</li>
  <li><strong>Watchful waiting:</strong> palsies from reduced blood flow usually improve on their own within about three months</li>
  <li><strong>Relief while you recover:</strong> patching one eye or temporary stick-on prism lenses</li>
  <li><strong>Prism glasses</strong> for double vision that lasts</li>
  <li><strong>Referral for eye muscle or eyelid surgery</strong> when the palsy is stable and does not recover</li>
</ul>"""),
        ],
        urgent="Go to the emergency room right away if you have a new droopy eyelid with double vision or a large pupil, or if double vision comes with a severe headache. These can be signs of a brain aneurysm.",
    ),
    "ocular-myasthenia": dict(
        title="Ocular Myasthenia Gravis",
        description="Ocular myasthenia gravis explained: drooping eyelids and double vision that change through the day, testing, treatment and warning signs. Neuro-ophthalmologist Dr. Rashmi Verma, Long Island.",
        summary="Myasthenia gravis is an autoimmune condition in which the immune system blocks the signals between nerves and muscles, so muscles tire easily. In ocular myasthenia, it affects only the muscles of the eyelids and eyes. In some people it later spreads to other muscles in the body.",
        sections=[
            ("Common symptoms", """<ul>
  <li>Drooping of one or both eyelids</li>
  <li>Double vision</li>
  <li>Symptoms that come and go, are often better in the morning, and get worse later in the day or when you are tired</li>
  <li>Symptoms that can switch from one eye to the other</li>
</ul>"""),
            ("Warning signs that it is spreading", """<p>Tell your doctor right away about trouble swallowing or chewing, slurred or nasal speech, weakness in your neck, arms or legs, or shortness of breath. Many people whose myasthenia starts in the eyes develop these symptoms, most often within the first two years.</p>"""),
            ("How it is diagnosed", """<ul>
  <li><strong>An exam</strong> that checks how your eyelids and eye movements tire with sustained effort, sometimes with an ice pack test and with prisms</li>
  <li><strong>Blood tests</strong> for antibodies linked to myasthenia</li>
  <li><strong>Nerve and muscle testing (single fiber EMG),</strong> arranged with neurology when needed</li>
  <li><strong>A chest CT scan</strong> to check for a tumor of the thymus gland, which can be linked to myasthenia</li>
  <li><strong>Thyroid tests,</strong> because thyroid eye disease can look similar and the two can occur together</li>
</ul>"""),
            ("Treatment", """<ul>
  <li><strong>Pyridostigmine,</strong> a medicine that helps nerve signals reach the muscles</li>
  <li><strong>Steroids or other immune-calming medicines,</strong> which can control symptoms and may lower the chance of the disease spreading</li>
  <li><strong>Surgery to remove the thymus gland</strong> for some patients</li>
  <li><strong>Prisms, patching or eyelid supports</strong> to help with double vision and drooping</li>
</ul>
<p>Dr. Verma works closely with your neurologist to manage myasthenia and watch for signs that it is affecting other muscles.</p>"""),
        ],
        urgent="Call 911 if you have trouble breathing, cannot swallow, or have sudden weakness in your arms, legs or neck. These can be signs of a myasthenic crisis.",
    ),
    "vision-after-stroke": dict(
        title="Vision Changes After Stroke",
        description="Vision changes after stroke explained: hemianopia, visual neglect, double vision and cortical visual impairment, testing, rehabilitation and driving. Neuro-ophthalmologist Dr. Rashmi Verma, Long Island.",
        summary="Much of the brain is involved in vision, so a stroke can affect how you see even when the eyes themselves are healthy. Understanding exactly what has changed is the first step towards rehabilitation.",
        sections=[
            ("Common vision problems after stroke", """<ul>
  <li><strong>Hemianopia:</strong> loss of half of your vision on one side, right or left, in both eyes</li>
  <li><strong>Quadrantanopia:</strong> loss of a quarter of the field of vision, often described as "pie in the sky" or "pie on the floor"</li>
  <li><strong>Visual neglect:</strong> not being able to notice things on one side, even when the eyes can see them</li>
  <li><strong>Double vision or jumpy vision</strong> from strokes affecting the brainstem, which cause abnormal eye movements</li>
  <li><strong>Trouble reading,</strong> recognizing faces, judging distances or appreciating movement</li>
  <li><strong>Cortical visual impairment:</strong> reduced or lost vision from damage to the visual centers of the brain</li>
  <li><strong>Seeing things that are not there,</strong> such as patterns or figures, sometimes even animals or people, in the area of lost vision. This is common, especially with severe vision loss, is not a sign of a mental illness, and is called Charles Bonnet syndrome.</li>
</ul>"""),
            ("How it is diagnosed", """<ul>
  <li><strong>Visual field testing</strong> to map exactly what has been lost</li>
  <li><strong>A complete and dilated neuro-ophthalmic exam,</strong> including eye movements and alignment</li>
  <li><strong>Review of your brain imaging</strong> to match the vision changes to the area of the stroke, and new imaging including MRI as needed</li>
</ul>"""),
            ("Recovery and rehabilitation", """<p>Some vision may return in the first few months, up to a year, after a stroke. Visual rehabilitation can help you adapt to the remaining loss:</p>
<ul>
  <li><strong>Scanning training</strong> to look more effectively toward the missing side</li>
  <li><strong>Reading strategies</strong> such as line guides and markers</li>
  <li><strong>Referral to low vision and occupational therapy services</strong></li>
  <li><strong>Advice about driving safety,</strong> since field loss can affect whether it is safe and legal to drive</li>
  <li><strong>Prism glasses,</strong> which help only rarely, for some types of field loss or double vision</li>
</ul>
<p>Dr. Verma works with your neurologist and rehabilitation team as part of your stroke care.</p>"""),
        ],
        urgent="Sudden central or peripheral vision loss, double vision, weakness, numbness, facial drooping or trouble speaking can be signs of a new stroke. Call 911 right away, instead of waiting to contact your doctor.",
    ),
    "visual-snow": dict(
        title="Visual Snow",
        description="Visual snow syndrome explained: constant TV-static vision, afterimages, light sensitivity and night vision problems, testing and management. Neuro-ophthalmologist Dr. Rashmi Verma, Long Island.",
        summary="Visual snow is the constant visualization of tiny flickering dots, like the static on an old television, across your whole field of vision, with your eyes open or closed. It is thought to come from how the brain processes vision, not from damage to the eyes. It is not dangerous and does not cause blindness, but can be bothersome.",
        sections=[
            ("Common symptoms", """<p>Visual snow syndrome is diagnosed when the static is present all or most of the time for many months, though some people have had it for as long as they can remember. There can also be:</p>
<ul>
  <li><strong>Afterimages or trails</strong> that linger after looking at or away from an object</li>
  <li><strong>More noticeable floaters,</strong> flashes or tiny moving dots against a bright background light or certain surfaces</li>
  <li><strong>Sensitivity to light</strong></li>
  <li><strong>Trouble seeing at night</strong></li>
</ul>
<p>Many people with visual snow also have migraine or ringing in the ears (tinnitus).</p>"""),
            ("How it is diagnosed", """<p>The diagnosis is based on your description of the symptoms and a careful neuro-ophthalmic exam to rule out other conditions that can cause similar symptoms, such as migraine aura, retinal disease or medication side effects. Visual field testing, OCT imaging and brain imaging help to exclude these, as well as any other condition responsible for your symptoms.</p>"""),
            ("Managing visual snow", """<ul>
  <li><strong>Helping you to understand the condition,</strong> which many people find reassuring</li>
  <li><strong>Tinted glasses,</strong> which help some people with light sensitivity</li>
  <li><strong>Treating associated conditions like migraine, anxiety and sleep problems,</strong> which helps improve symptoms</li>
  <li><strong>Medication,</strong> which helps some people. There is no single proven treatment yet, however, and research is ongoing.</li>
</ul>"""),
        ],
        urgent="Visual snow itself is not an emergency. But if you have a sudden new change in your vision, double vision or vision loss, especially with weakness, numbness, trouble speaking or a severe headache, call 911.",
    ),
    "blepharospasm-hemifacial-spasm": dict(
        title="Blepharospasm and Hemifacial Spasm",
        description="Blepharospasm and hemifacial spasm explained: involuntary eyelid closing and facial twitching, causes, testing and Botox treatment. Neuro-ophthalmologist Dr. Rashmi Verma, Long Island.",
        summary="Blepharospasm and hemifacial spasm both cause the muscles around the eyes to squeeze or twitch without your control. They are both different conditions, but can usually be treated well with Botox injections in the office.",
        sections=[
            ("Blepharospasm", """<p>Benign essential blepharospasm affects <strong>both eyes</strong>. It is a type of dystonia, a movement disorder that starts in the brain.</p>
<ul>
  <li>Frequent blinking, dry eyes, eye irritation or sensitivity to light can be the first symptoms</li>
  <li>Later, forceful eyelid closing that can make it hard to read, drive or even find your way around when walking</li>
  <li>Often worse with bright light, stress or tiredness, and better with sleep or when focusing on a task</li>
</ul>"""),
            ("Hemifacial spasm", """<p>Hemifacial spasm affects <strong>one side of the face</strong>.</p>
<ul>
  <li>Twitching that often starts around one eye and can involve the cheek and corner of the mouth on the same side</li>
  <li>Spasms that can continue during sleep</li>
  <li>Usually caused by a blood vessel pressing on the facial nerve, and rarely by a tumor</li>
</ul>"""),
            ("How it is diagnosed", """<p>Dr. Verma diagnoses these conditions with a careful history and exam. An MRI of the brain, orbits and face is usually done to look at the facial nerve, as well as to exclude any other brain conditions. Dry eye and eyelid problems that can trigger or worsen blinking are also evaluated and appropriately managed.</p>"""),
            ("Treatment", """<ul>
  <li><strong>Botox (onabotulinumtoxinA) injections</strong> in the office relax the overactive muscles. The effect usually starts within a few days and lasts about three months, and repeat injections are needed.</li>
  <li><strong>Possible side effects</strong> are usually mild and temporary, such as bruising, a droopy eyelid, dry eye or double vision.</li>
  <li><strong>Dry eye treatment and tinted glasses</strong> can reduce triggers.</li>
  <li><strong>Surgery</strong> is an option for some people: a procedure to move the blood vessel off the facial nerve for hemifacial spasm.</li>
</ul>"""),
        ],
        urgent="Blepharospasm and hemifacial spasm are typically not emergencies. But sudden weakness or drooping of one side of the face, rather than twitching, can be a sign of stroke. Call 911 right away.",
    ),
    "unexplained-vision-loss": dict(
        title="Unexplained Vision Loss",
        description="Unexplained vision loss: when a routine eye exam cannot find the cause, possible causes in the optic nerve, retina and brain, and how a neuro-ophthalmic evaluation helps. Neuro-ophthalmologist Dr. Rashmi Verma, Long Island.",
        summary="Sometimes a routine eye exam, or even visits to other eye specialists, cannot find the reason for reduced, changed or lost vision. A neuro-ophthalmologist looks beyond the eye itself, at the optic nerve, the visual pathways and the brain, to find answers.",
        sections=[
            ("Possible causes", """<ul>
  <li><strong>Optic nerve problems</strong> that can be subtle early on, such as reduced blood flow (ischemia), inflammation, compression, inherited conditions, or toxic and nutritional causes</li>
  <li><strong>Retinal conditions</strong> that are hard to see on a standard office exam</li>
  <li><strong>Problems in the visual pathways of the brain,</strong> such as stroke, tumor or inflammation</li>
  <li><strong>Functional vision loss,</strong> a real and common condition in which the visual system is not working properly even though the eyes and brain are structurally healthy. It often improves once it is recognized.</li>
</ul>"""),
            ("How it is diagnosed", """<p>Dr. Verma takes a detailed history and performs a complete neuro-ophthalmic exam. Testing may include, but is not limited to:</p>
<ul>
  <li><strong>Visual field testing</strong> and <strong>OCT imaging</strong> of the optic nerve and retina</li>
  <li><strong>Color vision</strong> and other detailed vision tests</li>
  <li><strong>MRI and blood tests</strong> to find a cause for your visual symptoms</li>
  <li><strong>You might also need electrical tests of the retina and visual pathways (ERG and VEP),</strong> arranged when needed</li>
</ul>"""),
            ("What to bring", """<p>Records from your previous eye exams, test results and any MRI or CT reports and images help Dr. Verma see how your vision has changed over time.</p>"""),
        ],
        urgent="Sudden vision loss or changes in vision need to be checked the same day. If they come with weakness, numbness, trouble speaking or a severe headache, call 911.",
    ),
    "unequal-pupils": dict(
        title="Unequal or Abnormal Pupils",
        description="Unequal pupils (anisocoria) explained: harmless causes, Adie's tonic pupil, Horner syndrome and third nerve palsy, testing and when to seek care. Neuro-ophthalmologist Dr. Rashmi Verma, Long Island.",
        summary="The pupils are the black circles in the center of the eyes that get larger or smaller to control the amount of light going in the eye. Pupils of different sizes in each eye are called anisocoria. It can be harmless, but sometimes it is a sign of a more serious neurological problem that needs attention.",
        sections=[
            ("Common causes", """<ul>
  <li><strong>Physiologic anisocoria:</strong> a small, harmless difference in pupil size that can be seen in about one in five people</li>
  <li><strong>Medicines and eye drops,</strong> such as some motion sickness patches, breathing treatments and dilating drops, which can enlarge one pupil</li>
  <li><strong>Previous eye injury, inflammation or surgery</strong></li>
  <li><strong>Adie's tonic pupil:</strong> one larger pupil that reacts slowly to light and can make focusing up close harder.</li>
  <li><strong>Horner syndrome:</strong> one smaller pupil with a slightly droopy eyelid. It can come from a problem anywhere along a nerve pathway that runs from the brain, down the neck and into the chest, such as a tear in a neck artery, stroke or a tumor.</li>
  <li><strong>3rd nerve palsy:</strong> one larger pupil with a droopy eyelid and double vision, which can be caused by a brain aneurysm, or by uncontrolled diabetes or high blood pressure, among other causes</li>
</ul>"""),
            ("How it is diagnosed", """<ul>
  <li><strong>Measuring the pupils</strong> in bright and dim light in the office</li>
  <li><strong>Looking at old photos</strong> of you, which can show how long the difference has been there. Please bring a few close-up ones if you can.</li>
  <li><strong>Eye drop tests</strong> that help tell the causes apart</li>
  <li><strong>Imaging of the head, neck or chest</strong> when a more serious cause is suspected</li>
</ul>"""),
            ("Treatment", """<p>Treatment depends on the cause. Harmless differences need no treatment. Reading glasses can help with focusing problems from Adie's pupil. Imaging studies such as MRI and CT angiography of the head and neck are usually needed to diagnose or exclude more serious problems. Dr. Verma coordinates the work-up and treatment with neurology, neurosurgery or other specialists as needed.</p>"""),
        ],
        urgent="Go to the emergency room right away if unequal pupils appear suddenly with a droopy eyelid, double vision, a severe headache, neck or face pain, or altered consciousness.",
    ),
    "migraine-visual-symptoms": dict(
        title="Migraine with Visual Symptoms",
        description="Migraine with visual aura explained: zigzag lines, blind spots and other visual symptoms, aura without headache, when to worry, and treatment. Neuro-ophthalmologist Dr. Rashmi Verma, Long Island.",
        summary="Many people with migraine have visual symptoms, called aura, before, during, or after a headache, and some might have aura with no headache at all. Aura is disturbing but usually harmless; however, certain neurological conditions can present with similar symptoms and need a careful evaluation.",
        sections=[
            ("Common visual symptoms", """<ul>
  <li>Shimmering or flickering zigzag lines, often in a crescent shape</li>
  <li>A blind spot that slowly grows and moves across your vision</li>
  <li>Symptoms that build over several minutes and usually last 5 to 60 minutes</li>
  <li>Symptoms seen in the same half of vision in both eyes, even with one eye closed</li>
  <li>Sensitivity to light during a migraine</li>
</ul>
<p>Aura without headache becomes more common with age and can be the only sign of migraine.</p>"""),
            ("Why see a neuro-ophthalmologist?", """<p>Other conditions can cause visual symptoms that look like migraine aura, including a mini-stroke (TIA), retinal problems, seizures, visual snow and raised pressure in the skull. Dr. Verma's exam and testing help to confirm or rule out vision- or life-threatening conditions.</p>"""),
            ("How it is diagnosed", """<p>Visual field testing, OCT imaging, plus brain or blood vessel imaging are needed for a detailed evaluation. The diagnosis is also based on a detailed description of your symptoms and a complete eye and neurological exam.</p>"""),
            ("Treatment", """<ul>
  <li><strong>Finding and avoiding triggers,</strong> such as poor sleep, skipped meals, dehydration, stress, and certain foods</li>
  <li><strong>Medications</strong> to treat attacks and, for frequent migraine, to prevent them, in coordination with your neurologist or primary care doctor</li>
  <li><strong>Talking with your doctor about birth control:</strong> for women who have migraine with aura, estrogen-containing birth control can raise the risk of stroke</li>
</ul>
<p>If brain imaging finds another cause for your symptoms, appropriate treatment is started.</p>"""),
        ],
        urgent="Call 911 if visual symptoms are associated with weakness, numbness, trouble speaking or confusion, or with a sudden severe headache. Get checked promptly if you have a first-ever aura after age 50 or an aura that lasts more than an hour.",
    ),
}
