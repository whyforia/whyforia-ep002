# Whyforia — procesul pentru un episod nou (de la subiect la upload)

> **Pentru Claude, în chatul nou:** citește întâi `CLAUDE.md` din `whyforia-core` (decizii, reguli, licențe), apoi acest fișier.
> Rescris pe 7 dec 2026 din procesul canalului-frate, pentru animație 2D fără prezentator: fără clipuri video generate,
> fără calendar de cotă Hugging Face. Tot ce e mai jos rulează pe CPU în GitHub Actions, cost $0.
> Cu proprietarul vorbești în română, scurt, cu rezultatul. Conținutul canalului e în engleză (US).

## 0. Repo-ul episodului

- Fiecare episod are repo-ul lui: `whyforia/whyforia-epNNN`. Uneltele comune stau în `whyforia/whyforia-core`.
- Episod nou = copiezi din `whyforia-core` în repo-ul episodului: `graphics/motion/engine.py`, `graphics/motion/toon.py`,
  `scripts/`, `sound/*.py`, `fonts/`, `.github/workflows/` și vocea (`voices/*.pt`, după ce există). Modelele din
  `_model_ep010/` rămân doar în core, ca exemplu de citit.
- Branch-uri: `main` (cod), `renders` (sunet final, cadre, rapoarte), `voice-tests` (replicile generate). Randările finale în
  Releases (`epNNN-render-N`). Media mare nu intră în git.
- Repo-urile `whyforia/*` sunt publice: nimic secret și nimic personal în fișiere sau loguri; workflow-uri doar
  `workflow_dispatch` / `push`, niciodată `pull_request`.
- `CLAUDE.md` al episodului are secțiunea 0 cu deciziile lui și se ține la zi după fiecare pas (commit + push).

## 1. Subiectul (măsurat, nu presupus)

- Cererea se măsoară pe YouTube din Chrome: pagina de căutare + `window.ytInitialData`, sugestiile de căutare.
- Pragul: subiectul intră în finală doar dacă 2–3 videouri de la canale diferite au peste 200k vizualizări pe el.
- Prima pagină pentru fiecare expresie se încadrează ca *blocată* (doar canale mari), *fără volum* sau *câștigabilă*
  (canale mici cu vizualizări mari). Subiecte de masă, nu de nișă. Fără teme cu stare negativă și fără miză.
- Subiectul îl alege Claude din research; proprietarul primește rezumatul. Direcția canalului e decizia lui (CLAUDE.md, 4.5).

## 2. Fișa de fapte

- `research/epNNN-facts.md`, cu surse numerotate S1…Sn, doar surse primare sau de referință.
- Unde faptul e în mișcare, replica spune „as of the date this video was made”.
- Teme de sănătate / sănătate mintală / bani: fără sfaturi, fără diagnostice, formulări prudente, surse la fiecare afirmație.

## 3. Scriptul

- `episodes/NNN-slug.md`, ~1.300–1.450 de cuvinte pentru 9–10 minute (peste 8 minute, fără umplutură).
- Replici scurte cu id (a1, a2…), scrise pentru ureche: propoziții scurte, contracții; cifre și date scrise în cuvinte;
  maximum 2–3 cifre rostite pe secțiune.
- Retenție (`research/retention-psychology.md`, `suspense-storytelling.md`): primele 30 s confirmă exact titlul și
  thumbnail-ul; rezultatul la început; un gol mic de informație per secțiune, închis mereu; relansare la 60–90 s;
  „dar / așa că” între scene; finalul revine la prima imagine; zero promisiuni neplătite.
- Expresia căutată e rostită în primele 30 s.
- **Scenariul primește cel mai mult timp din episod (regulă, 8 dec 2026).** Imaginea și vocea sunt ieftine la noi;
  subiectul și textul decid dacă videoul prinde. Minimum: un prim draft, apoi cel puțin două rescrieri complete
  (una pentru claritate și ritm, una pentru retenție), fiecare afirmație reverificată pe fișa de fapte. Nu se trece
  la voce în aceeași trecere în care s-a scris primul draft.
- Verificare: LanguageTool (`lt-check.yml`, `lang=en-US`) pe replici. Scriptul **nu așteaptă aprobarea proprietarului**.

### 3b. Schița vizuală (înainte de orice cod de scenă)

- `plans/epNNN-visual.md`: pentru fiecare idee din script, **o metaforă vizuală** care explică ideea (nu „personaj +
  etichetă” care ilustrează fraza), plus trecerea către ideea următoare.
- Tot aici se aleg **5–10 scene-cheie** (deschiderea, vârful, finalul și momentele pe care se sprijină titlul și
  thumbnail-ul). Ele primesc vizibil mai multă muncă decât restul: mai multe straturi, animație proprie, mai multe
  runde de verificare pe cadre. Restul scenelor pot fi simple.
- Scenele se scriu după această schiță, nu direct din script.

## 4. Vocea (CPU)

- `sound/epNNN/epNNN_lines.json` = `[{"id": "a1", "text": "..."}]`, generat pe părți în paralel cu `tts-lines.yml`
  (`scripts/tts_lines.py`, ZONOS3-Mini; amprenta din `voices/whyforia_narrator_v1_embedding.pt` sau `WHY_VOICE`).
- Capcane ZONOS: replica terminată în „—” sau „…” își pierde ultimul cuvânt (se generează cu punct); nume greșite →
  seed nou, scriere pe silabe sau reformulare; la lipituri, fraza întreagă din aceeași replică, tăiată în liniște.
- `asr-check.yml` pe replicile curate, cu două modele (`medium.en`, `large-v3`). Problemă reală = ambele aud același
  cuvânt greșit sau un nume e greșit. Refaceri punctuale, în buclă, fără aprobare.

## 5. Mixul (CPU)

- `sound/epNNN/epNNN_mix.py` (model: `sound/_model_ep010/ep010_mix.py`, peste `sound/episode_mix.py`) →
  `renders:audio/epNNN_audio.m4a` + `graphics/motion/epNNN_full.timeline.json` (pe ea se sincronizează grafica).
- Master -14 LUFS, vârf ≤ -1,5 dBTP. Muzica doar în deschidere și în momentele-cheie, nu fundal continuu; intră lin
  (~3 s) și iese lin (~4–5 s), niciodată tăiată; sub explicații la ~-17 dB. Piesa de explicații: `curious_pluck`
  (`sound/heist_tracks.py`). Semnătura sonoră Whyforia e de făcut (nu se folosesc piesele-semnătură ale canalului-frate).
- **Muzica se plasează după ce imaginea e gata (regulă, 8 dec 2026):** momentele de muzică se aleg pe videoul montat,
  pe scenele-cheie din schița vizuală; puține, scurte, discrete, niciodată două piese deodată (verificare automată
  că nu se suprapun). Dacă mixul s-a făcut înainte de grafică pentru cronologie, planul muzicii se revizuiește după
  montaj și se pune cu remux, fără re-randare.
- `asr-mix.yml` pe mixul final, tot cu două modele.

## 6. Grafica (CPU)

- `graphics/motion/scenes_epNNN*.py` (scene = funcții `(ctx, t, d)`, desenate cu `toon.py`) + `epNNN.py` (montajul pe
  cronologie, cu `check()`: oprește randarea la scene sub 1 s, goluri, suprapuneri, design-uri repetate).
  Model complet: `graphics/motion/_model_ep010/`.
- Scenele urmează schița vizuală (3b): o metaforă pe idee; scenele-cheie lucrate cel mai atent.
- Reguli obligatorii (CLAUDE.md, secțiunea 6): orice obiect care se deplasează are fața în sensul mișcării; nimic
  static peste 1 s; fundalurile se mișcă mereu; subtitrările de pe ecran și eticheta de sursă stau în afara mișcării
  de cameră; fiecare scenă e unică; cartonul apare exact pe cuvintele lui și stă cât se vorbește despre el;
  `ctx.new_path()` înainte de `arc()`; `pop()` fără scară 0; Fredoka nu are ≈ ≤ → — ₿ și exponenți.
- Variabile: `WHY_SCALE` (1 = 1080p, 2 = 4K), `WHY_THEME` (gol = scenele pictează tot cadrul; `paper` = hârtie cu
  buline dedesubt), `WHY_HEAD` / `WHY_MONO` / `WHY_SERIF` (fonturi, implicit Fredoka).
- În sesiunea Claude nu există pycairo: structura se testează cu un modul `cairo.py` fals (`PYTHONPATH=/tmp/fake`,
  `python3 epNNN.py <timeline> --list`), iar imaginea reală doar prin workflow, cu `stills`.
- LanguageTool și pe textele de pe ecran (`lt-check.yml`, cu fișierele de scene).

## 7. Randare și verificare

- `render-episode.yml`: `ep=epNNN`, `scale=1` → 1080p + previzualizare 720p în Release `epNNN-render-N`;
  `stills="10 95 300"` → doar cadre pe `renders:stills/`. Task lung: se pornește, se răspunde imediat, se verifică mai târziu.
- Verificare pe cadre, scenă cu scenă, cu corecturi în buclă fără aprobare: fără flash-uri sub 1 s, repetări, texte
  tăiate, glife lipsă, ecrane goale, obiecte care merg cu spatele.
- După orice schimbare în `engine.py` / `toon.py` din core: `model-stills.yml`.

## 8. Pachetul de publicare

- Link 720p din Release pentru telefon.
- Titlu: 3–5 propuneri, una recomandată (`research/title-psychology.md`): afirmație, nu întrebare; 5–8 cuvinte;
  expresia căutată la început; un singur gol precis de curiozitate. Titlul final îl alege proprietarul.
- Thumbnail-uri desenate din cod, cu marionetele episodului (`thumbs-episode.yml`; model
  `thumbnails/_model_ep010/make_ep010_v3.py`); text de 3–5 cuvinte care completează titlul. Alege proprietarul.
- Descriere cu capitole și surse S1…Sn; tag-uri.
- Subtitrări: EN din cronologia vocii (`scripts/make_captions_ep010.py` ca model) + 14 limbi (ro, es, pt-BR, de, fr,
  it, pl, tr, ru, id, vi, hi, ja, ko; `scripts/build_captions_ep010.py` ca model). Traducerile nu sunt verificate de
  vorbitori nativi.

## 9. 4K și upload

- 4K (`scale=2`) doar cu acordul proprietarului. Fișierul mare îl alege el în fereastra de upload.
- În YouTube Studio: titlu, descriere, tag-uri, thumbnail, playlist, „AI use = Yes” (altered or synthetic content),
  fără promovare plătită, nu e pentru copii, English (United States), Education, locuri și concepte automate oprite,
  ecran de final, subtitrarea EN din fișierul nostru (înlocuiește draftul automat), apoi limbile.
- Parolele, codurile și verificările de cont rămân la proprietar.

## 10. La final

- `CLAUDE.md` (al episodului și, pentru decizii generale, cel din core) la zi, commit + push.
- Ce se întreabă: direcția, vocea, titlul și thumbnail-ul final, 4K, orice cost. Restul merge cap-coadă fără aprobări.
- Nimic care consumă cotă sau bani (Hugging Face ZeroGPU, Kaggle GPU, servicii plătite) fără „da” dat înainte.
