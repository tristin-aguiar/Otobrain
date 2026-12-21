import sys, os; sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from hnlib import *
refs = [
 P('kim2024', '38905553', 'Rapid evidence review', '5'),
 P('moore2023', '37582587', 'Narrative evidence-based review', '5'),
 M('brook2003', '12544218', '10.1097/00001665-200301000-00006', 'Brook I', 'Acute bacterial suppurative parotitis: microbiology and management', 'J Craniofac Surg', 2003, 'Narrative review', '5'),
 M('kim2022', '35043982', '10.1002/lary.30020', 'Kim DH, Kang JM, Kim SW, et al', 'Utility of Ultrasonography for Diagnosis of Salivary Gland Sialolithiasis: A Meta-Analysis', 'Laryngoscope', 2022, 'Diagnostic meta-analysis, 10 studies (1,393 patients)', '2'),
 P('beumer2024', '37486613', 'Systematic review and meta-analysis, 91 studies (8,218 patients)', '3'),
 P('galdermans2020', '32162129', 'Systematic review, 13 studies (1,285 patients)', '4'),
 P('ramakrishna2015', '25393103', 'Systematic review and meta-analysis, 7 studies', '3'),
 P('garavello2018', '30055724', 'Systematic review, 24 studies', '3'),
 P('wood2021', '33421670', 'Narrative review with algorithm', '5'),
 M('shiboski2017', '27785888', '10.1002/art.39859', 'Shiboski CH, Shiboski SC, Seror R, et al', "2016 American College of Rheumatology/European League Against Rheumatism Classification Criteria for Primary Sjögren's Syndrome", 'Arthritis Rheumatol', 2017, 'ACR/EULAR classification criteria, validated in 3 cohorts', 'Guideline'),
 P('ramsubeik2020', '33281953', 'Diagnostic meta-analysis, 54 studies (6,087 patients)', '2'),
 M('wallace2020', '31793250', '10.1002/art.41120', 'Wallace ZS, Naden RP, Chari S, et al', 'The 2019 American College of Rheumatology/European League Against Rheumatism Classification Criteria for IgG4-Related Disease', 'Arthritis Rheumatol', 2020, 'ACR/EULAR classification criteria, 1,879 subjects', 'Guideline'),
 P('skillington2021', '34024478', 'Narrative review', '5'),
]
keys = {'kim2024', 'moore2023', 'brook2003', 'kim2022', 'beumer2024', 'ramakrishna2015', 'shiboski2017', 'ramsubeik2020', 'wallace2020', 'skillington2021'}
S = [
('Epidemiology', [
 lambda c: f"**Stones:** sialolithiasis causes up to 50% of salivary gland disorders, and more than 80% of salivary stones form in the submandibular gland {c('kim2024')}.",
 lambda c: f"**Bacterial sialadenitis:** the parotid is the gland most often infected {c('brook2003')}; risk rises with dehydration, malnutrition, medications and chronic illness {c('kim2024')}.",
 lambda c: f"**Children:** mumps is the leading viral cause worldwide and juvenile recurrent parotitis (JRP) the leading cause in vaccinated populations {c('kim2024')}; JRP is the second most common salivary disease of childhood {c('wood2021')}.",
 lambda c: f"**Autoimmune:** IgG4-related disease involves the salivary glands among its most common sites {c('skillington2021')}; Sjögren disease is the main autoimmune cause of chronic gland swelling and dryness {c('shiboski2017')}.",
]),
('Pathophysiology', [
 lambda c: f"**Molecular and cellular:** IgG4-related disease is an immune-mediated lymphoplasmacytic infiltrate that ends in fibrosis {c('skillington2021')}; Sjögren disease is defined histologically by focal lymphocytic sialadenitis (focus score of at least 1 per 4 mm²) {c('shiboski2017')}.",
 lambda c: f"**Gland level:** parotid saliva is serous and less protective, so the parotid is prone to infection; submandibular saliva is mucinous and rich in calcium and phosphate, and its long duct drains uphill, so stones form there {c('kim2024')}.",
 lambda c: f"**Stasis:** reduced flow (dehydration, anticholinergic drugs, illness) lets oral bacteria ascend the duct, causing acute suppurative sialadenitis; obstruction by stone, stricture or mucus plug causes recurrent painful swelling {c('kim2024')}{c('brook2003')}.",
 lambda c: f"**Microbiology:** Staphylococcus aureus and anaerobes (Prevotella, Porphyromonas, Fusobacterium, Peptostreptococcus) dominate; gram-negative bacilli are common in hospitalized patients {c('brook2003')}.",
]),
('Presenting findings', [
 lambda c: f"**Acute suppurative:** rapid painful swelling, tenderness and pus at Stensen or Wharton duct on gland massage {c('kim2024')}{c('moore2023')}.",
 lambda c: f"**Obstructive:** meal-related (prandial) swelling and pain that settles over hours {c('kim2024')}.",
 lambda c: f"**JRP:** recurrent unilateral or bilateral parotid swelling with pain and fever, up to 30 episodes a year, usually resolving by puberty {c('wood2021')}.",
 lambda c: f"**Autoimmune:** subacute firm submandibular or parotid enlargement (IgG4) {c('skillington2021')}; dry eyes and mouth with anti-SSA/Ro antibodies (Sjögren) {c('shiboski2017')}.",
 lambda c: f"**Red flags (urgent referral):** abscess, airway compromise, facial weakness, or a mass fixed to deep tissue {c('moore2023')}.",
]),
('Differential diagnosis', [
 lambda c: f"**Neoplasm:** a firm persistent mass, especially with facial weakness, is a tumor until proven otherwise {c('moore2023')}{c('kim2024')}.",
 lambda c: f"**Sialadenosis:** painless, chronic, bilateral enlargement from systemic disease, not inflammation {c('kim2024')}.",
 lambda c: f"**Mimics of IgG4 disease:** lymphoma, Sjögren disease, sarcoidosis and infection; IgG4-related disease is frequently misdiagnosed {c('skillington2021')}{c('wallace2020')}.",
 lambda c: f"**Children with recurrent parotitis:** exclude immunodeficiency and other disease before labeling JRP {c('wood2021')}.",
]),
('Complete workup', [
 lambda c: f"**Ultrasound first:** detects salivary stones with pooled sensitivity 0.90 and specificity 0.97 {c('kim2022')}; negative predictive value is lower in the submandibular gland (0.67) than the parotid (0.94), so a negative scan does not exclude a submandibular stone {c('kim2022')}.",
 lambda c: f"**CT with contrast:** for suspected abscess, deep extension, or a toxic patient {c('moore2023')}; CT or MR sialography when ultrasound is unclear {c('kim2024')}.",
 lambda c: f"**Pus culture** from the duct orifice or abscess guides antibiotics {c('brook2003')}.",
 lambda c: f"**Sjögren:** ACR/EULAR 2016 criteria score anti-SSA/Ro and focal lymphocytic sialadenitis 3 points each; ocular staining, Schirmer of 5 mm or less in 5 minutes, and unstimulated flow of 0.1 mL/min or less 1 point each; a score of 4 or more classifies (sensitivity 96%, specificity 95%) {c('shiboski2017')}.",
 lambda c: f"**Salivary ultrasound in Sjögren:** pooled sensitivity 80% and specificity 90% {c('ramsubeik2020')}.",
 lambda c: f"**IgG4-related disease:** ACR/EULAR 2019 criteria (organ involvement, 32 exclusions, weighted inclusion; threshold 20 points) had specificity 97.8% to 99.2% and sensitivity 82.0% to 85.5% {c('wallace2020')}; serum IgG4 and tissue biopsy support the diagnosis {c('skillington2021')}.",
]),
('Clinical decision-making pathway', [
 lambda c: f"**Step 1.** Red flags (abscess, airway, facial palsy, fixed mass): same-day ENT or emergency care {c('moore2023')}. Evidence: expert review.",
 lambda c: f"**Step 2.** Acute suppurative sialadenitis: hydration, antibiotics, massage and sialagogues; drain any abscess {c('kim2024')}{c('brook2003')}. Evidence: level 5.",
 lambda c: f"**Step 3.** Recurrent prandial swelling: ultrasound for stone or stricture, then sialendoscopy if conservative care fails {c('kim2022')}{c('beumer2024')}. Evidence: level 2 to 3.",
 lambda c: f"**Step 4.** Child with recurrent parotitis: exclude other disease, then consider sialendoscopy for frequent episodes {c('wood2021')}{c('ramakrishna2015')}. Evidence: level 3 to 4.",
 lambda c: f"**Step 5.** Bilateral chronic enlargement or dryness: test for Sjögren and IgG4-related disease and refer to rheumatology {c('shiboski2017')}{c('wallace2020')}. Evidence: classification criteria.",
]),
('Treatment', [
 lambda c: f"**Conservative care for all:** hydration, warm compresses, gland massage, sialagogues, oral hygiene and review of drying medications {c('kim2024')}.",
 lambda c: f"**Antibiotics:** parenteral therapy covering S aureus and oral anaerobes for suppurative parotitis, tailored to culture; surgical drainage once an abscess forms {c('brook2003')}.",
 "**Typical regimen (expert practice, not from the cited sources):** ampicillin-sulbactam 3 g IV every 6 hours or amoxicillin-clavulanate 875/125 mg orally twice daily; add vancomycin if MRSA is suspected; clindamycin for penicillin allergy.",
 lambda c: f"**Sialendoscopy:** pooled success 80.9% overall; 89.6% for stones, 56.3% for stenoses, 67.0% for JRP and 45.8% for radioiodine sialadenitis; gland removal was needed in 0% to 14% {c('beumer2024')}.",
 lambda c: f"**Parotid stones:** sialendoscopy with or without lithotripsy succeeded in a mean 88.7% of 1,285 patients with no major complications {c('galdermans2020')}.",
 lambda c: f"**JRP:** sialendoscopy gave no further episodes in 73% of patients {c('ramakrishna2015')}; however, in the only two controlled studies, controls improved similarly {c('garavello2018')}.",
 lambda c: f"**IgG4-related sialadenitis:** most cases respond quickly to systemic glucocorticoids {c('skillington2021')}.",
 lambda c: f"**Sialadenectomy:** reserved for failed gland-sparing treatment {c('beumer2024')}{c('kim2024')}.",
]),
('Consultations and multidisciplinary care', [
 lambda c: f"**Rheumatology:** Sjögren and IgG4-related disease {c('shiboski2017')}{c('skillington2021')}.",
 lambda c: f"**Radiology:** ultrasound, CT and sialography {c('kim2022')}{c('kim2024')}.",
 lambda c: f"**Pediatrics or immunology:** recurrent parotitis in children {c('wood2021')}.",
 lambda c: f"**Primary care:** hydration, medication review and early referral {c('moore2023')}.",
]),
('Teaching pearls and practical tips', [
 "**Mnemonic SALIVA** (Otobrain mnemonic, not from the literature): Stasis and Stones, Ascending bacteria, Look for pus at the duct, Imaging with ultrasound first, Very young (JRP) or Very dry (Sjögren), Autoimmune IgG4.",
 lambda c: f"**Pearl:** submandibular for stones, parotid for infection {c('kim2024')}.",
 lambda c: f"**Pearl:** a negative ultrasound does not rule out a submandibular stone {c('kim2022')}.",
 lambda c: f"**Pitfall:** calling a firm, persistent, bilateral submandibular swelling chronic sialadenitis without testing for IgG4-related disease {c('skillington2021')}.",
 lambda c: f"**Pitfall:** treating a parotid mass with facial weakness as infection {c('moore2023')}.",
]),
('Current research and recent advances', [
 lambda c: f"**Sialendoscopy outcomes:** success rates have stayed stable over the last 9 years; most studies carry medium or high risk of bias {c('beumer2024')}.",
 lambda c: f"**Salivary ultrasound** may become a formal criterion for Sjögren disease {c('ramsubeik2020')}.",
 lambda c: f"**Evidence gap:** no adequately powered trial supports any JRP treatment; definitions of JRP vary between studies {c('garavello2018')}.",
 "**Evidence gap:** antibiotic choice and duration for acute suppurative sialadenitis rest on case series and expert opinion.",
]),
('Clinical examples', [
 lambda c: f"**Typical:** a 78-year-old dehydrated after hip surgery has a hot, tender left parotid with pus at Stensen duct. Culture, IV fluids, antibiotics, massage and sialagogues; ultrasound to exclude abscess {c('brook2003')}{c('kim2024')}. (Composite case.)",
 lambda c: f"**Atypical:** a 60-year-old man has 6 months of painless, firm, bilateral submandibular swelling and a history of pancreatitis. Raised serum IgG4 and a biopsy confirm IgG4-related sialadenitis, which settles on prednisone {c('skillington2021')}{c('wallace2020')}. (Composite case.)",
]),
]
build('sialadenitis.json', 'inflammatory-salivary-gland-disorders', 'Inflammatory disorders of the salivary glands', 'K11.20', 'Infectious, obstructive and autoimmune inflammation of the parotid, submandibular and sublingual glands, including suppurative sialadenitis, sialolithiasis, juvenile recurrent parotitis, Sjögren disease and IgG4-related sialadenitis.', refs, keys, S, subsite=7)
