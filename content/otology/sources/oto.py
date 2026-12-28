import sys; sys.path.insert(0,'/tmp/w')
from olib import *
refs=[
 SP('sp_stapes','NBK562205','Toscano ML, Matz O, Hohman MH, et al','Stapes Surgery for Otosclerosis',2025),
 P('chau2026','41696966','10.1002/ohn.70161','Chau IJ, McCray LR, Nguyen SA, et al','Interventions for the Diagnosis and Management of Otosclerosis: An Umbrella Review','Otolaryngol Head Neck Surg',2026,'Umbrella review, 11 systematic reviews (6,235 patients)','1'),
 P('wegner2016','26649602','10.1097/MAO.0000000000000924','Wegner I, van Waes AM, Bittermann AJ, et al','A Systematic Review of the Diagnostic Value of CT Imaging in Diagnosing Otosclerosis','Otol Neurotol',2016,'Diagnostic systematic review, 7 studies','2'),
 P('albazee2025','39749405','10.1002/ohn.1109','Albazee E, Alajmi H, Aldoukhi A, et al','Endoscopic Versus Microscopic Stapedotomy: A Systematic Review and Meta-analysis of Randomized Controlled Trials','Otolaryngol Head Neck Surg',2025,'Meta-analysis, 11 RCTs (515 patients)','1'),
 P('jamileh2025','40403711','10.1159/000546504','Jamileh E, Akhtar Z, Gire N, et al','Comparing CO2 Laser and Microdrill in Primary Stapedotomy: A Systematic Review and Meta-Analysis of Post-Operative Hearing Outcomes and Complications','ORL J Otorhinolaryngol Relat Spec',2025,'Meta-analysis, 4 studies (1,540 patients)','2'),
 P('patel2022','35213475','10.1097/MAO.0000000000003510','Patel S, Walters B, Eastwood M, et al','A Systematic Review of the Effectiveness of Bisphosphonates for Otosclerosis','Otol Neurotol',2022,'Systematic review, 3 studies (2 RCTs)','2'),
 P('gogoulos2023','36923175','10.7759/cureus.34850','Gogoulos PP, Sideris G, Nikolopoulos T, et al','Conservative Otosclerosis Treatment With Sodium Fluoride and Other Modern Formulations: A Systematic Review','Cureus',2023,'Systematic review','3'),
 P('kondo2023','36082830','10.1002/lary.30386','Kondo M, Vasan K, Jufas NE, et al','Cochlear Implantation in Far Advanced Otosclerosis: A Systematic Review and Meta-Analysis','Laryngoscope',2023,'Meta-analysis, 27 studies','2'),
 P('capobianco2025','40534438','10.14639/0392-100X-suppl.1_3-45-2025-A1334','Capobianco S, Lazzerini F, Bruschini L, et al','Exploring the genetic landscape of otosclerosis: current understanding and future perspectives','Acta Otorhinolaryngol Ital',2025,'Narrative review','5'),
 P('penido2018','29502728','10.1016/j.otc.2017.11.006','de Oliveira Penido N, de Oliveira Vicente A','Medical Management of Otosclerosis','Otolaryngol Clin North Am',2018,'Narrative review','5'),
]
keys={'chau2026','wegner2016','albazee2025','jamileh2025','patel2022','gogoulos2023','kondo2023','capobianco2025'}
S=[
('Epidemiology',[
 lambda c:f"**Prevalence:** histologic foci in up to 12% of White people, but only 0.3% to 0.4% develop symptoms; the most common cause of acquired conductive loss from stapes fixation {c('sp_stapes')}.",
 lambda c:f"**Sex and hormones:** female to male 1.5:1 to 2:1; pregnancy may speed progression {c('sp_stapes')}.",
 lambda c:f"**Inheritance:** autosomal dominant with incomplete penetrance; 9 loci (OTSC1 to OTSC8 and COL1A1) {c('sp_stapes')}.",
]),
('Pathophysiology',[
 lambda c:f"**Genetic:** multifactorial; GWAS point to RELN, and sequencing to SERPINF1, ACAN and MEPE, genes of bone remodeling and matrix {c('capobianco2025')}.",
 lambda c:f"**Cellular and tissue:** compact otic capsule bone is resorbed and replaced by spongy bone (otospongiosis, active phase) that later scleroses {c('sp_stapes')}{c('penido2018')}.",
 lambda c:f"**Organ:** disease starts at the fissula ante fenestram and fixes the stapes footplate (conductive loss); cochlear foci add sensorineural loss (mixed or far advanced disease) {c('sp_stapes')}{c('kondo2023')}.",
]),
('Presenting findings',[
 lambda c:f"**History:** slow, progressive, often bilateral conductive loss; family history; hears better in noise (paracusis of Willis); trouble hearing while chewing {c('sp_stapes')}.",
 lambda c:f"**Exam:** normal drum; Schwartze sign (red promontory blush) in about 10%; Rinne negative at 512 Hz {c('sp_stapes')}.",
 lambda c:f"**Audiogram:** air-bone gap with a Carhart notch at 2 kHz in bone conduction; type As tympanogram; absent stapedial reflexes {c('sp_stapes')}.",
 lambda c:f"**Red flags:** vertigo or a conductive gap with intact reflexes or autophony suggests another diagnosis (superior canal dehiscence) {c('sp_stapes')}.",
]),
('Differential diagnosis',[
 lambda c:f"**Superior semicircular canal dehiscence and enlarged vestibular aqueduct:** inner ear \"third window\" gaps; exclude before surgery {c('sp_stapes')}.",
 lambda c:f"**Ossicular discontinuity or fixation (malleus, incus), tympanosclerosis:** found at surgery or on CT {c('sp_stapes')}.",
 lambda c:f"**Congenital stapes fixation:** risk of perilymph gusher {c('sp_stapes')}.",
 lambda c:f"**Otitis media with effusion:** flat tympanogram, abnormal drum {c('sp_stapes')}.",
]),
('Complete workup',[
 lambda c:f"**Audiometry:** air and bone conduction, speech scores, stapedial reflexes and tympanometry {c('sp_stapes')}.",
 lambda c:f"**Tuning forks:** 512 Hz Rinne negative at a gap of about 20 to 30 dB; negative at 1,024 Hz means a larger gap {c('sp_stapes')}.",
 lambda c:f"**CT temporal bone:** sensitivity 60% to 95%; adds little when the clinical picture is typical; use it for atypical cases, revision or suspected dehiscence {c('wegner2016')}{c('chau2026')}.",
]),
('Clinical decision-making pathway',[
 lambda c:f"**Step 1.** Confirm conductive loss with a normal drum and exclude third window disease {c('sp_stapes')}. Evidence: level 5.",
 lambda c:f"**Step 2.** Offer hearing aid or surgery; surgery is considered at an air-bone gap of 20 to 30 dB or more {c('sp_stapes')}. Evidence: level 5 (no RCT compares them).",
 lambda c:f"**Step 3.** Stapedotomy (small fenestra) is most common; operate first on the ear the patient feels is worse, never the only hearing ear {c('sp_stapes')}. Evidence: level 2 to 5.",
 lambda c:f"**Step 4.** Progressive sensorineural loss from active disease: consider fluoride or bisphosphonates (evidence weak) {c('patel2022')}{c('gogoulos2023')}. Evidence: level 2 to 3.",
 lambda c:f"**Step 5.** Far advanced disease: cochlear implant {c('kondo2023')}. Evidence: level 2.",
]),
('Treatment',[
 lambda c:f"**Stapes surgery results:** air-bone gap closure in 90% of primary and 70% of revision cases; sensorineural loss in 1.8% of primary and 4% of revision stapedectomies (Shea series) {c('sp_stapes')}.",
 lambda c:f"**Stapedectomy vs stapedotomy:** no clear difference in gap closure; surgeon experience matters most {c('sp_stapes')}.",
 lambda c:f"**Endoscopic vs microscopic:** same hearing gain; less dysgeusia (RR 0.33), less chorda manipulation and pain {c('albazee2025')}.",
 lambda c:f"**Laser vs microdrill:** similar hearing and sensorineural loss; more vertigo with the microdrill (OR 2.54) {c('jamileh2025')}.",
 lambda c:f"**Contraindications:** only hearing ear, active infection, Ménière disease, occupations needing intact balance (commercial aviation) {c('sp_stapes')}.",
 lambda c:f"**Bisphosphonates:** insufficient evidence for routine use; may stabilize progressive sensorineural loss {c('patel2022')}. Sodium fluoride for at least 6 months may stabilize thresholds {c('gogoulos2023')}; no standard dose is established (evidence gap) {c('chau2026')}.",
 lambda c:f"**Cochlear implant (far advanced):** speech gains, but facial nerve stimulation in 18% and partial insertion in 10% {c('kondo2023')}.",
 lambda c:f"**Hearing aids:** a valid alternative at any stage {c('sp_stapes')}.",
]),
('Consultations and multidisciplinary care',[
 lambda c:f"**Otology:** stapes surgery by an experienced surgeon {c('sp_stapes')}.",
 lambda c:f"**Audiology:** testing, hearing aids, implant candidacy {c('sp_stapes')}{c('kondo2023')}.",
 lambda c:f"**Genetics counseling:** family history {c('capobianco2025')}.",
]),
('Teaching pearls and practical tips',[
 "**Mnemonic STAPES** (Otobrain mnemonic, not from the literature): Schwartze sign, Two kHz Carhart notch, As tympanogram, Paracusis of Willis, Exclude dehiscence, Stapedotomy or aid.",
 lambda c:f"**Pearl:** the Carhart notch reflects lost ossicular resonance, not true sensorineural loss {c('sp_stapes')}.",
 lambda c:f"**Pearl:** a conductive gap with present stapedial reflexes is not otosclerosis until proven otherwise {c('sp_stapes')}.",
 lambda c:f"**Pitfall:** operating on the only hearing ear {c('sp_stapes')}.",
 lambda c:f"**Pitfall:** ordering CT to \"confirm\" typical otosclerosis; a negative scan does not exclude it {c('wegner2016')}.",
]),
('Current research and recent advances',[
 lambda c:f"**Endoscopic stapedotomy:** RCT evidence of less taste disturbance and pain {c('albazee2025')}.",
 lambda c:f"**Genetics:** candidate genes SERPINF1, ACAN and MEPE {c('capobianco2025')}.",
 lambda c:f"**Umbrella review (2026):** medical therapy and specific prosthesis or laser choices remain equivocal {c('chau2026')}.",
 lambda c:f"**Evidence gap:** no RCT compares surgery with hearing aids, and drug trials are small and short {c('chau2026')}{c('patel2022')}.",
]),
('Clinical examples',[
 lambda c:f"**Typical:** a 32-year-old woman notices hearing worse after pregnancy; her mother wore aids. Drums are normal, Rinne is negative at 512 Hz, the audiogram shows a 30 dB gap with a Carhart notch and absent reflexes. She chooses stapedotomy {c('sp_stapes')}. (Composite case.)",
 lambda c:f"**Atypical:** a 60-year-old with long-standing bilateral otosclerosis now has profound mixed loss and no benefit from aids. CT shows cochlear foci; he gets a cochlear implant and is warned about facial nerve stimulation {c('kondo2023')}. (Composite case.)",
]),
]
build('otosclerosis.json','otosclerosis','Otosclerosis','H80.90','Abnormal remodeling of otic capsule bone that fixes the stapes footplate, causing progressive conductive (later mixed) hearing loss with a normal eardrum.',refs,keys,S)
