import sys, os; sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from hnlib import *
refs = [
 R('sp_lxca'),
 R('zhou2025'),
 R('tcga2015'),
 P('lydiatt2017', '28128848', 'AJCC 8th edition staging summary', '5'),
 R('asco2018'),
 R('stachler2018'),
 R('sun2017'),
 R('cho2020'),
 R('va1991'),
 R('forastiere2003'),
 R('forastiere2013'),
 R('janoray2016'),
 P('bernier2005', '16161069', 'Pooled analysis of 2 RCTs (EORTC 22931, RTOG 9501)', '2'),
 R('mehanna2016'),
 P('lin2019', '31422220', 'Meta-analysis, 19 studies', '3'),
 R('uppaluri2025'),
]
keys = {'sp_lxca', 'zhou2025', 'lydiatt2017', 'asco2018', 'stachler2018', 'cho2020', 'va1991', 'forastiere2003', 'forastiere2013', 'janoray2016'}
S = [
('Epidemiology', [
 lambda c: f"**Burden:** about 13,150 new US laryngeal cancers and 3,710 deaths in 2017; mean age 65; incidence falling about 2% a year with less smoking {c('sp_lxca')}.",
 lambda c: f"**Global:** age-standardized incidence 2.293 per 100,000 in 2021; tobacco accounts for 66.46% of laryngeal cancer deaths {c('zhou2025')}.",
 lambda c: f"**Subsites:** glottis is commonest (up to 65%), then supraglottis; primary subglottic cancer is rare {c('sp_lxca')}. Early glottic cancer has its own Otobrain entry (Glottic squamous cell carcinoma).",
]),
('Pathophysiology', [
 lambda c: f"**Molecular:** TP53 and CDKN2A loss, 3q26/28 and 11q13/22 amplification; NSD1, AJUBA, FAT1 and NFE2L2 alterations cluster in laryngeal tumors {c('tcga2015')}.",
 "**Lymphatics by subsite (standard teaching):** supraglottis is lymphatic-rich and drains bilaterally to levels II to III, so early nodes are common; glottis has sparse lymphatics; subglottis drains to level VI (paratracheal and pretracheal, including the Delphian node) and the mediastinum.",
 "**Spaces (standard teaching):** pre-epiglottic and paraglottic spaces let tumors spread deep without mucosal signs; cartilage invasion moves tumors to T4a.",
]),
('Presenting findings', [
 lambda c: f"**Glottic:** early hoarseness {c('sp_lxca')}.",
 lambda c: f"**Supraglottic:** silent until late; sore throat, odynophagia, referred otalgia, 'hot potato' voice, or a neck mass {c('sp_lxca')}.",
 "**Subglottic (standard teaching):** stridor and dyspnea, often late and mistaken for asthma.",
 lambda c: f"**Red flags for expedited laryngoscopy:** tobacco use, neck mass, stridor or respiratory distress, recent neck surgery or intubation {c('stachler2018')}.",
]),
('Differential diagnosis', [
 lambda c: f"**Leukoplakia or dysplasia, benign lesions, granulomatous disease (TB, sarcoid, GPA), amyloid** {c('sp_lxca')}.",
 lambda c: f"**Other cancers:** verrucous and sarcomatoid SCC, chondrosarcoma (cricoid), minor salivary carcinoma, lymphoma, neuroendocrine carcinoma {c('sp_lxca')}.",
 "**Hypopharyngeal (piriform sinus) cancer** invading the larynx (standard teaching).",
]),
('Complete workup', [
 lambda c: f"**Laryngoscopy before imaging or reflux treatment** for persistent hoarseness {c('stachler2018')}; narrow band imaging sensitivity 0.94 and specificity 0.89 {c('sun2017')}.",
 lambda c: f"**Direct laryngoscopy with biopsy** maps extent; CT with contrast for spaces, cartilage and nodes {c('sp_lxca')}; for cartilage invasion CT sensitivity 66% and specificity 90%, MRI 88% and 81% {c('cho2020')}.",
 lambda c: f"**Supraglottis T (AJCC 8th):** T1 one subsite, normal fold mobility; T2 more than one adjacent supraglottic subsite, glottis, or outside the supraglottis (base of tongue, vallecula, medial piriform wall), no fixation; T3 fold fixation, postcricoid area, pre-epiglottic or paraglottic space, or inner thyroid cortex {c('lydiatt2017')}.",
 lambda c: f"**Glottis T:** T1a one fold, T1b both, normal mobility; T2 extends to supra- or subglottis and/or impaired mobility; T3 fixation, paraglottic space or inner thyroid cortex {c('lydiatt2017')}.",
 lambda c: f"**Subglottis T:** T1 limited to subglottis; T2 extends to the folds with normal or impaired mobility; T3 fixation, paraglottic space or inner thyroid cortex {c('lydiatt2017')}.",
 lambda c: f"**All subsites T4:** T4a through the outer thyroid cortex (or cricoid, for subglottis) or beyond the larynx (trachea, deep tongue muscles, strap muscles, thyroid, esophagus); T4b prevertebral space, encased carotid or mediastinum {c('lydiatt2017')}.",
 lambda c: f"**N and stage:** same N as oral cavity (ENE included); I T1N0, II T2N0, III T3N0 or T1-3N1, IVA T4a or N2, IVB T4b or N3, IVC M1 {c('lydiatt2017')}.",
 lambda c: f"**Before treatment:** chest imaging or PET/CT for advanced disease; baseline voice and swallowing assessment {c('sp_lxca')}{c('asco2018')}.",
]),
('Clinical decision-making pathway', [
 lambda c: f"**Step 1.** T1 to T2 N0: single modality aimed at larynx preservation (transoral surgery or radiotherapy) {c('asco2018')}. Evidence: guideline.",
 lambda c: f"**Step 2.** Supraglottic N0: treat the neck electively, usually both sides, because of bilateral lymphatics (standard practice; salvage data show 24% occult nodes in supraglottic recurrence) {c('lin2019')}. Evidence: level 3.",
 lambda c: f"**Step 3.** T3 with a functioning larynx: organ preservation with concurrent cisplatin chemoradiation, or induction then radiation, or partial laryngectomy {c('asco2018')}{c('forastiere2003')}. Evidence: level 2.",
 lambda c: f"**Step 4.** T4a or a dysfunctional larynx: total laryngectomy with neck dissection and adjuvant therapy {c('asco2018')}. Evidence: guideline.",
 lambda c: f"**Step 5.** After chemoradiation: PET/CT at 12 weeks decides on neck dissection {c('mehanna2016')}. Evidence: level 2.",
 lambda c: f"**Step 6.** Residual or recurrent cancer: salvage laryngectomy; consider elective neck dissection for supraglottic or recurrent T3 to T4 tumors {c('lin2019')}. Evidence: level 3.",
]),
('Treatment', [
 lambda c: f"**VA trial:** induction cisplatin-5FU then radiation matched laryngectomy for 2-year survival (68%) and preserved 64% of larynges {c('va1991')}.",
 lambda c: f"**RTOG 91-11:** concurrent cisplatin plus radiation gave the highest 2-year larynx preservation (88% vs 75% induction vs 70% radiation alone) {c('forastiere2003')}; confirmed at 10 years, with more non-cancer deaths {c('forastiere2013')}.",
 lambda c: f"**Induction regimen:** TPF beat PF for 10-year larynx preservation (70.3% vs 46.5%) {c('janoray2016')}.",
 lambda c: f"**Adjuvant:** add concurrent cisplatin (days 1, 22, 43) to postoperative radiation for positive margins or extranodal extension {c('bernier2005')}.",
 lambda c: f"**Perioperative pembrolizumab (KEYNOTE-689):** 36-month event-free survival 59.8% vs 45.9% (HR 0.66) in CPS 10 or more, including laryngeal primaries {c('uppaluri2025')}.",
 lambda c: f"**Subglottic and T4a with cartilage destruction:** surgery first; chemoradiation is for patients unfit for surgery {c('sp_lxca')}{c('asco2018')}.",
 "**Rehabilitation after laryngectomy (standard practice):** tracheoesophageal puncture with voice prosthesis, electrolarynx or esophageal speech; heat and moisture exchangers.",
]),
('Consultations and multidisciplinary care', [
 lambda c: f"**Tumor board** with head and neck surgery, radiation and medical oncology {c('asco2018')}.",
 lambda c: f"**Speech-language pathology** before treatment and for laryngectomy voice rehabilitation {c('asco2018')}.",
 "**Dental, nutrition, smoking cessation, thyroid function monitoring** after radiation or hemithyroidectomy (standard practice).",
]),
('Teaching pearls and practical tips', [
 "**Mnemonic SGS** (Otobrain mnemonic, not from the literature): Supraglottic spreads to both necks, Glottic stays local and talks early, Subglottic is silent and spreads to level VI.",
 lambda c: f"**Pearl:** fold fixation means at least T3 {c('lydiatt2017')}.",
 lambda c: f"**Pearl:** MRI is more sensitive and CT more specific for cartilage invasion {c('cho2020')}.",
 lambda c: f"**Pitfall:** organ preservation chemoradiation for T4a cartilage destruction {c('asco2018')}.",
 "**Pitfall:** forgetting level VI and the thyroid in subglottic and transglottic tumors.",
]),
('Current research and recent advances', [
 lambda c: f"**Immunotherapy before surgery** (KEYNOTE-689) {c('uppaluri2025')}.",
 lambda c: f"**Non-cancer mortality** after concurrent chemoradiation has shifted attention to late swallowing toxicity {c('forastiere2013')}.",
 lambda c: f"**Evidence gap:** no RCT compares primary surgery with organ preservation for T3; subglottic cancer data are small series {c('asco2018')}{c('sp_lxca')}.",
]),
('Clinical examples', [
 lambda c: f"**Typical:** a 63-year-old smoker has odynophagia, left otalgia and a 3 cm left level II node. A supraglottic tumor involves the epiglottis and aryepiglottic fold with pre-epiglottic space invasion (T3N1, stage III). Cisplatin chemoradiation to both necks; PET/CT at 12 weeks {c('lydiatt2017')}{c('forastiere2003')}{c('mehanna2016')}. (Composite case.)",
 lambda c: f"**Atypical:** a 70-year-old treated for asthma has worsening stridor. Scope shows a subglottic mass; CT shows cricoid erosion (T4a). Awake tracheostomy below the tumor, then total laryngectomy with thyroidectomy and level VI dissection, and adjuvant radiation {c('lydiatt2017')}{c('asco2018')}. (Composite case.)",
]),
]
build('laryngeal_cancer.json', 'laryngeal-cancer', 'Malignant tumors of the larynx', 'C32.9', 'Squamous cell carcinoma and rarer cancers of the supraglottis, glottis and subglottis, staged by subsite (AJCC 8th edition) and treated with larynx-preserving surgery or radiation when early, and chemoradiation or laryngectomy when advanced.', refs, keys, S, subsite=5)
