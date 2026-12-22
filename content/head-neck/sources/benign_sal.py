import sys, os; sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from hnlib import *
refs = [
 P('rourk2025', '40323181', 'Population-based cohort, 251 patients', '3'),
 P('skalova2022', '35312980', 'WHO 5th edition classification summary', '5'),
 P('hellquist2019', '31209701', 'Systematic literature review', '4'),
 P('schmidt2011', '21685031', 'Diagnostic meta-analysis, 71 studies', '2'),
 P('wang2022', '35637572', 'Diagnostic meta-analysis, 35 studies (10,706 FNAs)', '2'),
 P('kassem2026', '41264980', 'Diagnostic meta-analysis, 15 studies (3,669 patients)', '2'),
 P('albergotti2012', '22753318', 'Meta-analysis, 9 studies (1,882 patients)', '3'),
 P('kostares2026', '43082324', 'Meta-analysis, 15 studies (2,392 patients)', '3'),
 P('salzano2025', '40843726', 'Meta-analysis, 21 studies (2,507 patients)', '3'),
 P('vasudevan2026', '43113383', 'Meta-analysis, 14 studies (11,787 patients)', '3'),
 P('knight2015', '25958295', 'Systematic review of 81 cases', '4'),
 P('bradley2018', '29278551', 'Narrative review', '5'),
 P('nishimura2024', '35393868', 'Retrospective cohort, 387 Warthin tumors', '4'),
 P('mashrah2018', '30339679', 'Meta-analysis, 10 studies (570 patients)', '3'),
]
keys = {'rourk2025', 'skalova2022', 'hellquist2019', 'wang2022', 'kassem2026', 'albergotti2012', 'kostares2026', 'vasudevan2026', 'bradley2018', 'nishimura2024'}
S = [
('Epidemiology', [
 lambda c: f"**Pleomorphic adenoma (PA):** age- and sex-adjusted incidence 4.79 per 100,000 person-years, rising from 2.50 (1976 to 1979) to 5.73 (2020 to 2022); median age 50, slight female excess (1.24:1) {c('rourk2025')}.",
 lambda c: f"**Incidental finding:** more PAs are now found on imaging done for other reasons {c('rourk2025')}.",
 lambda c: f"**Warthin tumor:** the second most common benign parotid tumor; in one series of 1,167 benign parotid tumors, 387 were Warthin and 668 were PA {c('nishimura2024')}.",
 lambda c: f"**Other types (WHO 2022):** basal cell adenoma, myoepithelioma, oncocytoma, canalicular adenoma, and the new entities sclerosing polycystic adenoma, keratocystoma, intercalated duct adenoma and striated duct adenoma {c('skalova2022')}.",
]),
('Pathophysiology', [
 "**Molecular:** PA typically carries PLAG1 or HMGA2 gene rearrangements (stated from WHO pathology teaching; not in the cited abstracts).",
 lambda c: f"**Tissue:** PA mixes epithelial, myoepithelial and chondromyxoid stroma behind an incomplete capsule; satellite nodules and capsule rupture explain recurrence {c('bradley2018')}.",
 lambda c: f"**Recurrence biology:** no biomarker separates PA from recurrent PA, so recurrence is thought to be largely surgical (spillage, enucleation) {c('bradley2018')}{c('hellquist2019')}.",
 lambda c: f"**Malignant potential by type:** PA carries a real risk of transformation; basal cell adenoma and Warthin tumor rarely transform; the others virtually never do {c('hellquist2019')}.",
 lambda c: f"**Metastasizing PA:** histologically benign PA can metastasize (bone 37%, lung 34%, neck nodes 20%), a mean 14.9 years after the primary, usually after local recurrences (72.8%) {c('knight2015')}.",
]),
('Presenting findings', [
 lambda c: f"**Typical:** a slow-growing, painless, mobile parotid mass, often in the tail; Warthin tumors may be bilateral or multiple in older smokers {c('nishimura2024')}.",
 lambda c: f"**Red flags for malignancy:** rapid growth, pain, facial nerve weakness, skin fixation or neck nodes; a long-standing PA that suddenly grows suggests carcinoma ex PA {c('vasudevan2026')}{c('bradley2018')}.",
 lambda c: f"**Recurrent PA:** often multinodular and scattered in the surgical bed {c('bradley2018')}.",
]),
('Differential diagnosis', [
 lambda c: f"**Malignant salivary tumors:** mucoepidermoid, adenoid cystic, acinic cell and secretory carcinoma; cytology and core biopsy help separate them {c('wang2022')}{c('kassem2026')}.",
 lambda c: f"**Carcinoma ex PA:** present at first surgery in 4.1% of PAs {c('vasudevan2026')}.",
 "**Others (not from the cited sources):** intraparotid lymph node or metastatic skin cancer, lymphoma, first branchial cleft cyst, lymphoepithelial cyst (HIV), lipoma, hemangioma in infants, and masseter hypertrophy.",
]),
('Complete workup', [
 "**Ultrasound** is the first test for a parotid lump and guides needle sampling; MRI defines deep lobe extension and surgical planning (standard practice; not from the cited abstracts).",
 lambda c: f"**FNA:** accuracy is higher for neoplasia (summary AUC 0.99) than for malignancy (0.96), with wide variation between centers {c('schmidt2011')}.",
 lambda c: f"**Milan System risk of malignancy:** nondiagnostic 11.4%, nonneoplastic 10.9%, atypia 30.5%, benign neoplasm 2.8%, neoplasm of uncertain malignant potential (SUMP) 37.7%, suspicious 83.8%, malignant 97.7% {c('wang2022')}.",
 lambda c: f"**Core needle biopsy:** sensitivity about 99% vs 68% for FNA with similar specificity, fewer nondiagnostic and repeat procedures, rare hematoma {c('kassem2026')}.",
 lambda c: f"**Warthin tumor:** FNA plus technetium-99m pertechnetate scintigraphy (positive in 75.4%) and clinical findings identify most cases {c('nishimura2024')}.",
]),
('Clinical decision-making pathway', [
 lambda c: f"**Step 1.** Parotid mass: ultrasound with FNA or core biopsy {c('wang2022')}{c('kassem2026')}. Evidence: level 2.",
 lambda c: f"**Step 2.** Milan benign neoplasm (PA): excise, because of recurrence and transformation risk {c('hellquist2019')}{c('vasudevan2026')}. Evidence: level 3 to 4.",
 lambda c: f"**Step 3.** Small, mobile, superficial PA: extracapsular dissection or partial superficial parotidectomy {c('salzano2025')}{c('kostares2026')}. Evidence: level 3.",
 lambda c: f"**Step 4.** Confident Warthin diagnosis in an older or high-risk patient: observation is reasonable {c('nishimura2024')}. Evidence: level 4.",
 lambda c: f"**Step 5.** SUMP, atypia or red flags: treat as possible malignancy (see malignant salivary neoplasms) {c('wang2022')}. Evidence: level 2.",
]),
('Treatment', [
 lambda c: f"**Extracapsular dissection vs superficial parotidectomy:** no difference in recurrence (OR 0.56); transient facial weakness 8.0% vs 20.4%; Frey syndrome 4.5% vs 26.1%; no difference in permanent palsy {c('albergotti2012')}.",
 lambda c: f"**Updated meta-analysis:** recurrence 40 of 1,363 after extracapsular dissection vs 43 of 1,029 after superficial or partial superficial parotidectomy (OR 0.80, not significant); equivalence is not proven {c('kostares2026')}.",
 lambda c: f"**Selection:** extracapsular dissection fits PAs up to 3 cm, mobile and in the superficial lobe {c('salzano2025')}.",
 lambda c: f"**Nerve dissection:** antegrade and retrograde facial nerve dissection give similar facial nerve outcomes; retrograde is about 19 minutes shorter {c('mashrah2018')}.",
 lambda c: f"**Recurrent PA:** revision surgery is often not curative; postoperative radiotherapy controls high-risk and recurrent disease {c('bradley2018')}.",
 "**Facial nerve monitoring** is widely used in parotid surgery (practice standard; not from the cited abstracts).",
]),
('Consultations and multidisciplinary care', [
 lambda c: f"**Cytopathology:** report with the Milan System {c('wang2022')}.",
 lambda c: f"**Radiation oncology:** multinodular recurrent PA {c('bradley2018')}.",
 lambda c: f"**Head and neck radiology:** ultrasound-guided core biopsy {c('kassem2026')}.",
]),
('Teaching pearls and practical tips', [
 "**Mnemonic SPARE** (Otobrain mnemonic, not from the literature): Superficial, small and mobile PA suits extracapsular dissection; Pleomorphic adenomas get removed; Avoid capsule rupture; Recurrence raises cancer risk; Elderly smoker with Warthin can be watched.",
 lambda c: f"**Pearl:** about 1 in 11 recurrent PAs harbors carcinoma; recurrence raises the odds of malignancy about 6-fold {c('vasudevan2026')}.",
 lambda c: f"**Pearl:** a Milan benign neoplasm still carries a 2.8% risk of malignancy {c('wang2022')}.",
 lambda c: f"**Pitfall:** enucleating a PA or rupturing the capsule; recurrence is mainly surgical {c('bradley2018')}.",
 lambda c: f"**Pitfall:** assuming a recurrent PA is benign; metastasizing PA follows repeated recurrences {c('knight2015')}.",
]),
('Current research and recent advances', [
 lambda c: f"**Core biopsy over FNA:** 2026 meta-analysis favors ultrasound-guided core biopsy when histology matters {c('kassem2026')}.",
 lambda c: f"**Less surgery:** partial and superficial parotidectomies rose while total parotidectomy fell from 1976 to 2022 {c('rourk2025')}.",
 lambda c: f"**Evidence gap:** comparisons of extracapsular dissection and parotidectomy are observational, with selection bias and variable follow-up {c('kostares2026')}.",
]),
('Clinical examples', [
 lambda c: f"**Typical:** a 45-year-old woman has a 2 cm painless mobile mass in the right parotid tail. Ultrasound-guided core biopsy shows PA. Partial superficial parotidectomy with nerve monitoring {c('kassem2026')}{c('salzano2025')}. (Composite case.)",
 lambda c: f"**Atypical:** a 68-year-old man, 30 years after parotid surgery, has multiple firm nodules in the scar and new facial twitching. Biopsy shows carcinoma ex PA arising in recurrent PA {c('vasudevan2026')}{c('bradley2018')}. (Composite case.)",
]),
]
build('benign_salivary.json', 'benign-salivary-gland-neoplasms', 'Benign neoplasms of the salivary glands', 'D11.0', 'Benign epithelial tumors of the major and minor salivary glands, led by pleomorphic adenoma and Warthin tumor, managed by accurate needle diagnosis and complete excision or, for selected Warthin tumors, observation.', refs, keys, S, subsite=7)
