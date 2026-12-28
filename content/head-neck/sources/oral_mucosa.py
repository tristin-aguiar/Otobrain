import sys, os; sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from hnlib import *
refs = [
 P('warnakulasuriya2021', '33128420', 'WHO Collaborating Centre consensus report', 'Guideline'),
 P('iocca2020', '31803979', 'Meta-analysis, 92 studies', '3'),
 P('lorenzopouso2022', '35488780', 'Meta-analysis, 10 studies (441 patients)', '3'),
 P('gonzalezmoles2021', '34638327', 'Meta-analysis, 23 studies (505 PVL patients)', '3'),
 P('li2020', '31895418', 'Meta-analysis, 46 studies', '3'),
 P('walsh2021', '34282854', 'Cochrane diagnostic review, 63 studies', '1'),
 P('lodi2016', '27471845', 'Cochrane review, 14 RCTs', '1'),
 P('dong2019', '30443884', 'Meta-analysis of observational studies', '3'),
 P('lodi2020', '32108333', 'Cochrane review, 35 RCTs', '1'),
 P('sankaranarayanan2005', '15936419', 'Cluster-randomized trial, 191,873 participants', '2'),
 P('cheung2021', '33449824', 'Reanalysis of cluster-randomized trial', '2'),
 P('skucas2023', '37436177', 'Systematic review of 34 RCTs', '2'),
 P('rai2022', '36362833', 'Systematic review and meta-analysis of RCTs', '2'),
]
keys = {'warnakulasuriya2021', 'iocca2020', 'lorenzopouso2022', 'gonzalezmoles2021', 'li2020', 'walsh2021', 'lodi2016', 'lodi2020', 'sankaranarayanan2005', 'cheung2021'}
S = [
('Epidemiology', [
 lambda c: f"**Lichen planus:** pooled prevalence 0.89% in the general population; higher in women (1.55% vs 1.11%) and after age 40 (1.90% vs 0.62%) {c('li2020')}.",
 lambda c: f"**Transformation risk by lesion:** lichen planus 1.4%, oral lichenoid lesions 3.8%, submucous fibrosis 5.2%, leukoplakia 9.5%, erythroplakia 33.1%, proliferative verrucous leukoplakia (PVL) 49.5% {c('iocca2020')}.",
 "**Aphthous ulcers** are the most common oral mucosal disease; **candidiasis** is the most common oral fungal infection (standard teaching).",
]),
('Pathophysiology', [
 lambda c: f"**Oral potentially malignant disorders (OPMD, WHO 2020):** leukoplakia, erythroplakia, PVL, lichen planus, oral lichenoid lesions, chronic graft-versus-host disease, submucous fibrosis, reverse-smoker palatal lesions, lupus and dyskeratosis congenita {c('warnakulasuriya2021')}.",
 lambda c: f"**Dysplasia drives risk:** moderate or severe dysplasia has 2.4 times the odds of transformation of mild; annual risk 1.7% for mild and 3.57% for severe {c('iocca2020')}.",
 lambda c: f"**Lichen planus:** chronic T cell-mediated disease; erosive forms cause pain {c('lodi2020')}.",
 "**Aphthous ulcers:** immune-mediated, triggered by trauma, stress, nutritional deficiency (iron, B12, folate), celiac or inflammatory bowel disease, Behçet disease, HIV (standard teaching).",
 "**Candidiasis:** overgrowth of commensal Candida with dentures, inhaled steroids, antibiotics, diabetes, xerostomia or immunosuppression (standard teaching).",
]),
('Presenting findings', [
 "**Leukoplakia:** white patch that cannot be wiped off and is not another defined condition; homogeneous (flat, uniform) or non-homogeneous (speckled, nodular, verrucous) (standard teaching).",
 lambda c: f"**Erythroplakia:** red velvety patch; 42.8% were already carcinoma at first biopsy {c('lorenzopouso2022')}.",
 lambda c: f"**PVL:** multifocal, slowly spreading verrucous white plaques, often gingival, in older women {c('gonzalezmoles2021')}.",
 "**Lichen planus:** bilateral lacy white striae (Wickham striae) on buccal mucosa; erosive form with painful erythema; check skin, nails, genitals (standard teaching).",
 "**Candidiasis:** wipeable white plaques (pseudomembranous), red atrophic patches under dentures, angular cheilitis (standard teaching).",
 "**Aphthae:** round shallow ulcers with a yellow base and red halo on non-keratinized mucosa; minor (under 1 cm, heal in 1 to 2 weeks), major, herpetiform (standard teaching).",
 "**Red flags for cancer:** a lesion over 3 weeks, induration, red or speckled areas, fixation, nodes, unexplained numbness.",
]),
('Differential diagnosis', [
 "**White:** frictional keratosis, linea alba, leukoedema, candidiasis, hairy leukoplakia (EBV, HIV), lichen planus, leukoplakia, SCC (standard teaching).",
 "**Red:** erythroplakia, atrophic candidiasis, erosive lichen planus, geographic tongue, vitamin deficiency (standard teaching).",
 "**Ulcers:** aphthae, trauma, herpes, pemphigus and pemphigoid, Behçet, drug reaction, TB, syphilis, SCC (standard teaching).",
 lambda c: f"**Lichenoid lesions:** reactions to dental amalgam or drugs and graft-versus-host disease are now OPMDs {c('warnakulasuriya2021')}.",
]),
('Complete workup', [
 lambda c: f"**Biopsy is the reference standard:** no adjunct replaces it; cytology sensitivity 0.90 and specificity 0.94; vital staining 0.86 and 0.68; light-based tools 0.87 and 0.50 {c('walsh2021')}.",
 "**Where to biopsy:** the reddest, most nodular or most indurated area; map large or multifocal lesions; direct immunofluorescence for suspected pemphigus or pemphigoid (standard practice).",
 "**Aphthae:** blood count, iron studies, B12, folate, celiac serology if severe or new in adulthood (standard practice).",
 "**Candidiasis:** usually clinical; smear or culture if refractory; check glucose and HIV when no cause is obvious (standard practice).",
]),
('Clinical decision-making pathway', [
 lambda c: f"**Step 1.** Remove irritants and treat candidiasis, then re-examine in 2 to 3 weeks; biopsy anything persistent {c('walsh2021')}. Evidence: level 1 (diagnostic).",
 lambda c: f"**Step 2.** Leukoplakia: biopsy, stop tobacco and alcohol, and excise if dysplastic or non-homogeneous {c('iocca2020')}{c('lodi2016')}. Evidence: level 3.",
 lambda c: f"**Step 3.** Erythroplakia: biopsy and excise; treat as high risk {c('lorenzopouso2022')}. Evidence: level 3.",
 lambda c: f"**Step 4.** Lichen planus: topical corticosteroids for symptoms; follow up for transformation {c('lodi2020')}{c('iocca2020')}. Evidence: level 1 to 3.",
 lambda c: f"**Step 5.** PVL: close lifelong surveillance with repeated biopsies {c('gonzalezmoles2021')}. Evidence: level 3.",
]),
('Treatment', [
 lambda c: f"**Leukoplakia:** no treatment has been shown to prevent cancer; vitamin A and beta carotene may heal lesions but relapse is common; surgery has never been tested against no treatment {c('lodi2016')}.",
 lambda c: f"**CO2 laser:** transformation after laser was 4.50%, similar to untreated series, so surveillance continues after treatment {c('dong2019')}.",
 lambda c: f"**Lichen planus:** topical corticosteroids in adhesive base may resolve pain more than placebo (RR 1.91, low certainty); tacrolimus may be more effective for pain (very low certainty) {c('lodi2020')}.",
 "**Typical regimens (standard practice, not from the cited abstracts):** clobetasol 0.05% gel 2 to 3 times daily for lichen planus or major aphthae; dexamethasone 0.5 mg/5 mL swish and spit; nystatin suspension 100,000 units/mL, 5 mL four times daily, or clotrimazole troches 10 mg five times daily for 14 days; fluconazole 100 to 200 mg daily for 7 to 14 days for moderate disease.",
 lambda c: f"**Candidiasis:** nystatin was as effective as photodynamic therapy for denture stomatitis {c('rai2022')}.",
 lambda c: f"**Aphthae:** topical agents speed healing and ease pain but rarely reduce recurrence; consider systemic therapy for continuous disease {c('skucas2023')}.",
]),
('Consultations and multidisciplinary care', [
 lambda c: f"**Oral medicine and oral pathology** for OPMD surveillance {c('warnakulasuriya2021')}.",
 "**Dermatology** (skin or genital lichen planus, pemphigus), **gastroenterology** (celiac, IBD), **rheumatology** (Behçet), **dentistry** (dentures, amalgam) (standard practice).",
 lambda c: f"**Tobacco and alcohol cessation** for every OPMD patient {c('lodi2016')}.",
]),
('Teaching pearls and practical tips', [
 "**Mnemonic RED WHITE** (Otobrain mnemonic, not from the literature): Red is worse than white, Erythroplakia is often already cancer, Dysplasia grade drives risk; Wipe off means candida, Habits must stop, Inspect at 2 to 3 weeks, Take a biopsy, Ever after surveillance.",
 lambda c: f"**Pearl:** erythroplakia carries the highest risk among single lesions (33.1%), PVL the highest overall (49.5%) {c('iocca2020')}.",
 lambda c: f"**Pearl:** screening by visual inspection cut oral cancer deaths in tobacco or alcohol users (rate ratio 0.66) {c('sankaranarayanan2005')}.",
 lambda c: f"**Pitfall:** trusting a brush cytology or light-based test instead of a biopsy {c('walsh2021')}.",
 lambda c: f"**Pitfall:** discharging a patient after laser removal of leukoplakia {c('dong2019')}.",
]),
('Current research and recent advances', [
 lambda c: f"**Risk-based screening:** limiting screening to tobacco or alcohol users kept most of the 27% mortality reduction while halving the number needed to screen (1,029 vs 2,043) {c('cheung2021')}.",
 lambda c: f"**New OPMDs:** oral lichenoid lesions and chronic graft-versus-host disease added in 2020 {c('warnakulasuriya2021')}.",
 lambda c: f"**Evidence gap:** no RCT shows that excising leukoplakia prevents cancer {c('lodi2016')}.",
]),
('Clinical examples', [
 lambda c: f"**Typical:** a 64-year-old smoker has a 2 cm white plaque on the lateral tongue that does not wipe off. Biopsy: moderate dysplasia. Smoking cessation, excision, and surveillance every 3 to 6 months {c('iocca2020')}{c('lodi2016')}. (Composite case.)",
 lambda c: f"**Atypical:** a 70-year-old nonsmoking woman has slowly spreading verrucous white plaques on the gingiva over 8 years despite repeated excisions. Diagnosis: PVL; lifelong surveillance because of about 50% transformation {c('gonzalezmoles2021')}{c('iocca2020')}. (Composite case.)",
]),
]
build('oral_mucosal_lesions.json', 'oral-mucosal-lesions', 'Oral mucosal lesions', 'K13.70', 'White, red and ulcerative lesions of the oral mucosa, including oral potentially malignant disorders (leukoplakia, erythroplakia, proliferative verrucous leukoplakia, lichen planus), candidiasis and aphthous ulcers.', refs, keys, S, subsite=3)
