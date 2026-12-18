import sys; sys.path.insert(0,'/tmp/w')
from olib import *
refs=[
 P('basura2020','32267799','10.1177/0194599820909438','Basura GJ, Adams ME, Monfared A, et al','Clinical Practice Guideline: Ménière\'s Disease','Otolaryngol Head Neck Surg',2020,'AAO-HNSF clinical practice guideline','Guideline'),
 P('lopez2015','25882471','10.3233/VES-150549','Lopez-Escamez JA, Carey J, Chung WH, et al','Diagnostic criteria for Menière\'s disease','J Vestib Res',2015,'International consensus (Bárány Society and others)','5'),
 SP('sp_md','NBK536955','Bowers E, Winters R','Meniere Disease',2026),
 P('adrion2016','26797774','10.1136/bmj.h6816','Adrion C, Fischer CS, Wagner J, et al','Efficacy and safety of betahistine treatment in patients with Meniere\'s disease: primary results of a long term, multicentre, double blind, randomised, placebo controlled, dose defining trial (BEMED trial)','BMJ',2016,'RCT, 221 patients','2'),
 P('patel2016','27865535','10.1016/S0140-6736(16)31461-1','Patel M, Agarwal K, Arshad Q, et al','Intratympanic methylprednisolone versus gentamicin in patients with unilateral Ménière\'s disease: a randomised, double-blind, comparative effectiveness trial','Lancet',2016,'Double-blind RCT, 60 patients','2'),
 P('webster2023g','36847592','10.1002/14651858.CD015246.pub2','Webster KE, Galbraith K, Lee A, et al','Intratympanic gentamicin for Ménière\'s disease','Cochrane Database Syst Rev',2023,'Cochrane review, 5 RCTs (137 participants)','1'),
 P('webster2023s','36827524','10.1002/14651858.CD015171.pub2','Webster KE, Galbraith K, Harrington-Benton NA, et al','Systemic pharmacological interventions for Ménière\'s disease','Cochrane Database Syst Rev',2023,'Cochrane review, 10 RCTs (848 participants)','1'),
 P('lee2023','36825750','10.1002/14651858.CD015249.pub2','Lee A, Webster KE, George B, et al','Surgical interventions for Ménière\'s disease','Cochrane Database Syst Rev',2023,'Cochrane review, 2 RCTs (178 participants)','1'),
 P('connor2023','37171493','10.1007/s00330-023-09651-8','Connor S, Grzeda MT, Jamshidi B, et al','Delayed post gadolinium MRI descriptors for Meniere\'s disease: a systematic review and meta-analysis','Eur Radiol',2023,'Diagnostic meta-analysis, 66 studies (3,073 ears)','2'),
 P('wu2024','39329015','10.3389/fneur.2024.1471010','Wu X, Shui J, Liu C, et al','Comparative efficacy of intratympanic gentamicin and intratympanic corticosteroid in the treatment of Meniere\'s disease: a systematic review and meta-analysis','Front Neurol',2024,'Meta-analysis, 12 studies (694 patients)','2'),
 P('sharifi2026','41194325','10.1097/MAO.0000000000004682','Sharifi A, Sajjadi H, Steenerson KK, et al','Comparing Intratympanic to Surgical Management in Refractory Meniere Disease: A Systematic Review Plus Network Meta-analysis','Otol Neurotol',2026,'Network meta-analysis, 16 studies (853 participants)','2'),
 P('chun2026','42420191','10.1002/lary.70736','Chun WB, Nguyen SA, Mills JF, et al','Intervention Outcomes for Meniere\'s Disease: An Umbrella Review','Laryngoscope',2026,'Umbrella review','1'),
]
keys={'basura2020','lopez2015','adrion2016','patel2016','webster2023g','webster2023s','connor2023','sharifi2026','chun2026'}
S=[
('Epidemiology',[
 lambda c:f"**Prevalence:** 3.5 to 513 per 100,000 worldwide; about 190 per 100,000 in the US; rises from 61 per 100,000 at 18 to 34 years to 440 per 100,000 at 65 or older {c('sp_md')}.",
 lambda c:f"**Who:** mean age at diagnosis 49 to 60; under 3% of cases before 18; mostly White, Northern European ancestry; equal sex or modest female excess {c('sp_md')}.",
 lambda c:f"**Associations:** migraine (OR 1.74), airway allergy (OR 2.27), autoimmune thyroid disease (OR 1.35); familial in 6% to 10% {c('sp_md')}.",
 lambda c:f"**Bilateral disease:** up to 35% at 10 years and 47% at 20 years {c('sp_md')}.",
]),
('Pathophysiology',[
 lambda c:f"**Molecular and genetic:** familial genes (OTOG in up to 33% of familial cases, MYO7A, TECTA, DTNA) affect inner ear extracellular structures; autoinflammatory cytokines (IL-1 beta, TNF-alpha) are raised {c('sp_md')}.",
 lambda c:f"**Tissue:** endolymphatic hydrops is found in 97% of temporal bones with Ménière disease, but also in people without symptoms; it may be a marker rather than the cause {c('sp_md')}.",
 lambda c:f"**Organ:** impaired endolymph absorption by the endolymphatic sac distends the scala media; endolymph flow into the utricle and canals through the valve of Bast may trigger vertigo attacks {c('sp_md')}.",
 lambda c:f"**Course:** fluctuating, then permanent low-frequency sensorineural loss; late drop attacks (Tumarkin crises) from otolith involvement {c('sp_md')}.",
]),
('Presenting findings',[
 lambda c:f"**Definite Ménière disease:** 2 or more spontaneous vertigo attacks of 20 minutes to 12 hours, audiometric low- to mid-frequency sensorineural loss in the ear, and fluctuating hearing loss, tinnitus or fullness in that ear {c('lopez2015')}{c('basura2020')}.",
 lambda c:f"**Probable:** episodic vertigo or dizziness with fluctuating aural symptoms lasting 20 minutes to 24 hours {c('lopez2015')}.",
 lambda c:f"**Exam:** usually normal between attacks {c('basura2020')}.",
 lambda c:f"**Red flags:** vertigo longer than 12 hours or with headache, photophobia or aura (vestibular migraine); progressive or asymmetric loss without episodes (retrocochlear lesion); rapidly progressive bilateral loss (autoimmune) {c('sp_md')}.",
]),
('Differential diagnosis',[
 lambda c:f"**Vestibular migraine:** most common mimic, younger women {c('sp_md')}.",
 lambda c:f"**Vestibular schwannoma and other retrocochlear lesions:** asymmetric loss; need MRI {c('sp_md')}{c('basura2020')}.",
 lambda c:f"**Vestibular neuritis, labyrinthitis, otosyphilis, autoimmune inner ear disease** {c('sp_md')}.",
 lambda c:f"**BPPV and TIA:** seconds-long positional vertigo; vascular risk factors {c('basura2020')}.",
]),
('Complete workup',[
 lambda c:f"**Audiometry:** required to document low- to mid-frequency sensorineural loss {c('basura2020')}{c('lopez2015')}.",
 lambda c:f"**MRI internal auditory canals with contrast:** to exclude retrocochlear lesions in asymmetric loss {c('basura2020')}{c('sp_md')}.",
 lambda c:f"**Delayed gadolinium MRI for hydrops:** perilymphatic enhancement plus hydrops gave 87% sensitivity and 91% specificity {c('connor2023')}.",
 lambda c:f"**Vestibular tests:** cervical VEMP abnormal in about 76% and ocular VEMP in about 70%; electrocochleography abnormal in 55% to 68% {c('sp_md')}. Not needed for diagnosis {c('basura2020')}.",
]),
('Clinical decision-making pathway',[
 lambda c:f"**Step 1.** Diagnose clinically with audiometry; image when hearing is asymmetric {c('basura2020')}{c('lopez2015')}. Evidence: guideline.",
 lambda c:f"**Step 2.** Educate; limit salt, caffeine and alcohol; treat attacks with short-term vestibular suppressants {c('basura2020')}{c('sp_md')}. Evidence: guideline, observational.",
 lambda c:f"**Step 3.** Maintenance: diuretics or betahistine may be offered {c('basura2020')}{c('webster2023s')}. Evidence: level 1, low certainty.",
 lambda c:f"**Step 4.** Refractory, hearing to protect: intratympanic steroid {c('patel2016')}{c('basura2020')}. Evidence: level 2.",
 lambda c:f"**Step 5.** Still refractory: intratympanic gentamicin, endolymphatic sac surgery, vestibular nerve section, or labyrinthectomy if hearing is nonserviceable {c('basura2020')}{c('sharifi2026')}. Evidence: level 2 to 5.",
]),
('Treatment',[
 lambda c:f"**Diet:** sodium 1,500 to 2,300 mg a day, limit caffeine and alcohol; no trials show this prevents attacks {c('sp_md')}.",
 lambda c:f"**Diuretics:** hydrochlorothiazide with triamterene, or spironolactone, are common first-line options {c('sp_md')}; trial evidence is very low certainty {c('webster2023s')}.",
 lambda c:f"**Betahistine (BEMED):** 24 mg twice daily or 48 mg three times daily did not reduce attacks vs placebo over 9 months; all groups improved {c('adrion2016')}. Not FDA approved {c('sp_md')}.",
 lambda c:f"**Intratympanic methylprednisolone vs gentamicin:** attacks in the final 6 months of follow-up fell 90% vs 87%, no significant difference {c('patel2016')}.",
 lambda c:f"**Gentamicin vs steroid (pooled):** better vertigo control with gentamicin (RR 1.36), better hearing with steroid {c('wu2024')}. Gentamicin vs placebo is very low certainty {c('webster2023g')}.",
 lambda c:f"**Umbrella review:** gentamicin controls vertigo in 89% but 23% report worse hearing; sac decompression 75% to 82% early control that declines {c('chun2026')}.",
 lambda c:f"**Vestibular nerve section:** better hearing than gentamicin (PTA 16.9 dB) with similar vertigo control {c('sharifi2026')}.",
 lambda c:f"**Surgery evidence:** RCTs of tubes and sac surgery are too small for conclusions {c('lee2023')}.",
]),
('Consultations and multidisciplinary care',[
 lambda c:f"**Otology or neurotology:** refractory disease, ablative treatment {c('basura2020')}.",
 lambda c:f"**Audiology:** serial audiograms, hearing aids; cochlear implants for profound loss {c('chun2026')}.",
 lambda c:f"**Vestibular therapy, neurology (migraine), dietitian, mental health** {c('sp_md')}{c('basura2020')}.",
]),
('Teaching pearls and practical tips',[
 "**Mnemonic VERTIGO-20** (Otobrain mnemonic, not from the literature): Vertigo 20 minutes to 12 hours, Ear fullness, Roaring tinnitus, Tone loss low frequency, Image if asymmetric, Gentamicin last, Others (migraine) first excluded.",
 lambda c:f"**Pearl:** no audiogram, no definite Ménière disease {c('lopez2015')}.",
 lambda c:f"**Pearl:** drop attacks without loss of consciousness are highly specific for Ménière disease {c('sp_md')}.",
 lambda c:f"**Pitfall:** missing vestibular migraine, the commonest mimic {c('sp_md')}.",
 lambda c:f"**Pitfall:** ablating the only or better hearing ear; bilateral disease develops in a third or more {c('sp_md')}.",
]),
('Current research and recent advances',[
 lambda c:f"**Hydrops MRI:** good accuracy, including in cochlear-only disease {c('connor2023')}.",
 lambda c:f"**Network comparisons:** vestibular nerve section and gentamicin lead for vertigo control {c('sharifi2026')}.",
 lambda c:f"**Autoinflammation:** cytokine profiles and TNF-alpha blockade are being studied {c('sp_md')}.",
 lambda c:f"**Evidence gap:** large placebo responses (BEMED) and tiny surgical trials mean most treatments lack high-certainty proof {c('adrion2016')}{c('lee2023')}.",
]),
('Clinical examples',[
 lambda c:f"**Typical:** a 52-year-old has 3 episodes of spinning vertigo lasting 2 to 4 hours with roaring tinnitus and fullness in the left ear; the audiogram shows left low-frequency sensorineural loss and MRI is normal. She starts sodium restriction and a diuretic {c('lopez2015')}{c('basura2020')}. (Composite case.)",
 lambda c:f"**Atypical:** a 66-year-old with 15 years of right Ménière disease falls suddenly without warning or loss of consciousness (Tumarkin crisis); his left ear now fluctuates too. Ablation is deferred and intratympanic steroid chosen {c('sp_md')}{c('patel2016')}. (Composite case.)",
]),
]
build('meniere_disease.json','meniere-disease','Ménière disease','H81.09','Inner ear disorder with episodic vertigo (20 minutes to 12 hours), fluctuating low-frequency sensorineural hearing loss, tinnitus and aural fullness, associated with endolymphatic hydrops.',refs,keys,S)
