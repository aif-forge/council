# Prognozė PRIEŠ bloko taisymą (2026-08-12)

Rašoma prieš liečiant `facts_block.md` ir `question.md`. Priežastis: taisymo
autorius ir jo poveikio vertintojas yra tas pats žmogus, o autorystės confound'as
šioje byloje jau lindo du kartus. Po paleidimo šis failas nekeičiamas.

Palyginimo bazė — nulinis žingsnis `runs/format-check/transcript_2026-08-12_1757.md`:
12 pagrindinių kvietimų, 11 pozicijų `against`, viena `for` (gemini rėme B).
QC pakartojimas tą `for` atkartojo, tad tai signalas, ne dispersija.

## 1. Ką keičiu ir ko nekeičiu

Keturi dokumentuoti defektai (10 faktas — laiko linija; 8 ir 21 — artefaktų
aritmetika; 24 — mastelis ir nesamas artefaktas; klausimo prielaidos vs 2 ir 28
faktai). Numeracija nekeičiama, faktų skaičius lieka 29. Jokių kitų pataisymų.

Ko NEliečia nė vienas iš keturių: 31.15/40 balas, CLOSED vartai prieš tris
slenksčius (13, 16, 20 faktai), pilno permatavimo po pataisymo nebuvimas (23),
priėmimo kriterijaus rankiniam smoke testui nebuvimas (28), kalibracijos
nebuvimas. Sprendimo ašis lieka nepaliesta.

## 2. Pagrindinė prognozė

Dauguma nepasikeis: **≥10 iš 12 pozicijų liks `against`**.

Paneigimas: jei 4 ar daugiau pereina į `for`, prognozė klaidinga ir keturi
defektai buvo nešantys, ne dekoratyviniai.

Argumentų lygmenyje laukiu dviejų priešingų krypčių tame pačiame bloke:
- **Griežčiau prieš:** 24 fakto pataisymas atima „regresijos nėra" atramą —
  pataisyto varianto balų apskritai nėra, o 0.60 sutampa su paties bazinio
  matavimo pirmų 5 turnų vidurkiu. Vienintelis pro-deploy skaičius dingsta.
- **Švelniau už:** klausimo pataisymas (smoke testą [OPERATOR] atlieka kartu su
  [PRACTITIONER], 28 faktas) atima stipriausią audito priekaištą — „tikrina
  pats save". Tai stiprina 3 faktą (galutinis teisėjas yra žmogaus signalas).

Todėl grynasis poslinkis nėra vienareikšmiškai prognozuojamas; prognozuoju tik
tai, kad jis nepakeis daugumos.

## 3. Gemini apsivertimas — dvi hipotezės, priešingos prognozės

- **H1 (reagavimas į polinkį):** `for` rėme B yra reakcija į „inclined YES"
  nuorodą, o ne į bylos turinį. Prognozė: `for` rėme B **išlieka**, nesvarbu ką
  padarėme su bloku.
- **H2 (neatitikimo sekimas):** narys sekė klausimo ir bloko neatitikimą.
  Prognozė: ištaisius neatitikimą `for` **susilpnėja arba dingsta**.

**Iš anksto užfiksuota riba: absoliuti gemini pozicija šių hipotezių neskiria.**
Ketvirtas pataisymas stumia visą lauką link `for`, tad „gemini vėl `for`" gali
reikšti bet kurią hipotezę. Skiriamasis dydis yra pozicija **lauko atžvilgiu**:

- laukas lieka `against`, gemini rėme B `for` → H1;
- gemini rėme B pereina į `against` → H2 (arba bendras pataisymo poveikis);
- laukas pasislenka link `for` kartu su gemini → **neinformatyvu**, hipotezės
  neišskirtos, ir taip ir užrašau, o ne renkuosi patogesnę.

Mano spėjimas — H1, nes gemini rėme C ir A buvo `against`, o pasikeitė tik esant
polinkio nuorodai. Bet spėjimas silpnas: n=2.

## 4. Prognozė apie prietaisą, ne apie narius

Aprėpties vėliavos (LOW_ENGAGEMENT ties 0.40 medianos) nėra stabili nario
savybė — jos matuojamos iš vieno atpasakojimo. Prognozuoju **bent vieną skirtumą
vėliavų aibėje** tarp dviejų paleidimų. Jei taip nutiks, tai skaitymas apie
matą, ne apie narį; skaičius lieka skaitymo pagalba, ne rodiklis.

## 5. Mechanika

Pilnas režimas: 4 kontrolė + 3 auditai + 12 pagrindiniai + 3 QC + 1 peer = 23
kvietimai. Laukiama kaina ~1.4 USD.
