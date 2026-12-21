import sys, os; sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from rhlib import *
refs = [
 P('orlandi2021', '33236525', 'International consensus statement (ICAR-RS-2021), graded evidence', 'Guideline'),
 P('fokkens2020', '32077450', 'European position paper (EPOS 2020)', 'Guideline'),
 P('payne2025', '40741969', 'AAO-HNSF clinical practice guideline update (executive summary)', 'Guideline'),
 P('rosenfeld2015', '25832968', 'AAO-HNSF clinical practice guideline', 'Guideline'),
 P('bhattacharyya2018', '29737908', 'National cross-sectional survey (NHANES 2013-2014)', '2'),
 P('hopkins2009', '19793277', 'Prospective validation cohort, 2,803 patients', '2'),
 P('chong2016saline', '27115216', 'Cochrane systematic review, 2 RCTs (116 patients)', '1'),
 P('chong2016incs', '27115217', 'Cochrane systematic review and meta-analysis, 18 RCTs (2,738 patients)', '1'),
 P('philpott2025', '40885584', 'Randomized controlled trial (MACRO), 514 patients', '2'),
 P('rudmik2015', '25186499', 'Cost-utility decision model', '4'),
 P('sedaghat2023', '37804121', 'International Delphi consensus study', '5'),
]
keys = {'orlandi2021', 'fokkens2020', 'payne2025', 'rosenfeld2015', 'bhattacharyya2018', 'hopkins2009', 'chong2016saline', 'chong2016incs', 'philpott2025', 'rudmik2015'}
S = [
('Epidemiology', [
 lambda c: f"**Prevalence:** 2.1% of US adults report 2 or more cardinal sinonasal symptoms compatible with chronic rhinosinusitis (CRS), with no significant difference between men (1.9%) and women (2.2%) {c('bhattacharyya2018')}.",
 lambda c: f"**Single symptoms are common:** smell loss in 8.1% and nasal blockage in 6.0% of US adults, so symptoms alone overcall CRS {c('bhattacharyya2018')}.",
 lambda c: f"**Comorbid conditions that change management:** asthma, cystic fibrosis, immunocompromised state, primary ciliary dyskinesia and, since the 2025 update, aspirin-exacerbated respiratory disease (AERD) {c('payne2025')}{c('rosenfeld2015')}.",
]),
('Pathophysiology', [
 "**Molecular (standard teaching):** CRS is a syndrome of persistent mucosal inflammation, not a persistent infection. Endotypes are grouped by dominant inflammation: type 2 (IL-4, IL-5, IL-13, eosinophils, IgE) drives most polyp disease in Western patients; type 1 and type 3 (neutrophilic) patterns dominate many patients without polyps.",
 "**Epithelial level (standard teaching):** barrier dysfunction, impaired mucociliary clearance and microbial dysbiosis (biofilm, Staphylococcus aureus) keep inflammation going; the ostiomeatal complex is where obstruction and inflammation meet.",
 lambda c: f"**Classification:** EPOS 2020 splits CRS into primary and secondary disease, then into localized and diffuse disease by anatomic distribution {c('fokkens2020')}. The polyp phenotype must be documented, because it changes treatment {c('rosenfeld2015')}{c('payne2025')}.",
]),
('Presenting findings', [
 "**Definition (AAO-HNS and EPOS, standard teaching):** 12 weeks or more of at least 2 of: mucopurulent drainage, nasal obstruction, facial pain or pressure, and reduced smell, plus objective evidence of inflammation.",
 lambda c: f"**Objective evidence is required:** confirm the diagnosis with anterior rhinoscopy, nasal endoscopy or CT; symptoms alone are not enough {c('rosenfeld2015')}.",
 lambda c: f"**Distinguish patterns:** separate CRS and recurrent acute rhinosinusitis from isolated acute bacterial episodes and other causes of sinonasal symptoms {c('rosenfeld2015')}.",
 "**Red flags (standard teaching):** unilateral disease, epistaxis, cranial neuropathy, orbital signs (proptosis, diplopia, visual change), facial swelling or numbness, or severe headache. Image and scope promptly to exclude neoplasm or complication.",
]),
('Differential diagnosis', [
 "**Facial pain without inflammation (standard teaching):** migraine, tension-type headache and midfacial segment pain. Facial pain alone with a normal endoscopy and CT is rarely CRS.",
 "**Rhinitis (allergic, non-allergic), septal deviation, turbinate hypertrophy, adenoid disease in children** (standard teaching); see the rhinitis entry.",
 "**Unilateral disease (standard teaching):** inverted papilloma, malignancy, odontogenic sinusitis, fungal ball, allergic fungal rhinosinusitis, mucocele.",
 lambda c: f"**Secondary CRS:** cystic fibrosis, primary ciliary dyskinesia, immune deficiency and other systemic disease {c('fokkens2020')}{c('rosenfeld2015')}.",
]),
('Complete workup', [
 lambda c: f"**Nasal endoscopy** for polyps, purulence and edema; confirm presence or absence of polyps in every patient with CRS {c('rosenfeld2015')}.",
 "**CT sinus without contrast (standard practice):** to confirm disease when endoscopy is equivocal and for surgical planning (image guidance); Lund-Mackay score 0 to 24. Not needed for uncomplicated acute disease.",
 lambda c: f"**Allergy and immune testing** is an option in CRS or recurrent acute rhinosinusitis {c('rosenfeld2015')}; check for asthma, cystic fibrosis, immune deficiency, ciliary dyskinesia and AERD {c('payne2025')}.",
 lambda c: f"**SNOT-22** measures disease-specific quality of life: internal consistency 0.91, test-retest reliability 0.93, and a minimal clinically important difference of 8.9 points {c('hopkins2009')}.",
 lambda c: f"**Disease control:** consensus core criteria are overall symptom severity, CRS-related systemic steroids in the prior 6 months, nasal obstruction severity and patient-reported control {c('sedaghat2023')}.",
]),
('Clinical decision-making pathway', [
 lambda c: f"**Step 1.** Confirm CRS with objective evidence and document polyp status {c('rosenfeld2015')}. Evidence: guideline strong recommendation.",
 lambda c: f"**Step 2.** Start saline irrigation, intranasal corticosteroids or both {c('rosenfeld2015')}; screen for comorbidities that change management {c('payne2025')}. Evidence: guideline recommendation.",
 lambda c: f"**Step 3.** Avoid empiric antibiotics given only to satisfy an insurer before surgery or imaging, and avoid antifungals {c('payne2025')}{c('rosenfeld2015')}. Evidence: guideline recommendation against.",
 lambda c: f"**Step 4.** If intranasal medication does not control symptoms, recommend endoscopic sinus surgery (ESS) {c('philpott2025')}. Evidence: level 2 (RCT).",
 lambda c: f"**Step 5.** With polyps and uncontrolled disease, discuss biologics (see the CRSwNP entry); do not use biologics for CRS without polyps {c('payne2025')}. Evidence: guideline recommendation.",
]),
('Treatment', [
 lambda c: f"**Saline irrigation:** large-volume (150 mL) hypertonic irrigation improved quality of life at 3 months (RSDI mean difference 6.3) and 6 months (13.5) versus usual care, with low to very low certainty; 23% had minor side effects {c('chong2016saline')}.",
 lambda c: f"**Intranasal corticosteroids:** improve nasal blockage, rhinorrhea and smell, with moderate certainty, and raise the risk of epistaxis (RR 2.74) {c('chong2016incs')}; in the one study of CRS without polyps that measured disease severity, the difference was not important {c('chong2016incs')}.",
 "**Typical regimen (expert practice, not from the cited sources):** fluticasone or mometasone 2 sprays per nostril daily, or budesonide 0.5 mg in 240 mL saline irrigation once or twice daily after surgery.",
 lambda c: f"**Endoscopic sinus surgery:** in MACRO, ESS lowered SNOT-22 at 6 months by 18.1 points versus clarithromycin and 20.4 versus placebo; clarithromycin did no better than placebo (difference 3.1, not significant) {c('philpott2025')}.",
 lambda c: f"**Cost:** ESS cost $5,901.90 per quality-adjusted life year versus continued medical therapy and becomes the cost-effective choice within the third year after surgery {c('rudmik2015')}.",
 lambda c: f"**Graded evidence base:** ICAR-RS-2021 lists 22 medical and 4 surgical topics with grade A or B evidence and gives a management algorithm {c('orlandi2021')}.",
]),
('Consultations and multidisciplinary care', [
 lambda c: f"**Allergy and immunology:** allergy and immune testing, AERD {c('rosenfeld2015')}{c('payne2025')}.",
 "**Pulmonology:** unified airway; asthma screening and control (standard practice).",
 "**Genetics or cystic fibrosis center; primary ciliary dyskinesia testing** for children or early-onset disease (standard practice).",
 "**Dentistry or oral surgery:** suspected odontogenic sinusitis (standard practice).",
]),
('Teaching pearls and practical tips', [
 "**Mnemonic 12-2-1** (Otobrain mnemonic, not from the literature): 12 weeks, 2 symptoms, 1 objective sign.",
 lambda c: f"**Pearl:** symptoms are sensitive but not specific; always document objective inflammation {c('rosenfeld2015')}{c('bhattacharyya2018')}.",
 lambda c: f"**Pearl:** a SNOT-22 change smaller than 9 points is within noise {c('hopkins2009')}.",
 lambda c: f"**Pitfall:** prescribing serial antibiotics to meet a payer's 'maximal medical therapy' rule {c('payne2025')}.",
 lambda c: f"**Pitfall:** missing a long-term macrolide null result; in MACRO, low-dose clarithromycin did not beat placebo {c('philpott2025')}.",
]),
('Current research and recent advances', [
 lambda c: f"**MACRO (2025):** the first large pragmatic RCT showing ESS beats medical therapy for quality of life at 6 months {c('philpott2025')}.",
 lambda c: f"**AAO-HNS 2025 update** added AERD as a modifying condition and three new CRS statements on biologics and antibiotics {c('payne2025')}.",
 lambda c: f"**Disease control definitions** are being standardized to guide escalation {c('sedaghat2023')}.",
 lambda c: f"**Evidence gap:** saline irrigation trials are small and of low certainty {c('chong2016saline')}; endotype-guided therapy for CRS without polyps remains unproven.",
]),
('Clinical examples', [
 lambda c: f"**Typical:** a 45-year-old has 6 months of nasal blockage and thick drainage; endoscopy shows edema and pus in the middle meatus without polyps. Start irrigation and an intranasal steroid; CT and ESS if not controlled {c('rosenfeld2015')}{c('philpott2025')}. (Composite case.)",
 lambda c: f"**Atypical:** a 19-year-old with lifelong wet cough, recurrent otitis and pansinusitis on CT. Think secondary CRS: test for cystic fibrosis and primary ciliary dyskinesia before surgery {c('fokkens2020')}{c('rosenfeld2015')}. (Composite case.)",
]),
]
build('crs.json', 'chronic-rhinosinusitis', 'Chronic rhinosinusitis', 'J32.9', 'Inflammation of the nose and paranasal sinuses lasting 12 weeks or more, with at least 2 cardinal symptoms and objective evidence on endoscopy or CT; this entry covers the overall syndrome and disease without polyps.', refs, keys, S)
