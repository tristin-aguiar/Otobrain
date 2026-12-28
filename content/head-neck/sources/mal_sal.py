import sys, os; sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from hnlib import *
refs = [
 P('geiger2021', '33900808', 'ASCO clinical practice guideline (293 studies)', 'Guideline'),
 P('lydiatt2017', '28128848', 'AJCC 8th edition staging summary', '5'),
 P('skalova2022', '35312980', 'WHO 5th edition classification summary', '5'),
 P('ellington2020', '32298244', 'US Cancer Statistics registry analysis, 2007 to 2016', '3'),
 P('wang2022', '35637572', 'Diagnostic meta-analysis, 35 studies (10,706 FNAs)', '2'),
 P('ji2026', '42706936', 'Diagnostic meta-analysis, 10 studies (3,902 procedures)', '2'),
 P('yan2022', '34862810', 'Meta-analysis, 51 studies (11,698 patients)', '3'),
 P('ho2023', '36939620', 'Meta-analysis, 13 studies (818 patients)', '3'),
 P('warshavsky2022', '35428600', 'Case series and meta-analysis, 12 studies (306 patients)', '3'),
 P('staibano2026', '42184715', 'SEER cohort, 1,387 patients', '3'),
 P('swendseid2017', '28939075', 'Retrospective cohort, 75 patients', '4'),
 P('park2019', '30732953', 'Retrospective cohort, 45 patients', '4'),
 P('li2026', '43041103', 'Propensity-matched retrospective cohort, 145 patients', '3'),
 P('demorais2023', '37999026', 'Narrative review', '5'),
 P('jaber2024', '38202273', 'Systematic review and meta-analysis, 10 studies (902 patients)', '3'),
 P('wotman2023', '37114470', 'Expert review of prospective trials', '5'),
 P('kanno2025', '40680490', 'Comprehensive review with treatment algorithm', '5'),
]
keys = {'geiger2021', 'lydiatt2017', 'skalova2022', 'wang2022', 'ji2026', 'yan2022', 'ho2023', 'staibano2026', 'li2026', 'wotman2023'}
S = [
('Epidemiology', [
 lambda c: f"**Trend:** US incidence of salivary gland cancer was stable from 2007 to 2016, while oropharyngeal sites rose {c('ellington2020')}.",
 lambda c: f"**Adenoid cystic carcinoma (ACC):** about 1% of all head and neck cancers {c('demorais2023')}; in minor glands the palate is the commonest site (30.5% to 83.3%), mean age 56.6 {c('jaber2024')}.",
 lambda c: f"**Salivary duct carcinoma (SDC):** rare but rising in incidence over four decades {c('kanno2025')}.",
 "**Rule of thumb (teaching, not from the cited sources):** the smaller the gland, the more likely a tumor is malignant (parotid about 20% to 25%, submandibular about 40% to 50%, sublingual and minor glands 70% to 90%).",
]),
('Pathophysiology', [
 lambda c: f"**Molecular (WHO 2022):** defining alterations now form part of the diagnosis of mucoepidermoid, adenoid cystic, secretory, polymorphous, hyalinizing clear cell, mucinous and microsecretory carcinomas, mostly tumor-specific gene fusions {c('skalova2022')}.",
 lambda c: f"**Targets:** HER2 overexpression or amplification and androgen receptor (AR) expression, especially in SDC {c('wotman2023')}{c('kanno2025')}; next-generation sequencing finds actionable NTRK, BRAF, FGFR and HRAS changes {c('kanno2025')}.",
 lambda c: f"**ACC behavior:** slow growth with perineural spread; locoregional recurrence in about 40% and distant metastasis in up to 60% after radical treatment {c('demorais2023')}.",
 lambda c: f"**Grade drives nodes:** high-grade tumors have 3.8 times and T3 to T4 tumors 2.3 times the risk of occult nodes {c('yan2022')}.",
]),
('Presenting findings', [
 lambda c: f"**Mass:** most present as a painless lump, like benign tumors {c('geiger2021')}.",
 lambda c: f"**Red flags:** facial weakness (all patients with preoperative weakness in one series needed nerve sacrifice) and pain (76.5% vs 29.3%) {c('swendseid2017')}; skin fixation, trismus and neck nodes.",
 lambda c: f"**Minor gland ACC:** painless submucosal swelling or ulcer of the palate, often diagnosed late {c('jaber2024')}.",
]),
('Differential diagnosis', [
 lambda c: f"**Benign neoplasm:** pleomorphic adenoma or Warthin tumor; the Milan malignant category carries a 97.7% risk of malignancy and benign neoplasm 2.8% {c('wang2022')}.",
 lambda c: f"**Metastasis to parotid nodes:** cutaneous SCC and melanoma of the scalp and face {c('swendseid2017')}.",
 "**Lymphoma** (especially with Sjögren disease) and inflammatory masses (stated from standard teaching; not from the cited abstracts).",
]),
('Complete workup', [
 lambda c: f"**Imaging:** ultrasound for superficial lesions; MRI (or CT) for deep lobe, perineural spread and skull base; chest CT or PET/CT for high-grade or advanced disease {c('geiger2021')}.",
 lambda c: f"**Tissue:** ultrasound-guided core biopsy sensitivity 0.905 vs 0.601 for FNA, with similar specificity (0.979 vs 0.970) {c('ji2026')}; report FNA with the Milan System {c('wang2022')}.",
 lambda c: f"**Pathology:** histologic type, grade and molecular testing (fusions, HER2, AR) {c('skalova2022')}{c('kanno2025')}.",
 lambda c: f"**Staging (AJCC 8th, major salivary glands):** T1 2 cm or less without extraparenchymal extension; T2 over 2 to 4 cm without extraparenchymal extension; T3 over 4 cm or extraparenchymal extension; T4a skin, mandible, ear canal or facial nerve; T4b skull base, pterygoid plates or encased carotid {c('lydiatt2017')}.",
 lambda c: f"**Nodes (AJCC 8th, non-viral sites):** N1 single ipsilateral 3 cm or less, ENE-negative; N2a single ipsilateral over 3 to 6 cm; N2b multiple ipsilateral 6 cm or less; N2c bilateral or contralateral 6 cm or less; N3a over 6 cm; N3b clinical extranodal extension (ENE) {c('lydiatt2017')}.",
 lambda c: f"**Stage groups:** I T1N0; II T2N0; III T3N0 or T1-3N1; IVA T4a or N2; IVB T4b or N3; IVC M1 {c('lydiatt2017')}.",
]),
('Clinical decision-making pathway', [
 lambda c: f"**Step 1.** Suspicious mass: imaging plus core biopsy or FNA {c('ji2026')}{c('geiger2021')}. Evidence: level 2.",
 lambda c: f"**Step 2.** Resectable tumor: parotidectomy (or gland excision) with clear margins, preserving a functioning facial nerve that is not encased {c('geiger2021')}{c('li2026')}. Evidence: guideline, level 3.",
 lambda c: f"**Step 3.** cN0 neck: elective neck dissection for high-grade or T3 to T4 tumors {c('yan2022')}{c('staibano2026')}. Evidence: level 3.",
 lambda c: f"**Step 4.** Adverse features (high grade, T3 to T4, close or positive margins, perineural invasion, nodes): postoperative radiotherapy {c('geiger2021')}. Evidence: guideline.",
 lambda c: f"**Step 5.** Recurrent or metastatic: molecular profiling; HER2-directed therapy if HER2-positive, androgen blockade if AR-positive {c('kanno2025')}{c('wotman2023')}. Evidence: level 4 to 5.",
]),
('Treatment', [
 lambda c: f"**Facial nerve:** in tumors adherent to an identifiable nerve, preservation matched sacrifice for recurrence-free survival (74.5% vs 76.6%), while sacrifice raised the odds of paralysis 11-fold {c('li2026')}.",
 lambda c: f"**Occult node rates by histology:** SDC 64%, undifferentiated 51%, carcinoma ex PA 34%, adenocarcinoma NOS 32%, mucoepidermoid 20%, acinic cell 17%, ACC 17% {c('yan2022')}.",
 lambda c: f"**Parotid cN0:** occult nodes in 32%, mostly levels II (28%) and III (11%), so dissect levels II to III (plus IV by judgment); cN+ needs levels I to V {c('ho2023')}.",
 lambda c: f"**Submandibular cancer:** occult nodes in 19.5%; elective neck dissection by default except low-stage, low-grade tumors {c('warshavsky2022')}.",
 lambda c: f"**Survival link:** elective neck dissection was associated with better disease-specific survival in high-grade N0 disease (adjusted HR 0.49), not in low or intermediate grade {c('staibano2026')}.",
 lambda c: f"**HER2-positive advanced disease:** trastuzumab plus docetaxel for high burden, trastuzumab plus pertuzumab for low burden; T-DM1 or trastuzumab deruxtecan at progression {c('wotman2023')}.",
 "**Typical regimen (from trial practice, not from the cited abstracts):** docetaxel 70 mg/m² plus trastuzumab 8 mg/kg loading then 6 mg/kg every 3 weeks.",
 lambda c: f"**AR-positive:** combined androgen blockade has clinical activity {c('kanno2025')}.",
]),
('Consultations and multidisciplinary care', [
 lambda c: f"**Tumor board:** head and neck surgery, radiation and medical oncology, neuroradiology and pathology {c('geiger2021')}.",
 lambda c: f"**Facial plastic surgery:** nerve grafting and reanimation when the nerve is sacrificed {c('li2026')}.",
 lambda c: f"**Molecular pathology:** fusion testing, HER2 and AR {c('skalova2022')}{c('kanno2025')}.",
]),
('Teaching pearls and practical tips', [
 "**Mnemonic GRADE** (Otobrain mnemonic, not from the literature): Grade decides the neck, Rule out metastatic skin cancer, ACC follows nerves, Don't cut a working facial nerve, Examine HER2 and AR.",
 lambda c: f"**Pearl:** SDC has the highest occult nodal rate (64%) {c('yan2022')}.",
 lambda c: f"**Pearl:** facial weakness does not always mean nerve invasion; 30.8% of resected nerves had no tumor, so decide on resection with intraoperative findings {c('park2019')}.",
 lambda c: f"**Pitfall:** treating ACC as cured at 5 years; distant metastasis can appear late {c('demorais2023')}.",
 lambda c: f"**Pitfall:** relying on FNA alone to exclude malignancy; FNA sensitivity is only about 60% {c('ji2026')}.",
]),
('Current research and recent advances', [
 lambda c: f"**Antibody-drug conjugates:** trastuzumab deruxtecan works even after progression on trastuzumab {c('kanno2025')}.",
 lambda c: f"**New WHO entities:** microsecretory adenocarcinoma and sclerosing microcystic adenocarcinoma {c('skalova2022')}.",
 lambda c: f"**Evidence gap:** no randomized trial defines elective neck dissection, adjuvant chemoradiation or adjuvant HER2 therapy; adjuvant HER2 data are small retrospective series {c('wotman2023')}{c('staibano2026')}.",
]),
('Clinical examples', [
 lambda c: f"**Typical:** a 66-year-old man has a 3.5 cm hard parotid mass with partial facial weakness. Core biopsy: SDC, HER2 3+. Total parotidectomy, levels I to V neck dissection, postoperative radiotherapy; HER2 therapy if it recurs {c('yan2022')}{c('wotman2023')}. (Composite case.)",
 lambda c: f"**Atypical:** a 50-year-old woman has a painless palatal swelling for 2 years with numbness of the cheek. MRI shows spread along V2; biopsy shows ACC. Resection with margins and postoperative radiotherapy; long surveillance for lung metastases {c('jaber2024')}{c('demorais2023')}. (Composite case.)",
]),
]
build('malignant_salivary.json', 'malignant-salivary-gland-neoplasms', 'Malignant neoplasms of the salivary glands', 'C08.9', 'Primary carcinomas of the major and minor salivary glands, a diverse group defined by histology, grade and molecular drivers, staged with AJCC 8th edition and managed with surgery, neck treatment by grade, and adjuvant radiotherapy.', refs, keys, S, subsite=7)
