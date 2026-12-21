import sys, os; sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from rhlib import *
refs = [
 P('bent1994', '7970796', 'Prospective case series (15 patients) defining diagnostic criteria', '4'),
 P('chua2023', '36854353', 'Narrative review', '5'),
 P('roland2025', '40310935', 'NIH multidisciplinary workshop summary', '5'),
 P('cameron2023', '36848273', 'Narrative review', '5'),
 P('glass2011', '21960761', 'Narrative review', '5'),
 P('tyler2018', '30506049', 'Narrative review', '5'),
 P('suzuki2021', '34545860', 'Narrative review (pediatric)', '5'),
 P('banata2025', '41204602', 'Retrospective comparative cohort, 39 patients', '4'),
 P('medikeri2020', '32982320', 'Narrative review', '5'),
]
keys = {'bent1994', 'chua2023', 'roland2025', 'cameron2023', 'suzuki2021', 'banata2025', 'glass2011'}
S = [
('Epidemiology', [
 lambda c: f"**Share of surgical CRS:** about 6% to 8% of chronic sinusitis cases that need surgery in the original series {c('bent1994')}.",
 "**Who (standard teaching):** immunocompetent, atopic adolescents and young adults; more common in warm, humid regions (US South, Gulf, Middle East, India) and among Black patients in US series.",
 lambda c: f"**Children:** similar features to adults but more aggressive, with higher serum IgE and more bone erosion and facial bone deformity {c('suzuki2021')}.",
 lambda c: f"**High recurrence:** AFRS recurs more than other polyp subtypes {c('roland2025')}.",
]),
('Pathophysiology', [
 lambda c: f"**Endotype:** AFRS is a type 2 endotype of CRS with nasal polyps, with thick eosinophilic mucin and expansile sinus change {c('chua2023')}{c('cameron2023')}.",
 lambda c: f"**Molecular:** low histatins and other antimicrobial peptides impair fungal clearance; fungal proteases and toxins disrupt the epithelium and trigger an exaggerated type 2 response {c('chua2023')}{c('cameron2023')}.",
 lambda c: f"**Overlap with CRSwNP:** type 2 inflammatory profiles make AFRS look like other polyp disease in the lab, although it is clinically distinct {c('tyler2018')}.",
 lambda c: f"**Not invasive:** fungi sit in the mucin and do not invade tissue {c('bent1994')}.",
 "**Organ level (standard teaching):** inspissated mucin expands sinuses and thins or remodels bone by pressure, so CT shows erosion that looks aggressive, but the mucosa is not invaded. Dematiaceous fungi (Bipolaris, Curvularia) and Aspergillus are typical.",
]),
('Presenting findings', [
 lambda c: f"**In the original 15 patients:** nasal polyps in all, asthma in 8, unilateral predominance in 13, and bone erosion on CT in 12 {c('bent1994')}.",
 "**Symptoms (standard teaching):** slowly progressive obstruction, thick brown-green 'peanut butter' mucus, smell loss; often few symptoms until the face or eye changes.",
 "**Red flags (standard teaching):** proptosis, telecanthus, diplopia or vision loss, facial asymmetry; these can develop in children because of bone remodeling.",
]),
('Differential diagnosis', [
 "**Invasive fungal sinusitis (standard teaching):** immunocompromised or diabetic patient, black or insensate mucosa, tissue invasion on biopsy; a surgical emergency.",
 "**Fungal ball (standard teaching):** single sinus (usually maxillary), no polyps, no atopy, metallic densities on CT; cured by removal.",
 "**Eosinophilic mucin CRS without fungi, CRSwNP, inverted papilloma, mucocele, malignancy** (standard teaching).",
 lambda c: f"**Allergic bronchopulmonary aspergillosis:** the lung analogue; ask about it in AFRS patients with asthma {c('roland2025')}.",
]),
('Complete workup', [
 lambda c: f"**Bent and Kuhn criteria** remain the standard {c('glass2011')}{c('chua2023')}: major criteria are type 1 hypersensitivity to fungi, nasal polyps, characteristic CT, eosinophilic mucin without invasion, and positive fungal stain {c('bent1994')}. All 5 are needed, because single criteria lack specificity {c('chua2023')}.",
 lambda c: f"**CT:** serpiginous high-attenuation areas within expanded sinuses in every patient {c('bent1994')}; MRI shows low T2 signal in the mucin (standard teaching).",
 lambda c: f"**Allergy:** history of mold allergy, raised total IgE, or positive fungal skin or specific IgE test in 100% {c('bent1994')}.",
 lambda c: f"**Pathology:** eosinophilic mucin without invasion; fungus on smear in all 15 patients but culture positive in only 11; Charcot-Leyden crystals and peripheral eosinophilia in 6 of 15 each {c('bent1994')}.",
 "**At surgery (standard practice):** send mucin for fungal stain and culture and mucosa for histology to exclude invasion.",
]),
('Clinical decision-making pathway', [
 lambda c: f"**Step 1.** Suspect AFRS from asymmetric expansile disease with hyperdense mucin; confirm atopy {c('bent1994')}. Evidence: level 4.",
 lambda c: f"**Step 2.** Complete endoscopic sinus surgery to clear all mucin and open sinuses for topical therapy {c('suzuki2021')}{c('chua2023')}. Evidence: level 5.",
 lambda c: f"**Step 3.** Postoperative topical steroids for all; short oral steroid courses with caution {c('chua2023')}{c('banata2025')}. Evidence: level 4 to 5.",
 lambda c: f"**Step 4.** Recalcitrant disease: fungal immunotherapy, systemic antifungals or biologics {c('chua2023')}{c('cameron2023')}. Evidence: level 5.",
 lambda c: f"**Step 5.** Long-term endoscopic follow-up for early recurrence {c('medikeri2020')}. Evidence: level 5.",
]),
('Treatment', [
 lambda c: f"**Surgery plus topical steroid** is the core of treatment {c('chua2023')}.",
 lambda c: f"**Oral steroids after surgery:** recurrence needing revision was 7.7% with nasal plus oral steroids versus 34.6% with nasal steroid alone (P = .069, not significant, 39 patients) {c('banata2025')}.",
 lambda c: f"**Trend:** practice is moving away from long oral steroid courses toward high-volume topical steroid delivery and biologics {c('cameron2023')}.",
 "**Typical regimen (expert practice, not from the cited sources):** budesonide 0.5 mg in 240 mL saline irrigation once or twice daily; prednisone taper over about 2 weeks after surgery in selected patients.",
 lambda c: f"**Immunotherapy and antifungals:** options in recalcitrant disease with limited evidence {c('chua2023')}{c('suzuki2021')}.",
 lambda c: f"**Biologics:** show early promise; randomized trial data are awaited {c('chua2023')}.",
]),
('Consultations and multidisciplinary care', [
 lambda c: f"**Allergy:** fungal sensitization and immunotherapy {c('glass2011')}.",
 lambda c: f"**Pulmonology:** asthma and allergic bronchopulmonary aspergillosis {c('roland2025')}.",
 "**Ophthalmology:** any orbital or visual finding (standard practice).",
]),
('Teaching pearls and practical tips', [
 "**Mnemonic for Bent and Kuhn, PEACH** (Otobrain mnemonic, not from the literature): Polyps, Eosinophilic mucin, Allergy to fungi (type 1), CT hyperdensity, Hyphae on stain.",
 lambda c: f"**Pearl:** bone erosion in AFRS comes from expansion, not invasion {c('bent1994')}.",
 lambda c: f"**Pearl:** a negative fungal culture does not exclude AFRS; stain the mucin {c('bent1994')}.",
 lambda c: f"**Pitfall:** leaving mucin behind at surgery invites recurrence {c('suzuki2021')}.",
 "**Pitfall:** labeling an immunocompromised patient's fungal disease as allergic; biopsy for invasion (standard teaching).",
]),
('Current research and recent advances', [
 lambda c: f"**New criteria:** an NIH workshop (2023) called the Bent and Kuhn criteria outdated and set priorities for criteria, severity and mechanisms {c('roland2025')}.",
 lambda c: f"**Mechanisms:** local antimicrobial peptide deficiency may define new drug targets {c('cameron2023')}.",
 lambda c: f"**Evidence gap:** no randomized trial guides postoperative steroids, antifungals or biologics in AFRS {c('chua2023')}{c('banata2025')}.",
]),
('Clinical examples', [
 lambda c: f"**Typical:** a 17-year-old with mold allergy has left-sided polyps and CT showing an expanded left ethmoid and maxillary sinus with hyperdense mucin and thinned lamina papyracea. Complete ESS, topical steroid irrigation and close follow-up {c('bent1994')}{c('chua2023')}. (Composite case.)",
 lambda c: f"**Atypical:** a 12-year-old presents with painless proptosis and telecanthus; CT shows bilateral expansile disease with skull base remodeling. Pediatric AFRS: urgent surgery {c('suzuki2021')}. (Composite case.)",
]),
]
build('afrs.json', 'allergic-fungal-rhinosinusitis', 'Allergic fungal rhinosinusitis', 'J32.9', 'A type 2, non-invasive form of chronic rhinosinusitis with nasal polyps in atopic, immunocompetent patients, defined by IgE sensitivity to fungi and thick eosinophilic mucin containing hyphae that expands the sinuses.', refs, keys, S)
