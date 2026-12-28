import sys; sys.path.insert(0,'/tmp/w')
from olib import *
refs=[
 SP('sp_etd','NBK555908','Sutton AE, Ng J','Eustachian Tube Physiology and Dysfunction',2026),
 P('schilder2015','26347263','10.1111/coa.12475','Schilder AG, Bhutta MF, Butler CC, et al','Eustachian tube dysfunction: consensus statement on definition, types, clinical presentation and diagnosis','Clin Otolaryngol',2015,'International expert consensus','5'),
 P('tucci2019','31161864','10.1177/0194599819848423','Tucci DL, McCoul ED, Rosenfeld RM, et al','Clinical Consensus Statement: Balloon Dilation of the Eustachian Tube','Otolaryngol Head Neck Surg',2019,'AAO-HNSF clinical consensus statement (Delphi)','5'),
 P('swords2025','40008607','10.1002/14651858.CD013429.pub2','Swords C, Smith ME, Patel A, et al','Balloon dilatation of the Eustachian tube for obstructive Eustachian tube dysfunction in adults','Cochrane Database Syst Rev',2025,'Cochrane review, 9 RCTs (684 participants)','1'),
 P('poe2018','28940574','10.1002/lary.26827','Poe D, Anand V, Dean M, et al','Balloon dilation of the eustachian tube for dilatory dysfunction: A randomized controlled trial','Laryngoscope',2018,'Multicenter RCT, 2:1, 211 analyzed','2'),
 P('meyer2018','29912819','10.1097/MAO.0000000000001853','Meyer TA, O\'Malley EM, Schlosser RJ, et al','A Randomized Controlled Trial of Balloon Dilation as a Treatment for Persistent Eustachian Tube Dysfunction With 1-Year Follow-Up','Otol Neurotol',2018,'Multicenter RCT, 60 participants','2'),
 P('raj2026','40944547','10.1002/lary.70131','Raj P, Karanth TK, Poe D','Balloon Dilation of the Eustachian Tube for Adults With Chronic Obstructive Eustachian Tube Dysfunction: A Meta-Analysis','Laryngoscope',2026,'Meta-analysis of RCTs','1'),
 P('mccoul2012','22374681','10.1002/lary.23223','McCoul ED, Anand VK, Christos PJ','Validating the clinical assessment of eustachian tube dysfunction: The Eustachian Tube Dysfunction Questionnaire (ETDQ-7)','Laryngoscope',2012,'Validation study, 75 patients','3'),
 P('llewellyn2014','25029951','10.3310/hta18460','Llewellyn A, Norman G, Harden M, et al','Interventions for adult Eustachian tube dysfunction: a systematic review','Health Technol Assess',2014,'Systematic review (HTA), 19 studies','2'),
 P('juszczak2019','30644666','10.1002/alr.22275','Juszczak H, Aubin-Pouliot A, Sharon JD, et al','Sinonasal risk factors for eustachian tube dysfunction: Cross-sectional findings from NHANES 2011-2012','Int Forum Allergy Rhinol',2019,'Cross-sectional (NHANES), 1,253 adults','3'),
 P('khan2026','41776716','10.1177/19160216251407935','Khan U, Nam YSJ, MacKay C, et al','Balloon Dilation for Chronic Eustachian Tube Dysfunction Under Local and General Anesthesia: A Systematic Review and Meta-Analysis','J Otolaryngol Head Neck Surg',2026,'Systematic review and meta-analysis, 6 studies','2'),
 P('pak2025','39666743','10.1097/MAO.0000000000004373','Pak KY, Cutri RM, Nadeem W, et al','GLP-1 Receptor Agonist Induced Eustachian Tube Dysfunction: Database and Systematic Review of Otolaryngologic Adverse Events','Otol Neurotol',2025,'Case report, FAERS database and systematic review','4'),
]
keys={'schilder2015','tucci2019','swords2025','poe2018','meyer2018','raj2026','mccoul2012','llewellyn2014'}
S=[
('Epidemiology',[
 lambda c:f"**Adults:** about 4.6% of US adults (nearly 11 million); more common with age and in men {c('sp_etd')}.",
 lambda c:f"**Adolescents:** obstructive ETD in about 4.4% of US 12- to 19-year-olds {c('sp_etd')}.",
 lambda c:f"**Associations:** persistent cold or flu (OR 2.15) and hay fever (OR 1.71) were linked to abnormal tympanometry in NHANES {c('juszczak2019')}.",
 lambda c:f"**Transient ETD** with colds, flying or diving is near universal and self-limited {c('sp_etd')}.",
]),
('Pathophysiology',[
 lambda c:f"**Normal function:** the cartilaginous tube is closed at rest and opens with swallowing and yawning through the tensor veli palatini; it ventilates, drains and protects the middle ear {c('sp_etd')}.",
 lambda c:f"**Cellular:** in chronic inflammation the mucosa shows edema, goblet cell hyperplasia and poor mucociliary clearance {c('sp_etd')}.",
 lambda c:f"**Dilatory (obstructive):** mucosal edema (URI, allergy, sinusitis), adenoids, cleft palate or a nasopharyngeal mass block opening; mucosa absorbs middle ear gas, so negative pressure retracts the drum and draws in effusion {c('sp_etd')}.",
 lambda c:f"**Baro-challenge:** the tube cannot open fast enough for flying or diving; exam is normal between challenges {c('sp_etd')}{c('schilder2015')}.",
 lambda c:f"**Patulous:** the tube stays open at rest after loss of peritubal tissue (weight loss, dehydration), so voice and breathing are heard in the ear {c('sp_etd')}.",
 lambda c:f"**Children:** a shorter, more horizontal, immature tube explains higher rates of effusion and otitis media {c('sp_etd')}.",
]),
('Presenting findings',[
 lambda c:f"**Symptoms:** aural fullness or pressure, popping, muffled hearing, tinnitus, pain {c('sp_etd')}{c('schilder2015')}.",
 lambda c:f"**Patulous clues:** autophony of voice and breathing, better lying down or with a cold; the drum moves with breathing {c('sp_etd')}.",
 lambda c:f"**Exam (dilatory):** retracted drum, reduced mobility or effusion {c('sp_etd')}.",
 lambda c:f"**Red flag:** persistent unilateral ETD or effusion in an adult needs nasopharyngoscopy to exclude a mass, including nasopharyngeal carcinoma {c('sp_etd')}.",
]),
('Differential diagnosis',[
 lambda c:f"**Nasopharyngeal mass:** unilateral effusion in an adult {c('sp_etd')}.",
 lambda c:f"**Temporomandibular disorder:** fullness with jaw pain {c('sp_etd')}.",
 lambda c:f"**Inner ear disease (Ménière disease, sudden hearing loss):** fullness with sensorineural loss or vertigo {c('sp_etd')}.",
 lambda c:f"**Superior semicircular canal dehiscence:** autophony that mimics patulous ETD {c('sp_etd')}.",
 lambda c:f"**Otitis media with effusion and adhesive otitis:** downstream results of dilatory ETD {c('sp_etd')}.",
]),
('Complete workup',[
 lambda c:f"**No gold standard:** diagnosis combines history, otoscopy, tympanometry, audiometry and nasal endoscopy {c('sp_etd')}{c('schilder2015')}.",
 lambda c:f"**Tympanometry:** type C supports negative pressure; type B means effusion; normal results do not exclude baro-challenge ETD {c('sp_etd')}.",
 lambda c:f"**ETDQ-7:** 7-item symptom score; internal consistency 0.71, test-retest 0.78; separates ETD from controls but does not diagnose ETD on its own {c('mccoul2012')}{c('sp_etd')}.",
 lambda c:f"**Valsalva:** a successful Valsalva is neither sensitive nor specific {c('sp_etd')}.",
 lambda c:f"**Tubomanometry and sonotubometry:** tertiary centers only {c('sp_etd')}.",
 lambda c:f"**Imaging:** not routine; CT or MRI for suspected masses or skull base disease {c('sp_etd')}.",
]),
('Clinical decision-making pathway',[
 lambda c:f"**Step 1.** Name the phenotype (dilatory, baro-challenge or patulous); they need different treatment {c('schilder2015')}{c('sp_etd')}. Evidence: consensus.",
 lambda c:f"**Step 2.** Acute (under 3 months): observe, autoinflate, treat the nose {c('sp_etd')}. Evidence: level 5.",
 lambda c:f"**Step 3.** Chronic (over 3 months) or troublesome: specialist assessment with endoscopy, tympanometry and audiometry {c('sp_etd')}{c('tucci2019')}. Evidence: consensus.",
 lambda c:f"**Step 4.** Refractory dilatory ETD in adults: balloon dilation or tympanostomy tube {c('tucci2019')}{c('swords2025')}. Evidence: level 1, low certainty.",
 lambda c:f"**Step 5.** Patulous ETD: stop decongestants, hydrate, address weight loss; never balloon dilate {c('sp_etd')}. Evidence: level 5.",
]),
('Treatment',[
 lambda c:f"**Medical therapy:** a single RCT found nasal steroids did not improve symptoms or middle ear function; decongestants give only very short-term benefit {c('llewellyn2014')}. Treat allergy for its own sake {c('sp_etd')}.",
 lambda c:f"**Avoid:** prolonged topical decongestants (rhinitis medicamentosa) and antibiotics {c('sp_etd')}.",
 lambda c:f"**Balloon dilation vs medical care (Poe RCT):** normal tympanogram at 6 weeks in 51.8% vs 13.9%; ETDQ-7 normalized in 56.2% vs 8.5%; no device-related serious events {c('poe2018')}.",
 lambda c:f"**Balloon dilation (Meyer RCT):** ETDQ-7 fell 2.9 vs 0.6 points at 6 weeks, held at 12 months; 72% done in the office under local {c('meyer2018')}.",
 lambda c:f"**Cochrane:** vs non-surgical care, balloon dilation may lower ETDQ-7 by 1.66 points up to 3 months and improve tympanometry (RR 2.51), low to very low certainty {c('swords2025')}.",
 lambda c:f"**Meta-analysis:** type A tympanogram more likely after dilation (RR 4.68) {c('raj2026')}. Local anesthesia gives results similar to general {c('khan2026')}.",
 lambda c:f"**Tympanostomy tube:** bypasses the tube without fixing it; adenoidectomy helps selected children {c('sp_etd')}.",
]),
('Consultations and multidisciplinary care',[
 lambda c:f"**Otolaryngology:** chronic or unilateral symptoms, endoscopy, procedures {c('sp_etd')}.",
 lambda c:f"**Audiology:** audiometry and tympanometry {c('sp_etd')}.",
 lambda c:f"**Allergy:** allergic rhinitis {c('sp_etd')}.",
]),
('Teaching pearls and practical tips',[
 "**Mnemonic POP** (Otobrain mnemonic, not from the literature): Phenotype first, Obstruction needs a nasopharynx look in adults, Patulous gets no balloon or decongestant.",
 lambda c:f"**Pearl:** unilateral effusion in an adult means nasopharyngoscopy {c('sp_etd')}.",
 lambda c:f"**Pearl:** autophony relieved by lying down suggests patulous ETD {c('sp_etd')}.",
 lambda c:f"**Pitfall:** treating every case of fullness as ETD; rule out inner ear disease, TMJ and canal dehiscence first {c('sp_etd')}.",
 lambda c:f"**Pitfall:** relying on ETDQ-7 alone to choose balloon candidates {c('tucci2019')}{c('sp_etd')}.",
]),
('Current research and recent advances',[
 lambda c:f"**Office dilation:** local anesthesia protocols are safe and comparable to the operating room {c('khan2026')}.",
 lambda c:f"**GLP-1 agonists:** reports of patulous ETD with loss of tubal cushion bulk after rapid weight loss {c('pak2025')}.",
 lambda c:f"**Balloon dilation with tympanoplasty:** better air-bone gap closure in adhesive otitis media {c('raj2026')}.",
 lambda c:f"**Evidence gap:** no trial was at low risk of bias, sham data are minimal, and benefit beyond 3 months is uncertain {c('swords2025')}.",
]),
('Clinical examples',[
 lambda c:f"**Typical:** a 38-year-old with allergic rhinitis has 6 months of right ear fullness and popping despite nasal steroids. The drum is retracted, the tympanogram is type C and endoscopy is normal. He chooses balloon dilation {c('poe2018')}{c('tucci2019')}. (Composite case.)",
 lambda c:f"**Atypical:** a 52-year-old who lost 25 kg on a GLP-1 agonist hears her own voice and breathing in both ears, relieved by lying down; the drums move with breathing. She is counseled to avoid decongestants and to hydrate {c('pak2025')}{c('sp_etd')}. (Composite case.)",
]),
]
build('eustachian_tube_dysfunction.json','eustachian-tube-dysfunction','Eustachian tube dysfunction','H69.90','Failure of the Eustachian tube to open, regulate pressure or close properly; phenotypes are dilatory (obstructive), baro-challenge-induced and patulous.',refs,keys,S)
