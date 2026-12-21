import sys, os; sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from hnlib import *
refs = [
 P('chaturvedi2011', '21969503', 'Population-based registry study, 271 tumors', '3'),
 P('ellington2020', '32298244', 'US Cancer Statistics registry analysis, 2007 to 2016', '3'),
 P('johnson2020', '33243986', 'Narrative review (Nat Rev Dis Primers)', '5'),
 P('ang2010', '20530316', 'Secondary analysis of RCT (RTOG 0129), 323 patients', '2'),
 P('osullivan2016', '26936027', 'Multicenter cohort, 1,907 patients (ICON-S)', '3'),
 P('lydiatt2017', '28128848', 'AJCC 8th edition staging summary', '5'),
 P('gillison2019', '30449625', 'Noninferiority RCT (RTOG 1016), 849 patients', '2'),
 P('mehanna2019', '30449623', 'Phase 3 RCT (De-ESCALaTE), 334 patients', '2'),
 P('ferris2022', '34699271', 'Phase 2 RCT (E3311), 495 patients', '2'),
 P('burtness2025', '40493877', 'Phase 2 RCT long-term follow-up (E3311)', '2'),
 P('nichols2024', '39303189', 'Phase 2 RCT (ORATOR), 68 patients', '2'),
 P('chera2020', '32017652', 'Prospective biomarker trial, 115 patients', '2'),
 P('burtness2019', '31679945', 'Phase 3 RCT (KEYNOTE-048), 882 patients', '2'),
 R('mehanna2016'),
 R('tcga2015'),
]
keys = {'chaturvedi2011', 'ang2010', 'osullivan2016', 'lydiatt2017', 'gillison2019', 'mehanna2019', 'ferris2022', 'nichols2024', 'chera2020', 'burtness2019'}
S = [
('Epidemiology', [
 lambda c: f"**HPV epidemic:** HPV prevalence in US oropharyngeal cancers rose from 16.3% (1984 to 1989) to 71.7% (2000 to 2004); HPV-positive incidence rose 225% (0.8 to 2.6 per 100,000) while HPV-negative incidence fell 50% {c('chaturvedi2011')}.",
 lambda c: f"**Still rising:** tonsil, base of tongue and oropharynx incidence kept increasing from 2007 to 2016 {c('ellington2020')}.",
 lambda c: f"**Two diseases:** HPV-positive (mainly HPV-16) and HPV-negative tobacco and alcohol-related cancer {c('johnson2020')}.",
]),
('Pathophysiology', [
 lambda c: f"**Molecular:** HPV E6 and E7 inactivate p53 and Rb, so HPV-positive tumors keep wild-type TP53 and overexpress p16; HPV-negative tumors carry TP53 and CDKN2A loss. HPV-positive tumors often have PIK3CA changes and TRAF3 loss {c('tcga2015')}.",
 "**Tissue:** HPV-positive cancer starts in the reticulated crypt epithelium of the palatine and lingual tonsils, so small primaries often hide in crypts while nodes are large and cystic (standard teaching, not from the cited abstracts).",
 lambda c: f"**Prognosis:** HPV status independently cut the risk of death by 58% (HR 0.42); 3-year survival 82.4% vs 57.1%; risk rose with each pack-year {c('ang2010')}.",
]),
('Presenting findings', [
 "**HPV-positive (standard teaching):** painless cystic neck mass in a younger, often nonsmoking adult; small tonsil or base of tongue primary.",
 "**HPV-negative (standard teaching):** sore throat, odynophagia, dysphagia, referred otalgia, trismus (pterygoid invasion), weight loss in an older smoker.",
 "**Red flags:** an adult with a neck mass over 2 weeks, especially a cystic one, needs evaluation for cancer; never assume a branchial cleft cyst in an adult.",
]),
('Differential diagnosis', [
 "**Neck mass (standard teaching):** branchial cleft cyst (diagnosis of exclusion in adults), lymphoma, metastatic skin or thyroid cancer, reactive node.",
 "**Tonsil asymmetry:** lymphoma, tonsillar hypertrophy, peritonsillar abscess, minor salivary gland tumor.",
 lambda c: f"**HPV-negative vs HPV-positive:** staging, prognosis and trials differ, so p16 status must be known {c('osullivan2016')}{c('lydiatt2017')}.",
]),
('Complete workup', [
 "**Exam:** flexible laryngoscopy and palpation of tonsils and base of tongue; FNA of the neck node with p16 or HPV testing (standard practice, not from the cited abstracts).",
 "**Imaging:** contrast CT or MRI of the neck, PET/CT for stage III to IV, for unknown primary, or after treatment (standard practice).",
 lambda c: f"**HPV testing:** p16 immunostaining or in situ hybridization {c('osullivan2016')}.",
 lambda c: f"**p16-negative T (AJCC 8th):** T1 2 cm or less; T2 over 2 to 4 cm; T3 over 4 cm or extension to the lingual surface of the epiglottis; T4a larynx, extrinsic tongue muscle, medial pterygoid, hard palate or mandible; T4b lateral pterygoid, pterygoid plates, lateral nasopharynx, skull base or encased carotid. N and stage groups as for oral cavity {c('lydiatt2017')}.",
 lambda c: f"**p16-positive T (AJCC 8th):** T0 no primary found; T1 to T3 as above; T4 is not split into a and b {c('osullivan2016')}{c('lydiatt2017')}.",
 lambda c: f"**p16-positive clinical N:** N1 ipsilateral nodes 6 cm or less; N2 bilateral or contralateral 6 cm or less; N3 over 6 cm. Clinical stage: I T0-2 N0-1; II T0-2 N2 or T3 N0-2; III T4 or N3; IV M1 {c('osullivan2016')}.",
 lambda c: f"**p16-positive pathologic N:** pN1 4 or fewer nodes, pN2 5 or more. Pathologic stage: I T0-2 N0-1; II T0-2 N2 or T3-4 N0-1; III T3-4 N2; IV M1 {c('lydiatt2017')}.",
]),
('Clinical decision-making pathway', [
 lambda c: f"**Step 1.** Confirm cancer and p16 status, then stage with the right system {c('lydiatt2017')}{c('osullivan2016')}. Evidence: consensus.",
 lambda c: f"**Step 2.** Early disease (T1 to T2, N0 to N1): single modality where possible, either transoral surgery with neck dissection or radiotherapy; survival is equal and side effect profiles differ {c('nichols2024')}. Evidence: level 2.",
 lambda c: f"**Step 3.** Locally advanced: radiotherapy with high-dose cisplatin is standard; cetuximab is inferior even in HPV-positive low-risk disease {c('gillison2019')}{c('mehanna2019')}. Evidence: level 2.",
 lambda c: f"**Step 4.** After chemoradiation, PET/CT at 12 weeks guides neck dissection instead of planned dissection {c('mehanna2016')}. Evidence: level 2.",
 lambda c: f"**Step 5.** Recurrent or metastatic: pembrolizumab with platinum and 5-FU, or pembrolizumab alone if PD-L1 CPS is 1 or more {c('burtness2019')}. Evidence: level 2.",
]),
('Treatment', [
 lambda c: f"**RTOG 1016:** cetuximab vs cisplatin with radiotherapy (70 Gy in 35 fractions): 5-year survival 77.9% vs 84.6%, locoregional failure 17.3% vs 9.9%, with similar toxicity {c('gillison2019')}.",
 lambda c: f"**De-ESCALaTE (low risk, under 10 pack-years):** cisplatin 100 mg/m² on days 1, 22 and 43 vs cetuximab: 2-year survival 97.5% vs 89.4%, no toxicity benefit {c('mehanna2019')}.",
 lambda c: f"**Transoral surgery and reduced radiation (E3311):** intermediate-risk patients did as well with 50 Gy as 60 Gy (2-year PFS 94.9% vs 96.0%) {c('ferris2022')}; at 54 months PFS was 90.6% and survival 95.3%, and N1 patients observed without radiation had late recurrences {c('burtness2025')}.",
 lambda c: f"**ORATOR:** radiotherapy vs TORS plus neck dissection: swallowing scores converged by 5 years, no survival difference; more dry mouth with radiation, more pain with surgery {c('nichols2024')}.",
 lambda c: f"**Recurrent or metastatic (KEYNOTE-048):** pembrolizumab with chemotherapy improved survival over cetuximab with chemotherapy (median 13.0 vs 10.7 months); pembrolizumab alone in CPS 20 or more, 14.9 vs 10.7 months {c('burtness2019')}.",
 "**Doses (trial practice):** pembrolizumab 200 mg every 3 weeks.",
]),
('Consultations and multidisciplinary care', [
 lambda c: f"**Tumor board:** head and neck surgery (TORS), radiation and medical oncology {c('nichols2024')}.",
 "**Speech-language pathology** before and after treatment for swallowing; **dental** review before radiotherapy; **nutrition** (standard practice).",
 lambda c: f"**Smoking cessation:** each pack-year adds risk of death {c('ang2010')}.",
]),
('Teaching pearls and practical tips', [
 "**Mnemonic p16 FIRST** (Otobrain mnemonic, not from the literature): FNA the node, Identify p16, Right staging system, Single modality when early, Treat advanced disease with cisplatin, not cetuximab.",
 lambda c: f"**Pearl:** HPV-positive N1 covers any number of ipsilateral nodes up to 6 cm {c('osullivan2016')}.",
 lambda c: f"**Pearl:** two consecutive positive ctHPV DNA tests predicted recurrence (PPV 94%), and persistently undetectable ctHPV DNA had 100% NPV {c('chera2020')}.",
 lambda c: f"**Pitfall:** de-escalating with cetuximab outside a trial {c('gillison2019')}{c('mehanna2019')}.",
 "**Pitfall:** excising a cystic adult neck mass as a branchial cleft cyst without first looking for a primary.",
]),
('Current research and recent advances', [
 lambda c: f"**ctHPV DNA surveillance** detected recurrence a median 3.9 months before biopsy {c('chera2020')}.",
 lambda c: f"**De-intensification** by risk after transoral surgery (E3311) {c('burtness2025')}.",
 lambda c: f"**Evidence gap:** de-escalation trials so far have not replaced cisplatin chemoradiation as standard for advanced HPV-positive disease {c('gillison2019')}{c('ferris2022')}.",
]),
('Clinical examples', [
 lambda c: f"**Typical:** a 52-year-old nonsmoking man has a 3 cm cystic level IIA node. FNA: p16-positive SCC; PET/CT shows a 1.5 cm right tonsil primary (cT1N1, stage I). TORS with neck dissection or radiotherapy alone are both reasonable {c('osullivan2016')}{c('nichols2024')}. (Composite case.)",
 lambda c: f"**Atypical:** a 68-year-old with 50 pack-years has a p16-negative base of tongue tumor invading the extrinsic tongue muscle with bilateral nodes (T4aN2c, stage IVA). Cisplatin chemoradiation, PET/CT at 12 weeks {c('lydiatt2017')}{c('mehanna2016')}. (Composite case.)",
]),
]
build('oropharyngeal_cancer.json', 'oropharyngeal-cancer', 'Malignant tumors of the oropharynx', 'C10.9', 'Squamous cell carcinoma of the tonsils, base of tongue, soft palate and pharyngeal walls, split by HPV (p16) status into two diseases with separate AJCC 8th edition staging, prognosis and trials.', refs, keys, S, subsite=3)
