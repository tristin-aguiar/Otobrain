import sys, os; sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from hnlib import *
refs = [
 P('bible2021', '33728999', 'ATA clinical practice guideline (31 recommendations)', 'Guideline'),
 P('maniakas2020', '32761153', 'Single-institution cohort, 479 patients, 2000 to 2019', '3'),
 P('subbiah2018', '29072975', 'Phase 2 basket trial, 16 ATC patients', '3'),
 P('hamidi2024c', '38990526', 'Multidisciplinary consensus statement (FAST group)', '5'),
 P('hamidi2024', '38226606', 'Retrospective cohort, 71 patients', '3'),
 P('wang2019', '31319771', 'Case series, 6 patients', '4'),
 P('zhao2023', '36762947', 'Retrospective cohort, 57 patients', '3'),
 P('perrier2018', '29092098', 'AJCC 8th edition staging review', '5'),
 P('juhlin2023', '36445235', 'Review of WHO 2022 nomenclature and grading', '5'),
 P('xu2015', '29147413', 'Narrative review of airway management', '5'),
 P('liu2017', '27581851', 'Genetic-clinical cohort, 1,051 PTC patients', '3'),
]
keys = {'bible2021', 'maniakas2020', 'subbiah2018', 'hamidi2024c', 'hamidi2024', 'wang2019', 'zhao2023', 'perrier2018'}
S = [
('Epidemiology', [
 lambda c: f"**Rare but lethal:** anaplastic thyroid carcinoma (ATC) causes about half of thyroid cancer deaths {c('hamidi2024c')}.",
 lambda c: f"**Patients:** median age 65, 51% men; at presentation 11% stage IVA, 36% IVB and 53% IVC {c('maniakas2020')}.",
 "**Background (standard teaching):** about 1% to 2% of thyroid cancers; often arises in long-standing goiter or a prior differentiated cancer.",
]),
('Pathophysiology', [
 "**Dedifferentiation (standard teaching):** ATC arises from differentiated papillary or follicular cancer by added TP53, TERT promoter and PI3K pathway mutations; loss of thyroglobulin, TTF-1 and iodine uptake.",
 lambda c: f"**BRAF V600E:** a key targetable driver, present in a large subset; identify it fast {c('hamidi2024c')}.",
 lambda c: f"**TERT link:** BRAF plus TERT promoter mutations mark the most lethal differentiated cancers {c('liu2017')}.",
 lambda c: f"**WHO 2022:** squamous cell carcinoma of the thyroid is now a subtype of ATC {c('juhlin2023')}.",
]),
('Presenting findings', [
 "**Typical (standard teaching):** older patient with a rapidly enlarging, hard, fixed neck mass over weeks; hoarseness, dysphagia, dyspnea or stridor; neck pain.",
 lambda c: f"**Airway threat:** impending airway obstruction, hemorrhage risk and dysphagia are common at diagnosis {c('wang2019')}.",
 "**Distant metastasis** (lung most often) in about half at diagnosis (standard teaching).",
]),
('Differential diagnosis', [
 "**Thyroid lymphoma** (rapid growth in Hashimoto, treated without surgery), **poorly differentiated or high-grade carcinoma, sarcoma, metastasis, Riedel thyroiditis** (standard teaching).",
 "**Core or open biopsy** often needed to separate ATC from lymphoma (standard practice).",
]),
('Complete workup', [
 lambda c: f"**Speed matters:** rapid tissue diagnosis, staging and treatment start; test BRAF V600E at once by immunohistochemistry or circulating tumor DNA {c('hamidi2024c')}{c('wang2019')}.",
 lambda c: f"**Airway:** laryngoscopy for vocal fold function and airway; CT neck and chest; PET/CT for distant disease {c('bible2021')}.",
 lambda c: f"**Molecular profiling** (BRAF, RET, NTRK, ALK, PD-L1) guides targeted therapy {c('bible2021')}.",
 lambda c: f"**Staging (AJCC 8th):** ATC uses the same T definitions as differentiated cancer {c('perrier2018')}; every ATC is stage IV: IVA intrathyroidal N0, IVB extrathyroidal extension or nodal disease, IVC distant metastasis (stage groups from the AJCC manual, check against the source) {c('perrier2018')}.",
 lambda c: f"**Goals of care** discussion at diagnosis {c('bible2021')}.",
]),
('Clinical decision-making pathway', [
 lambda c: f"**Step 1.** Secure the airway plan and confirm the diagnosis within days {c('hamidi2024c')}. Evidence: consensus.",
 lambda c: f"**Step 2.** Resectable stage IVA or IVB: surgery for gross complete (R0 or R1) resection, then chemoradiation {c('bible2021')}. Evidence: guideline.",
 lambda c: f"**Step 3.** BRAF V600E-mutant, unresectable or metastatic: start dabrafenib plus trametinib at once {c('subbiah2018')}{c('hamidi2024c')}. Evidence: level 3.",
 lambda c: f"**Step 4.** Responding BRAF-mutant disease: consider surgery after neoadjuvant therapy {c('wang2019')}{c('zhao2023')}. Evidence: level 3 to 4.",
 lambda c: f"**Step 5.** No targetable mutation: radiotherapy with chemotherapy (taxane or anthracycline-based), clinical trials, or palliative care {c('bible2021')}. Evidence: guideline.",
]),
('Treatment', [
 lambda c: f"**Dabrafenib 150 mg twice daily plus trametinib 2 mg daily:** response 69% in BRAF V600E ATC; 12-month overall survival 80% {c('subbiah2018')}.",
 lambda c: f"**Adding pembrolizumab:** median overall survival 17.0 vs 9.0 months and PFS 11.0 vs 4.0 months compared with dabrafenib-trametinib alone (retrospective) {c('hamidi2024')}.",
 lambda c: f"**Neoadjuvant then surgery:** 12-month overall survival 93.6% vs 38.5% without surgery after BRAF-directed therapy {c('zhao2023')}; complete resection in all 6 of a first series {c('wang2019')}.",
 lambda c: f"**Survival trend:** 2-year overall survival rose from 18% (2000 to 2013) to 42% (2017 to 2019); targeted therapy HR 0.49 {c('maniakas2020')}.",
 lambda c: f"**Tracheostomy:** can allow palliative treatment in patients with stridor, but timing must weigh short life expectancy {c('xu2015')}.",
 "**Radiation (standard practice):** intensity-modulated radiotherapy, often 60 to 66 Gy with weekly chemotherapy after resection.",
]),
('Consultations and multidisciplinary care', [
 lambda c: f"**Same-week team:** head and neck surgery, medical oncology, radiation oncology, endocrinology, pathology and palliative care {c('hamidi2024c')}{c('bible2021')}.",
 "**Speech and swallow, nutrition (feeding tube), and airway teams** (standard practice).",
]),
('Teaching pearls and practical tips', [
 "**Mnemonic FAST-BRAF** (Otobrain mnemonic, not from the literature): Fast-growing hard neck mass, Airway first, Stage is always IV, Test BRAF today, BRAF/MEK then Resect, Add immunotherapy, Family meeting on goals.",
 lambda c: f"**Pearl:** every ATC is stage IV {c('perrier2018')}.",
 lambda c: f"**Pearl:** BRAF-mutant ATC is no longer uniformly fatal; neoadjuvant targeted therapy can make it resectable {c('zhao2023')}.",
 "**Pitfall:** a debulking operation that leaves gross disease and delays systemic therapy.",
 "**Pitfall:** a rushed tracheostomy through tumor when targeted therapy could shrink it.",
]),
('Current research and recent advances', [
 lambda c: f"**Immunotherapy with BRAF/MEK** and neoadjuvant sequencing {c('hamidi2024')}.",
 lambda c: f"**Consensus care pathways** for BRAF-mutant ATC {c('hamidi2024c')}.",
 lambda c: f"**Evidence gap:** almost all data come from single-center, non-randomized cohorts {c('maniakas2020')}{c('zhao2023')}; options for BRAF wild-type ATC remain poor {c('bible2021')}.",
]),
('Clinical examples', [
 lambda c: f"**Typical:** a 72-year-old woman with a long-standing goiter has a hard mass that doubled in 3 weeks and new hoarseness. Core biopsy shows ATC, BRAF V600E positive; CT shows lung metastases (stage IVC). Dabrafenib plus trametinib started within days {c('subbiah2018')}{c('hamidi2024c')}. (Composite case.)",
 lambda c: f"**Atypical:** a 61-year-old man has an 'unresectable' BRAF-mutant ATC invading the trachea. After 3 months of dabrafenib-trametinib it shrinks; total thyroidectomy is complete, followed by chemoradiation {c('wang2019')}{c('zhao2023')}. (Composite case.)",
]),
]
build('anaplastic_thyroid_cancer.json', 'anaplastic-thyroid-carcinoma', 'Anaplastic thyroid cancer', 'C73', 'Anaplastic thyroid carcinoma, an undifferentiated and rapidly fatal thyroid cancer that is always stage IV; airway care, rapid BRAF testing and targeted therapy have changed its outlook.', refs, keys, S, subsite=8)
