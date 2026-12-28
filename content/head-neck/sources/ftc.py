import sys, os; sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from hnlib import *
refs = [
 P('baloch2022', '35288841', 'WHO 2022 classification overview', '5'),
 P('juhlin2023', '36445235', 'Review of WHO 2022 nomenclature and grading', '5'),
 P('ito2024', '39213599', 'Narrative review of prognostic factors', '5'),
 P('yamazaki2024', '38006314', 'Retrospective cohort, 474 patients', '3'),
 P('yamazaki2022', '35169976', 'Retrospective cohort, 264 encapsulated angioinvasive FTC', '3'),
 P('leong2023', '36031639', 'Retrospective cohort, 292 patients', '3'),
 P('haugen2016', '26462967', 'ATA clinical practice guideline', 'Guideline'),
 P('ali2023', '37427847', 'Bethesda System 3rd edition (consensus)', '5'),
 P('steward2019', '30419129', 'Prospective blinded multicenter diagnostic study, 286 nodules', '2'),
 P('perrier2018', '29092098', 'AJCC 8th edition staging review', '5'),
 P('tondi2024', '38244615', 'Institutional series and systematic review, 32 cases', '4'),
 P('schlumberger2015', '25671254', 'Phase 3 RCT (SELECT), 392 patients', '2'),
]
keys = {'baloch2022', 'yamazaki2024', 'yamazaki2022', 'leong2023', 'haugen2016', 'ali2023', 'steward2019', 'perrier2018', 'schlumberger2015', 'ito2024'}
S = [
('Epidemiology', [
 "**Frequency (standard teaching):** the second most common differentiated thyroid cancer, roughly 5% to 10% of cases; more common in iodine-deficient regions; peaks in the 40s to 60s, more often in women.",
 lambda c: f"**Subtype mix:** in 474 resected cases, 30% were minimally invasive, 55% encapsulated angioinvasive and 16% widely invasive {c('yamazaki2024')}.",
 "**Oncocytic carcinoma (standard teaching):** formerly Hürthle cell carcinoma; now a separate entity, older patients, more often radioiodine-resistant.",
]),
('Pathophysiology', [
 lambda c: f"**Molecular:** follicular carcinoma is a RAS-like malignancy, with invasive encapsulated follicular variant PTC; papillary carcinomas are BRAF-like {c('baloch2022')}.",
 "**Other drivers (standard teaching):** PAX8-PPARG fusion, PTEN and TERT promoter mutations; TERT marks aggressive disease.",
 lambda c: f"**Diagnosis needs invasion:** capsular or vascular invasion separates carcinoma from follicular adenoma, so cytology cannot make the diagnosis {c('ito2024')}.",
 lambda c: f"**Spread:** hematogenous, to lung and bone, rather than lymphatic; nodal metastasis is uncommon {c('ito2024')}.",
 lambda c: f"**High grade:** tumors with necrosis or high mitotic count are now differentiated high-grade thyroid carcinoma {c('juhlin2023')}, an aggressive group {c('tondi2024')}.",
]),
('Presenting findings', [
 "**Typical (standard teaching):** solitary, painless, often larger nodule; euthyroid.",
 "**Distant metastasis first (standard teaching):** a pathologic fracture or lytic bone lesion, or lung nodules, can be the first sign.",
 "**Red flags:** rapid growth, fixation, hoarseness, bone pain (standard teaching).",
]),
('Differential diagnosis', [
 lambda c: f"**Follicular adenoma, follicular nodular disease (adenomatous nodules), NIFTP, follicular variant PTC, oncocytic adenoma or carcinoma** {c('baloch2022')}.",
 "**Metastasis to the thyroid** (renal cell carcinoma) and parathyroid adenoma can mimic a follicular lesion (standard teaching).",
]),
('Complete workup', [
 lambda c: f"**Ultrasound, TSH and FNA:** a follicular lesion is usually reported as Bethesda IV (follicular neoplasm) {c('ali2023')}.",
 lambda c: f"**Bethesda IV risk of malignancy (2023 average about 30%; from the Bethesda manual, check against the source)** {c('ali2023')}.",
 lambda c: f"**Molecular testing of Bethesda III or IV:** ThyroSeq v3 sensitivity 94%, specificity 82%, NPV 97%, PPV 66%; may avoid diagnostic surgery in up to 61% {c('steward2019')}.",
 lambda c: f"**Staging (AJCC 8th):** same T, N, M and age 55 cutoff as papillary cancer; under 55 stage I, or II with distant metastasis; 55 or older, T3a over 4 cm confined is stage II, T4a stage III, T4b IVA, M1 IVB {c('perrier2018')}.",
 lambda c: f"**Pathology report:** subtype (minimally invasive, encapsulated angioinvasive, widely invasive) and number of vessels invaded {c('baloch2022')}{c('yamazaki2024')}.",
 lambda c: f"**Distant disease:** chest CT, bone imaging when symptomatic, and post-therapy radioiodine scan {c('haugen2016')}.",
]),
('Clinical decision-making pathway', [
 lambda c: f"**Step 1.** Bethesda IV: molecular testing or diagnostic lobectomy {c('haugen2016')}{c('steward2019')}. Evidence: level 2.",
 lambda c: f"**Step 2.** Minimally invasive FTC after lobectomy: no completion surgery needed in most patients {c('haugen2016')}{c('yamazaki2024')}. Evidence: level 3.",
 lambda c: f"**Step 3.** Encapsulated angioinvasive FTC: completion thyroidectomy and radioiodine are favored with extensive vascular invasion (2 or more vessels in one series, 4 or more in another), age 55 or older, or size over 4 cm {c('yamazaki2022')}{c('leong2023')}. Evidence: level 3.",
 lambda c: f"**Step 4.** Widely invasive FTC or distant metastasis: total thyroidectomy then radioiodine therapy {c('haugen2016')}. Evidence: guideline.",
 lambda c: f"**Step 5.** Radioiodine-refractory progressive disease: lenvatinib or other kinase inhibitors {c('schlumberger2015')}. Evidence: level 2.",
]),
('Treatment', [
 lambda c: f"**Outcome by subtype:** 10-year disease-free survival 97.3% (minimally invasive), 84.2% (encapsulated angioinvasive) and 69.9% (widely invasive); vascular invasion of 2 or more vessels HR 6.8 {c('yamazaki2024')}.",
 lambda c: f"**Extent of vascular invasion:** distant metastasis 31.7% with 4 or more foci vs 6.3% with fewer than 4 vs 3.6% for minimally invasive {c('leong2023')}.",
 lambda c: f"**Vascular invasion beats capsular invasion** as a prognostic marker; widely invasive FTC without vascular invasion behaves like minimally invasive FTC {c('ito2024')}.",
 lambda c: f"**Radioiodine:** for distant metastases and high-risk disease; iodine-avid lung metastases in young patients respond best {c('haugen2016')}.",
 lambda c: f"**SELECT:** lenvatinib 24 mg daily prolonged PFS (18.3 vs 3.6 months) in radioiodine-refractory differentiated cancer {c('schlumberger2015')}.",
 "**Bone metastases (standard practice):** surgery or stereotactic radiotherapy for symptomatic or weight-bearing lesions; antiresorptive therapy.",
]),
('Consultations and multidisciplinary care', [
 lambda c: f"**Endocrinology and nuclear medicine** for radioiodine and TSH suppression; **pathology** for invasion counts {c('haugen2016')}.",
 "**Orthopedics, radiation oncology and medical oncology** for distant disease (standard practice).",
]),
('Teaching pearls and practical tips', [
 "**Mnemonic FOLLICLE** (Otobrain mnemonic, not from the literature): FNA can't tell, Only invasion makes cancer, Lungs and bones not nodes, Lobectomy for minimal invasion, Invasion of vessels drives risk, Completion when angioinvasive, Lenvatinib when refractory, Elderly and big do worse.",
 lambda c: f"**Pearl:** count the vessels; vascular invasion matters more than capsular invasion {c('ito2024')}.",
 lambda c: f"**Pearl:** age 55 or older plus 2 or more invaded vessels gave 66.4% 10-year disease-free survival {c('yamazaki2022')}.",
 "**Pitfall:** expecting FNA or frozen section to diagnose follicular carcinoma.",
 "**Pitfall:** a 'thyroid' bone metastasis with no thyroid workup.",
]),
('Current research and recent advances', [
 lambda c: f"**WHO 2022:** oncocytic carcinoma separated from FTC; new differentiated high-grade category {c('juhlin2023')}.",
 lambda c: f"**Molecular classifiers** reduce diagnostic lobectomies for indeterminate nodules {c('steward2019')}.",
 lambda c: f"**Evidence gap:** the vascular invasion cutoff (2 vs 4 vessels) differs between cohorts, and no trial has tested completion thyroidectomy {c('yamazaki2022')}{c('leong2023')}.",
]),
('Clinical examples', [
 lambda c: f"**Typical:** a 46-year-old woman has a 3 cm Bethesda IV nodule; molecular test shows NRAS. Lobectomy shows minimally invasive FTC: observation, no completion surgery {c('steward2019')}{c('yamazaki2024')}. (Composite case.)",
 lambda c: f"**Atypical:** a 68-year-old man presents with a pathologic femur fracture; biopsy shows thyroglobulin-positive follicular carcinoma. Total thyroidectomy, femur fixation and radioiodine: M1, stage IVB {c('perrier2018')}{c('haugen2016')}. (Composite case.)",
]),
]
build('follicular_thyroid_cancer.json', 'follicular-thyroid-carcinoma', 'Follicular thyroid cancer', 'C73', 'Follicular thyroid carcinoma, a RAS-like differentiated thyroid cancer defined by capsular or vascular invasion; spreads by blood to lung and bone, and its risk depends on the subtype and the number of invaded vessels.', refs, keys, S, subsite=8)
