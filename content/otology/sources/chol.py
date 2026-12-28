import sys; sys.path.insert(0,'/tmp/w')
from olib import *
refs=[
 P('kuo2015','25866816','10.1155/2015/854024','Kuo CL, Shiao AS, Yung M, et al','Updates and knowledge gaps in cholesteatoma research','Biomed Res Int',2015,'Narrative review','5'),
 P('yung2017','28059056','10.5152/iao.2017.3363','Yung M, Tono T, Olszewska E, et al','EAONO/JOS Joint Consensus Statements on the Definitions, Classification and Staging of Middle Ear Cholesteatoma','J Int Adv Otol',2017,'International consensus','5'),
 P('kemppainen1999','10478597','10.1080/00016489950180801','Kemppainen HO, Puhakka HJ, Laippala PJ, et al','Epidemiology and aetiology of middle ear cholesteatoma','Acta Otolaryngol',1999,'Retrospective population cohort, 500 patients','3'),
 P('xing2026','40396314','10.2174/0109298673404489250515074316','Xing B, Dang Y, Xi K','Cholesteatoma: An Updated Review of Molecular Pathogenesis and Potential Therapeutic Directions','Curr Med Chem',2026,'Narrative review','5'),
 P('lingam2017','28195998','10.1097/MAO.0000000000001353','Lingam RK, Bassett P','A Meta-Analysis on the Diagnostic Performance of Non-Echoplanar Diffusion-Weighted Imaging in Detecting Middle Ear Cholesteatoma: 10 Years On','Otol Neurotol',2017,'Diagnostic meta-analysis, 26 studies (1,152 episodes)','2'),
 P('massoud2025','41153787','10.3390/biomedicines13102506','Massoud S, Farhat R, Abd Elhadi U, et al','Incidence Rate and Determinants of Recurrent Cholesteatoma Following Surgical Management: A Systematic Review, Subgroup, and Meta-Regression Analysis','Biomedicines',2025,'Meta-analysis, 84 studies (12,819 patients)','2'),
 P('solis2023','37666040','10.1016/j.ijporl.2023.111658','Solis-Pazmino P, Siepmann T, Scheffler P, et al','Canal wall up versus canal wall down mastoidectomy techniques in the pediatric population with cholesteatoma: A systematic review and meta-analysis of comparative studies','Int J Pediatr Otorhinolaryngol',2023,'Meta-analysis, 17 cohort studies (1,333 children)','3'),
 P('salem2023','36586321','10.1016/j.amjoto.2022.103751','Salem J, Bakundukize J, Milinis K, et al','Mastoid obliteration versus canal wall down or canal wall up mastoidectomy for cholesteatoma: Systematic review and meta-analysis','Am J Otolaryngol',2023,'Meta-analysis, 12 studies (2,379 patients)','3'),
 P('giffoni2025','40077841','10.1097/MAO.0000000000004447','Giffoni RB, Dos Santos G, Aguiar RS, et al','Endoscopic-Guided Resection of Middle Ear Cholesteatoma: A Systematic Review and Meta-Analysis','Otol Neurotol',2025,'Meta-analysis, 13 studies (1,134 cases)','2'),
 P('siddapur2023','37637549','10.7759/cureus.42413','Kishan Siddapur G, Gangwar N, Coimbatore Balakrishnan M, et al','Clinical Study of Labyrinthine Fistula in Cholesteatomatous Chronic Otitis Media','Cureus',2023,'Retrospective cohort, 324 patients','4'),
 P('samara2026','41767763','10.37349/etat.2026.1002359','Samara P, Athanasopoulos M, Athanasopoulos I','Benign, persistent, and invasive: mechanistic and translational approaches to middle-ear cholesteatoma','Explor Target Antitumor Ther',2026,'Narrative review','5'),
]
keys={'kuo2015','yung2017','kemppainen1999','lingam2017','massoud2025','solis2023','salem2023','giffoni2025'}
S=[
('Epidemiology',[
 lambda c:f"**Incidence:** acquired cholesteatoma 9 to 12.6 per 100,000 adults and 3 to 15 per 100,000 children a year; male to female 1.4:1; incidence is falling {c('kuo2015')}. A Finnish series found 9.2 per 100,000 a year {c('kemppainen1999')}.",
 lambda c:f"**Origins:** 72.4% had prior otitis media; 13.2% had prior ear trauma or surgery {c('kemppainen1999')}. 70% to 96% of cholesteatomas are acquired {c('kuo2015')}.",
 lambda c:f"**Children:** mean age 9.7 years; 7% to 10% have or develop disease in the other ear; cleft palate raises risk 100 to 200 times {c('kuo2015')}.",
]),
('Pathophysiology',[
 lambda c:f"**Theories:** retraction pocket (negative pressure pulls in the pars flaccida), migration through a perforation, squamous metaplasia and basal cell hyperplasia; probably a hybrid {c('kuo2015')}.",
 lambda c:f"**Molecular:** TNF-alpha, IL-1 beta and IL-6 drive NF-kB, JAK/STAT and MAPK signaling, keratinocyte hyperproliferation, MMP matrix breakdown and RANKL-driven osteoclast bone erosion {c('xing2026')}.",
 lambda c:f"**Tissue:** keratin cyst content, a hyperproliferative squamous matrix and an inflamed perimatrix; pediatric disease has more cellular perimatrix and behaves more aggressively {c('kuo2015')}.",
 lambda c:f"**Organ:** bone erosion destroys ossicles, the lateral semicircular canal, the facial canal and the tegmen; infection spreads to the brain {c('kuo2015')}.",
 lambda c:f"**Types:** congenital (intact drum, no otitis history) and acquired, primary (pars flaccida retraction) or secondary (through a perforation) {c('kuo2015')}{c('yung2017')}.",
]),
('Presenting findings',[
 lambda c:f"**History:** scant, foul, recurrent otorrhea and progressive hearing loss; often silent for years; children rarely complain {c('kuo2015')}.",
 lambda c:f"**Exam:** attic or posterosuperior retraction or perforation with keratin debris; a white mass behind an intact drum suggests congenital disease {c('kuo2015')}.",
 lambda c:f"**Red flags:** vertigo (labyrinthine fistula), facial weakness, otalgia, headache, vomiting or fever (impending intracranial spread) {c('kuo2015')}. Fistula occurred in 6.48% of one surgical series, most often in the lateral canal {c('siddapur2023')}.",
 lambda c:f"**Warning sign:** otorrhea for 2 weeks or more despite treatment {c('kuo2015')}.",
]),
('Differential diagnosis',[
 lambda c:f"**Non-cholesteatomatous CSOM:** central perforation without keratin {c('kuo2015')}.",
 lambda c:f"**Otitis externa:** can hide an underlying cholesteatoma; recheck if it persists {c('kuo2015')}.",
 lambda c:f"**Retraction pocket:** the precursor; watch for keratin building up in it {c('kuo2015')}.",
]),
('Complete workup',[
 lambda c:f"**Otomicroscopy after full cleaning:** inspect the attic and posterosuperior drum; exam under anesthesia for children who cannot cooperate {c('kuo2015')}.",
 lambda c:f"**Audiometry:** conductive, sometimes sensorineural loss {c('kuo2015')}.",
 lambda c:f"**HRCT temporal bone:** maps bone erosion, tegmen, facial canal and fistula for surgical planning; a well-aerated, clear middle ear has high negative predictive value, but CT cannot separate cholesteatoma from fluid or granulation {c('kuo2015')}.",
 lambda c:f"**Non-EPI DWI MRI:** pooled sensitivity 91% and specificity 92% for cholesteatoma {c('lingam2017')}.",
 lambda c:f"**Staging (EAONO/JOS):** stage I one site, II two or more sites, III extracranial complications, IV intracranial complications {c('yung2017')}.",
]),
('Clinical decision-making pathway',[
 lambda c:f"**Step 1.** Suspect it in any persistent otorrhea or attic defect; clean and inspect the whole drum {c('kuo2015')}. Evidence: level 5.",
 lambda c:f"**Step 2.** Confirm and stage with CT; add non-EPI DWI when the diagnosis is uncertain {c('kuo2015')}{c('lingam2017')}. Evidence: level 2.",
 lambda c:f"**Step 3.** Surgery is the only treatment; no medical cure exists {c('kuo2015')}. Evidence: level 5.",
 lambda c:f"**Step 4.** Choose approach (canal wall up, canal wall down, obliteration, endoscopic) by extent, hearing and follow-up reliability {c('massoud2025')}{c('salem2023')}. Evidence: level 2 to 3.",
 lambda c:f"**Step 5.** Follow for residual or recurrent disease with second look or non-EPI DWI; check the other ear in children {c('massoud2025')}{c('kuo2015')}. Evidence: level 2.",
]),
('Treatment',[
 lambda c:f"**Medical care:** drops and cleaning only to dry the ear before surgery; they do not cure cholesteatoma {c('kuo2015')}.",
 lambda c:f"**Recurrence overall:** canal wall down 7% vs canal wall up 16%; children 13% vs adults 10%; cumulative recurrence 39% at 15 years {c('massoud2025')}.",
 lambda c:f"**Children:** canal wall up and down had similar recurrence and residual rates, with better hearing after canal wall up (air-bone gap 7.6 dB lower) {c('solis2023')}.",
 lambda c:f"**Obliteration:** canal wall down with obliteration had lower recurrence than canal wall up (OR 0.33) and less otorrhea than an open cavity (OR 0.41) {c('salem2023')}.",
 lambda c:f"**Endoscopic assistance:** lower residual disease (RR 0.65) with no extra complications {c('giffoni2025')}.",
 lambda c:f"**Adjuncts:** staged second-look surgery and ossicular reconstruction lowered recurrence {c('massoud2025')}.",
]),
('Consultations and multidisciplinary care',[
 lambda c:f"**Otology:** surgery and long-term surveillance {c('kuo2015')}.",
 lambda c:f"**Radiology:** CT and non-EPI DWI {c('lingam2017')}.",
 lambda c:f"**Audiology:** hearing rehabilitation; **neurosurgery and infectious disease** for intracranial complications {c('kuo2015')}.",
]),
('Teaching pearls and practical tips',[
 "**Mnemonic PEARL** (Otobrain mnemonic, not from the literature): Pars flaccida pocket, Erodes bone, Attic must be seen, Remove surgically, Look again for years.",
 lambda c:f"**Pearl:** a scab or crust over the attic can hide cholesteatoma; clean it off {c('kuo2015')}.",
 lambda c:f"**Pearl:** vertigo in a cholesteatoma ear suggests a labyrinthine fistula, usually of the lateral canal {c('kuo2015')}{c('siddapur2023')}.",
 lambda c:f"**Pitfall:** discharging follow-up too early; recurrence keeps rising for 15 years {c('massoud2025')}.",
 lambda c:f"**Pitfall:** forgetting the other ear in a child {c('kuo2015')}.",
]),
('Current research and recent advances',[
 lambda c:f"**Imaging instead of second look:** non-EPI DWI is accurate enough to replace some second-look operations, pending trials {c('lingam2017')}.",
 lambda c:f"**Molecular targets:** NF-kB, MMP and RANKL blockade are studied as adjuncts to surgery {c('xing2026')}{c('samara2026')}.",
 lambda c:f"**Endoscopic ear surgery:** fewer residual lesions {c('giffoni2025')}.",
 lambda c:f"**Evidence gap:** almost all surgical comparisons are retrospective and outcome definitions vary; no RCT compares techniques {c('salem2023')}{c('massoud2025')}.",
]),
('Clinical examples',[
 lambda c:f"**Typical:** a 35-year-old has years of scant, foul left otorrhea and worsening hearing. Cleaning shows an attic defect full of keratin; CT shows scutum and incus erosion. She has canal wall up tympanomastoidectomy with planned DWI follow-up {c('kuo2015')}{c('lingam2017')}. (Composite case.)",
 lambda c:f"**Atypical:** a 4-year-old with no ear infections has a white pearl behind an intact anterosuperior drum found at a well-child visit (congenital cholesteatoma); it is removed through the canal {c('kuo2015')}. (Composite case.)",
]),
]
build('cholesteatoma.json','cholesteatoma','Cholesteatoma','H71.90','Keratinizing squamous epithelium trapped in the middle ear or mastoid that grows, erodes bone and becomes infected; benign but destructive, and treated surgically.',refs,keys,S)
