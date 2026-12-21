import sys, os; sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from hnlib import *
refs = [
 P('wells2015', '25810047', 'ATA clinical practice guideline (67 recommendations)', 'Guideline'),
 P('trimboli2023', '36877452', 'Umbrella review of 23 systematic reviews', '1'),
 P('meijer2010', '19563448', 'Individual-data meta-analysis, 10 studies', '2'),
 P('pelizzo2015', '24064755', 'Single-institution series, 31 RET carriers', '4'),
 P('dibenedetto2024', '39839784', 'Retrospective series, 23 pediatric RET carriers', '4'),
 P('wirth2020', '32846061', 'Phase 1-2 trial (LIBRETTO-001)', '3'),
 P('hadoux2023', '37870969', 'Phase 3 RCT (LIBRETTO-531), 291 patients', '2'),
 P('elisei2013', '24002501', 'Phase 3 RCT (EXAM), 330 patients', '2'),
 P('wells2012', '22025146', 'Phase 3 RCT (ZETA), 331 patients', '2'),
]
keys = {'wells2015', 'trimboli2023', 'meijer2010', 'pelizzo2015', 'wirth2020', 'hadoux2023', 'elisei2013', 'wells2012'}
S = [
('Epidemiology', [
 "**Frequency (standard teaching):** about 1% to 2% of thyroid cancers in the US; about 75% sporadic and 25% hereditary.",
 lambda c: f"**Hereditary forms:** MEN2A (MTC, pheochromocytoma, hyperparathyroidism), MEN2B (MTC, pheochromocytoma, marfanoid habitus, mucosal neuromas, intestinal ganglioneuromatosis) {c('dibenedetto2024')}.",
 lambda c: f"**Genotype-risk link:** in 31 RET carriers, MTC was found in 100% with codon 634 and in 60% with codon 618 at prophylactic surgery {c('pelizzo2015')}.",
]),
('Pathophysiology', [
 "**Cell of origin (standard teaching):** parafollicular C cells (neural crest), which secrete calcitonin and CEA; not TSH-dependent and do not take up iodine.",
 lambda c: f"**RET:** RET mutations occur in about 70% of MTC (germline in hereditary, somatic in many sporadic tumors) {c('wirth2020')}.",
 "**ATA RET risk (standard teaching):** highest risk M918T (MEN2B); high risk C634 and A883F; moderate risk other codons.",
 "**Progression (standard teaching):** C-cell hyperplasia to multifocal bilateral MTC in hereditary disease; early spread to central and lateral nodes.",
]),
('Presenting findings', [
 "**Sporadic (standard teaching):** solitary nodule in the upper thyroid, often with nodes at diagnosis; diarrhea or flushing from high calcitonin in advanced disease.",
 "**Hereditary:** found by RET screening of relatives, or by bilateral disease in a young patient; MEN2B face (bumpy lips and tongue) (standard teaching).",
 "**Red flags:** high calcitonin, diarrhea, bone pain, adrenal mass (standard teaching).",
]),
('Differential diagnosis', [
 lambda c: f"**Other thyroid nodules and cancers:** follicular neoplasm, papillary carcinoma, anaplastic carcinoma; MTC may be called follicular neoplasm or suspicious on cytology {c('trimboli2023')}.",
 "**Raised calcitonin without MTC:** kidney failure, proton pump inhibitors, hypercalcemia, C-cell hyperplasia, other neuroendocrine tumors (standard teaching).",
]),
('Complete workup', [
 lambda c: f"**Calcitonin is the most reliable marker;** stimulation tests add nothing; ultrasound sensitivity is suboptimal; cytology detects MTC in just over half of cases, so measure calcitonin in the FNA washout {c('trimboli2023')}.",
 lambda c: f"**Before surgery:** serum calcitonin and CEA, neck ultrasound, germline RET testing in every patient, and exclude pheochromocytoma (plasma or urine metanephrines) and hyperparathyroidism (calcium) {c('wells2015')}.",
 "**Extent imaging (standard practice):** CT chest and liver MRI, bone imaging when calcitonin is over about 500 pg/mL or nodes are extensive.",
 lambda c: f"**Staging (AJCC 8th, table from the AJCC manual, check against the source):** T and N as for differentiated thyroid cancer, no age split; I T1N0; II T2-T3 N0; III T1-T3 N1a; IVA T4a any N or T1-T3 N1b; IVB T4b; IVC M1 {c('wells2015')}.",
 "**Pathology (standard teaching):** calcitonin, chromogranin and CEA positive, thyroglobulin negative; amyloid stroma.",
]),
('Clinical decision-making pathway', [
 lambda c: f"**Step 1.** Pheochromocytoma first: if present, remove it before thyroid surgery {c('wells2015')}. Evidence: guideline.",
 lambda c: f"**Step 2.** No lateral nodes or distant disease: total thyroidectomy with central (level VI) neck dissection {c('wells2015')}. Evidence: guideline.",
 lambda c: f"**Step 3.** Lateral nodes on imaging: add lateral neck dissection (II to V) {c('wells2015')}. Evidence: guideline.",
 lambda c: f"**Step 4.** RET carrier: prophylactic thyroidectomy timed by codon risk, in the first year of life for M918T and by age 5 for C634, with central dissection only when needed (ages from the ATA guideline, check against the source) {c('wells2015')}{c('pelizzo2015')}. Evidence: guideline.",
 lambda c: f"**Step 5.** After surgery: calcitonin and CEA at about 3 months, then follow doubling times {c('meijer2010')}. Evidence: level 2.",
 lambda c: f"**Step 6.** Progressive metastatic disease: RET-selective inhibitor (selpercatinib) when RET-mutant; cabozantinib or vandetanib otherwise {c('hadoux2023')}{c('elisei2013')}{c('wells2012')}. Evidence: level 2.",
]),
('Treatment', [
 lambda c: f"**Doubling time:** calcitonin and CEA doubling time under 1 year predicts death (HR 21.5 for calcitonin) and recurrence; CEA doubling time predicts better than calcitonin {c('meijer2010')}.",
 lambda c: f"**Selpercatinib (LIBRETTO-001):** response 73% in treatment-naive and 69% in pretreated RET-mutant MTC; 1-year PFS 92% and 82% {c('wirth2020')}.",
 lambda c: f"**LIBRETTO-531:** selpercatinib vs cabozantinib or vandetanib: 12-month PFS 86.8% vs 65.7% (HR 0.28), response 69.4% vs 38.8%, discontinuation for adverse events 4.7% vs 26.8% {c('hadoux2023')}.",
 lambda c: f"**Cabozantinib (EXAM):** 140 mg daily, PFS 11.2 vs 4.0 months (HR 0.28) {c('elisei2013')}. **Vandetanib (ZETA):** 300 mg daily, PFS HR 0.46 {c('wells2012')}.",
 "**No role (standard teaching):** radioiodine and TSH suppression do not treat MTC; levothyroxine is replacement only.",
 lambda c: f"**Prophylactic surgery:** none of 21 carriers with MTC found at prophylactic thyroidectomy had nodal disease, with no permanent nerve palsy {c('pelizzo2015')}.",
]),
('Consultations and multidisciplinary care', [
 lambda c: f"**Genetics** (RET testing and cascade screening of relatives), **endocrinology** (pheochromocytoma, hyperparathyroidism), **medical oncology** {c('wells2015')}{c('dibenedetto2024')}.",
 "**Pediatric surgery and anesthesia** for prophylactic thyroidectomy in children (standard practice).",
]),
('Teaching pearls and practical tips', [
 "**Mnemonic C-CELL** (Otobrain mnemonic, not from the literature): Calcitonin and CEA, Check for pheochromocytoma first, Every patient gets RET testing, Level VI dissection always, Lacks iodine uptake.",
 lambda c: f"**Pearl:** rule out pheochromocytoma before any MTC surgery {c('wells2015')}.",
 lambda c: f"**Pearl:** CEA doubling time is the stronger prognostic marker {c('meijer2010')}.",
 lambda c: f"**Pitfall:** relying on cytology alone; send calcitonin in the FNA washout {c('trimboli2023')}.",
 "**Pitfall:** giving radioiodine for MTC.",
]),
('Current research and recent advances', [
 lambda c: f"**Selective RET inhibitors** replaced multikinase inhibitors as first line for RET-mutant disease {c('hadoux2023')}.",
 lambda c: f"**Pediatric carriers:** disease events in 52.6% of children with MTC at surgery, supporting surgery before cancer develops {c('dibenedetto2024')}.",
 lambda c: f"**Evidence gap:** no overall survival benefit has yet been shown for multikinase inhibitors {c('wells2012')}; long-term RET inhibitor resistance is not yet characterized {c('hadoux2023')}.",
]),
('Clinical examples', [
 lambda c: f"**Typical:** a 52-year-old woman has a 2 cm upper-pole nodule, FNA suspicious, calcitonin 850 pg/mL, germline RET negative, metanephrines normal. Total thyroidectomy with central and lateral neck dissection: T2 N1b, stage IVA {c('wells2015')}. (Composite case.)",
 lambda c: f"**Atypical:** a 4-year-old with a RET C634 mutation found by family screening has normal calcitonin. Prophylactic total thyroidectomy shows a 2 mm focus of MTC {c('pelizzo2015')}. (Composite case.)",
]),
]
build('medullary_thyroid_cancer.json', 'medullary-thyroid-carcinoma', 'Medullary thyroid cancer', 'C73', 'Medullary thyroid carcinoma, a C-cell cancer that secretes calcitonin and CEA; about a quarter is hereditary (MEN2, RET), it does not take up iodine, and surgery is the main cure.', refs, keys, S, subsite=8)
