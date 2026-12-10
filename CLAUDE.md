# CLAUDE.md — Whyforia ep. 002 (Gen Z dating)

Regulile generale, vocea, uneltele și istoricul: `whyforia/whyforia-core`, `CLAUDE.md` (sursa de adevăr). Aici: deciziile episodului.

## 0. Episodul
| | |
|---|---|
| Titlu (ales de proprietar, 9 dec 2026, 13:16) | **Why Gen Z Stopped Dating (It's Not What You Think)** |
| Teză | Nu au renunțat la dragoste; fiecare pas a devenit prea scump: în bani, în curaj, în reputație. Spectatorul Gen Z trebuie să se simtă înțeles, nu certat |
| Personaje | Dan și Maya, 24 de ani, același oraș; povestea de vineri seara, cafeneaua, „tribunalul” din capul lui Dan |
| Fapte și surse | `research/ep002-facts.md` (S1–S22). Sursele doar în descriere, nu pe ecran |
| Script | `episodes/002-gen-z-dating.md` ← `sound/ep002/ep002_lines.json` |
| Schiță vizuală | `plans/ep002-visual.md` (o metaforă pe idee, scene-cheie) |
| Vocea | Whyforia Narrator v1, `tts-parallel.yml` |
| Cerințe proprietar (9 dec 2026, 00:59) | fiecare scenă ≤ 5 s și captivantă; **toate personajele au gură** (vorbesc, zâmbesc, se strâmbă); mișcare naturală și poziții corecte; exprimare, gramatică, punctuație, intonație impecabile; lucru cap-coadă fără aprobări (01:04: „ai acceptul meu pentru orice”) |

## Jurnal
| Data | Ce |
|---|---|
| 2026-12-09 | Repo pornit din uneltele ep. 001; fișa de fapte (22 de surse citite direct); script v3 (133 de replici, ~1.670 de cuvinte, ~11 min) |
| 2026-12-09 | Vocea: 133 de replici (Whyforia Narrator v1), verificate pe două modele ASR; 6 refăcute. Mix 10:05 la -14 LUFS: muzică doar în 5 momente scurte (deschidere, tribunalul, „trei metri”, finalul, ieșirea), 2 lovituri de bas, un „whoosh” discret la fiecare capitol |
| 2026-12-09 | Grafică: kit nou `kit02` (personaje cu gură: zâmbet, încruntare, vorbit, uimire), 161 de desene unice → 181 de cadre, toate ≤ 5 s; replicile lungi cu un singur desen au tăietură de cadru în aceeași acțiune. Verificat pe foi de contact (început și sfârșit de cadru) + test pe fiecare al doilea cadru |
| 2026-12-09 | Schița vizuală `plans/ep002-visual.md`; pachetul YouTube (titluri propuse, descriere, capitole, surse) în `episodes/publish/002-youtube.md`. LanguageTool: nicio greșeală reală |
| 2026-12-09 | **Corecturi după previzualizare (proprietarul, 11:19):** 9 scene semnalate (alergat/mers în gol la 9:32, 5:03, „THE PRICE”, „DESERT”; WATCH TIME ieșea din chenar; semaforul peste capul ei; eticheta peste fața Mayei; „?” peste fața străinei; ganterele neprinse de mâini). Cauza comună la mers: pasul era legat de ceas → acum de distanța parcursă (kit02). Plus 15 probleme găsite de auditul nou (bule și contoare peste fețe, capete tăiate, ecrane goale, personaje care alunecă stând). Randare: `ep002-render-4`; apoi eticheta de capitol desenată în spațiul ecranului (nu mai e tăiată la cut-in-uri): **`ep002-render-5` = versiunea curentă** |
| 2026-12-09 | Titlul ales (13:16). Subtitrare EN (`episodes/publish/002-captions-en.srt`, 285 de replici) + 14 limbi (`captions002/`, verificate cu `build_captions_ep002.py`: 0 erori), titluri și descrieri traduse (`002-translations-built.json`). Thumbnail-uri A/B/C în `thumbnails/ep002/`, de ales de proprietar. **4K: Release `ep002-render-6`** (`whyforia_ep002_scale2.mp4`, 950 MB) |
| 2026-12-09 | Thumbnail ales (proprietarul, 13:56): **K** — Dan cu florile sub reflector + ștampila „GUILTY OF TRYING” (`thumbnails/ep002/ep002_thumb_K_flowers.png`, script `make_ep002_v5.py`). Variantele A–O rămân în repo |
| 2026-12-09 | **Thumbnail final (proprietarul, 14:14): K v2** — Dan cu buchetul ținut de tulpini, înclinat spre fată, sub reflector; judecătorul sus-stânga lovind cu ciocanul, „GUILTY OF TRYING!” în bula lui; fata cu coadă castanie, privire de ironie; public de cinema în dreapta, mirat/trist. Fișier: `thumbnails/ep002/ep002_thumb_K_flowers.png` (`make_ep002_v5.py`) |
| 2026-12-09 | **Upload pe YouTube:** video `CKa1svjZZ6s` (urcat de proprietar de pe telefon, 4K), **privat**. Completat în Studio: titlu, descriere cu capitole + surse, thumbnail K v2, tag-uri, English (UK), Education, AI use = Yes, nu e pentru copii, locuri/concepte automate oprite; subtitrarea EN (en-GB, manuală, publicată); cele 14 limbi (titlu + descriere + subtitrare, toate publicate; verificat pe pagina videoului: 15 piste manuale). Rămâne un draft „English” nepublicat (duplicat, invizibil). De decis de proprietar: playlistul și publicarea (acum sau programat) |
| 2026-12-09 | Ecran de final pus (proprietarul, 19:24): abonare Whyforia + videoul ep. 001 „AI 2027”, ultimele 20 s (9:45–10:05). Playlistul și publicarea rămân la proprietar |
| 2026-12-10 | **Ep. 002 PUBLIC** (proprietarul, 12:30): `CKa1svjZZ6s` trecut din unlisted pe public (verificat pe pagina videoului: isUnlisted=false). Verificat înainte: titlu, descriere, thumbnail K, 15 tag-uri, EN-GB + 14 limbi publicate, ecran de final, playlist „Gen Z, Explained” |
| 2026-12-10 | **Test A/B de thumbnail pornit (proprietarul, 21:50): W „DATING CRASHED.” vs V „NEXT. NEXT. NEXT.”** (K scos din test după CTR 1,8% în primele 9 h). Variantele noi: runda 8 (P/Q/R/S, `make_ep002_v8.py`) și runda 9 (T/U/V/W, `make_ep002_v9.py`). Metrica: CTR la 48 h |
