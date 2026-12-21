import sys, os; sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from rhlib import *
refs = [
 P('fermin2022', '34978162', 'Systematic review and meta-analysis, 64 studies (1,591 patients)', '3'),
 P('kim2012', '22143337', 'Systematic review of predictive factors', '3'),
 P('gravina2023', '35676865', 'Systematic review, 20 studies (329 patients)', '3'),
 P('cheung2026', '41466067', 'Systematic review and meta-analysis, 38 studies (408 patients, large perforations)', '3'),
 P('shah2026', '42385205', 'Systematic review, 249 patients (anterior ethmoidal artery flap)', '3'),
 P('taylor2015', '25855415', 'Systematic review and meta-analysis, 706 cases (prostheses)', '4'),
 P('dosen2008', '19146004', 'Long-term cohort, 45 patients (silicone button)', '4'),
 P('gomes2026', '41844333', 'Retrospective comparative cohort, 35 patients', '4'),
 P('jennings2019', '30578990', 'Retrospective pediatric series', '4'),
 P('seedahmed2025', '40462808', 'Case report with review', '5'),
 P('kridel2019', '31587764', 'Narrative review', '5'),
 P('kimura2022', '35738353', 'Narrative review', '5'),
]
keys = {'fermin2022', 'kim2012', 'gravina2023', 'cheung2026', 'shah2026', 'taylor2015', 'dosen2008', 'jennings2019', 'kridel2019'}
S = [
('Epidemiology', [
 "**Prevalence (standard teaching):** about 1% of adults, many asymptomatic.",
 lambda c: f"**Causes in surgical series:** iatrogenic 60%, trauma 22%, idiopathic 12% {c('gravina2023')}; in large perforations, drug use was reported in 28.4% {c('cheung2026')}.",
 lambda c: f"**Children:** iatrogenic (40%) and button battery (20%) are the leading causes {c('jennings2019')}.",
 lambda c: f"**Iatrogenic** perforation is a complication of nasal surgery, mostly septoplasty with opposing mucosal tears {c('kridel2019')}.",
]),
('Pathophysiology', [
 "**Cartilage depends on perichondrium (standard teaching):** septal cartilage has no blood supply of its own; bilateral, opposite mucoperichondrial injury, hematoma or abscess starves it and it necroses.",
 "**Other mechanisms (standard teaching):** vasoconstriction and caustic injury (cocaine, intranasal steroid or decongestant misuse, digital trauma), granulomatous inflammation (granulomatosis with polyangiitis, sarcoidosis), infection (syphilis, tuberculosis), malignancy (NK/T-cell lymphoma), chemicals (chromium) and button batteries.",
 "**Airflow (standard teaching):** turbulent flow at the posterior edge dries mucosa, so crusts and bleeding perpetuate the hole; anterior perforations are more symptomatic than posterior ones.",
]),
('Presenting findings', [
 lambda c: f"**Symptoms:** obstruction, crusting, epistaxis and whistling; some patients have none {c('kimura2022')}. In large perforations: obstruction 62.0%, crusting 49.9%, epistaxis 45.7% {c('cheung2026')}.",
 lambda c: f"**Small or posterior perforations** cause few symptoms; larger, anterior ones disturb airflow and can cause external deformity (saddle nose) {c('kridel2019')}.",
 "**Red flags (standard teaching):** saddle nose, palatal perforation, systemic symptoms (hematuria, cough, hemoptysis), granular friable edges, enlarging perforation; these point to vasculitis, cocaine-induced midline destructive lesion or lymphoma.",
]),
('Differential diagnosis', [
 lambda c: f"**Granulomatosis with polyangiitis versus cocaine-induced midline destructive lesion:** both can destroy the septum and palate; in one reported patient with past cocaine use, positive PR3-ANCA, systemic signs and response to immunosuppression established granulomatosis with polyangiitis {c('seedahmed2025')}. Levamisole-adulterated cocaine can also produce positive ANCA (standard teaching).",
 "**Sarcoidosis, tuberculosis, syphilis, extranodal NK/T-cell lymphoma, squamous cell carcinoma, occupational exposure** (standard teaching).",
]),
('Complete workup', [
 "**History (standard practice):** prior surgery, trauma, nose picking, cocaine or other intranasal drug use, intranasal steroid or decongestant use, occupation, systemic symptoms.",
 "**Endoscopy (standard practice):** measure size (anteroposterior and vertical) and position; describe edges and remaining septal cartilage.",
 lambda c: f"**Labs when cause is unclear:** ANCA (PR3, MPO) {c('seedahmed2025')}; ACE, treponemal test, urinalysis and urine toxicology (standard practice).",
 "**Biopsy of the edge (standard practice):** when the cause is unclear or the edge looks active; take the posterior edge to avoid enlarging it anteriorly.",
 lambda c: f"**Size predicts outcome:** perforations over 2 cm fail repair more often {c('kim2012')}.",
]),
('Clinical decision-making pathway', [
 "**Step 1.** Stop the cause (drugs, picking, sprays) and treat active disease before any repair (standard practice). Evidence: expert opinion.",
 "**Step 2.** All patients: saline spray or irrigation, emollients and humidification for crusting (standard practice). Evidence: expert opinion.",
 lambda c: f"**Step 3.** Still symptomatic: offer a prosthesis (button) or surgical repair, chosen with the patient {c('gomes2026')}{c('taylor2015')}. Evidence: level 4.",
 lambda c: f"**Step 4.** Surgical candidates: choose technique by size and location; success is similar across approaches {c('fermin2022')}. Evidence: level 3.",
 "**Step 5.** Active cocaine use or uncontrolled vasculitis: do not repair (standard practice). Evidence: expert opinion.",
]),
('Treatment', [
 lambda c: f"**Surgical closure:** 91% overall across 64 studies, with no difference between open and endonasal approaches, unilateral or bilateral flaps, or use of interposition grafts {c('fermin2022')}.",
 lambda c: f"**Endoscopic repair:** 90% closure; single, double and triple layer repairs all succeeded in about 90% {c('gravina2023')}.",
 lambda c: f"**Anterior ethmoidal artery flap:** 84.6% closure for perforations under 2.5 cm, with or without a graft {c('shah2026')}.",
 lambda c: f"**Large perforations (mean 24 mm):** 84.4% closure overall; mucosal advancement 88.2%, interposition grafts 86.6%, combined graft-flap 72.7%; larger size remains the strongest predictor of failure {c('cheung2026')}.",
 lambda c: f"**Bilateral vascularized coverage** helps complete closure {c('kim2012')}.",
 lambda c: f"**Prostheses:** 65% success in low-risk-of-bias studies, few complications {c('taylor2015')}; over 13 years, 67% of silicone buttons were removed and only 11% of patients considered the button optimal {c('dosen2008')}.",
 lambda c: f"**Surgery versus custom 3D-printed prosthesis:** both improved symptoms; surgery improved scores more in one cohort {c('gomes2026')}.",
]),
('Consultations and multidisciplinary care', [
 lambda c: f"**Rheumatology:** suspected granulomatosis with polyangiitis {c('seedahmed2025')}.",
 "**Addiction medicine:** cocaine use (standard practice).",
 "**Facial plastic surgery:** saddle deformity needing structural rhinoplasty (standard practice).",
]),
('Teaching pearls and practical tips', [
 "**Mnemonic for causes, TRIP-C** (Otobrain mnemonic, not from the literature): Trauma and surgery, Rheumatologic (granulomatosis with polyangiitis, sarcoid), Infection, Picking and Pharmacologic (cocaine, sprays), Cancer.",
 lambda c: f"**Pearl:** asymptomatic perforations need no repair {c('kimura2022')}{c('kridel2019')}.",
 lambda c: f"**Pearl:** size is the main predictor of surgical failure {c('kim2012')}{c('cheung2026')}.",
 "**Pitfall:** biopsying the anterior edge and making the hole larger (standard teaching).",
 "**Pitfall:** a button battery in a child's nose is an emergency; remove it at once because septal necrosis can follow within hours (standard teaching).",
]),
('Current research and recent advances', [
 lambda c: f"**Custom 3D-printed prostheses** for large perforations {c('gomes2026')}.",
 lambda c: f"**Modified anterior ethmoidal artery flaps** may allow larger repairs {c('shah2026')}.",
 lambda c: f"**Evidence gap:** studies are low quality (median MINORS score 10 of 16) and outcomes are not standardized {c('fermin2022')}.",
]),
('Clinical examples', [
 lambda c: f"**Typical:** a 40-year-old 2 years after septoplasty has whistling and crusting; a 12 mm anterior perforation with healthy edges. Saline and emollient first; endoscopic repair with flaps and an interposition graft if symptoms persist {c('gravina2023')}{c('fermin2022')}. (Composite case.)",
 lambda c: f"**Atypical:** a 35-year-old with a large perforation, saddle nose and a new palatal hole denies drug use; PR3-ANCA is positive. Work up both granulomatosis with polyangiitis and cocaine injury; no repair until disease is controlled {c('seedahmed2025')}. (Composite case.)",
]),
]
build('perforation.json', 'nasal-septal-perforation', 'Nasal septal perforation', 'J34.89', 'A full-thickness defect of the nasal septum, most often after surgery or trauma, also from drugs, granulomatous disease, infection or tumor; repaired when symptomatic and the cause is controlled.', refs, keys, S)
