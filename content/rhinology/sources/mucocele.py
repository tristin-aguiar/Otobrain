import sys, os; sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from rhlib import *
refs = [
 P('scangas2013', '23696282', 'Retrospective series and review, 133 mucoceles', '4'),
 P('harel2001', '11802010', 'Retrospective series, 108 mucoceles', '4'),
 P('lund1998', '9538443', 'Retrospective series, 48 mucoceles', '4'),
 P('benkhatar2018', '30273428', 'Retrospective cohort, 153 patients, 7 years or more of follow-up', '4'),
 P('zukin2017', '28695766', 'Systematic review and meta-analysis, 85 studies (207 patients)', '4'),
 P('kim2011', '21819766', 'Retrospective series, 352 patients (96 with eye findings)', '4'),
 P('aladeyelu2025', '39825197', 'Narrative synthesis, 18 studies (638 patients)', '4'),
 P('nazar2011', '21683933', 'Retrospective series, 46 patients', '4'),
 P('paksoy2024', '38883479', 'Retrospective series, 19 patients with extensive mucoceles', '4'),
]
keys = {'scangas2013', 'harel2001', 'lund1998', 'benkhatar2018', 'zukin2017', 'kim2011', 'aladeyelu2025'}
S = [
('Epidemiology', [
 lambda c: f"**Site:** frontal (26.4%), ethmoid (24.0%) and frontoethmoidal (23.3%) mucoceles are most common {c('aladeyelu2025')}; sphenoid and maxillary are rarer {c('harel2001')}.",
 lambda c: f"**Latency:** diagnosed a mean 5.3 years after endoscopic sinus surgery, 17.7 years after facial trauma and 18.1 years after open sinus surgery; mean age 53 {c('scangas2013')}.",
 lambda c: f"**After surgery for polyps:** 13.1% developed a mucocele over 7 or more years, a mean 6.25 years after surgery {c('benkhatar2018')}.",
]),
('Pathophysiology', [
 "**Mechanism (standard teaching):** outflow obstruction (scar, trauma, polyps, tumor, prior surgery) traps mucus in an epithelium-lined sac; pressure plus inflammatory mediators (IL-1, IL-6, prostaglandin E2) drive osteoclastic bone remodeling, so the sac expands slowly and thins or erodes bone.",
 "**Pyocele (standard teaching):** an infected mucocele; it behaves acutely and threatens the orbit.",
 lambda c: f"**Anatomy at risk:** lamina papyracea, orbital walls and skull base erosion are typical of frontal and ethmoid mucoceles {c('aladeyelu2025')}.",
]),
('Presenting findings', [
 lambda c: f"**Common symptoms are vague:** headache (42.1%) and facial pressure (28.6%), even with large lesions {c('scangas2013')}.",
 lambda c: f"**Orbit and skull base:** 44.9% had intraorbital or intracranial extension {c('scangas2013')}; in a larger series 83.3% had orbital extension and 55.5% skull base erosion {c('harel2001')}.",
 lambda c: f"**Eye signs:** proptosis, diplopia, ptosis, epiphora and visual loss, more often with anterior sinus mucoceles {c('aladeyelu2025')}; periorbital swelling and pain were the commonest eye findings {c('kim2011')}.",
 lambda c: f"**Red flag:** optic neuropathy (reduced acuity, relative afferent pupillary defect) occurred in 18 of 96 patients with eye findings {c('kim2011')}. Sphenoid mucoceles can cause vision loss and cranial nerve palsies (standard teaching).",
]),
('Differential diagnosis', [
 "**Retention cyst (no expansion), allergic fungal rhinosinusitis, fibrous dysplasia, cholesterol granuloma, cephalocele, inverted papilloma and malignancy** (standard teaching).",
 "**Orbital cellulitis or abscess** when a pyocele presents acutely (standard teaching).",
]),
('Complete workup', [
 "**CT (standard teaching):** smooth, expansile, homogeneous non-enhancing opacity with thinned or remodeled bone; shows orbital and skull base defects.",
 "**MRI (standard teaching):** separates mucocele from tumor or cephalocele; signal varies with protein content; only a thin peripheral rim enhances (tumor enhances solidly).",
 lambda c: f"**Ophthalmology exam** with acuity, pupils, motility and fields when the orbit is involved {c('kim2011')}{c('zukin2017')}.",
]),
('Clinical decision-making pathway', [
 lambda c: f"**Step 1.** Confirm on CT and MRI; assess the eye {c('kim2011')}. Evidence: level 4.",
 lambda c: f"**Step 2.** Plan endoscopic marsupialization as first-line treatment {c('harel2001')}{c('lund1998')}. Evidence: level 4.",
 lambda c: f"**Step 3.** Vision loss: operate promptly; emergency surgery is not required for recovery {c('zukin2017')}. Evidence: level 4.",
 lambda c: f"**Step 4.** Pyocele or infected mucocele with optic neuropathy: drain and treat infection {c('kim2011')}. Evidence: level 4.",
 lambda c: f"**Step 5.** Long-term follow-up after any sinus surgery or trauma {c('scangas2013')}{c('benkhatar2018')}. Evidence: level 4.",
]),
('Treatment', [
 lambda c: f"**Endoscopic marsupialization:** recurrence 0.9% (1 of 108, frontal) {c('harel2001')}; no recurrences after purely endoscopic marsupialization in another series {c('lund1998')}.",
 "**Why marsupialize (standard teaching):** the lining is left in place and opened widely into the nose; removing the lining risks dura and periorbita and adds no benefit.",
 lambda c: f"**Practice shift:** endoscopic surgery rose from 34% to over 90% of first operations for mucoceles {c('nazar2011')}.",
 lambda c: f"**Safety:** 114 of 133 mucoceles treated endoscopically without complication {c('scangas2013')}.",
 lambda c: f"**External or combined approaches** (trephine, osteoplastic flap, Caldwell-Luc, craniotomy) remain for lateral frontal or extensive disease {c('paksoy2024')}.",
 lambda c: f"**Vision:** improved in 71.5% after endoscopic surgery; surgery within 6 days of presentation correlated with better recovery {c('zukin2017')}.",
 lambda c: f"**Infection control** was the only factor tied to visual outcome in mucocele optic neuropathy {c('kim2011')}.",
]),
('Consultations and multidisciplinary care', [
 lambda c: f"**Ophthalmology:** baseline and follow-up eye exam {c('kim2011')}.",
 "**Neurosurgery:** skull base erosion with dural exposure or intracranial extension (standard practice).",
 "**Radiology:** MRI to exclude tumor or cephalocele (standard practice).",
]),
('Teaching pearls and practical tips', [
 "**Mnemonic MUCO** (Otobrain mnemonic, not from the literature): Mass that expands, Uneventful for years then Urgent for the eye, CT plus MRI, Open it wide (marsupialize).",
 lambda c: f"**Pearl:** a new frontal headache years after sinus surgery or trauma can be a mucocele {c('scangas2013')}.",
 lambda c: f"**Pearl:** vision loss from a mucocele is often reversible even when severe {c('zukin2017')}.",
 lambda c: f"**Pitfall:** discharging patients after polyp surgery without long-term follow-up {c('benkhatar2018')}.",
 "**Pitfall:** stripping the lining off the dura or periorbita (standard teaching).",
]),
('Current research and recent advances', [
 lambda c: f"**Risk prediction:** a preoperative Lund-Mackay score above 19 predicted mucocele after polyp surgery {c('benkhatar2018')}.",
 lambda c: f"**Evidence gap:** all evidence is retrospective; vision data come mostly from case reports {c('zukin2017')}.",
]),
('Clinical examples', [
 lambda c: f"**Typical:** a 60-year-old with ethmoidectomy 8 years ago has new left proptosis and diplopia; CT shows an expansile frontoethmoidal opacity eroding the lamina papyracea. Endoscopic marsupialization with ophthalmology follow-up {c('harel2001')}{c('scangas2013')}. (Composite case.)",
 lambda c: f"**Atypical:** a 45-year-old has sudden vision loss in one eye, fever and headache; MRI shows an infected sphenoid mucocele. Urgent endoscopic drainage plus antibiotics; vision can recover {c('kim2011')}{c('zukin2017')}. (Composite case.)",
]),
]
build('mucocele.json', 'sinonasal-mucocele', 'Sinonasal mucocele', 'J34.1', 'An epithelium-lined, mucus-filled sac that forms when a sinus outflow tract is blocked and slowly expands, remodeling bone toward the orbit and skull base.', refs, keys, S, yld='medium')
