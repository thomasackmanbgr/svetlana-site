# Svetlana-T clinic blog plan

Posts live in `content/blog/<lang>/<slug>.md`, one file per language (`az`, `ru`, `en`), same slug in all three.
`python3 make_v2.py && python3 build.py` builds the pages (`/bloq/<slug>/`, `/ru/blog/<slug>/`, `/en/blog/<slug>/`),
the blog lists and sitemap.xml. Commit the generated folders too (Render serves the repo as a static site).
Code: `blog.py` (called by build.py). Box: `[[book]]` = appointment box with phone.

## Who we write for

Pet owners in Baku (cats and dogs mostly), in Azerbaijani, Russian and English. Calm, kind, practical advice
that helps them care for their pet and know when to come to the clinic.

## Rules (medical accuracy first, then Google)

- **3 posts per week**, each in all three languages, dated the day they're written.
- **Accuracy is the top rule.** Only well-established, mainstream veterinary information. No dosages, no
  specific medicine names to give at home, no home treatment that replaces a vet. Hedge ("usually", "often",
  "your vet will decide"). Always say clearly which signs mean "see a vet today". When unsure, leave it out.
  Never invent statistics, studies, quotes, prices or patient stories.
- Facts about the clinic must match the site (`src/base.html`): services (check-ups, vaccinations, ultrasound,
  lab tests, microscopy, skin problems, spay/neuter, surgery, dental scaling, parasite treatment,
  injections/drips, grooming/hygiene), pharmacy and pet food shop. Vet hours Wed–Sat 11:00–16:00, shop
  11:00–19:00, lunch 14:00–15:00, closed Mon and Tue. 68 Mahammad Hadi St, Baku. Phone 050 653 08 77.
  Never mention prices. Don't name the doctor.
- **Azerbaijani is the main language**: natural modern Azerbaijani, formal "siz". Russian uses "вы".
  English plain and friendly. Each version should read naturally, not as a word-for-word translation.
- 400–700 words per language. Short paragraphs, `##` headings, lists where helpful. End with `[[book]]`.
- Link 1–2 related existing posts in the same language: AZ `[text](/bloq/slug/)`, RU `[text](/ru/blog/slug/)`,
  EN `[text](/en/blog/slug/)`.
- Header: `title`, `description` (under ~155 characters), `date` (YYYY-MM-DD), `category` in that language:
  Qulluq / Уход / Pet care, Sağlamlıq / Здоровье / Health, Peyvənd və parazitlər / Прививки и паразиты /
  Vaccines & parasites, Qidalanma / Питание / Nutrition, Davranış / Поведение / Behaviour.
- After writing, move the topic to "Written" with its date.

## Written

- 2026-12-06 baytara-ilk-vizit (first vet visit: how to prepare)
- 2026-12-07 pisik-peyvend-cedveli (cat vaccinations: why, which diseases, how the schedule usually works)
- 2026-12-07 it-peyvend-cedveli (dog vaccinations incl. rabies: general schedule, booster idea)
- 2026-12-07 bire-ve-gene (fleas and ticks: signs, why year-round prevention, see a vet for products)
- 2026-12-14 qurd-dermani (worming: why indoor pets need it too, signs of worms)
- 2026-12-14 sterilizasiya-suallar (spay/neuter: common questions, recovery care at home)
- 2026-12-14 emeliyyatdan-sonra-qulluq (care after surgery: collar, wound, rest, warning signs)
- 2026-12-21 pisik-qusma-ne-vaxt-tecili (cat vomiting: when it's normal-ish and when it's urgent)
- 2026-12-21 it-ishal (dog diarrhoea: warning signs, when to see a vet today)
- 2026-12-21 pisik-tualet-problemi (cat not using the litter box / straining — male cat urinary blockage is an emergency)
- 2026-12-24 qulaq-genesi (ear mites: signs, why microscopy confirms it)
- 2026-12-24 deri-qasinmasi (itchy skin and hair loss: common causes, why diagnosis matters)
- 2026-12-24 dis-dasi (dental tartar: bad breath, scaling, home tooth care)

## Topics to write (in this order)

- qisda-ev-heyvanlari (winter care for pets in Baku: cold, wind, antifreeze danger)
- yayda-istivurma (heatstroke in summer: signs and first steps, then vet)
- pisik-ucun-zeherli-bitkiler (plants and foods toxic to cats — only well-established ones like lilies)
- it-ucun-zeherli-qidalar (foods toxic to dogs: chocolate, grapes/raisins, xylitol, onions)
- bala-pisik-evde-ilk-gunler (kitten's first weeks at home)
- kuchuk-evde-ilk-gunler (puppy's first weeks at home)
- yasli-pisik-qulluq (senior cats: changes to watch for, regular check-ups)
- yasli-it-qulluq (senior dogs: joints, weight, check-ups)
- pisik-qidalanma-esaslari (cat feeding basics: water, wet vs dry, no dog food)
- it-qidalanma-esaslari (dog feeding basics, treats, weight)
- artiq-ceki (overweight pets: risks, how to check body condition)
- qan-analizi-niye (why vets recommend blood tests)
- uzi-muayinesi (what an ultrasound shows and how to prepare)
- dirnaq-kesmek (nail trimming at home or at the clinic)
- tuk-qulluq-ve-qirxma (coat care, mats, grooming)
- paranal-vezileri (anal glands: scooting and what it means)
- pisik-stresi-ve-dasima (cat stress and travel)
- it-ve-usaqlar (dogs and children: safe habits)
- ev-heyvani-ile-seyahet (travelling with a pet: documents and vaccinations — check current official rules)
- dermani-pisike-nece-vermeli (how to give a pill to a cat)
- ilk-yardim-cantasi-heyvan (pet first-aid kit and what not to do)
- yad-cisim-uddu (pet swallowed something: what to do, why not to induce vomiting at home)
- pisik-qusma-tuk-yumagi (hairballs)
- gozde-axinti (eye discharge and red eyes)
- oskuruk-ve-asqirma (coughing and sneezing in cats and dogs)
- hamile-pisik (pregnant cat: care and when to call the vet)
- yeni-heyvan-goturmek (adopting a pet: first vet checks)
- heyvan-pasportu-ve-cip (pet passport and microchip: what they're for)
