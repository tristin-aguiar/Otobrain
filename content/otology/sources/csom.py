import sys; sys.path.insert(0,'/tmp/w')
from olib import *
refs=[
 SP('sp_csom','NBK554592','Jeyakumar A, Sutton AE','Chronic Suppurative Otitis',2026),
 P('brennan2025','40484407','10.1002/14651858.CD013051.pub3','Brennan-Jones CG, Head K, Chong LY, et al','Topical antibiotics for chronic suppurative otitis media','Cochrane Database Syst Rev',2025,'Cochrane review, 18 RCTs (1,783 participants)','1'),
 P('chong2025t','40484402','10.1002/14651858.CD013053.pub3','Chong LY, Head K, Webster KE, et al','Topical versus systemic antibiotics for chronic suppurative otitis media','Cochrane Database Syst Rev',2025,'Cochrane review, 6 RCTs (445 participants)','1'),
 P('chong2025s','40484405','10.1002/14651858.CD013052.pub3','Chong LY, Head K, Webster KE, et al','Systemic antibiotics for chronic suppurative otitis media','Cochrane Database Syst Rev',2025,'Cochrane review, 21 RCTs (2,525 participants)','1'),
 P('head2025a','40484403','10.1002/14651858.CD013055.pub3','Head K, Chong LY, Bhutta MF, et al','Topical antiseptics for chronic suppurative otitis media','Cochrane Database Syst Rev',2025,'Cochrane review, 6 RCTs','1'),
 P('cochrane2025ab','40484400','10.1002/14651858.CD013056.pub3','Head K, Chong LY, Bhutta MF, et al','Antibiotics versus topical antiseptics for chronic suppurative otitis media','Cochrane Database Syst Rev',2025,'Cochrane review, 15 RCTs (2,371 participants)','1'),
 P('brennan2025s','40484406','10.1002/14651858.CD013054.pub3','Brennan-Jones CG, Head K, Chong LY, et al','Topical antibiotics with steroids for chronic suppurative otitis media','Cochrane Database Syst Rev',2025,'Cochrane review, 19 RCTs (at least 2,044 participants)','1'),
 P('onifade2025','40178730','10.1007/s44197-025-00396-9','Onifade A, Katolo HW, Mookerjee S, et al','Epidemiology of Chronic Suppurative Otitis Media: Systematic Review To Estimate Global Prevalence','J Epidemiol Glob Health',2025,'Systematic review, 29 cross-sectional studies','2'),
 P('monasta2012','22558393','10.1371/journal.pone.0036226','Monasta L, Ronfani L, Marchetti F, et al','Burden of disease caused by otitis media: systematic review and global estimates','PLoS One',2012,'Systematic review, 114 papers','3'),
 P('jalali2017','27933630','10.1002/lary.26451','Jalali MM, Motasaddi M, Kouhi A, et al','Comparison of cartilage with temporalis fascia tympanoplasty: A meta-analysis of comparative studies','Laryngoscope',2017,'Meta-analysis, 37 studies (3,606 patients)','2'),
 P('gkrinia2024','38415937','10.1002/lary.31365','Gkrinia E, Ntziovara AM, Brotis AG, et al','Endoscopic Versus Microscopic Tympanoplasty: A Systematic Review and Metanalysis','Laryngoscope',2024,'Meta-analysis, 33 studies (2,646 patients)','2'),
 P('lingam2017','28195998','10.1097/MAO.0000000000001353','Lingam RK, Bassett P','A Meta-Analysis on the Diagnostic Performance of Non-Echoplanar Diffusion-Weighted Imaging in Detecting Middle Ear Cholesteatoma: 10 Years On','Otol Neurotol',2017,'Diagnostic meta-analysis, 26 studies (1,152 episodes)','2'),
]
keys={'brennan2025','chong2025t','chong2025s','head2025a','cochrane2025ab','onifade2025','jalali2017','gkrinia2024','lingam2017'}
S=[
('Epidemiology',[
 lambda c:f"**Global prevalence:** pooled estimate 3.8%, about 297 million people; 85% live in low- and middle-income countries, 21.5% have bilateral disease and 62% (184 million) have disabling hearing loss {c('onifade2025')}.",
 lambda c:f"**Incidence:** 4.76 new cases per 1,000 people a year, about 31 million cases, 22.6% in children under 5 {c('monasta2012')}.",
 lambda c:f"**By setting:** about 1% to 3% in high-income countries; a leading cause of preventable hearing loss {c('sp_csom')}.",
 lambda c:f"**Risk factors:** recurrent or undertreated AOM, overcrowding, malnutrition, smoke exposure, cleft palate, Down syndrome, immune deficiency and a parent with CSOM; higher rates in Indigenous populations including American Indian and Inuit children; no sex difference {c('sp_csom')}.",
]),
('Pathophysiology',[
 lambda c:f"**Molecular and microbial:** usually polymicrobial (P aeruginosa, S aureus, Proteus, Klebsiella, anaerobes, sometimes fungi); biofilms protect bacteria from host defenses and antibiotics {c('sp_csom')}.",
 lambda c:f"**Cellular:** T cell mediated granulation tissue, squamous metaplasia of the ciliated mucosa, goblet cell hyperplasia and lymphoplasmacytic infiltrate with fibrosis {c('sp_csom')}.",
 lambda c:f"**Tissue:** a persistent perforation lets canal bacteria and water reach the middle ear; Eustachian tube dysfunction keeps the mucosa edematous and stops healing {c('sp_csom')}.",
 lambda c:f"**Organ:** enzymes and inflammation erode the ossicles (conductive loss); spread to the mastoid, labyrinth or skull base causes mastoiditis, sensorineural loss or intracranial infection {c('sp_csom')}.",
 lambda c:f"**Types:** tubotympanic (central perforation, low complication risk) vs atticoantral (attic and posterosuperior, linked to cholesteatoma, \"danger\" type) {c('sp_csom')}.",
]),
('Presenting findings',[
 lambda c:f"**History:** painless, often foul otorrhea, classically lasting more than 6 weeks, worse after water exposure; progressive hearing loss; in children, speech delay or inattention {c('sp_csom')}.",
 lambda c:f"**Exam:** perforation (central or marginal) with mucopus, edematous mucosa, granulation tissue or an aural polyp; Rinne negative and Weber to the affected ear {c('sp_csom')}.",
 lambda c:f"**Red flags:** severe pain, headache, vertigo or nystagmus, facial weakness, postauricular swelling, fever, neck stiffness, bleeding or a marginal or attic perforation (cholesteatoma) {c('sp_csom')}.",
]),
('Differential diagnosis',[
 lambda c:f"**Cholesteatoma:** keratin debris, attic or marginal defect; needs surgery {c('sp_csom')}.",
 lambda c:f"**Otitis externa, including necrotizing otitis externa:** intact drum; diabetic or immunocompromised patient with severe pain or cranial neuropathy {c('sp_csom')}.",
 lambda c:f"**AOM with perforation:** sudden onset, self-limited {c('sp_csom')}.",
 lambda c:f"**Tuberculous otitis, granulomatosis with polyangiitis, sarcoidosis:** multiple perforations, pale granulations, hearing loss out of proportion {c('sp_csom')}.",
 lambda c:f"**Squamous cell carcinoma:** bleeding, friable tissue, pain, refractory disease; biopsy {c('sp_csom')}.",
 lambda c:f"**Foreign body:** unilateral otorrhea in a child {c('sp_csom')}.",
]),
('Complete workup',[
 lambda c:f"**Otomicroscopy after suction:** confirms perforation and looks for cholesteatoma; diagnosis is clinical {c('sp_csom')}.",
 lambda c:f"**Culture:** for refractory, recurrent or complicated disease {c('sp_csom')}.",
 lambda c:f"**Audiometry:** pure-tone audiometry in every patient; tympanometry is flat with large volume {c('sp_csom')}.",
 lambda c:f"**HRCT temporal bone:** for surgical planning or suspected complications (ossicular erosion, tegmen, mastoid) {c('sp_csom')}.",
 lambda c:f"**MRI with non-EPI DWI:** for suspected cholesteatoma or intracranial spread; pooled sensitivity 91% and specificity 92% for cholesteatoma {c('lingam2017')}{c('sp_csom')}.",
 lambda c:f"**Labs:** CBC and inflammatory markers only for suspected complications {c('sp_csom')}.",
]),
('Clinical decision-making pathway',[
 lambda c:f"**Step 1.** Clean the ear and look for cholesteatoma or complications; if present, image and refer {c('sp_csom')}. Evidence: level 5.",
 lambda c:f"**Step 2.** Uncomplicated CSOM: aural toilet plus topical quinolone drops {c('brennan2025')}{c('chong2025t')}. Evidence: level 1, low certainty.",
 lambda c:f"**Step 3.** Still draining at 2 to 4 weeks: culture, repeat microscopic cleaning, treat granulation tissue, review adherence {c('sp_csom')}. Evidence: level 5.",
 lambda c:f"**Step 4.** Systemic antibiotics only for complications or failure of topical therapy {c('sp_csom')}{c('chong2025s')}. Evidence: level 1 to 5.",
 lambda c:f"**Step 5.** Persistent otorrhea after 4 to 6 weeks of treatment, a nonhealing perforation, cholesteatoma or conductive loss: tympanoplasty with or without mastoidectomy {c('sp_csom')}. Evidence: level 5.",
]),
('Treatment',[
 lambda c:f"**Topical quinolone vs placebo (with aural toilet):** 84% vs 12% dry at 1 to 2 weeks (RR 6.74), from 1 small trial {c('brennan2025')}. Evidence: level 1, very low certainty.",
 lambda c:f"**Topical vs oral ciprofloxacin:** topical drops dried more ears at 1 to 2 weeks (RR 1.50) {c('chong2025t')}. Evidence: level 1, low certainty.",
 lambda c:f"**Adding oral ciprofloxacin to drops:** little or no added benefit (RR 1.05) {c('chong2025s')}. Evidence: level 1, low certainty.",
 lambda c:f"**Quinolone vs boric acid drops:** quinolones likely dry more ears at 2 weeks (RR 1.86; NNT 4) {c('cochrane2025ab')}. Evidence: level 1, moderate certainty.",
 lambda c:f"**Antiseptics (acetic acid, boric acid, povidone-iodine):** an option where antibiotics are unavailable; effect very uncertain {c('head2025a')}{c('sp_csom')}.",
 lambda c:f"**Aminoglycoside drops:** cheaper but ototoxic through a perforation; avoid when a quinolone is available {c('sp_csom')}.",
 lambda c:f"**Steroid combinations:** commonly used, but the added value of a steroid is uncertain {c('brennan2025s')}. Granulation tissue: topical steroid drops or silver nitrate cautery {c('sp_csom')}.",
 lambda c:f"**Tympanoplasty:** cartilage grafts take more often than temporalis fascia (92% vs 82%; NNT 11) with similar hearing {c('jalali2017')}. Endoscopic and microscopic tympanoplasty have similar graft success; endoscopic has fewer wound infections and shorter surgery {c('gkrinia2024')}.",
 lambda c:f"**Hearing rehabilitation:** air- or bone-conduction aids when surgery is not possible; keep the ear dry {c('sp_csom')}.",
]),
('Consultations and multidisciplinary care',[
 lambda c:f"**Otolaryngology:** microscopic cleaning, refractory disease, cholesteatoma, surgery {c('sp_csom')}.",
 lambda c:f"**Audiology:** baseline and follow-up hearing, aids or bone-conduction devices {c('sp_csom')}.",
 lambda c:f"**Infectious disease, neurosurgery, neurology:** meningitis, brain abscess, sigmoid sinus thrombosis {c('sp_csom')}.",
 lambda c:f"**Radiology and primary care:** imaging review; treat allergy, recurrent URI and immune deficiency {c('sp_csom')}.",
]),
('Teaching pearls and practical tips',[
 "**Mnemonic DRAIN** (Otobrain mnemonic, not from the literature): Dry mop and suction first, Rule out cholesteatoma, Apply quinolone drops, Image if complicated, No aminoglycosides through a hole.",
 lambda c:f"**Pearl:** drops beat oral antibiotics, but only reach the middle ear if the canal is cleaned first {c('chong2025t')}{c('sp_csom')}.",
 lambda c:f"**Pearl:** a marginal or attic perforation means cholesteatoma until proven otherwise {c('sp_csom')}.",
 lambda c:f"**Pitfall:** refractory otorrhea with bleeding or pain in an older adult may be carcinoma; biopsy {c('sp_csom')}.",
 lambda c:f"**Pitfall:** labelling all chronic drainage CSOM without seeing the drum {c('sp_csom')}.",
]),
('Current research and recent advances',[
 lambda c:f"**Updated Cochrane suite (2025):** most CSOM trials are small with high risk of bias; certainty is low to very low, and no trial reported quality of life {c('brennan2025')}{c('chong2025t')}.",
 lambda c:f"**Burden re-estimated:** 297 million affected, largely in low- and middle-income countries {c('onifade2025')}.",
 lambda c:f"**Endoscopic ear surgery:** comparable results with less morbidity {c('gkrinia2024')}.",
 lambda c:f"**Evidence gap:** few trials report outcomes past 4 weeks, hearing or ototoxicity, so long-term drop safety and the best antiseptic are unknown {c('brennan2025')}{c('head2025a')}.",
]),
('Clinical examples',[
 lambda c:f"**Typical:** a 9-year-old has 3 months of painless left otorrhea after swimming and mild hearing loss. Suction shows a dry-edged central perforation with mucopus. Ciprofloxacin drops and cleaning dry the ear; tympanoplasty is planned {c('sp_csom')}{c('jalali2017')}. (Composite case.)",
 lambda c:f"**Atypical:** a 45-year-old with lifelong draining ear develops headache, fever and vertigo. Exam shows an attic defect with keratin; MRI DWI shows cholesteatoma and a temporal lobe abscess. He needs IV antibiotics, neurosurgery and mastoidectomy {c('sp_csom')}{c('lingam2017')}. (Composite case.)",
]),
]
build('chronic_suppurative_otitis_media.json','chronic-suppurative-otitis-media','Chronic suppurative otitis media','H66.3','Chronic infection of the middle ear and mastoid with persistent or recurrent otorrhea through a tympanic membrane perforation, usually with conductive hearing loss.',refs,keys,S)
