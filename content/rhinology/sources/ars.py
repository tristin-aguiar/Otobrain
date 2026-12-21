import sys, os; sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from rhlib import *
refs = [
 P('payne2025', '40741969', 'AAO-HNSF clinical practice guideline update (executive summary)', 'Guideline'),
 P('rosenfeld2015', '25832968', 'AAO-HNSF clinical practice guideline', 'Guideline'),
 P('wald2013', '23796742', 'AAP clinical practice guideline (children 1 to 18 years)', 'Guideline'),
 P('chow2012', '22438350', 'IDSA clinical practice guideline', 'Guideline'),
 P('harris2016', '26785402', 'ACP and CDC high-value care advice', 'Guideline'),
 P('fokkens2020', '32077450', 'European position paper (EPOS 2020)', 'Guideline'),
 P('lemiengre2018', '30198548', 'Cochrane systematic review and meta-analysis, 15 RCTs (3,057 patients)', '1'),
 P('young2008', '18342685', 'Individual patient data meta-analysis, 9 RCTs', '1'),
 P('hayward2012', '22585889', 'Systematic review and meta-analysis, 6 RCTs (2,495 patients)', '1'),
 P('zhao2020', '32408012', 'Systematic review and meta-analysis, 35 studies (pediatric orbital complications)', '3'),
]
keys = {'payne2025', 'rosenfeld2015', 'wald2013', 'harris2016', 'lemiengre2018', 'young2008', 'hayward2012', 'chow2012'}
S = [
('Epidemiology', [
 "**Very common (standard teaching):** adults average 2 to 3 colds a year and 0.5% to 2% of viral episodes are complicated by bacterial sinusitis; it is one of the most common reasons for an outpatient antibiotic.",
 lambda c: f"**Antibiotic overuse:** acute respiratory tract infection is the most common reason adults receive antibiotics, often inappropriately {c('harris2016')}.",
 lambda c: f"**Natural history:** without antibiotics, 46% of adults are cured at 1 week and 64% at 14 days {c('lemiengre2018')}.",
]),
('Pathophysiology', [
 "**Viral first (standard teaching):** rhinovirus and other respiratory viruses inflame the mucosa, swell the ostia and impair mucociliary clearance; CT changes are common in simple colds.",
 "**Bacterial superinfection (standard teaching):** Streptococcus pneumoniae, nontypeable Haemophilus influenzae and Moraxella catarrhalis (more in children); Staphylococcus aureus and anaerobes in complicated or odontogenic disease.",
 lambda c: f"**Changing microbiology:** in pediatric orbital complications, S pneumoniae-positive cultures fell from 20.5% to 9.1% in more recent studies {c('zhao2020')}.",
]),
('Presenting findings', [
 "**Definition (AAO-HNS, standard teaching):** up to 4 weeks of purulent nasal drainage with nasal obstruction, facial pain-pressure-fullness, or both.",
 lambda c: f"**When to suspect bacterial disease (adults):** symptoms persisting more than 10 days; severe onset with fever over 39 °C and purulent discharge or facial pain for 3 or more consecutive days; or worsening after an initially improving viral illness of about 5 days ('double sickening') {c('harris2016')}.",
 lambda c: f"**Children:** persistent illness (discharge or daytime cough more than 10 days), worsening course, or severe onset (fever of 39 °C or more and purulent discharge for 3 days) {c('wald2013')}.",
 lambda c: f"**Distinguish** presumed bacterial disease from viral and non-infectious causes {c('rosenfeld2015')}.",
 "**Red flags (standard teaching):** periorbital swelling or erythema, proptosis, diplopia, reduced vision, severe headache, frontal swelling (Pott puffy tumor), altered mental status, meningism. See the orbital complications entry.",
]),
('Differential diagnosis', [
 "**Viral rhinosinusitis (common cold), allergic rhinitis, dental infection (odontogenic sinusitis), migraine or tension headache, nasal foreign body in a child (unilateral foul discharge)** (standard teaching).",
 lambda c: f"**Recurrent acute rhinosinusitis versus CRS:** separate recurrent episodes and chronic disease from isolated episodes {c('rosenfeld2015')}.",
]),
('Complete workup', [
 lambda c: f"**Clinical diagnosis.** No imaging for uncomplicated acute rhinosinusitis unless a complication or alternative diagnosis is suspected {c('rosenfeld2015')}.",
 lambda c: f"**Children:** no imaging to separate bacterial from viral disease; contrast CT of the sinuses when an orbital or central nervous system complication is suspected {c('wald2013')}.",
 lambda c: f"**Signs predict little:** common signs and symptoms cannot identify adults who clearly benefit from antibiotics {c('young2008')}.",
 "**Endoscopic culture (standard practice):** from the middle meatus for treatment failure, immunocompromise or complications.",
]),
('Clinical decision-making pathway', [
 lambda c: f"**Step 1.** Viral rhinosinusitis: symptomatic care only; analgesics, intranasal steroids and saline are options {c('rosenfeld2015')}. Evidence: guideline option.",
 lambda c: f"**Step 2.** Uncomplicated bacterial rhinosinusitis in adults: watchful waiting or antibiotics, now regardless of severity {c('payne2025')}. Evidence: guideline recommendation.",
 lambda c: f"**Step 3.** If treating: amoxicillin with or without clavulanate first line {c('payne2025')}, for 5 to 10 days {c('rosenfeld2015')}. Evidence: guideline recommendation.",
 lambda c: f"**Step 4.** Worse or not better by 7 days: reassess to confirm the diagnosis, exclude other causes and detect complications {c('rosenfeld2015')}. Evidence: guideline recommendation.",
 lambda c: f"**Step 5.** Children: antibiotics for severe onset or worsening course; antibiotics or 3 more days of observation for persistent illness {c('wald2013')}. Evidence: guideline recommendation.",
]),
('Treatment', [
 lambda c: f"**Antibiotics, modest benefit:** only 5 to 11 more people per 100 are cured faster; NNT 19 for clinically diagnosed disease, and side effects occur in 13 more per 100 (NNH 8) {c('lemiengre2018')}.",
 lambda c: f"**Who benefits more:** cure was more likely with antibiotics when CT showed a fluid level or total opacification (NNT 4) {c('lemiengre2018')}.",
 lambda c: f"**Individual patient data:** 15 patients must be treated for 1 extra cure; longer symptoms do not by themselves justify antibiotics {c('young2008')}.",
 lambda c: f"**Intranasal corticosteroids:** small benefit (risk difference 0.08 at 14 to 21 days), larger at 21 days and with higher doses {c('hayward2012')}.",
 "**Typical regimen (expert practice, not from the cited sources):** amoxicillin 500 mg three times daily or 875 mg twice daily, or amoxicillin-clavulanate 875/125 mg twice daily; high dose (2 g twice daily) for risk of resistance; doxycycline or a respiratory fluoroquinolone for true penicillin allergy. Children: amoxicillin 45 to 90 mg/kg/day.",
 lambda c: f"**IDSA** guidance covers empiric antibiotics and adjuncts for children and adults {c('chow2012')}.",
]),
('Consultations and multidisciplinary care', [
 "**ENT, same day:** any orbital or intracranial sign (standard practice).",
 "**Ophthalmology, infectious disease, neurosurgery:** complications (standard practice).",
 "**Dentistry:** odontogenic source (standard practice).",
]),
('Teaching pearls and practical tips', [
 "**Mnemonic 10-3-5 for bacterial disease** (Otobrain mnemonic, not from the literature): more than 10 days, 3 days of severe fever and pus, or worse after 5 days of improving.",
 lambda c: f"**Pearl:** most adults improve without antibiotics; watchful waiting is guideline-endorsed {c('payne2025')}{c('lemiengre2018')}.",
 lambda c: f"**Pearl:** no single sign justifies antibiotics; even with purulent discharge in the pharynx, 8 patients must be treated for 1 extra cure {c('young2008')}.",
 lambda c: f"**Pitfall:** sinus imaging for an uncomplicated episode {c('rosenfeld2015')}{c('wald2013')}.",
 "**Pitfall:** missing periorbital swelling in a child with a 'cold' (standard teaching).",
]),
('Current research and recent advances', [
 lambda c: f"**2025 AAO-HNS update:** extended watchful waiting to all uncomplicated bacterial cases and changed first line to amoxicillin with or without clavulanate {c('payne2025')}.",
 lambda c: f"**EPOS 2020** adds updated care pathways for acute and chronic disease, including self-care and pharmacists {c('fokkens2020')}.",
 lambda c: f"**Evidence gap:** better tools are needed to pick the few adults who benefit from antibiotics {c('young2008')}{c('lemiengre2018')}.",
]),
('Clinical examples', [
 lambda c: f"**Typical:** a 34-year-old has 12 days of congestion and purulent drainage with maxillary pressure, no fever, no eye signs. Offer watchful waiting with a safety-net prescription or amoxicillin-clavulanate; saline and intranasal steroid for symptoms {c('payne2025')}{c('hayward2012')}. (Composite case.)",
 lambda c: f"**Atypical:** a 9-year-old had a cold that improved, then 2 days later spiked a fever with eyelid swelling. Worsening course with a possible orbital complication: contrast CT and admission {c('wald2013')}. (Composite case.)",
]),
]
build('ars.json', 'acute-rhinosinusitis', 'Acute rhinosinusitis', 'J01.90', 'Symptomatic inflammation of the nose and sinuses lasting up to 4 weeks, usually viral; acute bacterial rhinosinusitis is suspected from duration, severity or a biphasic course.', refs, keys, S)
