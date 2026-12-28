import sys; sys.path.insert(0,'/tmp/w')
from olib import *
refs=[
 P('bhattacharyya2017','28248609','10.1177/0194599816689667','Bhattacharyya N, Gubbels SP, Schwartz SR, et al','Clinical Practice Guideline: Benign Paroxysmal Positional Vertigo (Update)','Otolaryngol Head Neck Surg',2017,'AAO-HNSF clinical practice guideline','Guideline'),
 P('vonbrevern2015','26756126','10.3233/VES-150553','von Brevern M, Bertholon P, Brandt T, et al','Benign paroxysmal positional vertigo: Diagnostic criteria','J Vestib Res',2015,'International consensus (Bárány Society)','5'),
 SP('sp_bppv','NBK470308','Koshi EJ, Sutton AE','Benign Paroxysmal Positional Vertigo',2025),
 P('vonbrevern2007','17135456','10.1136/jnnp.2006.100420','von Brevern M, Radtke A, Lezius F, et al','Epidemiology of benign paroxysmal positional vertigo: a population based study','J Neurol Neurosurg Psychiatry',2007,'Population-based cross-sectional study','2'),
 P('hilton2014','25485940','10.1002/14651858.CD003162.pub3','Hilton MP, Pinder DK','The Epley (canalith repositioning) manoeuvre for benign paroxysmal positional vertigo','Cochrane Database Syst Rev',2014,'Cochrane review, 11 RCTs (745 patients)','1'),
 P('li2022','34999620','10.1097/MAO.0000000000003464','Li D, Cheng D, Yang W, et al','Current Therapies in Patients With Posterior Semicircular Canal BPPV, a Systematic Review and Network Meta-analysis','Otol Neurotol',2022,'Network meta-analysis, 41 RCTs','1'),
 P('xin2026','41704888','10.3389/fneur.2026.1762375','Xin H, Fang N, Wu M','Comparative efficacy and safety of repositioning maneuvers for posterior canal benign paroxysmal positional vertigo: a network meta-analysis','Front Neurol',2026,'Network meta-analysis, 20 RCTs (2,089 patients)','1'),
 P('alashram2024','38705895','10.1007/s00405-024-08712-y','Alashram AR','Gufoni maneuver for treatment of horizontal canal benign paroxysmal positional vertigo: a systematic review of randomized controlled trials','Eur Arch Otorhinolaryngol',2024,'Systematic review, 10 RCTs (1,025 patients)','1'),
 P('jeong2020','32759193','10.1212/WNL.0000000000010343','Jeong SH, Kim JS, Kim HJ, et al','Prevention of benign paroxysmal positional vertigo with vitamin D supplementation: A randomized trial','Neurology',2020,'Multicenter RCT, 1,050 patients','2'),
 P('jeong2022','32767116','10.1007/s00415-020-09952-8','Jeong SH, Lee SU, Kim JS','Prevention of recurrent benign paroxysmal positional vertigo with vitamin D supplementation: a meta-analysis','J Neurol',2022,'Meta-analysis, 5 trials (1,250 participants)','2'),
]
keys={'bhattacharyya2017','vonbrevern2015','vonbrevern2007','hilton2014','li2022','xin2026','alashram2024','jeong2020'}
S=[
('Epidemiology',[
 lambda c:f"**Population:** lifetime prevalence 2.4%, 1-year prevalence 1.6%, 1-year incidence 0.6%; 8% of people with moderate or severe dizziness; median episode 2 weeks {c('vonbrevern2007')}.",
 lambda c:f"**Burden:** 86% sought care or missed work or activities, but only 8% got effective treatment {c('vonbrevern2007')}.",
 lambda c:f"**Risk factors:** age, migraine, hypertension, hyperlipidemia, stroke {c('vonbrevern2007')}; female sex, head trauma (7% to 17% of cases, the commonest secondary cause), osteoporosis, low vitamin D, bed rest, vestibular neuritis; 50% to 70% are idiopathic {c('sp_bppv')}.",
]),
('Pathophysiology',[
 lambda c:f"**Molecular:** calcium carbonate otoconia detach from the utricle; links to low bone density and vitamin D deficiency suggest disordered calcium metabolism {c('sp_bppv')}{c('jeong2020')}.",
 lambda c:f"**Canalolithiasis:** free debris moves in a canal with gravity, dragging endolymph and deflecting the cupula; brief vertigo with latency and fatigue {c('sp_bppv')}.",
 lambda c:f"**Cupulolithiasis:** debris stuck to the cupula makes it gravity-sensitive; nystagmus lasts as long as the position is held {c('sp_bppv')}.",
 lambda c:f"**Organ:** the posterior canal is most affected because it is lowest when upright and supine; lateral and anterior canal forms are less common {c('sp_bppv')}{c('bhattacharyya2017')}.",
]),
('Presenting findings',[
 lambda c:f"**History:** brief spinning vertigo triggered by lying down, rolling over in bed, looking up or bending; recurrent episodes; many feel unsteady between spells {c('sp_bppv')}.",
 lambda c:f"**Posterior canal (Dix-Hallpike):** torsional upbeating nystagmus with the affected ear down, after a 5 to 20 second latency, lasting under 60 seconds and fatiguing {c('bhattacharyya2017')}{c('sp_bppv')}.",
 lambda c:f"**Lateral canal (supine roll test):** horizontal geotropic or apogeotropic nystagmus {c('bhattacharyya2017')}{c('sp_bppv')}.",
 lambda c:f"**Red flags:** pure downbeat or direction-changing nystagmus without latency or fatigue, hearing loss, other neurologic signs, or failure of repeated maneuvers (central positional vertigo, posterior circulation stroke) {c('sp_bppv')}{c('bhattacharyya2017')}.",
]),
('Differential diagnosis',[
 lambda c:f"**Vestibular migraine, Ménière disease, vestibular neuritis or labyrinthitis** {c('sp_bppv')}.",
 lambda c:f"**Posterior circulation TIA or stroke, multiple sclerosis, central positional vertigo** {c('sp_bppv')}.",
 lambda c:f"**Orthostatic hypotension, anxiety, cervicogenic dizziness, superior canal dehiscence** {c('sp_bppv')}.",
]),
('Complete workup',[
 lambda c:f"**Dix-Hallpike:** the diagnostic standard for posterior canal BPPV (strong recommendation) {c('bhattacharyya2017')}{c('sp_bppv')}.",
 lambda c:f"**Supine roll test:** if the history fits and Dix-Hallpike shows horizontal or no nystagmus; it lateralizes the ear in 95.6% of geotropic and 75% of apogeotropic cases {c('bhattacharyya2017')}{c('sp_bppv')}.",
 lambda c:f"**No imaging or vestibular testing** when diagnostic criteria are met and nothing is atypical {c('bhattacharyya2017')}.",
 lambda c:f"**Diagnostic criteria:** the Bárány Society defines canal- and mechanism-specific types, including probable and emerging forms {c('vonbrevern2015')}.",
 lambda c:f"**Accuracy:** the guideline and StatPearls give no pooled sensitivity or specificity for Dix-Hallpike against an independent standard; this is an evidence gap {c('bhattacharyya2017')}{c('sp_bppv')}.",
]),
('Clinical decision-making pathway',[
 lambda c:f"**Step 1.** Positional vertigo: Dix-Hallpike both sides; if negative or horizontal, supine roll test {c('bhattacharyya2017')}. Evidence: guideline, strong.",
 lambda c:f"**Step 2.** Screen for red flags and fall risk; image only if findings are atypical {c('bhattacharyya2017')}. Evidence: guideline.",
 lambda c:f"**Step 3.** Posterior canal: Epley or Semont maneuver; no postural restrictions afterward {c('bhattacharyya2017')}{c('xin2026')}. Evidence: level 1, strong.",
 lambda c:f"**Step 4.** Lateral canal: barbecue roll or Gufoni maneuver; refer anterior or lateral canal cases to a specialist if unsure {c('alashram2024')}{c('sp_bppv')}. Evidence: level 1 to 5.",
 lambda c:f"**Step 5.** Reassess within 1 month; persistent symptoms need evaluation for unresolved BPPV or a central or other vestibular cause {c('bhattacharyya2017')}. Evidence: guideline.",
]),
('Treatment',[
 lambda c:f"**Epley vs sham or control:** complete resolution 56% vs 21% (OR 4.42); Dix-Hallpike conversion to negative OR 9.62; no difference vs Semont {c('hilton2014')}.",
 lambda c:f"**Network meta-analyses:** Epley and Semont are best for cure at short term and the only ones still effective at 1 month; Brandt-Daroff is inferior {c('li2022')}{c('xin2026')}.",
 lambda c:f"**Lateral canal:** Gufoni beat sham but not other maneuvers such as barbecue roll {c('alashram2024')}.",
 lambda c:f"**Medication:** no routine vestibular suppressants (strong recommendation against); meclizine 25 to 100 mg a day only for short-term severe nausea {c('bhattacharyya2017')}{c('sp_bppv')}.",
 lambda c:f"**Vitamin D and calcium:** vitamin D 400 IU with calcium carbonate 500 mg twice daily for 1 year (given when vitamin D was under 20 ng/mL) cut recurrences from 1.10 to 0.83 per person-year (NNT 3.7) {c('jeong2020')}; pooled RR 0.37 {c('jeong2022')}.",
 lambda c:f"**Vestibular rehabilitation and observation:** options {c('bhattacharyya2017')}.",
 lambda c:f"**Surgery:** posterior canal occlusion or singular neurectomy in under 1% of refractory cases {c('sp_bppv')}.",
]),
('Consultations and multidisciplinary care',[
 lambda c:f"**Primary and emergency care:** diagnose and treat at the first visit {c('bhattacharyya2017')}.",
 lambda c:f"**Vestibular physical therapy:** maneuvers, rehabilitation, fall prevention {c('bhattacharyya2017')}{c('sp_bppv')}.",
 lambda c:f"**Otology or neurology:** atypical nystagmus, refractory or non-posterior canal disease {c('sp_bppv')}.",
]),
('Teaching pearls and practical tips',[
 "**Mnemonic LIFT** (Otobrain mnemonic, not from the literature): Latency, Intensity crescendo, Fatigues, Torsional upbeat toward the down ear.",
 lambda c:f"**Pearl:** treat at the visit; one Epley clears the Dix-Hallpike in most patients {c('hilton2014')}.",
 lambda c:f"**Pearl:** no need for head-up sleeping or collars after the maneuver {c('bhattacharyya2017')}.",
 lambda c:f"**Pitfall:** prescribing meclizine instead of a maneuver {c('bhattacharyya2017')}.",
 lambda c:f"**Pitfall:** calling atypical positional nystagmus BPPV and missing a cerebellar lesion {c('sp_bppv')}.",
]),
('Current research and recent advances',[
 lambda c:f"**Vitamin D:** supplementation for patients with frequent recurrences and low levels {c('jeong2020')}{c('jeong2022')}.",
 lambda c:f"**Maneuver rankings:** 2026 network meta-analysis confirms Epley and Semont as first line {c('xin2026')}.",
 lambda c:f"**Recurrence:** about 15% a year and 50% at 40 months in one series {c('sp_bppv')}.",
 lambda c:f"**Evidence gap:** recurrence-prevention trials are low quality, and lateral and anterior canal trials are few {c('xin2026')}{c('alashram2024')}.",
]),
('Clinical examples',[
 lambda c:f"**Typical:** a 64-year-old woman has 10 to 20 second spins when rolling to the right in bed. Right Dix-Hallpike gives torsional upbeating nystagmus after a short latency. One Epley ends her symptoms {c('bhattacharyya2017')}{c('hilton2014')}. (Composite case.)",
 lambda c:f"**Atypical:** a 58-year-old has positional vertigo with persistent downbeat nystagmus in every head-hanging position, no latency and no fatigue, plus mild gait ataxia. MRI shows a cerebellar lesion (central positional vertigo) {c('sp_bppv')}{c('bhattacharyya2017')}. (Composite case.)",
]),
]
build('bppv.json','benign-paroxysmal-positional-vertigo','Benign paroxysmal positional vertigo','H81.10','Brief, recurrent vertigo triggered by head position, caused by displaced otoconia in a semicircular canal (usually posterior); the most common peripheral vestibular disorder.',refs,keys,S)
