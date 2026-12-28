import sys, os; sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from hnlib import *
refs = [
 P('davies2014', '24557566', 'SEER trend analysis, 1975 to 2009', '3'),
 P('lim2017', '28362912', 'SEER-9 registry analysis, 77,276 patients', '3'),
 P('tcga2014', '25417114', 'Genomic characterization, 496 tumors (TCGA)', '3'),
 P('xing2013', '23571588', 'Multicenter retrospective cohort, 1,849 patients', '3'),
 P('liu2017', '27581851', 'Genetic-clinical cohort, 1,051 patients', '3'),
 P('nikiforov2016', '27078145', 'International multidisciplinary cohort and consensus, 210 patients', '3'),
 P('baloch2022', '35288841', 'WHO 2022 classification overview', '5'),
 P('haugen2016', '26462967', 'ATA clinical practice guideline', 'Guideline'),
 P('perrier2018', '29092098', 'AJCC 8th edition staging review', '5'),
 P('tam2018', '30141373', 'Single-center cohort comparing AJCC 7th and 8th, 2,579 patients', '3'),
 P('ghaznavi2018', '29897011', 'Registry cohort, 4,881 patients under 55', '3'),
 P('adam2014', '25203876', 'National Cancer Database cohort, 61,775 patients', '3'),
 P('leboulleux2022', '35263518', 'Phase 3 noninferiority RCT (ESTIMABL2), 730 evaluable patients', '2'),
 P('mallick2012', '22551128', 'Noninferiority RCT (HiLo), 438 patients', '2'),
 P('cho2019', '31368412', 'Systematic review and meta-analysis', '2'),
 P('ito2014', '24001104', 'Observational cohort, 1,235 patients under surveillance', '3'),
 P('koshkina2020', '32297926', 'Systematic review and meta-analysis, 5 studies', '2'),
 P('vandijk2022', '35142816', 'Systematic review and meta-analysis, 1,770 patients', '3'),
 P('schlumberger2015', '25671254', 'Phase 3 RCT (SELECT), 392 patients', '2'),
]
keys = {'davies2014', 'lim2017', 'xing2013', 'nikiforov2016', 'haugen2016', 'perrier2018', 'adam2014', 'leboulleux2022', 'cho2019', 'ito2014', 'schlumberger2015', 'liu2017'}
S = [
('Epidemiology', [
 lambda c: f"**Incidence:** US thyroid cancer incidence nearly tripled from 4.9 to 14.3 per 100,000 (1975 to 2009), almost entirely papillary thyroid carcinoma (PTC), while mortality stayed about 0.5 per 100,000; the rise in women was almost 4 times that in men {c('davies2014')}.",
 lambda c: f"**Overdiagnosis and true increase:** most of the rise is small cancers found on imaging, but distant-stage PTC incidence and incidence-based mortality also rose (mortality 1.1% per year, 2.9% per year for distant PTC) {c('lim2017')}.",
 "**Risk factors (standard teaching):** childhood radiation exposure, family history of thyroid cancer, and familial syndromes (FAP, Cowden, Carney complex).",
]),
('Pathophysiology', [
 lambda c: f"**Molecular:** PTC is driven by MAPK pathway alterations, mainly BRAF V600E and RET fusions, with RAS in follicular-patterned tumors; genomic study left only 3.5% without a known driver {c('tcga2014')}.",
 lambda c: f"**BRAF and TERT:** PTC-specific mortality was 0.6% with neither mutation, 2.4% with BRAF V600E alone, 6.3% with TERT promoter alone and 22.7% with both {c('liu2017')}.",
 lambda c: f"**WHO 2022:** PTC subtypes (classic, tall cell, hobnail, columnar and others) are the BRAF-like group; invasive encapsulated follicular variant PTC and follicular carcinoma are RAS-like; papillary microcarcinoma is no longer a subtype and is subtyped like larger tumors {c('baloch2022')}.",
 lambda c: f"**NIFTP:** noninvasive encapsulated follicular variant was renamed noninvasive follicular thyroid neoplasm with papillary-like nuclear features; all 109 such patients were disease-free at a median 13 years, most after lobectomy alone {c('nikiforov2016')}.",
 "**Histology (standard teaching):** papillae, psammoma bodies, and nuclear features (grooves, pseudoinclusions, optically clear 'Orphan Annie' nuclei); spreads by lymphatics to central (VI) then lateral nodes.",
]),
('Presenting findings', [
 "**Typical (standard teaching):** painless thyroid nodule found on exam or incidentally on imaging; euthyroid.",
 "**Nodes:** a lateral neck node can be the first sign, sometimes cystic in young adults (standard teaching).",
 "**Red flags (standard teaching):** hoarseness (recurrent laryngeal nerve), dysphagia, hemoptysis, stridor, fixed mass or rapid growth.",
]),
('Differential diagnosis', [
 lambda c: f"**Other thyroid nodules:** benign follicular nodular disease, follicular adenoma, NIFTP, follicular carcinoma, medullary carcinoma {c('baloch2022')}.",
 "**Cystic lateral neck mass in an adult:** metastatic PTC or HPV-positive oropharyngeal cancer before branchial cleft cyst (standard teaching).",
]),
('Complete workup', [
 lambda c: f"**Ultrasound of thyroid and neck nodes, TSH, FNA** reported by Bethesda; preoperative laryngeal exam if voice change or extensive disease {c('haugen2016')}.",
 lambda c: f"**Cross-sectional imaging (CT with contrast or MRI)** for fixed, bulky or invasive disease {c('haugen2016')}.",
 lambda c: f"**AJCC 8th stage groups, under 55:** stage I without distant metastasis, stage II with distant metastasis {c('perrier2018')}.",
 lambda c: f"**AJCC 8th stage groups, 55 or older:** I T1-T2 N0/NX; II T1-T2 N1, or T3a (over 4 cm, confined) any N, or T3b (gross invasion of strap muscles only); III T4a (subcutaneous tissue, larynx, trachea, esophagus or recurrent laryngeal nerve); IVA T4b (prevertebral fascia, encased carotid or internal jugular); IVB M1 {c('perrier2018')}.",
 lambda c: f"**T and N detail (table from the AJCC manual, check against the source):** T1a 1 cm or less, T1b over 1 to 2 cm, T2 over 2 to 4 cm, all confined to the thyroid; minor microscopic extrathyroidal extension no longer upstages; N1a levels VI or VII, N1b lateral (I to V) or retropharyngeal {c('perrier2018')}.",
 lambda c: f"**Stage shift:** with the age cutoff raised to 55, stage I to II rose from 67% to 95% of patients and 10-year disease-specific survival for stage II fell to 88.3% {c('tam2018')}.",
 lambda c: f"**ATA risk of recurrence** (low, intermediate, high) is separate from AJCC stage {c('haugen2016')}; combined with stage it refines survival under 55 (10-year disease-specific survival 100% for stage I low risk vs 61% for stage II high risk aged 45 to 55) {c('ghaznavi2018')}.",
]),
('Clinical decision-making pathway', [
 lambda c: f"**Step 1.** Low-risk microcarcinoma (1 cm or less, no nodes, extension or invasion of nerve or trachea): offer active surveillance as an alternative to surgery {c('haugen2016')}{c('cho2019')}. Evidence: level 2.",
 lambda c: f"**Step 2.** Tumor 1 to 4 cm without nodes or extension: lobectomy or total thyroidectomy {c('haugen2016')}; extent of surgery did not change survival {c('adam2014')}. Evidence: level 3.",
 lambda c: f"**Step 3.** Over 4 cm, gross extrathyroidal extension, clinical nodes or distant metastasis: total thyroidectomy with therapeutic neck dissection of involved compartments {c('haugen2016')}. Evidence: guideline.",
 lambda c: f"**Step 4.** After surgery, assign ATA risk and decide on radioiodine: none for most low-risk patients {c('leboulleux2022')}; adjuvant for intermediate; treatment for high risk {c('haugen2016')}. Evidence: level 2.",
 lambda c: f"**Step 5.** TSH suppression and surveillance with ultrasound and thyroglobulin, tailored to response to therapy {c('haugen2016')}. Evidence: guideline.",
 lambda c: f"**Step 6.** Progressive radioiodine-refractory disease: multikinase or targeted therapy {c('schlumberger2015')}. Evidence: level 2.",
]),
('Treatment', [
 lambda c: f"**Extent of surgery:** in 61,775 patients with 1 to 4 cm PTC, total thyroidectomy and lobectomy gave similar survival (HR 0.96) {c('adam2014')}.",
 lambda c: f"**Radioiodine in low-risk disease (ESTIMABL2):** no radioiodine was noninferior to 1.1 GBq ablation; 95.6% vs 95.9% event-free at 3 years {c('leboulleux2022')}.",
 lambda c: f"**Ablation dose (HiLo):** 1.1 GBq (30 mCi) matched 3.7 GBq (100 mCi) (ablation success 85.0% vs 88.9%) with fewer adverse events (21% vs 33%) and fewer hospital stays of 3 days or more {c('mallick2012')}.",
 lambda c: f"**Active surveillance:** pooled 5-year growth of 3 mm or more 5.3% and new nodal metastasis 1.6% {c('cho2019')}; no distant metastasis or deaths among 1,235 patients observed {c('ito2014')}; younger patients progress more often {c('koshkina2020')}.",
 lambda c: f"**Radiofrequency ablation of microcarcinoma:** complete disappearance 79%, progression 1.5%, 3 major complications in 1,770 patients {c('vandijk2022')}.",
 lambda c: f"**Radioiodine-refractory disease (SELECT):** lenvatinib 24 mg daily: PFS 18.3 vs 3.6 months, response 64.8%; hypertension in 67.8% {c('schlumberger2015')}.",
 "**Levothyroxine (standard practice):** TSH goal by risk, for example 0.5 to 2 mU/L for low risk with excellent response and below 0.1 mU/L for structural disease.",
]),
('Consultations and multidisciplinary care', [
 lambda c: f"**Endocrinology** (radioiodine, TSH goals, thyroglobulin follow-up), **nuclear medicine**, **pathology** (subtype, NIFTP, molecular), and **medical oncology** for refractory disease {c('haugen2016')}.",
 "**Speech pathology** for voice change after surgery; **genetics** for familial cases (standard practice).",
]),
('Teaching pearls and practical tips', [
 "**Mnemonic PAPILLARY** (Otobrain mnemonic, not from the literature): Psammoma bodies, Age 55 decides stage, Painless nodule, Indolent mostly, Lymph nodes common, Lobectomy is often enough, Ablation only when needed, RET and RAS and BRAF, Young people grow more on surveillance.",
 lambda c: f"**Pearl:** under 55, distant metastasis is still only stage II {c('perrier2018')}.",
 lambda c: f"**Pearl:** BRAF plus TERT promoter mutations mark the highest-risk PTC {c('liu2017')}.",
 lambda c: f"**Pitfall:** sending a NIFTP patient for completion thyroidectomy and radioiodine {c('nikiforov2016')}.",
 "**Pitfall:** skipping a lateral neck ultrasound before surgery; missed nodes drive persistent disease.",
]),
('Current research and recent advances', [
 lambda c: f"**De-escalation:** no radioiodine for low-risk disease {c('leboulleux2022')}, lobectomy for 1 to 4 cm tumors {c('adam2014')}, and active surveillance or ablation for microcarcinoma {c('vandijk2022')}.",
 lambda c: f"**Molecular risk:** BRAF V600E was linked to higher PTC mortality (5.3% vs 1.1%) but not independently of tumor features {c('xing2013')}.",
 lambda c: f"**Evidence gap:** extent-of-surgery data are observational {c('adam2014')}; long-term surveillance data come mostly from Japan {c('ito2014')}.",
]),
('Clinical examples', [
 lambda c: f"**Typical:** a 38-year-old woman has a 1.8 cm nodule, Bethesda VI, no nodes on ultrasound. Lobectomy shows classic PTC, pT1b N0 (stage I), ATA low risk: levothyroxine only if needed, no radioiodine {c('adam2014')}{c('leboulleux2022')}. (Composite case.)",
 lambda c: f"**Atypical:** a 67-year-old man has a 3 cm PTC with gross tracheal invasion and lateral nodes. Total thyroidectomy with tracheal shave, central and lateral neck dissection: T4a N1b, stage III; radioiodine therapy {c('perrier2018')}{c('haugen2016')}. (Composite case.)",
]),
]
build('papillary_thyroid_cancer.json', 'papillary-thyroid-carcinoma', 'Papillary thyroid cancer', 'C73', 'Papillary thyroid carcinoma, the most common thyroid cancer; usually indolent, driven by BRAF, RET or RAS alterations, staged by AJCC 8th edition with an age cutoff of 55, and increasingly managed with less surgery and less radioiodine.', refs, keys, S, subsite=8)
