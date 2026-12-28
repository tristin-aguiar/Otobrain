import sys; sys.path.insert(0,'/tmp/w')
from olib import *
refs=[
 P('carlson2021','33826821','10.1056/NEJMra2020394','Carlson ML, Link MJ','Vestibular Schwannomas','N Engl J Med',2021,'Narrative review','5'),
 P('goldbrunner2020','31504802','10.1093/neuonc/noz153','Goldbrunner R, Weller M, Regis J, et al','EANO guideline on the diagnosis and treatment of vestibular schwannoma','Neuro Oncol',2020,'EANO clinical guideline','Guideline'),
 P('marinelli2018','29712512','10.1177/0194599818770629','Marinelli JP, Lohse CM, Carlson ML','Incidence of Vestibular Schwannoma over the Past Half-Century: A Population-Based Study of Olmsted County, Minnesota','Otolaryngol Head Neck Surg',2018,'Population-based cohort, 153 cases','3'),
 P('marinelli2019','30688755','10.1097/MAO.0000000000002110','Marinelli JP, Grossardt BR, Lohse CM, et al','Prevalence of Sporadic Vestibular Schwannoma: Reconciling Temporal Bone, Radiologic, and Population-based Studies','Otol Neurotol',2019,'Population-based prevalence study','3'),
 P('marinelli2020','32150020','10.1097/MAO.0000000000002626','Marinelli JP, Lohse CM, Grossardt BR, et al','Rising Incidence of Sporadic Vestibular Schwannoma: True Biological Shift Versus Simply Greater Detection','Otol Neurotol',2020,'Population-based cohort','3'),
 P('marinelli2021','34121081','10.1097/MAO.0000000000003224','Marinelli JP, Carlson ML, Hunter JB, et al','Natural History of Growing Sporadic Vestibular Schwannomas During Observation: An International Multi-Institutional Study','Otol Neurotol',2021,'Multicenter cohort, 592 patients','3'),
 P('strickland2026','40470968','10.1227/neu.0000000000003426','Strickland BA, Honaker JA, Olson JJ','Congress of Neurological Surgeons Systematic Review and Evidence-Based Guidelines Update for the Role of Audiologic Screening in the Diagnosis and Management of Patients With Vestibular Schwannomas','Neurosurgery',2026,'CNS evidence-based guideline','Guideline'),
 P('koors2013','23332407','10.1016/j.amjoto.2012.11.011','Koors PD, Thacker LR, Coelho DH','ABR in the diagnosis of vestibular schwannomas: a meta-analysis','Am J Otolaryngol',2013,'Diagnostic meta-analysis, 43 studies (3,314 patients)','2'),
 P('germano2026','40470956','10.1227/neu.0000000000003416','Germano IM, Green S, Lehrer EJ, et al','Congress of Neurological Surgeons Systematic Review and Evidence-Based Guideline on the Role of Radiosurgery (Stereotactic Radiosurgery) and Radiation Therapy in the Management of Patients With Vestibular Schwannomas: Updates','Neurosurgery',2026,'CNS evidence-based guideline','Guideline'),
 P('vangompel2026','40470965','10.1227/neu.0000000000003473','Van Gompel JJ, Carlstrom LP, Hadjipanayis CG, et al','Congress of Neurological Surgeons Systematic Review and Evidence-Based Guideline on Surgical Resection for the Treatment of Patients With Vestibular Schwannomas: Update','Neurosurgery',2026,'CNS evidence-based guideline','Guideline'),
 P('daloiso2024','39045727','10.1002/ohn.910','Daloiso A, Cazzador D, Concheri S, et al','Long-Term Hearing Outcome For Vestibular Schwannomas After Microsurgery And Radiotherapy: A Systematic Review and Meta-Analysis','Otolaryngol Head Neck Surg',2024,'Meta-analysis, 9 studies (356 patients)','3'),
 P('zhang2026','42660352','10.1016/j.wneu.2026.125276','Zhang H, Sun C, Gao S, et al','Asymmetric Hearing Loss as a Population Screening Signal for Vestibular Schwannoma: A Number-Needed-To-Scan Analysis Using NHANES and SEER','World Neurosurg',2026,'Population modeling study (NHANES, SEER)','3'),
 P('khoshsirat2026','42837724','10.1016/j.biopha.2026.119975','Khoshsirat S, Naderi N, Karimi F, et al','Mechanism-targeted therapies for vestibular schwannoma: Emerging molecular pathways and translational horizons','Biomed Pharmacother',2026,'Narrative review','5'),
]
keys={'carlson2021','goldbrunner2020','marinelli2018','marinelli2019','marinelli2021','strickland2026','koors2013','germano2026','vangompel2026','daloiso2024'}
S=[
('Epidemiology',[
 lambda c:f"**Incidence:** rose from 1.5 to 4.2 per 100,000 person-years over 50 years in Olmsted County; 18.3 per 100,000 at age 70 or older; median age at diagnosis 62; almost 1 in 4 found incidentally {c('marinelli2018')}.",
 lambda c:f"**Prevalence:** about 1 in 2,000 adults and 1 in 500 people aged 70 or older {c('marinelli2019')}.",
 lambda c:f"**National data:** age-adjusted incidence 1.4 to 1.8 per 100,000 person-years (SEER) {c('zhang2026')}.",
 lambda c:f"**NF2-related schwannomatosis:** bilateral tumors in younger patients; most tumors are sporadic and unilateral {c('carlson2021')}{c('goldbrunner2020')}.",
]),
('Pathophysiology',[
 lambda c:f"**Molecular:** loss of NF2 and its protein merlin deregulates ErbB, PI3K-Akt-mTOR, MAPK and Hippo-YAP signaling, driving Schwann cell growth {c('khoshsirat2026')}.",
 lambda c:f"**Tissue:** benign Schwann cell tumor of the vestibular nerve, usually starting in the internal auditory canal {c('carlson2021')}.",
 lambda c:f"**Organ:** growth compresses the cochlear nerve and its blood supply (hearing loss), then the facial and trigeminal nerves, cerebellum and brainstem, and can block CSF flow (hydrocephalus) {c('carlson2021')}.",
 lambda c:f"**Growth:** variable; after first growth on observation, growth-free rates at 5 years were 32% (intracanalicular) and 22% (cerebellopontine angle), so many tumors stop growing {c('marinelli2021')}.",
]),
('Presenting findings',[
 lambda c:f"**Common:** asymmetric or unilateral sensorineural hearing loss with poor word recognition, unilateral tinnitus, imbalance {c('carlson2021')}.",
 lambda c:f"**Other:** sudden hearing loss; facial numbness or weakness, headache with larger tumors {c('carlson2021')}{c('strickland2026')}.",
 lambda c:f"**Red flags:** headache, nausea, gait ataxia or papilledema (brainstem compression, hydrocephalus) {c('carlson2021')}{c('goldbrunner2020')}.",
]),
('Differential diagnosis',[
 lambda c:f"**Meningioma, facial schwannoma, epidermoid** of the cerebellopontine angle {c('carlson2021')}.",
 lambda c:f"**Ménière disease and idiopathic sudden hearing loss:** most patients with asymmetric loss have no structural lesion {c('strickland2026')}.",
 lambda c:f"**NF2-related schwannomatosis:** bilateral tumors, young age {c('goldbrunner2020')}.",
]),
('Complete workup',[
 lambda c:f"**MRI with gadolinium (or high-resolution T2):** the diagnostic standard; histology is not always needed {c('goldbrunner2020')}.",
 lambda c:f"**Yield of MRI:** a vestibular schwannoma is found in 1.68% of scans for sensorineural loss, 1.56% for unilateral tinnitus and 3.66% for sudden hearing loss {c('strickland2026')}.",
 lambda c:f"**ABR:** pooled sensitivity 93.4% and specificity 82%; only 85.8% for tumors under 1 cm, so it is a fallback when MRI is unavailable {c('koors2013')}.",
 lambda c:f"**Audiometry:** pure-tone thresholds and word recognition to define serviceable hearing {c('carlson2021')}.",
 lambda c:f"**Population screening:** about 1,260 MRIs per tumor even in the best age group; screen only symptomatic patients {c('zhang2026')}.",
]),
('Clinical decision-making pathway',[
 lambda c:f"**Step 1.** Asymmetric loss, unilateral tinnitus or sudden loss: MRI internal auditory canals {c('strickland2026')}. Evidence: guideline.",
 lambda c:f"**Step 2.** Small tumor: observation with serial MRI vs radiosurgery {c('goldbrunner2020')}. Evidence: guideline, level 3.",
 lambda c:f"**Step 3.** Growth on observation: treat or keep watching; growth does not always continue {c('marinelli2021')}. Evidence: level 3.",
 lambda c:f"**Step 4.** Large tumor with brainstem compression: surgical decompression, then radiosurgery or radiotherapy for residual tumor {c('goldbrunner2020')}. Evidence: guideline.",
 lambda c:f"**Step 5.** NF2-related disease with progressive tumors: consider bevacizumab {c('goldbrunner2020')}. Evidence: guideline.",
]),
('Treatment',[
 lambda c:f"**Observation (wait and scan):** reasonable for small tumors; radiosurgery is not superior to observation for hearing preservation in tumors under 2 cm {c('germano2026')}.",
 lambda c:f"**Stereotactic radiosurgery:** single fraction preferred over hypofractionated (fewer cranial nerve problems); limit cochlear dose; no increase in secondary cancer {c('germano2026')}.",
 lambda c:f"**Microsurgery:** translabyrinthine (no hearing), retrosigmoid or middle fossa (hearing preservation) approaches; hearing preservation surgery may be considered with good hearing {c('vangompel2026')}{c('carlson2021')}.",
 lambda c:f"**Long-term hearing:** serviceable hearing at 10 years in 18.1% after radiosurgery vs 74.5% after hearing preservation microsurgery (selected patients) {c('daloiso2024')}.",
 lambda c:f"**Surgery after radiosurgery:** more subtotal resections and worse facial function {c('vangompel2026')}.",
 lambda c:f"**Drugs:** only bevacizumab in NF2-related disease {c('goldbrunner2020')}{c('khoshsirat2026')}.",
]),
('Consultations and multidisciplinary care',[
 lambda c:f"**Neurotology and neurosurgery:** joint skull base team {c('goldbrunner2020')}.",
 lambda c:f"**Radiation oncology:** radiosurgery planning {c('germano2026')}.",
 lambda c:f"**Audiology:** CROS aids, bone conduction devices or cochlear implants; **genetics** for NF2-related disease {c('carlson2021')}.",
]),
('Teaching pearls and practical tips',[
 "**Mnemonic ACOUSTIC** (Otobrain mnemonic, not from the literature): Asymmetric loss, Can't understand words, One-sided tinnitus, Unsteady, Scan with MRI, Try watching small ones, Irradiate or operate when growing, Check for NF2 if bilateral.",
 lambda c:f"**Pearl:** word recognition worse than the pure-tone loss suggests a retrocochlear lesion {c('carlson2021')}.",
 lambda c:f"**Pearl:** one growth episode does not mean steady growth; many tumors pause {c('marinelli2021')}.",
 lambda c:f"**Pitfall:** relying on ABR to exclude small tumors {c('koors2013')}.",
 lambda c:f"**Pitfall:** promising hearing preservation with radiosurgery; serviceable hearing often declines over a decade {c('daloiso2024')}.",
]),
('Current research and recent advances',[
 lambda c:f"**Rising incidence:** incidental tumors kept increasing while head MRI use plateaued, so greater detection may not be the only cause {c('marinelli2020')}.",
 lambda c:f"**CNS guideline updates (2026):** radiosurgery dose and fractionation and the low MRI yield in audiologic screening {c('germano2026')}{c('strickland2026')}.",
 lambda c:f"**Targeted therapy:** ErbB, mTOR and RNA-based agents are early-stage; bevacizumab responses vary {c('khoshsirat2026')}.",
 lambda c:f"**Evidence gap:** almost all comparisons are observational with selection bias; no completed RCT compares observation, radiosurgery and surgery {c('goldbrunner2020')}{c('daloiso2024')}.",
]),
('Clinical examples',[
 lambda c:f"**Typical:** a 61-year-old has 2 years of right-sided hearing loss with poor word recognition and right tinnitus. MRI shows an 8 mm intracanalicular tumor. He chooses observation with MRI at 6 months, then yearly {c('carlson2021')}{c('goldbrunner2020')}. (Composite case.)",
 lambda c:f"**Atypical:** a 22-year-old with a juvenile cataract has bilateral tinnitus and hearing loss; MRI shows bilateral vestibular schwannomas and a meningioma. She is referred for NF2 genetic testing and bevacizumab is discussed {c('goldbrunner2020')}{c('khoshsirat2026')}. (Composite case.)",
]),
]
build('vestibular_schwannoma.json','vestibular-schwannoma','Vestibular schwannoma','D33.3','Benign Schwann cell tumor of the vestibular nerve in the internal auditory canal or cerebellopontine angle, presenting with asymmetric hearing loss, tinnitus and imbalance.',refs,keys,S)
