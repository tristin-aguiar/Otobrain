import sys, os; sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from rhlib import *
refs = [
 P('krouse2000', '10852514', 'Staging system derived from literature review', '5'),
 P('krouse2001', '11283822', 'Systematic review of endoscopic treatment', '3'),
 P('mchugh2026', '43025857', 'Systematic review and meta-analysis, 68 studies (7,412 patients)', '2'),
 P('re2017', '28432463', 'Systematic review and meta-analysis, 29 studies (3,177 patients)', '3'),
 P('trent2022', '34637363', 'Systematic review, 14 studies (585 patients)', '3'),
 P('udager2015', '25931286', 'Molecular cohort study (next-generation sequencing)', '3'),
 P('udager2018', '29145573', 'Molecular cohort study (HPV and EGFR)', '3'),
 P('udager2016', '27234382', 'Molecular cohort study (oncocytic papilloma)', '3'),
 P('yan2019', '30515841', 'Retrospective imaging cohort', '4'),
 P('lee2021', '33507208', 'Systematic review and meta-analysis, 18 studies', '3'),
 P('birkenbeuel2022', '35141984', 'Systematic review, 28 studies (663 patients)', '3'),
 P('anari2010', '20388243', 'Narrative review', '5'),
 P('tong2021', '33337611', 'Narrative review', '5'),
]
keys = {'krouse2000', 'mchugh2026', 're2017', 'trent2022', 'udager2015', 'udager2018', 'yan2019', 'lee2021', 'birkenbeuel2022', 'krouse2001'}
S = [
('Epidemiology', [
 lambda c: f"**Most common benign sinonasal neoplasm** with a known risk of recurrence {c('trent2022')}.",
 "**Patients (standard teaching):** men about 3 to 1, peak age 50 to 60, almost always unilateral, arising from the lateral nasal wall or maxillary sinus.",
 lambda c: f"**Recurrence:** pooled 17.5% across 68 studies {c('mchugh2026')}.",
 lambda c: f"**Malignancy:** pooled 5.6% (synchronous 4.3%, metachronous 1.3%) {c('mchugh2026')}; an older meta-analysis of all Schneiderian papillomas found 9% {c('re2017')}.",
]),
('Pathophysiology', [
 "**Tissue (standard teaching):** one of three Schneiderian papillomas (inverted, exophytic, oncocytic); thickened epithelium grows inward (endophytic) into stroma with an intact basement membrane, often with transmigrating neutrophils.",
 lambda c: f"**Molecular:** activating EGFR mutations in 88% of inverted papillomas and 77% of associated squamous cell carcinomas, identical in matched pairs; not found in exophytic or oncocytic papillomas {c('udager2015')}.",
 lambda c: f"**HPV versus EGFR:** EGFR mutation and HPV infection are mutually exclusive, alternative drivers; progression to carcinoma is linked to HPV and absent EGFR mutation {c('udager2018')}. HPV detection rates vary from 0% to 100% by method {c('tong2021')}.",
 lambda c: f"**Oncocytic papilloma** carries KRAS mutations instead {c('udager2016')}.",
]),
('Presenting findings', [
 "**Symptoms (standard teaching):** unilateral nasal obstruction, rhinorrhea, epistaxis, hyposmia; often found incidentally.",
 "**Exam (standard teaching):** unilateral, firm, papillary, more vascular-looking mass than a polyp, often from the middle meatus.",
 lambda c: f"**Signs that suggest carcinoma:** loss of the convoluted cerebriform pattern on MRI, low ADC on diffusion imaging, orbital wall attachment and bone erosion on CT {c('yan2019')}.",
 "**Red flags (standard teaching):** pain, cranial neuropathy, proptosis, cheek swelling or numbness, rapid growth.",
]),
('Differential diagnosis', [
 "**Inflammatory polyp, antrochoanal polyp, other Schneiderian papillomas, squamous cell carcinoma, juvenile angiofibroma (adolescent boy), olfactory neuroblastoma, melanoma** (standard teaching).",
 lambda c: f"**Carcinoma arising in papilloma versus de novo carcinoma:** de novo disease carries nearly twice the risk of death (HR 1.87) {c('lee2021')}.",
]),
('Complete workup', [
 "**Endoscopy and office biopsy (standard practice):** biopsy any unilateral mass after imaging if a vascular or skull base lesion is possible.",
 "**CT (standard teaching):** focal hyperostosis or a bony 'cone' often marks the attachment site.",
 lambda c: f"**MRI:** convoluted cerebriform pattern supports benign papilloma; its loss and low ADC raise concern for carcinoma {c('yan2019')}.",
 lambda c: f"**Krouse staging (stage I to IV, often written T1 to T4):** I nasal cavity only; II ethmoid and medial or superior maxillary sinus; III lateral or inferior maxillary sinus, frontal or sphenoid sinus; IV spread outside the nose and sinuses or any malignancy {c('krouse2000')}.",
 lambda c: f"**No reliable marker** yet predicts recurrence or malignant change {c('anari2010')}.",
]),
('Clinical decision-making pathway', [
 lambda c: f"**Step 1.** Unilateral mass: image (CT plus MRI), then biopsy {c('yan2019')}. Evidence: level 4.",
 lambda c: f"**Step 2.** Plan complete resection around the attachment site; endoscopic surgery when the whole attachment can be reached {c('krouse2001')}{c('trent2022')}. Evidence: level 3.",
 lambda c: f"**Step 3.** Add frozen sections at the margins {c('trent2022')}. Evidence: level 3.",
 lambda c: f"**Step 4.** Carcinoma found: manage as sinonasal squamous cell carcinoma with tumor board review {c('birkenbeuel2022')}. Evidence: level 3.",
 lambda c: f"**Step 5.** Long-term endoscopic surveillance, with MRI for poorly seen sites {c('mchugh2026')}. Evidence: level 2.",
]),
('Treatment', [
 lambda c: f"**Attachment-site management:** debulk, strip mucosa over the attachment and drill the underlying bone; pooled recurrence 5.8% in studies reporting attachment site {c('trent2022')}.",
 lambda c: f"**Site matters:** the maxillary sinus is the most common attachment (50.9%); the sphenoid has the highest recurrence (10.4%) {c('trent2022')}.",
 lambda c: f"**Frozen sections:** clear margins lowered recurrence to 3.4% from 7.3% {c('trent2022')}.",
 lambda c: f"**Endoscopic versus open:** endoscopic results match external approaches with less morbidity; Caldwell-Luc and limited intranasal excision have unacceptable recurrence {c('krouse2001')}.",
 "**Adjuncts (standard teaching):** endoscopic medial maxillectomy or prelacrimal approach for anterior or lateral maxillary attachment; Draf III or osteoplastic flap for lateral frontal disease.",
 lambda c: f"**Carcinoma ex papilloma:** 74% present at T3 or T4; 5-year survival 62%; 24% recur at a mean of 24 months {c('birkenbeuel2022')}.",
]),
('Consultations and multidisciplinary care', [
 lambda c: f"**Head and neck tumor board, radiation and medical oncology:** any carcinoma {c('birkenbeuel2022')}.",
 "**Neuroradiology:** MRI review for malignant features and recurrence (standard practice).",
 "**Ophthalmology or neurosurgery:** orbital or skull base extension (standard practice).",
]),
('Teaching pearls and practical tips', [
 "**Mnemonic I-PAP** (Otobrain mnemonic, not from the literature): Inward growth, Papilloma on one side, Attachment site drilled, Persistent surveillance.",
 lambda c: f"**Pearl:** the cure is at the attachment site, not the bulk of the tumor {c('trent2022')}.",
 lambda c: f"**Pearl:** about 1 in 6 recur and about 1 in 20 harbor cancer; counsel and follow for years {c('mchugh2026')}.",
 "**Pitfall:** calling a unilateral polyp benign without pathology (standard teaching).",
 lambda c: f"**Pitfall:** stopping surveillance after 2 years; recurrence after carcinoma averages 24 months and can be later {c('birkenbeuel2022')}.",
]),
('Current research and recent advances', [
 lambda c: f"**Targeted therapy:** irreversible EGFR inhibitors blocked growth of papilloma-associated carcinoma cells in the lab {c('udager2015')}.",
 lambda c: f"**Imaging biomarkers:** MRI pattern and ADC may predict transformation before surgery {c('yan2019')}.",
 lambda c: f"**Evidence gap:** staging systems and outcome reporting are not standardized, which limits comparison between studies {c('anari2010')}.",
]),
('Clinical examples', [
 lambda c: f"**Typical:** a 58-year-old man has 1 year of right nasal obstruction; endoscopy shows a papillary middle meatal mass and CT a hyperostotic spot on the medial maxillary wall. Biopsy shows inverted papilloma, Krouse T2. Endoscopic resection with drilling of the attachment and frozen margins {c('krouse2000')}{c('trent2022')}. (Composite case.)",
 lambda c: f"**Atypical:** a 66-year-old with a 'recurrent papilloma' now has cheek numbness; MRI shows loss of the cerebriform pattern and orbital floor erosion. Suspect carcinoma ex papilloma: biopsy and tumor board {c('yan2019')}{c('lee2021')}. (Composite case.)",
]),
]
build('ip.json', 'inverted-papilloma', 'Sinonasal inverted papilloma', 'D14.0', 'A benign but locally aggressive Schneiderian papilloma of the lateral nasal wall and sinuses that grows inward, recurs if the attachment site is not cleared, and transforms into squamous cell carcinoma in a minority.', refs, keys, S)
