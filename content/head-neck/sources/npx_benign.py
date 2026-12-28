import sys, os; sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from hnlib import *
refs = [
 P('berkiten2014', '25654951', 'Retrospective series, 1,647 adult biopsies', '4'),
 P('rodriguez2017', '29019747', 'Imaging review (pediatric nasal and nasopharyngeal masses)', '5'),
 P('doody2019', '31148463', 'Systematic review, 59 studies', '4'),
 P('snyderman2010', '20566910', 'Retrospective case series (UPMC staging)', '4'),
 P('rowan2017', '28180045', 'Retrospective cohort comparing 4 staging systems, 34 patients', '4'),
 P('alshaikh2015', '26053985', 'Narrative review of staging systems', '5'),
 P('overdevest2018', '29130560', 'Case series and meta-analysis, 828 cases', '3'),
 P('diaz2023', '36789781', 'Systematic review and meta-analysis, 61 studies (917 patients)', '3'),
 P('bertazzoni2019', '30507688', 'Narrative review', '5'),
 P('huang2019', '31091377', 'Clinical image (NEJM)', '5'),
 P('chen2019', '31178151', 'Seminar review (Lancet)', '5'),
]
keys = {'berkiten2014', 'rodriguez2017', 'doody2019', 'snyderman2010', 'rowan2017', 'alshaikh2015', 'overdevest2018', 'diaz2023', 'bertazzoni2019', 'chen2019'}
S = [
('Epidemiology', [
 lambda c: f"**Adults:** in 1,647 adult nasopharyngeal biopsies, 97.4% were benign; reactive lymphoid (adenoid) hyperplasia made up 92.71% of benign cases; malignancy rose with age {c('berkiten2014')}.",
 lambda c: f"**Children:** benign masses include juvenile angiofibroma (JNA), infantile hemangioma, dermoid, polyps and others {c('rodriguez2017')}.",
 "**JNA (standard teaching):** rare, almost only in adolescent boys, about 0.5% of head and neck tumors.",
]),
('Pathophysiology', [
 lambda c: f"**JNA molecular:** steroid hormone receptors, VEGF and Wnt/beta-catenin signaling recur across studies; the cause is still unknown {c('doody2019')}.",
 "**JNA origin (standard teaching):** arises at the sphenopalatine foramen, fills the nasopharynx and pterygopalatine fossa, and spreads through the pterygoid base, infratemporal fossa, orbit and skull base.",
 lambda c: f"**JNA blood supply:** usually internal maxillary artery, but internal carotid supply in 35.6% and bilateral supply in 30.8% {c('overdevest2018')}.",
 "**Tornwaldt cyst (standard teaching):** midline remnant of the notochord-pharyngeal connection; usually an incidental MRI finding.",
]),
('Presenting findings', [
 "**JNA classic triad (standard teaching):** adolescent boy with unilateral nasal obstruction and recurrent, often heavy, epistaxis; later facial swelling, proptosis or a mass in the cheek.",
 lambda c: f"**Adult adenoid hypertrophy:** nasal obstruction; hearing loss and a neck mass point toward malignancy {c('berkiten2014')}.",
 lambda c: f"**Tornwaldt cyst:** usually silent; when infected it can cause halitosis, postnasal drip or occipital headache {c('huang2019')}.",
]),
('Differential diagnosis', [
 lambda c: f"**Nasopharyngeal carcinoma:** the key exclusion in adults, especially with a neck node or unilateral effusion {c('berkiten2014')}{c('chen2019')}.",
 lambda c: f"**Children:** rhabdomyosarcoma, antrochoanal polyp, hemangioma, encephalocele {c('rodriguez2017')}.",
 "**Lymphoma** (adults, HIV), **minor salivary gland tumors**, **chordoma** (standard teaching).",
]),
('Complete workup', [
 "**Endoscopy:** do not biopsy a suspected JNA in clinic because of bleeding risk (standard teaching).",
 lambda c: f"**Imaging:** CT for bone (widened pterygopalatine fossa, anterior bowing of the posterior maxillary wall) and contrast MRI for soft tissue and intracranial extent {c('rodriguez2017')}.",
 lambda c: f"**Angiography** maps feeders and allows embolization {c('overdevest2018')}{c('diaz2023')}.",
 lambda c: f"**Staging systems:** Radkowski and Andrews-Fisch are the most used {c('alshaikh2015')}; UPMC staging adds route of skull base extension and residual internal carotid supply after embolization {c('snyderman2010')}.",
 "**UPMC stages (summary):** I nasal cavity or medial pterygopalatine fossa; II paranasal sinuses or lateral pterygopalatine fossa, no residual vascularity; III skull base erosion, orbit or infratemporal fossa, no residual vascularity; IV skull base, orbit or infratemporal fossa with residual vascularity; V intracranial extension with residual vascularity (Va medial, Vb lateral) (from Snyderman 2010; check against the full paper).",
 lambda c: f"**Adult adenoid tissue:** biopsy if asymmetric, with a neck mass, effusion or age over 40 {c('berkiten2014')}.",
]),
('Clinical decision-making pathway', [
 lambda c: f"**Step 1.** Adolescent boy with unilateral obstruction and epistaxis: CT and MRI, no office biopsy {c('rodriguez2017')}. Evidence: level 5.",
 lambda c: f"**Step 2.** JNA: angiography with preoperative embolization {c('diaz2023')}. Evidence: level 3.",
 lambda c: f"**Step 3.** Endoscopic resection is first line; multiportal approaches for extensive disease {c('bertazzoni2019')}. Evidence: level 5.",
 lambda c: f"**Step 4.** Early postoperative MRI; small stable residual disease in postpubertal patients can be watched; radiotherapy for unresectable growth {c('bertazzoni2019')}. Evidence: level 5.",
 lambda c: f"**Step 5.** Adult with adenoid mass: biopsy to exclude carcinoma or lymphoma {c('berkiten2014')}. Evidence: level 4.",
]),
('Treatment', [
 lambda c: f"**Embolization:** recurrence 9.3% with vs 14.4% without; blood loss about 798 mL lower; direct puncture embolization had fewer recurrences (0% vs 9.5%) and complications (1.8% vs 21.9%) than transarterial {c('diaz2023')}.",
 lambda c: f"**Endoscopic surgery:** in one series 97% were resected endoscopically, 18% needed staged surgery and 29% had residual disease {c('rowan2017')}.",
 lambda c: f"**Predicting difficulty:** UPMC stage best predicted staged surgery (AUC 0.89), transfusion (0.88) and residual disease (0.86) {c('rowan2017')}; internal carotid or bilateral supply raises blood loss {c('overdevest2018')}.",
 lambda c: f"**Radiotherapy:** stereotactic or IMRT for growing residual disease near critical structures {c('bertazzoni2019')}.",
 "**Tornwaldt cyst:** observe; marsupialize endoscopically if infected or symptomatic (standard practice).",
 "**Adult adenoid hypertrophy:** adenoidectomy if obstructive and biopsy benign (standard practice).",
]),
('Consultations and multidisciplinary care', [
 lambda c: f"**Interventional neuroradiology** for embolization {c('diaz2023')}.",
 lambda c: f"**Skull base team** (rhinology and neurosurgery) for intracranial disease {c('snyderman2010')}.",
 lambda c: f"**Radiation oncology** for unresectable residual disease {c('bertazzoni2019')}.",
]),
('Teaching pearls and practical tips', [
 "**Mnemonic BOYS BLEED** (Otobrain mnemonic, not from the literature): Boy, Obstruction one side, Young (adolescent), Sphenopalatine origin; Bleeding, Leave the biopsy, Embolize, Endoscopic, Do an early MRI.",
 lambda c: f"**Pearl:** residual internal carotid supply after embolization predicts blood loss, staged surgery and recurrence {c('snyderman2010')}.",
 lambda c: f"**Pearl:** small residual JNA may stay stable or shrink after puberty {c('bertazzoni2019')}.",
 "**Pitfall:** office biopsy of a vascular nasopharyngeal mass in a teenage boy.",
 lambda c: f"**Pitfall:** calling an adult nasopharyngeal mass adenoids without a biopsy {c('berkiten2014')}.",
]),
('Current research and recent advances', [
 lambda c: f"**Direct puncture embolization** may outperform transarterial embolization {c('diaz2023')}.",
 lambda c: f"**Molecular targets** (VEGF, Wnt/beta-catenin, androgen receptor) may support medical therapy and new staging {c('doody2019')}.",
 lambda c: f"**Evidence gap:** all JNA data are retrospective and small; no trial compares embolization techniques or radiotherapy with observation {c('diaz2023')}{c('bertazzoni2019')}.",
]),
('Clinical examples', [
 lambda c: f"**Typical:** a 14-year-old boy has 6 months of left nasal obstruction and three nosebleeds. CT shows a mass widening the left pterygopalatine fossa (UPMC II). Embolization then endoscopic resection; MRI at 3 months {c('snyderman2010')}{c('diaz2023')}. (Composite case.)",
 lambda c: f"**Atypical:** a 46-year-old has bilateral nasal obstruction and a smooth nasopharyngeal mass. Biopsy shows lymphoid hyperplasia; HIV testing is positive {c('berkiten2014')}. (Composite case.)",
]),
]
build('nasopharynx_benign.json', 'benign-nasopharyngeal-tumors', 'Benign tumors of the nasopharynx', 'D10.6', 'Benign masses of the nasopharynx, led by juvenile angiofibroma in adolescent boys and adenoid (lymphoid) hyperplasia in adults, plus Tornwaldt cyst and other rarer lesions.', refs, keys, S, subsite=4)
