import sys, os; sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from rhlib import *
refs = [
 P('fokkens2020', '32077450', 'European position paper (EPOS 2020)', 'Guideline'),
 P('orlandi2021', '33236525', 'International consensus statement (ICAR-RS-2021), graded evidence', 'Guideline'),
 P('payne2025', '40741969', 'AAO-HNSF clinical practice guideline update (executive summary)', 'Guideline'),
 P('chen2020', '32847417', 'Systematic literature review (epidemiology and burden)', '3'),
 P('chong2016incs', '27115217', 'Cochrane systematic review and meta-analysis, 18 RCTs (2,738 patients)', '1'),
 P('bachert2019', '31543428', 'Two phase 3 RCTs (SINUS-24 and SINUS-52), 724 patients', '2'),
 P('gevaert2020', '32524991', 'Two phase 3 RCTs (POLYP 1 and POLYP 2), 265 patients', '2'),
 P('han2021', '33872587', 'Phase 3 RCT (SYNAPSE), 407 patients', '2'),
 P('fokkens2023', '35822924', 'Secondary analysis of a phase 3 RCT (SYNAPSE)', '2'),
 P('lipworth2025', '40106374', 'Phase 3 RCT (WAYPOINT), 408 patients', '2'),
 P('chong2021', '33710614', 'Cochrane systematic review and meta-analysis, 10 RCTs (1,262 patients)', '1'),
 P('decorso2025', '41033334', 'Head-to-head phase 4 RCT (EVEREST), 360 patients', '2'),
 P('ouranos2026', '42398863', 'Systematic review and network meta-analysis, 15 RCTs (3,642 patients)', '1'),
 P('larivee2020', '31951112', 'Systematic review, 24 studies', '3'),
]
keys = {'fokkens2020', 'orlandi2021', 'payne2025', 'chen2020', 'bachert2019', 'gevaert2020', 'han2021', 'lipworth2025', 'chong2021', 'decorso2025', 'larivee2020'}
S = [
('Epidemiology', [
 lambda c: f"**Prevalence:** 1% to 2.6% of the general population, more common in men {c('chen2020')}.",
 lambda c: f"**Comorbidity:** asthma, allergy and allergic rhinitis are the most common associated conditions; asthma, age, eosinophilia and gene polymorphisms are reported risk factors {c('chen2020')}.",
 lambda c: f"**Burden:** uncontrolled symptoms, frequent polyp recurrence after surgery and the long-term harms of oral steroids drive unmet need {c('chen2020')}.",
 "**AERD (standard teaching):** the triad of nasal polyps, asthma and respiratory reactions to aspirin and other COX-1 inhibitors; found in roughly 1 in 10 patients with polyps and more in those with asthma.",
]),
('Pathophysiology', [
 "**Molecular (standard teaching):** most Western CRSwNP is type 2: epithelial alarmins (TSLP, IL-33, IL-25) activate type 2 innate lymphoid cells and Th2 cells; IL-4 and IL-13 drive IgE, mucus and remodeling; IL-5 recruits and sustains eosinophils.",
 "**Tissue (standard teaching):** edematous stroma, eosinophils and local polyclonal IgE (often to Staphylococcus aureus enterotoxins); the polyps arise mostly from the ethmoid and middle meatus.",
 "**AERD (standard teaching):** COX-1 inhibition shifts arachidonic acid toward cysteinyl leukotrienes in a patient already overproducing them, causing reactions and aggressive polyp regrowth.",
 lambda c: f"**Treatment targets follow the biology:** each biologic blocks a different node (IL-4 receptor alpha, IgE, IL-5, TSLP) {c('chong2021')}{c('lipworth2025')}.",
]),
('Presenting findings', [
 "**Symptoms (standard teaching):** bilateral nasal obstruction and smell loss dominate; rhinorrhea and postnasal drip; facial pain is less prominent than in CRS without polyps.",
 lambda c: f"**Severe disease in trials:** mean nasal polyp score above 6 (of 8) and SNOT-22 around 60 {c('gevaert2020')}.",
 "**Exam (standard teaching):** pale, grape-like bilateral masses from the middle meatus that are insensate to touch; they should not bleed.",
 "**Red flags (standard teaching):** unilateral polyp, bleeding or friable mass, bone erosion, proptosis, a child with polyps (think cystic fibrosis).",
]),
('Differential diagnosis', [
 "**Unilateral 'polyp' (standard teaching):** inverted papilloma, malignancy, antrochoanal polyp, encephalocele (never biopsy before imaging a midline or high mass in a child), juvenile angiofibroma in an adolescent boy.",
 "**Allergic fungal rhinosinusitis (standard teaching):** expansile, asymmetric disease with dense mucin on CT; see the AFRS entry.",
 "**Child with polyps (standard teaching):** cystic fibrosis until proven otherwise; also primary ciliary dyskinesia.",
 "**EGPA (standard teaching):** polyps with asthma, very high eosinophils, neuropathy or vasculitis.",
]),
('Complete workup', [
 lambda c: f"**Nasal endoscopy** to confirm and grade polyps (nasal polyp score 0 to 8) {c('payne2025')}{c('bachert2019')}.",
 "**CT sinus (standard practice):** extent (Lund-Mackay), anatomy for surgery, and asymmetry or erosion that suggests another diagnosis.",
 lambda c: f"**Comorbidity screen:** asthma and AERD change management {c('payne2025')}.",
 "**Type 2 markers (standard practice):** blood eosinophils, total IgE and allergy testing help choose a biologic; omalizumab dosing needs IgE and weight.",
 "**Smell testing (standard practice):** UPSIT or Sniffin' Sticks at baseline and follow-up.",
 "**Biopsy (standard practice):** any unilateral or atypical polyp, and tissue eosinophil counts at surgery.",
]),
('Clinical decision-making pathway', [
 lambda c: f"**Step 1.** Saline irrigation plus intranasal corticosteroid for all {c('chong2016incs')}{c('orlandi2021')}. Evidence: level 1.",
 "**Step 2.** Short oral steroid course for severe symptoms, limited to 1 to 2 courses a year (standard practice). Evidence: expert consensus.",
 lambda c: f"**Step 3.** Uncontrolled disease: endoscopic sinus surgery or a biologic, chosen with the patient; educate every patient with polyps about biologics {c('payne2025')}{c('fokkens2020')}. Evidence: guideline recommendation.",
 lambda c: f"**Step 4.** AERD: complete surgery, then aspirin desensitization {c('larivee2020')}, or a biologic. Evidence: level 3.",
 lambda c: f"**Step 5.** On a biologic: reassess response (polyp size, smell, SNOT-22, steroid use) and switch if inadequate {c('ouranos2026')}. Evidence: level 1 indirect comparison.",
]),
('Treatment', [
 lambda c: f"**Intranasal corticosteroids:** in a polyp study, raised the chance of improvement (RR 2.78) {c('chong2016incs')}.",
 lambda c: f"**Dupilumab (anti-IL-4 receptor alpha):** at 24 weeks, polyp score fell 2.06 (SINUS-24) and 1.80 (SINUS-52) more than placebo, with lower congestion and CT scores {c('bachert2019')}; SNOT-22 improved 19.6 points (high certainty) {c('chong2021')}.",
 lambda c: f"**Omalizumab (anti-IgE):** SNOT-22 fell 24.7 versus 8.6 (POLYP 1) and 21.6 versus 6.6 (POLYP 2) {c('gevaert2020')}.",
 lambda c: f"**Mepolizumab (anti-IL-5):** improved polyp score and obstruction at 52 weeks {c('han2021')}; patients on the surgery waiting list fell to 13.9% from 28.5% {c('fokkens2023')}.",
 lambda c: f"**Tezepelumab (anti-TSLP):** polyp score fell 2.07 more than placebo at 52 weeks; surgery was indicated in 0.5% versus 22.1%, and systemic steroids used by 5.2% versus 18.3% {c('lipworth2025')}.",
 lambda c: f"**Head to head:** in patients with asthma, dupilumab beat omalizumab for polyp score (difference 1.60) and smell (UPSIT 8.0) {c('decorso2025')}; in a network meta-analysis, dupilumab and tezepelumab ranked above mepolizumab and other agents at 1 year {c('ouranos2026')}.",
 "**Label dosing (not from the cited abstracts):** dupilumab 300 mg every 2 weeks; mepolizumab 100 mg every 4 weeks; omalizumab by IgE and weight; tezepelumab 210 mg every 4 weeks. Check current labeling and coverage.",
 lambda c: f"**Aspirin desensitization in AERD:** improves polyp size and recurrence, symptoms, smell and systemic steroid use; most studies recommend it {c('larivee2020')}.",
]),
('Consultations and multidisciplinary care', [
 lambda c: f"**Pulmonology or allergy:** asthma control, AERD, aspirin desensitization {c('payne2025')}{c('larivee2020')}.",
 "**Pharmacy and prior authorization teams:** biologic access and monitoring (standard practice).",
 "**Rheumatology:** suspected EGPA (standard practice).",
]),
('Teaching pearls and practical tips', [
 "**Mnemonic POLYPS** (Otobrain mnemonic, not from the literature): Pale bilateral grapes, Obstruction and Olfactory loss, Look for asthma and aspirin, Your steroid spray and saline first, Procedure or biologic, Survey for unilateral mimics.",
 lambda c: f"**Pearl:** polyps plus asthma plus aspirin sensitivity is AERD, which modifies every step {c('payne2025')}.",
 lambda c: f"**Pearl:** tezepelumab almost eliminated the need for polyp surgery over 1 year {c('lipworth2025')}.",
 "**Pitfall:** a unilateral polyp is not CRSwNP until imaging and biopsy say so (standard teaching).",
 "**Pitfall:** stopping intranasal steroid after surgery or when starting a biologic; all trial patients continued it (standard practice).",
]),
('Current research and recent advances', [
 lambda c: f"**First head-to-head biologic RCT (EVEREST, 2025):** dupilumab over omalizumab {c('decorso2025')}.",
 lambda c: f"**New agents:** tezepelumab (anti-TSLP) {c('lipworth2025')}; stapokibart and depemokimab appear in network comparisons {c('ouranos2026')}.",
 lambda c: f"**Evidence gap:** indirect comparisons cannot show superiority among the top biologics; direct trials are needed {c('ouranos2026')}.",
 "**Evidence gap:** when to choose surgery first versus a biologic first, and how long to continue biologics, remain open.",
]),
('Clinical examples', [
 lambda c: f"**Typical:** a 48-year-old with asthma has 3 years of blocked nose and no smell; bilateral polyps fill the middle meatus. Irrigation and steroid spray, then ESS or a biologic after shared decision-making {c('fokkens2020')}{c('payne2025')}. (Composite case.)",
 lambda c: f"**Atypical:** a 38-year-old with two prior sinus surgeries, asthma and wheeze after ibuprofen has regrown polyps. AERD: revision surgery then aspirin desensitization, or a biologic {c('larivee2020')}{c('decorso2025')}. (Composite case.)",
]),
]
build('crswnp.json', 'chronic-rhinosinusitis-with-nasal-polyps', 'Chronic rhinosinusitis with nasal polyps', 'J33.9', 'Chronic rhinosinusitis with bilateral inflammatory nasal polyps, usually type 2 (eosinophilic) disease, often with asthma and sometimes aspirin-exacerbated respiratory disease; treated with topical steroids, surgery and biologics.', refs, keys, S)
