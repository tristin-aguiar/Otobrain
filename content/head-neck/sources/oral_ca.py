import sys, os; sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from hnlib import *
refs = [
 P('johnson2020', '33243986', 'Narrative review (Nat Rev Dis Primers)', '5'),
 P('ellington2020', '32298244', 'US Cancer Statistics registry analysis, 2007 to 2016', '3'),
 R('tcga2015'),
 P('iocca2020', '31803979', 'Meta-analysis, 92 studies', '3'),
 P('lydiatt2017', '28128848', 'AJCC 8th edition staging summary', '5'),
 P('dcruz2021', '33814237', 'Secondary analysis of RCT, 570 patients', '2'),
 P('dcruz2015', '26027881', 'RCT, 596 patients', '2'),
 P('worthington2023', '37650478', 'Cochrane systematic review, 15 RCTs', '1'),
 P('hasegawa2021', '33877855', 'Noninferiority RCT, 271 patients', '2'),
 P('gupta2022', '34861565', 'Meta-analysis of 3 RCTs (608 patients)', '1'),
 P('young2023', '36891759', 'Meta-analysis, 7 studies (2,215 patients)', '3'),
 P('bernier2005', '16161069', 'Pooled analysis of 2 RCTs (EORTC 22931, RTOG 9501)', '2'),
 R('uppaluri2025'),
]
keys = {'johnson2020', 'iocca2020', 'lydiatt2017', 'dcruz2021', 'dcruz2015', 'worthington2023', 'hasegawa2021', 'gupta2022', 'young2023', 'bernier2005'}
S = [
('Epidemiology', [
 lambda c: f"**US trends 2007 to 2016:** incidence rose for anterior tongue and gum cancers and fell for lip, floor of mouth and hard palate {c('ellington2020')}.",
 lambda c: f"**Risk factors:** tobacco and alcohol drive most oral cavity SCC, unlike HPV-driven oropharyngeal cancer {c('johnson2020')}; betel quid and areca nut add risk in South Asia (standard teaching, not from the cited abstracts).",
 lambda c: f"**Precursors:** most patients present without a known premalignant lesion, despite stepwise progression through dysplasia {c('johnson2020')}; leukoplakia transforms in 9.5%, erythroplakia in 33.1% and proliferative verrucous leukoplakia in 49.5% {c('iocca2020')}.",
]),
('Pathophysiology', [
 lambda c: f"**Molecular:** smoking-related HPV-negative HNSCC shows near-universal TP53 loss, CDKN2A inactivation, and frequent PIK3CA, NOTCH1 and FAT1 changes; 11q13 (CCND1) amplification is common {c('tcga2015')}.",
 lambda c: f"**Field cancerization:** dysplasia grade predicts risk; moderate or severe dysplasia has 2.4 times the odds of transformation of mild dysplasia {c('iocca2020')}.",
 lambda c: f"**Depth of invasion (DOI):** deeper tumors carry more occult nodes, lymphovascular and perineural invasion; DOI over 10 mm marks a biologically aggressive tumor {c('dcruz2021')}.",
 "**Spread:** oral tongue and floor of mouth drain to levels I to III; tongue tumors can skip to level IV (standard teaching, not from the cited abstracts).",
]),
('Presenting findings', [
 "**Typical (standard teaching):** nonhealing ulcer or mass over 3 weeks, often with pain, referred otalgia, bleeding, loose teeth or ill-fitting denture.",
 "**Red flags:** induration, fixation, tongue tethering or deviation, trismus (masticator space), lip or chin numbness (inferior alveolar nerve), neck mass.",
 lambda c: f"**Late presentation is the norm:** most patients are diagnosed at advanced stage {c('johnson2020')}.",
]),
('Differential diagnosis', [
 lambda c: f"**Potentially malignant disorders:** leukoplakia, erythroplakia, lichen planus (1.4%), submucous fibrosis (5.2%) {c('iocca2020')}.",
 "**Others (standard teaching):** traumatic ulcer (resolves within 2 weeks of removing the cause), aphthous ulcer, necrotizing sialometaplasia, TB, syphilis, minor salivary gland carcinoma, lymphoma, melanoma.",
]),
('Complete workup', [
 "**Biopsy** at the edge of the lesion; examine the whole upper aerodigestive tract for a second primary (standard teaching).",
 "**Imaging:** contrast CT or MRI of primary and neck (MRI better for tongue DOI and perineural spread, CT for bone); chest CT or PET/CT for advanced disease; orthopantomogram for mandible and dentition (standard practice, not from the cited abstracts).",
 lambda c: f"**Staging (AJCC 8th) T:** T1 2 cm or less and DOI 5 mm or less; T2 2 cm or less with DOI over 5 mm, or over 2 to 4 cm with DOI 10 mm or less; T3 over 4 cm or DOI over 10 mm {c('lydiatt2017')}.",
 lambda c: f"**T4:** T4a invades cortical bone of mandible or maxilla, maxillary sinus or facial skin (superficial erosion of a tooth socket alone is not T4); T4b masticator space, pterygoid plates, skull base or encased carotid. DOI replaced tumor thickness, and extrinsic tongue muscle invasion no longer defines T4 {c('lydiatt2017')}.",
 "**Note on the 2018 AJCC update (check against the manual):** later printings of the 8th edition move tumors over 4 cm with DOI over 10 mm into T4a and define T3 as over 2 to 4 cm with DOI over 10 mm, or over 4 cm with DOI 10 mm or less.",
 lambda c: f"**N (AJCC 8th, clinical):** N1 single ipsilateral 3 cm or less, ENE-negative; N2a over 3 to 6 cm; N2b multiple ipsilateral; N2c bilateral or contralateral (all 6 cm or less, ENE-negative); N3a over 6 cm; N3b clinical ENE. Pathologic N adds pN2a for a node 3 cm or less with ENE, and pN3b for larger or multiple nodes with ENE {c('lydiatt2017')}.",
 lambda c: f"**Stage groups:** I T1N0; II T2N0; III T3N0 or T1-3N1; IVA T4a or N2; IVB T4b or N3; IVC M1 {c('lydiatt2017')}.",
]),
('Clinical decision-making pathway', [
 lambda c: f"**Step 1.** Resectable oral cavity SCC: primary surgery is the standard, with adjuvant therapy by risk {c('johnson2020')}. Evidence: level 5 consensus.",
 lambda c: f"**Step 2.** cN0 T1 to T2: elective neck dissection beats watchful waiting {c('dcruz2015')}{c('worthington2023')}; sentinel node biopsy is an alternative where expertise exists {c('hasegawa2021')}{c('gupta2022')}. Evidence: level 1.",
 lambda c: f"**Step 3.** Clinically positive neck: therapeutic neck dissection {c('johnson2020')}. Evidence: level 5.",
 lambda c: f"**Step 4.** Positive margins or extranodal extension: postoperative chemoradiation with cisplatin {c('bernier2005')}. Evidence: level 2.",
 lambda c: f"**Step 5.** Other adverse features (pT3 to T4, multiple nodes, perineural or lymphovascular invasion, close margins): postoperative radiotherapy alone {c('bernier2005')}{c('johnson2020')}. Evidence: level 2 to 5.",
]),
('Treatment', [
 lambda c: f"**Elective vs therapeutic neck dissection (RCT):** 3-year overall survival 80.0% vs 67.5% (HR 0.64), disease-free 69.5% vs 45.9% {c('dcruz2015')}; Cochrane pooled HR 0.64 for overall survival, moderate certainty {c('worthington2023')}.",
 lambda c: f"**Sentinel node-navigated neck surgery:** 3-year survival 87.9% vs 86.6% with elective dissection, noninferior, with better neck function {c('hasegawa2021')}; pooled HR for death 1.18 (not significant), low certainty {c('gupta2022')}.",
 lambda c: f"**Margins:** margins under 5 mm double local recurrence (RR 2.09); 4.0 to 4.9 mm behaved like 5 mm or more {c('young2023')}.",
 lambda c: f"**DOI and the neck:** elective neck dissection removed the survival penalty of DOI up to 10 mm, while tumors over 10 mm did worse despite it {c('dcruz2021')}.",
 lambda c: f"**Adjuvant chemoradiation:** cisplatin on days 1, 22 and 43 with postoperative radiotherapy helped patients with positive margins or extracapsular spread; two or more nodes alone did not benefit {c('bernier2005')}.",
 "**Typical doses (trial practice, not from the cited abstracts):** postoperative radiotherapy 60 to 66 Gy in 2 Gy fractions; cisplatin 100 mg/m² every 3 weeks.",
 lambda c: f"**Perioperative pembrolizumab:** neoadjuvant and adjuvant pembrolizumab 200 mg every 3 weeks raised 36-month event-free survival to 59.8% from 45.9% (HR 0.66) in CPS 10 or more {c('uppaluri2025')}.",
 "**Reconstruction:** local flaps or free flaps (radial forearm for tongue, fibula for segmental mandibulectomy) (standard practice).",
]),
('Consultations and multidisciplinary care', [
 lambda c: f"**Tumor board:** head and neck surgery, reconstructive surgery, radiation and medical oncology, pathology, radiology {c('johnson2020')}.",
 "**Dental and oral surgery:** extractions before radiotherapy to lower osteoradionecrosis risk (standard practice).",
 "**Speech and swallowing therapy, nutrition (feeding tube planning), smoking and alcohol cessation, social work** (standard practice).",
]),
('Teaching pearls and practical tips', [
 "**Mnemonic DEPTH** (Otobrain mnemonic, not from the literature): DOI upstages, Elective neck for early tumors, Positive margin or ENE means cisplatin, Tongue skips to level IV, Hunt for a second primary.",
 lambda c: f"**Pearl:** 44% of early oral cancers changed T stage when restaged with DOI {c('dcruz2021')}.",
 lambda c: f"**Pearl:** aim for a 5 mm histologic margin; under 4 mm raises local recurrence {c('young2023')}.",
 "**Pitfall:** treating a nonhealing ulcer with repeated courses of antifungals or antibiotics instead of biopsy.",
 lambda c: f"**Pitfall:** watching the N0 neck in a T1 to T2 tumor without a sentinel node program {c('dcruz2015')}.",
]),
('Current research and recent advances', [
 lambda c: f"**Neoadjuvant immunotherapy** (KEYNOTE-689) is the first new perioperative standard in two decades for resectable disease {c('uppaluri2025')}.",
 lambda c: f"**Sentinel node biopsy** is moving toward a standard option for cT1 to T2 N0 disease {c('gupta2022')}.",
 lambda c: f"**Evidence gap:** no RCT compares surgical approaches for the primary tumor; margin cutoffs rest on observational data {c('worthington2023')}{c('young2023')}.",
]),
('Clinical examples', [
 lambda c: f"**Typical:** a 62-year-old smoker has a 2.5 cm indurated ulcer of the lateral tongue with 7 mm DOI on MRI (cT2N0). Partial glossectomy with 5 mm margins and ipsilateral levels I to III neck dissection; one node positive without ENE; postoperative radiotherapy {c('lydiatt2017')}{c('dcruz2015')}{c('young2023')}. (Composite case.)",
 lambda c: f"**Atypical:** a 34-year-old nonsmoking woman has a 1.5 cm tongue ulcer that did not heal after a dental adjustment. Biopsy: SCC, DOI 6 mm (pT2). Sentinel node biopsy is negative; she is followed closely {c('hasegawa2021')}{c('gupta2022')}. (Composite case.)",
]),
]
build('oral_cavity_cancer.json', 'oral-cavity-cancer', 'Malignant neoplasms of the oral cavity', 'C06.9', 'Squamous cell carcinoma and other cancers of the lip, oral tongue, floor of mouth, gingiva, buccal mucosa, retromolar trigone and hard palate, staged by size and depth of invasion (AJCC 8th edition) and treated primarily with surgery.', refs, keys, S, subsite=3)
