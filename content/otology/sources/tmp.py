import sys; sys.path.insert(0,'/tmp/w')
from olib import *
refs=[
 SP('sp_tmp','NBK557887','Sutton AE, Weimer AD','Tympanic Membrane Perforation',2025),
 P('tan2016','27273405','10.1097/MAO.0000000000001099','Tan HE, Santa Maria PL, Eikelboom RH, et al','Type I Tympanoplasty Meta-Analysis: A Single Variable Analysis','Otol Neurotol',2016,'Meta-analysis, 214 studies (26,097 patients)','2'),
 P('hardman2015','25899552','10.1097/MAO.0000000000000767','Hardman J, Muzaffar J, Nankivell P, et al','Tympanoplasty for Chronic Tympanic Membrane Perforation in Children: Systematic Review and Meta-analysis','Otol Neurotol',2015,'Systematic review and meta-analysis, 45 studies (2,609 cases)','3'),
 P('jalali2017','27933630','10.1002/lary.26451','Jalali MM, Motasaddi M, Kouhi A, et al','Comparison of cartilage with temporalis fascia tympanoplasty: A meta-analysis of comparative studies','Laryngoscope',2017,'Meta-analysis, 37 studies (3,606 patients)','2'),
 P('gkrinia2024','38415937','10.1002/lary.31365','Gkrinia E, Ntziovara AM, Brotis AG, et al','Endoscopic Versus Microscopic Tympanoplasty: A Systematic Review and Metanalysis','Laryngoscope',2024,'Meta-analysis, 33 studies (2,646 patients)','2'),
 P('kutbi2024','38907707','10.1177/01455613241264479','Kutbi AH, Malas M, Al-Talhi AA, et al','The Effect of Using Ofloxacin Ear Drops in Traumatic Tympanic Membrane Healing: A Systematic Review and Meta-Analysis','Ear Nose Throat J',2024,'Meta-analysis, 6 RCTs (502 participants)','1'),
 P('duek2022','34817658','10.1007/s00405-021-07185-7','Duek I, Oron Y, Handzel O, et al','To patch or not to patch acute isolated traumatic tympanic membrane perforations: a case series and systematic literature review','Eur Arch Otorhinolaryngol',2022,'Case series and systematic review (2,796 ears)','3'),
 P('cai2026','42179078','10.1111/coa.70121','Cai Y, Lai R, Zhu T, et al','Efficacy of Multiple Interventions for Moderate to Large Traumatic Tympanic Membrane Perforations: A Systematic Review and Network Meta-Analysis','Clin Otolaryngol',2026,'Network meta-analysis, 13 studies (1,285 patients)','2'),
 P('kanemaru2021','33773851','10.1016/j.anl.2021.02.007','Kanemaru SI, Kanai R, Omori K, et al','Multicenter phase III trial of regenerative treatment for chronic tympanic membrane perforation','Auris Nasus Larynx',2021,'Single-arm phase III trial, 20 patients','3'),
 P('kay2001','11283489','10.1067/mhn.2001.113941','Kay DJ, Nelson M, Rosenfeld RM','Meta-analysis of tympanostomy tube sequelae','Otolaryngol Head Neck Surg',2001,'Meta-analysis, 134 articles','2'),
 P('huang2023','34056940','10.1177/01455613211015439','Huang J, Teh BM, Shen Y','Butterfly Cartilage Tympanoplasty as an Alternative to Conventional Surgery for Tympanic Membrane Perforations: A Systematic Review and Meta-Analysis','Ear Nose Throat J',2023,'Systematic review and meta-analysis, 15 studies','2'),
]
keys={'tan2016','hardman2015','jalali2017','gkrinia2024','kutbi2024','duek2022','cai2026','kay2001','kanemaru2021'}
S=[
('Epidemiology',[
 lambda c:f"**Causes:** infection (AOM, CSOM) is the leading cause, then trauma (slap, water-ski fall, blast, diving, cotton swabs) and iatrogenic causes (tubes, ear surgery) {c('sp_tmp')}.",
 lambda c:f"**Who:** traumatic perforations are more common in men (1.49:1 in a US series); mean age in one series 26.7 years, a quarter children {c('sp_tmp')}.",
 lambda c:f"**After tubes:** persistent perforation in 2.2% after short-term tubes and 16.6% after long-term tubes (RR 3.5) {c('kay2001')}.",
 lambda c:f"**Natural history:** about 80% heal on their own {c('sp_tmp')}.",
]),
('Pathophysiology',[
 lambda c:f"**Structure:** the pars tensa (outer epithelium, fibrous middle layer, inner mucosa) is thin and tears easily; the anteroinferior quadrant is most vulnerable {c('sp_tmp')}.",
 lambda c:f"**Healing (molecular to tissue):** epithelial migration from the edges forms a neomembrane, which can lack the fibrous layer, retract and seed cholesteatoma; growth factors (EGF, FGF) speed closure {c('sp_tmp')}.",
 lambda c:f"**Poor healing:** large or total, marginal, burn or slag injuries, tympanosclerosis, malleus injury and ongoing infection {c('sp_tmp')}.",
 lambda c:f"**Organ:** hearing loss tracks perforation size; loss beyond what the hole explains suggests ossicular damage {c('sp_tmp')}.",
]),
('Presenting findings',[
 lambda c:f"**Acute:** sudden pain, bloody or watery otorrhea, hearing loss, tinnitus, sometimes vertigo {c('sp_tmp')}.",
 lambda c:f"**Chronic:** often silent or mild hearing loss, found on routine exam; recurrent otorrhea with water exposure {c('sp_tmp')}.",
 lambda c:f"**Document:** size, quadrant, central vs marginal, discharge, squamous debris and retraction pockets {c('sp_tmp')}.",
 lambda c:f"**Red flags:** vertigo, nystagmus, sensorineural loss or facial weakness after trauma (inner ear or temporal bone injury); marginal perforation or keratin debris (cholesteatoma) {c('sp_tmp')}.",
]),
('Differential diagnosis',[
 lambda c:f"**Retraction pocket or atelectatic neomembrane** that looks like a hole {c('sp_tmp')}.",
 lambda c:f"**CSOM:** perforation with persistent discharge {c('sp_tmp')}.",
 lambda c:f"**Cholesteatoma:** marginal or attic defect with keratin {c('sp_tmp')}.",
 lambda c:f"**Otitis externa:** canal discharge with an intact drum {c('sp_tmp')}.",
 lambda c:f"**Ossicular discontinuity:** conductive loss larger than the perforation predicts {c('sp_tmp')}.",
]),
('Complete workup',[
 lambda c:f"**Otomicroscopy:** confirms the perforation; large volume on tympanometry still needs visual confirmation {c('sp_tmp')}.",
 lambda c:f"**Audiometry:** pure-tone air and bone conduction before and after repair; tuning forks at bedside {c('sp_tmp')}.",
 lambda c:f"**CT temporal bone:** only for suspected ossicular injury, cholesteatoma or fracture {c('sp_tmp')}.",
 "**Test accuracy:** no diagnostic accuracy studies were found for these tests in perforation; otomicroscopy is the reference standard (evidence gap).",
]),
('Clinical decision-making pathway',[
 lambda c:f"**Step 1.** Acute traumatic perforation: keep the ear dry, avoid oral steroids, no routine oral antibiotics; check for inner ear injury {c('sp_tmp')}. Evidence: level 5.",
 lambda c:f"**Step 2.** Small acute perforation: watchful waiting or office paper patch; both heal most ears {c('duek2022')}. Evidence: level 3.",
 lambda c:f"**Step 3.** Moderate to large acute perforation: consider ofloxacin drops or FGF-2 with gelfoam {c('kutbi2024')}{c('cai2026')}. Evidence: level 1 to 2.",
 lambda c:f"**Step 4.** Perforation persists after watchful waiting, or is chronic: hearing aid or surgical repair based on size, symptoms and ear status {c('sp_tmp')}. Evidence: level 5.",
 lambda c:f"**Step 5.** Choose technique: patch, fat plug or butterfly cartilage for small holes; underlay or cartilage tympanoplasty for large ones {c('sp_tmp')}{c('huang2023')}. Evidence: level 2.",
]),
('Treatment',[
 lambda c:f"**Ofloxacin drops (traumatic):** higher closure (RR 1.18) and healing about 18 days faster than observation, with no hearing harm {c('kutbi2024')}.",
 lambda c:f"**Patching small acute holes:** healed 92% to 93% with a patch vs 67% to 97% with watchful waiting {c('duek2022')}.",
 lambda c:f"**Moderate to large traumatic holes:** FGF-2 with gelfoam ranked highest in a network meta-analysis; evidence is exploratory {c('cai2026')}.",
 lambda c:f"**Chronic perforation, regenerative:** gelatin sponge with bFGF and fibrin glue closed 75% at 16 weeks {c('kanemaru2021')}.",
 lambda c:f"**Type I tympanoplasty:** weighted closure 86.6%; better with perforations under 50% and cartilage grafts; children fail 5.8% more often {c('tan2016')}.",
 lambda c:f"**Children:** pooled closure 83.4%; age did not matter, but large perforations and an abnormal opposite ear predicted failure {c('hardman2015')}.",
 lambda c:f"**Graft:** cartilage 92% vs fascia 82% take, similar hearing {c('jalali2017')}. Endoscopic and microscopic repair have similar success; endoscopic has fewer wound infections {c('gkrinia2024')}.",
 lambda c:f"**Small perforations:** butterfly cartilage take is similar to conventional surgery and better than fat plug (OR 3.02), with shorter surgery {c('huang2023')}.",
]),
('Consultations and multidisciplinary care',[
 lambda c:f"**Otolaryngology:** nonhealing, large, marginal or infected perforations; trauma with vertigo or nerve signs {c('sp_tmp')}.",
 lambda c:f"**Audiology:** pre- and postrepair audiograms, hearing aids {c('sp_tmp')}.",
 lambda c:f"**Primary and emergency care:** dry ear precautions, recognize red flags {c('sp_tmp')}.",
]),
('Teaching pearls and practical tips',[
 "**Mnemonic DRY** (Otobrain mnemonic, not from the literature): Don't irrigate or give oral steroids, Recheck until healed, Yes to quinolone drops if dirty or large.",
 lambda c:f"**Pearl:** most traumatic perforations heal; watch for inner ear injury, not just the hole {c('sp_tmp')}.",
 lambda c:f"**Pearl:** conductive loss larger than expected for the hole suggests ossicular injury {c('sp_tmp')}.",
 lambda c:f"**Pitfall:** aminoglycoside or alcohol drops through a perforation {c('sp_tmp')}.",
 lambda c:f"**Pitfall:** operating on a child while the other ear has active effusion {c('hardman2015')}.",
]),
('Current research and recent advances',[
 lambda c:f"**Growth factors:** FGF-2 regimens close chronic and traumatic perforations in the office {c('kanemaru2021')}{c('cai2026')}.",
 lambda c:f"**Endoscopic and cartilage techniques:** shorter, less morbid surgery with similar take {c('gkrinia2024')}{c('huang2023')}.",
 lambda c:f"**Evidence gap:** traumatic trials come mostly from one region, are small and use different endpoints; long-term durability of regenerative closure is unknown {c('cai2026')}{c('kanemaru2021')}.",
]),
('Clinical examples',[
 lambda c:f"**Typical:** a 24-year-old is slapped on the left ear; he has pain, a small bloody discharge and a 2 mm anteroinferior perforation with a mild conductive loss and no vertigo. Dry ear precautions; healed at 6 weeks {c('sp_tmp')}{c('duek2022')}. (Composite case.)",
 lambda c:f"**Atypical:** a 10-year-old has a 40% central perforation 2 years after long-term tubes, with recurrent swimming-related otorrhea. Once the other ear is dry, she has cartilage tympanoplasty {c('kay2001')}{c('hardman2015')}{c('jalali2017')}. (Composite case.)",
]),
]
build('tympanic_membrane_perforation.json','tympanic-membrane-perforation','Tympanic membrane perforation','H72.90','A hole in the eardrum from infection, trauma or surgery; most acute traumatic perforations heal on their own, while chronic ones may need tympanoplasty.',refs,keys,S)
