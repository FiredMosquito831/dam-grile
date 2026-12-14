# Sinteza teorie — Dispozitive și aplicații mobile · Semestrul 1, 2026-2027
Surse: F001 (EN_DMA_01 - Android (Intro), 28 sept - 4 oct), F002 (EN_DMA_02 - Android (Basics), 5-11 oct); vezi `Surse si acoperire.md`.
Generat: 2026-10-23 · Ordinea de studiu: sinteză → quiz → cheatsheet → flashcards
Surse suplimentare: F015 = EN_DMA_04 - Android (UI-UX Controls.pdf (51 pagini), F016 = EN_DMA_05 - Android (UI-UX Adapters.pdf (39 pagini), F017 = EN_DMA_06 - Android (Async Op.pdf (39 pagini). În corp, „04 p.N”, „05 p.N” și „06 p.N” reprezintă indexul paginii din fișierul PDF, nu numărul tipărit pe slide.
Mențiune de acoperire: agregatul `DMA - Toate cursurile (01-05).pdf` nu aduce conținut nou față de fișierele de curs separate; sinteza extinsă folosește fișierele separate, iar agregatul nu a fost recitit ca sursă independentă (conform indicației de agregare). Temele trimise nu sunt sursă.

## Harta conceptuală

Pe straturi, săgeata merge de la stratul inferior spre cel superior; pe lifecycle, eticheta e callback-ul. CONFLICT (drivere, nerezolvat): nodul Drivere urmează 01 p.28–29; 01 p.42–44 pun driverele în Linux Kernel.

```mermaid
graph BT
  %% Straturi (H2-1, H2-2)
  HW["Hardware și SoC (hardware) (H2-1)"]
  DRV["Drivere (drivers) (H2-2)"]
  KRN["Kernel Linux (kernel) (H2-2)"]
  SVC["Servicii de bază și Telephony (basic services) (H2-2)"]
  UI["Interfața utilizator (user interface) (H2-2)"]
  APP["Aplicații (applications) (H2-2)"]
  %% Versiune, componente, build, APK (H2-3, H2-4, H2-5, H2-7, H2-10)
  API["Nivel API (API level) (H2-3)"]
  COMP["Componente și Context (components) (H2-7)"]
  MAN["Manifest AndroidManifest.xml (H2-5)"]
  BG["build.gradle și Gradle build (H2-5)"]
  UNE["Android Studio: Run și Logcat (IDE) (H2-10)"]
  APK["APK (Android Package) (H2-5)"]
  INS["Instalare și verificare semnătură (H2-5)"]
  RT["Runtime: Dalvik (JIT) sau ART (AOT) (H2-4)"]
  %% Ciclul de viață (H2-8)
  CRE["Stare: Created (H2-8)"]
  STA["Stare: Started, visibilă (H2-8)"]
  RES["Stare: Resumed, în prim-plan (H2-8)"]
  PAU["Stare: Paused, parțial vizibilă (H2-8)"]
  STO["Stare: Stopped, ascunsă (H2-8)"]
  DES["Stare: Destroyed (H2-8)"]
  %% Intenturi (H2-9)
  EXP["Intent explicit (explicit intent) (H2-9)"]
  IMP["Intent implicit (implicit intent) (H2-9)"]
  IFL["Intent-filter (action, category, data) (H2-9)"]
  %% Permisiuni și sandbox (H2-6)
  SBX["Sandbox: user Linux propriu (sandbox) (H2-6)"]
  PRM["Permisiune: declarată și acordată (permission) (H2-6)"]
  %% Interfețe, liste și async (H2-11, H2-12, H2-13)
  UX["Interfață: View și ViewGroup (H2-11)"]
  LAY["ConstraintLayout / XML vs Java (H2-11)"]
  WID["Controale și listener-i (H2-11)"]
  VBND["View Binding (H2-11)"]
  ADP["Adapter: date → View (H2-12)"]
  RV["RecyclerView + LayoutManager (H2-12)"]
  VH["ViewHolder (H2-12)"]
  A32["AdapterView: ListView, GridView, Spinner (H2-12)"]
  MT["Main thread / ANR (H2-13)"]
  EXE["ExecutorService + thread pool (H2-13)"]
  HLR["Handler / MessageQueue / Looper (H2-13)"]
  WM["WorkManager (H2-13)"]

  %% Straturi, de jos în sus
  HW --> DRV
  DRV --> KRN
  KRN --> SVC
  SVC --> UI
  UI --> APP
  %% Versiune și componente
  API -->|"minSdk, targetSdk, compileSdk"| BG
  COMP -->|"declarate în manifest"| MAN
  COMP -->|"startActivity() cu Intent explicit"| EXP
  COMP -->|"startActivity() cu acțiune"| IMP
  %% Build, APK, instalare, runtime
  UNE -->|"Run: build, install, lansare"| BG
  BG -->|"Gradle build: compilare și împachetare"| APK
  MAN -->|"manifest compilat"| APK
  APK -->|"classes.dex"| RT
  APK -->|"verificare semnătură v2/v1"| INS
  INS -->|"pornește MainActivity: onCreate()"| CRE
  %% Ciclul de viață, callback-uri în ordine
  CRE -->|"onStart()"| STA
  STA -->|"onResume()"| RES
  RES -->|"onPause()"| PAU
  PAU -->|"onResume()"| RES
  PAU -->|"onStop()"| STO
  STO -->|"onRestart(), apoi onStart()"| STA
  STO -->|"onDestroy()"| DES
  %% Intenturi
  EXP -->|"țintă fixă: onCreate()"| CRE
  IMP -->|"caută potrivire în"| IFL
  MAN -->|"declară intent-filter"| IFL
  %% Permisiuni și sandbox
  MAN -->|"uses-permission"| PRM
  APP -->|"izolată prin"| SBX
  SBX -->|"resursele protejate cer"| PRM
  PRM -->|"acces la resurse (ex. CALL_PHONE)"| SVC
  %% Legături pentru modulele 11-13
  APP -->|"conține interfața"| UX
  UX -->|"construită în"| LAY
  LAY -->|"găzduiește"| WID
  WID -->|"referențiate prin"| VBND
  WID -->|"evenimente pe main thread"| MT
  RES -->|"callback-uri"| MT
  ADP -->|"încarcă datele în"| A32
  ADP -->|"folosit și în"| RV
  RV -->|"recyclează"| VH
  RV -->|"setează"| EXE
  EXE -->|"revenire pe main prin"| HLR
  HLR -->|"postează pe"| MT
  EXE -->|"pentru muncă garantată"| WM
```

## Harta materiei

1. [Hardware și conectivitate](#1-hardware-și-conectivitate) · săpt. 28 sept-4 oct
2. [Sisteme de operare și istoric](#2-sisteme-de-operare-și-istoric) · săpt. 28 sept-4 oct
3. [Stiva Android și API level](#3-stiva-android-și-api-level) · săpt. 28 sept-4 oct
4. [Runtime și compilare](#4-runtime-și-compilare) · săpt. 28 sept-4 oct
5. [Structura proiectului, build și manifest](#5-structura-proiectului-build-și-manifest) · săpt. 28 sept-4 oct, 5-11 oct
6. [Permisiuni, features și sandbox](#6-permisiuni-features-și-sandbox) · săpt. 5–11 oct
7. [Componente și clasele de bază](#7-componente-și-clasele-de-bază) · săpt. 5–11 oct
8. [Ciclul de viață al Activity](#8-ciclul-de-viață-al-activity) · săpt. 5–11 oct
9. [Intenturi și comunicare](#9-intenturi-și-comunicare) · săpt. 5-11 oct
10. [Unelte de dezvoltare](#10-unelte-de-dezvoltare) · săpt. 28 sept-4 oct
11. [Interfețe, layouturi și controale](#11-interfețe-layouturi-și-controale) · săpt. 26 oct-1 nov
12. [Adaptoare și liste](#12-adaptoare-și-liste) · săpt. 2-8 nov
13. [Operații asincrone](#13-operații-asincrone) · săpt. 9-15 nov

## 1. Hardware și conectivitate

### Explicație pentru un începător

Un telefon inteligent (smartphone) are câteva blocuri hardware: procesor, memorie, ecran și partea care comunică prin rețea (01 p.16, p.18). Procesorul principal (CPU, central processing unit), placa grafică (GPU, graphics processing unit) și procesorul de comunicație (communication processor) sunt pe același cip, numit sistem pe cip (System on a Chip, SoC) (01 p.18, imagine). Memoria RAM (random access memory) este memoria de lucru, iar memoria flash este nevolatilă (non-volatile), adică păstrează datele fără alimentare (01 p.19; definițiile RAM și nevolatil sunt din afara materialelor). Ecranul se descrie prin dimensiune, rezoluție și densitate de pixeli, iar rețelele fără fir se împart după arie și după generație, de la 1G la 5G (01 p.21, p.24-26).

### Idei-cheie
- Caracteristicile dispozitivului mobil sunt grupate în portabilitate, usability, performanță, comunicare și securitate (N1, 01 p.14). Fiecare grup impune o constrângere de proiectare, de exemplu portabilitatea cere autonomie și form factor mic [inferat].
- Pe SoC sunt procesorul de comunicație, CPU și GPU. RAM, flash, alimentarea, ecranul, I/O, audio și cartela SIM sunt în afara chenarului (N3, 01 p.18, imagine, verificat pe imagine). Application processor-ul e de tip RISC, ARM sau Intel, 32/64 biți, cu frecvență de lucru ~2,7 GHz și consum redus (N2, 01 p.17).
- Memorie și ecran: RAM până la 6 GB; flash intern nevolatil, cu NOR (citire rapidă, pentru execuția codului) și NAND (cost mic, pentru stocarea datelor); card SD extern (N4, 01 p.19). Ecranul are 6 inch, 1080 x 2340 px, ~432 ppi, raport 19,5:9 și 16M culori (N5, 01 p.21).
- Rețele fără fir după arie: WPAN (rețea personală, din afara materialelor) cu IR, Bluetooth, NFC; WLAN (Wi-Fi [inferat]) cu 802.11 (01 p.24); WWAN (rețele celulare [din afara materialelor]) cu GSM, UMTS, LTE, 5G (N9, 01 p.24-25). Generațiile 1G–5G: debitul maxim crește și latența tipică scade de la o generație la alta (N10, 01 p.26, imagine).
- Memoria flash există în trei tipuri după numărul de biți per celulă: SLC (1), MLC (2) și TLC (3). Cu cât sunt mai mulți biți, cu atât densitatea crește și costul scade, dar scad ciclurile P/E (100,000; 3,000; 1,000) și cresc timpii de citire (25 µs; 50 µs; ~75 µs) (N40, 01 p.20, imagine).

### Cazuri (când se aplică ce)
- Memorie (N4, 01 p.19): codul care rulează se citește din NOR, pentru citire rapidă; datele stocate ieftin sunt pe NAND. NOR nu e pentru date.
- Tehnologii de ecran (N6, 01 p.21): LCD TFT, LCD IPS, OLED și AMOLED sunt doar listate, fără comparație în slide. LCD folosește iluminare de fundal, OLED nu (din afara materialelor).
- Touchscreen (N7, 01 p.21, imagine 01 p.22): la rezistiv, apăsarea aduce în contact folia de poliester și sticla, separate prin distanțieri (air gap and spacers). La capacitiv, trasee de senzori (sensor traces) stau sub lentilă (lens and casing), deasupra LCD-ului. Principiul electric al atingerii capacitive e din afara materialelor.
- Metode de input (N8, 01 p.23): tastatură virtuală, tastatură numerică, D-pad (mini-joystick), QWERTY, gesturi, stylus, swiping și comenzi vocale. Amprenta (fingerprint) și recunoașterea facială (face recognition) apar în aceeași listă, dar servesc autentificării (authentication).
- Rețea după arie (N9, 01 p.24-25): NFC și Bluetooth pentru arie mică (WPAN); Wi-Fi 802.11 a/b/g/n/ac pentru WLAN (p.24: „Extended” lângă Wi-Fi 802.11; numele standard WLAN înseamnă rețea locală, din afara materialelor: CONFLICT); rețeaua celulară (WWAN) (arie nedată clar pe slide).
- Generație (N10, 01 p.26, imagine): alegerea 5G nu înseamnă doar viteză. Tabelul dă și latență < 1 ms, IoT masiv, network slicing și AR/VR.
- Tipul de flash (N40, 01 p.20, imagine): săgeata „Higher performance and endurance” duce spre SLC (100,000 cicluri P/E, citire 25 µs), iar „Higher density / Lower cost” duce spre TLC (3 biți, 1,000 cicluri, citire ~75 µs) [inferat din săgeți].

| Generație | Debit maxim | Latență tipică | Ce aduce (01 p.26, imagine) |
|---|---|---|---|
| 1G | ~2,4 kbps (doar voce) | > 500 ms | voce analogică, fără date |
| 2G | până la 64 kbps | ~300–500 ms | voce digitală, SMS, date de bază |
| 2.5G | GPRS 114 kbps; EDGE 384 kbps | ~200–400 ms | date în pachete mereu active, MMS |
| 3G | 384 kbps – 2 Mbps | ~100–200 ms | Mobile Internet, apeluri video |
| 3.5G / 3.75G | până la 42 Mbps | ~50–100 ms | aplicații rapide, streaming |
| 4G | 100 Mbps – 1 Gbps | ~30–50 ms | all-IP, VoLTE, video HD, IoT |
| 5G | până la 10 Gbps | < 1 ms | latență ultra-mică, IoT masiv, network slicing, AR/VR |

### Formule sau cod
```text
ppi = √(L² + H²) / D
```
Formula nu apare în material, care dă doar valorile (01 p.21). Este definiția densității [inferat].
- L = lățimea ecranului în pixeli (1080); H = înălțimea în pixeli (2340).
- √(L² + H²) = numărul de pixeli de-a lungul diagonalei (≈ 2577 px).
- D = diagonala fizică, în inch.

Rezoluția totală este L × H = 1080 × 2340 = 2 527 200 pixeli [inferat, calcul].

### Exemplu lucrat (pas cu pas, din material)
1. Datele din material: 1080 x 2340 px, diagonală 6 inch, ~432 ppi (01 p.21; N5).
2. Pixeli pe diagonală: √(1080² + 2340²) = √(1 166 400 + 5 475 600) = √6 642 000 ≈ 2577 px [inferat, calcul].
3. Ppi cu diagonala de 6 inch: 2577 / 6 ≈ 429,5 ppi [inferat, calcul].
4. Diagonala care dă exact 432 ppi: 2577 / 432 ≈ 5,97 inch [inferat, calcul].
5. Diferența de ~2,5 ppi față de 432 apare dacă „6 inch” e o rotunjire a diagonalei de ~5,97 inch [inferat]. Slide-ul nu explică diferența.

Rezultat: ecranul are ~432 ppi, conform slide-ului (01 p.21). Calculul confirmă ordinul de mărime și arată că diagonala reală e ~5,97 inch [inferat].

### Capcane
- Concepție greșită: NOR e memoria pentru date → Corect: NOR e citit rapid și folosit pentru execuția codului; pentru stocarea ieftină a datelor, slide-ul indică NAND (N4, 01 p.19).
- Concepție greșită: rezoluția și densitatea (ppi) sunt același lucru → Corect: rezoluția e numărul total de pixeli (1080 x 2340), iar ppi e pixeli pe inch și depinde și de diagonală. Cu același număr total de pixeli, un ecran mai mic are ppi mai mare [inferat] (N5, 01 p.21).
- Concepție greșită: 5G înseamnă doar viteză mai mare → Corect: 5G are debit până la 10 Gbps, dar și latență < 1 ms, IoT masiv, network slicing și AR/VR (N10, 01 p.26, imagine).
- Concepție greșită: 1G avea date, doar mai lente → Corect: 1G e voce analogică, fără date, cu latență > 500 ms (N10, 01 p.26, imagine).
- Concepție greșită: Wi-Fi face parte din rețeaua celulară → Corect: Wi-Fi 802.11 e în WLAN, iar WWAN e rețeaua celulară (GSM, LTE, 5G) (N9, 01 p.24-25).
- Concepție greșită: amprenta e o metodă de input ca tastatura → Corect: slide-ul o listează în „Techniques”, dar pentru autentificare (N8, 01 p.23).

### Ce trebuie să știi
- Pe SoC sunt CPU, GPU și procesorul de comunicație; RAM și flash sunt în afara lui (N3, 01 p.18, imagine).
- NOR pentru rularea codului, NAND pentru stocarea datelor; RAM până la 6 GB (N4, 01 p.19).
- Ppi măsoară densitatea, iar rezoluția e numărul de pixeli. Ecranul din curs: 1080 x 2340, ~432 ppi (N5, 01 p.21).
- WPAN (NFC, Bluetooth), WLAN (Wi-Fi 802.11) și WWAN (celular) se deosebesc după arie (N9, 01 p.24-25).
- De la 1G la 5G, debitul maxim crește și latența scade. 5G se definește și prin latență, IoT, AR/VR (N10, 01 p.26, imagine).

### Verifică-te
- Ce componente ale telefonului sunt în chenarul SoC din diagramă, și care rămân în afara lui?
- Dacă un ecran are același număr total de pixeli, dar o diagonală mai mare, cum se schimbă ppi-ul și de ce?
- Ce tip de touchscreen detectează atingerea prin apăsarea a două straturi, și cum diferă de senzorii de sub sticlă?

## 2. Sisteme de operare și istoric

### Explicație pentru un începător
Sistemul de operare (operating system, OS) este programul care administrează memoria, procesele, intrările și ieșirile, fișierele și interfața cu utilizatorul (01 p.28). Aplicațiile nu lucrează direct cu piesele telefonului: cer resursele prin OS, care e intermediarul dintre ele și hardware [inferat]. Straturile se așază de jos în sus: hardware, drivere (drivers), kernel, servicii de bază (basic services) cu telefonia (Telephony), interfața cu utilizatorul (User interface), apoi aplicațiile (01 p.28–29). CONFLICT (drivere, nerezolvat): vezi Idei-cheie. Android a fost cumpărat de Google în 2005 și rulează pe un kernel Linux (01 p.31). Versiunile sunt identificate prin API level (numărul versiunii de platformă, vezi H2-3), iar cota unei versiuni se citește cumulativ (cumulative distribution): procentul de dispozitive cu acea versiune sau una mai nouă (01 p.36, imagine; „sau mai nou” [inferat]).

### Idei-cheie
- Un OS mobil gestionează resursele hardware și software: memoria, procesele, verificarea I/O, rularea aplicațiilor, fișierele și interfața cu utilizatorul (01 p.28).
- Arhitectura e pe straturi, de jos în sus: Hardware, Drivers, Kernel, Basic functions / Services (Telephony), urmează User interface (strat separat, sub aplicații), apoi aplicațiile de sus (E-mail/Web messages, PIM, Other applications) (01 p.28–29; diagrama p.29 verificată pe imagine). CONFLICT (drivere, nerezolvat): 01 p.42–44 pun driverele în Linux Kernel.
- Android: kernel Linux 2.6.x/3.x; cumpărat de Google în 2005; Open Handset Alliance în 2007; aplicații bazate pe Java/Kotlin, cu suport nativ (01 p.31).
- OS-uri mobile din slide: Android (Google), iOS (Apple), Tizen, BlackBerry OS, BREW, Firefox OS, Bada, Linux Mobile, Palm OS/Garnet OS, webOS. Symbian (Nokia) și Windows Phone/Windows CE/Windows Mobile (Microsoft) sunt marcate obsolete (01 p.30).

### Cazuri (când se aplică ce)
- Când citești o valoare din coloana „CUMULATIVE DISTRIBUTION”, ea acoperă acea versiune și toate cele mai noi (01 p.36, imagine; sensul „și cele mai noi” [inferat]).
- Când compari cote pe ani din grafic, „2026” nu e un an întreg: e august 2026 (01 p.38, imagine; nota scrisă sub grafic).
- Când o funcție apare într-o versiune nouă, ea lipsește de pe versiunile mai vechi. Exemplu din panoul „V” (Android 15): „Expanded IntentFilter capabilities”, categoria Privacy; legătura cu rutarea intenturilor (intent) e [inferat], vezi H2-9 (01 p.36, imagine). Panoul e tăiat în captură, deci lista e incompletă.

### Formule sau cod
- (nu apare în materiale)

### Exemplu lucrat (pas cu pas, din material)
1. În captura de distribuție (01 p.36, imagine; „Last updated: April 1, 2025”), găsești rândul cu API level 30 (Android 11, cod R).
2. Citești coloana „CUMULATIVE DISTRIBUTION” pe același rând: 77,4%.
3. Rândul de deasupra (API level 29, Android 10, cod Q) are 87,6%.
4. Diferența 87,6 − 77,4 = 10,2 puncte procentuale reprezintă dispozitivele cu API level 29 exact [inferat].
Rezultat: 77,4% dintre dispozitive au API level 30 sau mai nou (instantaneu din aprilie 2025); 10,2 puncte procentuale au API level 29 exact [inferat].

### Capcane
- Concepție greșită: „77,4% înseamnă că 77,4% dintre dispozitive au exact API level 30” → Corect: coloana e cumulativă, deci API level 30 sau mai nou (01 p.36, imagine).
- Concepție greșită: „2026 de pe grafic e media anului 2026” → Corect: „2026 = August 2026, not a full-year average”, cum scrie pe grafic (01 p.38, imagine).
- Conflict nerezolvat: ART e asociat cu Lollipop în timeline (01 p.37, text și imagine), iar slide-ul „Programming model” îl asociază cu „Starting with Android 4.4” (01 p.47). Materialul nu le reconciliază, deci nu alegem una (vezi N15, N20).
- Concepție greșită: „Google a creat Android în 2005” → Corect: materialul spune „Bought by Google in 2005” (01 p.31). Cine a fondat Android e din afara materialelor.

### Ce trebuie să știi
- OS-ul mobil administrează resursele și e intermediarul dintre aplicații și hardware (01 p.28; rolul de intermediar [inferat]).
- Straturile, de jos în sus: Hardware, Drivers, Kernel, Basic functions / Services (Telephony), User interface, apoi aplicațiile de sus (01 p.28–29). CONFLICT (drivere, nerezolvat): 01 p.42–44 pun driverele în Linux Kernel.
- Timeline (01 p.37): 2008 Android 1 (primul telefon: HTC Dream); 2014 Lollipop (Material Design; ART, vezi CONFLICT); 2021 Android 12 (Material You); 2026 Android 17 (ultima versiune majoră la data slide-ului).
- Cota se citește cumulativ (01 p.36). Cota OS din grafic e aproximativă, fără etichete de valori (01 p.38, [inferat]).
- Cifrele din tabelul de distribuție sunt un instantaneu din aprilie 2025, nu cifre curente (01 p.36, imagine; „Last updated: April 1, 2025”).

### Verifică-te
- Între ce două straturi se află driverele (drivers)?
- Ce procent din dispozitivele din captura din aprilie 2025 rulează API level 30 sau mai nou?
- Ce înseamnă „2026” de pe graficul StatCounter și de ce nu îl poți compara cu un an întreg?

## 3. Stiva Android și API level

### Explicație pentru un începător
Android este construit în straturi, ca un turn cu etaje: sus sunt aplicațiile, iar jos este nucleul (Linux kernel), care gestionează procesele, memoria și driverele (01 p.41). Între ele, framework-ul (Java API framework) oferă componente gata făcute, ART (Android Runtime) și bibliotecile native (Native Libraries) rulează codul, iar stratul de abstractizare hardware (Hardware Abstraction Layer, HAL) prezintă hardware-ul ca interfețe (01 p.41–42). Un API level (nivel API; API vine din Application Programming Interface, din afara materialelor) este numărul care identifică o versiune de platformă (01 p.32–33): Android 13 (Tiramisu) are API level 33 (01 p.35). Stiva este un model de straturi, nu o hartă exactă a apelurilor.

### Idei-cheie
- Stiva are cinci straturi, de sus în jos: Apps, Java API framework, ART + native libraries, Hardware abstraction, Linux kernel (01 p.41). Pe diagrama de la p.42, Native Libraries și Android Runtime stau pe același nivel, alăturate.
- HAL este stratul de interfețe (Camera, Audio, Graphics, Sensors, pe 01 p.41–42), iar driverele concrete (Camera Driver, Audio Driver, Display Driver) apar în Linux Kernel (01 p.43–44). CONFLICT (drivere, nerezolvat): 01 p.28–29 le arată ca strat separat sub kernel.
- Binder (IPC, comunicare între procese, din afara materialelor) apare ca driver în kernel (01 p.42–43) și, în p.44, ca „Binder IPC Proxies” între Application Framework și serviciile de sistem.
- API level-ul este un număr, nu numele versiunii: Android 13 (Tiramisu) = 33, Android 15 (Vanilla Ice Cream) = 35, Android 17 (Cinnamon Bun) = 37 (01 p.35).

### Cazuri (când se aplică ce)
- Native (Java sau Kotlin): acces complet la platformă și performanță maximă (01 p.40).
- Cross-platform (Flutter, React Native): un singur cod pentru două sisteme, cu un strat suplimentar de abstractizare (01 p.40).
- Un API level se citește pe rândul versiunii din tabel. Android 12 (Snow Cone) are „31/32”, adică două valori, nu una (01 p.34).

Versiune → API level, citit din imaginile p.32–35 (textul extras al tabelului este deplasat pe rânduri, deci nu se folosește):

| Versiune (nume) | API level | An | Sursă |
|---|---|---|---|
| Android 1.5 (Cupcake) | 3 | 2008 | 01 p.32 |
| Android 4.0.x (Ice Cream Sandwich) | 14, 15 | 2011 | 01 p.32 |
| Android Oreo (Oatmeal Cookie) | 26, 27 | 2017 | 01 p.34 |
| Android Pie (Pistachio Ice Cream) | 28 | 2018 | 01 p.34 |
| Android 10 (Quince Tart) | 29 | 2019 | 01 p.34 |
| Android 11 (Red Velvet) | 30 | 2020 | 01 p.34 |
| Android 12 (Snow Cone) | 31/32 | 2021 | 01 p.34 |
| Android 13 (Tiramisu) | 33 | 2022 | 01 p.35 |
| Android 14 (Upside Down Cake) | 34 | 2023 | 01 p.35 |
| Android 15 (Vanilla Ice Cream) | 35 | 2024 | 01 p.35 |
| Android 16 (Baklava) | 36 | 2025 | 01 p.35 |
| Android 17 (Cinnamon Bun) | 37 | 2026 | 01 p.35 |

### Formule sau cod
```text
Apps                          Alarm, Browser, Camera, Email, SMS/MMS, Voice Dial (01 p.42)
Java API framework            Content Providers, Managers, View System (01 p.41–42)
ART + native libraries        Native Libraries (SQLite, OpenGL/ES, WebKit) și
                              Android Runtime (ART, Dalvik VM), pe același nivel (01 p.42)
Hardware abstraction (HAL)    Audio, Bluetooth, Camera, Sensors, Graphics (01 p.42)
Linux kernel                  Drivers (Binder IPC, Camera, Display, WiFi), Power Management (01 p.42)
```
Blocul de cod e stiva de sus în jos, așa cum apare pe 01 p.41–42. Pe p.42 și p.44 nu există săgeți, deci ordinea apelurilor aplicație → framework → biblioteci native și runtime → HAL → kernel este [inferat] din ordinea straturilor.

### Exemplu lucrat (pas cu pas, din material)
Exemplul 1. Întrebare: ce API level are Android 12 (Snow Cone)?
1. Găsesc rândul „Android 12 (Snow Cone)” în tabelul API Versions, din imaginea de la p.34 (01 p.34).
2. Citesc coloana API Level: „31/32 (2021)” (01 p.34).
3. Nu aleg un singur număr: slide-ul dă două valori pentru aceeași versiune.
Rezultat: API level 31 și 32, anul 2021.

Exemplul 2. Întrebare: ce strat gestionează procesele și memoria?
1. Caut în textul p.41 rândul „Linux kernel”, cu „Processes, memory, security, drivers” (01 p.41).
2. Verific pe diagrama de la p.42 că blocul de jos, Linux Kernel, este ultimul strat al stivei (01 p.42).
Rezultat: Linux kernel.

### Capcane
- Concepție greșită: API level 33 înseamnă „Android 33” → Corect: API level 33 este Android 13 (Tiramisu) (01 p.35).
- Concepție greșită: textul extras al tabelului API asociază Android 1.5 cu „5 – 7” → Corect: textul e deplasat pe rânduri; Android 1.5 are API level 3, cum arată imaginea (01 p.32, imagine).
- Conflict nerezolvat: 01 p.37 asociază ART cu Lollipop (2014), iar 01 p.47 scrie „starting with Android 4.4”. Materialul nu le reconciliază, deci nu se alege una (vezi N15, N20).
- Concepție greșită: Binder este un strat între framework și kernel, la fel ca HAL → Corect: în p.42–43 Binder (IPC) este driver în Linux kernel; în p.44, „Binder IPC Proxies” este un strat între Application Framework și serviciile de sistem (01 p.42–44).
- Concepție greșită: aplicația apelează direct kernel-ul, pentru că straturile sunt puse unul peste altul → Corect: modelul e de straturi, nu desenează apeluri directe, iar lanțul de apeluri este [inferat] (01 p.42).
- Concepție greșită: Native Libraries sunt sub Android Runtime → Corect: sunt pe același nivel, alăturate (01 p.42).

### Ce trebuie să știi
- Cele cinci straturi, de sus în jos: Apps, Java API framework, ART + native libraries, HAL, Linux kernel (01 p.41–42).
- API level 33 = Android 13 (Tiramisu); Android 12 = 31/32; Android 17 = 37 (01 p.34–35).
- Native (Java sau Kotlin) oferă acces complet și performanță maximă; cross-platform (Flutter, React Native) oferă un singur cod și un strat în plus (01 p.40).
- HAL este stratul de interfețe; driverele concrete sunt în kernel (01 p.43–44). CONFLICT (drivere, nerezolvat): 01 p.28–29 le arată ca strat separat sub kernel.
- Lanțul de apeluri din stivă este [inferat], pentru că diagramele nu au săgeți (01 p.42, p.44).

### Verifică-te
- Ce strat este încadrat cu contur galben în diagrama de la p.43?
- Ce API level are Android 15 (Vanilla Ice Cream)?
- Ce strat apare între Application Framework și Android System Services în diagrama de la p.44?

## 4. Runtime și compilare

### Explicație pentru un începător

Codul Java nu rulează direct pe telefon. La build, fișierele .class (bytecode, adică cod compilat din Java) se convertesc în .dex, iar apoi se împachetează într-un APK (Android Package) (01 p.45, p.49). Pe dispozitiv, codul este executat de un runtime, adică de mediul care rulează aplicația. Materialul descrie două runtime-uri: Dalvik VM (Dalvik Virtual Machine), care compilează în timpul rulării (just-in-time, JIT), și ART (Android Runtime), care compilează înainte de execuție (ahead-of-time, AOT) (01 p.47, p.51). Anul în care a apărut ART are două surse care nu se potrivesc; e marcat CONFLICT mai jos.

### Idei-cheie
- Build-ul transformă codul în pași: javac (.java în .class), dx (.class în .dex), apoi aapt împachetează în APK sau AAB (01 p.49, p.55) (N21).
- Dalvik VM rulează fișiere .dex cu bytecode Dalvik, care nu e compatibil cu Java SE, și folosește JIT. dexopt produce .odex (optimized dex file) (01 p.45, p.47, p.51) (N19).
- ART este „the current execution Android environment” și compilează AOT. dex2oat produce .elf (compiled dex file), executat nativ (01 p.47, p.51) (N20).
- Lanțul complet din slide: .java → javac → .class → dx → .dex → aapt → APK / AAB → ART pe dispozitiv (01 p.49, p.55) (N21).

### Cazuri (când se aplică ce)
- Dalvik sau ART: ambele pornesc de la .dex, dar pașii de compilare diferă. Dalvik folosește JIT și produce .odex; ART folosește AOT și produce .elf (01 p.51). Slide-ul pune dexopt lângă Dalvik și dex2oat lângă ART.
- Build sau dispozitiv: dx și aapt sunt unelte din SDK Build-tools (01 p.55), iar javac apare doar în lanțul de pe p.49. ART rulează pe dispozitiv (01 p.49).
- Conținutul APK-ului: classes.dex are codul, AndroidManifest.xml are manifestul, iar resources.arsc are resursele (01 p.50) (N22). Că resources.arsc conține resursele compilate e [inferat] din nume.
- Când rulează dex2oat: slide-urile nu spun. Ideea că se face la instalare e [inferat] (N20).

### Formule sau cod
Lanțul de compilare (01 p.49, p.55):

```text
.java
  -> javac    -> .class        (bytecode Java)
  -> dx       -> .dex          (bytecode Dalvik)
  -> aapt     -> APK / AAB     (slide 49 scrie "appt tool")
  -> ART      -> rulează pe dispozitiv
```

Săgețile sunt pașii din slide-ul 49. Unealta de la pasul aapt apare pe slide cu numele greșit „appt”; în Build-tools (01 p.55) se numește aapt și compilează resursele, generează clasa R și creează APK-ul. Pe p.55 mai apare zipalign (aliniază conținutul APK-ului), care nu e în lanțul de pe p.49.

Cele două căi de compilare de după .dex (01 p.51):

```text
Dalvik VM:  .dex --dexopt (JIT)---> .odex   (optimized dex file)
ART:        .dex --dex2oat (AOT)--> .elf    (compiled dex file, executat nativ)
```

Ambele pornesc de la .dex. Diferența e momentul compilării: JIT (just-in-time) compilează în timpul rulării, AOT (ahead-of-time) compilează înainte de execuție.

Conținutul APK-ului (01 p.50), în ordinea slide-ului:

```text
apk
  /META-INF
  /lib
  /res
  /assets
  AndroidManifest.xml
  classes.dex
  resources.arsc
```

classes.dex conține codul compilat, AndroidManifest.xml manifestul, iar resources.arsc resursele compilate [inferat]. /res este folderul cu resursele proiectului, care apare în APK; slide-ul nu explică diferența dintre /res și resources.arsc.

### Exemplu lucrat (pas cu pas, din material)
1. Sursa e app/java/MainActivity.java, în structura proiectului; layout-urile sunt în app/res/layout/ (01 p.48).
2. javac compilează MainActivity.java în .class, cu bytecode Java (01 p.49). Numele MainActivity.class e [inferat]; slide-ul arată doar tipul de fișier.
3. dx convertește .class în .dex, cu bytecode Dalvik (01 p.49, p.55).
4. aapt compilează resursele din res/, generează clasa R și creează APK-ul (01 p.55). În APK, codul e în classes.dex, iar manifestul în AndroidManifest.xml (01 p.50).
5. Pe dispozitiv, ART rulează aplicația (01 p.49). Compilarea AOT cu dex2oat produce un .elf, executat nativ (01 p.51).

Rezultat: MainActivity ajunge pe telefon ca cod Dalvik în classes.dex, din APK, iar ART îl execută nativ, după compilarea AOT. Momentul exact al compilării nu e în slide-uri.

### Capcane
- Concepție greșită: „ART e JIT, ca Dalvik” → Corect: ART compilează AOT (dex2oat produce .elf); JIT e al Dalvik (dexopt produce .odex) (01 p.47, p.51).
- Concepție greșită: „.class se rulează direct pe Android” → Corect: .class și .jar se convertesc în .dex la build, iar bytecode-ul Dalvik nu e compatibil cu Java SE (01 p.45, p.47, p.49).
- Concepție greșită: „APK-ul conține fișiere .class” → Corect: APK-ul conține classes.dex (01 p.50).
- Concepție greșită: „appt este un alt tool” → Corect: slide-ul 49 scrie „appt tool”, dar unealta din Build-tools se numește aapt (01 p.49, p.55). E o greșeală de tipar în slide.
- Concepție greșită: „dx, dexopt și dex2oat sunt același pas” → Corect: dx convertește .class în .dex la build; dexopt (Dalvik, JIT) produce .odex; dex2oat (ART, AOT) produce .elf (01 p.49, p.51, p.55).
- CONFLICT: anul apariției ART. Timeline-ul slide-ului 37 pune ART lângă reperul Lollipop, 2014 (01 p.37). Slide-ul 47 scrie „Starting with Android 4.4”, fără an (01 p.47). Nu se alege una. Notița N20 are o ipoteză din afara materialelor; nu e folosită aici.

### Ce trebuie să știi
- Lanțul de build: .java → javac → .class → dx → .dex → aapt → APK / AAB → ART (01 p.49, p.55).
- Dalvik VM folosește JIT și produce .odex; ART folosește AOT și produce .elf (01 p.47, p.51).
- classes.dex are codul, AndroidManifest.xml manifestul, resources.arsc resursele (01 p.50).
- Slide-ul 37 dă reperul 2014 pentru ART (prin Lollipop), iar slide-ul 47 dă versiunea Android 4.4, fără an: CONFLICT, nerezolvat din material.
- Unealta corectă e aapt; „appt” de pe p.49 e greșeală de tipar (01 p.55).

### Verifică-te
- Ce tip de compilare face dexopt, și ce fișier produce?
- Ce convertește dx, și din ce format în ce format?
- Care dintre dexopt și dex2oat rulează în regim AOT?

## 5. Structura proiectului, build și manifest

### Explicație pentru un începător
Un proiect Android este un set de foldere și fișiere. Manifestul (manifest) este fișierul AndroidManifest.xml și spune sistemului cum se numește aplicația și ce ecrane, numite activități (Activity), are. Fișierul build.gradle configurează sistemul de build (Gradle) și declară versiunile Android cu care lucrezi. Când apeși Run, aplicația este compilată, împachetată într-un APK (Android Package) și instalată pe dispozitiv. APK-ul conține codul, resursele, manifestul compilat și o semnătură pe care sistemul o verifică înainte de instalare.

### Idei-cheie
- Structura din curs: app/manifests/AndroidManifest.xml (identitatea și componentele), app/java/ (codul sursă, MainActivity.java), app/res/ (layout/, values/, drawable/: layouturi, șiruri, imagini) și app/build.gradle (01 p.48; aceeași diagramă apare pe 02 p.8).
- Configurația aplicației include informații de pachet, atribute, filtre și componente, iar versiunile SDK sunt expuse în build.gradle (02 p.5). Blocul android din build.gradle declară namespace, applicationId, minSdk, targetSdk, compileSdk, versionCode și versionName (02 p.9).
- Manifestul declară componentele. Activitatea cu intent-filter care conține MAIN și LAUNCHER apare în lansatorul de aplicații (02 p.10). Activitatea de lansare e declarată în AndroidManifest.xml (răspunsul la Q2 din 01 p.68, dedus din 02 p.10; slide-ul pune doar întrebarea).
- Run înseamnă Gradle build (compile & package), apoi adb install al APK-ului, apoi pornirea MainActivity (02 p.11). APK-ul e o arhivă cu cod Dalvik optimizat, resurse, manifest compilat și semnătură (02 p.6). APK-ul conține classes.dex (01 p.50); Dalvik rula .dex (01 p.45), iar ART îl compilează în .elf, AOT, cu dex2oat (01 p.51).

### Cazuri (când se aplică ce)
- Codul Java se scrie în app/java/ (01 p.48). Layouturile, șirurile și imaginile merg în app/res/ (01 p.48). Identitatea și componentele merg în manifest (01 p.48). Versiunile SDK și applicationId merg în build.gradle (02 p.5, p.9).
- Activitatea care trebuie să apară în lansator are intent-filter cu MAIN și LAUNCHER (02 p.10). Activitatea pornită din cod, de exemplu DetailActivity, e declarată în manifest fără intent-filter (02 p.26).
- Pentru mesaje de diagnoză scrii cu clasa Log (Log.v, Log.d, Log.i, Log.w, Log.e), iar mesajele apar în Logcat (01 p.65–66). Clasa Log e răspunsul la Q3 din 01 p.68, dedus din 01 p.65.
- Dacă minSdk crește, aplicația nu se mai instalează pe versiunile sub noua valoare (din afara materialelor; 02 p.9 definește minSdk ca „oldest version supported”).

### Formule sau cod

```groovy
android {
    namespace "com.example.hello"
    compileSdk 35
    defaultConfig {
        applicationId "com.example.hello"
        minSdk 24
        targetSdk 35
        versionCode 1
        versionName "1.0"
    }
}
```

Codul e cel din 02 p.9, cu indentarea adăugată. Valorile:
- namespace și applicationId, ambele „com.example.hello”: pachetul codului generat și identificatorul aplicației (din afara materialelor; slide-ul nu le explică).
- minSdk 24: cea mai veche versiune de Android suportată (02 p.9). Verificarea la instalare e din afara materialelor: 02 p.9 spune doar „oldest version supported”, iar 01 p.68 Q1 întreabă ce controlează minSdk, fără răspuns pe slide.
- targetSdk 35: versiunea pe care ai testat aplicația (02 p.9). Faptul că nu blochează instalarea e din afara materialelor.
- compileSdk 35: API-urile împotriva cărora compilezi (02 p.9).
- versionCode 1 și versionName "1.0": versiunea internă (număr) și versiunea afișată (text); din afara materialelor, slide-ul nu le explică.

În Kotlin DSL (build.gradle.kts) sintaxa e minSdk = 24 (din afara materialelor).

```xml
<application
    android:label="@string/app_name"
    android:theme="@style/Theme.Hello">
    <activity
        android:name=".MainActivity"
        android:exported="true">
        <intent-filter>
            <action android:name="android.intent.action.MAIN" />
            <category android:name="android.intent.category.LAUNCHER" />
        </intent-filter>
    </activity>
</application>
```

Codul e cel din 02 p.10, fără șabloanele <service>, <provider> și <receiver>. Pagina nu arată elementul rădăcină <manifest> (din afara materialelor: în fișierul real, <application> e în interiorul lui).
- android:label și android:theme: numele și tema aplicației (02 p.5 le enumeră printre atributele aplicației).
- android:name=".MainActivity": clasa activității. Punctul inițial e din afara materialelor și înseamnă că numele e relativ la pachetul aplicației.
- android:exported="true": activitatea poate fi pornită din afara aplicației (din afara materialelor; slide-ul arată doar atributul).
- intent-filter cu MAIN și LAUNCHER: punctul de intrare și afișarea în lansator (02 p.10).

Fluxul de verificare a semnăturii (02 p.7, imagine):

```text
Open APK
  APK are semnătură v2 în APK Signing Block?
    DA -> verificare v2 -> verificat: Install APK | neverificat: Reject APK
    NU -> verificare v1 -> verificat: Install APK | neverificat: Reject APK
```

Fluxul e [exact] pe imagine. APK Signing Block (blocul de semnătură) stă între intrările ZIP și Central Directory. Motivul pentru care v1 e rezervă la APK-urile fără v2 e [inferat].

### Exemplu lucrat (pas cu pas, din material)
1. Scrii MainActivity și o declari în manifest cu intent-filter MAIN și LAUNCHER (02 p.10).
2. Apeși Run. Gradle build compilează și împachetează aplicația (02 p.11).
3. APK-ul trece verificarea de semnătură (02 p.7), apoi adb install îl pune pe dispozitiv (02 p.11).
4. Sistemul pornește MainActivity (02 p.11).
Rezultat: aplicația se instalează și se deschide MainActivity; activitatea apare în lansator datorită intent-filter-ului (02 p.10).

### Capcane
- Concepție greșită: minSdk și targetSdk sunt același lucru. → Corect: minSdk este cea mai veche versiune suportată, iar targetSdk este versiunea pe care ai testat (02 p.9). În exemplul din curs, minSdk 24 și targetSdk 35.
- Concepție greșită: în AndroidManifest.xml scrii constante Java, de exemplu Intent.ACTION_MAIN. → Corect: manifestul e XML, deci numele se scriu ca șiruri literale, de exemplu "android.intent.action.MAIN" (02 p.10).
- Concepție greșită: Run înseamnă doar compilarea. → Corect: Run = build + install + launch (02 p.11).
- Concepție greșită: android:exported e opțional, iar exemplele din curs sunt uniforme. → Corect: MainActivity îl declară explicit cu "true" (02 p.10). Șablonul <activity> de pe p.10 nu are atributul, iar DetailActivity de pe p.26 nu îl are (02 p.26). Din afara materialelor, neverificat: de la targetSdk 31, activitățile cu intent-filter trebuie să declare exported.
- Concepție greșită: dacă APK-ul are semnătură v2 și nu trece v2, mai e verificat cu v1. → Corect: pe diagramă, un astfel de APK e respins direct (Reject APK); v1 se aplică doar când nu există semnătură v2 (02 p.7, imagine).
- Concepție greșită: structura din curs e structura reală din Android Studio. → Corect: e o schemă simplificată (01 p.48). În proiectul standard din Android Studio, codul și resursele sunt sub app/src/main/ (din afara materialelor).

### Ce trebuie să știi
- Structura din curs: app/manifests/AndroidManifest.xml, app/java/, app/res/ (layout/, values/, drawable/) și app/build.gradle (01 p.48).
- minSdk este cea mai veche versiune suportată, targetSdk versiunea testată, compileSdk API-urile de compilare (02 p.9).
- Activitatea de lansare are intent-filter cu MAIN și LAUNCHER; în MainActivity apare android:exported="true" (02 p.10).
- Run = build, apoi adb install, apoi pornirea MainActivity (02 p.11).
- APK-ul e o arhivă cu cod Dalvik, resurse, manifest compilat și semnătură, verificată înainte de instalare (02 p.6–7).

### Verifică-te
- Ce valoare SDK din build.gradle fixează cea mai veche versiune pe care rulează aplicația, și ce valoare arată versiunea pentru care ai testat?
- Ce două elemente din intent-filter fac o activitate vizibilă în lansator?
- Ce etapă din Run produce APK-ul, și ce etapă îl pune pe dispozitiv?

## 6. Permisiuni, features și sandbox

### Explicație pentru un începător
Izolarea aplicațiilor (sandbox) înseamnă că fiecare aplicație are un user Linux (Linux user) propriu, un proces (process) propriu și o memorie separată, deci nu poate citi memoria altei aplicații. Ca să folosească ceva protejat, de exemplu contactele, SMS-urile sau locația, aplicația trebuie să ceară un drept, numit permisiune (permission), scris în fișierul manifest (AndroidManifest.xml). Declararea nu e suficientă: sistemul acordă sau nu accesul, iar la unele permisiuni utilizatorul trebuie să accepte la execuție (runtime permission). Funcționalitățile hardware sau software opționale se declară separat, cu uses-feature.

### Idei-cheie
- Fiecare aplicație are un user Linux propriu cu ID unic, un proces propriu și memorie izolată (02 p.12).
- Accesul la resurse protejate cere permisiunea declarată în manifest și acordată; slide-ul scrie „Declared & granted" (02 p.12). Declararea e pasul 2b, acordarea e pasul 4 din fluxul de la p.17.
- Tabelul „Permission examples" grupează permisiunile pe resurse: rețea (INTERNET), contacte, calendar, SMS, telefonie (CALL_PHONE), stocare externă, GPS (ACCESS_FINE_LOCATION, ACCESS_COARSE_LOCATION). Sunt exemple, nu lista completă (02 p.14). Forma din tabel pentru stocare (READ_EXTERNAL_STORAGE, WRITE_EXTERNAL_STORAGE) e cea veche; în Android recent accesul la stocare e reglementat altfel (din afara materialelor).
- uses-permission declară acces la o resursă, iar uses-feature declară o capacitate hardware sau software (02 p.13, p.15–16).

### Cazuri (când se aplică ce)
Fluxul de la p.17 (02 p.17, imagine lizibilă), în patru pași:
- Pasul 1: poți oferi funcționalitatea fără să declari permisiuni?
  - Da: pasul 2a, îndeplinești cazul de utilizare fără permisiuni. Nu mai e nevoie de nicio acțiune.
  - Nu: pasul 2b, declari permisiunile în fișierul manifest.
- Pasul 3, după 2b: permisiunea e runtime?
  - Da: pasul 4, ceri utilizatorului să acorde permisiunea la execuție. Apoi nu mai e nevoie de nicio acțiune.
  - Nu: nu mai e nevoie de nicio acțiune. Slide-ul nu spune cum se acordă aceste permisiuni; din afara materialelor: permisiunile normale se acordă la instalare.
- Hardware opțional (funcționalitatea merge și fără el): uses-feature cu android:required="false" (02 p.15). Slide-ul nu explică sensul; din afara materialelor: aplicația trebuie să verifice singură dacă feature-ul există.
- Hardware obligatoriu: uses-feature fără required="false". Din afara materialelor: valoarea implicită e true, deci instalarea e blocată pe dispozitivele fără acel hardware.

### Formule sau cod
Permisiune în manifest (02 p.13):
```xml
<manifest ...>
   <uses-permission android:name="android.permission.CAMERA"/>
   <application ...>
      ...
   </application>

</manifest>
```
uses-permission se scrie în <manifest>, înaintea <application>. Atributul android:name primește șirul complet al permisiunii.

Feature opțional (02 p.15, cu eroarea de tipar corectată):
```xml
<manifest ...>
   <application>
      ...
   </application>
   <uses-feature android:name="android.hardware.camera"
              android:required="false" />
</manifest>
```
uses-feature e în <manifest>, după </application>. Cu android:required="false", camera e opțională. Slide-ul termină cu <manifest> în loc de </manifest>.

Nume de feature-uri din slide (02 p.16): android.hardware.camera, android.hardware.camera.autofocus, android.hardware.camera.flash, android.hardware.nfc, android.hardware.sensor.gyroscope, android.hardware.Bluetooth, android.software.live_wallpaper, android.software.home_screen. Numele mai lungi par subcapacități ale celor mai scurte, de exemplu camera.flash față de camera [inferat].

### Exemplu lucrat (pas cu pas, din material)
Caz: o aplicație vrea să fotografieze, iar fotografierea nu merge fără cameră.
1. Pasul 1 din fluxul de la p.17 răspunde „Nu": funcționalitatea nu merge fără permisiune, deci pasul 2b (02 p.17).
2. Pasul 2b: în manifest, înaintea <application>, se adaugă <uses-permission android:name="android.permission.CAMERA"/> (02 p.13).
3. Pasul 3: slide-ul nu spune care permisiuni sunt runtime. Din afara materialelor: CAMERA e runtime, deci răspunsul este „Da" și se trece la pasul 4.
4. Pasul 4: aplicația cere utilizatorului să acorde permisiunea la execuție (02 p.17).
5. Dacă permisiunea nu e acordată, accesul la cameră lipsește, chiar dacă e declarată [inferat din „Declared & granted", 02 p.12].
Rezultat: fotografierea funcționează doar când CAMERA e declarată în manifest și acordată. Declararea singură nu ajunge.

### Capcane
- Concepție greșită: permisiunea declarată în manifest înseamnă că aplicația o are → Corect: declararea e o cerere; permisiunea trebuie și acordată (02 p.12 „Declared & granted"; 02 p.17, pasul 4).
- Concepție greșită: required="false" și required="true" dau același rezultat la instalare → Corect: false declară feature-ul opțional (02 p.15; sensul e din afara materialelor). Efectul lui true, adică blocarea instalării fără hardware, e tot din afara materialelor.
- Concepție greșită: uses-permission și uses-feature sunt același lucru → Corect: uses-permission cere acces la o resursă, uses-feature declară hardware sau software (02 p.13, p.15–16).
- Concepție greșită: `<manifest>` la finalul exemplului de pe slide ar fi forma corectă → Corect: închiderea e `</manifest>`; slide-ul are o eroare de tipar (02 p.15).
- Concepție greșită: android.hardware.Bluetooth, cu majusculă, e numele feature-ului → Corect: forma uzuală are minuscule, android.hardware.bluetooth. Slide-ul are eroare de tipar, iar forma corectă e din afara materialelor (02 p.16).
- Concepție greșită: INTERNET și ACCESS_FINE_LOCATION sunt același tip de permisiune și se cer la fel → Corect: INTERNET e o permisiune normală, acordată la instalare, iar ACCESS_FINE_LOCATION e runtime. Diferența e din afara materialelor; tabelul de la p.14 le pune doar în listă.

### Ce trebuie să știi
- Izolarea: user Linux propriu, proces propriu, memorie izolată. Accesul la resurse protejate trece prin permisiuni declarate și acordate (02 p.12).
- Ordinea în manifest: uses-permission înaintea <application> (02 p.13); uses-feature după </application> (02 p.15).
- Fluxul de la p.17: declari (2b), verifici dacă e runtime (3), ceri acordul la execuție (4) dacă e.
- required="false" apare pe slide (02 p.15); sensul „opțional" e din afara materialelor.
- Tabelul de la p.14 conține exemple de permisiuni, nu lista completă (02 p.14).

### Verifică-te
- Ce pas din fluxul de la p.17 decide dacă aplicația trebuie să ceară acordul la execuție, și ce răspuns duce acolo?
- De ce o permisiune declarată în manifest nu dă automat acces la resursa protejată?
- Ce nume de feature trebuie folosit pentru giroscop, și cum îl declari ca opțional?

## 7. Componente și clasele de bază

### Explicație pentru un începător

O aplicație Android este formată din mai multe piese cu roluri diferite: o activitate (Activity) este un ecran cu interfață, un serviciu (Service) lucrează fără ecran, un receptor de difuzare (BroadcastReceiver) reacționează la evenimente de sistem, iar un furnizor de conținut (ContentProvider) partajează date între aplicații (02 p.21–22). Application este clasa de bază pentru starea globală a aplicației, iar Context este clasa abstractă prin care o componentă ajunge la resurse, la lansarea de activități, la serviciile de sistem și la fișiere (02 p.18–19). Serviciul nu are interfață, deci ce trebuie să ruleze fără ecran nu e o activitate, ci un serviciu (02 p.21).

### Idei-cheie

- Cele patru componente de bază, fiecare cu clasa ei de bază: Activity (ecran cu interfață, android.app.Activity), Service (lucru fără interfață, android.app.Service), BroadcastReceiver (reacționează la evenimente de sistem, android.content.BroadcastReceiver; slide-ul o numește „message receiver"), ContentProvider (partajează date între aplicații, android.content.ContentProvider) (02 p.21–22).
- Application: clasa de bază pentru starea globală, prima clasă instanțiată din pachet, cu un context valabil pe toată durata aplicației, accesibil prin getApplicationContext() (02 p.18).
- Context: clasă abstractă din android.content; dă acces la mediul aplicației, la resursele ei, la lansarea de activități, la serviciile de sistem și la fișierele și bazele de date interne (02 p.19).
- Activity: o aplicație are una sau mai multe activități; fiecare are un fișier XML de layout, iar controalele pot fi definite în cod sau în fișiere XML (02 p.20). Exemplul din material, aplicația Notes, are trei ecrane: NoteListActivity (lista de notițe), DetailActivity (o notiță) și EditActivity (creare sau editare, cu câmpurile Title și Text și butonul SAVE) (02 p.23).

### Cazuri (când se aplică ce)

- Ecran cu butoane, liste sau câmpuri de editare: Activity (02 p.21).
- Lucru care nu are nimic de afișat: Service (02 p.21).
- Reacție la un eveniment de sistem: BroadcastReceiver (02 p.21–22).
- Date pe care vrei să le partajezi cu alte aplicații: ContentProvider (02 p.21–22).
- Stare comună pentru toată aplicația: Application (02 p.18). De ce tocmai aici: fiind prima clasă instanțiată, e locul pentru starea comună [inferat].
- Acces la resurse, la fișiere, la baze de date interne sau la lansarea de activități: Context (02 p.19).
- Aplicație cu mai multe ecrane (lista, detaliul, editarea): mai multe Activity, legate prin intenturi (02 p.23). Parametrii se pasează prin Intents, iar pentru un rezultat activitatea trebuie pornită ca sub-activitate (02 p.24). Intenturile sunt tratate în H2-9.

### Formule sau cod

Anatomia unei activități (clasa DetailActivity, onCreate, setContentView) e în H2-8, unde e tratată împreună cu ciclul de viață (02 p.26). AppCompatActivity vine din biblioteca AndroidX (din afara materialelor; slide-ul nu o explică).

```xml
<!-- AndroidManifest.xml -->
<activity android:name=".DetailActivity" />
```

Slide-ul marchează această linie ca „Declared in the manifest" (02 p.26), deci declarația din manifest e cea care face activitatea cunoscută sistemului [inferat]. Slide-ul nu adaugă atribute aici; intent-filter și atributul exported sunt tratate în H2-5 și H2-9.

### Exemplu lucrat (pas cu pas, din material)

Scop: ecranul DetailActivity din aplicația Notes (02 p.23, p.26).
1. Creezi clasa public class DetailActivity extends AppCompatActivity (02 p.26).
2. Suprascrii onCreate; prima instrucțiune din corp este super.onCreate(savedInstanceState), care apelează logica din clasa de bază [inferat] (02 p.26).
3. Apelezi setContentView(R.layout.activity_detail), care leagă ecranul de layout-ul XML activity_detail (02 p.26).
4. Declari activitatea în AndroidManifest.xml cu <activity android:name=".DetailActivity" /> (02 p.26).
Rezultat: o activitate (Activity) cu layout XML, declarată în manifest; în Notes, ea afișează o singură notiță (02 p.23).

### Capcane

- Concepție greșită: Service are și el interfață, ca Activity. → Corect: Service este „work without UI" (lucru fără interfață); ecranul e Activity (02 p.21).
- Concepție greșită: Application este un ecran, ca Activity. → Corect: Application este clasa de bază pentru starea globală, prima clasă instanțiată din pachet; ecranul e Activity (02 p.18, p.21).
- Concepție greșită: „Message receiver" (slide p.22) este o a cincea componentă. → Corect: slide-ul îl listează cu baza android.content.BroadcastReceiver, deci e aceeași componentă ca „Broadcast receiver" de la p.21 (02 p.21–22).
- Concepție greșită: Activity este „Inherited from the View class" (slide p.24). → Corect: formularea din slide e de verificat și nu e corectă în general; Activity moștenește din Context, nu din View (02 p.24; din afara materialelor).
- Concepție greșită: „Just a single main activity" (slide p.24) înseamnă că o aplicație are o singură activitate. → Corect: slide-ul de la p.20 spune „Include one or more activities", iar Notes are trei; formularea din p.24 e ambiguă și nu o interpretez aici (02 p.20, p.23, p.24).

### Ce trebuie să știi

- Cele patru componente de bază: Activity (ecran cu UI), Service (fără UI), BroadcastReceiver (evenimente de sistem), ContentProvider (date partajate între aplicații) (02 p.21–22).
- Application: starea globală a aplicației, prima clasă instanțiată; getApplicationContext() dă contextul pe toată durata aplicației (02 p.18).
- Context: clasă abstractă din android.content, cu acces la resurse, la lansarea de activități, la serviciile de sistem și la fișiere și baze de date interne (02 p.19).
- Activity: un ecran cu fișier XML de layout; DetailActivity extinde AppCompatActivity, apelează super.onCreate și setContentView și este declarată în manifest (02 p.20, p.26).
- Aplicația Notes are trei activități: NoteListActivity, DetailActivity, EditActivity (02 p.23).

### Verifică-te

- Ce metodă dă contextul aplicației, valabil pe toată durata ei?
- Ce trebuie să apară în AndroidManifest.xml pentru ca DetailActivity să fie declarată?
- Ce metodă a clasei Context lansează o activitate, conform slide-ului de la p.41?

## 8. Ciclul de viață al Activity

### Explicație pentru un începător
Un Activity (ecran cu interfață al aplicației) nu rămâne mereu în aceeași stare: între creare și distrugere trece prin mai multe stări, iar la fiecare trecere sistemul apelează o metodă de tip callback (metodă pe care sistemul o apelează automat, în momentul potrivit). Lista stărilor și a metodelor care le leagă se numește ciclul de viață (lifecycle), iar ordinea ei este fixă (02 p.30) și e gestionată de sistemul ART (Android Runtime; expansiunea e din afara materialelor; 02 p.27). Tu scrii cod doar în metodele potrivite, de exemplu în onCreate, unde încarci layout-ul (02 p.32). Cele patru scenarii obișnuite (deschidere, Home, revenire, Back) sunt secvențe de callback-uri din aceeași listă (02 p.33), deci ce trebuie reținut este ordinea.

### Idei-cheie
- Șase stări: Created, Started (visible), Resumed (visible), Paused (partially visible), Stopped (hidden), Destroyed. Tranzițiile dintre ele sunt callback-uri (02 p.30, imagine verificată pe imagine). Sursa „02” înseamnă EN_DMA_02 - Android (Basics), pagina PDF.
- Trei intervale: Entire lifetime (de la onCreate() la onDestroy()), Visible lifetime (de la onStart() la onStop()), Foreground lifetime (între onResume() și onPause()) (02 p.31). Paused e parțial vizibilă, dar nu în prim-plan (foreground) (02 p.30).
- Ce face fiecare callback: onCreate încarcă layout-ul (inflate), găsește view-urile (elementele de interfață) și setează listener-ele; onStart pornește observarea datelor; onResume pornește camera și animațiile; onPause oprește animațiile și trebuie să rămână rapid („keep it quick”); onStop eliberează resursele grele și salvează ciornele; onDestroy face curățarea finală (02 p.32).
- Activitățile sunt puse într-o stivă (activity stack) gestionată la nivelul aplicației de ART; prima din stivă e numită activitatea activă („active activity”) (02 p.27–28). Slide-ul spune „first”, nu „top”.

### Cazuri (când se aplică ce)
- Deschiderea aplicației: onCreate → onStart → onResume, până în Resumed (02 p.33; traseul Created → Started → Resumed din diagrama p.30).
- Press Home: onPause → onStop. În secvență nu apare onDestroy (02 p.33). Că instanța rămâne în memorie este [inferat].
- Press Back: onPause → onStop → onDestroy, până în Destroyed (02 p.33). Stopped ajunge în Destroyed doar prin onDestroy (02 p.30).
- Come back (revenire dintr-o activitate Stopped): onRestart → onStart → onResume, fără onCreate (02 p.33; traseul Stopped → onRestart → onStart → Started din p.30). Textul nu spune ce declanșează revenirea (02 p.33).
- Paused → Resumed prin onResume, fără onStop: apare pe diagrama p.30 și ca bucla onPause → onResume din p.31. Textul nu descrie explicit această tranziție.
- Quick check, Q1 (02 p.50): la trecerea în fundal, primul callback este onPause (02 p.30, p.33). Legarea de Press Home (p.33) este [inferat].
- Rotația ecranului și lansarea unei alte activități nu apar în p.30–33 și nu le trasez din slide-uri. (din afara materialelor: la rotația ecranului, implicit, activitatea este recreată, deci trece prin onDestroy și apoi onCreate.)

### Formule sau cod
Cod Java de pe p.26 (Anatomy of an Activity), cu onCreate:
```java
public class DetailActivity extends AppCompatActivity {
    @Override
    protected void onCreate(Bundle savedInstanceState) {
        super.onCreate(savedInstanceState);
        setContentView(R.layout.activity_detail);
    }
}
```
super.onCreate(savedInstanceState) apelează logica implicită a framework-ului, iar setContentView(R.layout.activity_detail) încarcă layout-ul XML (02 p.26).

Declararea în manifest, de pe aceeași pagină (slide-ul: „Declared in the manifest”):
```xml
<!-- AndroidManifest.xml -->
<activity android:name=".DetailActivity" />
```
Activitatea trebuie declarată în manifest (02 p.26). Că sistemul nu o poate lansa fără această declarare este [inferat].

Pentru onDestroy nu există cod în materiale: p.26 are doar onCreate, iar p.32 spune doar „onDestroy: Final cleanup”. Nu am scris un bloc inventat.

Secvențele obligatorii din p.33 (fiecare săgeată e un callback, în ordinea scrisă; maparea în paranteză e cea din diagrama p.30):
```text
Open the app:  create → start → resume       (onCreate, onStart, onResume)
Press Home:    pause → stop                  (onPause, onStop)
Come back:     restart → start → resume      (onRestart, onStart, onResume)
Press Back:    pause → stop → destroy        (onPause, onStop, onDestroy)
```

Tranzițiile din diagrama p.30, scrise ca text (sensul fiecărei săgeți e verificat pe imagine):
```text
[start]   --onCreate()-->             Created
Created   --onStart()-->              Started
Started   --onResume()-->             Resumed
Resumed   --onPause()-->              Paused
Paused    --onResume()-->             Resumed
Paused    --onStop()-->               Stopped
Stopped   --onRestart(), apoi onStart()--> Started
Stopped   --onDestroy()-->            Destroyed
```
Destroyed nu are nicio săgeată care iese din ea pe diagramă (02 p.30).

### Exemplu lucrat (pas cu pas, din material)
1. Deschizi aplicația: onCreate (start → Created), apoi onStart (Created → Started), apoi onResume (Started → Resumed) (02 p.33, p.30).
2. Apeși Home: onPause (Resumed → Paused), apoi onStop (Paused → Stopped) (02 p.33, p.30).
3. Revii în aplicație (Come back): onRestart și onStart (Stopped → Started), apoi onResume (Started → Resumed) (02 p.33, p.30).
4. Apeși Back: onPause (Resumed → Paused), onStop (Paused → Stopped), onDestroy (Stopped → Destroyed) (02 p.33, p.30).

Rezultat: Destroyed după 11 apeluri de callback. onCreate apare o singură dată, la deschidere. Dacă deschizi din nou aplicația după Back, pornești cu o instanță nouă și cu onCreate, conform săgeții onDestroy → onCreate din p.31 [inferat].

### Capcane
- Concepție greșită: onPause înseamnă că activitatea a dispărut de pe ecran → Corect: după onPause activitatea e încă vizibilă parțial, dar nu e în prim-plan (Paused, partially visible). Devine ascunsă (Stopped, hidden) doar după onStop (02 p.30; intervalul visible merge până la onStop, 02 p.31).
- Concepție greșită: la revenire (Come back) se apelează din nou onCreate → Corect: revenirea este restart → start → resume, fără onCreate (02 p.33; Stopped → onRestart → onStart → Started, 02 p.30). Săgeata onDestroy → onCreate din p.31 arată o instanță nouă după distrugere, nu o revenire [inferat].
- Concepție greșită: Home distruge activitatea la fel ca Back → Corect: Home este pause → stop, fără onDestroy. Destroyed se atinge doar din Stopped, prin onDestroy, iar Back este cel care duce activitatea acolo (02 p.33, p.30).
- Concepție greșită: onSaveInstanceState și onRestoreInstanceState apar mereu, pe calea normală → Corect: textul le condiționează („called before an activity must be destroyed”, „called if a previous state of an activity was saved”, 02 p.27). Diagrama p.31 le arată în secvență, fără nicio condiție, și din ea nu se poate deduce când se apelează.
- Concepție greșită: Stopped se ajunge și direct din Started sau Resumed → Corect: pe diagrama p.30, Stopped e legată doar de Paused, prin onStop (02 p.30).

### Ce trebuie să știi
- Cele patru secvențe din p.33 se învață ca atare. Home și Back pornesc din Resumed, singura stare de unde pleacă onPause (02 p.30), iar revenirea pornește din Stopped (02 p.33, p.30).
- Resumed este singura stare în prim-plan (foreground). Started și Resumed sunt visible, Paused este parțial vizibilă, iar Stopped este ascunsă (02 p.30, p.31).
- Starea UI (dynamic state, instance state) se salvează cu onSaveInstanceState și se restaurează cu onRestoreInstanceState. Starea persistentă (baze de date, content providers, fișiere) este alt tip de stare (02 p.27).
- onPause trebuie să fie rapid („keep it quick”), iar resursele grele se eliberează în onStop (02 p.32). De ce onPause trebuie să fie rapid nu e în slide-uri (din afara materialelor: următorul pas al tranziției nu continuă până când onPause nu s-a terminat).
- Prima activitate din stivă este cea activă (02 p.28). Că stiva funcționează LIFO (ultima intrată iese prima) este [inferat], pentru că slide-ul scrie doar „first”.

### Verifică-te
- Ce callback urmează după onPause la Press Home? Ce callback-uri din deschiderea aplicației nu apar în această secvență?
- La Come back, care este primul callback apelat, și ce callback din deschidere lipsește?
- Ce tranziție din diagrama p.30 duce în Destroyed, și din ce stare se poate ajunge acolo?

## 9. Intenturi și comunicare

### Explicație pentru un începător
Un Intent (mesaj) este modul prin care o componentă cere sistemului să lanseze o activitate, să apeleze un serviciu sau să trimită date (02 p.34). Dacă știi exact ecranul pe care îl vrei, Intent-ul este explicit și numește clasa (02 p.37). Dacă vrei o acțiune, de exemplu să deschizi o pagină web, Intent-ul este implicit: numești acțiunea, iar aplicația care o poate face este aleasă de utilizator (02 p.49) (02 p.47, p.49). Datele pentru ecranul următor se trimit ca extras, adică perechi cheie-valoare (02 p.38, p.42). Rezultatul se primește înapoi prin registerForActivityResult (02 p.39).

### Idei-cheie
- Intent este un mesaj folosit pentru invocarea activităților, apelarea serviciilor, trimiterea de mesaje și partajarea datelor; clasele asociate sunt Intent și Bundle (02 p.34).
- Mecanism: activitatea A creează un Intent (ce se cere și datele), sistemul găsește ținta, iar activitatea B este pornită (02 p.35).
- Intent-filter-ul conține action, category și data (02 p.43). În XML, action și category se scriu ca șiruri literale, nu ca constante Java (02 p.45).
- Extras se adaugă cu putExtra și se citesc cu getStringExtra, getFloatExtra etc. (02 p.42). Slide-ul recomandă chei constante și o valoare implicită (02 p.38). Tipurile permise sunt primitive și String, String[] și ArrayList, Parcelable; extra-urile se țin mici, pentru că tranzacțiile sunt limitate (02 p.40).

### Cazuri (când se aplică ce)
- Explicit, țintă fixă în aplicația ta: new Intent(this, DetailActivity.class) lansează DetailActivity, ecranul cu titlul „Groceries” (02 p.37, p.23, p.49).
- Implicit, acțiune cu date: ACTION_VIEW cu un Uri de tip https pentru o pagină web (02 p.47, p.50 Q2). ACTION_SEND cu tipul text/plain pentru trimiterea unui text (02 p.47). Orice aplicație capabilă poate răspunde, iar utilizatorul poate alege (02 p.49).
- Primirea unui intent implicit: aplicația declară o activitate cu intent-filter (action, category, data). Pentru ACTION_SEND și text/plain, aplicația apare în share sheet (02 p.46).
- Broadcast normal: trimis către toți receiverii interesați (02 p.36).
- Broadcast ordered: trimis către un singur receiver, care îl procesează și decide să-l transmită mai departe sau să-l blocheze (02 p.36).
- Rezultat înapoi: activitatea apelantă înregistrează callback-ul cu registerForActivityResult, iar activitatea apelată trimite rezultatul cu setResult(RESULT_OK, data) și finish() (02 p.39). Slide-ul spune că, pentru rezultate, activitatea trebuie pornită ca sub-activity (02 p.24).

### Formule sau cod
Intent explicit (02 p.37):
```java
Intent intent = new Intent(this, DetailActivity.class);
//launching the intent
startActivity(intent);
// close the current screen
finish();
```
Explicație: this este contextul, DetailActivity.class este clasa țintă, iar startActivity lansează ținta (metodă a clasei Context, 02 p.41; vezi H2-7). finish() închide ecranul curent (02 p.37).

Extras (02 p.38):
```java
// NoteListActivity
Intent i = new Intent(this, DetailActivity.class);
i.putExtra("note_id", 42L);
i.putExtra("title", "Groceries");
startActivity(i);
// DetailActivity.onCreate()
long id = getIntent().getLongExtra("note_id", -1);
String title = getIntent().getStringExtra("title");
```
Explicație: expeditorul pune două extra-uri, iar DetailActivity le citește în onCreate (02 p.38). Valoarea -1 este valoarea implicită din acest exemplu (02 p.38). Slide-ul recomandă chei constante, dar exemplul folosește șiruri literale (02 p.38); cheia trebuie să fie aceeași la put și la get [inferat].

Rezultat (02 p.39):
```java
ActivityResultLauncher<Intent> editNote =
        registerForActivityResult(
                new ActivityResultContracts.StartActivityForResult(),
                result -> {
                        if (result.getResultCode() == RESULT_OK) {
                                String t = result.getData().getStringExtra("title");
                                titleView.setText(t);
                        }
                });

editNote.launch(new Intent(this, EditActivity.class));
// EditActivity: setResult(RESULT_OK, data); finish();
```
Explicație: registerForActivityResult înregistrează callback-ul, iar launch pornește EditActivity. În EditActivity, setResult(RESULT_OK, data) și finish() trimit rezultatul înapoi.

Implicit (02 p.47):
```java
Intent web = new Intent(Intent.ACTION_VIEW,
              Uri.parse("https://developer.android.com"));
startActivity(web);

Intent call = new Intent(Intent.ACTION_DIAL,
              Uri.parse("tel:0212345678"));
startActivity(call);

Intent share = new Intent(Intent.ACTION_SEND);
share.setType("text/plain");
share.putExtra(Intent.EXTRA_TEXT, "Hello!");
startActivity(Intent.createChooser(share, "Share via"));
```
Explicație: primul bloc cere o acțiune cu un Uri. Al doilea folosește ACTION_DIAL, dar slide-ul nu spune dacă apelează (vezi Capcane). Al treilea trimite text prin Intent.EXTRA_TEXT, iar Intent.createChooser pornește Intent-ul (02 p.47).

Declarare implicită în manifest (02 p.46):
```xml
<activity
    android:name=".ShareActivity"
    android:exported="true">
    <intent-filter>
        <action android:name="android.intent.action.SEND" />
        <category android:name="android.intent.category.DEFAULT" />
        <data android:mimeType="text/plain" />
    </intent-filter>
</activity>
```
Explicație: aplicația declară că primește ACTION_SEND pentru text/plain, iar valorile sunt șiruri literale în XML (02 p.45, p.46). Rolul categoriei DEFAULT și al atributului exported="true" nu e explicat în material (din afara materialelor).

Receptor (02 p.48, imagine):
```java
@Override
protected void onCreate(Bundle savedInstanceState) {
    super.onCreate(savedInstanceState);
    //....
    Intent intent = getIntent();
    String action = intent.getAction();
    String type = intent.getType();
    if (Intent.ACTION_SEND.equals(action) && type != null) {
        if ("text/plain".equals(type)) {
            //handleReceivedText(intent);
            // Handle text being received
            Toast.makeText(this, "Text received", Toast.LENGTH_SHORT).show();
        } else if (type.startsWith("image/")) {
            //handleReceivedImage(intent);
            // Handle single image being received
            Toast.makeText(this, "Image received", Toast.LENGTH_SHORT).show();
        }
    }
}

public void handleReceivedText(Intent intent) {
    //getting the container
    Bundle param = intent.getExtras();
    //testing if param is null
    String message = param.getString("message");
}
```
Explicație: receptorul verifică acțiunea și tipul MIME, apoi afișează un Toast. Apelul handleReceivedText este comentat pe slide, deci pentru text se afișează doar „Text received”. Cheia citită este "message" (vezi Capcane).

### Exemplu lucrat (pas cu pas, din material)
Scop: ecranul de listă deschide EditActivity și primește titlul înapoi. Apelantul este NoteListActivity [inferat]: slide-ul p.39 scrie this, iar EditActivity apare în aplicația Notes, p.23.
1. Apelantul înregistrează callback-ul înainte de lansare, cu registerForActivityResult și ActivityResultContracts.StartActivityForResult (02 p.39).
2. Apelantul lansează ecranul: editNote.launch(new Intent(this, EditActivity.class)) (02 p.39).
3. În EditActivity, utilizatorul editează titlul și apasă SAVE (02 p.23). Activitatea apelează setResult(RESULT_OK, data) și finish() (02 p.39). Slide-ul nu arată cum ajunge titlul în data; cheia "title" apare doar la citire (02 p.39).
4. Callback-ul verifică result.getResultCode() == RESULT_OK și citește result.getData().getStringExtra("title") (02 p.39).
5. Callback-ul afișează valoarea cu titleView.setText(t) (02 p.39).

Rezultat: după ce EditActivity se închide cu RESULT_OK, ecranul apelant afișează în titleView titlul primit (02 p.39).

### Capcane
- Concepție greșită: în manifest se scrie Intent.ACTION_SEND → Corect: în <action> se scrie șirul literal android.intent.action.SEND; Intent.ACTION_SEND este constanta din codul Java (02 p.45, p.46, p.48).
- Concepție greșită: Intent-ul explicit trece prin intent-filter, ca cel implicit → Corect: explicit numește clasa și are țintă fixă, în aplicația ta; potrivirea cu intent-filter-ele este pentru cel implicit (02 p.36, p.49).
- Concepție greșită: pentru rezultat se folosește startActivityForResult, care ar fi forma veche → Corect: materialul folosește registerForActivityResult (02 p.39). Pe p.24 scrie doar „they must be started as sub-activities”, fără să numească metoda. Numele startActivityForResult și eticheta „formă veche” nu apar în material (din afara materialelor).
- Concepție greșită: ACTION_DIAL apelează numărul → Corect: p.47 arată ACTION_DIAL cu tel:0212345678, dar slide-ul nu spune dacă apelează. Că ACTION_DIAL doar deschide dialer-ul este din afara materialelor. ACTION_CALL, care apelează direct, cere permisiunea CALL_PHONE (din afara materialelor); CALL_PHONE apare în tabelul de permisiuni de pe p.14 (02 p.14).
- Concepție greșită: expeditorul și receptorul pot folosi orice cheie pentru text → Corect: un extra se citește cu cheia cu care a fost pus [inferat]. Expeditorul de pe p.47 pune textul cu Intent.EXTRA_TEXT, iar receptorul de pe p.48 citește "message". Discrepanță în material: cele două slide-uri nu spun că folosesc aceeași cheie (02 p.47; 02 p.48, imagine).
- Concepție greșită: broadcast-ul ordered ajunge la toți receiverii, ca cel normal → Corect: ordered este trimis către un singur receiver, care decide să-l transmită mai departe sau să-l blocheze; normal ajunge la toți receiverii interesați (02 p.36).

### Ce trebuie să știi
- Intent explicit numește clasa țintă din aplicația ta; Intent implicit numește acțiunea, iar orice aplicație capabilă poate răspunde, utilizatorul putând alege (02 p.49).
- Extras au chei, valoare implicită, tipuri permise și dimensiune mică (02 p.38, p.40).
- Rezultatul unei activități: registerForActivityResult în apelant, setResult(RESULT_OK, data) și finish() în activitatea apelată (02 p.39).
- În manifest, action și category sunt șiruri literale, nu constante Java (02 p.45).
- Broadcast ordered trece la un singur receiver, care poate bloca mesajul (02 p.36).

### Verifică-te
- Ce metodă a clasei Context pornește o activitate pentru un Intent explicit?
- Ce scrii în <action> din manifest pentru acțiunea SEND?
- Ce cheie citește receptorul de pe p.48 pentru text, și ce cheie pune expeditorul de pe p.47?

## 10. Unelte de dezvoltare

### Explicație pentru un începător
Ca să scrii o aplicație Android, ai nevoie de câteva unelte. Android Studio (mediul de dezvoltare, IDE) este programul în care scrii codul, construiești interfața și rulezi aplicația (01 p.53). Software Development Kit (SDK) este setul de biblioteci, resurse, imagini de emulator și unelte de compilare pentru Android (01 p.54). Un emulator se numește Android Virtual Device (AVD) și rulează un dispozitiv Android virtual pe calculator (01 p.58). Logcat arată jurnalul (log) cu mesajele dispozitivului în timp real, iar Profiler arată consumul de CPU, memorie și rețea (01 p.53).

### Idei-cheie
- Android Studio reunește editorul de cod (Java, XML, refactoring), editorul de layout (design și blueprint), emulatorul, Logcat, Profiler și SDK Manager (01 p.53). Mecanismul: editarea, rularea pe emulator și diagnoza se fac din același program [inferat].
- SDK-ul are trei grupe de unelte, în foldere diferite: Tools (sdk/tools), Platform-tools (sdk/platform-tools) și Build-tools (sdk/build-tools/<versiune>) (01 p.55). Tools e independent de platformă, Platform-tools depinde de platformă.
- Un AVD se configurează cu procesor, ecran, cameră, RAM, memorie internă și externă și versiunea API. Emulează ARM sau x86/x64, iar comunicarea cu el se face prin ADB (01 p.58). Că Android Studio folosește ADB pentru a vorbi cu emulatorul este [inferat], slide-ul spune doar „Communication through ADB".
- Logcat afișează mesajele pe cinci niveluri, în ordinea din slide: verbose (Log.v), debug (Log.d), info (Log.i), warning (Log.w), error (Log.e) (01 p.65–66).

### Cazuri (când se aplică ce)
- Vrei mesajele aplicației în timp real: Logcat (01 p.53, p.65–66).
- Vrei să vezi CPU, memorie, rețea, senzori sau fișierele unui dispozitiv, virtual sau fizic: Profiler, din View > Tool Windows > Profiler (01 p.63–64). Pe captura de la p.64 (Sampled (Java), MainActivity), în Top Down, main() de sus are Total 9 (100,00 %), Self 2 și Children 7 (01 p.64, imagine); antetul arată „Total (µs)” (01 p.64, imagine).
- Vrei o platformă Android, cod sursă, documentație sau imagini de emulator: SDK Manager, direct sau din IDE (01 p.56).
- Vrei un dispozitiv virtual cu alt ecran, altă versiune de Android sau altă arhitectură: AVD Manager, direct sau din IDE (01 p.58–59). Emulatorul poate fi cel Google sau unul extern, Genymotion (01 p.58).
- Vrei să vezi fișierele emulatorului: Device File Explorer (01 p.67). Captura arată emulatorul Pixel_2_API_25 (Android 7.1.1, API 25) ales sus, cu coloanele Name, Permissions, Date și Size [citit din captură]. Prima literă din Permissions arată tipul (d director, l legătură simbolică, - fișier obișnuit), iar cele trei grupe rwx arată drepturile proprietarului, grupului și celorlalți (din afara materialelor: convenția Unix, slide-ul nu o explică). Exemple din captură: data are drwxrwx--x, iar root are drwx------, deci la root doar proprietarul are drepturi [inferat].

### Formule sau cod
- Logcat, exemplul din slide (01 p.65–66):
```java
private static final String TAG = "MainActivity";   // la nivel de clasă
// în metoda onCreate [inferat din mesajul "onCreate called"]
Log.d(TAG, "onCreate called");
Log.e(TAG, "Something failed", exception);
```
TAG este un șir (String) care identifică sursa mesajului (01 p.65). Metoda aleasă dă nivelul: d pentru debug, e pentru error. Primul argument este TAG, al doilea mesajul, iar al treilea, excepția, apare doar în exemplul cu Log.e (01 p.65–66); că e opțional este [inferat].

- Structura SDK-ului, din slide (01 p.55):
```text
sdk/tools/                      scripturi Ant, ddms, emulator-arm, emulator-x86
sdk/platform-tools/             adb, sqlite3
sdk/build-tools/<versiune>/     aapt, dx, zipalign
```
Sunt cele trei foldere din slide. <versiune> e folderul cu versiunea de build-tools instalată (slide-ul scrie „version").

### Exemplu lucrat (pas cu pas, din material)
1. Pasul 1, „Select Hardware" (01 p.60): categoria Phone, dispozitivul Pixel 2 (5,0 inch, 1080x1920, 420 dpi, cu Play Store), apoi Next.
2. Pasul 2, „System Image" (01 p.61): fila Recommended, rândul Nougat (API 25, Android 7.1.1, x86, Google Play), apoi Next.
3. Pasul 3, „Verify Configuration" (01 p.62): AVD Name „Pixel 2 API 25", Startup orientation Portrait, Camera Front Emulated și Back VirtualScene, Network Speed Full, Latency None, Boot option Quick boot, Multi-Core CPU 4, apoi Finish.

Rezultat: un AVD „Pixel 2 API 25" cu imaginea de sistem Nougat, API 25, Android 7.1.1, x86. Captura de la p.62 scrie pentru Pixel 2 „xxhdpi", nu 420 dpi ca la p.60; diferența nu e explicată în material [citit din captură].

### Capcane
- Concepție greșită: Logcat afișează doar erorile. → Corect: Logcat are cinci niveluri, de la verbose la error (01 p.65–66).
- Concepție greșită: Logcat și Profiler sunt unelte fără legătură. → Corect: Profiler are și secțiunea Messages (LogCat), deci mesajele apar și acolo (01 p.63).
- Concepție greșită: „Pixel 2" din pasul 1 este versiunea de Android. → Corect: Pixel 2 este dispozitivul emulat, iar versiunea este imaginea de sistem aleasă la pasul 2: Nougat, API 25 (01 p.60–61).
- Concepție greșită: SDK Manager și AVD Manager fac același lucru. → Corect: SDK Manager instalează platforme, unelte și imagini de emulator (01 p.56); AVD Manager administrează dispozitivele virtuale (01 p.59).
- Concepție greșită: AVD-ul rulează pe orice calculator. → Corect: slide-ul cere procesor cu suport de virtualizare și Intel HAXM (01 p.58). Dacă HAXM mai e necesar pe sistemele noi, nu e în material (din afara materialelor, neverificat).

### Ce trebuie să știi
- Android Studio este mediul de lucru; Logcat dă mesajele live, iar Profiler dă CPU, memorie, rețea, senzori și sistemul de fișiere (01 p.53, p.63).
- Profiler se deschide din View > Tool Windows > Profiler și lucrează cu dispozitive virtuale și fizice (01 p.63–64).
- adb este în platform-tools și comunică cu dispozitivele; aapt, dx și zipalign sunt în build-tools (01 p.55).
- SDK Manager instalează componentele SDK: Libraries, Source code, Documentation, Emulators (01 p.56). Captura de la p.57 arată tab-urile SDK Platforms, SDK Tools și SDK Update Sites; în SDK Platforms, API 30 (Android 10.0+, R) e „Partially installed”, restul rândurilor vizibile sunt „Not installed” (01 p.57, imagine).
- Un AVD cere virtualizare, iar imaginea de sistem cu API level se alege separat de hardware-ul emulat (01 p.58, p.60–61).

### Verifică-te
- Ce unealtă ai deschide ca să vezi consumul de memorie al aplicației, și din ce meniu o deschizi?
- În ce folder din SDK se află adb, și în ce folder se află aapt?
- Ce reprezintă al doilea argument din apelul Log.d(TAG, "onCreate called")?

## 11. Interfețe, layouturi și controale

### Explicație pentru un începător

Interfața unei activități (UI) se asamblează din controale vizuale (widgets) și containere (ViewGroup), iar ambele au la bază clasa View (04 p.19, p.22–23). Layoutul poate fi descris declarativ în XML, în `res/layout/*.xml`, sau construit programatic în Java, de exemplu cu `new TextView(this)` (04 p.15–18). În ConstraintLayout, fiecare view are nevoie de cel puțin o constrângere orizontală și una verticală; fără ele, view-ul „jumps to top-left at runtime” [exact] (04 p.5). Controalele reacționează la atingeri prin listener-i înregistrați cu `setOnClickListener()`, iar codul callback-ului rulează pe firul principal (04 p.36–37). View Binding generează la build o clasă cu câte un câmp pentru fiecare view cu id, în loc să caute fiecare view la rulare (04 p.41–42).

### Idei-cheie

- UI-ul cuprinde controale vizuale și containere; poate fi realizat cu editorul vizual, prin fișier XML sau în cod Java (04 p.15). Un singur layout poate fi folosit ca layout al activității principale de lansare (04 p.19).
- Cele două căi: declarativ (XML) — „Describe WHAT it looks like” [exact], cu preview în Layout editor; programatic (Java) — „Build HOW, step by step” [exact], creat la rulare (04 p.16).
- XML-ul e potrivit pentru structură statică, multe dimensiuni de ecran și editare vizuală; Java-ul pentru view-uri cunoscute la rulare, conținut de la server și animații personalizate (04 p.21).
- Aceeași proprietate are două notații: `android:text="Hi"` / `button.setText("Hi");`, `android:textSize="18sp"` / `button.setTextSize(18);`, `android:visibility="gone"` / `button.setVisibility(View.GONE);`, `android:enabled="false"` / `button.setEnabled(false);` (04 p.20).
- View e clasa de bază pentru componente vizuale simple (widgets), pachetul `android.view`, folosită și pentru interfață, și pentru gestionarea evenimentelor; ViewGroup extinde View și e baza controalelor complexe (containere), tot în `android.view` (04 p.22).
- Diagrama „Everything is a View” arată că atât containerele (ConstraintLayout, LinearLayout, MaterialToolbar), cât și widget-urile (ImageView, TextView, Button) sunt View-uri (04 p.23, imagine).
- ConstraintLayout: regula e „≥ 1 horizontal + 1 vertical constraint per view”, motivul e „Flat hierarchy, visual editor” [exact], iar lipsa constrângerii duce la salt în colțul din stânga sus la rulare (04 p.5).
- Chains distribuie un grup (variantele spread și packed), guideline-urile sunt linii invizibile de aliniere (ex. 30%), iar bias-ul mută view-ul între constrângeri (ex. bias = 0.3) (04 p.7).
- Ierarhie plată: „Fewer levels → faster measure & draw” [exact]; exemplul din slide compară trei niveluri LinearLayout cu un singur nivel ConstraintLayout (04 p.8).
- În editor, modurile de dimensionare arătate sunt Fixed, Wrap content și Match constraints (04 p.9); slide-urile următoare arată wrap content pentru ambele dimensiuni, wrap content pe lățime cu înălțime fixă și centrarea orizontală (04 p.10–12, imagini).
- Într-un copil de ConstraintLayout nu se folosește `match_parent`: „Can’t use match_parent on a child view, use match_constraint instead” [exact] (04 p.13).
- Controalele din `android.widget.*` acoperă text static, text editabil, butoane, liste, bare de progres etc. (04 p.24); între ele: TextView, EditText, Button, ImageView, CheckBox, Switch, RadioButton, SeekBar (04 p.25).
- Fiecare control are rolul său: TextView afișează text read-only, EditText filtrează tastarea prin `inputType`, AutoCompleteTextView sugerează potriviri, Space inserează spațiu gol (API 14+ pentru Space) (04 p.26). Button extinde TextView, RadioButton extinde TextView și se grupează în RadioGroup pentru selecție exclusivă, CheckBox dă selecție multiplă independentă, ToggleButton are două stări, iar Switch (API 14+) e un toggle glisant (04 p.27).
- ImageView afișează o imagine (drawable sau bitmap), iar ImageButton extinde ImageView și adaugă comportament de buton (04 p.28). ProgressBar poate fi determinat (max 100, ex. 40%) sau nedeterminat (fără limită superioară, ciclic), iar SeekBar extinde ProgressBar și lasă utilizatorul să aleagă valoarea prin thumb (04 p.29).
- AnalogClock afișează ora cu ace și e depreciat din API 23; DatePicker selectează data în mod calendar sau spinner, iar TimePicker selectează ora în format 24h sau AM/PM (04 p.30).
- RadioGroup e containerul care permite o singură bifă; Spinner e lista drop-down cu un singur element ales, ale cărei elemente vin de la un Adapter (04 p.31). ListView e o listă verticală scrollabilă de itemi de la Adapter, GridView e o grilă 2D cu `numColumns`, iar ExpandableListView e o listă cu două niveluri, grupuri și copii (04 p.32).
- Biblioteca de suport (JetPack/AndroidX, Material Components) adaugă ViewPager, DrawerLayout, RecyclerView, Floating button, Snackbar și Toolbar with motion (04 p.33), prin dependențe precum `implementation 'com.google.android.material:material:<version>'` și `implementation 'androidx.recyclerview:recyclerview:<version>'` (04 p.34).
- Lanțul unui tap: User taps → Touch event → Button (view-ul atins) → Listener (callback-ul tău) → Your code, cu mențiunea „Runs on main thread” [exact] (04 p.36). Gestirea evenimentelor folosește interfețe de tip `View.OnClickListener`, metode de tip `onClick()` și înregistrare prin `setOnClickListener()` (04 p.37).
- Alți listener-i: `setOnLongClickListener` (apăsare lungă), `setOnCheckedChangeListener` (CheckBox, Switch, RadioGroup), `addTextChangedListener` (fiecare tastă, TextWatcher), `setOnSeekBarChangeListener` (mutarea sliderului), `setOnEditorActionListener` (tasta „Done” de la tastatură) (04 p.40).
- findViewById caută fiecare view la rulare, cere câte un apel per view și poate produce crash la rulare pentru id sau cast greșit; View Binding are clasă generată la build, e „Type-safe and null-safe: compile-time errors” [exact] și transformă fiecare view cu id într-un câmp (04 p.41).
- Cele cinci moduri de a scrie listener-ul: Activity implements interfața, clasă separată, clasă anonimă, lambda și atributul `android:onClick` din XML (04 p.43); alegerea depinde de locul în care trăiește handler-ul, de reutilizare și de riscurile fiecărei variante (04 p.49).

### Cazuri (când se aplică ce)

- Pentru structură statică, multe dimensiuni de ecran și lucru în editor: XML; pentru view-uri determinate la rulare, conținut de la server și animații custom: cod Java (04 p.21).
- Când un view „sare” în colțul din stânga sus la rulare, cauza indicată de slide e constrângerea lipsă: trebuie cel puțin una orizontală și una verticală (04 p.5).
- Când vrei distribuție egală sau grupată între view-uri: chains spread / packed; când vrei o linie de aliniere invizibilă: guideline; când vrei deplasare între constrângeri: bias (04 p.7).
- Când ai mai multe niveluri imbricate de LinearLayout, slide-ul propune un singur nivel de ConstraintLayout pentru că mai puține niveluri înseamnă măsurare și desenare mai rapide (04 p.8).
- Când spațiul e împărțit în ConstraintLayout, `match_parent` pe copil e înlocuit cu `match_constraint` (04 p.13).
- RadioGroup pentru opțiune exclusivă, CheckBox pentru opțiuni independente, Switch/ToggleButton pentru două stări, SeekBar pentru alegerea unei valori din interval, ProgressBar pentru progres determinat sau ciclic (04 p.27, p.29, p.31).
- Pentru o listă verticală simplă: ListView cu Adapter; pentru o grilă: GridView cu `numColumns`; pentru grupuri extensibile: ExpandableListView (04 p.32); pentru componente mai noi: RecyclerView din AndroidX (04 p.33).
- Pentru un buton cu o singură acțiune scurtă: lambda; pentru logică partajată între mai multe view-uri: Activity implements interfața și testare cu `view.getId()`; pentru reutilizare între ecrane: clasă separată (04 p.44–45, p.47, p.49).
- Pentru a evita căutările repetitive și erorile la rulare: View Binding cu `ActivityMainBinding.inflate(getLayoutInflater())`, `setContentView(binding.getRoot())` și `binding.sendButton.setOnClickListener(...)` (04 p.41–42).

### Formule sau cod

Regulile și notațiile de layout:

| Comandă / cod / formulă / idee / principiu | Ce este și ce face | Exemple | Variante / flags / cazuri | Teorie (sursă) |
|---|---|---|---|---|
| `≥ 1 horizontal + 1 vertical constraint per view` | Regulă pentru fiecare view din ConstraintLayout | `app:layout_constraintTop_toTopOf="parent"` împreună cu `app:layout_constraintStart_toStartOf="parent"` (04 p.6) | Fără constrângeri: view-ul sare în colțul din stânga sus la rulare | 04 p.5; codul: 04 p.6 |
| `app:layout_constraintStart_toEndOf="@id/avatar"` | Leagă începutul unui view de sfârșitul altuia | TextView `name` poziționat după ImageView `avatar` (04 p.6) | `layout_width="0dp"` în exemplu ocupă spațiul dintre constrângeri [inferat] | 04 p.6 |
| `match_constraint` | Mod de dimensionare în ConstraintLayout, folosit în locul lui `match_parent` pe copil | „Use match_constraint” (04 p.13) | Alte moduri arătate în editor: Fixed, Wrap content (04 p.9) | 04 p.9, p.13 |
| Chains / Guidelines / Bias | Distribuie un grup / linie invizibilă de aliniere / deplasare între constrângeri | `spread`, `packed`, `30%`, `bias = 0.3` (04 p.7) | Se aleg după efectul vizual dorit | 04 p.7 |
| `Fewer levels → faster measure & draw` [exact] | Principiul ierarhiei plate | Trei nivele LinearLayout vs un nivel ConstraintLayout (04 p.8) | Mai multe niveluri → mai multe etape de măsurare și desenare [inferat] | 04 p.8 |

XML față de Java și View Binding:

| Comandă / cod / formulă / idee / principiu | Ce este și ce face | Exemple | Variante / flags / cazuri | Teorie (sursă) |
|---|---|---|---|---|
| `res/layout/*.xml` + `new TextView(this)` | Cele două moduri de a construi UI-ul: declarativ și programatic (04 p.16) | `android:text="Hello!"` față de `text.setText("Hello!");` (04 p.17–18) | XML: structură statică, preview; Java: view-uri la rulare, server-driven, animații (04 p.21) | 04 p.16–18, p.21 |
| `android:text="Hi"` ↔ `button.setText("Hi");` | Aceeași proprietate, două notații (04 p.20) | `android:visibility="gone"` ↔ `button.setVisibility(View.GONE);` | `android:enabled="false"` ↔ `button.setEnabled(false);`; `textSize` ↔ `setTextSize` | 04 p.20 |
| `setOnClickListener(v -> { count++; counter.setText(String.valueOf(count)); });` | Înregistrează callback-ul pentru un click și actualizează un contor | `plus.setOnClickListener(...)`, contor cu valoarea 3 (04 p.38) | Se poate scrie și prin Activity implements, clasă separată, clasă anonimă sau `android:onClick` (04 p.43–49) | 04 p.38, p.43–49 |
| `nameInput.setError("Required")` | Validează intrarea și arată mesajul lângă câmp | `nameInput.getText().toString().trim()` și `if (name.isEmpty())` (04 p.39) | `Toast.makeText(this, "Hi " + name, Toast.LENGTH_SHORT).show();` când intrarea e validă | 04 p.39 |
| `buildFeatures { viewBinding = true }` | Activează generarea clasei de binding la build (04 p.42) | `ActivityMainBinding.inflate(getLayoutInflater())`, `setContentView(binding.getRoot())` (04 p.42) | `findViewById(R.id.sendButton)` e alternativa cu lookup la rulare (04 p.41) | 04 p.41–42 |
| `public void onButtonClick(View view)` | Semnătura exactă a metodei apelate prin atributul XML `android:onClick` (04 p.48) | `<Button android:id="@+id/btnSave" android:onClick="onButtonClick" />` (04 p.48) | Metoda se caută prin reflexie la rulare; Fragments nu o primesc | 04 p.48 |

Exemplu lucrat (pas cu pas, din material):

1. Se pune un ImageView cu id-ul `avatar`, 48dp x 48dp, cu `layout_constraintTop_toTopOf="parent"` și `layout_constraintStart_toStartOf="parent"` (04 p.6).
2. Se pune un TextView cu id-ul `name`, cu `layout_width="0dp"`, legat prin `layout_constraintTop_toTopOf="@id/avatar"`, `layout_constraintStart_toEndOf="@id/avatar"` și `layout_constraintEnd_toEndOf="parent"` (04 p.6). Fiecare view are cel puțin o constrângere orizontală și una verticală, conform regulii de la 04 p.5.
3. Se activează View Binding în `build.gradle` cu `buildFeatures { viewBinding = true }`, se declară `private ActivityMainBinding binding;` și se inflatează în `onCreate` înainte de `setContentView(binding.getRoot())` (04 p.42).
4. Se înregistrează click-ul cu `binding.sendButton.setOnClickListener(v -> send());` (04 p.42) sau, pentru un contor, cu lambda-ul de la 04 p.38, unde `count++` și `counter.setText(String.valueOf(count))` rulează pe firul principal conform lanțului de la 04 p.36.

Rezultat: un ecran cu două view-uri constrânse unul față de celălalt, cu referințe type-safe prin View Binding și cu un handler de click înregistrat; ordinea pașilor 1–4 e [inferat] din slide-urile 04 p.6, p.38 și p.42, care prezintă separat layoutul, listener-ul și bindingul.

### Capcane

- Concepție greșită: `match_parent` funcționează și pe un copil de ConstraintLayout → Corect: slide-ul cere `match_constraint` (04 p.13).
- Concepție greșită: un view fără constrângeri se poziționează automat rezonabil → Corect: „View jumps to top-left at runtime” [exact] (04 p.5).
- Concepție greșită: View Binding e același lucru cu findViewById → Corect: findViewById face lookup la rulare și poate crăpa, pe când bindingul se generează la build și dă erori la compilare (04 p.41).
- Concepție greșită: într-o clasă anonimă `this` înseamnă Activity → Corect: în acel context `this` e listener-ul, deci se scrie `MainActivity.this` (04 p.46).
- Concepție greșită: când Activity implements `View.OnClickListener`, fiecare buton are automat handlerul lui → Corect: un singur `onClick(View view)` deservește toate view-urile, deci trebuie testată sursa cu `view.getId()` (04 p.44).
- Concepție greșită: `switch (view.getId())` e la fel de sigur ca `if / else` → Corect: slide-ul cere `if / else`, pentru că la Gradle pluginele recente valorile `R.id` nu sunt constante la compilare (04 p.44).
- Concepție greșită: `android:onClick="nume"` e verificat la compilare → Corect: metoda e găsită prin reflexie la rulare, iar un nume greșit crăpă la primul tap; Fragments nu o primesc (04 p.48).
- Concepție greșită: RadioButton-urile se exclud automat chiar dacă sunt libere → Corect: selecția exclusivă e descrisă în contextul grupării în RadioGroup (04 p.27, p.31).
- Concepție greșită: ProgressBar e mereu determinat → Corect: slide-ul arată și varianta indeterminate, ciclică, fără limită superioară (04 p.29).

### Ce trebuie să știi

- UI = widgets + containere; View e baza widget-urilor, ViewGroup extinde View și e baza containerelor, ambele în `android.view` (04 p.22–23).
- XML pentru structură statică și preview, Java pentru view-uri la rulare, conținut de la server și animații; aceeași proprietate are câte o notație în fiecare (04 p.16, p.20–21).
- ConstraintLayout cere cel puțin o constrângere orizontală și una verticală pe view; ierarhia plată e mai rapidă la măsurare și desenare (04 p.5, p.8).
- `match_parent` pe copil se înlocuiește cu `match_constraint` (04 p.13); chains, guidelines și bias controlează distribuția, alinierea și deplasarea (04 p.7).
- Controalele principale și rolurile lor: TextView, EditText, Button, ImageView, CheckBox, Switch, RadioButton/RadioGroup, SeekBar, ProgressBar, DatePicker, TimePicker, Spinner, ListView, GridView (04 p.24–32).
- Evenimentele se înregistrează prin listener-i, iar codul callback-ului rulează pe firul principal; View Binding reduce lookup-urile și mută erorile la compilare (04 p.36–37, p.41–42).
- Cele cinci stiluri de listener au compromisuri diferite: partajare de logică, reutilizare, boilerplate, concizie, respectiv lookup la rulare (04 p.43–49).

### Verifică-te

- De ce are nevoie un view din ConstraintLayout de cel puțin o constrângere orizontală și una verticală, și ce se întâmplă dacă lipsește una?
- Care sunt diferențele dintre un layout declarativ XML și unul construit în cod Java și când alegi fiecare variantă?
- Ce avantaje are View Binding față de findViewById și ce trebuie adăugat în build.gradle?

## 12. Adaptoare și liste

### Explicație pentru un începător

Un adaptor (adapter) face legătura între o sursă de date (array, ArrayList, Cursor) și elementele unei liste: creează câte un View pentru fiecare element și e folosit de controalele de tip AdapterView precum ListView, GridView sau Spinner (05 p.5–6). Adaptorul se conectează la listă cu `lv.setAdapter(adapter)`, iar după modificarea datelor se reîmprospătează cu `adapter.notifyDataSetChanged()` (05 p.8). Pentru rânduri cu layout propriu, imagini sau logică custom se folosește BaseAdapter, iar `getView()` primeste un `convertView` care poate fi refolosit prin ViewHolder (05 p.9, p.14, p.17). RecyclerView duce ideea mai departe: rândurile care ies de pe ecran sunt reciclate, deci pentru 1000 de elemente slide-ul arată ~12 view-uri, față de 1000 într-un ScrollView (05 p.19–21). ListView-ul are nevoie de adaptor, iar RecyclerView-ul are nevoie și de LayoutManager, de un Adapter și de un ViewHolder (05 p.22, p.28).

### Idei-cheie

- Sumarul cursului listează ArrayAdapter, SimpleAdapter, BaseAdapter și RecyclerView.Adapter, controalele ListView/Spinner/GridView, evenimentele de selecție prin callback-uri și implementarea Parcelable / Serializable (05 p.3). Detalii despre serializare nu apar în slide-urile acestui curs.
- Sursele de date pot fi Array, ArrayList sau Cursor; adaptorii pot fi ArrayAdapter, SimpleCursorAdapter, CursorAdapter sau definiți de utilizator; controalele complexe (AdapterView) sunt ListView, GridView și Spinner, iar layoutul rândului poate fi custom sau unul din `android.R.layout.*` (05 p.5).
- Un adaptor „Creates a View for each element from the data source” [exact] și e folosit de controalele listă pentru afișarea datelor (05 p.6).
- Resursele predefinite pentru rânduri includ `android.R.layout.simple_spinner_item` (text o singură linie), `simple_spinner_dropdown_item` (text cu suport de selecție), `simple_list_item_1`, `simple_list_item_2` (două linii), `simple_list_item_simple_choice`, `simple_list_item_multiple_choice`, `simple_expandable_list_item_1` și `simple_expandable_list_item_2` (05 p.7).
- Lanțul complet: Data source (Array, List sau Map) → Adapter (creează View pentru fiecare item) → ListView (afișează și derulează rândurile); conectarea e `lv.setAdapter(adapter);`, iar împrospătarea `adapter.notifyDataSetChanged();` (05 p.8).
- Alegerea adaptorului: ArrayAdapter când fiecare rând arată o linie de text (afișează String-ul sau `toString()` al obiectului); SimpleAdapter când rândul are mai multe valori text (mapare chei → id-uri de view); BaseAdapter + ViewHolder când rândul are layout custom, imagini sau logică proprie, caz în care fiecare view se setează în `getView()` (05 p.9).
- Clasa model `Country` are câmpurile `name`, `population`, `flag` și suprascrie `toString()` cu „Name: ... , population: ...” (05 p.10); ArrayAdapter<Country> afișează exact rezultatul lui `toString()` (05 p.11).
- SimpleAdapter se construiește în doi pași: obiectele se transformă în `List<Map<String, String>>` (câte un map per rând,populația fiind convertită la String) (05 p.12), apoi cheile se potrivesc cu id-urile de view prin `String[] from` și `int[] to`, în ordinea pozițiilor (05 p.13).
- BaseAdapter cere patru metode: `getCount()` (numărul de itemi), `getItem(int)` (itemul de la poziție), `getItemId(int)` (id-ul, aici `return position;`) și `getView(int, View, ViewGroup)` (View-ul rândului, inflate sau refolosit și apoi setat cu date) (05 p.14).
- Layoutul custom `res/layout/element_lista.xml` e un LinearLayout orizontal cu ImageView `imageViewFlag` și un LinearLayout vertical cu TextView-urile `textViewName` și `textViewPopulation` (05 p.15, structură simplificată în slide).
- `CountryAdapter extends BaseAdapter` păstrează lista de țări și un `LayoutInflater`, iar ViewHolder-ul intern are câmpurile `flag`, `name` și `population` (05 p.16). `getView()` inflatează layoutul doar când `convertView == null`, păstrează referințele cu `setTag(holder)`, iar la refolosire le recuperează cu `getTag()`, apoi setează datele (05 p.17).
- Schema fluxului: `getView()` verifică dacă `convertView` e null; da → inflate, findViewById, setTag; nu → getTag; apoi setează datele pentru poziția curentă (05 p.18). ViewHolder-ul evită repetarea căutărilor de view-uri (05 p.18).
- RecyclerView e motivat de optimizare: 1000 view-uri într-un ScrollView față de ~12 view-uri cu RecyclerView (05 p.20); rândurile sunt reciclate când ies de pe ecran, iar adaptorul le leagă de date (05 p.21).
- Cele patru componente: RecyclerView (containerul scrollabil), Adapter (creează și leagă rândurile), ViewHolder (ține view-urile unui rând), LayoutManager (linear, grid, staggered) (05 p.22).
- Rândul `item_note.xml` e un LinearLayout vertical cu padding 16dp și două TextView-uri (`title`, `date`); clasa `Note` are `id`, `title`, `date` și getters plus `equals()` (05 p.23–24).
- `NoteViewHolder extends RecyclerView.ViewHolder` ține `ItemNoteBinding`, apelează `super(b.getRoot())`, iar `bind(Note)` pune titlul și data; slide-ul notează „Caches row views”, „Uses View Binding” și „static: no Activity leak” (05 p.25).
- `NoteAdapter extends RecyclerView.Adapter<NoteViewHolder>` definește `onCreateViewHolder()` (inflate prin ItemNoteBinding), `onBindViewHolder()` (`h.bind(notes.get(pos))`) și `getItemCount()` (`notes.size()`) (05 p.26). `onCreateViewHolder` e apelat doar de câteva ori, pe când `onBindViewHolder` la fiecare apariție a unui rând, iar rândurile reciclate se întorc la binding (05 p.27).
- În Activity se setează LayoutManager-ul și adaptorul: `binding.list.setLayoutManager(new LinearLayoutManager(this));` și `binding.list.setAdapter(new NoteAdapter(notes));` (05 p.28).
- Click-urile pe rând se expun printr-o interfață `OnNoteClick { void onClick(Note note); }`, se înregistrează în `bind()` pe `b.getRoot()` și se decid în Activity (de exemplu `openDetail(note.getId())`) (05 p.29).
- `notifyDataSetChanged()` reface legarea tuturor rândurilor, fără animații și cu pierdere a fluidității scrollului; `ListAdapter` + `DiffUtil` calculează diferența, animă modificările și se actualizează cu `submitList(newList)` (05 p.30).
- `DiffUtil.ItemCallback<Note>` definește `areItemsTheSame()` (compară id-urile) și `areContentsTheSame()` (folosește `equals()`); `NoteAdapter extends ListAdapter<Note, NoteViewHolder>` primește DIFF în constructor (05 p.31).
- Cele trei LayoutManager-e: LinearLayoutManager (vertical sau orizontal), GridLayoutManager (coloane fixe) și StaggeredGridLayoutManager (înălțimi variabile), cu apelurile `new LinearLayoutManager(this)`, `new GridLayoutManager(this, 2)` și `new StaggeredGridLayoutManager(2, StaggeredGridLayoutManager.VERTICAL)` (05 p.32–33).
- Finisări ale listei: `DividerItemDecoration` pentru separatori, `ItemTouchHelper` pentru swipe-to-delete, mesaj pentru starea goală și `?attr/selectableItemBackground` pentru feedback ripple (05 p.34); exemplul de swipe folosește `ItemTouchHelper.LEFT \| ItemTouchHelper.RIGHT`, `onMove()` care returnează false și `onSwiped()` care apelează `deleteAt(h.getBindingAdapterPosition())` (05 p.35).
- Key takeaways din slide: rândurile se reciclează, se creează rar și se leagă des, trebuie setat mereu un LayoutManager, click-urile vin prin callback-uri, iar ListAdapter + DiffUtil e calea recomandată pentru actualizări (05 p.36).

### Cazuri (când se aplică ce)

- Pentru un rând cu o singură linie de text: ArrayAdapter cu `android.R.layout.simple_list_item_1` (05 p.7, p.11). Pentru două texte: SimpleAdapter cu `simple_list_item_2` și mapări `from`/`to` (05 p.7, p.12–13).
- Pentru rânduri cu imagine și layout propriu: BaseAdapter + ViewHolder, cu `element_lista.xml` și `getView()` (05 p.15–17).
- Când datele se schimbă: `notifyDataSetChanged()` relege tot; ListAdapter + DiffUtil calculează diferența și animă schimbările (05 p.8, p.30–31).
- Când ai multe itemi și vrei performanță: RecyclerView reciclează rândurile; slide-ul compară 1000 de view-uri în ScrollView cu ~12 view-uri (05 p.20–21).
- Când lista e verticală, cu coloane fixe sau cu înălțimi variabile: LinearLayoutManager, GridLayoutManager, respectiv StaggeredGridLayoutManager (05 p.32–33).
- Când vrei ca Activity să decidă ce se întâmplă la click: adaptorul expune interfața `OnNoteClick`, iar Activity primește obiectul `Note` (05 p.29).
- Când vrei swipe-to-delete, separatori, stare goală sau ripple: ItemTouchHelper, DividerItemDecoration, mesaj în layout și atributul `selectableItemBackground` (05 p.34–35).

### Formule sau cod

Conectarea și alegerea adaptorului:

| Comandă / cod / formulă / idee / principiu | Ce este și ce face | Exemple | Variante / flags / cazuri | Teorie (sursă) |
|---|---|---|---|---|
| `lv.setAdapter(adapter);` | Conectează adaptorul la listă (05 p.8) | `ArrayAdapter<String> adapter = new ArrayAdapter<>(this, android.R.layout.simple_list_item_1, countries);` (05 p.11) | ListView, GridView, Spinner, AutoCompleteTextView (05 p.4) | 05 p.4, p.8, p.11 |
| `adapter.notifyDataSetChanged();` | Reîmprospătează rândurile după schimbarea datelor (05 p.8) | Comentariul din slide: „Refresh the rows after the data changes” (05 p.8) | Alternativa ListAdapter + DiffUtil animă și nu reface totul (05 p.30) | 05 p.8, p.30 |
| `ArrayAdapter` / `SimpleAdapter` / `BaseAdapter + ViewHolder` | Alegerea adaptorului în funcție de rând (05 p.9) | `toString()` pentru ArrayAdapter; `from`/`to` pentru SimpleAdapter; `getView()` pentru BaseAdapter | O linie / mai multe texte / layout custom și imagini (05 p.9) | 05 p.9 |
| `String[] from = {NAME, POPULATION}; int[] to = {android.R.id.text1, android.R.id.text2};` | Potrivește cheile hărții cu id-urile de view după poziție (05 p.13) | `new SimpleAdapter(this, data, android.R.layout.simple_list_item_2, from, to)` | Populația e convertită la String în map (05 p.12) | 05 p.12–13 |
| `getCount()` / `getItem(int)` / `getItemId(int)` / `getView(int, View, ViewGroup)` | Cele patru metode obligatorii ale BaseAdapter (05 p.14) | `return countries.size();`, `return countries.get(position);`, `return position;` | `getView()` inflatează sau refolosește rândul | 05 p.14 |
| `convertView == null` + `setTag(holder)` / `getTag()` | Refolosirea rândului și păstrarea referințelor la view-uri (05 p.17–18) | `layoutInflater.inflate(R.layout.element_lista, parent, false)` (05 p.17) | Fără refolosire: findViewById repetat la fiecare rând [inferat] | 05 p.17–18 |

RecyclerView:

| Comandă / cod / formulă / idee / principiu | Ce este și ce face | Exemple | Variante / flags / cazuri | Teorie (sursă) |
|---|---|---|---|---|
| `onCreateViewHolder(...)` / `onBindViewHolder(...)` / `getItemCount()` | Metodele Adapter-ului: creare, legare date, număr de itemi (05 p.26–27) | `new NoteViewHolder(ItemNoteBinding.inflate(LayoutInflater.from(parent.getContext()), parent, false))` (05 p.26) | onCreate rar, onBind la fiecare apariție a rândului (05 p.27) | 05 p.26–27 |
| `static class NoteViewHolder extends RecyclerView.ViewHolder` | Ține view-urile rândului, folosește View Binding și nu reține Activity-ul (05 p.25) | `void bind(Note note) { b.title.setText(note.getTitle()); b.date.setText(note.getDate()); }` | `static: no Activity leak` [exact] (05 p.25) | 05 p.25 |
| `binding.list.setLayoutManager(new LinearLayoutManager(this));` | Setează containerul care aranjează rândurile (05 p.28) | `binding.list.setAdapter(new NoteAdapter(notes));` (05 p.28) | `GridLayoutManager(this, 2)`; `StaggeredGridLayoutManager(2, ...VERTICAL)` (05 p.33) | 05 p.28, p.32–33 |
| `public interface OnNoteClick { void onClick(Note note); }` | Callback prin care adaptorul anunță click-ul, iar Activity decide (05 p.29) | `b.getRoot().setOnClickListener(v -> listener.onClick(note));` | Alternativă fără callback: logica în ViewHolder [inferat] | 05 p.29 |
| `notifyDataSetChanged()` vs `submitList(newList)` | Refacere completă față de calculul diferenței cu animații (05 p.30) | `ListAdapter<Note, NoteViewHolder>` cu `super(DIFF)` (05 p.31) | `areItemsTheSame()` compară id-urile, `areContentsTheSame()` folosește `equals()` | 05 p.30–31 |
| `ItemTouchHelper.SimpleCallback(0, ItemTouchHelper.LEFT \| ItemTouchHelper.RIGHT)` | Activează swipe-to-delete pe RecyclerView (05 p.35) | `onSwiped()` → `deleteAt(h.getBindingAdapterPosition());` | `onMove()` returnează false în exemplu | 05 p.34–35 |

Exemplu lucrat (pas cu pas, din material):

1. Se definește modelul `Note` cu `id`, `title`, `date`, getters și `equals()` (05 p.24) și layoutul rândului `item_note.xml` cu TextView-urile `title` și `date` (05 p.23).
2. Se scrie `NoteViewHolder` care extinde `RecyclerView.ViewHolder`, ține `ItemNoteBinding` și în `bind(Note)` setează titlul și data (05 p.25).
3. Se scrie `NoteAdapter extends RecyclerView.Adapter<NoteViewHolder>` cu `onCreateViewHolder`, `onBindViewHolder` și `getItemCount()` (05 p.26); la prima creare se inflatează bindingul, la fiecare apariție se apelează `h.bind(notes.get(pos))` (05 p.26–27).
4. În Activity se setează `LinearLayoutManager` și adaptorul pe `binding.list` (05 p.28), iar pentru click-uri se adaugă interfața `OnNoteClick`, ascultătorul din `bind()` și decizia în Activity (05 p.29).
5. Pentru actualizări se preferă `ListAdapter` cu `DiffUtil`: `areItemsTheSame()` compară id-urile, `areContentsTheSame()` compară obiectele prin `equals()`, iar lista nouă intră prin `submitList(newList)` (05 p.30–31).

Rezultat: o listă de note cu rânduri reciclate, legate prin View Binding, cu LayoutManager setat, cu click-uri trimise către Activity prin callback și cu actualizări prin DiffUtil; ordinea pașilor e [inferat] din slide-urile 05 p.23–31, care prezintă separat fiecare piesă.

### Capcane

- Concepție greșită: `notifyDataSetChanged()` animă modificările → Corect: slide-ul îi atribuie „Rebinds everything”, „No animations” și pierderea fluidității; animațiile vin de la ListAdapter + DiffUtil (05 p.30).
- Concepție greșită: `areItemsTheSame()` compară conținutul rândului → Corect: ea compară identitatea, aici `a.getId() == b.getId()`, pe când conținutul e comparat de `areContentsTheSame()` prin `equals()` (05 p.31).
- Concepție greșită: RecyclerView-ul aranjează singur rândurile fără configurare → Corect: în Activity se setează explicit un LayoutManager (05 p.28); slide-ul p.36 scrie „Always set a LayoutManager”.
- Concepție greșită: `onCreateViewHolder()` rulează la fiecare scroll → Corect: slide-ul îl descrie ca „Only a few times”, pe când `onBindViewHolder()` e „Every time a row appears” (05 p.27).
- Concepție greșită: ViewHolder-ul din RecyclerView poate fi non-static fără consecințe → Corect: slide-ul marchează „static: no Activity leak” (05 p.25).
- Concepție greșită: `SimpleAdapter` primește direct obiecte `Country` → Corect: ele se convertesc întâi în `List<Map<String, String>>`, iar cheile se potrivesc cu view IDs prin `from` și `to` (05 p.12–13).
- Concepție greșită: `ArrayAdapter<Country>` afișează toate câmpurile obiectului → Corect: afișează rezultatul lui `toString()` (05 p.10–11).
- Concepție greșită: 1000 de itemi înseamnă 1000 de view-uri și în RecyclerView → Corect: slide-ul arată ~12 view-uri cu RecyclerView, față de 1000 în ScrollView (05 p.20).

### Ce trebuie să știi

- Adaptorul leagă sursa de date de view-uri și se conectează cu `setAdapter()`; `notifyDataSetChanged()` e calea simplă de reîmprospătare (05 p.5–8).
- ArrayAdapter pentru o linie, SimpleAdapter pentru mai multe valori text, BaseAdapter + ViewHolder pentru rânduri custom (05 p.9).
- BaseAdapter cere `getCount()`, `getItem()`, `getItemId()` și `getView()`; ViewHolder-ul reduce findViewById-urile prin `setTag()` / `getTag()` (05 p.14, p.17–18).
- RecyclerView = container + Adapter + ViewHolder + LayoutManager; rândurile ies de pe ecran se reciclează (05 p.20–22).
- `onCreateViewHolder()` e rar, `onBindViewHolder()` e des; click-urile se trimit prin interfață către Activity (05 p.26–29).
- `ListAdapter` + `DiffUtil` și `submitList()` înlocuiesc refacerea completă; `areItemsTheSame()` compară id-ul, `areContentsTheSame()` conținutul (05 p.30–31).
- LayoutManager-ele disponibile: Linear, Grid, Staggered (05 p.32–33); separatori, swipe, stare goală și ripple sunt finisări ale listei (05 p.34–35).

### Verifică-te

- Cum se alege între ArrayAdapter, SimpleAdapter și BaseAdapter + ViewHolder pentru un rând de listă?
- Ce se întâmplă cu un rând de RecyclerView când iese de pe ecran și ce metodă e apelată când revine?
- Ce diferență face ListAdapter + DiffUtil față de `notifyDataSetChanged()` și ce compară cele două metode ale callback-ului?

## 13. Operații asincrone

### Explicație pentru un începător

Firul principal (main thread) face aproape tot ce vede utilizatorul: primește atingeri și taste, rulează callback-uri precum `onClick` și `onCreate`, și măsoară, aranjează și desenează fiecare cadru (06 p.5). La 60 Hz, un cadru are 16 ms, iar blocarea firului principal timp de ~5 s conduce la dialogul ANR (Application Not Responding) (06 p.6, p.8). Munca grea — rețeaua, baza de date, fișierele și calculele lungi — se mută pe un fir de fundal, iar rezultatul se întoarce pe firul principal pentru a actualiza interfața (06 p.10, p.12, p.15). Un executor cu pool de thread-uri evită crearea nelimitată de thread-uri, Handler-ul și Looper-ul formează bucla de mesaje de pe firul principal, iar WorkManager e unealta pentru muncă garantată, care supraviețuiește ieșirii din aplicație (06 p.14–15, p.18, p.22). AsyncTask e prezentată ca „obsolete” în material, deși slides-urile următoare îi explică metodele (06 p.27–34).

### Idei-cheie

- Firul principal procesează inputul (touch, taste), callback-urile (`onClick`, `onCreate`) și desenarea cadrului (measure, layout, draw), iar secvența „Repeats ~60–120 times per second” [exact] (06 p.5).
- Două numere de memorat: 16 ms per cadru la 60 Hz și „blocked → ANR dialog” [exact] la 5 s (06 p.6). Când firul e blocat, utilizatorul vede interfața înghețată, apoi dialogul „App isn’t responding”, cu opțiunile Close app / Wait (06 p.7).
- „Application Not Responding” [exact] e definit în slide prin două condiții: în prim-plan, aplicația nu răspunde la un eveniment de input sau la un BroadcastReceiver în 5 secunde; fără activitate în prim-plan, BroadcastReceiver-ul nu termină execuția într-un timp considerabil (06 p.8).
- Cauze diagnosticate pentru ANR: operații I/O lente pe firul principal, calcul lung pe firul principal, apel binder sincron către alt proces care întârzie, așteptarea unui bloc synchronized deținut de alt thread și deadlock-ul cu alt thread, în același proces sau prin binder (06 p.9).
- Pe firul principal: atingerea view-urilor, afișarea dialogurilor și toast-urilor, lucru scurt și rapid. Pe firul de fundal: rețeaua (obligatoriu), baza de date și fișierele, calculele grele (06 p.10).
- Un `new Thread(() -> ...).start()` e simplu de scris, dar pornește un thread nou de fiecare dată și nu are conștiință de ciclu de viață; codul exemplu face `download(url)` pe worker și revine cu `runOnUiThread(() -> resultText.setText(data))` (06 p.13).
- Problemele thread-urilor brute și remediile din slide: creare nelimitată → Executors / thread pools; greu de anulat → `Future` / `ExecutorService.shutdownNow()`; scurgeri de memorie (lambda ține Activity) → ViewModel / WeakReference; rotație cu rezultat pentru o activitate moartă → ViewModel (06 p.14).
- Exemplul cu pool: `Executors.newFixedThreadPool(4)` pentru IO, `new Handler(Looper.getMainLooper())` pentru revenire, `dao.getAllSync()` pe worker și `adapter.submitList(notes)` prin `main.post(...)` (06 p.15). Drumul dus-întors e: main thread trimite sarcina → pool-ul o rulează → datele sunt gata → main thread actualizează UI-ul, iar `postValue()` face ultimul salt (06 p.16).
- Bucla de mesaje: `Handler.post()` adaugă un Runnable în MessageQueue, Looper-ul ia următoarea sarcină, iar `run()` se execută pe firul Looper-ului (06 p.18). Metodele listate: `post()`, `dispatchMessage()`, `sendMessage()`, `obtainMessage()`, `handleMessage()` și `getMainLooper()`, cu precizarea că `sendMessage()` pune mesajul la coada firului pe care a fost creat Handler-ul, iar `obtainMessage()` ia un Message din pool-ul global (06 p.19).
- Pentru sarcină repetată, exemplul cu `postDelayed(this, 1000)` se pornește în `onStart()` și se oprește în `onStop()` prin `handler.removeCallbacks(tick)` (06 p.20).
- WorkManager: „Guaranteed”, „Survives app exit & reboot” [exact], constraint-uri de rețea, încărcare și baterie, retry cu backoff, one-time sau periodic cu minim 15 minute (06 p.22).
- `SyncWorker extends Worker` are `doWork()` deja pe un fir de fundal; codul exemplu apelează `uploadNotes()`, returnează `Result.success()` sau `Result.retry()` când prinde `IOException` (06 p.23).
- Programarea unui periodic: `Constraints.Builder()` cu `setRequiredNetworkType(NetworkType.CONNECTED)` și `setRequiresBatteryNotLow(true)`, `PeriodicWorkRequest.Builder(SyncWorker.class, 12, TimeUnit.HOURS)` și `enqueueUniquePeriodicWork("sync", ExistingPeriodicWorkPolicy.KEEP, sync)` (06 p.24).
- Tabelul de selecție: firul principal pentru view-uri și logică scurtă; ExecutorService pentru lucru scurt cât timp ecranul e deschis; WorkManager când munca trebuie terminată; foreground service pentru muncă vizibilă și continuă (muzică, navigare); AlarmManager pentru alarme la timp exact și remindere din calendar (06 p.26).
- AsyncTask e etichetată „obsolete” (06 p.27): clasă abstractă `AsyncTask<paramsType, progressType, resultType>` cu `doInBackground`, `onProgressUpdate`, `onPostExecute`, `onPreExecute`, apel `execute(params)` și restricția „Does not accept primitives, only object type values” [exact] (06 p.27).
- Ordinea metodelor AsyncTask: pe UI thread `onPreExecute()` (1), `onProgressUpdate()` (4), `onPostExecute()` (5); pe firul secundar `doInBackground()` (2), care apelează `publishProgress()` (3) (06 p.29). `onPreExecute()` inițializează ce e necesar pentru afișarea progresului și e chemată o dată înainte de `doInBackground()` (06 p.31).
- `doInBackground()` primește un număr variabil de parametri (un array de String), e apelată cu parametrii trimiși de pe UI thread prin `execute` și returnează un obiect de tipul al treilea parametru generic (06 p.32). `onPostExecute()` rulează pe UI thread și primește rezultatul lui `doInBackground()`; `onProgressUpdate()` rulează tot pe UI thread și primește valorile trimise de `publishProgress()` (06 p.33–34).
- Key takeaways: „Never block the main thread” [exact], view-urile doar pe firul principal, un singur pool de thread-uri, Handler-ul postează pe un Looper, iar WorkManager e pentru muncă garantată (06 p.35).

### Cazuri (când se aplică ce)

- Când interfața îngheață la un apel de rețea sau la un calcul lung, cauza e munca făcută pe firul principal; slide-ul cere mutarea rețelei, a bazei de date, a fișierelor și a calculelor grele pe fundal (06 p.9–10).
- Când ai o sarcină scurtă cât timp ecranul e deschis: ExecutorService; când munca trebuie să se termine și după închidere: WorkManager; muzica și navigarea: foreground service; alarme exacte: AlarmManager (06 p.26).
- Când ai nevoie de câteva sarcini IO și vrei să controlezi revenirea pe UI: `io.execute(...)` cu `main.post(...)`; exemplul folosește `submitList` pentru listă (06 p.15).
- Când vrei să rulezi aceeași sarcină la fiecare secundă: `handler.postDelayed(tick, 1000)` cu `removeCallbacks(tick)` în `onStop()` (06 p.20).
- Când sarcina cere rețea, baterie ne-goală sau retry: `Constraints.Builder()` și `Result.retry()` în `doWork()` (06 p.22–24).
- Când ai de afișat progresul unei sarcini vechi de tip AsyncTask: `publishProgress()` din `doInBackground()` și `onProgressUpdate()` pe UI thread, deși cursul marchează clasa ca obsolete (06 p.27, p.29, p.34).
- Când vrei doar un thread simplu pentru o singură operație: `new Thread(...)` cu `runOnUiThread(...)`; când apar rotația și scurgerile de memorie, slide-ul recomandă ViewModel (06 p.13–14).

### Formule sau cod

Firul principal, thread pool și bucla de mesaje:

| Comandă / cod / formulă / idee / principiu | Ce este și ce face | Exemple | Variante / flags / cazuri | Teorie (sursă) |
|---|---|---|---|---|
| `16 ms` / `5 s` | Bugetul unui cadru la 60 Hz, respectiv pragul de blocare care duce la ANR (06 p.6) | „blocked → ANR dialog” [exact] (06 p.6) | Secvența vizibilă: smooth → frozen → ANR (06 p.7) | 06 p.6–8 |
| `runOnUiThread(() -> resultText.setText(data));` | Revenirea pe firul principal după munca făcută pe un Thread (06 p.13) | `new Thread(() -> { String data = download(url); ... }).start();` | Simplu de scris, thread nou de fiecare dată, fără lifecycle awareness | 06 p.13 |
| `Executors.newFixedThreadPool(4)` | Pool de thread-uri pentru sarcini IO, în loc de thread-uri nelimitate (06 p.14–15) | `io.execute(() -> { List<Note> notes = dao.getAllSync(); ... });` | `Future` / `ExecutorService.shutdownNow()` pentru anulare (06 p.14) | 06 p.14–15 |
| `new Handler(Looper.getMainLooper())` + `main.post(...)` | Trimite înapoi pe firul principal codul de actualizare a UI (06 p.15) | `main.post(() -> adapter.submitList(notes));` | `postValue()` face ultimul salt după date (06 p.16) | 06 p.15–16 |
| `Handler.post()` → `MessageQueue` → `Looper` → `run()` | Bucla de mesaje: Runnable-ul intră în coadă, Looper-ul îl ia și îl rulează pe firul său (06 p.18) | `getMainLooper()` returnează Looper-ul firului principal (06 p.19) | `sendMessage()`, `obtainMessage()`, `handleMessage()`, `dispatchMessage()` | 06 p.18–19 |
| `handler.postDelayed(tick, 1000)` / `handler.removeCallbacks(tick)` | Repetă sarcina și apoi oprește callback-urile (06 p.20) | Pornire în `onStart()`, oprire în `onStop()` | Fără remove, sarcina rămâne programată [inferat] | 06 p.20 |

WorkManager și selecția uneltei:

| Comandă / cod / formulă / idee / principiu | Ce este și ce face | Exemple | Variante / flags / cazuri | Teorie (sursă) |
|---|---|---|---|---|
| `Result.success()` / `Result.retry()` | Rezultatele returnate de `doWork()` (06 p.23) | `uploadNotes();` în `try`, `Result.retry()` în `catch (IOException e)` | `doWork()` e deja pe background thread | 06 p.23 |
| `setRequiredNetworkType(NetworkType.CONNECTED)` / `setRequiresBatteryNotLow(true)` | Constraint-uri ale sarcinii (06 p.22, p.24) | `new Constraints.Builder()...build()` | Constraint-urile listate: network, charging, battery (06 p.22) | 06 p.22, p.24 |
| `new PeriodicWorkRequest.Builder(SyncWorker.class, 12, TimeUnit.HOURS)` | Sarcină periodică la 12 ore, cu minimum 15 minute (06 p.22, p.24) | `enqueueUniquePeriodicWork("sync", ExistingPeriodicWorkPolicy.KEEP, sync)` | Varianta one-time există ca tip de lucru (06 p.22) | 06 p.22, p.24 |
| Main thread / ExecutorService / WorkManager / Foreground service / AlarmManager | Tabelul de alegere a uneltei (06 p.26) | „Must finish, even after app exit” pentru WorkManager | Muzică și navigare → foreground service; alarme exacte → AlarmManager | 06 p.26 |

AsyncTask (marcată obsolete):

| Comandă / cod / formulă / idee / principiu | Ce este și ce face | Exemple | Variante / flags / cazuri | Teorie (sursă) |
|---|---|---|---|---|
| `AsyncTask<paramsType, progressType, resultType>` | Clasă abstractă cu trei tipuri generice (06 p.27) | `class HeavyTask extends AsyncTask<String, Double, Bitmap>` (06 p.30) | „Does not accept primitives, only object type values” [exact] | 06 p.27, p.30 |
| `execute(params)` | Apelul care pornește sarcina (06 p.27) | Parametrii ajung în `doInBackground(String... params)` (06 p.32) | Un număr variabil de argumente, sub formă de array | 06 p.27, p.32 |
| `onPreExecute()` → `doInBackground()` → `onProgressUpdate()` → `onPostExecute()` | Ordinea celor cinci pași numerotați din slide (06 p.29) | UI thread: 1, 4, 5; secondary thread: 2, 3 | `publishProgress()` e pasul 3, pe firul secundar | 06 p.27–29 |
| `doInBackground(String... params)` | Prelucrare grea, asincronă, cu rezultat de tipul al treilea generic (06 p.28, p.32) | `return null;` în scheletul de cod de la p.30 | Tipul de intrare e primul generic, cel de ieșire al treilea | 06 p.30, p.32 |
| `onProgressUpdate(Double... values)` / `onPostExecute(Bitmap bitmap)` | Afișează progresul, respectiv procesează rezultatul, ambele pe UI thread (06 p.33–34) | `//displaying the progress` și `//processing the result` în codul slide-ului | Valorile pentru progress vin de la `publishProgress()` | 06 p.33–34 |

Exemplu lucrat (pas cu pas, din material):

1. Utilizatorul apasă „Load”, iar firul principal trimite sarcina; interfața continuă să deseneze cadre cât timp munca rulează pe firul de fundal (06 p.12).
2. Se creează `private final ExecutorService io = Executors.newFixedThreadPool(4);` și `private final Handler main = new Handler(Looper.getMainLooper());` (06 p.15).
3. În `loadNotes()`, `io.execute(() -> { List<Note> notes = dao.getAllSync(); main.post(() -> adapter.submitList(notes)); });` rulează citirea pe worker și trimite actualizarea pe firul principal (06 p.15).
4. Dacă sarcina e repetabilă, se folosește Handler-ul cu `postDelayed(this, 1000)`, iar în `onStop()` se apelează `handler.removeCallbacks(tick)` (06 p.20).
5. Dacă munca trebuie garantată, se definește `SyncWorker` cu `doWork()`, se construiesc constraint-urile și `PeriodicWorkRequest`-ul de 12 ore, apoi se programează cu `enqueueUniquePeriodicWork(..., KEEP, ...)` (06 p.23–24).

Rezultat: datele obținute pe firul de fundal ajung în adapter pe firul principal, fără blocarea desenului cadrului; un ceas poate rula prin postDelayed, iar sincronizarea poate continua după închiderea aplicației prin WorkManager. Legătura dintre cele trei părți e [inferat] din slide-urile 06 p.12–24, care le prezintă ca soluții pentru contexte diferite.

### Capcane

- Concepție greșită: `setText()` poate fi apelat direct de pe un fir de fundal → Corect: exemplul revine prin `runOnUiThread(...)` sau `main.post(...)`, iar slide-ul cere „Views only on main thread” (06 p.13, p.15, p.35).
- Concepție greșită: un Thread nou per sarcină e gratuit → Corect: slide-ul arată „Threads are expensive” și recomandă Executors / thread pools (06 p.14).
- Concepție greșită: ANR apare doar după mult timp, fără prag clar → Corect: materialul dă 5 secunde pentru input/BroadcastReceiver în prim-plan (06 p.6, p.8).
- Concepție greșită: `Handler.post()` rulează imediat pe firul apelant → Corect: Runnable-ul intră în MessageQueue, iar Looper-ul îl rulează pe firul său (06 p.18).
- Concepție greșită: WorkManager e doar un thread pool → Corect: el supraviețuiește ieșirii din aplicație și reboot-ului, are constraint-uri, retry cu backoff și lucru periodic cu minim 15 minute (06 p.22).
- Concepție greșită: `doWork()` din Worker trebuie să mute singur munca pe fundal → Corect: comentariul din slide spune „already on a background thread” (06 p.23).
- Concepție greșită: AsyncTask e unealta curentă recomandată → Corect: slide-ul o etichetează „obsolete” (06 p.27); regulile de mai sus sunt prezentate în material ca funcționare a clasei, nu ca recomandare (06 p.27–34).
- Concepție greșită: `publishProgress()` rulează pe UI thread → Corect: slide-ul îl plasează pe firul secundar, între `doInBackground()` și `onProgressUpdate()` (06 p.29).
- Concepție greșită: `postDelayed` se oprește singur când Activity-ul se oprește → Corect: exemplul apelează explicit `handler.removeCallbacks(tick)` în `onStop()` (06 p.20).

### Ce trebuie să știi

- Firul principal face input, callback-uri și desenarea cadrului: 16 ms la 60 Hz, ~60–120 cadre/s, iar 5 s blocate duc la ANR (06 p.5–8).
- Lucrul de rețea, baza de date, fișierele și calculele grele se fac pe fundal; view-urile se ating doar pe firul principal (06 p.10, p.35).
- Un Thread brut e simplu, dar nelimitat, greu de anulat și legat de ciclul de viață; ExecutorService, ViewModel și WeakReference sunt remediile listate (06 p.13–14).
- Handler + Looper + MessageQueue formează bucla de mesaje; `postDelayed` se oprește cu `removeCallbacks` (06 p.18–20).
- WorkManager oferă garantare, constraint-uri, retry și periodicitate cu minim 15 minute; `doWork()` e deja pe fundal (06 p.22–24).
- Alegerea uneltei depinde de context: main thread, ExecutorService, WorkManager, foreground service sau AlarmManager (06 p.26).
- AsyncTask e obsolete, dar materialul îi dă ordinea callback-urilor și restricția la tipuri obiect, nu primitive (06 p.27–34).

### Verifică-te

- Ce face firul principal de ce pragul de 5 secunde duce la dialogul ANR?
- De ce se folosește un ExecutorService în loc de câte un `new Thread(...)` pentru fiecare sarcină?
- Care sunt diferențele dintre WorkManager, foreground service și AlarmManager în tabelul de selecție de la 06 p.26?

## Recapitulare pe module

Surse: 01 = EN_DMA_01_intro, 02 = EN_DMA_02_basics (pagina din PDF).

1. (H2-8 · ciclul de viață al Activity) Activitatea (Activity) e în starea Resumed, iar utilizatorul apasă Back. Ce callback-uri (callbacks) se apelează, în ce ordine, și în ce stare ajunge activitatea la final?

2. (H2-1 · hardware și conectivitate) Ce rol au memoriile flash NOR și NAND din telefon, conform materialului?

3. (H2-4 · runtime și compilare) Două slide-uri din 01 leagă ART (Android Runtime) de versiuni Android diferite: „A short history” și „Programming model”. Ce afirmă fiecare despre ART, pe ce pagină se află, și ce poți stabili doar din aceste două pagini despre care afirmație e corectă?

4. (H2-9 · intenturi și comunicare) Codul de mai jos e dintr-o activitate. Ce tip de Intent (explicit sau implicit) creează, și ce face apelul finish()?

   ```java
   Intent intent = new Intent(this, DetailActivity.class);
   startActivity(intent);
   finish();
   ```

5. (H2-6 · permisiuni, features și sandbox) O aplicație are permisiunea CAMERA declarată în manifest. Ajunge asta ca aplicația să aibă acces la cameră?

6. (H2-3 · stiva Android și API level) Între bibliotecile native și runtime, pe de o parte, și kernelul Linux, pe de altă parte, stă un strat care prezintă camera, audio, grafica și senzorii ca interfețe. Cum se numește acest strat, și unde apar driverele concrete pentru aceleași componente?

7. (H2-10 · unelte de dezvoltare) În ce folder din SDK (Software Development Kit) se află adb, și în ce folder se află aapt?

8. (H2-2 · sisteme de operare și istoric) În captura de distribuție din aprilie 2025, rândul cu API level 30 are 77,4% în coloana „CUMULATIVE DISTRIBUTION”. Ce înseamnă exact acest procent?

9. (H2-11 · interfețe, layouturi și controale) Ce regulă de constrângeri are ConstraintLayout pentru fiecare view, ce se întâmplă când regula nu e respectată și de ce se recomandă o ierarhie plată?

10. (H2-12 · adaptoare și liste) Care e diferența dintre `onCreateViewHolder()` și `onBindViewHolder()` în RecyclerView, și ce rol are ViewHolder-ul în această schemă?

11. (H2-13 · operații asincrone) De ce nu trebuie blocat firul principal cu lucru greu și ce unealtă se alege când munca trebuie să se termine chiar dacă aplicația a fost închisă?

### Răspunsuri recapitulare

1. Callback-urile sunt onPause(), apoi onStop(), apoi onDestroy(), iar activitatea ajunge în Destroyed. Sursa: 02 p.33 (scenariul Press Back: pause, stop, destroy). Același traseu se vede pe diagrama 02 p.30: Resumed → Paused (onPause) → Stopped (onStop) → Destroyed (onDestroy). Stopped ajunge în Destroyed doar prin onDestroy (02 p.30).

2. NOR se citește rapid și e folosit pentru execuția codului. NAND are cost mic și e folosit pentru stocarea datelor. Sursa: 01 p.19.

3. CONFLICT, fără alegere. 01 p.37 („A short history”, timeline-ul): 2014, Lollipop, „Material Design, ART”, deci ART asociat cu Lollipop. 01 p.47 („Programming model”): ART, „The current execution Android environment”, cu „Starting with Android 4.4”. Cele două pagini nu se reconciliază, iar din ele nu rezultă care afirmație e corectă. Pentru examen, rămâne de verificat dintr-o altă sursă.

4. Intent-ul e explicit, pentru că numește clasa țintă (DetailActivity.class), deci ecranul e fix și din aplicația ta. Explicit înseamnă că se numește clasa, iar implicit înseamnă că se numește acțiunea (02 p.36). finish() închide ecranul curent. Sursa: 02 p.37 (codul explicit) și 02 p.36 (definiția).

5. Nu. Declararea în manifest (uses-permission, 02 p.13) este o cerere. Resursa protejată cere permisiunea declarată și acordată („Declared & granted”, 02 p.12). Acordarea e pasul 4 din fluxul de la 02 p.17, care cere utilizatorului acordul la execuție, dacă permisiunea e de tip runtime. Că CAMERA e runtime nu e scris în slide-uri (din afara materialelor).

6. Stratul de abstractizare hardware (Hardware Abstraction Layer, HAL), care prezintă camera, audio, grafica și senzorii ca interfețe (01 p.41–42). Driverele concrete (Camera Driver, Audio Driver, Display Driver) apar în Linux kernel (01 p.43–44), dar 01 p.28–29 le arată ca strat separat sub kernel. CONFLICT, nerezolvat.

7. adb se află în sdk/platform-tools/. aapt se află în sdk/build-tools/, în subfolderul versiunii instalate, alături de dx și zipalign. Sursa: 01 p.55.

8. 77,4% dintre dispozitivele din captură au API level 30 sau mai nou [inferat], nu exact 30, pentru că a treia coloană (CUMULATIVE DISTRIBUTION) e cumulativă. Captura e un instantaneu („Last updated: April 1, 2025”), nu cifre curente. Sursa: 01 p.36.

9. Fiecare view din ConstraintLayout are nevoie de cel puțin o constrângere orizontală și una verticală („≥ 1 horizontal + 1 vertical constraint per view”); fără ele, „View jumps to top-left at runtime” [exact] (04 p.5). Ierarhia plată e recomandată pentru că „Fewer levels → faster measure & draw” [exact], exemplul fiind trei niveluri LinearLayout înlocuite cu un nivel ConstraintLayout (04 p.8).

10. `onCreateViewHolder()` creează view-urile pentru un rând, pe când `onBindViewHolder()` pune datele într-un rând de fiecare dată când acesta apare: „onCreateViewHolder — Only a few times”, „onBindViewHolder — Every time a row appears” (05 p.27). ViewHolder-ul ține referințele la view-urile unui rând (de exemplu `ItemNoteBinding`), iar `static` evită scurgerea activității (05 p.25).

11. Firul principal desenează cadrele, procesează inputul și rulează callback-urile, la ~60–120 cadre pe secundă, deci o blocare de ~5 s duce la dialogul ANR (06 p.5–8); pe el se fac doar atingerea view-urilor, dialogurile, toast-urile și munca scurtă, pe când rețeaua, baza de date, fișierele și calculele grele merg pe fundal (06 p.10). Pentru muncă ce trebuie să se termine după închiderea aplicației se alege WorkManager: „Must finish, even after app exit”, iar slide-ul îl descrie ca „Survives app exit & reboot” [exact] (06 p.22, p.26).
