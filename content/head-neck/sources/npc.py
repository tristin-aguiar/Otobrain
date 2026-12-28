import sys, os; sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from hnlib import *
refs = [
 P('chen2019', '31178151', 'Seminar review (Lancet)', '5'),
 P('chan2017', '28792880', 'Prospective screening cohort, 20,174 participants', '2'),
 P('pan2024', '39388190', 'Multicenter staging study, 4,914 patients (AJCC/UICC TNM-9)', '3'),
 P('lydiatt2017', '28128848', 'AJCC 8th edition staging summary', '5'),
 P('chen2021g', '33405943', 'CSCO and ASCO clinical practice guideline', 'Guideline'),
 P('zhang2019', '31150573', 'Phase 3 RCT, 480 patients', '2'),
 P('huang2025', '40261119', 'Phase 3 noninferiority RCT, 249 patients', '2'),
 P('chen2021c', '34111416', 'Phase 3 RCT, 406 patients', '2'),
 P('mai2023', '38015220', 'Phase 3 RCT (JUPITER-02), 289 patients', '2'),
 P('wang2026', '42897534', 'Multicenter cohort, 6,049 patients restaged by TNM-9', '3'),
 R('tcga2015'),
]
keys = {'chen2019', 'chan2017', 'pan2024', 'lydiatt2017', 'chen2021g', 'zhang2019', 'huang2025', 'chen2021c', 'mai2023', 'wang2026'}
S = [
('Epidemiology', [
 lambda c: f"**Geography:** most common in east and southeast Asia; incidence and mortality have fallen in the past decade {c('chen2019')}.",
 lambda c: f"**Demographics:** in the TNM-9 cohort the median age was 48 and 74.3% were male {c('pan2024')}.",
 "**Other groups (standard teaching):** intermediate rates in North Africa, the Arctic and Mediterranean; a second, smaller age peak in adolescents.",
]),
('Pathophysiology', [
 lambda c: f"**Molecular:** Epstein-Barr virus (EBV) drives the endemic, nonkeratinizing type; plasma EBV DNA is used for screening, prognosis, response and surveillance {c('chen2019')}.",
 "**Histology (WHO, standard teaching):** keratinizing SCC, nonkeratinizing carcinoma (differentiated or undifferentiated, the endemic EBV type), and basaloid SCC.",
 lambda c: f"**Contrast with other HNSCC:** EBV-driven tumors differ from tobacco-related HNSCC, which carries TP53 loss {c('tcga2015')}.",
 "**Spread (standard teaching):** starts in the fossa of Rosenmüller, spreads to the parapharyngeal space, skull base (foramen lacerum, ovale) and cavernous sinus; early bilateral and retropharyngeal nodes.",
]),
('Presenting findings', [
 "**Neck mass** (most common, often level II or V), **unilateral serous otitis media in an adult**, nasal obstruction or epistaxis (standard teaching).",
 "**Cranial nerves:** VI palsy (diplopia) and V2 or V3 numbness from skull base or cavernous sinus spread (standard teaching).",
 lambda c: f"**Screen-detected:** asymptomatic people found by plasma EBV DNA screening had earlier disease (71% stage I to II vs 20%) {c('chan2017')}.",
]),
('Differential diagnosis', [
 "**Adenoid hypertrophy, lymphoma, minor salivary gland carcinoma, juvenile angiofibroma (adolescent boys), Tornwaldt cyst, chordoma** (standard teaching).",
 "**Neck node:** biopsy the nasopharynx before an open neck biopsy (standard teaching).",
]),
('Complete workup', [
 "**Endoscopy with biopsy**; EBER in situ hybridization on tissue (standard practice).",
 lambda c: f"**MRI** of nasopharynx and neck is preferred for skull base, intracranial and parapharyngeal extent; PET/CT for distant staging in advanced disease {c('chen2019')}.",
 lambda c: f"**Plasma EBV DNA:** screening sensitivity 97.1% and specificity 98.6% {c('chan2017')}; pretreatment level is prognostic {c('chen2019')}.",
 lambda c: f"**T (AJCC 8th, unchanged in 9th):** T1 nasopharynx, oropharynx or nasal cavity without parapharyngeal spread; T2 parapharyngeal space or medial pterygoid, lateral pterygoid or prevertebral muscles; T3 skull base, cervical vertebra, pterygoid structures or paranasal sinuses; T4 intracranial, cranial nerves, hypopharynx, orbit, parotid or beyond the lateral pterygoid {c('lydiatt2017')}{c('pan2024')}.",
 lambda c: f"**N (AJCC 8th):** N1 unilateral cervical and/or uni- or bilateral retropharyngeal nodes, 6 cm or less, above the caudal cricoid; N2 bilateral cervical, 6 cm or less, above the cricoid; N3 over 6 cm or below the caudal cricoid {c('lydiatt2017')}.",
 lambda c: f"**AJCC 8th stage groups:** I T1N0; II T2N0 or T1-2N1; III T3 or N2; IVA T4 or N3; IVB M1 {c('lydiatt2017')}.",
 lambda c: f"**AJCC 9th (from January 2025):** advanced radiologic extranodal extension (into muscle, skin or neurovascular bundle) is added to N3. Stage IA T1-2N0, IB T1-2N1; II T3 or N2; III T4 or N3; IVA M1a (3 or fewer lesions), IVB M1b (more than 3) {c('pan2024')}.",
]),
('Clinical decision-making pathway', [
 lambda c: f"**Step 1.** Stage with MRI, EBV DNA and distant imaging; say which TNM edition you use {c('pan2024')}{c('chen2019')}. Evidence: consensus.",
 lambda c: f"**Step 2.** Stage I (8th) or IA (9th): IMRT alone {c('chen2021g')}{c('wang2026')}. Evidence: guideline, level 3.",
 lambda c: f"**Step 3.** Stage II and T3N0 (intermediate risk): concurrent cisplatin chemoradiation {c('chen2021g')}{c('wang2026')}. Evidence: guideline.",
 lambda c: f"**Step 4.** Locoregionally advanced (stage III to IVA, 8th): induction gemcitabine-cisplatin, then cisplatin chemoradiation {c('zhang2019')}{c('chen2021g')}. Evidence: level 2.",
 lambda c: f"**Step 5.** High-risk after chemoradiation: consider adjuvant metronomic capecitabine for 1 year {c('chen2021c')}. Evidence: level 2.",
 lambda c: f"**Step 6.** Recurrent or metastatic: gemcitabine-cisplatin plus a PD-1 inhibitor (toripalimab) {c('mai2023')}. Evidence: level 2.",
]),
('Treatment', [
 lambda c: f"**Induction GP:** gemcitabine 1 g/m² days 1 and 8 plus cisplatin 80 mg/m² day 1, every 3 weeks for 3 cycles, then cisplatin 100 mg/m² every 3 weeks with IMRT; 3-year recurrence-free survival 85.3% vs 76.5%, overall survival 94.6% vs 90.3%; more grade 3 to 4 acute toxicity (75.7% vs 55.7%) {c('zhang2019')}.",
 lambda c: f"**Dropping concurrent cisplatin:** 2 cycles of induction GP then IMRT alone was noninferior to weekly cisplatin 40 mg/m² chemoradiation (2-year FFS 90.2% vs 86.3%), with fewer severe adverse events {c('huang2025')}.",
 lambda c: f"**Adjuvant capecitabine:** 650 mg/m² twice daily for 1 year raised 3-year failure-free survival to 85.3% from 75.7% (HR 0.50); grade 3 hand-foot syndrome in 9% {c('chen2021c')}.",
 lambda c: f"**Recurrent or metastatic:** toripalimab 240 mg with gemcitabine-cisplatin, then maintenance: PFS 21.4 vs 8.2 months, OS HR 0.63 {c('mai2023')}.",
 "**Surgery:** neck dissection for residual or recurrent nodes; endoscopic nasopharyngectomy for selected local recurrence (standard practice).",
]),
('Consultations and multidisciplinary care', [
 lambda c: f"**Radiation oncology** (IMRT) and **medical oncology** lead care {c('chen2021g')}.",
 "**Audiology and ENT** (ear tubes for effusion, radiation hearing loss), **dental** before radiotherapy, **endocrinology** (late hypopituitarism and hypothyroidism) (standard practice).",
]),
('Teaching pearls and practical tips', [
 "**Mnemonic EBV-NPC** (Otobrain mnemonic, not from the literature): Effusion in one ear of an adult, Bilateral nodes early, VI nerve palsy, Nasopharynx scope before neck biopsy, Plasma EBV DNA, Chemoradiation is the backbone.",
 lambda c: f"**Pearl:** NPC is a radiation disease; surgery is for salvage {c('chen2019')}.",
 lambda c: f"**Pearl:** in TNM-9, nodes below the cricoid or over 6 cm are N3, and so is advanced radiologic ENE {c('pan2024')}.",
 "**Pitfall:** placing a tube for adult unilateral effusion without scoping the nasopharynx.",
 "**Pitfall:** excisional neck node biopsy before nasopharyngeal biopsy.",
]),
('Current research and recent advances', [
 lambda c: f"**TNM-9 risk groups:** IMRT alone for IA; chemoradiation for IB and T3N0; intensive therapy for high risk {c('wang2026')}.",
 lambda c: f"**Population EBV DNA screening** shifts diagnosis to early stage (3-year PFS 97% vs 70%) {c('chan2017')}.",
 lambda c: f"**De-intensification:** replacing concurrent cisplatin with induction chemotherapy {c('huang2025')}.",
 lambda c: f"**Evidence gap:** nearly all trials come from endemic Asian centers; applicability to non-endemic, keratinizing disease is uncertain {c('chen2019')}{c('mai2023')}.",
]),
('Clinical examples', [
 lambda c: f"**Typical:** a 45-year-old man from southern China has a right level II node and right ear fullness with effusion. Biopsy shows nonkeratinizing carcinoma; MRI T3N1 (AJCC 8th stage III; 9th stage II). Induction GP then cisplatin chemoradiation {c('zhang2019')}{c('pan2024')}. (Composite case.)",
 lambda c: f"**Atypical:** a 58-year-old white man who smoked has diplopia from a left VI palsy and no neck nodes. MRI shows a skull base mass (T3); biopsy shows keratinizing SCC, EBV-negative. Chemoradiation {c('chen2021g')}. (Composite case.)",
]),
]
build('nasopharyngeal_carcinoma.json', 'nasopharyngeal-carcinoma', 'Malignant tumors of the nasopharynx', 'C11.9', 'Nasopharyngeal carcinoma and other malignancies of the nasopharynx; EBV-associated in endemic regions, treated with radiotherapy and chemotherapy, and staged with AJCC 8th or the new 9th edition (2025).', refs, keys, S, subsite=4)
