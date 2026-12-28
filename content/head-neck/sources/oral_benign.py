import sys, os; sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from hnlib import *
refs = [
 P('lakkam2020', '32508452', 'Retrospective series, 2,849 biopsies (449 reactive lesions)', '4'),
 P('lafuente2020', '31898368', 'Case series (56) and systematic review (282 cases)', '4'),
 P('dispirito2023', '36831439', 'Systematic review, 60 studies (pediatric HPV lesions)', '4'),
 P('li2022', '34511341', 'Institutional series (1,039 PAs) and literature review', '4'),
 P('hellquist2019', '31209701', 'Systematic literature review', '4'),
 P('leaute2015', '25693013', 'Phase 2/3 RCT, 460 infants', '2'),
 P('dany2019', '31584779', 'Systematic review of case reports, series and single-arm trials', '4'),
 P('asnaashari2023', '38028885', 'Systematic review, 37 studies', '4'),
 P('nguyen2026', '41841403', 'Systematic review, 71 studies (809 patients)', '4'),
 P('souza2025', '40921455', 'Network meta-analysis, 18 nonrandomized studies', '3'),
 P('lucas2021', '33296834', 'Systematic review, 85 infants', '4'),
 P('walsh2021', '34282854', 'Cochrane diagnostic review, 63 studies', '1'),
]
keys = {'lakkam2020', 'lafuente2020', 'dispirito2023', 'li2022', 'leaute2015', 'asnaashari2023', 'nguyen2026', 'souza2025', 'lucas2021', 'walsh2021'}
S = [
('Epidemiology', [
 lambda c: f"**Reactive overgrowths are most common:** 15% of 2,849 oral biopsies; irritation fibroma (focal fibrous hyperplasia) 62% and pyogenic granuloma 20% of these; peak age 21 to 40, more women, buccal mucosa most often {c('lakkam2020')}.",
 lambda c: f"**Granular cell tumor:** uncommon, usually a single painless tongue nodule in adult women {c('lafuente2020')}.",
 lambda c: f"**HPV lesions in children:** verruca vulgaris, squamous papilloma and condyloma (47.26%) and focal epithelial hyperplasia (51.37%); mean onset age 8.5 years {c('dispirito2023')}.",
 lambda c: f"**Minor salivary pleomorphic adenoma:** palate most common; outside palate, upper lip and buccal mucosa lead {c('li2022')}.",
]),
('Pathophysiology', [
 lambda c: f"**Reactive:** chronic irritation or trauma drives fibroma, pyogenic granuloma, peripheral ossifying fibroma and peripheral giant cell granuloma {c('lakkam2020')}.",
 lambda c: f"**Pyogenic granuloma:** a lobular capillary proliferation that expresses beta-adrenergic receptors, like infantile hemangioma {c('dany2019')}.",
 lambda c: f"**Granular cell tumor:** Schwann cell origin; overlying pseudoepitheliomatous hyperplasia (about one third) can mimic SCC on a shallow biopsy {c('lafuente2020')}.",
 lambda c: f"**Papillomas:** HPV 6 and 11 (and 13 and 32 in focal epithelial hyperplasia) {c('dispirito2023')}.",
 lambda c: f"**Infantile hemangioma:** proliferates in the first months then involutes; beta blockade shrinks it {c('leaute2015')}.",
]),
('Presenting findings', [
 "**Irritation fibroma (standard teaching):** firm, smooth, pink, painless nodule on the bite line, lip or tongue.",
 "**Pyogenic granuloma:** red, friable, bleeding, often on the gingiva; 'pregnancy tumor' in pregnancy (standard teaching).",
 "**Papilloma:** pedunculated, cauliflower or finger-like white lesion, often on the palate or tongue (standard teaching).",
 "**Mucocele and ranula:** bluish, fluctuant swelling of the lower lip (mucocele) or floor of mouth (ranula); plunging ranula presents as a soft neck mass (standard teaching).",
 "**Tori (standard teaching):** bony, hard, midline palate or lingual mandible; normal mucosa; no workup needed.",
 "**Red flags:** induration, ulceration, fixation, rapid growth, numbness, or a lesion that does not resolve after removing the irritant.",
]),
('Differential diagnosis', [
 lambda c: f"**SCC and verrucous carcinoma:** biopsy any persistent or atypical lesion; no adjunct test replaces biopsy {c('walsh2021')}.",
 lambda c: f"**Minor salivary gland tumors** (PA vs carcinoma) for firm submucosal palatal or lip masses {c('li2022')}{c('hellquist2019')}.",
 "**Vascular malformations, lipoma, neurofibroma, schwannoma, lymphangioma, dermoid** (standard teaching).",
]),
('Complete workup', [
 lambda c: f"**Excisional biopsy** for small lesions; incisional for large or suspicious ones; histology is the reference standard {c('walsh2021')}.",
 lambda c: f"**Granular cell tumor:** take a deep enough specimen to separate pseudoepitheliomatous hyperplasia from carcinoma {c('lafuente2020')}.",
 lambda c: f"**Imaging:** MRI or ultrasound for deep, vascular, plunging or congenital floor of mouth masses; imaging matched final pathology in only 59% of congenital floor of mouth masses {c('lucas2021')}.",
 "**Vascular lesions:** Doppler ultrasound or MRI to separate hemangioma from venous or lymphatic malformation (standard practice).",
]),
('Clinical decision-making pathway', [
 lambda c: f"**Step 1.** Remove irritants (sharp tooth, denture, biting habit) and review in 2 weeks; biopsy anything that persists {c('lakkam2020')}{c('walsh2021')}. Evidence: level 4.",
 lambda c: f"**Step 2.** Small benign-appearing nodule: excisional biopsy (scalpel or CO2 laser) {c('asnaashari2023')}. Evidence: level 4.",
 lambda c: f"**Step 3.** Palatal submucosal mass: biopsy for salivary neoplasm, then wide local excision {c('li2022')}. Evidence: level 4.",
 lambda c: f"**Step 4.** Ranula: remove the ipsilateral sublingual gland {c('nguyen2026')}. Evidence: level 4.",
 lambda c: f"**Step 5.** Problematic infantile hemangioma: oral propranolol {c('leaute2015')}. Evidence: level 2.",
]),
('Treatment', [
 lambda c: f"**Reactive lesions:** surgical excision with removal of the irritant; recurrence is infrequent {c('lakkam2020')}.",
 lambda c: f"**CO2 laser:** effective for fibroepithelial lesions, pyogenic granuloma and mucoceles with fewer intra- and postoperative complications {c('asnaashari2023')}.",
 lambda c: f"**Pyogenic granuloma:** excision with the base; topical timolol is reported in case series {c('dany2019')}.",
 lambda c: f"**Ranula:** excision with sublingual gland removal had recurrence under 10%; marsupialization or excision without the gland 15% to 30%; bleomycin 3% to 10%; OK-432 over 50% {c('nguyen2026')}; network meta-analysis found no clearly superior option, with very low certainty {c('souza2025')}.",
 lambda c: f"**Congenital floor of mouth masses:** surgical excision recurred in 8.8% vs 80% for marsupialization {c('lucas2021')}.",
 lambda c: f"**Infantile hemangioma:** propranolol 3 mg/kg/day for 6 months succeeded in 60% vs 4% with placebo; 10% needed retreatment {c('leaute2015')}.",
 lambda c: f"**Minor salivary PA:** complete excision; recurrence and malignant change were extremely rare at unusual intraoral sites {c('li2022')}.",
]),
('Consultations and multidisciplinary care', [
 "**Dentistry** for irritants, dentures and tori before prostheses; **oral pathology** for diagnosis (standard practice).",
 lambda c: f"**Pediatric dermatology or vascular anomalies clinic** for hemangiomas and malformations {c('leaute2015')}.",
 "**Obstetrics** when a pyogenic granuloma occurs in pregnancy (often regresses after delivery) (standard teaching).",
]),
('Teaching pearls and practical tips', [
 "**Mnemonic FROGS** (Otobrain mnemonic, not from the literature): Fibroma most common, Remove the irritant, Observe 2 weeks then biopsy, Granular cell tumor can mimic cancer, Sublingual gland out for ranula.",
 lambda c: f"**Pearl:** irritation fibroma is the commonest oral soft tissue mass {c('lakkam2020')}.",
 lambda c: f"**Pearl:** a ranula is a sublingual gland problem; remove the gland {c('nguyen2026')}.",
 lambda c: f"**Pitfall:** a shallow biopsy of granular cell tumor read as SCC because of pseudoepitheliomatous hyperplasia {c('lafuente2020')}.",
 lambda c: f"**Pitfall:** relying on imaging alone for an infant's floor of mouth mass {c('lucas2021')}.",
]),
('Current research and recent advances', [
 lambda c: f"**Topical beta blockers** for pyogenic granuloma {c('dany2019')}.",
 lambda c: f"**Bleomycin sclerotherapy** for ranula as a gland-sparing option {c('nguyen2026')}.",
 lambda c: f"**Evidence gap:** no RCTs for ranula or reactive lesion treatment; data are case series {c('souza2025')}{c('nguyen2026')}.",
]),
('Clinical examples', [
 lambda c: f"**Typical:** a 35-year-old has a 6 mm firm, smooth nodule on the left buccal mucosa at the bite line. Excisional biopsy: irritation fibroma; night guard for cheek biting {c('lakkam2020')}. (Composite case.)",
 lambda c: f"**Atypical:** a 28-year-old woman has a painless firm nodule on the dorsal tongue. Superficial biopsy suggests well-differentiated SCC; deeper excision shows granular cell tumor with pseudoepitheliomatous hyperplasia {c('lafuente2020')}. (Composite case.)",
]),
]
build('oral_benign.json', 'benign-oral-cavity-tumors', 'Benign tumors of the oral cavity', 'D10.30', 'Benign masses of the lips, tongue, gingiva, buccal mucosa, floor of mouth and palate, mostly reactive (fibroma, pyogenic granuloma), plus papilloma, granular cell tumor, minor salivary pleomorphic adenoma, vascular lesions, ranula and tori.', refs, keys, S, subsite=3)
