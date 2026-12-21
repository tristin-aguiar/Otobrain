import sys, os; sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from rhlib import *
refs = [
 P('chandler1970', '5470225', 'Classification from a clinical series (abstract not available)', '4'),
 P('adil2020', '32065412', 'Systematic review and meta-analysis, 38 studies (1,167 children)', '3'),
 P('zhao2020', '32408012', 'Systematic review and meta-analysis, 35 studies', '3'),
 P('wong2018', '29859573', 'Systematic review with management algorithm', '3'),
 P('oxford2006', '16905200', 'Retrospective cohort, 43 children', '4'),
 P('tabarino2015', '25529362', 'Retrospective cohort, 83 children', '4'),
 P('saltagi2022', '35496892', 'Retrospective cohort, 42 children with Chandler III', '4'),
 P('cantone2022', '36143312', 'Systematic review, 31 studies', '3'),
 P('schwartz2023', '36868145', 'Systematic review and meta-analysis, 8 studies (477 children)', '3'),
 P('vinciguerra2026', '41388488', 'Multicenter retrospective cohort, 213 adults', '4'),
 P('wald2013', '23796742', 'AAP clinical practice guideline (children 1 to 18 years)', 'Guideline'),
 P('daloiso2024', '39518567', 'Systematic review, 185 young patients (Pott puffy tumor)', '4'),
]
keys = {'chandler1970', 'adil2020', 'zhao2020', 'wong2018', 'oxford2006', 'tabarino2015', 'cantone2022', 'schwartz2023', 'vinciguerra2026', 'wald2013'}
S = [
('Epidemiology', [
 "**Who (standard teaching):** mostly children, where ethmoid sinusitis is the usual source; adults are fewer but more often need surgery.",
 lambda c: f"**Adults:** in 213 adults (median age 48), 68.2% needed surgery, mostly endoscopic {c('vinciguerra2026')}.",
 lambda c: f"**Trends in children:** orbital abscess fell from 6.8% to 2.9% of reported cases, and surgery for subperiosteal abscess fell from 90.0% to 47.9% in recent studies {c('zhao2020')}.",
]),
('Pathophysiology', [
 "**Route (standard teaching):** infection spreads from the ethmoid through the thin lamina papyracea and its dehiscences, and through valveless ethmoid veins, into the orbit.",
 "**The septum is the barrier (standard teaching):** preseptal disease stays in the eyelid; postseptal disease involves orbital fat, muscles and the optic nerve.",
 lambda c: f"**Chandler classification:** I preseptal cellulitis, II orbital cellulitis, III subperiosteal abscess, IV orbital abscess, V cavernous sinus thrombosis (classic stages, check against the source) {c('chandler1970')}.",
 lambda c: f"**Microbiology:** Staphylococcus aureus is the most common isolate in subperiosteal abscess {c('adil2020')}; Streptococcus anginosus (milleri) group is common in drained pus {c('oxford2006')}; S pneumoniae has declined {c('zhao2020')}.",
]),
('Presenting findings', [
 lambda c: f"**Subperiosteal abscess in children:** restricted eye movement (45.9%), proptosis (44%) and fever (35.4%) are the commonest signs {c('adil2020')}.",
 "**Preseptal (standard teaching):** eyelid swelling and redness with normal vision, pupils and eye movements, and no proptosis.",
 "**Postseptal (standard teaching):** pain with eye movement, ophthalmoplegia, proptosis, chemosis, reduced acuity or color vision, afferent pupillary defect.",
 "**Red flags (standard teaching):** vision loss, afferent pupillary defect, bilateral signs or cranial nerve III, IV, VI palsies (cavernous sinus thrombosis), altered mental status or meningism (intracranial spread).",
 lambda c: f"**Pott puffy tumor:** frontal bone osteomyelitis with subperiosteal abscess from frontal sinusitis; intracranial complications are common {c('daloiso2024')}.",
]),
('Differential diagnosis', [
 "**Dacryocystitis, conjunctivitis, insect bite or allergic eyelid swelling, trauma, orbital pseudotumor, thyroid eye disease, rhabdomyosarcoma or leukemia in a child, invasive fungal sinusitis in a diabetic or immunocompromised patient** (standard teaching).",
]),
('Complete workup', [
 lambda c: f"**Contrast CT of the orbits and sinuses** whenever an orbital or intracranial complication is suspected {c('wald2013')}.",
 "**MRI with contrast (standard practice):** suspected intracranial spread or cavernous sinus thrombosis.",
 "**Ophthalmology exam (standard practice):** acuity, color, pupils, motility, intraocular pressure, proptosis; repeat every few hours at first.",
 lambda c: f"**Abscess size:** abscess volume above study thresholds tripled the need for surgery (RR 3.61) {c('adil2020')}; all children with abscess volume over 500 mm³ underwent surgery {c('tabarino2015')}; width 1.2 cm or more was linked to intervention {c('saltagi2022')}.",
 "**Labs and cultures (standard practice):** blood count, CRP, blood cultures; culture any drained pus.",
]),
('Clinical decision-making pathway', [
 lambda c: f"**Step 1.** Preseptal or orbital cellulitis (Chandler I to II): IV antibiotics, usually without surgery {c('wong2018')}. Evidence: level 3.",
 lambda c: f"**Step 2.** Small medial subperiosteal abscess may be treated medically if vision, pupils and retina are normal, there is no ophthalmoplegia, pressure is under 20 mm Hg, proptosis is 5 mm or less and abscess width 4 mm or less {c('oxford2006')}. Evidence: level 4.",
 lambda c: f"**Step 3.** Drain for impaired vision, ophthalmoplegia, proptosis, a large abscess, age over 9 years, raised inflammatory markers, systemic instability or no improvement after 48 to 72 hours {c('cantone2022')}. Evidence: level 3.",
 lambda c: f"**Step 4.** Orbital abscess and cavernous sinus thrombosis are managed surgically {c('wong2018')}. Evidence: level 3.",
 lambda c: f"**Step 5.** Adults: the modified Chandler stage and other complications guide surgery more than imaging alone {c('vinciguerra2026')}. Evidence: level 4.",
]),
('Treatment', [
 lambda c: f"**Medical management** succeeded in 42% of children with subperiosteal abscess in one series, with no lasting morbidity {c('oxford2006')}; about half of children with subperiosteal abscess undergo drainage overall {c('adil2020')}.",
 lambda c: f"**Proptosis and gaze restriction** each predict surgery (RR 1.65 and 1.90) {c('adil2020')}.",
 lambda c: f"**Timing:** surgery more than 48 hours after admission was associated with a longer stay than early surgery or medical care (median 6.9 versus 3.6 versus 3.7 days) {c('saltagi2022')}.",
 lambda c: f"**Steroids:** systemic corticosteroids did not change rates of surgery or abscess but were associated with a shorter stay {c('schwartz2023')}.",
 "**Typical regimen (expert practice, not from the cited sources):** ceftriaxone plus vancomycin; add metronidazole or use ampicillin-sulbactam for anaerobic or intracranial concern; endoscopic ethmoidectomy and lamina papyracea removal to drain a medial abscess; external approach for superior or lateral collections.",
 lambda c: f"**Outcomes in adults:** final vision and infection resolution were similar across Chandler categories despite different treatment {c('vinciguerra2026')}.",
]),
('Consultations and multidisciplinary care', [
 "**Ophthalmology:** every postseptal case (standard practice).",
 "**Infectious disease, pediatrics, neurosurgery** for intracranial spread; hematology for anticoagulation decisions in cavernous sinus thrombosis (standard practice).",
]),
('Teaching pearls and practical tips', [
 "**Mnemonic for Chandler, POSOC** (Otobrain mnemonic, not from the literature): Preseptal, Orbital cellulitis, Subperiosteal abscess, Orbital abscess, Cavernous sinus thrombosis.",
 lambda c: f"**Pearl:** the eye exam, not the CT alone, drives the decision to operate {c('saltagi2022')}{c('cantone2022')}.",
 lambda c: f"**Pearl:** small medial abscesses in children with a normal eye exam often settle on antibiotics {c('oxford2006')}{c('wong2018')}.",
 "**Pitfall:** calling eyelid swelling preseptal without checking eye movements and vision (standard teaching).",
 "**Pitfall:** missing bilateral eye signs or cranial nerve palsies from cavernous sinus thrombosis (standard teaching).",
]),
('Current research and recent advances', [
 lambda c: f"**Volumetric CT criteria** for surgery {c('tabarino2015')}{c('adil2020')}.",
 lambda c: f"**Adult disease:** the modified Chandler classification predicts treatment needs {c('vinciguerra2026')}.",
 lambda c: f"**Evidence gap:** almost all data are retrospective and thresholds differ between studies {c('cantone2022')}{c('adil2020')}; the role of steroids needs trials {c('schwartz2023')}.",
]),
('Clinical examples', [
 lambda c: f"**Typical:** a 5-year-old has fever, left eyelid swelling and mild proptosis after a cold; vision and pupils are normal and CT shows a 3 mm medial subperiosteal abscess. IV antibiotics with eye checks every few hours; drain if not better in 48 hours {c('oxford2006')}{c('cantone2022')}. (Composite case.)",
 lambda c: f"**Atypical:** a 14-year-old has proptosis, painful ophthalmoplegia and reduced acuity with a large superolateral abscess. Urgent drainage, often combined endoscopic and external {c('cantone2022')}{c('wong2018')}. (Composite case.)",
]),
]
build('orbital.json', 'orbital-complications-of-sinusitis', 'Orbital complications of sinusitis', 'H05.01x, J01.x', 'Spread of sinus infection, usually from the ethmoid, into the eyelid and orbit, staged by Chandler from preseptal cellulitis to cavernous sinus thrombosis; vision and eye movement guide urgent surgery.', refs, keys, S)
