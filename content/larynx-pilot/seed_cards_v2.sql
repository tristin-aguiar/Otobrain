insert into public.flashcards (key, item_type, item_id, kind, front, back, extra, tags, sort, published)
select 'larynx:unilateral-vocal-fold-paralysis:1', 'pathology', id, 'cloze', 'The recurrent laryngeal nerve supplies every intrinsic laryngeal muscle except the {{c1::cricothyroid}}, which is supplied by the {{c2::external branch of the superior laryngeal nerve}}.', '', '', array['larynx-pilot','unilateral-vocal-fold-paralysis']::text[], 1, false from public.pathology_entries where slug = 'unilateral-vocal-fold-paralysis'
on conflict (key) do update set front=excluded.front, back=excluded.back, extra=excluded.extra, kind=excluded.kind;
insert into public.flashcards (key, item_type, item_id, kind, front, back, extra, tags, sort, published)
select 'larynx:unilateral-vocal-fold-paralysis:2', 'pathology', id, 'cloze', 'The leading cause of vocal fold immobility today is {{c1::surgery}}; non-thyroid operations such as anterior cervical spine surgery and carotid endarterectomy outnumber thyroidectomy.', '', 'Tertiary series of 827 patients: 66% vs 33% of iatrogenic cases.', array['larynx-pilot','unilateral-vocal-fold-paralysis']::text[], 2, false from public.pathology_entries where slug = 'unilateral-vocal-fold-paralysis'
on conflict (key) do update set front=excluded.front, back=excluded.back, extra=excluded.extra, kind=excluded.kind;
insert into public.flashcards (key, item_type, item_id, kind, front, back, extra, tags, sort, published)
select 'larynx:unilateral-vocal-fold-paralysis:3', 'pathology', id, 'basic', 'Unexplained unilateral vocal fold paralysis: what should imaging cover?', 'The whole nerve course, from skull base through the thoracic inlet and aortic arch (add brain imaging if neurologic signs).', 'An expanded-field CT neck to the aortic arch found everything a separate chest CT found in 26 patients.', array['larynx-pilot','unilateral-vocal-fold-paralysis']::text[], 3, false from public.pathology_entries where slug = 'unilateral-vocal-fold-paralysis'
on conflict (key) do update set front=excluded.front, back=excluded.back, extra=excluded.extra, kind=excluded.kind;
insert into public.flashcards (key, item_type, item_id, kind, front, back, extra, tags, sort, published)
select 'larynx:unilateral-vocal-fold-paralysis:4', 'pathology', id, 'cloze', 'In unknown-cause UVFP, left-sided causes are usually in the {{c1::chest}} and right-sided causes in the {{c2::neck}}.', '', 'Imaging found a cause in 20.7% of 145 patients, most often malignancy.', array['larynx-pilot','unilateral-vocal-fold-paralysis']::text[], 4, false from public.pathology_entries where slug = 'unilateral-vocal-fold-paralysis'
on conflict (key) do update set front=excluded.front, back=excluded.back, extra=excluded.extra, kind=excluded.kind;
insert into public.flashcards (key, item_type, item_id, kind, front, back, extra, tags, sort, published)
select 'larynx:unilateral-vocal-fold-paralysis:5', 'pathology', id, 'cloze', 'Laryngeal EMG is most useful {{c1::4 weeks to 6 months}} after onset.', '', '', array['larynx-pilot','unilateral-vocal-fold-paralysis']::text[], 5, false from public.pathology_entries where slug = 'unilateral-vocal-fold-paralysis'
on conflict (key) do update set front=excluded.front, back=excluded.back, extra=excluded.extra, kind=excluded.kind;
insert into public.flashcards (key, item_type, item_id, kind, front, back, extra, tags, sort, published)
select 'larynx:unilateral-vocal-fold-paralysis:6', 'pathology', id, 'basic', 'Laryngeal EMG in UVFP: which result is more reliable, a poor-prognosis or a favorable one?', 'Poor-prognosis EMG (right 90.9% of the time). A favorable EMG predicted return of motion in only 55.6%.', 'Meta-analysis, 503 patients.', array['larynx-pilot','unilateral-vocal-fold-paralysis']::text[], 6, false from public.pathology_entries where slug = 'unilateral-vocal-fold-paralysis'
on conflict (key) do update set front=excluded.front, back=excluded.back, extra=excluded.extra, kind=excluded.kind;
insert into public.flashcards (key, item_type, item_id, kind, front, back, extra, tags, sort, published)
select 'larynx:unilateral-vocal-fold-paralysis:7', 'pathology', id, 'basic', 'Immobile vocal fold after intubation: what must you rule out before calling it nerve paralysis?', 'Arytenoid dislocation and cricoarytenoid joint fixation (palpate the arytenoid; EMG is normal in fixation).', '', array['larynx-pilot','unilateral-vocal-fold-paralysis']::text[], 7, false from public.pathology_entries where slug = 'unilateral-vocal-fold-paralysis'
on conflict (key) do update set front=excluded.front, back=excluded.back, extra=excluded.extra, kind=excluded.kind;
insert into public.flashcards (key, item_type, item_id, kind, front, back, extra, tags, sort, published)
select 'larynx:unilateral-vocal-fold-paralysis:8', 'pathology', id, 'basic', 'Do steroids speed recovery in idiopathic UVFP?', 'No. Steroid use was not linked to recovery after adjustment, and the hoarseness guideline recommends against routine steroids before the larynx is seen.', '', array['larynx-pilot','unilateral-vocal-fold-paralysis']::text[], 8, false from public.pathology_entries where slug = 'unilateral-vocal-fold-paralysis'
on conflict (key) do update set front=excluded.front, back=excluded.back, extra=excluded.extra, kind=excluded.kind;
insert into public.flashcards (key, item_type, item_id, kind, front, back, extra, tags, sort, published)
select 'larynx:unilateral-vocal-fold-paralysis:9', 'pathology', id, 'cloze', 'Among patients whose paralysis became permanent, {{c1::4.8%}} injected within 3 months later needed thyroplasty vs {{c2::71.4%}} injected after 6 months.', '', 'Retrospective, 66 patients. Argues for early injection.', array['larynx-pilot','unilateral-vocal-fold-paralysis']::text[], 9, false from public.pathology_entries where slug = 'unilateral-vocal-fold-paralysis'
on conflict (key) do update set front=excluded.front, back=excluded.back, extra=excluded.extra, kind=excluded.kind;
insert into public.flashcards (key, item_type, item_id, kind, front, back, extra, tags, sort, published)
select 'larynx:unilateral-vocal-fold-paralysis:10', 'pathology', id, 'basic', 'What does ansa cervicalis to RLN reinnervation restore, and what does it not?', 'Tone and bulk, not movement. It takes months, so bridge with an injection.', '', array['larynx-pilot','unilateral-vocal-fold-paralysis']::text[], 10, false from public.pathology_entries where slug = 'unilateral-vocal-fold-paralysis'
on conflict (key) do update set front=excluded.front, back=excluded.back, extra=excluded.extra, kind=excluded.kind;
insert into public.flashcards (key, item_type, item_id, kind, front, back, extra, tags, sort, published)
select 'larynx:unilateral-vocal-fold-paralysis:11', 'pathology', id, 'cloze', 'In the RCT of medialization vs reinnervation, reinnervation did better under age {{c1::52}}; medialization did better above it.', '', '24 patients; results similar overall at 12 months.', array['larynx-pilot','unilateral-vocal-fold-paralysis']::text[], 11, false from public.pathology_entries where slug = 'unilateral-vocal-fold-paralysis'
on conflict (key) do update set front=excluded.front, back=excluded.back, extra=excluded.extra, kind=excluded.kind;
insert into public.flashcards (key, item_type, item_id, kind, front, back, extra, tags, sort, published)
select 'larynx:unilateral-vocal-fold-paralysis:12', 'pathology', id, 'basic', 'When is arytenoid adduction added to medialization thyroplasty?', 'For a large posterior glottic gap or a vertical level difference between the folds.', '', array['larynx-pilot','unilateral-vocal-fold-paralysis']::text[], 12, false from public.pathology_entries where slug = 'unilateral-vocal-fold-paralysis'
on conflict (key) do update set front=excluded.front, back=excluded.back, extra=excluded.extra, kind=excluded.kind;
insert into public.flashcards (key, item_type, item_id, kind, front, back, extra, tags, sort, published)
select 'larynx:unilateral-vocal-fold-paralysis:13', 'pathology', id, 'cloze', 'UVFP was an independent risk factor for {{c1::pneumonia}} (hazard ratio 1.97); laryngoplasty was associated with fewer of them.', '', '', array['larynx-pilot','unilateral-vocal-fold-paralysis']::text[], 13, false from public.pathology_entries where slug = 'unilateral-vocal-fold-paralysis'
on conflict (key) do update set front=excluded.front, back=excluded.back, extra=excluded.extra, kind=excluded.kind;
insert into public.flashcards (key, item_type, item_id, kind, front, back, extra, tags, sort, published)
select 'larynx:vocal-fold-nodules:1', 'pathology', id, 'cloze', 'Nodules show heavy {{c1::fibronectin}} deposition in the superficial lamina propria and thick {{c2::collagen IV}} bands at the basement membrane zone.', '', 'Polyps and Reinke edema show little of either.', array['larynx-pilot','vocal-fold-nodules']::text[], 1, false from public.pathology_entries where slug = 'vocal-fold-nodules'
on conflict (key) do update set front=excluded.front, back=excluded.back, extra=excluded.extra, kind=excluded.kind;
insert into public.flashcards (key, item_type, item_id, kind, front, back, extra, tags, sort, published)
select 'larynx:vocal-fold-nodules:2', 'pathology', id, 'basic', 'Classic appearance of vocal fold nodules?', 'Bilateral, roughly symmetric swellings at the midmembranous fold (junction of anterior and middle thirds).', 'An asymmetric or unilateral lesion suggests cyst, polyp or neoplasm.', array['larynx-pilot','vocal-fold-nodules']::text[], 2, false from public.pathology_entries where slug = 'vocal-fold-nodules'
on conflict (key) do update set front=excluded.front, back=excluded.back, extra=excluded.extra, kind=excluded.kind;
insert into public.flashcards (key, item_type, item_id, kind, front, back, extra, tags, sort, published)
select 'larynx:vocal-fold-nodules:3', 'pathology', id, 'cloze', 'In school children aged 7 to 16, nodules were found in {{c1::21.6%}} of boys and {{c2::11.7%}} of girls.', '', '', array['larynx-pilot','vocal-fold-nodules']::text[], 3, false from public.pathology_entries where slug = 'vocal-fold-nodules'
on conflict (key) do update set front=excluded.front, back=excluded.back, extra=excluded.extra, kind=excluded.kind;
insert into public.flashcards (key, item_type, item_id, kind, front, back, extra, tags, sort, published)
select 'larynx:vocal-fold-nodules:4', 'pathology', id, 'cloze', 'AAO-HNS guideline: perform laryngoscopy when dysphonia fails to resolve within {{c1::4 weeks}}, or sooner if a serious cause is suspected.', '', 'Also before any voice therapy.', array['larynx-pilot','vocal-fold-nodules']::text[], 4, false from public.pathology_entries where slug = 'vocal-fold-nodules'
on conflict (key) do update set front=excluded.front, back=excluded.back, extra=excluded.extra, kind=excluded.kind;
insert into public.flashcards (key, item_type, item_id, kind, front, back, extra, tags, sort, published)
select 'larynx:vocal-fold-nodules:5', 'pathology', id, 'basic', 'Name the hoarseness guideline''s three "recommendations against" before the larynx is seen, plus the strong one.', 'No CT or MRI, no antireflux drugs, no routine steroids before laryngoscopy; strong recommendation against antibiotics.', 'Stachler 2018.', array['larynx-pilot','vocal-fold-nodules']::text[], 5, false from public.pathology_entries where slug = 'vocal-fold-nodules'
on conflict (key) do update set front=excluded.front, back=excluded.back, extra=excluded.extra, kind=excluded.kind;
insert into public.flashcards (key, item_type, item_id, kind, front, back, extra, tags, sort, published)
select 'larynx:vocal-fold-nodules:6', 'pathology', id, 'basic', 'First-line treatment of vocal fold nodules in adults and children?', 'Voice therapy (guideline strong recommendation).', '', array['larynx-pilot','vocal-fold-nodules']::text[], 6, false from public.pathology_entries where slug = 'vocal-fold-nodules'
on conflict (key) do update set front=excluded.front, back=excluded.back, extra=excluded.extra, kind=excluded.kind;
insert into public.flashcards (key, item_type, item_id, kind, front, back, extra, tags, sort, published)
select 'larynx:vocal-fold-nodules:7', 'pathology', id, 'cloze', 'In the pediatric RCT of 114 children, direct and indirect voice therapy {{c1::did not differ}}; nodules resolved in {{c2::11%}}.', '', 'Meaningful quality-of-life gain in 61% vs 53%.', array['larynx-pilot','vocal-fold-nodules']::text[], 7, false from public.pathology_entries where slug = 'vocal-fold-nodules'
on conflict (key) do update set front=excluded.front, back=excluded.back, extra=excluded.extra, kind=excluded.kind;
insert into public.flashcards (key, item_type, item_id, kind, front, back, extra, tags, sort, published)
select 'larynx:vocal-fold-nodules:8', 'pathology', id, 'basic', 'A "nodule" that does not respond to voice therapy: what should you suspect?', 'A different lesion, usually a cyst. Response to therapy is part of how nodules are defined.', '', array['larynx-pilot','vocal-fold-nodules']::text[], 8, false from public.pathology_entries where slug = 'vocal-fold-nodules'
on conflict (key) do update set front=excluded.front, back=excluded.back, extra=excluded.extra, kind=excluded.kind;
insert into public.flashcards (key, item_type, item_id, kind, front, back, extra, tags, sort, published)
select 'larynx:vocal-fold-nodules:9', 'pathology', id, 'cloze', 'After surgery for pediatric nodules, about {{c1::1 in 5}} recur (19% in a meta-analysis of 311 children).', '', '', array['larynx-pilot','vocal-fold-nodules']::text[], 9, false from public.pathology_entries where slug = 'vocal-fold-nodules'
on conflict (key) do update set front=excluded.front, back=excluded.back, extra=excluded.extra, kind=excluded.kind;
insert into public.flashcards (key, item_type, item_id, kind, front, back, extra, tags, sort, published)
select 'larynx:vocal-fold-nodules:10', 'pathology', id, 'cloze', 'Office lasers (KTP, pulsed dye, blue) for benign lesions had a complication rate of about {{c1::2.4%}}.', '', '41 studies.', array['larynx-pilot','vocal-fold-nodules']::text[], 10, false from public.pathology_entries where slug = 'vocal-fold-nodules'
on conflict (key) do update set front=excluded.front, back=excluded.back, extra=excluded.extra, kind=excluded.kind;
insert into public.flashcards (key, item_type, item_id, kind, front, back, extra, tags, sort, published)
select 'larynx:vocal-fold-nodules:11', 'pathology', id, 'basic', 'What is the best tool for judging mucosal pliability and characterizing benign lesions?', 'Videostroboscopy.', 'No published sensitivity or specificity separates nodules from cysts.', array['larynx-pilot','vocal-fold-nodules']::text[], 11, false from public.pathology_entries where slug = 'vocal-fold-nodules'
on conflict (key) do update set front=excluded.front, back=excluded.back, extra=excluded.extra, kind=excluded.kind;
insert into public.flashcards (key, item_type, item_id, kind, front, back, extra, tags, sort, published)
select 'larynx:vocal-fold-nodules:12', 'pathology', id, 'cloze', 'Teachers report a lifetime voice disorder about {{c1::twice}} as often as non-teachers (57.7% vs 28.8%).', '', '', array['larynx-pilot','vocal-fold-nodules']::text[], 12, false from public.pathology_entries where slug = 'vocal-fold-nodules'
on conflict (key) do update set front=excluded.front, back=excluded.back, extra=excluded.extra, kind=excluded.kind;
insert into public.flashcards (key, item_type, item_id, kind, front, back, extra, tags, sort, published)
select 'larynx:vocal-fold-polyp:1', 'pathology', id, 'cloze', 'Vocal fold polyps arise when phonatory strain ruptures small vessels in the {{c1::lamina propria}}, and the hemorrhage organizes.', '', '', array['larynx-pilot','vocal-fold-polyp']::text[], 1, false from public.pathology_entries where slug = 'vocal-fold-polyp'
on conflict (key) do update set front=excluded.front, back=excluded.back, extra=excluded.extra, kind=excluded.kind;
insert into public.flashcards (key, item_type, item_id, kind, front, back, extra, tags, sort, published)
select 'larynx:vocal-fold-polyp:2', 'pathology', id, 'basic', 'Three histologic types of vocal fold polyp?', 'Gelatinous (translucent), fibrous (organized) and angiomatous (hemorrhagic).', '', array['larynx-pilot','vocal-fold-polyp']::text[], 2, false from public.pathology_entries where slug = 'vocal-fold-polyp'
on conflict (key) do update set front=excluded.front, back=excluded.back, extra=excluded.extra, kind=excluded.kind;
insert into public.flashcards (key, item_type, item_id, kind, front, back, extra, tags, sort, published)
select 'larynx:vocal-fold-polyp:3', 'pathology', id, 'cloze', 'Angiomatous polyps predominate in {{c1::men}}; gelatinous polyps predominate in {{c2::women}}.', '', '', array['larynx-pilot','vocal-fold-polyp']::text[], 3, false from public.pathology_entries where slug = 'vocal-fold-polyp'
on conflict (key) do update set front=excluded.front, back=excluded.back, extra=excluded.extra, kind=excluded.kind;
insert into public.flashcards (key, item_type, item_id, kind, front, back, extra, tags, sort, published)
select 'larynx:vocal-fold-polyp:4', 'pathology', id, 'basic', 'Typical location and shape of a polyp vs nodules?', 'Exophytic lesion at the anterior free edge, unilateral or bilateral; nodules are bilateral and symmetric.', '', array['larynx-pilot','vocal-fold-polyp']::text[], 4, false from public.pathology_entries where slug = 'vocal-fold-polyp'
on conflict (key) do update set front=excluded.front, back=excluded.back, extra=excluded.extra, kind=excluded.kind;
insert into public.flashcards (key, item_type, item_id, kind, front, back, extra, tags, sort, published)
select 'larynx:vocal-fold-polyp:5', 'pathology', id, 'cloze', 'With voice therapy and observation, {{c1::38%}} of polyps resolved and 46% shrank; {{c2::81%}} of resolutions occurred by 8 months.', '', 'Best odds: women, small, short duration.', array['larynx-pilot','vocal-fold-polyp']::text[], 5, false from public.pathology_entries where slug = 'vocal-fold-polyp'
on conflict (key) do update set front=excluded.front, back=excluded.back, extra=excluded.extra, kind=excluded.kind;
insert into public.flashcards (key, item_type, item_id, kind, front, back, extra, tags, sort, published)
select 'larynx:vocal-fold-polyp:6', 'pathology', id, 'basic', 'Which polyps are most likely to resolve without surgery?', 'Small, recent polyps in women. Hemorrhagic polyps can also resolve (9 of 16 in one series).', '', array['larynx-pilot','vocal-fold-polyp']::text[], 6, false from public.pathology_entries where slug = 'vocal-fold-polyp'
on conflict (key) do update set front=excluded.front, back=excluded.back, extra=excluded.extra, kind=excluded.kind;
insert into public.flashcards (key, item_type, item_id, kind, front, back, extra, tags, sort, published)
select 'larynx:vocal-fold-polyp:7', 'pathology', id, 'basic', 'Office KTP photoangiolysis vs microlaryngoscopy for polyps?', 'Similar improvement in voice handicap and perceptual quality in 44 patients.', 'Transnasal office polypectomy also matched microlaryngoscopy at 6 weeks.', array['larynx-pilot','vocal-fold-polyp']::text[], 7, false from public.pathology_entries where slug = 'vocal-fold-polyp'
on conflict (key) do update set front=excluded.front, back=excluded.back, extra=excluded.extra, kind=excluded.kind;
insert into public.flashcards (key, item_type, item_id, kind, front, back, extra, tags, sort, published)
select 'larynx:vocal-fold-polyp:8', 'pathology', id, 'cloze', 'Intralesional steroid for polyps improved the voice handicap index by about {{c1::28}} points, with recurrence of {{c2::4% to 31%}}.', '', '6 studies, 321 patients; side effects resolved in 1 to 2 months.', array['larynx-pilot','vocal-fold-polyp']::text[], 8, false from public.pathology_entries where slug = 'vocal-fold-polyp'
on conflict (key) do update set front=excluded.front, back=excluded.back, extra=excluded.extra, kind=excluded.kind;
insert into public.flashcards (key, item_type, item_id, kind, front, back, extra, tags, sort, published)
select 'larynx:vocal-fold-polyp:9', 'pathology', id, 'basic', 'Should patients get a PPI after polyp surgery?', 'No. Lansoprazole 15 mg twice daily for 2 months did not improve voice outcomes (RCT, 48 patients).', '', array['larynx-pilot','vocal-fold-polyp']::text[], 9, false from public.pathology_entries where slug = 'vocal-fold-polyp'
on conflict (key) do update set front=excluded.front, back=excluded.back, extra=excluded.extra, kind=excluded.kind;
insert into public.flashcards (key, item_type, item_id, kind, front, back, extra, tags, sort, published)
select 'larynx:vocal-fold-polyp:10', 'pathology', id, 'basic', 'Does voice therapy add anything after polyp surgery?', 'Yes. In an RCT of 40, surgery plus therapy improved phonation time more than surgery alone.', '', array['larynx-pilot','vocal-fold-polyp']::text[], 10, false from public.pathology_entries where slug = 'vocal-fold-polyp'
on conflict (key) do update set front=excluded.front, back=excluded.back, extra=excluded.extra, kind=excluded.kind;
insert into public.flashcards (key, item_type, item_id, kind, front, back, extra, tags, sort, published)
select 'larynx:vocal-fold-polyp:11', 'pathology', id, 'cloze', 'Blue laser plus steroid gave complete regression in {{c1::95.2%}} of hemorrhagic vs 62.5% of nonhemorrhagic polyps.', '', '29 patients.', array['larynx-pilot','vocal-fold-polyp']::text[], 11, false from public.pathology_entries where slug = 'vocal-fold-polyp'
on conflict (key) do update set front=excluded.front, back=excluded.back, extra=excluded.extra, kind=excluded.kind;
insert into public.flashcards (key, item_type, item_id, kind, front, back, extra, tags, sort, published)
select 'larynx:vocal-fold-polyp:12', 'pathology', id, 'cloze', 'The two cofactors besides phonotrauma to ask about with polyps are {{c1::smoking}} and {{c2::laryngopharyngeal reflux}}.', '', '', array['larynx-pilot','vocal-fold-polyp']::text[], 12, false from public.pathology_entries where slug = 'vocal-fold-polyp'
on conflict (key) do update set front=excluded.front, back=excluded.back, extra=excluded.extra, kind=excluded.kind;
insert into public.flashcards (key, item_type, item_id, kind, front, back, extra, tags, sort, published)
select 'larynx:reinke-edema:1', 'pathology', id, 'cloze', 'Reinke edema is fluid accumulation in the {{c1::superficial lamina propria}} (Reinke space).', '', 'Also called polypoid corditis.', array['larynx-pilot','reinke-edema']::text[], 1, false from public.pathology_entries where slug = 'reinke-edema'
on conflict (key) do update set front=excluded.front, back=excluded.back, extra=excluded.extra, kind=excluded.kind;
insert into public.flashcards (key, item_type, item_id, kind, front, back, extra, tags, sort, published)
select 'larynx:reinke-edema:2', 'pathology', id, 'cloze', 'Up to {{c1::80%}} of Reinke edema patients are women, most in their {{c2::fifth and sixth}} decades.', '', '', array['larynx-pilot','reinke-edema']::text[], 2, false from public.pathology_entries where slug = 'reinke-edema'
on conflict (key) do update set front=excluded.front, back=excluded.back, extra=excluded.extra, kind=excluded.kind;
insert into public.flashcards (key, item_type, item_id, kind, front, back, extra, tags, sort, published)
select 'larynx:reinke-edema:3', 'pathology', id, 'basic', 'Most important risk factor for Reinke edema?', 'Smoking (then phonotrauma and reflux).', '', array['larynx-pilot','reinke-edema']::text[], 3, false from public.pathology_entries where slug = 'reinke-edema'
on conflict (key) do update set front=excluded.front, back=excluded.back, extra=excluded.extra, kind=excluded.kind;
insert into public.flashcards (key, item_type, item_id, kind, front, back, extra, tags, sort, published)
select 'larynx:reinke-edema:4', 'pathology', id, 'cloze', 'Smoke changes vocal fold fibroblasts and upregulates {{c1::hyaluronic acid}}, which holds fluid in Reinke space.', '', '', array['larynx-pilot','reinke-edema']::text[], 4, false from public.pathology_entries where slug = 'reinke-edema'
on conflict (key) do update set front=excluded.front, back=excluded.back, extra=excluded.extra, kind=excluded.kind;
insert into public.flashcards (key, item_type, item_id, kind, front, back, extra, tags, sort, published)
select 'larynx:reinke-edema:5', 'pathology', id, 'basic', 'Typical presentation of Reinke edema?', 'Slowly progressive deepening of the voice with hoarseness in a smoker; women may be mistaken for men on the phone.', '', array['larynx-pilot','reinke-edema']::text[], 5, false from public.pathology_entries where slug = 'reinke-edema'
on conflict (key) do update set front=excluded.front, back=excluded.back, extra=excluded.extra, kind=excluded.kind;
insert into public.flashcards (key, item_type, item_id, kind, front, back, extra, tags, sort, published)
select 'larynx:reinke-edema:6', 'pathology', id, 'basic', 'Does a bigger Reinke edema mean a higher risk of dysplasia?', 'No. Dysplasia grade did not correlate with edema grade or tobacco exposure (95 excised lesions).', '', array['larynx-pilot','reinke-edema']::text[], 6, false from public.pathology_entries where slug = 'reinke-edema'
on conflict (key) do update set front=excluded.front, back=excluded.back, extra=excluded.extra, kind=excluded.kind;
insert into public.flashcards (key, item_type, item_id, kind, front, back, extra, tags, sort, published)
select 'larynx:reinke-edema:7', 'pathology', id, 'cloze', 'In 189 biopsied Reinke edema patients, {{c1::90%}} had no dysplasia and {{c2::none}} had cancer.', '', '', array['larynx-pilot','reinke-edema']::text[], 7, false from public.pathology_entries where slug = 'reinke-edema'
on conflict (key) do update set front=excluded.front, back=excluded.back, extra=excluded.extra, kind=excluded.kind;
insert into public.flashcards (key, item_type, item_id, kind, front, back, extra, tags, sort, published)
select 'larynx:reinke-edema:8', 'pathology', id, 'basic', 'Where is the microflap incision made for Reinke edema?', 'On the superior lateral surface along the arcuate line; the gelatinous material is removed and the flap replaced.', '', array['larynx-pilot','reinke-edema']::text[], 8, false from public.pathology_entries where slug = 'reinke-edema'
on conflict (key) do update set front=excluded.front, back=excluded.back, extra=excluded.extra, kind=excluded.kind;
insert into public.flashcards (key, item_type, item_id, kind, front, back, extra, tags, sort, published)
select 'larynx:reinke-edema:9', 'pathology', id, 'basic', 'What structure must be preserved during Reinke edema surgery?', 'The vocal ligament: the target is the superficial lamina propria only.', '', array['larynx-pilot','reinke-edema']::text[], 9, false from public.pathology_entries where slug = 'reinke-edema'
on conflict (key) do update set front=excluded.front, back=excluded.back, extra=excluded.extra, kind=excluded.kind;
insert into public.flashcards (key, item_type, item_id, kind, front, back, extra, tags, sort, published)
select 'larynx:reinke-edema:10', 'pathology', id, 'basic', 'Microflap vs microdebrider for grade II to III Reinke edema?', 'Both improved; the microdebrider group had slightly better voice handicap and quality-of-life scores at 6 months (115 patients).', '', array['larynx-pilot','reinke-edema']::text[], 10, false from public.pathology_entries where slug = 'reinke-edema'
on conflict (key) do update set front=excluded.front, back=excluded.back, extra=excluded.extra, kind=excluded.kind;
insert into public.flashcards (key, item_type, item_id, kind, front, back, extra, tags, sort, published)
select 'larynx:reinke-edema:11', 'pathology', id, 'basic', 'What should you tell a woman about her voice after surgery and quitting smoking?', 'It improves but usually does not match nonsmokers; pitch often stays low.', '', array['larynx-pilot','reinke-edema']::text[], 11, false from public.pathology_entries where slug = 'reinke-edema'
on conflict (key) do update set front=excluded.front, back=excluded.back, extra=excluded.extra, kind=excluded.kind;
insert into public.flashcards (key, item_type, item_id, kind, front, back, extra, tags, sort, published)
select 'larynx:reinke-edema:12', 'pathology', id, 'cloze', 'Standard of care: excision is performed after {{c1::smoking cessation}}, with voice therapy as an adjunct.', '', '', array['larynx-pilot','reinke-edema']::text[], 12, false from public.pathology_entries where slug = 'reinke-edema'
on conflict (key) do update set front=excluded.front, back=excluded.back, extra=excluded.extra, kind=excluded.kind;
insert into public.flashcards (key, item_type, item_id, kind, front, back, extra, tags, sort, published)
select 'larynx:recurrent-respiratory-papillomatosis:1', 'pathology', id, 'cloze', 'RRP is caused mainly by HPV types {{c1::6 and 11}} (91% of patients).', '', '', array['larynx-pilot','recurrent-respiratory-papillomatosis']::text[], 1, false from public.pathology_entries where slug = 'recurrent-respiratory-papillomatosis'
on conflict (key) do update set front=excluded.front, back=excluded.back, extra=excluded.extra, kind=excluded.kind;
insert into public.flashcards (key, item_type, item_id, kind, front, back, extra, tags, sort, published)
select 'larynx:recurrent-respiratory-papillomatosis:2', 'pathology', id, 'basic', 'Juvenile-onset RRP: three classic risk factors?', 'First-born child, primigravid mother, recently acquired maternal genital warts.', 'Thought to be vertical transmission at birth.', array['larynx-pilot','recurrent-respiratory-papillomatosis']::text[], 2, false from public.pathology_entries where slug = 'recurrent-respiratory-papillomatosis'
on conflict (key) do update set front=excluded.front, back=excluded.back, extra=excluded.extra, kind=excluded.kind;
insert into public.flashcards (key, item_type, item_id, kind, front, back, extra, tags, sort, published)
select 'larynx:recurrent-respiratory-papillomatosis:3', 'pathology', id, 'cloze', 'After national HPV vaccination, US juvenile RRP incidence fell from {{c1::2.0}} to {{c2::0.5}} per 100,000.', '', '2004-05 to 2012-13.', array['larynx-pilot','recurrent-respiratory-papillomatosis']::text[], 3, false from public.pathology_entries where slug = 'recurrent-respiratory-papillomatosis'
on conflict (key) do update set front=excluded.front, back=excluded.back, extra=excluded.extra, kind=excluded.kind;
insert into public.flashcards (key, item_type, item_id, kind, front, back, extra, tags, sort, published)
select 'larynx:recurrent-respiratory-papillomatosis:4', 'pathology', id, 'basic', 'Why does RRP favor the true vocal folds?', 'HPV favors squamociliary junctions; surgical injury can create new junctions that seed disease.', '', array['larynx-pilot','recurrent-respiratory-papillomatosis']::text[], 4, false from public.pathology_entries where slug = 'recurrent-respiratory-papillomatosis'
on conflict (key) do update set front=excluded.front, back=excluded.back, extra=excluded.extra, kind=excluded.kind;
insert into public.flashcards (key, item_type, item_id, kind, front, back, extra, tags, sort, published)
select 'larynx:recurrent-respiratory-papillomatosis:5', 'pathology', id, 'basic', 'Classic endoscopic look of a papilloma?', 'Pink-white, grape-like exophytic lesions with a central vascular core: a clear grape with a visible seed.', 'NBI shows blue vascular dots.', array['larynx-pilot','recurrent-respiratory-papillomatosis']::text[], 5, false from public.pathology_entries where slug = 'recurrent-respiratory-papillomatosis'
on conflict (key) do update set front=excluded.front, back=excluded.back, extra=excluded.extra, kind=excluded.kind;
insert into public.flashcards (key, item_type, item_id, kind, front, back, extra, tags, sort, published)
select 'larynx:recurrent-respiratory-papillomatosis:6', 'pathology', id, 'basic', 'Why avoid tracheotomy in RRP when possible?', 'It creates a new transition zone and promotes distal spread.', '', array['larynx-pilot','recurrent-respiratory-papillomatosis']::text[], 6, false from public.pathology_entries where slug = 'recurrent-respiratory-papillomatosis'
on conflict (key) do update set front=excluded.front, back=excluded.back, extra=excluded.extra, kind=excluded.kind;
insert into public.flashcards (key, item_type, item_id, kind, front, back, extra, tags, sort, published)
select 'larynx:recurrent-respiratory-papillomatosis:7', 'pathology', id, 'cloze', 'Gold-standard RRP surgery is suspension microlaryngoscopy with {{c1::CO2 laser}}, aiming to {{c2::preserve normal mucosa}} even if some disease is left.', '', '', array['larynx-pilot','recurrent-respiratory-papillomatosis']::text[], 7, false from public.pathology_entries where slug = 'recurrent-respiratory-papillomatosis'
on conflict (key) do update set front=excluded.front, back=excluded.back, extra=excluded.extra, kind=excluded.kind;
insert into public.flashcards (key, item_type, item_id, kind, front, back, extra, tags, sort, published)
select 'larynx:recurrent-respiratory-papillomatosis:8', 'pathology', id, 'basic', 'When is adjuvant therapy started in RRP?', 'More than 4 procedures a year, rapid regrowth, airway compromise or distal spread.', '', array['larynx-pilot','recurrent-respiratory-papillomatosis']::text[], 8, false from public.pathology_entries where slug = 'recurrent-respiratory-papillomatosis'
on conflict (key) do update set front=excluded.front, back=excluded.back, extra=excluded.extra, kind=excluded.kind;
insert into public.flashcards (key, item_type, item_id, kind, front, back, extra, tags, sort, published)
select 'larynx:recurrent-respiratory-papillomatosis:9', 'pathology', id, 'cloze', 'Systemic bevacizumab gave pooled complete remission of {{c1::60%}} in juvenile and 44% in adult RRP; the commonest side effect was {{c2::hypertension}}.', '', 'Relapse is the rule after stopping.', array['larynx-pilot','recurrent-respiratory-papillomatosis']::text[], 9, false from public.pathology_entries where slug = 'recurrent-respiratory-papillomatosis'
on conflict (key) do update set front=excluded.front, back=excluded.back, extra=excluded.extra, kind=excluded.kind;
insert into public.flashcards (key, item_type, item_id, kind, front, back, extra, tags, sort, published)
select 'larynx:recurrent-respiratory-papillomatosis:10', 'pathology', id, 'cloze', 'PRGN-2012 ({{c1::zopapogene imadenovec}}) was FDA-approved in 2025; {{c2::51%}} of adults needed no intervention for 12 months.', '', '35 adults, single-arm.', array['larynx-pilot','recurrent-respiratory-papillomatosis']::text[], 10, false from public.pathology_entries where slug = 'recurrent-respiratory-papillomatosis'
on conflict (key) do update set front=excluded.front, back=excluded.back, extra=excluded.extra, kind=excluded.kind;
insert into public.flashcards (key, item_type, item_id, kind, front, back, extra, tags, sort, published)
select 'larynx:recurrent-respiratory-papillomatosis:11', 'pathology', id, 'cloze', 'Malignant transformation of papilloma occurs in {{c1::1% to 4%}}.', '', '', array['larynx-pilot','recurrent-respiratory-papillomatosis']::text[], 11, false from public.pathology_entries where slug = 'recurrent-respiratory-papillomatosis'
on conflict (key) do update set front=excluded.front, back=excluded.back, extra=excluded.extra, kind=excluded.kind;
insert into public.flashcards (key, item_type, item_id, kind, front, back, extra, tags, sort, published)
select 'larynx:recurrent-respiratory-papillomatosis:12', 'pathology', id, 'cloze', 'Pooled prevalence of lung involvement in RRP is about {{c1::8%}}.', '', 'CT chest when pulmonary spread is suspected.', array['larynx-pilot','recurrent-respiratory-papillomatosis']::text[], 12, false from public.pathology_entries where slug = 'recurrent-respiratory-papillomatosis'
on conflict (key) do update set front=excluded.front, back=excluded.back, extra=excluded.extra, kind=excluded.kind;
insert into public.flashcards (key, item_type, item_id, kind, front, back, extra, tags, sort, published)
select 'larynx:recurrent-respiratory-papillomatosis:13', 'pathology', id, 'basic', 'Most common cause of hoarseness in children, and what is second?', 'Vocal fold nodules; papilloma is second.', '', array['larynx-pilot','recurrent-respiratory-papillomatosis']::text[], 13, false from public.pathology_entries where slug = 'recurrent-respiratory-papillomatosis'
on conflict (key) do update set front=excluded.front, back=excluded.back, extra=excluded.extra, kind=excluded.kind;
insert into public.flashcards (key, item_type, item_id, kind, front, back, extra, tags, sort, published)
select 'larynx:laryngopharyngeal-reflux:1', 'pathology', id, 'basic', 'How does LPR physiology differ from typical GERD?', 'Upright, daytime reflux with normal esophageal motility; the failure is at the upper esophageal sphincter. Heartburn is often absent.', '', array['larynx-pilot','laryngopharyngeal-reflux']::text[], 1, false from public.pathology_entries where slug = 'laryngopharyngeal-reflux'
on conflict (key) do update set front=excluded.front, back=excluded.back, extra=excluded.extra, kind=excluded.kind;
insert into public.flashcards (key, item_type, item_id, kind, front, back, extra, tags, sort, published)
select 'larynx:laryngopharyngeal-reflux:2', 'pathology', id, 'cloze', '{{c1::Pepsin}} is taken into laryngeal cells even at neutral pH and later reactivated, which may explain LPR without GERD.', '', '', array['larynx-pilot','laryngopharyngeal-reflux']::text[], 2, false from public.pathology_entries where slug = 'laryngopharyngeal-reflux'
on conflict (key) do update set front=excluded.front, back=excluded.back, extra=excluded.extra, kind=excluded.kind;
insert into public.flashcards (key, item_type, item_id, kind, front, back, extra, tags, sort, published)
select 'larynx:laryngopharyngeal-reflux:3', 'pathology', id, 'cloze', 'The Reflux Symptom Index has {{c1::9}} items scored 0 to 5; a score above {{c2::10}} is commonly treated as suggestive.', '', 'Trials used thresholds of 10 to 13.', array['larynx-pilot','laryngopharyngeal-reflux']::text[], 3, false from public.pathology_entries where slug = 'laryngopharyngeal-reflux'
on conflict (key) do update set front=excluded.front, back=excluded.back, extra=excluded.extra, kind=excluded.kind;
insert into public.flashcards (key, item_type, item_id, kind, front, back, extra, tags, sort, published)
select 'larynx:laryngopharyngeal-reflux:4', 'pathology', id, 'basic', 'Gold-standard test for LPR, and the threshold?', 'Hypopharyngeal-esophageal multichannel intraluminal impedance-pH monitoring; more than 1 pharyngeal reflux event in 24 hours.', '', array['larynx-pilot','laryngopharyngeal-reflux']::text[], 4, false from public.pathology_entries where slug = 'laryngopharyngeal-reflux'
on conflict (key) do update set front=excluded.front, back=excluded.back, extra=excluded.extra, kind=excluded.kind;
insert into public.flashcards (key, item_type, item_id, kind, front, back, extra, tags, sort, published)
select 'larynx:laryngopharyngeal-reflux:5', 'pathology', id, 'basic', 'Is the Reflux Finding Score reliable?', 'No. Inter-rater kappa was 0.479 among 4 blinded observers.', '', array['larynx-pilot','laryngopharyngeal-reflux']::text[], 5, false from public.pathology_entries where slug = 'laryngopharyngeal-reflux'
on conflict (key) do update set front=excluded.front, back=excluded.back, extra=excluded.extra, kind=excluded.kind;
insert into public.flashcards (key, item_type, item_id, kind, front, back, extra, tags, sort, published)
select 'larynx:laryngopharyngeal-reflux:6', 'pathology', id, 'basic', 'Does a negative salivary pepsin test rule out LPR?', 'No. Multiple samples raise sensitivity to 0.82, but a negative test does not exclude it.', '', array['larynx-pilot','laryngopharyngeal-reflux']::text[], 6, false from public.pathology_entries where slug = 'laryngopharyngeal-reflux'
on conflict (key) do update set front=excluded.front, back=excluded.back, extra=excluded.extra, kind=excluded.kind;
insert into public.flashcards (key, item_type, item_id, kind, front, back, extra, tags, sort, published)
select 'larynx:laryngopharyngeal-reflux:7', 'pathology', id, 'basic', 'Before prescribing a reflux drug for hoarseness, what must you do?', 'Visualize the larynx (guideline recommends against antireflux drugs without laryngoscopy).', '', array['larynx-pilot','laryngopharyngeal-reflux']::text[], 7, false from public.pathology_entries where slug = 'laryngopharyngeal-reflux'
on conflict (key) do update set front=excluded.front, back=excluded.back, extra=excluded.extra, kind=excluded.kind;
insert into public.flashcards (key, item_type, item_id, kind, front, back, extra, tags, sort, published)
select 'larynx:laryngopharyngeal-reflux:8', 'pathology', id, 'cloze', 'In 14 RCTs, PPIs improved response over placebo with a risk difference of {{c1::0.15}}: a {{c2::modest}} benefit.', '', 'Improved the symptom index but not the finding score.', array['larynx-pilot','laryngopharyngeal-reflux']::text[], 8, false from public.pathology_entries where slug = 'laryngopharyngeal-reflux'
on conflict (key) do update set front=excluded.front, back=excluded.back, extra=excluded.extra, kind=excluded.kind;
insert into public.flashcards (key, item_type, item_id, kind, front, back, extra, tags, sort, published)
select 'larynx:laryngopharyngeal-reflux:9', 'pathology', id, 'basic', 'Refractory LPR on treatment: increase the PPI dose?', 'No. Confirm with impedance-pH and change drug class rather than dose.', '', array['larynx-pilot','laryngopharyngeal-reflux']::text[], 9, false from public.pathology_entries where slug = 'laryngopharyngeal-reflux'
on conflict (key) do update set front=excluded.front, back=excluded.back, extra=excluded.extra, kind=excluded.kind;
insert into public.flashcards (key, item_type, item_id, kind, front, back, extra, tags, sort, published)
select 'larynx:laryngopharyngeal-reflux:10', 'pathology', id, 'cloze', 'LPR treatment should be as short as possible but at least {{c1::2 months}}, then tapered.', '', '', array['larynx-pilot','laryngopharyngeal-reflux']::text[], 10, false from public.pathology_entries where slug = 'laryngopharyngeal-reflux'
on conflict (key) do update set front=excluded.front, back=excluded.back, extra=excluded.extra, kind=excluded.kind;
insert into public.flashcards (key, item_type, item_id, kind, front, back, extra, tags, sort, published)
select 'larynx:laryngopharyngeal-reflux:11', 'pathology', id, 'basic', 'Magnesium alginate vs omeprazole for LPR?', 'Magnesium alginate 20 mL three times daily was non-inferior to omeprazole 20 mg daily at 2 months.', '', array['larynx-pilot','laryngopharyngeal-reflux']::text[], 11, false from public.pathology_entries where slug = 'laryngopharyngeal-reflux'
on conflict (key) do update set front=excluded.front, back=excluded.back, extra=excluded.extra, kind=excluded.kind;
insert into public.flashcards (key, item_type, item_id, kind, front, back, extra, tags, sort, published)
select 'larynx:laryngopharyngeal-reflux:12', 'pathology', id, 'basic', 'Typical laryngoscopic findings attributed to LPR?', 'Posterior laryngeal edema and erythema, granulation, pseudosulcus.', 'Findings are unreliable between observers.', array['larynx-pilot','laryngopharyngeal-reflux']::text[], 12, false from public.pathology_entries where slug = 'laryngopharyngeal-reflux'
on conflict (key) do update set front=excluded.front, back=excluded.back, extra=excluded.extra, kind=excluded.kind;
insert into public.flashcards (key, item_type, item_id, kind, front, back, extra, tags, sort, published)
select 'larynx:laryngomalacia:1', 'pathology', id, 'cloze', 'Laryngomalacia is the most common cause of {{c1::congenital stridor}}.', '', '', array['larynx-pilot','laryngomalacia']::text[], 1, false from public.pathology_entries where slug = 'laryngomalacia'
on conflict (key) do update set front=excluded.front, back=excluded.back, extra=excluded.extra, kind=excluded.kind;
insert into public.flashcards (key, item_type, item_id, kind, front, back, extra, tags, sort, published)
select 'larynx:laryngomalacia:2', 'pathology', id, 'basic', 'Three anatomic features of laryngomalacia?', 'Short aryepiglottic folds, omega-shaped epiglottis, redundant arytenoid mucosa prolapsing inward.', '', array['larynx-pilot','laryngomalacia']::text[], 2, false from public.pathology_entries where slug = 'laryngomalacia'
on conflict (key) do update set front=excluded.front, back=excluded.back, extra=excluded.extra, kind=excluded.kind;
insert into public.flashcards (key, item_type, item_id, kind, front, back, extra, tags, sort, published)
select 'larynx:laryngomalacia:3', 'pathology', id, 'basic', 'What makes laryngomalacia stridor worse?', 'Feeding and lying supine.', '', array['larynx-pilot','laryngomalacia']::text[], 3, false from public.pathology_entries where slug = 'laryngomalacia'
on conflict (key) do update set front=excluded.front, back=excluded.back, extra=excluded.extra, kind=excluded.kind;
insert into public.flashcards (key, item_type, item_id, kind, front, back, extra, tags, sort, published)
select 'larynx:laryngomalacia:4', 'pathology', id, 'basic', 'Gold-standard diagnostic test for laryngomalacia?', 'Awake flexible laryngoscopy (shows dynamic supraglottic collapse).', '', array['larynx-pilot','laryngomalacia']::text[], 4, false from public.pathology_entries where slug = 'laryngomalacia'
on conflict (key) do update set front=excluded.front, back=excluded.back, extra=excluded.extra, kind=excluded.kind;
insert into public.flashcards (key, item_type, item_id, kind, front, back, extra, tags, sort, published)
select 'larynx:laryngomalacia:5', 'pathology', id, 'cloze', 'About {{c1::5%}} of infants with laryngomalacia have a concurrent lower-airway lesion, so severe cases need direct laryngoscopy and bronchoscopy.', '', '', array['larynx-pilot','laryngomalacia']::text[], 5, false from public.pathology_entries where slug = 'laryngomalacia'
on conflict (key) do update set front=excluded.front, back=excluded.back, extra=excluded.extra, kind=excluded.kind;
insert into public.flashcards (key, item_type, item_id, kind, front, back, extra, tags, sort, published)
select 'larynx:laryngomalacia:6', 'pathology', id, 'basic', 'Indications for supraglottoplasty?', 'Severe features: apnea, recurrent cyanosis, respiratory distress, failure to thrive.', 'Growth, not stridor loudness, drives surgery.', array['larynx-pilot','laryngomalacia']::text[], 6, false from public.pathology_entries where slug = 'laryngomalacia'
on conflict (key) do update set front=excluded.front, back=excluded.back, extra=excluded.extra, kind=excluded.kind;
insert into public.flashcards (key, item_type, item_id, kind, front, back, extra, tags, sort, published)
select 'larynx:laryngomalacia:7', 'pathology', id, 'basic', 'Should infants with mild to moderate laryngomalacia and no GERD get acid suppression?', 'No. Famotidine added nothing in an RCT, and acid suppression was linked to more supraglottoplasty (HR 3.36) in a cohort.', '', array['larynx-pilot','laryngomalacia']::text[], 7, false from public.pathology_entries where slug = 'laryngomalacia'
on conflict (key) do update set front=excluded.front, back=excluded.back, extra=excluded.extra, kind=excluded.kind;
insert into public.flashcards (key, item_type, item_id, kind, front, back, extra, tags, sort, published)
select 'larynx:laryngomalacia:8', 'pathology', id, 'cloze', 'Stridor resolved in {{c1::89%}} of observed infants, between 4 and {{c2::42}} months.', '', 'Wider than the classic 12 to 18 months.', array['larynx-pilot','laryngomalacia']::text[], 8, false from public.pathology_entries where slug = 'laryngomalacia'
on conflict (key) do update set front=excluded.front, back=excluded.back, extra=excluded.extra, kind=excluded.kind;
insert into public.flashcards (key, item_type, item_id, kind, front, back, extra, tags, sort, published)
select 'larynx:laryngomalacia:9', 'pathology', id, 'basic', 'Which mucosa must be spared during supraglottoplasty, and why?', 'The interarytenoid mucosa, to avoid glottic (posterior) stenosis.', '', array['larynx-pilot','laryngomalacia']::text[], 9, false from public.pathology_entries where slug = 'laryngomalacia'
on conflict (key) do update set front=excluded.front, back=excluded.back, extra=excluded.extra, kind=excluded.kind;
insert into public.flashcards (key, item_type, item_id, kind, front, back, extra, tags, sort, published)
select 'larynx:laryngomalacia:10', 'pathology', id, 'cloze', 'Revision after unilateral supraglottoplasty was {{c1::18.0%}} vs 4.1% after bilateral, but supraglottic stenosis was 1.2% vs 0%.', '', '', array['larynx-pilot','laryngomalacia']::text[], 10, false from public.pathology_entries where slug = 'laryngomalacia'
on conflict (key) do update set front=excluded.front, back=excluded.back, extra=excluded.extra, kind=excluded.kind;
insert into public.flashcards (key, item_type, item_id, kind, front, back, extra, tags, sort, published)
select 'larynx:laryngomalacia:11', 'pathology', id, 'basic', 'Predictors of revision supraglottoplasty?', 'Age under 2 months and neurologic or cardiac comorbidity.', '', array['larynx-pilot','laryngomalacia']::text[], 11, false from public.pathology_entries where slug = 'laryngomalacia'
on conflict (key) do update set front=excluded.front, back=excluded.back, extra=excluded.extra, kind=excluded.kind;
insert into public.flashcards (key, item_type, item_id, kind, front, back, extra, tags, sort, published)
select 'larynx:laryngomalacia:12', 'pathology', id, 'cloze', 'A beard-distribution skin hemangioma in a stridulous infant suggests a {{c1::subglottic (airway) hemangioma}}.', '', '', array['larynx-pilot','laryngomalacia']::text[], 12, false from public.pathology_entries where slug = 'laryngomalacia'
on conflict (key) do update set front=excluded.front, back=excluded.back, extra=excluded.extra, kind=excluded.kind;
insert into public.flashcards (key, item_type, item_id, kind, front, back, extra, tags, sort, published)
select 'larynx:subglottic-stenosis:1', 'pathology', id, 'cloze', 'Tracheal mucosal capillary perfusion pressure is about {{c1::30 mmHg}}; higher cuff pressure can cause ischemia within {{c2::15 minutes}}.', '', '', array['larynx-pilot','subglottic-stenosis']::text[], 1, false from public.pathology_entries where slug = 'subglottic-stenosis'
on conflict (key) do update set front=excluded.front, back=excluded.back, extra=excluded.extra, kind=excluded.kind;
insert into public.flashcards (key, item_type, item_id, kind, front, back, extra, tags, sort, published)
select 'larynx:subglottic-stenosis:2', 'pathology', id, 'cloze', 'Myer-Cotton grades: 1 = 0-50%, 2 = {{c1::51-70%}}, 3 = {{c2::71-99%}}, 4 = complete obstruction.', '', 'Ignores length, fold mobility and comorbidity.', array['larynx-pilot','subglottic-stenosis']::text[], 2, false from public.pathology_entries where slug = 'subglottic-stenosis'
on conflict (key) do update set front=excluded.front, back=excluded.back, extra=excluded.extra, kind=excluded.kind;
insert into public.flashcards (key, item_type, item_id, kind, front, back, extra, tags, sort, published)
select 'larynx:subglottic-stenosis:3', 'pathology', id, 'cloze', 'Neonatal subglottic stenosis: diameter under {{c1::4 mm}} at term or under {{c2::3 mm}} if premature.', '', '', array['larynx-pilot','subglottic-stenosis']::text[], 3, false from public.pathology_entries where slug = 'subglottic-stenosis'
on conflict (key) do update set front=excluded.front, back=excluded.back, extra=excluded.extra, kind=excluded.kind;
insert into public.flashcards (key, item_type, item_id, kind, front, back, extra, tags, sort, published)
select 'larynx:subglottic-stenosis:4', 'pathology', id, 'cloze', 'Idiopathic subglottic stenosis occurs almost entirely in {{c1::women}} (98.5%), median age 50.', '', 'NoAAC cohort, 810 patients.', array['larynx-pilot','subglottic-stenosis']::text[], 4, false from public.pathology_entries where slug = 'subglottic-stenosis'
on conflict (key) do update set front=excluded.front, back=excluded.back, extra=excluded.extra, kind=excluded.kind;
insert into public.flashcards (key, item_type, item_id, kind, front, back, extra, tags, sort, published)
select 'larynx:subglottic-stenosis:5', 'pathology', id, 'cloze', 'In children intubated over 24 hours, each extra {{c1::5 days}} of intubation raised the stenosis risk by about 50%.', '', '', array['larynx-pilot','subglottic-stenosis']::text[], 5, false from public.pathology_entries where slug = 'subglottic-stenosis'
on conflict (key) do update set front=excluded.front, back=excluded.back, extra=excluded.extra, kind=excluded.kind;
insert into public.flashcards (key, item_type, item_id, kind, front, back, extra, tags, sort, published)
select 'larynx:subglottic-stenosis:6', 'pathology', id, 'basic', 'Common misdiagnosis in adult subglottic stenosis?', 'Asthma or COPD that does not respond as expected.', '', array['larynx-pilot','subglottic-stenosis']::text[], 6, false from public.pathology_entries where slug = 'subglottic-stenosis'
on conflict (key) do update set front=excluded.front, back=excluded.back, extra=excluded.extra, kind=excluded.kind;
insert into public.flashcards (key, item_type, item_id, kind, front, back, extra, tags, sort, published)
select 'larynx:subglottic-stenosis:7', 'pathology', id, 'cloze', 'Subglottic stenosis occurs in about {{c1::10%}} of patients with granulomatosis with polyangiitis.', '', 'Look for saddle nose.', array['larynx-pilot','subglottic-stenosis']::text[], 7, false from public.pathology_entries where slug = 'subglottic-stenosis'
on conflict (key) do update set front=excluded.front, back=excluded.back, extra=excluded.extra, kind=excluded.kind;
insert into public.flashcards (key, item_type, item_id, kind, front, back, extra, tags, sort, published)
select 'larynx:subglottic-stenosis:8', 'pathology', id, 'basic', 'Idiopathic SGS at 3 years: rank dilation, endoscopic resection with medical therapy and cricotracheal resection by repeat surgery.', 'Cricotracheal resection 1.2% < endoscopic resection 12.4% < dilation 28.0%.', 'At 5 years: 5%, 30%, 50%.', array['larynx-pilot','subglottic-stenosis']::text[], 8, false from public.pathology_entries where slug = 'subglottic-stenosis'
on conflict (key) do update set front=excluded.front, back=excluded.back, extra=excluded.extra, kind=excluded.kind;
insert into public.flashcards (key, item_type, item_id, kind, front, back, extra, tags, sort, published)
select 'larynx:subglottic-stenosis:9', 'pathology', id, 'basic', 'Trade-off of cricotracheal resection for iSGS?', 'Best breathing and quality of life, but worst voice and greatest perioperative risk.', '', array['larynx-pilot','subglottic-stenosis']::text[], 9, false from public.pathology_entries where slug = 'subglottic-stenosis'
on conflict (key) do update set front=excluded.front, back=excluded.back, extra=excluded.extra, kind=excluded.kind;
insert into public.flashcards (key, item_type, item_id, kind, front, back, extra, tags, sort, published)
select 'larynx:subglottic-stenosis:10', 'pathology', id, 'cloze', 'Serial office {{c1::triamcinolone}} injection lengthened the surgery-free interval from 13.5 to 42 months in 49 patients.', '', '', array['larynx-pilot','subglottic-stenosis']::text[], 10, false from public.pathology_entries where slug = 'subglottic-stenosis'
on conflict (key) do update set front=excluded.front, back=excluded.back, extra=excluded.extra, kind=excluded.kind;
insert into public.flashcards (key, item_type, item_id, kind, front, back, extra, tags, sort, published)
select 'larynx:subglottic-stenosis:11', 'pathology', id, 'basic', 'Pediatric grade 3 stenosis: laryngotracheal reconstruction vs partial cricotracheal resection?', 'Decannulation 83.93% vs 96.59% (not significantly different); reconstruction had more restenosis.', '', array['larynx-pilot','subglottic-stenosis']::text[], 11, false from public.pathology_entries where slug = 'subglottic-stenosis'
on conflict (key) do update set front=excluded.front, back=excluded.back, extra=excluded.extra, kind=excluded.kind;
insert into public.flashcards (key, item_type, item_id, kind, front, back, extra, tags, sort, published)
select 'larynx:subglottic-stenosis:12', 'pathology', id, 'basic', 'Why does mucosal swelling narrow the subglottis so directly?', 'It sits inside the complete, non-distensible cricoid ring; in children it is the narrowest part of the airway.', '', array['larynx-pilot','subglottic-stenosis']::text[], 12, false from public.pathology_entries where slug = 'subglottic-stenosis'
on conflict (key) do update set front=excluded.front, back=excluded.back, extra=excluded.extra, kind=excluded.kind;
insert into public.flashcards (key, item_type, item_id, kind, front, back, extra, tags, sort, published)
select 'larynx:glottic-squamous-cell-carcinoma:1', 'pathology', id, 'cloze', 'Glottic tumors rarely spread to nodes because the true vocal fold has {{c1::sparse lymphatics}}; nodes appear once the tumor crosses the {{c2::anterior commissure}} or another subsite.', '', '', array['larynx-pilot','glottic-squamous-cell-carcinoma']::text[], 1, false from public.pathology_entries where slug = 'glottic-squamous-cell-carcinoma'
on conflict (key) do update set front=excluded.front, back=excluded.back, extra=excluded.extra, kind=excluded.kind;
insert into public.flashcards (key, item_type, item_id, kind, front, back, extra, tags, sort, published)
select 'larynx:glottic-squamous-cell-carcinoma:2', 'pathology', id, 'cloze', 'Smoking-related head and neck SCC shows near-universal loss of {{c1::TP53}} and inactivation of {{c2::CDKN2A}}.', '', 'TCGA 2015.', array['larynx-pilot','glottic-squamous-cell-carcinoma']::text[], 2, false from public.pathology_entries where slug = 'glottic-squamous-cell-carcinoma'
on conflict (key) do update set front=excluded.front, back=excluded.back, extra=excluded.extra, kind=excluded.kind;
insert into public.flashcards (key, item_type, item_id, kind, front, back, extra, tags, sort, published)
select 'larynx:glottic-squamous-cell-carcinoma:3', 'pathology', id, 'cloze', 'Glottic T staging: T1a one fold, T1b {{c1::both folds}}; T2 extension or {{c2::impaired mobility}}; T3 {{c3::fixation}}, paraglottic space or inner thyroid cortex.', '', 'AJCC 8th.', array['larynx-pilot','glottic-squamous-cell-carcinoma']::text[], 3, false from public.pathology_entries where slug = 'glottic-squamous-cell-carcinoma'
on conflict (key) do update set front=excluded.front, back=excluded.back, extra=excluded.extra, kind=excluded.kind;
insert into public.flashcards (key, item_type, item_id, kind, front, back, extra, tags, sort, published)
select 'larynx:glottic-squamous-cell-carcinoma:4', 'pathology', id, 'cloze', 'For cartilage invasion, MRI is more {{c1::sensitive}} than CT (88% vs 66%); CT is slightly more specific.', '', '', array['larynx-pilot','glottic-squamous-cell-carcinoma']::text[], 4, false from public.pathology_entries where slug = 'glottic-squamous-cell-carcinoma'
on conflict (key) do update set front=excluded.front, back=excluded.back, extra=excluded.extra, kind=excluded.kind;
insert into public.flashcards (key, item_type, item_id, kind, front, back, extra, tags, sort, published)
select 'larynx:glottic-squamous-cell-carcinoma:5', 'pathology', id, 'cloze', 'Narrow band imaging has pooled sensitivity of about {{c1::0.94}} for laryngeal cancer vs 0.81 for white light.', '', '', array['larynx-pilot','glottic-squamous-cell-carcinoma']::text[], 5, false from public.pathology_entries where slug = 'glottic-squamous-cell-carcinoma'
on conflict (key) do update set front=excluded.front, back=excluded.back, extra=excluded.extra, kind=excluded.kind;
insert into public.flashcards (key, item_type, item_id, kind, front, back, extra, tags, sort, published)
select 'larynx:glottic-squamous-cell-carcinoma:6', 'pathology', id, 'basic', 'ASCO recommendation for T1 to T2 laryngeal cancer?', 'Single modality aimed at larynx preservation: endoscopic resection or radiotherapy, with similar outcomes.', '', array['larynx-pilot','glottic-squamous-cell-carcinoma']::text[], 6, false from public.pathology_entries where slug = 'glottic-squamous-cell-carcinoma'
on conflict (key) do update set front=excluded.front, back=excluded.back, extra=excluded.extra, kind=excluded.kind;
insert into public.flashcards (key, item_type, item_id, kind, front, back, extra, tags, sort, published)
select 'larynx:glottic-squamous-cell-carcinoma:7', 'pathology', id, 'cloze', 'In the Yamazaki RCT for T1 glottic cancer, {{c1::2.25 Gy}} fractions gave 5-year local control of 92% vs 77% with 2 Gy fractions.', '', 'No added toxicity.', array['larynx-pilot','glottic-squamous-cell-carcinoma']::text[], 7, false from public.pathology_entries where slug = 'glottic-squamous-cell-carcinoma'
on conflict (key) do update set front=excluded.front, back=excluded.back, extra=excluded.extra, kind=excluded.kind;
insert into public.flashcards (key, item_type, item_id, kind, front, back, extra, tags, sort, published)
select 'larynx:glottic-squamous-cell-carcinoma:8', 'pathology', id, 'cloze', 'Anterior commissure involvement lowers 5-year local control in T1 glottic cancer by about {{c1::12%}}.', '', '', array['larynx-pilot','glottic-squamous-cell-carcinoma']::text[], 8, false from public.pathology_entries where slug = 'glottic-squamous-cell-carcinoma'
on conflict (key) do update set front=excluded.front, back=excluded.back, extra=excluded.extra, kind=excluded.kind;
insert into public.flashcards (key, item_type, item_id, kind, front, back, extra, tags, sort, published)
select 'larynx:glottic-squamous-cell-carcinoma:9', 'pathology', id, 'basic', 'VA Larynx trial (1991): what did induction chemotherapy plus radiation achieve?', 'Same 2-year survival as laryngectomy (68%) with the larynx preserved in 64%.', '', array['larynx-pilot','glottic-squamous-cell-carcinoma']::text[], 9, false from public.pathology_entries where slug = 'glottic-squamous-cell-carcinoma'
on conflict (key) do update set front=excluded.front, back=excluded.back, extra=excluded.extra, kind=excluded.kind;
insert into public.flashcards (key, item_type, item_id, kind, front, back, extra, tags, sort, published)
select 'larynx:glottic-squamous-cell-carcinoma:10', 'pathology', id, 'cloze', 'In RTOG 91-11, {{c1::concurrent cisplatin}} with radiotherapy gave the highest 2-year larynx preservation: 88% vs 75% induction vs 70% radiation alone.', '', 'Overall survival did not differ; non-cancer deaths were higher at 10 years.', array['larynx-pilot','glottic-squamous-cell-carcinoma']::text[], 10, false from public.pathology_entries where slug = 'glottic-squamous-cell-carcinoma'
on conflict (key) do update set front=excluded.front, back=excluded.back, extra=excluded.extra, kind=excluded.kind;
insert into public.flashcards (key, item_type, item_id, kind, front, back, extra, tags, sort, published)
select 'larynx:glottic-squamous-cell-carcinoma:11', 'pathology', id, 'basic', 'If induction chemotherapy is used for larynx preservation, which regimen?', 'TPF (docetaxel, cisplatin, 5-FU): 10-year larynx preservation 70.3% vs 46.5% with PF (GORTEC 2000-01).', '', array['larynx-pilot','glottic-squamous-cell-carcinoma']::text[], 11, false from public.pathology_entries where slug = 'glottic-squamous-cell-carcinoma'
on conflict (key) do update set front=excluded.front, back=excluded.back, extra=excluded.extra, kind=excluded.kind;
insert into public.flashcards (key, item_type, item_id, kind, front, back, extra, tags, sort, published)
select 'larynx:glottic-squamous-cell-carcinoma:12', 'pathology', id, 'basic', 'T4a glottic cancer with cartilage destruction: first-line treatment?', 'Total laryngectomy with adjuvant therapy; chemoradiation is for patients unfit for surgery.', '', array['larynx-pilot','glottic-squamous-cell-carcinoma']::text[], 12, false from public.pathology_entries where slug = 'glottic-squamous-cell-carcinoma'
on conflict (key) do update set front=excluded.front, back=excluded.back, extra=excluded.extra, kind=excluded.kind;
insert into public.flashcards (key, item_type, item_id, kind, front, back, extra, tags, sort, published)
select 'larynx:glottic-squamous-cell-carcinoma:13', 'pathology', id, 'basic', 'After chemoradiation with nodal disease, when can neck dissection be skipped?', 'Complete clinical and imaging response; PET-CT at 12 weeks was noninferior to planned dissection (PET-NECK).', '', array['larynx-pilot','glottic-squamous-cell-carcinoma']::text[], 13, false from public.pathology_entries where slug = 'glottic-squamous-cell-carcinoma'
on conflict (key) do update set front=excluded.front, back=excluded.back, extra=excluded.extra, kind=excluded.kind;
insert into public.flashcards (key, item_type, item_id, kind, front, back, extra, tags, sort, published)
select 'larynx:glottic-squamous-cell-carcinoma:14', 'pathology', id, 'cloze', 'KEYNOTE-689 added perioperative {{c1::pembrolizumab}} to surgery for resectable head and neck SCC and raised 36-month event-free survival to 59.8% from 45.9% (CPS 10 or more).', '', '', array['larynx-pilot','glottic-squamous-cell-carcinoma']::text[], 14, false from public.pathology_entries where slug = 'glottic-squamous-cell-carcinoma'
on conflict (key) do update set front=excluded.front, back=excluded.back, extra=excluded.extra, kind=excluded.kind;
insert into public.flashcards (key, item_type, item_id, kind, front, back, extra, tags, sort, published)
select 'larynx:acute-epiglottitis-supraglottitis:1', 'pathology', id, 'basic', 'Who gets epiglottitis now, since the Hib vaccine?', 'Mostly adults (mean age about 45); childhood cases have nearly disappeared.', '', array['larynx-pilot','acute-epiglottitis-supraglottitis']::text[], 1, false from public.pathology_entries where slug = 'acute-epiglottitis-supraglottitis'
on conflict (key) do update set front=excluded.front, back=excluded.back, extra=excluded.extra, kind=excluded.kind;
insert into public.flashcards (key, item_type, item_id, kind, front, back, extra, tags, sort, published)
select 'larynx:acute-epiglottitis-supraglottitis:2', 'pathology', id, 'cloze', 'The three strongest predictors of airway intervention in adult epiglottitis: {{c1::stridor}}, {{c2::epiglottic abscess}} and {{c3::diabetes}}.', '', 'Sideris 2020 meta-analysis.', array['larynx-pilot','acute-epiglottitis-supraglottitis']::text[], 2, false from public.pathology_entries where slug = 'acute-epiglottitis-supraglottitis'
on conflict (key) do update set front=excluded.front, back=excluded.back, extra=excluded.extra, kind=excluded.kind;
insert into public.flashcards (key, item_type, item_id, kind, front, back, extra, tags, sort, published)
select 'larynx:acute-epiglottitis-supraglottitis:3', 'pathology', id, 'cloze', 'In the post-vaccine era, about {{c1::10.9%}} of adults with epiglottitis need an airway intervention.', '', '', array['larynx-pilot','acute-epiglottitis-supraglottitis']::text[], 3, false from public.pathology_entries where slug = 'acute-epiglottitis-supraglottitis'
on conflict (key) do update set front=excluded.front, back=excluded.back, extra=excluded.extra, kind=excluded.kind;
insert into public.flashcards (key, item_type, item_id, kind, front, back, extra, tags, sort, published)
select 'larynx:acute-epiglottitis-supraglottitis:4', 'pathology', id, 'basic', 'Classic pediatric triad of epiglottitis?', 'The 3 Ds: drooling, dysphagia, distress (often tripod posture).', '', array['larynx-pilot','acute-epiglottitis-supraglottitis']::text[], 4, false from public.pathology_entries where slug = 'acute-epiglottitis-supraglottitis'
on conflict (key) do update set front=excluded.front, back=excluded.back, extra=excluded.extra, kind=excluded.kind;
insert into public.flashcards (key, item_type, item_id, kind, front, back, extra, tags, sort, published)
select 'larynx:acute-epiglottitis-supraglottitis:5', 'pathology', id, 'basic', 'Severe sore throat with a normal-looking oropharynx in an adult: next step?', 'Flexible laryngoscopy to look at the supraglottis.', '', array['larynx-pilot','acute-epiglottitis-supraglottitis']::text[], 5, false from public.pathology_entries where slug = 'acute-epiglottitis-supraglottitis'
on conflict (key) do update set front=excluded.front, back=excluded.back, extra=excluded.extra, kind=excluded.kind;
insert into public.flashcards (key, item_type, item_id, kind, front, back, extra, tags, sort, published)
select 'larynx:acute-epiglottitis-supraglottitis:6', 'pathology', id, 'basic', 'Child with suspected epiglottitis in distress: what should you avoid?', 'Tongue blade, IV placement, lying flat and imaging before the airway is secured.', '', array['larynx-pilot','acute-epiglottitis-supraglottitis']::text[], 6, false from public.pathology_entries where slug = 'acute-epiglottitis-supraglottitis'
on conflict (key) do update set front=excluded.front, back=excluded.back, extra=excluded.extra, kind=excluded.kind;
insert into public.flashcards (key, item_type, item_id, kind, front, back, extra, tags, sort, published)
select 'larynx:acute-epiglottitis-supraglottitis:7', 'pathology', id, 'basic', 'Does a normal lateral neck x-ray exclude epiglottitis?', 'No. False negatives reached 31.9% in one study, more often after oral antibiotics.', '', array['larynx-pilot','acute-epiglottitis-supraglottitis']::text[], 7, false from public.pathology_entries where slug = 'acute-epiglottitis-supraglottitis'
on conflict (key) do update set front=excluded.front, back=excluded.back, extra=excluded.extra, kind=excluded.kind;
insert into public.flashcards (key, item_type, item_id, kind, front, back, extra, tags, sort, published)
select 'larynx:acute-epiglottitis-supraglottitis:8', 'pathology', id, 'cloze', 'Classic lateral neck radiograph finding in epiglottitis: the {{c1::thumb sign}}.', '', '', array['larynx-pilot','acute-epiglottitis-supraglottitis']::text[], 8, false from public.pathology_entries where slug = 'acute-epiglottitis-supraglottitis'
on conflict (key) do update set front=excluded.front, back=excluded.back, extra=excluded.extra, kind=excluded.kind;
insert into public.flashcards (key, item_type, item_id, kind, front, back, extra, tags, sort, published)
select 'larynx:acute-epiglottitis-supraglottitis:9', 'pathology', id, 'basic', 'Why does pediatric epiglottitis obstruct faster than adult?', 'The soft infant epiglottis can be pulled over the airway (ball-valve); adult cartilage resists, so adults get diffuse supraglottitis.', '', array['larynx-pilot','acute-epiglottitis-supraglottitis']::text[], 9, false from public.pathology_entries where slug = 'acute-epiglottitis-supraglottitis'
on conflict (key) do update set front=excluded.front, back=excluded.back, extra=excluded.extra, kind=excluded.kind;
insert into public.flashcards (key, item_type, item_id, kind, front, back, extra, tags, sort, published)
select 'larynx:acute-epiglottitis-supraglottitis:10', 'pathology', id, 'basic', 'Where should the airway be secured in a child with epiglottitis?', 'In the OR with otolaryngology and anesthesia, ready for a surgical airway.', '', array['larynx-pilot','acute-epiglottitis-supraglottitis']::text[], 10, false from public.pathology_entries where slug = 'acute-epiglottitis-supraglottitis'
on conflict (key) do update set front=excluded.front, back=excluded.back, extra=excluded.extra, kind=excluded.kind;
insert into public.flashcards (key, item_type, item_id, kind, front, back, extra, tags, sort, published)
select 'larynx:acute-epiglottitis-supraglottitis:11', 'pathology', id, 'cloze', 'In 3,757 patients needing an airway, methylprednisolone {{c1::40 mg}} a day or more within 2 days was linked to lower 30-day mortality (0.9% vs 3.1%).', '', 'Propensity-weighted cohort; no RCT.', array['larynx-pilot','acute-epiglottitis-supraglottitis']::text[], 11, false from public.pathology_entries where slug = 'acute-epiglottitis-supraglottitis'
on conflict (key) do update set front=excluded.front, back=excluded.back, extra=excluded.extra, kind=excluded.kind;
insert into public.flashcards (key, item_type, item_id, kind, front, back, extra, tags, sort, published)
select 'larynx:acute-epiglottitis-supraglottitis:12', 'pathology', id, 'cloze', 'Close contacts of a Hib epiglottitis case get rifampin {{c1::20 mg/kg}} (max 600 mg) daily for {{c2::4 days}}.', '', '', array['larynx-pilot','acute-epiglottitis-supraglottitis']::text[], 12, false from public.pathology_entries where slug = 'acute-epiglottitis-supraglottitis'
on conflict (key) do update set front=excluded.front, back=excluded.back, extra=excluded.extra, kind=excluded.kind;
insert into public.flashcards (key, item_type, item_id, kind, front, back, extra, tags, sort, published)
select 'larynx:acute-epiglottitis-supraglottitis:13', 'pathology', id, 'cloze', 'In Rhode Island, all fatal obstructions from epiglottitis occurred within {{c1::12 hours}} of presentation.', '', '', array['larynx-pilot','acute-epiglottitis-supraglottitis']::text[], 13, false from public.pathology_entries where slug = 'acute-epiglottitis-supraglottitis'
on conflict (key) do update set front=excluded.front, back=excluded.back, extra=excluded.extra, kind=excluded.kind;
