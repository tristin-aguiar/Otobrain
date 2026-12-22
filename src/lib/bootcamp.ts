// The Road to ENT Intern Year Bootcamp: the plan the journal tracks.
// Dates are Mondays. Check keys are stored in journal_checks, so keep them stable.

export type Guide = { slug: string; label: string };
export type Week = { start: string; n: number; title: string; from?: string; guides?: Guide[] };
export type Phase = { key: string; name: string; hands?: string; checkpoints: string[]; weeks: Week[] };

const g = (slug: string, label: string): Guide => ({ slug, label });

export const SETUP = [
  "Block weekly study and filming times on the calendar",
  "Get a suture pad, needle driver, forceps, scissors and suture",
  "Ask the program for the intern schedule, expected reading and any boot camp",
  "Ask who arranges ACLS and ATLS, and when",
  "Ask a current intern: what did you wish you knew in July?",
  "Answer 10 emergency questions cold and save the score",
  "Film the trailer",
  "Put four workouts on the calendar and choose a cardio",
  "Pick a January book",
  "Block 20 minutes every Sunday for the check-in",
];

export const PHASES: Phase[] = [
  {
    key: "p1", name: "Exam and airway",
    hands: "Two-hand and one-hand knots, instrument ties, trach tube parts laid out and named",
    checkpoints: ["Full head and neck exam on a volunteer in under 8 minutes, nothing missed", "Trach emergency steps out loud from memory"],
    weeks: [
      { start: "2027-01-04", n: 1, title: "The head and neck exam, the same way every time", from: "Your exam notes and the laryngeal anatomy cards" },
      { start: "2027-01-11", n: 2, title: "Noisy breathing: how worried should I be?", guides: [g("acute-stridor-and-upper-airway-obstruction", "Acute stridor")] },
      { start: "2027-01-18", n: 3, title: "Trachs: the parts, the change, the emergency", guides: [g("tracheostomy-emergencies", "Tracheostomy emergencies")] },
      { start: "2027-01-25", n: 4, title: "Swollen airways and the front-of-neck airway", guides: [g("supraglottitis", "Supraglottitis"), g("angioedema", "Angioedema")] },
    ],
  },
  {
    key: "p2", name: "Bleeding and infection",
    hands: "Simple, mattress and running sutures; laying out a nosebleed tray in order",
    checkpoints: ["First three moves for every emergency covered so far, in under 60 seconds each"],
    weeks: [
      { start: "2027-02-01", n: 5, title: "The nosebleed that won't stop", guides: [g("epistaxis-anterior", "Epistaxis: anterior"), g("epistaxis-posterior-and-refractory", "Epistaxis: posterior")] },
      { start: "2027-02-08", n: 6, title: "Bleeding after surgery: neck hematoma, tonsil, carotid", guides: [g("post-thyroidectomy-neck-hematoma", "Neck hematoma"), g("post-tonsillectomy-hemorrhage", "Post-tonsillectomy hemorrhage"), g("head-and-neck-tumor-bleed-and-carotid-blowout", "Carotid blowout")] },
      { start: "2027-02-15", n: 7, title: "Neck infections that can kill", guides: [g("peritonsillar-abscess", "Peritonsillar abscess"), g("retropharyngeal-abscess", "Retropharyngeal abscess"), g("ludwig-angina-and-odontogenic-neck-infection", "Ludwig angina")] },
      { start: "2027-02-22", n: 8, title: "Kids: airway, foreign bodies, button batteries", guides: [g("pediatric-airway-foreign-body", "Pediatric airway foreign body"), g("ear-and-nasal-foreign-bodies", "Ear and nasal foreign bodies")] },
    ],
  },
  {
    key: "p3", name: "Ear, nose and face",
    hands: "Layered closure on a practice pad; otoscopy on every willing volunteer",
    checkpoints: ["Read 10 audiograms and describe 10 eardrum photos correctly"],
    weeks: [
      { start: "2027-03-01", n: 9, title: "Looking in the ear and reading an audiogram", from: "The otology pathology drafts" },
      { start: "2027-03-08", n: 10, title: "Sudden hearing loss and the face that won't move", guides: [g("sudden-sensorineural-hearing-loss", "Sudden hearing loss"), g("acute-facial-nerve-paralysis", "Facial paralysis")] },
      { start: "2027-03-15", n: 11, title: "When sinusitis becomes an emergency", guides: [g("orbital-complications-of-sinusitis", "Orbital complications"), g("acute-invasive-fungal-sinusitis", "Invasive fungal sinusitis")] },
      { start: "2027-03-22", n: 12, title: "Facial trauma: what can't wait until morning", guides: [g("nasal-septal-hematoma", "Septal hematoma"), g("auricular-hematoma", "Auricular hematoma"), g("facial-lacerations-and-soft-tissue-trauma", "Facial lacerations"), g("mandible-fracture", "Mandible fracture")] },
    ],
  },
  {
    key: "p4", name: "The general intern",
    hands: "Writing admission orders and a sign-out for a made-up patient",
    checkpoints: ["10 floor calls answered with a plan and a clear point to call for help", "10 CTs read with a fixed search pattern"],
    weeks: [
      { start: "2027-03-29", n: 13, title: "Floor calls: fever, low blood pressure, fast heart rate", from: "A general surgery intern text" },
      { start: "2027-04-05", n: 14, title: "My first ICU month: shock, ventilators, lines", from: "An ICU text" },
      { start: "2027-04-12", n: 15, title: "Before and after surgery: fluids, pain, clots, calcium", guides: [g("chyle-leak-after-neck-surgery", "Chyle leak")] },
      { start: "2027-04-19", n: 16, title: "Reading a neck, sinus and temporal bone CT", from: "Radiology teaching files" },
    ],
  },
  {
    key: "p5", name: "Operating room",
    hands: "Tying on a moving or deep target; naming the common ENT tray instruments",
    checkpoints: ["Draw the neck levels from memory", "List the steps and main dangers of 5 common operations"],
    weeks: [
      { start: "2027-04-26", n: 17, title: "Neck anatomy and the adult neck mass", guides: [g("adult-neck-mass", "Adult neck mass")] },
      { start: "2027-05-03", n: 18, title: "The first cases: tonsils, tubes and trachs", from: "Operative atlas; tonsil and tube guidelines" },
      { start: "2027-05-10", n: 19, title: "Thyroid and neck dissection, step by step", from: "Operative atlas; thyroid drafts" },
      { start: "2027-05-17", n: 20, title: "Flaps and laryngectomy: is this neck a trach or a stoma?", guides: [g("free-flap-concern", "Free flap concern"), g("pharyngocutaneous-fistula", "Pharyngocutaneous fistula")] },
    ],
  },
  {
    key: "p6", name: "Call night rehearsal",
    hands: "Everything so far, timed",
    checkpoints: ["A 12-page mock call night, scored by a resident or friend with an answer key"],
    weeks: [
      { start: "2027-05-24", n: 21, title: "Calling the attending: the 60-second consult", from: "\"When to call the attending\" in every guide" },
      { start: "2027-05-31", n: 22, title: "I ran a mock call night. Here's what I missed", from: "Your own misses from weeks 1 to 21" },
      { start: "2027-06-07", n: 23, title: "Day one: what I know, what I don't, what's in my bag", from: "The five day-one goals" },
    ],
  },
];

export const DAY_ONE = "2027-07-01";
export const PLAN_START = "2027-01-04";
export const PLAN_END = "2027-06-13";
export const ALL_WEEKS = PHASES.flatMap((p) => p.weeks.map((w) => ({ ...w, phase: p })));
export const WEEK_STEPS = [
  { key: "study", label: "Studied" },
  { key: "skill", label: "Practiced" },
  { key: "video", label: "Filmed" },
] as const;
export const TEST_WEEKS = ["2027-01-04", "2027-03-29", "2027-06-07"];

export const weekKey = (n: number, step: string) => `w${n}:${step}`;
export const checkpointKey = (phase: string, i: number) => `${phase}:check${i}`;
export const setupKey = (i: number) => `setup:${i}`;

export const CHECK_KEYS = new Set<string>([
  ...ALL_WEEKS.flatMap((w) => WEEK_STEPS.map((s) => weekKey(w.n, s.key))),
  ...PHASES.flatMap((p) => p.checkpoints.map((_, i) => checkpointKey(p.key, i))),
  ...SETUP.map((_, i) => setupKey(i)),
]);

// Weekly targets.
export const TARGETS = { study: 10, workouts: 4, cardio: 150, reading: 140 };
// Goals for the whole road.
export const GOALS = { goodWeeks: 18, books: 6, nonMedical: 4 };
