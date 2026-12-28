import sys, os; sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from hnlib import *
refs = [
 P('guth2009', '19601965', 'Cross-sectional ultrasound screening, 635 adults', '3'),
 P('durante2015', '25734734', 'Prospective multicenter cohort, 992 patients', '2'),
 P('haugen2016', '26462967', 'ATA clinical practice guideline', 'Guideline'),
 P('tessler2017', '28372962', 'ACR TI-RADS white paper (consensus)', '5'),
 P('li2021', '32603229', 'Systematic review and meta-analysis, 21,882 nodules', '2'),
 P('castellana2020', '31690937', 'Systematic review and meta-analysis, 18,750 nodules', '2'),
 P('ali2023', '37427847', 'Bethesda System 3rd edition (consensus)', '5'),
 P('alexander2012', '22731672', 'Prospective multicenter validation, 265 indeterminate nodules', '2'),
 P('patel2018', '29799911', 'Blinded validation study, 191 samples', '2'),
 P('steward2019', '30419129', 'Prospective blinded multicenter diagnostic study, 286 nodules', '2'),
 P('juhlin2023', '36445235', 'Review of WHO 2022 nomenclature and grading', '5'),
 P('cho2020', '32615718', 'Systematic review and meta-analysis, follow-up over 3 years', '2'),
 P('guo2021', '33556187', 'Systematic review and meta-analysis, 5 studies', '2'),
]
keys = {'guth2009', 'durante2015', 'haugen2016', 'tessler2017', 'li2021', 'ali2023', 'alexander2012', 'patel2018', 'steward2019', 'cho2020'}
S = [
('Epidemiology', [
 lambda c: f"**Very common:** high-frequency ultrasound found nodules in 68% of adults at a health check, rising with age; 53% were under 5 mm {c('guth2009')}.",
 "**Cancer risk (standard teaching):** about 5% to 15% of nodules that undergo evaluation are malignant; risk is higher with childhood radiation, family history, and in men and the young.",
 lambda c: f"**Natural history:** over 5 years, only 15.4% of patients with benign nodules had growth, 18.5% had nodules shrink, and cancer was found in 0.3% {c('durante2015')}.",
]),
('Pathophysiology', [
 lambda c: f"**Thyroid follicular nodular disease:** WHO 2022 term for the clonal and non-clonal nodules of multinodular goiter {c('juhlin2023')}.",
 "**Types (standard teaching):** hyperplastic (colloid) nodules, follicular adenoma, cysts and degenerating nodules, thyroiditis-related nodules, and autonomous (hot) nodules from TSH receptor or GNAS mutations.",
 "**Drivers (standard teaching):** iodine deficiency, TSH stimulation, age, female sex, radiation.",
]),
('Presenting findings', [
 "**Usually incidental** on imaging or exam; euthyroid (standard teaching).",
 "**Compressive symptoms:** dysphagia, pressure, cough, or positional dyspnea with large or substernal goiter (standard teaching).",
 "**Hyperthyroid symptoms** with an autonomous nodule; sudden painful enlargement with hemorrhage into a cyst (standard teaching).",
 "**Red flags for cancer (standard teaching):** rapid growth, hoarseness, fixation, firm nodes, childhood radiation, family history of thyroid cancer or MEN2.",
]),
('Differential diagnosis', [
 "**Thyroid cancer** (papillary, follicular, medullary, anaplastic), **lymphoma, parathyroid adenoma, thyroglossal duct cyst, metastasis** (standard teaching).",
 "**Thyroiditis:** Hashimoto pseudonodules, subacute thyroiditis (painful, high ESR) (standard teaching).",
]),
('Complete workup', [
 lambda c: f"**First tests:** TSH and dedicated thyroid and neck ultrasound; if TSH is low, do a radionuclide scan, and do not biopsy a hot nodule {c('haugen2016')}.",
 lambda c: f"**Ultrasound risk systems:** ACR TI-RADS scores composition, echogenicity, shape, margin and echogenic foci and sets size thresholds for FNA or follow-up {c('tessler2017')}; pooled sensitivity 0.89, specificity 0.70 {c('li2021')}; it selected nodules for FNA best among 5 systems {c('castellana2020')}.",
 lambda c: f"**TI-RADS thresholds (from the white paper, check against the source):** TR3 FNA at 2.5 cm or more (follow at 1.5 cm); TR4 FNA at 1.5 cm (follow at 1.0 cm); TR5 FNA at 1.0 cm (follow at 0.5 cm); TR1 and TR2 no FNA {c('tessler2017')}.",
 lambda c: f"**ATA patterns (check against the source):** FNA at 1 cm or more for high or intermediate suspicion, 1.5 cm for low suspicion, 2 cm (or observe) for very low suspicion; no FNA for pure cysts {c('haugen2016')}.",
 lambda c: f"**Bethesda 2023 categories:** I nondiagnostic, II benign, III atypia of undetermined significance, IV follicular neoplasm, V suspicious for malignancy, VI malignant {c('ali2023')}.",
 lambda c: f"**Bethesda average risk of malignancy (from the Bethesda manual, check against the source):** I 13%, II 4%, III 22%, IV 30%, V 74%, VI 97% {c('ali2023')}.",
 "**Calcitonin** when MTC is suspected; **CT of neck and chest** for substernal goiter or compressive symptoms (standard practice).",
]),
('Clinical decision-making pathway', [
 lambda c: f"**Step 1.** Low TSH: scan; hot nodule is treated for hyperthyroidism, not biopsied {c('haugen2016')}. Evidence: guideline.",
 lambda c: f"**Step 2.** FNA by ultrasound pattern and size {c('tessler2017')}{c('haugen2016')}. Evidence: level 2.",
 lambda c: f"**Step 3.** Bethesda I: repeat FNA under ultrasound; Bethesda II: follow by ultrasound pattern, not routine repeat FNA {c('haugen2016')}. Evidence: guideline.",
 lambda c: f"**Step 4.** Bethesda III or IV: molecular testing, repeat FNA, or diagnostic lobectomy {c('steward2019')}{c('patel2018')}. Evidence: level 2.",
 lambda c: f"**Step 5.** Benign but symptomatic or growing: surgery or thermal ablation {c('cho2020')}. Evidence: level 2.",
]),
('Treatment', [
 lambda c: f"**Surveillance:** most benign nodules do not grow over 5 years; growth was linked to multiple nodules, volume over 0.2 mL and male sex {c('durante2015')}.",
 lambda c: f"**Molecular testing:** Afirma gene expression classifier sensitivity 92%, specificity 52% {c('alexander2012')}; the genomic sequencing classifier raised specificity to 68% (NPV 96%) {c('patel2018')}; ThyroSeq v3 sensitivity 94%, specificity 82%, NPV 97% {c('steward2019')}.",
 lambda c: f"**Thermal ablation:** durable volume reduction over 3 years, complication rate 3.8%, radiofrequency better than laser {c('cho2020')}; radiofrequency 12-month volume reduction 86.2% vs 80.0% with microwave {c('guo2021')}.",
 "**Surgery (standard practice):** lobectomy for a symptomatic unilateral nodule; total thyroidectomy for large bilateral or substernal goiter.",
 "**Radioiodine (standard practice):** for toxic nodules or toxic multinodular goiter in selected patients.",
 lambda c: f"**Levothyroxine suppression** is not recommended for benign nodules in iodine-sufficient areas {c('haugen2016')}.",
]),
('Consultations and multidisciplinary care', [
 lambda c: f"**Endocrinology** (function, surveillance), **radiology** (ultrasound and FNA), **cytopathology** and **surgery** {c('haugen2016')}.",
 "**Interventional ablation** teams where available (standard practice).",
]),
('Teaching pearls and practical tips', [
 "**Mnemonic NODULE** (Otobrain mnemonic, not from the literature): Need a TSH first, Only ultrasound decides FNA, Don't biopsy a hot nodule, Use Bethesda for cytology, Leave most benign nodules alone, Escalate to molecular tests for III and IV.",
 lambda c: f"**Pearl:** a benign FNA plus low-risk ultrasound rarely hides cancer; 5-year cancer rate 0.3% {c('durante2015')}.",
 lambda c: f"**Pearl:** molecular classifiers have high NPV, so a negative result can spare surgery {c('steward2019')}.",
 "**Pitfall:** biopsying every nodule under 1 cm.",
 "**Pitfall:** missing a hot nodule because TSH was not checked first.",
]),
('Current research and recent advances', [
 lambda c: f"**Thermal ablation** as first-line for symptomatic benign nodules {c('cho2020')}.",
 lambda c: f"**Next-generation classifiers** with higher specificity {c('patel2018')}{c('steward2019')}.",
 lambda c: f"**Evidence gap:** TI-RADS thresholds rest on consensus {c('tessler2017')}, and molecular test PPV depends on local cancer prevalence {c('steward2019')}.",
]),
('Clinical examples', [
 lambda c: f"**Typical:** a 44-year-old woman has an incidental 1.8 cm spongiform nodule (TR2) on carotid ultrasound; TSH normal. No FNA; no routine follow-up needed {c('tessler2017')}. (Composite case.)",
 lambda c: f"**Atypical:** a 39-year-old man has a 2.2 cm solid hypoechoic nodule (TR4), Bethesda III. ThyroSeq is negative (NPV 97%): ultrasound follow-up, no surgery {c('steward2019')}. (Composite case.)",
]),
]
build('benign_thyroid_nodules.json', 'benign-thyroid-nodules', 'Benign thyroid nodules', 'E04.1', 'Thyroid nodules that are benign by cytology, ultrasound pattern or histology; very common, rarely grow or turn out malignant, and are evaluated with TSH, ultrasound risk systems, Bethesda cytology and molecular tests.', refs, keys, S, subsite=8, yld='high')
