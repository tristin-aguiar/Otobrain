import sys; sys.path.insert(0,'/tmp/w')
from olib import *
refs=[
 SP('sp_aom','NBK470332','Matz O, Sutton AE, Ashurst JV','Acute Otitis Media',2026),
 P('aap2013','23439909','10.1542/peds.2012-3488','Lieberthal AS, Carroll AE, Chonmaitree T, et al','The diagnosis and management of acute otitis media','Pediatrics',2013,'AAP/AAFP clinical practice guideline','Guideline'),
 P('gaddey2019','31524361',None,'Gaddey HL, Wright MT, Nelson TN','Otitis Media: Rapid Evidence Review','Am Fam Physician',2019,'Evidence review','5'),
 P('venekamp2023','37965923','10.1002/14651858.CD000219.pub5','Venekamp RP, Sanders SL, Glasziou PP, et al','Antibiotics for acute otitis media in children','Cochrane Database Syst Rev',2023,'Cochrane review, 13 RCTs (3,401 children) plus 6 observation trials','1'),
 P('hoberman2011','21226576','10.1056/NEJMoa0912254','Hoberman A, Paradise JL, Rockette HE, et al','Treatment of acute otitis media in children under 2 years of age','N Engl J Med',2011,'RCT, 291 children','2'),
 P('hoberman2016','28002709','10.1056/NEJMoa1606043','Hoberman A, Paradise JL, Rockette HE, et al','Shortened Antimicrobial Treatment for Acute Otitis Media in Young Children','N Engl J Med',2016,'Noninferiority RCT, 520 children','2'),
 P('spiro2006','16968847','10.1001/jama.296.10.1235','Spiro DM, Tay KY, Arnold DH, et al','Wait-and-see prescription for the treatment of acute otitis media: a randomized controlled trial','JAMA',2006,'RCT, 283 children','2'),
 P('hoberman2021','33979487','10.1056/NEJMoa2027278','Hoberman A, Preciado D, Paradise JL, et al','Tympanostomy Tubes or Medical Management for Recurrent Acute Otitis Media','N Engl J Med',2021,'RCT, children 6 to 35 months','2'),
 P('rosenfeld2022','35138976','10.1177/01945998211065661','Rosenfeld RM, Tunkel DE, Schwartz SR, et al','Executive Summary of Clinical Practice Guideline on Tympanostomy Tubes in Children (Update)','Otolaryngol Head Neck Surg',2022,'AAO-HNSF clinical practice guideline','Guideline'),
 P('monasta2012','22558393','10.1371/journal.pone.0036226','Monasta L, Ronfani L, Marchetti F, et al','Burden of disease caused by otitis media: systematic review and global estimates','PLoS One',2012,'Systematic review, 114 papers','3'),
 P('kaur2017','28784702','10.1542/peds.2017-0181','Kaur R, Morris M, Pichichero ME','Epidemiology of Acute Otitis Media in the Postpneumococcal Conjugate Vaccine Era','Pediatrics',2017,'Prospective cohort, 615 children, tympanocentesis-confirmed','3'),
 P('kaur2024','38838209','10.1097/INF.0000000000004413','Kaur R, Schulz S, Sherman A, et al','Anticipated Effects of Higher-valency Pneumococcal Conjugate Vaccines on Colonization and Acute Otitis Media','Pediatr Infect Dis J',2024,'Prospective cohort, 301 children','3'),
 P('cushen2020','32152042','10.3399/bjgp20X708821','Cushen R, Francis NA','Antibiotic use and serious complications following acute otitis media and acute sinusitis: a retrospective cohort study','Br J Gen Pract',2020,'Retrospective cohort (CPRD)','3'),
 P('shaikh2024','38436941','10.1001/jamapediatrics.2024.0011','Shaikh N, Conway SJ, Kovacevic J, et al','Development and Validation of an Automated Classifier to Diagnose Acute Otitis Media in Children','JAMA Pediatr',2024,'Diagnostic study, 1,151 videos','3'),
]
keys={'aap2013','venekamp2023','hoberman2011','hoberman2016','spiro2006','hoberman2021','rosenfeld2022','kaur2017','kaur2024','cushen2020'}
S=[
('Epidemiology',[
 lambda c:f"**Global:** AOM incidence 10.85% a year, about 709 million cases, 51% in children under 5; about 21,000 deaths a year from complications {c('monasta2012')}.",
 lambda c:f"**Children:** by age 1, 23% have had at least 1 tympanocentesis-confirmed episode; by age 3, 60%, and 24% have had 3 or more. Peak incidence is at 6 to 12 months {c('kaur2017')}.",
 lambda c:f"**Risk factors:** male sex, day care, family history of recurrent AOM and early first episode; breastfeeding for the first 6 months protected against otitis proneness {c('kaur2017')}. Also smoke exposure, pacifier use, cleft palate, immunodeficiency and ciliary dyskinesia {c('sp_aom')}.",
 lambda c:f"**Antibiotics:** AOM is one of the commonest reasons children get antibiotics; pooled prescribing prevalence is 85.6% in high-income countries {c('venekamp2023')}.",
]),
('Pathophysiology',[
 lambda c:f"**Trigger:** a viral upper respiratory infection inflames the nasopharynx and Eustachian tube; tube obstruction creates negative middle ear pressure, effusion and stasis that bacteria colonize {c('sp_aom')}.",
 lambda c:f"**Microbiology:** in PCV13-immunized children, H influenzae is now the leading middle ear pathogen; 30% of pneumococci were amoxicillin-nonsusceptible, 23% of H influenzae and 100% of M catarrhalis made beta-lactamase {c('kaur2024')}.",
 lambda c:f"**Tissue level:** the acute stage is capillary dilation, edema of the lamina propria and neutrophil infiltration (pus); a subacute stage brings goblet cell metaplasia and mucus that keep the effusion going {c('sp_aom')}.",
 lambda c:f"**Organ level:** pus under pressure bulges the drum, may perforate it, and can spread to the mastoid, labyrinth, facial nerve or intracranial space {c('sp_aom')}.",
 lambda c:f"**Why children:** peak incidence falls after age 5 as the Eustachian tube angle changes {c('sp_aom')}.",
]),
('Presenting findings',[
 lambda c:f"**History:** ear pain (or ear tugging), fever in about two-thirds, irritability, poor sleep and feeding, sometimes vomiting {c('sp_aom')}.",
 lambda c:f"**Diagnostic criteria (AAP):** moderate to severe bulging of the tympanic membrane, or new otorrhea not due to otitis externa; or mild bulging with ear pain under 48 hours or intense erythema {c('gaddey2019')}{c('aap2013')}. Do not diagnose AOM without middle ear effusion {c('sp_aom')}.",
 lambda c:f"**Exam:** pneumatic otoscopy shows a bulging, poorly mobile drum; check the mastoid for swelling, erythema or tenderness {c('sp_aom')}.",
 lambda c:f"**Red flags:** postauricular swelling or a pushed-forward pinna (mastoiditis), facial weakness, vertigo, neck stiffness or altered consciousness (intracranial spread) {c('sp_aom')}.",
]),
('Differential diagnosis',[
 lambda c:f"**Otitis media with effusion:** fluid without acute signs; no antibiotics {c('sp_aom')}{c('rosenfeld2022')}.",
 lambda c:f"**Otitis externa:** canal edema and tragal tenderness; can coexist {c('sp_aom')}.",
 lambda c:f"**Myringitis or a red drum from crying or fever:** erythema without bulging or effusion {c('gaddey2019')}.",
 lambda c:f"**Referred otalgia:** teething, pharyngitis {c('sp_aom')}.",
 lambda c:f"**Cholesteatoma and mastoiditis:** chronic or complicated disease {c('sp_aom')}.",
]),
('Complete workup',[
 lambda c:f"**Clinical diagnosis:** no labs or imaging for uncomplicated AOM {c('sp_aom')}.",
 lambda c:f"**Pneumatic otoscopy and tympanometry** confirm effusion {c('sp_aom')}.",
 lambda c:f"**Tympanocentesis or culture of fresh otorrhea:** neonates, immunocompromised patients, treatment failure or severe disease {c('sp_aom')}.",
 lambda c:f"**CT temporal bone with contrast (and MRI for intracranial disease):** only for suspected complications {c('sp_aom')}.",
 lambda c:f"**Accuracy:** diagnosis is often wrong in practice; an AI tool reading smartphone otoscopy videos reached 93.8% sensitivity and 93.5% specificity {c('shaikh2024')}.",
 lambda c:f"**Hearing test:** for recurrent AOM, persistent effusion or complications {c('sp_aom')}{c('rosenfeld2022')}.",
]),
('Clinical decision-making pathway',[
 lambda c:f"**Step 1.** Confirm AOM with strict criteria and treat pain in every child {c('aap2013')}{c('gaddey2019')}. Evidence: guideline.",
 lambda c:f"**Step 2.** Severe or bilateral disease in young children: antibiotics; selected non-severe cases: observation or a wait-and-see prescription, depending on age, severity and laterality {c('gaddey2019')}{c('aap2013')}. Evidence: guideline, level 1 to 2.",
 lambda c:f"**Step 3.** No improvement in 48 to 72 hours: start antibiotics, or switch to high-dose amoxicillin-clavulanate {c('sp_aom')}{c('spiro2006')}. Evidence: level 2 to 5.",
 lambda c:f"**Step 4.** Suspected complication: CT, IV antibiotics and otolaryngology {c('sp_aom')}. Evidence: level 5.",
 lambda c:f"**Step 5.** Recurrent AOM (3 in 6 months or 4 in 12 with 1 in the last 6): tubes are considered, but only if effusion is present at evaluation (guideline) {c('gaddey2019')}{c('rosenfeld2022')}. Evidence: guideline, level 2.",
]),
('Treatment',[
 lambda c:f"**Pain:** ibuprofen or acetaminophen; topical lidocaine is an option {c('sp_aom')}.",
 lambda c:f"**Antibiotics vs placebo:** no effect on pain at 24 hours; fewer children in pain at 2 to 3 days (NNT 20); fewer perforations (NNT 33); one extra adverse event for every 14 treated {c('venekamp2023')}. Evidence: level 1.",
 lambda c:f"**Under 2 years:** with stringent diagnosis, amoxicillin-clavulanate cut clinical failure to 16% vs 51% with placebo by day 10 to 12 {c('hoberman2011')}.",
 lambda c:f"**First line:** high-dose amoxicillin 80 to 90 mg/kg/day in 2 doses; amoxicillin-clavulanate if amoxicillin was used in the past 30 days or there is purulent conjunctivitis {c('gaddey2019')}. Failure: amoxicillin-clavulanate 90 mg/kg/day (amoxicillin component) with 6.4 mg/kg/day clavulanate in 2 doses {c('sp_aom')}.",
 lambda c:f"**Penicillin allergy:** cefdinir 14 mg/kg/day, cefpodoxime 10 mg/kg/day or cefuroxime 30 mg/kg/day; azithromycin or clarithromycin are alternatives; ceftriaxone 50 mg/kg IM or IV for 3 days if oral treatment fails {c('sp_aom')}{c('gaddey2019')}.",
 lambda c:f"**Duration:** in children 6 to 23 months, 5 days of amoxicillin-clavulanate failed more often than 10 days (34% vs 16%) with no fewer side effects {c('hoberman2016')}.",
 lambda c:f"**Wait-and-see prescription:** 62% of parents never filled it vs 13% with a standard prescription, with no difference in fever, pain or unscheduled visits {c('spiro2006')}.",
 lambda c:f"**Tubes for recurrent AOM:** in children 6 to 35 months, tubes did not lower the 2-year episode rate (1.48 vs 1.56 per child-year) {c('hoberman2021')}. Tube otorrhea: topical antibiotic drops only (strong recommendation) {c('rosenfeld2022')}.",
 lambda c:f"**Not helpful:** systemic steroids and antihistamines {c('sp_aom')}.",
]),
('Consultations and multidisciplinary care',[
 lambda c:f"**Otolaryngology:** recurrent AOM, chronic effusion, complications {c('sp_aom')}{c('rosenfeld2022')}.",
 lambda c:f"**Audiology and speech-language pathology:** hearing loss or language delay {c('sp_aom')}.",
 lambda c:f"**Infectious disease and neurosurgery:** intracranial complications {c('sp_aom')}.",
]),
('Teaching pearls and practical tips',[
 "**Mnemonic BULGE** (Otobrain mnemonic, not from the literature): Bulging drum makes the diagnosis, Under 2 years and bilateral get antibiotics, Look for mastoid signs, Give high-dose amoxicillin, Ease pain first.",
 lambda c:f"**Pearl:** a red drum alone is not AOM; bulging is the key sign {c('gaddey2019')}{c('shaikh2024')}.",
 lambda c:f"**Pearl:** antibiotics barely shorten pain; analgesia matters most {c('venekamp2023')}.",
 lambda c:f"**Pitfall:** 5-day courses in children under 2 {c('hoberman2016')}.",
 lambda c:f"**Pitfall:** tubes for recurrent AOM without effusion {c('rosenfeld2022')}.",
]),
('Current research and recent advances',[
 lambda c:f"**Higher-valency PCVs:** serotype 35B and other non-vaccine types dominate, so PCV15 and PCV20 may have limited effect on AOM {c('kaur2024')}.",
 lambda c:f"**AI otoscopy:** smartphone video classifiers may improve diagnostic accuracy {c('shaikh2024')}.",
 lambda c:f"**Stewardship:** mastoiditis follows 5.62 per 10,000 AOM episodes; antibiotics lower the odds (OR 0.54) but 2,181 must be treated to prevent one case {c('cushen2020')}.",
 lambda c:f"**Evidence gap:** trials come from high-income countries; benefit may differ where complications are common {c('venekamp2023')}.",
]),
('Clinical examples',[
 lambda c:f"**Typical:** a 14-month-old in day care has 1 day of fever and ear tugging; both drums bulge. She gets ibuprofen and 10 days of high-dose amoxicillin {c('gaddey2019')}{c('hoberman2016')}. (Composite case.)",
 lambda c:f"**Atypical:** a 4-year-old treated for AOM has a protruding right ear with postauricular swelling 5 days later. CT shows coalescent mastoiditis; he gets IV antibiotics and otolaryngology care {c('sp_aom')}. (Composite case.)",
]),
]
build('acute_otitis_media.json','acute-otitis-media','Acute otitis media','H66.9','Acute bacterial infection of the middle ear, usually after a viral cold, with a bulging tympanic membrane and ear pain; the commonest reason children receive antibiotics.',refs,keys,S)
