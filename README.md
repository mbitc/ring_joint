# Modular Ring Joint Platform
## Engineering Information Bulletin

---

# 1. Projekto santrauka

Projektas vysto kompaktišką modulinį robotinį sąnarį, pagrįstą žiedine mechanine architektūra, sraigtiniu judesio perdavimu ir parametriniu CAD generavimu naudojant Python + FreeCAD.

Sistema orientuota į:

- edukacinius robotus
- modulinius žaislus
- lengvus manipuliatorius
- eksperimentines kinematines sistemas
- mažų apkrovų mechatroniką
- parametrinę gamybą

Pagrindinė idėja – pakeisti tradicinę reduktoriaus ir veleno architektūrą į žiedinį, kompaktišką ir lengvai parametrizuojamą sąnarį.

---

# 2. Sistemos architektūra

## 2.1 Pagrindiniai komponentai

Sistema susideda iš:

1. Vidinio žiedo (fiksuoto korpuso)
2. Išorinio žiedo (judančio elemento)
3. Helisinio sraigto
4. Sraigtinio griovelio
5. Kompaktiško variklio
6. Lubrikacijos kanalų
7. Modulinės jungties sistemos

---

# 3. Mechaninė koncepcija

## 3.1 Vidinis žiedas

Vidinis žiedas yra pagrindinis sistemos korpusas.

Funkcijos:

- variklio laikymas
- elektronikos apsauga
- sraigto vedimas
- apkrovų paskirstymas
- jungčių laikymas

### Baziniai matmenys

| Parametras | Reikšmė |
|---|---|
| Išorinis diametras | 52 mm |
| Vidinis diametras | 36 mm |
| Plotis | 22 mm |
| Sienelės storis | 8 mm |

Vidinio žiedo konstrukcija projektuojama taip, kad būtų galima:

- 3D spausdinimas
- parametrinis mastelio keitimas
- skirtingų variklių integracija
- modulinis remontas

---

## 3.2 Išorinis žiedas

Išorinis žiedas yra judantis mechaninis elementas.

### Funkcijos

- judesio perdavimas
- apkrovų laikymas
- segmentų sujungimas
- išorinių konstrukcijų tvirtinimas

### Baziniai matmenys

| Parametras | Reikšmė |
|---|---|
| Vidinis diametras | 60 mm |
| Išorinis diametras | 68 mm |
| Plotis | 22 mm |
| Radialinis tarpas | 4 mm |

---

# 4. Sraigtinė pavara

## 4.1 Sraigto principas

Sistema naudoja helisinį sraigtą vietoje tradicinio reduktoriaus.

Tai leidžia:

- sumažinti mechanikos sudėtingumą
- sujungti guolio ir pavaros funkcijas
- sumažinti triukšmą
- pagerinti apkrovų paskirstymą
- naudoti storą lubrikantą kaip slopinimo terpę

---

## 4.2 Sraigto geometrija

| Parametras | Reikšmė |
|---|---|
| Efektyvus diametras | ~56 mm |
| Profilio storis | 3 mm |
| Žingsnis | 6–8 mm |
| Įėjimo kampas | 20–30° |

---

## 4.3 Sraigto profilis

Buvo analizuojami:

- trapeciniai profiliai
- fragmentiniai profiliai
- hibridiniai profiliai

Tyrimo kryptis:

- trinties mažinimas
- lubrikanto cirkuliacija
- apkrovų paskirstymas
- mažesnis paviršiaus dilimas

---

# 5. Lubrikacijos sistema

## 5.1 Problema

Mažo dydžio mechaniniuose mazguose atsiranda:

- vietinis slėgis
- paviršiaus dilimas
- trinties šuoliai
- vibracijos

---

## 5.2 Sprendimas

Projektuojami:

- cirkuliaciniai kanalai
- helisiniai lubrikacijos takai
- slėgio išlyginimo zonos
- fragmentuoti sraigto paviršiai

Naudojami:

- silikoniniai tepalai
- PTFE pagrindo lubrikantai
- tiršti polimeriniai tepalai

---

# 6. Variklio sistema

## 6.1 Ankstyvas variantas

Pradinis projektas buvo paremtas 2208 BLDC outrunner tipo varikliu.

### 2208 charakteristikos

| Parametras | Reikšmė |
|---|---|
| Statoriaus Ø | ~22 mm |
| Rotoriaus Ø | ~28 mm |
| Aukštis | ~10 mm |
| Momentas | ~0.1–0.15 Nm |

---

## 6.2 Dabartinis variantas

Projektas perėjo prie kompaktiško servo sprendimo.

### JOY‑IT COM‑MOTOR05

| Parametras | Reikšmė |
|---|---|
| Įtampa | 4.6–6 V |
| Sukimo momentas | ~0.147 Nm |
| Greitis | ~120 RPM |
| Matmenys | 32.6 × 32 × 12.5 mm |
| Svoris | ~9 g |

---

# 7. Elektronika

Elektronika projektuojama žiedo viduje.

## Galimi komponentai

- MCU
- 3-phase driver
- Hall jutikliai
- magnetinis enkoderis
- PWM valdymas
- lanksti PCB

Tikslas:

- minimali laidų sistema
- modulinis surinkimas
- mažas energijos suvartojimas

---

# 8. Modulinės jungtys

## Konstrukcija

Naudojamos statmenos jungtys.

Tai leidžia:

- jungti modulius be orientacijos
- kurti daugiaašes sistemas
- greitai keisti modulius
- mažinti surinkimo laiką

Galimi sprendimai:

- snap-fit
- spyruokliniai kontaktai
- magnetiniai kontaktai

---

# 9. Parametrinis projektavimas

Projektas vystomas naudojant:

- Python
- FreeCAD
- parametrinę architektūrą

---

## 9.1 Programinė struktūra

```text
ring_joint/
│
├── config.py
├── motor.py
├── materials.py
├── physics.py
├── geometry.py
├── assembly.py
└── main.FCmacro
```

---

## 9.2 Tikslai

Python sistema leidžia:

- automatiškai generuoti geometriją
- skaičiuoti apkrovas
- tikrinti tilpumą
- generuoti skirtingus variantus
- automatizuoti prototipų iteracijas

---

# 10. Fizikos modeliavimas

Planuojami analitiniai skaičiavimai:

- sukimo momentas
- radialinės jėgos
- kontaktinis slėgis
- trintis
- apkrovų paskirstymas
- saugos koeficientai

Tikslas:

Sistema turi automatiškai pateikti:

- OK
- WARNING
- FAIL

pagal pasirinktą geometriją ir apkrovą.

---

# 11. Gamybos technologijos

## 11.1 Pradinės medžiagos

- PETG
- Nylon / PA6
- TPU slopinimo elementai

---

## 11.2 Eksperimentinės kryptys

Buvo svarstomi:

- granito-betono mišiniai
- kompozitiniai žiedai
- didelio diametro segmentiniai žiedai

Tikslas:

- vibracijų mažinimas
- masės optimizacija
- pigesnė gamyba

---

# 12. Potencialios panaudojimo sritys

## Edukacija

- STEM robotika
- konstruktoriai
- mokomieji robotai

---

## Žaislų industrija

- interaktyvūs žaislai
- animatronika
- moduliniai robotai

---

## Mechatronika

- lengvi manipuliatoriai
- kamerų sistemos
- stabilizavimo mechanizmai
- eksperimentiniai sąnariai

---

# 13. Projekto būklė

## Šiuo metu:

✔ Sukurta parametrinė architektūra
✔ Generuojami baziniai žiedai
✔ Veikia Python + FreeCAD pipeline
✔ Pradėtas sraigto griovelio modeliavimas
✔ Parinktas kompaktiškas variklis
✔ Analizuojama fizika

---

# 14. Tolimesni etapai

## Etapas 1

- pilnas sraigto modelis
- apkrovų analizė
- judesio simuliacija

## Etapas 2

- prototipo spausdinimas
- tribologiniai testai
- nusidėvėjimo analizė

## Etapas 3

- pilna elektronika
- servo valdymas
- modulinis robotas

---

# 15. Projekto esmė

Šio projekto esmė nėra tik sukurti mechaninį sąnarį.

Tikslas – sukurti:

- parametrinę mechatroninę platformą
- lengvai gaminamą sistemą
- kompaktišką modulinį robotikos elementą
- eksperimentinę architektūrą mažiems robotams ir edukaciniams įrenginiams

Projektas jungia:

- mechaniką
- parametrinį programavimą
- CAD automatizavimą
- fiziką
- eksperimentinę gamybą
- robotiką

---

# 16. Contact / Collaboration

Project status:
Experimental engineering platform

Areas of interest:

- robotics
- educational systems
- toy manufacturing
- mechatronics
- CAD automation
- rapid prototyping
- modular kinematics

Open for:

- prototyping collaboration
- engineering discussion
- mechanical optimization
- educational adaptation
- manufacturing partnerships

