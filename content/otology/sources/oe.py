import sys; sys.path.insert(0,'/tmp/w')
from olib import *
refs=[
 P('aaohns2014','24491310','10.1177/0194599813517083','Rosenfeld RM, Schwartz SR, Cannon CR, et al','Clinical practice guideline: acute otitis externa','Otolaryngol Head Neck Surg',2014,'AAO-HNSF clinical practice guideline','Guideline'),
 SP('sp_oe','NBK556055','Medina-Blasini Y, Sharman T','Otitis Externa',2023),
 SP('sp_noe','NBK556138','Hohman MH, Kelley C','Necrotizing (Malignant) Otitis Externa',2023),
 P('kaushik2010','20091565','10.1002/14651858.CD004740.pub2','Kaushik V, Malik T, Saeed SR','Interventions for acute otitis externa','Cochrane Database Syst Rev',2010,'Cochrane review, 19 RCTs (3,382 participants)','1'),
 P('ditraglia2023','37550850','10.1111/coa.14084','Di Traglia R, Tudor-Green B, Muzaffar J, et al','Antibiotics versus non-antibiotic treatments for acute otitis externa: A systematic review and meta-analysis','Clin Otolaryngol',2023,'Systematic review and meta-analysis, 17 RCTs','1'),
 P('lodhi2024','38644734','10.1017/S0022215124000513','Lodhi S, Dodgson K, Dykes M, et al','Diagnostic criteria and core outcome set development for necrotising otitis externa: the COSNOE Delphi consensus study','J Laryngol Otol',2024,'Delphi consensus','5'),
 P('lodhi2023','37767726','10.1017/S0022215123001664','Lodhi S, Timms S, Stapleton E','A systematic review of antimicrobial treatment regimens and their outcomes in necrotising otitis externa','J Laryngol Otol',2024,'Systematic review','3'),
 P('laidlaw2026','41893827','10.3390/tomography12030032','Laidlaw M, Reid M, Rajiv S, et al','Diagnostic Test Accuracy and Semi-Quantitative Metrics of 18F-FDG PET in Assessing Treatment Response in Skull Base Osteomyelitis and Necrotising Otitis Externa: A Systematic Review and Meta-Analysis','Tomography',2026,'Diagnostic meta-analysis, 8 studies','2'),
 P('lee2021','34033120','10.1002/14651858.CD009289.pub2','Lee A, Tysome JR, Saeed SR','Topical azole treatments for otomycosis','Cochrane Database Syst Rev',2021,'Cochrane review, 4 RCTs (559 participants)','1'),
 P('hussain2026','41373129','10.1097/MAO.0000000000004684','Hussain S, Philteos J, Kim H, et al','Management of Otomycosis: A Systematic Review and Meta-analysis of Randomized Controlled Trials','Otol Neurotol',2026,'Meta-analysis, 15 RCTs (2,309 patients)','1'),
]
keys={'aaohns2014','kaushik2010','ditraglia2023','lodhi2024','lodhi2023','laidlaw2026','lee2021','hussain2026'}
S=[
('Epidemiology',[
 lambda c:f"**Lifetime risk:** about 10% of people; 95% of cases are acute; peak age 7 to 14; uncommon under age 2; no sex difference; most cases in summer and humid climates {c('sp_oe')}.",
 lambda c:f"**Risk factors:** swimming (about 5 times the risk), humidity, cotton swabs, earplugs and hearing aids, eczema or psoriasis, narrow canals, cerumen impaction, radiotherapy and immune compromise {c('sp_oe')}.",
 lambda c:f"**Necrotizing otitis externa (NOE):** 0.221 to 1.19 cases per 100,000; mostly men over 60 with diabetes or other immune compromise; rising with an aging, more diabetic population {c('sp_noe')}.",
]),
('Pathophysiology',[
 lambda c:f"**Molecular:** cerumen is acidic and water-repellent; epithelial injury, loss of wax and moisture raise canal pH and let bacteria grow {c('sp_oe')}.",
 lambda c:f"**Microbial:** P aeruginosa and S aureus dominate; often polymicrobial; fungi (Aspergillus, Candida) are uncommon causes {c('sp_oe')}. Diffuse acute disease is almost always bacterial {c('aaohns2014')}.",
 lambda c:f"**Tissue:** in the bony canal, thin skin sits on periosteum, so pain is out of proportion to the findings {c('sp_oe')}.",
 lambda c:f"**Organ (NOE):** in diabetes, small-vessel disease, immune dysfunction and higher cerumen pH let infection cross the fissures of Santorini and the osteocartilaginous junction to the skull base, cranial nerves VII, IX to XII and the venous sinuses {c('sp_noe')}.",
]),
('Presenting findings',[
 lambda c:f"**History:** itch, then pain worse with tragal pressure or pinna traction, otorrhea, fullness and hearing loss {c('sp_oe')}.",
 lambda c:f"**Exam:** red, swollen canal with yellow, white or gray debris; severity graded mild (itch, mild edema), moderate (partial occlusion) or severe (complete occlusion, intense pain, nodes, fever) {c('sp_oe')}.",
 lambda c:f"**Modifying factors:** nonintact drum or tube, diabetes, immune compromise, prior radiotherapy {c('aaohns2014')}.",
 lambda c:f"**Red flags (NOE):** relentless night pain and otorrhea despite drops, granulation tissue at the bony-cartilaginous junction, facial palsy (21% of cases); fever is rare {c('sp_noe')}.",
]),
('Differential diagnosis',[
 lambda c:f"**AOM with perforation:** if unsure, treat both {c('sp_oe')}.",
 lambda c:f"**Otomycosis:** itch, fungal debris or spores {c('sp_oe')}{c('hussain2026')}.",
 lambda c:f"**Contact dermatitis, psoriasis, furunculosis** {c('sp_oe')}.",
 lambda c:f"**Herpes zoster oticus (Ramsay Hunt):** vesicles, facial palsy {c('sp_oe')}.",
 lambda c:f"**TMJ disorder, foreign body, canal carcinoma** {c('sp_oe')}. Carcinoma can coexist with NOE {c('sp_noe')}.",
]),
('Complete workup',[
 lambda c:f"**Clinical diagnosis:** no labs or culture for uncomplicated diffuse disease {c('sp_oe')}{c('aaohns2014')}.",
 lambda c:f"**Culture:** recurrent, resistant or immunocompromised cases {c('sp_oe')}.",
 lambda c:f"**Suspected NOE:** ESR and CRP (also to track response), glucose, culture before antibiotics, and canal biopsy to exclude cancer or cholesteatoma {c('sp_noe')}.",
 lambda c:f"**NOE diagnostic criteria (COSNOE consensus):** canal edema, otorrhea, granulation, pain (often nocturnal), CT and MRI findings, failure of 2 or more weeks of treatment and at least 1 immune risk factor; cancer excluded on histology {c('lodhi2024')}.",
 lambda c:f"**Imaging:** CT shows bony erosion; MRI maps soft tissue, cranial nerve and intracranial spread {c('sp_noe')}. FDG PET for treatment response: pooled sensitivity 95.2%, specificity 89.1% {c('laidlaw2026')}.",
]),
('Clinical decision-making pathway',[
 lambda c:f"**Step 1.** Separate diffuse acute otitis externa from mimics, assess pain and look for host factors {c('aaohns2014')}. Evidence: guideline.",
 lambda c:f"**Step 2.** Uncomplicated: topical drops, analgesia, and aural toilet or a wick if the canal is blocked {c('aaohns2014')}. Evidence: guideline, level 1.",
 lambda c:f"**Step 3.** Known or possible perforation or tube: non-ototoxic drops (quinolone) {c('aaohns2014')}{c('sp_oe')}. Evidence: guideline.",
 lambda c:f"**Step 4.** No response in 48 to 72 hours: confirm the diagnosis, clean the canal, culture, consider fungus {c('aaohns2014')}. Evidence: guideline.",
 lambda c:f"**Step 5.** Spread beyond the canal or high-risk host: systemic antibiotics; suspected NOE: urgent otolaryngology, imaging and biopsy {c('aaohns2014')}{c('sp_noe')}. Evidence: guideline, level 5.",
]),
('Treatment',[
 lambda c:f"**Analgesia:** acetaminophen or an NSAID; short opioid course only for severe pain (strong recommendation) {c('aaohns2014')}{c('sp_oe')}.",
 lambda c:f"**Topical drops:** antibiotic-steroid drops beat placebo (OR 11); no clinically meaningful difference between topical agents; acetic acid alone was less effective at 2 and 3 weeks {c('kaushik2010')}. Evidence: level 1.",
 lambda c:f"**Non-antibiotic drops:** antiseptic, steroid and antibiotic monotherapies had similar cure rates {c('ditraglia2023')}. Evidence: level 1.",
 lambda c:f"**Doses:** ofloxacin 5 drops twice daily; ciprofloxacin-hydrocortisone 3 drops twice daily; neomycin-polymyxin B-hydrocortisone 3 to 4 drops 4 times daily (intact drum only); 65% to 90% resolve in 7 to 10 days {c('sp_oe')}.",
 lambda c:f"**No oral antibiotics** for uncomplicated disease (strong recommendation) {c('aaohns2014')}.",
 lambda c:f"**Otomycosis:** topical azoles (clotrimazole most used); pooled eradication 73.6% across topical therapies {c('hussain2026')}; azole comparisons are very uncertain {c('lee2021')}.",
 lambda c:f"**NOE:** systemic antipseudomonal therapy, usually a fluoroquinolone, with tight glucose control and debridement; surgery for sequestrum or abscess {c('sp_noe')}. Most published patients got inpatient IV fluoroquinolone; no data link regimen to outcome {c('lodhi2023')}.",
]),
('Consultations and multidisciplinary care',[
 lambda c:f"**Otolaryngology:** complete canal occlusion, no response by 72 hours, suspected NOE {c('sp_oe')}.",
 lambda c:f"**NOE team:** infectious disease, endocrinology (glucose), radiology and nuclear medicine, sometimes neurosurgery {c('sp_noe')}{c('lodhi2024')}.",
]),
('Teaching pearls and practical tips',[
 "**Mnemonic WICK** (Otobrain mnemonic, not from the literature): Wash out (aural toilet), Insert a wick if swollen shut, Choose quinolone if the drum may be open, Keep oral antibiotics for spread or high-risk hosts.",
 lambda c:f"**Pearl:** drops fail most often because they do not reach the canal; teach the patient and clean or wick the ear {c('aaohns2014')}.",
 lambda c:f"**Pearl:** granulation at the bony-cartilaginous junction in an older diabetic patient is NOE until proven otherwise {c('sp_noe')}.",
 lambda c:f"**Pitfall:** aminoglycoside drops through an unseen perforation {c('aaohns2014')}{c('sp_oe')}.",
 lambda c:f"**Pitfall:** stopping NOE treatment because the pain is gone; follow ESR or CRP {c('sp_noe')}.",
]),
('Current research and recent advances',[
 lambda c:f"**NOE standards:** consensus diagnostic criteria and a core outcome set to make studies comparable {c('lodhi2024')}.",
 lambda c:f"**PET for response:** FDG PET is good at ruling out persisting infection (negative likelihood ratio 0.05) {c('laidlaw2026')}.",
 lambda c:f"**Antibiotic stewardship:** antiseptic and steroid drops work as well as antibiotic drops {c('ditraglia2023')}.",
 lambda c:f"**Evidence gap:** NOE treatment duration and regimen lack prospective trials; AOE trials are low quality and no trial tested ear cleaning {c('lodhi2023')}{c('kaushik2010')}.",
]),
('Clinical examples',[
 lambda c:f"**Typical:** a 12-year-old swimmer has 2 days of ear pain worse when the tragus is pressed; the canal is red and swollen with debris and the drum is not seen. She gets ofloxacin drops, a wick and ibuprofen {c('sp_oe')}{c('aaohns2014')}. (Composite case.)",
 lambda c:f"**Atypical:** a 74-year-old man with poorly controlled diabetes has 6 weeks of night pain despite drops, canal floor granulations and new facial weakness. ESR is high; CT shows skull base erosion; biopsy excludes cancer. He starts IV antipseudomonal antibiotics {c('sp_noe')}{c('lodhi2024')}. (Composite case.)",
]),
]
build('otitis_externa.json','otitis-externa','Otitis externa','H60.9','Diffuse inflammation of the external ear canal, usually bacterial (P aeruginosa, S aureus), with pain on tragal pressure; necrotizing otitis externa is its skull-base extension in immunocompromised patients.',refs,keys,S)
