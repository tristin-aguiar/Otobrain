import sys, os; sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from rhlib import *
refs = [
 P('seidman2015', '25644617', 'AAO-HNSF clinical practice guideline', 'Guideline'),
 P('wise2023', '36878860', 'International consensus statement (ICAR-Allergic Rhinitis 2023), graded evidence', 'Guideline'),
 P('sousapinto2026', '41324154', 'ARIA-EAACI GRADE guideline, 2024-2025 revision', 'Guideline'),
 P('hellings2017', '28474799', 'EAACI position paper', '5'),
 P('hamizan2017', '28727909', 'Systematic review, 46 studies', '3'),
 P('manole2024', '38375713', 'Narrative review', '5'),
 P('sousapinto2025', '39548801', 'Systematic review and network meta-analysis, 167 studies', '1'),
 P('debbaneh2019', '30961435', 'Systematic review and meta-analysis, 8 studies', '1'),
 P('dhami2017', '28493631', 'Systematic review and meta-analysis, 160 studies', '1'),
 P('head2018', '29932206', 'Cochrane systematic review, 14 RCTs (747 patients)', '1'),
 P('gevorgyan2015', '26171907', 'Cochrane systematic review, 4 RCTs (302 patients)', '2'),
 P('senanayake2022', '35695191', 'Systematic review, 9 studies (229 patients)', '3'),
]
keys = {'seidman2015', 'wise2023', 'sousapinto2026', 'hellings2017', 'hamizan2017', 'sousapinto2025', 'debbaneh2019', 'dhami2017', 'gevorgyan2015', 'senanayake2022'}
S = [
('Epidemiology', [
 lambda c: f"**Allergic rhinitis (AR):** affects nearly 1 in 6 Americans, is the most common chronic disease of US children, and costs $2 to $5 billion a year in direct care {c('seidman2015')}.",
 lambda c: f"**Non-allergic rhinitis (NAR):** a large share of patients with persistent rhinitis have no systemic sensitization {c('hellings2017')}.",
 "**Mixed rhinitis (standard teaching):** many patients have both allergic and non-allergic triggers.",
]),
('Pathophysiology', [
 "**AR, molecular (standard teaching):** IgE-mediated type 1 hypersensitivity. The early phase (minutes) is mast cell release of histamine and leukotrienes: sneezing, itch, watery rhinorrhea. The late phase (4 to 8 hours) is eosinophil and Th2 influx: congestion.",
 "**Priming (standard teaching):** repeated exposure lowers the dose needed to provoke symptoms through the season.",
 lambda c: f"**NAR subtypes:** drug-induced, occupational, hormonal (including pregnancy), gustatory, senile and idiopathic rhinitis; nasal hyperresponsiveness to nonspecific triggers occurs in both AR and NAR {c('hellings2017')}.",
 lambda c: f"**Local allergic rhinitis (entopy):** type 2 nasal inflammation with local IgE but negative skin and blood tests {c('manole2024')}{c('hellings2017')}.",
]),
('Presenting findings', [
 lambda c: f"**AR:** history consistent with an allergic cause plus 1 or more of congestion, rhinorrhea, nasal itch or sneezing; clear rhinorrhea, pale mucosa and red, watery eyes support it {c('seidman2015')}.",
 lambda c: f"**Associated conditions to document:** asthma, atopic dermatitis, sleep-disordered breathing, conjunctivitis, rhinosinusitis and otitis media {c('seidman2015')}.",
 lambda c: f"**NAR:** at least 2 of obstruction, rhinorrhea, sneezing or itch, with no infection and no systemic sensitization {c('hellings2017')}; symptoms are often triggered by cold air, odors, alcohol or food (standard teaching).",
 "**Red flags (standard teaching):** unilateral symptoms, epistaxis, clear unilateral drip that is positional (CSF leak; send beta-2 transferrin), smell loss with a mass.",
]),
('Differential diagnosis', [
 "**Rhinitis medicamentosa (standard teaching):** rebound congestion after more than 3 to 5 days of topical decongestant.",
 "**Drug-induced (standard teaching):** alpha-blockers, PDE5 inhibitors, ACE inhibitors, oral contraceptives, NSAIDs (AERD).",
 "**Structural and other (standard teaching):** septal deviation, turbinate hypertrophy, adenoid hypertrophy, CRS with or without polyps, CSF rhinorrhea, granulomatous disease.",
 lambda c: f"**Local allergic rhinitis** looks like NAR on standard tests; a nasal allergen challenge is needed to diagnose it {c('manole2024')}.",
]),
('Complete workup', [
 lambda c: f"**Clinical diagnosis first;** skin or blood specific IgE testing when empiric therapy fails, the diagnosis is uncertain, or the allergen must be known to target therapy (such as immunotherapy) {c('seidman2015')}.",
 lambda c: f"**No routine sinus imaging** for symptoms of AR {c('seidman2015')}.",
 lambda c: f"**Nasal allergen challenge:** positive in 86.3% of AR and 24.7% of NAR patients, so about a quarter of 'non-allergic' patients react locally {c('hamizan2017')}.",
 "**Endoscopy (standard practice):** when symptoms are unilateral, refractory or obstructive, to exclude polyps, tumor or structural disease.",
]),
('Clinical decision-making pathway', [
 lambda c: f"**Step 1.** Allergen avoidance or environmental control for identified, relevant allergens is an option {c('seidman2015')}. Evidence: guideline option.",
 lambda c: f"**Step 2.** AR with quality-of-life impact: intranasal corticosteroid; sneezing and itch: second-generation oral antihistamine {c('seidman2015')}. Evidence: guideline strong recommendation.",
 lambda c: f"**Step 3.** Not controlled: intranasal antihistamine plus corticosteroid, preferred over either alone {c('sousapinto2026')}{c('sousapinto2025')}. Evidence: level 1.",
 lambda c: f"**Step 4.** Still inadequate: offer or refer for immunotherapy, sublingual or subcutaneous {c('seidman2015')}{c('dhami2017')}. Evidence: level 1.",
 lambda c: f"**Step 5.** NAR: intranasal steroid or antihistamine, ipratropium for watery rhinorrhea (standard practice); capsaicin {c('gevorgyan2015')} or posterior nasal nerve procedures {c('senanayake2022')} for refractory disease. Evidence: level 2 to 3.",
]),
('Treatment', [
 lambda c: f"**Intranasal medications:** azelastine-fluticasone and fluticasone furoate ranked highest; the combination class ranked first for every outcome {c('sousapinto2025')}.",
 lambda c: f"**Azelastine-fluticasone combination:** lowered the total nasal symptom score more than placebo (2.41), azelastine (1.40) or fluticasone (0.74) {c('debbaneh2019')}.",
 lambda c: f"**Do not use** leukotriene receptor antagonists as primary therapy {c('seidman2015')}.",
 "**Typical regimen (expert practice, not from the cited sources):** fluticasone 2 sprays per nostril daily; azelastine-fluticasone 1 spray per nostril twice daily; ipratropium 0.03% to 0.06% 2 sprays per nostril 2 to 3 times daily for rhinorrhea.",
 lambda c: f"**Immunotherapy:** reduces symptom (SMD -0.53) and medication scores (SMD -0.37) while on treatment, with some benefit after stopping {c('dhami2017')}.",
 lambda c: f"**Saline irrigation in AR:** may improve symptoms in adults and children up to 3 months (low certainty) {c('head2018')}.",
 lambda c: f"**Capsaicin for idiopathic NAR:** improved overall nasal symptoms (VAS difference -3.34 at 2 weeks, -3.52 at 36 weeks) in one trial; evidence low to moderate {c('gevorgyan2015')}.",
 lambda c: f"**Neurectomy for refractory NAR:** vidian, selective and cryo posterior nasal neurectomy all improved symptoms; dry eye followed 30.8% of vidian versus 0% of selective posterior nasal neurectomies {c('senanayake2022')}.",
 lambda c: f"**Inferior turbinate reduction** for AR with obstruction and enlarged turbinates after failed medical care {c('seidman2015')}.",
]),
('Consultations and multidisciplinary care', [
 lambda c: f"**Allergy:** testing and immunotherapy {c('seidman2015')}.",
 lambda c: f"**Pulmonology:** asthma {c('seidman2015')}.",
 "**Primary care and pharmacy:** spray technique, decongestant overuse (standard practice).",
]),
('Teaching pearls and practical tips', [
 "**Mnemonic SNIFF** (Otobrain mnemonic, not from the literature): Steroid spray first, Need antihistamine for itch and sneeze, Immunotherapy when drugs fail, Find the trigger, Fix the turbinates last.",
 lambda c: f"**Pearl:** negative skin tests do not exclude allergy in the nose; consider local allergic rhinitis {c('hamizan2017')}{c('manole2024')}.",
 lambda c: f"**Pearl:** pick a posterior nasal nerve procedure over vidian neurectomy to avoid dry eye {c('senanayake2022')}.",
 "**Pitfall:** aiming the spray at the septum causes epistaxis; aim toward the ipsilateral eye (standard teaching).",
 lambda c: f"**Pitfall:** ordering a sinus CT for typical allergic symptoms {c('seidman2015')}.",
]),
('Current research and recent advances', [
 lambda c: f"**ARIA 2024-2025:** GRADE recommendations now favor combined intranasal antihistamine plus steroid {c('sousapinto2026')}.",
 lambda c: f"**ICAR-AR 2023** grades evidence across 144 topics {c('wise2023')}.",
 "**Office procedures (standard teaching):** cryoablation and radiofrequency neurolysis of the posterior nasal nerve are newer options for chronic rhinitis.",
 lambda c: f"**Evidence gap:** prevalence, diagnosis and treatment of local allergic rhinitis need study {c('manole2024')}; NAR trials are small {c('gevorgyan2015')}.",
]),
('Clinical examples', [
 lambda c: f"**Typical:** a 22-year-old has spring sneezing, itchy eyes and clear rhinorrhea with pale mucosa. Intranasal steroid plus oral antihistamine; combination spray if uncontrolled {c('seidman2015')}{c('sousapinto2025')}. (Composite case.)",
 lambda c: f"**Atypical:** a 70-year-old has watery rhinorrhea with every meal and negative allergy tests. Gustatory rhinitis: ipratropium before meals; posterior nasal neurectomy if refractory {c('hellings2017')}{c('senanayake2022')}. (Composite case.)",
]),
]
build('rhinitis.json', 'allergic-and-nonallergic-rhinitis', 'Allergic and non-allergic rhinitis', 'J30.9, J31.0', 'Symptomatic inflammation of the nasal mucosa: allergic rhinitis is IgE-mediated; non-allergic rhinitis has no systemic sensitization and includes vasomotor (idiopathic), drug-induced, hormonal, gustatory, occupational and senile forms; local allergic rhinitis sits between them.', refs, keys, S)
