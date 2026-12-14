# Cheatsheet general · Dispozitive și aplicații mobile · Semestrul 1, 2026-2027
Generat: 2026-10-23 · Surse: F001, F002 (vezi `Surse si acoperire.md`).

Legendă: N1–N40 = unități din 28 septembrie - 4 octombrie (F001); M1–M46 = unități din 5-11 octombrie (F002). Fiecare unitate apare o singură dată, în categoria ei. Coloanele tabelului: unitate, ce este, ce face, exemple, variante și cazuri, teorie (sursă). Recapitularea de la final amestecă cardurile din ambele săptămâni.

Ordinea de studiu: vezi `README.md`. Cheatsheet-urile săptămânale: [28 sept - 4 oct](Pe%20saptamani/28%20septembrie%20-%204%20octombrie%20-%20cheatsheet.md) · [5-11 oct](Pe%20saptamani/5%20octombrie%20-%2011%20octombrie%20-%20cheatsheet.md).
Extindere 2026-11-17: P1–P22 (04, UI / layouturi / controale), R1–R20 (05, adaptoare și liste), T1–T18 (06, async și background work). Citările „04 p.N”, „05 p.N”, „06 p.N” se referă la pagina din fișierul PDF, nu la numărul tipărit pe slide.
Cheatsheet-urile săptămânale noi: [26 oct - 1 nov](Pe%20saptamani/26%20octombrie%20-%201%20noiembrie%20-%20cheatsheet.md) · [2-8 nov](Pe%20saptamani/2%20noiembrie%20-%208%20noiembrie%20-%20cheatsheet.md) · [9-15 nov](Pe%20saptamani/9%20noiembrie%20-%2015%20noiembrie%20-%20cheatsheet.md).

## Categorii

1. [Hardware și conectivitate](#hardware-și-conectivitate) (C1)
2. [Sisteme de operare și istoric](#sisteme-de-operare-și-istoric) (C2)
3. [Stiva Android, runtime și compilare](#stiva-android-runtime-și-compilare) (C3)
4. [Structura proiectului, build și manifest](#structura-proiectului-build-și-manifest) (C4)
5. [Permisiuni, features și sandbox](#permisiuni-features-și-sandbox) (C5)
6. [Componente și clasele de bază](#componente-și-clasele-de-bază) (C6)
7. [Ciclul de viață al Activity](#ciclul-de-viață-al-activity) (C7)
8. [Intenturi și comunicare](#intenturi-și-comunicare) (C8)
9. [Unelte de dezvoltare](#unelte-de-dezvoltare) (C9)
10. [Recapitulare](#recapitulare)
11. [UI, layouturi și controale (C10)](#c10--ui-layouturi-i-controale)
12. [Adaptoare și liste (C11)](#c11--adaptoare-i-liste)
13. [Async și background work (C12)](#c12--async-i-background-work)

## Hardware și conectivitate

**Mini-recapitulare**
- SoC (System on a Chip) integrează CPU, GPU și procesorul de comunicație (Communication Processor) pe același cip; RAM, memoria flash, ecranul, I/O, audio și SIM-ul sunt în afara lui (01 p.18, imagine).
- Ecranul are 1080 x 2340 px (rezoluție), ~432 ppi (pixels per inch, densitate) și raport 19,5:9; touchscreen-ul este rezistiv (apăsare pe straturi) sau capacitiv (senzori sub suprafață) (01 p.21–22).
- Rețelele wireless se împart în WPAN (arie mică: NFC, Bluetooth), WLAN (Wi-Fi) și WWAN (rețele celulare); din 1G până la 5G, debitul maxim crește și latența scade, până la < 1 ms (01 p.24–26).

| ID | Comandă / cod / idee | Ce face | Exemple | Variante / cazuri | Teorie (sursă) |
|---|---|---|---|---|---|
| N1 | Caracteristicile dispozitivului mobil (mobile device characteristics) | Grupează caracteristicile în cinci categorii: portabilitate, utilizabilitate (usability), performanță, comunicare, securitate. Fiecare grup impune o constrângere de proiectare, de exemplu portabilitatea cere autonomie și form factor mic [inferat]. | Portabilitate: form factor, autonomie, conectivitate. Performanță: CPU/GPU, RAM, accelerare AI. | Utilizabilitate: ușurința utilizării, I/O, accesibilitate. Comunicare: date, WiFi, Bluetooth/NFC. Securitate: autentificare (authentication), autorizare (authorization), confidențialitate (privacy). | 01 p.14 (grupările [exact]). |
| N2 | Procesorul de aplicații (application processor) | Procesor cu arhitectură RISC și consum redus. RISC și consumul redus susțin autonomia pe baterie [inferat]. | ARM sau Intel, 32/64 biți, ~2,7 GHz; cu unul, două, patru sau opt nuclee. | Contrast cu GPU: blocuri diferite pe același SoC (01 p.18). | 01 p.17 (specificațiile [exact]). |
| N3 | SoC (System on a Chip) | Cip care integrează CPU, GPU și procesorul de comunicație. Integrarea reduce spațiul și consumul față de componente separate [inferat]. | Chenarul SoC din diagramă conține doar Communication Processor, CPU și GPU. SIM-ul și antena sunt în afara chenarului. | În afara SoC: RAM, memoria flash, alimentarea, ecranul, I/O, audio, SIM. | 01 p.18 (imagine, citită); mecanismul [inferat]. |
| N4 | Memoria: RAM, flash NOR și NAND, card SD (memory types) | Oferă memorie de lucru (RAM) și memorie flash nevolatilă pentru cod și date [inferat]. | RAM până la 6 GB; NOR pentru codul care rulează; NAND pentru stocarea datelor; card SD ca memorie externă. | Contrast: NOR (citire rapidă) vs NAND (cost redus la stocare). Nevolatil înseamnă că datele rămân fără alimentare (din afara materialelor). | 01 p.19 (text extras) [exact]. |
| N5 | Ecranul: diagonală, rezoluție, densitate (screen specifications) | Diagonală de 6 inch (~87,6 cm²), rezoluție 1080 x 2340 px, densitate ~432 ppi, raport 19,5:9, 16M culori. ppi măsoară densitatea, nu numărul total de pixeli [inferat]. | Verificare [inferat]: √(1080² + 2340²) ≈ 2577 px; 2577 / 432 ≈ 5,97 inch, deci diagonala de 6 inch din slide. | Rezoluție = numărul total de pixeli [inferat]. Densitate = ppi. 2340 / 1080 ≈ 2,17, egal cu 19,5 / 9. | 01 p.21 (text extras) [exact pentru cifre]. |
| N6 | Tehnologiile de ecran: LCD TFT, LCD IPS, OLED, AMOLED (display technologies) | Tipul panoului care afișează imaginea. Slide-ul listează tehnologiile, dar nu le compară; mecanismul este din afara materialelor. | LCD TFT (Thin Film Transistor), LCD IPS, OLED (Organic Light Emitting Diode), AMOLED (Active-Matrix OLED). | Pe același rând slide-ul scrie „OLED … – Capacitive”, dar „capacitive” ține de touchscreen (N7), nu de panou [inferat]. Slide-ul scrie „In Place Switching” pentru IPS; forma uzuală este In-Plane Switching (din afara materialelor). | 01 p.21 (text extras). |
| N7 | Touchscreen rezistiv și capacitiv (resistive, capacitive touchscreen) | Touchscreen-ul este rezistiv sau capacitiv. Rezistiv: folia de poliester (clear polyester film) și sticla sunt separate de air gap and spacers, iar apăsarea le aduce în contact. Capacitiv: trasee de senzori (sensor traces) sub lentilă (lens and casing), deasupra LCD-ului. Principiul este [inferat] din etichete. | Imaginea din slide: la rezistiv apar folie și sticlă; la capacitiv apar trasee de senzori și LCD. | Principiul electric (câmp electric la atingere) este din afara materialelor. Contrast: apăsare pe straturi vs senzori sub suprafață [inferat]. | 01 p.21 (listă), 01 p.22 (imagine, citită). |
| N8 | Metode de input (input methods) | Modurile prin care utilizatorul introduce date sau se autentifică: tastatură virtuală, tastatură numerică, D-pad (mini-joystick), QWERTY, gesturi (gesture based), stylus. Tehnici: swiping, comenzi vocale, amprentă și recunoaștere facială. | Swiping (gesturi); comenzi vocale; amprenta (fingerprint) și recunoașterea facială (face recognition) pentru autentificare. | Slide-ul pune input și autentificare pe aceeași listă („Techniques”). Gesturile și stylus-ul depind de touchscreen [inferat]. | 01 p.23 (text extras) [exact pentru listă]. |
| N9 | Rețelele wireless: WPAN, WLAN, WWAN (wireless networks) | Clasifică rețelele după aria acoperită. WPAN: IR, Bluetooth, NFC, arie mică. WLAN: 802.11 a/b/g/n (Wi-Fi [inferat]); aria: 01 p.24 dă „Extended” pentru Wi-Fi; „rețea locală” (numele standard, din afara materialelor) e în conflict cu asta [CONFLICT]. WWAN: GSM (CSD, HCSD), GPRS, EDGE, UMTS (WCDMA), HSDPA/HSPA+, LTE, cdmaOne, CDMA2000, 5G. | NFC este WPAN; Wi-Fi este WLAN; LTE este WWAN. | Debit: WPAN 9,6 kbps – 3 Mbps; WLAN 1–300 Mbps; WWAN 8 kbps – 300 Mbps. Slide-ul Connectivity scrie Wi-Fi 802.11 a/b/g/n/ac, tabelul wireless doar a/b/g/n. | 01 p.24–25 [exact]. |
| N10 | Generațiile 1G–5G (cellular generations) | De la o generație la alta, debitul maxim crește și latența tipică scade (tabel [exact]). Explicația tehnică a fiecărei generații nu este în slide [inferat]. | 1G ~2,4 kbps, > 500 ms; 2G până la 64 kbps, ~300–500 ms; 2.5G GPRS 114 kbps, EDGE 384 kbps, ~200–400 ms; 3G 384 kbps–2 Mbps, ~100–200 ms; 3.5G/3.75G până la 42 Mbps, ~50–100 ms; 4G 100 Mbps–1 Gbps, ~30–50 ms; 5G până la 10 Gbps, < 1 ms. | Ce aduce fiecare: 1G voce analogică, fără date; 2G voce digitală, SMS; 2.5G date în pachete, MMS; 3G Mobile Internet, video calls; 3.5G/3.75G streaming; 4G all-IP, VoLTE, HD video, IoT; 5G IoT masiv, network slicing, AR/VR. | 01 p.26 (imagine, citită). |
| N40 | Tipurile de memorie flash: SLC, MLC, TLC (flash memory cell types) | Compară celulele flash după numărul de biți per celulă (SLC 1, MLC 2, TLC 3). Mai mulți biți înseamnă densitate mai mare și cost mai mic, dar mai puține cicluri P/E și timpi mai mari de citire, programare și ștergere (săgețile din slide, 01 p.20). | SLC: 100,000 cicluri P/E, citire 25 µs; MLC: 3,000 P/E, citire 50 µs; TLC: 1,000 P/E, citire ~75 µs. Programare: 200-300 µs, 600-900 µs, ~900-1350 µs. Ștergere: 1.5-2 ms, 3 ms, 4.5 ms (SLC, MLC, TLC). | Densitate și cost mic (TLC) vs performanță și anduranță mare (SLC). Explicația electrică (numărul de niveluri de tensiune) e din afara materialelor. | 01 p.20 (imagine, tabel citit). |

**Greșeli tipice**
- NOR este folosit pentru citire rapidă și execuția codului; stocarea ieftină a datelor este NAND (01 p.19).
- Rezoluția nu înseamnă densitate: 1080 x 2340 este numărul total de pixeli, iar ~432 ppi este densitatea pe inch (01 p.21).
- 5G nu este doar viteză: are debit de până la 10 Gbps, dar și latență < 1 ms, IoT masiv, network slicing și AR/VR (01 p.26, imagine).
- SoC nu include RAM și flash: în diagrama de la p.18 acestea sunt în afara chenarului (01 p.18, imagine).

## Sisteme de operare și istoric

**Mini-recapitulare**
- Sistemul de operare mobil (mobile operating system, OS) gestionează resursele hardware și software: memoria, procesele, I/O, rularea aplicațiilor, fișierele și interfața cu utilizatorul (01 p.28).
- Straturile, de jos în sus: hardware, drivere (drivers), nucleu (kernel), servicii de bază (Basic functions / Services, Telephony), interfața cu utilizatorul (User interface), apoi aplicațiile (01 p.28–29). Kernel-ul e sub servicii și sub aplicații, nu printre ele. CONFLICT (drivere, nerezolvat): 01 p.29 le pune ca strat separat, sub nucleu; 01 p.41–44 le pun în Linux Kernel.
- Istoric: Google a cumpărat Android în 2005, Open Handset Alliance a apărut în 2007, iar nucleul e Linux 2.6.x/3.x (01 p.31). Reperele din timeline: 2008 Android 1, 2014 Lollipop, 2021 Android 12, 2026 Android 17 (01 p.37).

| ID | Comandă / cod / idee | Ce face | Exemple | Variante / cazuri | Teorie (sursă) |
|---|---|---|---|---|---|
| N11 | Funcțiile sistemului de operare mobil | Gestionează resursele hardware și software: memoria, procesele, verificarea I/O, rularea aplicațiilor, fișierele și interfața cu utilizatorul (01 p.28). OS-ul e intermediarul între aplicații și hardware [inferat]. | Lista din slide include „File management” și „Check the user interface” (01 p.28). | OS vs aplicație: OS-ul gestionează resursele, iar aplicația le cere prin OS. Aplicația nu administrează direct memoria fizică [inferat]. | 01 p.28 |
| N12 | Arhitectura stratificată a OS-ului mobil | De jos în sus: Hardware, Drivers, Kernel, Basic functions / Services (cu Telephony), User interface (strat separat), apoi aplicațiile de sus: E-mail / Web messages, PIM, Other applications (01 p.29, imagine). Fiecare strat folosește stratul de sub el [inferat]. Driverele traduc comenzile kernel-ului în operații hardware [inferat]. | Telephony e în stratul de servicii de bază, nu în aplicații (01 p.29). | Kernel-ul e între drivere și serviciile de bază (01 p.29). Driverele sunt legate direct de hardware (01 p.29). CONFLICT (drivere, nerezolvat): 01 p.42–44 pun driverele în Linux Kernel. | 01 p.28–29 |
| N13 | Sisteme de operare mobile (lista din slide) | Enumeră OS-urile și producătorii: Android (Google), iOS (Apple), Tizen (Tizen Association), BlackBerry OS (BlackBerry/RIM), BREW (Qualcomm), Firefox OS (Mozilla), Bada (Samsung), Linux Mobile, Palm OS / Garnet OS (Palm), webOS (HP) (01 p.30). | Pentru întrebarea „ce OS are Apple?” răspunsul e iOS (01 p.30). Android și iOS apar ca serii separate în graficul de cotă (01 p.38). | Symbian (Nokia) și Windows Phone / Windows CE / Windows Mobile (Microsoft) sunt marcate „obsolete” (01 p.30). Sensul „nu mai e susținut” e din afara materialelor. | 01 p.30 |
| N14 | Istoricul Android | Google a cumpărat Android în 2005, Open Handset Alliance a apărut în 2007. Baza e kernel-ul Linux 2.6.x/3.x; aplicațiile sunt scrise în Java sau Kotlin, cu suport nativ (01 p.31). Baza Linux aduce gestionarea proceselor și a driverelor; stratul Java aduce portabilitatea aplicațiilor [inferat]. | Linux kernel e stratul de jos al stivei Android (01 p.41), sub aplicațiile Java sau Kotlin. | Kernel Linux (nivel de sistem) vs aplicații Java / Kotlin (nivel superior) (01 p.31). | 01 p.31; 01 p.41 |
| N15 | Timeline Android (2008–2026) | 2008: Android 1, primul telefon HTC Dream. 2014: Lollipop (Material Design, ART = Android Runtime, 01 p.47). 2021: Android 12 (Material You). 2026: Android 17, „Latest major release” în slide (01 p.37). | Material Design (2014) și Material You (2021) apar ca repere diferite; slide-ul nu explică diferența (01 p.37). Material You e succesorul Material Design (din afara materialelor). | CONFLICT (ART): 01 p.37 asociază ART cu Lollipop (2014); 01 p.47 scrie „Starting with Android 4.4”. Materialul nu le reconciliază, deci sunt notate ambele. Detalii în C3 (N20). | 01 p.37; 01 p.47 |
| N32 | Cota versiunilor Android, cumulativ (cumulative distribution) | Coloana „Cumulative distribution” din dialogul Android Studio, cu „Last updated: April 1, 2025” (01 p.36). Procentul de dispozitive cu acel nivel API sau mai nou [inferat]. Valori citite din captură: API 21 99,9%; API 26 97,4%; API 28 93,4%; API 30 77,4%; API 31 61,5%; API 33 48,7%; API 34 31,9%; API 35 4,5% (01 p.36). | Un minSdk 30 acoperă ~77,4% din dispozitivele din aprilie 2025 [inferat]. Snapshot-ul e vechi, nu cifra de azi (din afara materialelor). | Cumulativ (API X sau mai nou) vs distribuție pe o singură versiune [inferat]. Cu cât minSdk e mai mare, cu atât scade acoperirea [inferat]. | 01 p.36 (captură) |
| N33 | Noutățile Android 15 (versiunea V, API 35), pe categorii | Panoul „V” din captură grupează noutățile pe categorii: Camera and media, Connectivity, Developer productivity and tools, Graphics, Large screens and form factors, Performance and battery, Privacy, Security, User experience and system UI (01 p.36). Lista e tăiată în captură. | Privacy: „Expanded IntentFilter capabilities”, „Private space”, „Health Connect”. Security: „Integrate Credential Manager with autofill”, „Permission checks on content URIs”. Performance and battery: „ApplicationStartInfo API” (01 p.36). | „Expanded IntentFilter capabilities” ține de rutarea intent-urilor [inferat]. O funcție din Android 15 nu există pe versiuni mai vechi [inferat]. | 01 p.36 (captură, panou V) |
| N34 | Cota OS-urilor mobile, 2010–2026 (StatCounter) | Grafic cu trei serii: Android, iOS, Other / legacy OS. Valori aproximative citite din grafic: Android ~12% (2010), ~63% (2015), ~77% (2019), ~68% (2026); iOS ~22% (2010), ~33% (2026); Other / legacy ~67% (2010), ~15% (2015), sub ~2% din 2019 [inferat] (01 p.38). | Eticheta „2026” înseamnă august 2026, nu o medie pe an (nota de pe grafic, 01 p.38). | Cota Android crește până în 2019 și apoi scade ușor [inferat din curbe]. Other / legacy scade rapid între 2010 și 2019 (01 p.38). | 01 p.38 (grafic) |

**Greșeli tipice**
- API level nu e numele versiunii: API 35 nu e „Android 35”. În captura de la 01 p.36, rândul „V” are API level 35, iar numele versiunii e într-o coloană separată.
- Kernel nu e aplicație: kernel-ul e între drivere și serviciile de bază, sub aplicațiile de sus (01 p.29). Nu apare în lista de aplicații (E-mail, PIM, Other applications); User interface e un strat separat (01 p.29). CONFLICT (drivere, nerezolvat): 01 p.42–44 le pun în Linux Kernel.
- Graficul nu dă cifre exacte: valorile din N34 sunt citite din grafic și sunt aproximative (01 p.38). „2026” e august 2026, nu un an întreg.
- Captura de distribuție e un snapshot din aprilie 2025 (01 p.36). Nu o lua drept cifră curentă (din afara materialelor).

## Stiva Android, runtime și compilare

**Mini-recapitulare**
- Stiva Android (Android stack) are cinci straturi, de sus în jos: aplicații, Java API framework, ART și biblioteci native, HAL, nucleul Linux (Linux kernel). Nucleul e stratul de jos (01 p.41; 01 p.42, imagine). Lanțul apelurilor de la aplicație la nucleu e [inferat], diagramele nu au săgeți. CONFLICT (drivere, nerezolvat): 01 p.28–29 le arată ca strat separat sub kernel; 01 p.41–42 le pun în Linux kernel.
- Codul trece prin .java → javac → .class → dx → .dex → aapt → APK sau AAB (01 p.49, p.55). ART îl compilează AOT (compilare ahead-of-time, dex2oat → .elf) înainte de execuție. Dalvik VM folosea compilare JIT (just-in-time, dexopt → .odex) (01 p.47, p.51).
- Nivelul API (API level) e un număr per versiune: Android 13 = 33, Android 15 = 35, Android 17 = 37 (01 p.32–35, imagine). În build.gradle, minSdk, targetSdk și compileSdk se referă la aceste versiuni (02 p.9).

| ID | Comandă / cod / idee | Ce face | Exemple | Variante / cazuri | Teorie (sursă) |
|---|---|---|---|---|---|
| N16 | Nivel API (API level) | Număr care identifică o versiune de Android. Aplicația declară minSdk (versiunea minimă suportată), targetSdk (versiunea pe care ai testat) și compileSdk (API-urile împotriva cărora compilezi) (02 p.9). Că sistemul blochează instalarea sub minSdk e din afara materialelor. | Android 1.5 = 3; Android 4.0.x = 14, 15; Pie = 28; Android 10 = 29; Android 12 = 31/32; Android 13 = 33; Android 15 = 35; Android 17 = 37 (01 p.32–35, imagine) | Numele nu e numărul: Android 13 (Tiramisu) are API 33. Valoarea poate fi interval: Android 12 are 31/32 (01 p.34). | 01 p.32–35 (imagini, citite pe fiecare pagină; textul extras are coloanele amestecate); 02 p.9 |
| N17 | Native vs cross-platform | Native (Java sau Kotlin): acces complet la platformă și cea mai bună performanță. Cross-platform (Flutter, React Native): un singur cod pentru două sisteme de operare, dar cu un strat suplimentar de abstractizare (01 p.40). | Native: Java sau Kotlin. Cross-platform: Flutter, React Native. | Contrast: acces complet la platformă vs un singur cod. Stratul de abstractizare traduce codul comun în apeluri ale platformei, ceea ce costă performanță [inferat]. | 01 p.40 |
| N18 | Stiva Android | De sus în jos: Apps (aplicații de sistem și proprii); Java API framework (Activities, Views, Location); ART și biblioteci native (Runtime, SQLite, OpenGL, WebKit); Hardware abstraction (API pentru camera, senzori și drivere audio); Linux kernel (procese, memorie, securitate, drivere) (01 p.41). CONFLICT (drivere, nerezolvat): 01 p.28–29 le arată ca strat separat sub kernel. Diagrama p.42 are aceleași cinci straturi (imagine). | Activities și Views sunt în framework; procesele și memoria sunt în nucleu. | Mecanism: aplicația apelează framework-ul, framework-ul apelează bibliotecile și runtime-ul, HAL ascunde driverele, nucleul gestionează resursele [inferat din ordinea straturilor]. Contrast: componente (framework) vs resurse (nucleu). | 01 p.41 (text); 01 p.42 (imagine) |
| N19 | Dalvik VM (Dalvik Virtual Machine) | Mașina virtuală proprie Android, implementată „clean-room”. Asigură portabilitatea aplicațiilor și consistența rulării; rulează fișiere .dex cu bytecode Dalvik. Fișierele .class/.jar se convertesc în .dex la build (01 p.45). | Fișierul .dex din APK, classes.dex (01 p.50). | Bytecode-ul Dalvik nu e compatibil cu Java SE (01 p.47). Compilare JIT: dexopt produce .odex (optimized dex file) (01 p.51). Mecanism: conversia la build face ca APK-ul să conțină deja formatul pe care VM-ul îl execută [inferat]. | 01 p.45, p.47, p.50, p.51 |
| N20 | Android Runtime (ART) | Runtime-ul curent al Android (01 p.47). Compilează AOT: dex2oat transformă .dex într-un .elf (fișier dex compilat), care se execută nativ (01 p.51). Compilarea are loc înainte de execuție (01 p.47); momentul exact, la instalare, e [inferat]. | dex2oat: .dex → .elf → execuție nativă (01 p.51). | CONFLICT: 01 p.37 asociază ART cu Lollipop (2014); 01 p.47 scrie „Starting with Android 4.4”. Materialul nu le reconciliază, deci ambele rămân notate (vezi N15). Diagrama p.42 listează ART și Dalvik VM, iar p.43 listează doar Dalvik Virtual Machine (imagine). Contrast: Dalvik (JIT, dexopt → .odex) vs ART (AOT, dex2oat → .elf) (01 p.51). | 01 p.47, p.51; CONFLICT cu 01 p.37 |
| N21 | Pipeline de compilare (build pipeline) | .java → javac → .class → dx → .dex → aapt → APK sau AAB → ART pe dispozitiv (01 p.49). javac produce bytecode Java (.class); dx îl convertește în bytecode Dalvik (.dex) (01 p.49, p.55); aapt compilează resursele, generează clasa R și creează APK-ul (01 p.55). | javac: .java → .class; dx: .class → .dex; aapt: → APK sau AAB (01 p.49, p.55). | Greșeala de tipar: p.49 scrie „appt tool”, iar p.55 listează aapt, deci e aapt [inferat]. Contrast: .class (bytecode Java) vs .dex (bytecode Dalvik). dx e înlocuit în Gradle modern (din afara materialelor). AAB (Android App Bundle): numele complet e din afara materialelor; slide-ul scrie doar „APK / AAB” (01 p.49). | 01 p.49, p.55 |
| N22 | Conținutul APK (APK content) | APK conține: META-INF, lib, res, assets, AndroidManifest.xml, classes.dex, resources.arsc (01 p.50). | classes.dex: codul compilat; resources.arsc: resursele compilate; AndroidManifest.xml: manifestul (rolul fiecărui fișier, dedus din nume [inferat]). | Contrast: classes.dex (cod) vs /res (resurse) (01 p.50) [inferat]. | 01 p.49, p.50 |
| N35 | Componentele stivei pe straturi | Applications: Alarm, Browser, Calculator, Calendar, Camera, Clock, Contacts, Dialer, Email, Home, IM, Media Player, Photo Album, SMS/MMS, Voice Dial. Android Framework: Content Providers, Managers (Activity, Location, Package, Notification, Resource, Telephony, Window), View System. Native Libraries: Audio Manager, FreeType, LIBC, Media Framework, OpenGL/ES, SQLite, SSL, Surface Manager, WebKit. Android Runtime: Core Libraries, ART, Dalvik VM. HAL: Audio, Bluetooth, Camera, DRM, External Storage, Graphics, Input, Media, Sensors, TV. Linux Kernel: Drivers (Audio, Binder (IPC), Bluetooth, Camera, Display, Keypad, Shared Memory, USB, WiFi) și Power Management (01 p.42, imagine). | Activity Manager în Android Framework; SQLite în Native Libraries; Binder (IPC) în Linux Kernel. CONFLICT (drivere, nerezolvat): 01 p.28–29 le arată ca strat separat sub kernel. | Native Libraries și Android Runtime stau pe același nivel, unul lângă altul, nu unul sub altul (01 p.42). Binder (IPC) e în nucleu, deci comunicarea între procese trece prin nucleu [inferat]. IPC înseamnă inter-process communication (din afara materialelor). | 01 p.42 (imagine, citită) |
| N36 | HAL (Hardware Abstraction Layer) | Strat de abstractizare hardware: Camera, senzorii și audio sunt expuse ca interfețe. Textul de la p.41 scrie „Hardware abstraction: Camera, sensors, audio drivers API” (01 p.41); forma completă apare pe p.43, iar acronimul HAL pe p.42 și p.44 (imagini). În diagrama p.43, HAL e încadrat cu contur galben: Graphics, Audio, Camera, Bluetooth, GPS, Radio (RIL), WiFi. | Camera HAL, Audio HAL, Graphics HAL, Other HALs (01 p.44, imagine). | HAL (interfețe pe componente: Camera, Audio) vs nucleu (drivere concrete: Camera Driver, Audio Driver) [inferat]. CONFLICT (drivere, nerezolvat): 01 p.28–29 le arată ca strat separat sub kernel. Listele diferă între diagrame: p.42 are DRM, Input, Media, Sensors, TV; p.43 are GPS, Radio (RIL), WiFi. De ce e încadrat în p.43 nu e explicat în material [inferat]. Ascunderea driverelor în spatele HAL e [inferat] din numele stratului. | 01 p.41 (text); 01 p.42, p.43, p.44 (imagini) |
| N37 | Binder IPC și serviciile de sistem | De sus în jos: Application Framework → Binder IPC Proxies → Android System Services → HAL → Linux Kernel (01 p.44, imagine). Android System Services are două cutii: Media Server (AudioFlinger, Camera Service, MediaPlayer Service, Other Media Services) și System Server (Search Service, Activity Manager, Window Manager, Other System Services & Managers). Nucleul: Camera Driver, Audio Driver (ALSA, OSS etc.), Display Drivers, Other Drivers. CONFLICT (drivere, nerezolvat): 01 p.28–29 le arată ca strat separat sub kernel. | Framework → proxy Binder → Activity Manager (System Server) sau Camera Service (Media Server) [inferat]. | Diagrama nu are săgeți: direcția e [inferată] din ordinea straturilor. Media Server și System Server sunt cutii separate (exact); că sunt procese separate e [inferat]. Binder (IPC) Driver e în nucleu (01 p.42). | 01 p.44 (imagine); 01 p.42 |

**Greșeli tipice**
- Concepție greșită: ART e JIT. → Corect: ART compilează AOT înainte de execuție (dex2oat → .elf); JIT e la Dalvik (dexopt → .odex) (01 p.47, p.51).
- Concepție greșită: .class rulează direct pe dispozitiv. → Corect: dx convertește .class în .dex, iar VM-ul rulează .dex (01 p.45, p.49, p.55).
- Concepție greșită: nucleul Linux e deasupra framework-ului. → Corect: nucleul e stratul de jos al stivei; framework-ul și aplicațiile sunt deasupra lui (01 p.41–42).
- Concepție greșită: API level e numărul versiunii. → Corect: Android 13 are API 33, iar Android 12 are API 31/32 (01 p.34–35, imagine).

## Structura proiectului, build și manifest

**Mini-recapitulare**
- Un proiect Android (Android project) are trei zone de cod și resurse: manifestul (manifest, AndroidManifest.xml) pentru identitate și componente, codul Java și resursele res/ (layout/, values/, drawable/), plus build.gradle la nivel de modul (01 p.48; 02 p.8).
- Cele trei versiuni SDK au roluri diferite: minSdk (minimum SDK) = cea mai veche versiune suportată, targetSdk (target SDK) = versiunea pe care ai testat, compileSdk (compile SDK) = API-urile împotriva cărora compilezi (02 p.9).
- Run = build (Gradle) + install (adb install) + launch (MainActivity). Launcher-ul afișează activitatea cu intent-filter MAIN + LAUNCHER, iar APK-ul se instalează doar dacă trece verificarea semnăturii (02 p.7, p.10, p.11).

| ID | Comandă / cod / idee | Ce face | Exemple | Variante / cazuri | Teorie (sursă) |
|---|---|---|---|---|---|
| N23 | Structura proiectului (project structure) | Separă identitatea aplicației (manifests/), codul (java/) și resursele (res/). build.gradle descrie compilarea modulului | `app/manifests/AndroidManifest.xml`, `app/java/MainActivity.java`, `app/res/layout/`, `app/res/values/`, `app/res/drawable/`, `app/build.gradle` | Schema de pe slide e o structură grupată logic, cu app/ ca rădăcină (01 p.48, imagine); pe disc fișierele sunt în app/src/main/ (din afara materialelor). Mecanism: manifestul declară componentele, res/ conține resursele referite din cod [inferat] | 01 p.48; 02 p.8 |
| N30 | minSdk (minimum SDK) | Controlează cea mai veche versiune Android pe care rulează aplicația | Q1 din quiz: „What does minSdk control?" → cea mai veche versiune suportată. În build.gradle: `minSdk 24` | Aplicația nu se instalează pe versiuni sub minSdk (din afara materialelor). Legătura cu API level: vezi C3 | 01 p.68 (Q1); 02 p.9 |
| N31 | Launcher-ul în manifest (quick check) | Launcher-ul (Activity-ul din lansator) e declarat în AndroidManifest.xml. Codul rulat pe dispozitiv e bytecode Dalvik, în fișiere .dex | Q2: „Which file declares the launcher Activity?" → AndroidManifest.xml. Q4: bytecode Dalvik, în .dex | Manifestul declară componentele, iar .dex conține codul executat [inferat]. Dalvik în detaliu: vezi C3 (N19) | 01 p.68 (Q2, Q4); 02 p.10; 01 p.45 |
| M1 | Configurația aplicației (application configuration) | Descrie aplicația: pachetul (nume, versiune), atributele (nume, icon, temă, permisiuni), filtrele de mesaje, componentele și versiunile SDK | Atributele din slide: name, icon, theme, memory options, restrictions, permissions. SDK versions (minimum, maximum, desired) sunt în build.gradle | Atribut de aplicație (în <application>) vs atribut de componentă (ex. android:exported, p.10). Mecanism: sistemul folosește configurația la instalare și la lansarea componentelor [inferat] | 02 p.4–5 |
| M2 | APK (Android Package) | Fișierul instalabil: arhivă cu cod Dalvik optimizat, resurse compilate sau brute, manifest compilat și semnătura APK | Conținutul APK-ului (META-INF, lib, res, assets, AndroidManifest.xml, classes.dex, resources.arsc): vezi C3 (N22) | APK (fișierul instalat) vs AAB (apare în lanțul de build alături de APK, 01 p.49; „Android App Bundle" din afara materialelor). Semnătura se verifică la instalare: vezi M40 | 02 p.6; 01 p.49–50 |
| M3 | build.gradle (modul) | Setează namespace, SDK-urile, applicationId, versionCode și versionName pentru modul | Blocul android din codul de mai jos | Gradle folosește aceste valori la build și pentru pachetul instalabil [inferat]. Contrast: minSdk vs targetSdk vs compileSdk (M4) | 02 p.9 |
| M4 | minSdk, targetSdk, compileSdk | minSdk = cea mai veche versiune suportată; targetSdk = versiunea testată; compileSdk = API-urile împotriva cărora compilezi | În exemplul de pe slide: minSdk 24, targetSdk 35, compileSdk 35 | compileSdk determină API-urile disponibile la compilare; minSdk marchează limita de jos a suportului [inferat pentru efecte, definițiile sunt exacte] | 02 p.9 |
| M5 | AndroidManifest: activitatea de lansare (launcher activity) | În <application> setezi label și theme. Activitatea cu intent-filter MAIN + LAUNCHER apare în lansator | Blocul xml de mai jos | MAIN = acțiunea de pornire [inferat]; LAUNCHER = categoria care face activitatea vizibilă în lansator. Din afara materialelor: pentru aplicații cu targetSdk 31 sau mai mare, o activitate, un serviciu sau un receiver cu intent-filter trebuie să declare android:exported | 02 p.10 |
| M6 | Run = build + install + launch | Rularea din Android Studio: Gradle build (compile & package), apoi adb install (APK), apoi MainActivity pornește | Lanțul de build de mai jos | Contrast: build (Gradle) vs install (adb install) vs launch. Secvența e exactă; legătura dintre etape e [inferat] | 02 p.11 |
| M40 | Verificarea semnăturii APK (APK Signature Scheme) | Un APK semnat are un APK Signing Block între intrările ZIP și Central Directory. Dacă are semnătură v2 în acel bloc, se verifică cu regulile v2, altfel cu v1. Verificat → Install APK; neverificat → Reject APK | Fluxul de mai jos | Un APK cu v2 care nu trece v2 e respins direct, nu trece pe v1 [exact, verificat pe imagine]. Motivul de rezervă al v1 pentru APK-urile fără v2 e [inferat]. Legenda: v2 = NEW (roșu), v1 = UNCHANGED (albastru) | 02 p.7 (imagine); vezi M2 |

Cod din material (sursa e indicată deasupra fiecărui bloc):

```groovy
// build.gradle (nivel modul), 02 p.9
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

```xml
<!-- AndroidManifest.xml, 02 p.10 (elementele <service>, <provider>, <receiver> din slide nu sunt incluse, sunt șabloane) -->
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

Lanțul de build la Run, 02 p.11:

```text
Run (Android Studio)
  Gradle build   compilare și împachetare -> APK
  adb install    APK-ul este instalat pe dispozitiv
  Launch         MainActivity pornește
```

Lanțul de verificare la instalare, 02 p.7 (M40):

```text
Open APK
  are semnătură v2 în APK Signing Block?
    DA -> verificare v2: verificat -> Install APK; neverificat -> Reject APK
    NU -> verificare v1: verificat -> Install APK; neverificat -> Reject APK
```

**Greșeli tipice**
- Confuzie: targetSdk = versiunea minimă. Corect: minSdk e limita de jos a suportului, targetSdk e versiunea testată. În exemplu, 24 și 35 (02 p.9; M4).
- Confuzie: MAIN e suficient pentru lansator. Corect: LAUNCHER trebuie în același intent-filter, iar cele două apar împreună în exemplul de pe slide (02 p.10; M5).
- Copierea șabloanelor din slide: <activity> ... </activity>, <service>, <provider> și <receiver> de pe p.10 sunt exemple de structură, nu reguli. Pentru targetSdk 31 sau mai mare, activitatea cu intent-filter trebuie să aibă android:exported explicit (din afara materialelor; 02 p.10 arată doar șablonul).
- Confuzie: APK-ul fără semnătură v2 trece automat. Corect: APK-ul cu v2 care pică v2 e respins direct, iar APK-ul fără semnătură v2 trebuie să treacă verificarea v1 (02 p.7; M40).

## Permisiuni, features și sandbox

**Mini-recapitulare**
- Sandbox (sandbox): fiecare aplicație are user Linux propriu (ID unic), proces propriu și memorie izolată; accesul la resurse protejate trece prin permisiuni declarate și acordate (02 p.12).
- Permisiunea (permission) se declară în manifest, ca `<uses-permission android:name="...">`, înaintea `<application>` (02 p.13). Fluxul de decizie, de la „funcționalitatea merge fără permisiuni?” până la cererea de acord la execuție (runtime), e pe 02 p.17 (imagine).
- Feature-ul (feature) declarat cu `<uses-feature>` cere un hardware sau un software. `android:required="false"` îl face opțional: aplicația se poate instala și pe dispozitive fără el [inferat] (02 p.15–16).

| ID | Comandă / cod / idee | Ce face | Exemple | Variante / cazuri | Teorie (sursă) |
|---|---|---|---|---|---|
| M7 | Sandbox (principiu) | Izolează fiecare aplicație: user Linux propriu, proces propriu, memorie izolată, permisiuni declarate și acordate. | Nu apare un exemplu în material; p.12 are doar cele trei coloane. | Sandbox (izolare implicită) vs permisiune (acces explicit, declarat și acordat). Permisiunea e singura excepție de la izolare, și doar când e acordată [inferat]. | 02 p.12 |
| M8 | `<uses-permission android:name="android.permission.CAMERA"/>` (cod) | Declară în manifest permisiunea CAMERA, cerută de aplicație. | Blocul `<manifest>` de pe p.13: `<uses-permission>` înaintea `<application>`. | uses-permission (cere acces la o resursă) vs uses-feature (cere hardware sau software, M10). Sintaxa e exactă; fluxul de acordare e pe p.17 (M41). | 02 p.13 |
| M9 | Permisiuni uzuale (definiție) | Lista permisiunilor frecvente, grupată pe resursa protejată. | INTERNET (rețea); READ_CONTACTS, WRITE_CONTACTS; READ_CALENDAR, WRITE_CALENDAR; SEND_SMS, READ_SMS, WRITE_SMS; CALL_PHONE (telefonie); READ_EXTERNAL_STORAGE, WRITE_EXTERNAL_STORAGE (forma veche e din afara materialelor); ACCESS_FINE_LOCATION, ACCESS_COARSE_LOCATION (GPS). | Slide-ul trece ACCESS_FINE_LOCATION și ACCESS_COARSE_LOCATION la aceeași temă (GPS); diferența de precizie e din afara materialelor. CALL_PHONE are nivelul „dangerous” (din afara materialelor). | 02 p.14 |
| M10 | `<uses-feature android:name="android.hardware.camera" android:required="false" />` (cod) | Declară camera ca feature opțional, după `</application>`, în `<manifest>`. | Blocul de pe p.15. | required="false" (opțional, aplicația se instalează și fără el) vs required="true" (efectul nu apare în material; din afara materialelor: instalarea e blocată fără feature). Aplicația verifică singură dacă feature-ul există [inferat]. | 02 p.15 (imagine) |
| M11 | Feature-uri hardware și software (definiție) | Numele standard ale capacităților: camera, autofocus, flash, NFC, giroscop, Bluetooth, live wallpaper, home screen. | android.hardware.camera.flash (blitz); android.hardware.sensor.gyroscope (giroscop). Pentru Bluetooth, slide-ul scrie android.hardware.Bluetooth, cu majusculă (p.16, imagine). | android.hardware.camera (camera în general) vs android.hardware.camera.flash (subcapacitate). Numele mai lung e subcapacitatea celui mai scurt [inferat]. Forma cu minuscule (android.hardware.bluetooth) e din afara materialelor. | 02 p.16 (imagine) |
| M41 | Fluxul permisiunilor (procedură) | Decizia: 1) funcționalitatea merge fără permisiuni? Da → 2a, nu mai e nevoie de acțiune. Nu → 2b, declari permisiunea în manifest; 3) permisiunea e runtime? Da → 4, ceri utilizatorului acordul la execuție; Nu → nu mai e nevoie de acțiune. | Pasul 2a: funcționalitatea se îndeplinește fără permisiuni. Pasul 4: „Request user to grant permission at runtime”. | 2a (fără permisiune) vs 2b (declarare în manifest, M8). Pasul 4 (acord la execuție) vs ramura Nu de la pasul 3 (fără acord). Slide-ul nu spune care permisiuni din p.14 sunt runtime. | 02 p.17 (imagine, citit) |

**Greșeli tipice**
- Permisiunea declarată nu e automat acordată: `<uses-permission>` doar o cere. Permisiunile runtime cer și acordul utilizatorului la execuție (02 p.17, pasul 4); pe p.12, „Declared & granted”.
- `required="false"` nu e `required="true"`: `false` face feature-ul opțional (02 p.15). Efectul lui `true` nu apare în material (din afara materialelor).
- Slide-ul de pe p.15 scrie `<manifest>` la final, în loc de `</manifest>` (02 p.15, confirmat pe imagine). În XML corect, închiderea e `</manifest>`.
- CALL_PHONE nu e o permisiune obișnuită: nivelul e „dangerous” (din afara materialelor). ACTION_CALL cu permisiunea neacordată aruncă SecurityException pentru aplicații cu targetSdk M sau mai nou (din afara materialelor). Slide-ul p.47 arată ACTION_VIEW, ACTION_DIAL și ACTION_SEND, nu ACTION_CALL (02 p.47, imagine).

## Componente și clasele de bază

**Mini-recapitulare**
- Application (clasa Application) este clasa de bază pentru starea globală a aplicației: prima clasă instanțiată din pachet, cu context valabil pe toată durata aplicației, accesibil prin `getApplicationContext()` (02 p.18).
- Context este o clasă abstractă din `android.content`, prin care componentele ajung la resurse, la lansarea de activități, la serviciile de sistem și la fișierele și bazele de date interne (02 p.19).
- Cele patru componente: Activity (ecran cu interfață cu utilizatorul, UI), Service (lucru fără UI), BroadcastReceiver (reacționează la evenimente de sistem), ContentProvider (partajează date între aplicații) (02 p.21–22).

| ID | Comandă / cod / idee | Ce face | Exemple | Variante / cazuri | Teorie (sursă) |
|---|---|---|---|---|---|
| M12 | Application (clasa Application) | Clasă de bază pentru starea globală a aplicației. Este prima clasă instanțiată din pachet, are un context valabil pe toată durata aplicației și oferă acces la metodele și setările aplicației. | `getApplicationContext()` | Starea globală ține de Application, nu de un ecran [inferat]. Contrast cu Context (M13). | 02 p.18 |
| M13 | Context | Clasă abstractă din `android.content`. Dă acces la mediul aplicației, la resursele ei, la lansarea de activități, la serviciile de sistem și la fișierele și bazele de date interne. | Pe slide, sub „Methods (Context class)”: `startActivity(activityIntent)` (02 p.41) | Context e interfața de acces la mediu; Application e starea globală (M12). Componentele obțin resursele și serviciile prin context [inferat]. | 02 p.19 |
| M14 | Layout XML al activității | Fiecare activitate are un fișier XML de layout asociat, care poate include controale. Controalele se definesc procedural, în fișiere XML, sau programatic, în cod. Aplicația mai are resurse asociate cu UI sau procesate în aplicație. | vezi C7 (anatomia unei Activity) | Două moduri de definire a controalelor: în XML (procedural) sau în cod (programatic). | 02 p.20 |
| M15 | Cele patru componente | Activity: ecran cu UI, clasa `android.app.Activity`. Service: lucru fără UI, `android.app.Service`. BroadcastReceiver: reacționează la evenimente de sistem, `android.content.BroadcastReceiver`. ContentProvider: partajează date între aplicații, `android.content.ContentProvider`. | (nu apare în materiale; slide-ul e o listă) | Service nu are UI, Activity are. Slide-ul p.22 numește BroadcastReceiver „message receiver”. | 02 p.21–22 |
| M16 | Aplicația ca set de ecrane | NoteListActivity: lista de notițe. DetailActivity: o notiță. EditActivity: creare sau editare, cu câmpurile Title și Text și butonul SAVE. | Aplicația Notes, cu ecranele Groceries și New note (02 p.23) | O aplicație are mai multe activități, fiecare cu ecranul ei (02 p.23). Ecranele se leagă între ele prin intenturi [inferat]; vezi C8. | 02 p.23 |
| M17 | Proprietăți ale unei Activity | Modul reutilizabil de funcționalitate, asociat ferestrelor aplicației, care lucrează cu controale vizuale. Parametrii se pot pasa prin Intents; pentru rezultate, activitatea se pornește ca sub-activity (vezi C8). | (nu apare în materiale) | Slide-ul p.24 mai spune „Just a single main activity”, dar exemplul Notes (p.23) are trei activități. Formularea e ambiguă și nu se folosește ca regulă. „Inherited from the View class”: vezi Greșeli tipice. | 02 p.24 |
**Greșeli tipice**
- Service ca „componentă cu ecran”: Service lucrează fără UI; componenta cu ecran e Activity (02 p.21).
- Application ca „câte un ecran pentru fiecare activitate”: Application este una singură și ține starea globală (02 p.18); ecranele sunt activități (02 p.23).
- „message receiver” ca tip nou de componentă: în slide înseamnă BroadcastReceiver, `android.content.BroadcastReceiver` (02 p.22).
- Activity „moștenește din View”: slide-ul p.24 scrie „Inherited from the View class”, dar Activity moștenește din Context, iar View este clasa widget-urilor (din afara materialelor).

## Ciclul de viață al Activity

**Mini-recapitulare**
- Stările unei activități sunt Created, Started, Resumed, Paused, Stopped și Destroyed. Fiecare tranziție dintre ele e un callback; traseul complet e în blocul text de sub tabel (02 p.30, imagine).
- Scenariile: deschidere create → start → resume; Press Home pause → stop; Press Back pause → stop → destroy; revenire restart → start → resume, fără onCreate (02 p.33).
- Starea are două forme: persistentă (baze de date, content providers, fișiere) și dinamică (starea UI, instance state). onSaveInstanceState e apelat înainte de distrugere, iar onRestoreInstanceState dacă există o stare salvată anterior (02 p.27).

| ID | Comandă / cod / idee | Ce face | Exemple | Variante / cazuri | Teorie (sursă) |
|---|---|---|---|---|---|
| M18 | Anatomia unei Activity: `DetailActivity extends AppCompatActivity`, `onCreate` cu `super.onCreate(...)` și `setContentView(R.layout.activity_detail)`; în manifest `<activity android:name=".DetailActivity" />` | Clasa reprezintă un ecran cu UI (02 p.21). În `onCreate`, `super.onCreate` e apelat primul, apoi `setContentView` încarcă layout-ul XML `res/layout/activity_detail.xml`. Manifestul declară activitatea, ca sistemul s-o poată lansa. | Codul complet e în blocul java de sub tabel. | `setContentView` construiește ierarhia de view-uri [inferat pentru „construiește”]. | 02 p.26; structura res/layout din 02 p.8 |
| M19 | `onSaveInstanceState` și `onRestoreInstanceState`; starea persistentă vs starea dinamică | `onSaveInstanceState` e apelat înainte ca activitatea să fie distrusă. `onRestoreInstanceState` e apelat dacă există o stare salvată anterior. Starea UI nu rămâne după distrugere, deci se salvează și se restaurează [inferat]. | Persistentă: baze de date, content providers, fișiere. Dinamică: starea UI (instance state). | Persistentă (date stocate) vs dinamică (starea UI). Condiția de restaurare: vezi M44. | 02 p.27 |
| M20 | Stiva de activități (activity stack) | Fiecare activitate e pusă într-o stivă gestionată la nivel de aplicație de ART. Prima din stivă e activitatea activă (active activity), conform slide-ului. | Nu apare exemplu în material. | Slide-ul spune „first”. Că prima e vârful stivei (LIFO) e [inferat]. Că ART gestionează ciclul e afirmat în 02 p.27; mecanismul intern e din afara materialelor. | 02 p.28; 02 p.27 |
| M21 | Cele trei durate de viață (lifetimes): entire, visible, foreground | Entire: de la `onCreate()` până la `onDestroy()`. Visible: de la `onStart()` până la `onStop()`. Foreground: între `onResume()` și `onPause()`. | Diagrama de intervale de pe p.31 (imagine): trei casete imbricate peste aceeași secvență. | Vizibilă nu înseamnă în prim-plan: în starea Paused activitatea e „partially visible” (02 p.30). | 02 p.31, imagine |
| M22 | Responsabilitățile callback-urilor: onCreate, onStart, onResume, onPause, onStop, onDestroy | onCreate: încarcă layout-ul (inflate), găsește view-urile, setează listener-ele. onStart: pornește observarea datelor (activitatea e vizibilă). onResume: pornește camera și animațiile (prim-plan). onPause: oprește animațiile și rămâne rapid. onStop: eliberează resursele grele, salvează ciornele. onDestroy: curățarea finală. | Nu apare cod în material; lista e de pe slide. | onPause: activitatea e încă vizibilă, dar a pierdut prim-planul. onStop: nu mai e vizibilă. De ce onPause trebuie să fie rapid nu e explicat în material (din afara materialelor). | 02 p.32 |
| M23 | Deschiderea aplicației: create → start → resume | La deschidere, instanța e creată (onCreate), devine vizibilă (onStart), apoi în prim-plan (onResume). Traseul pe diagramă: Created → Started → Resumed. | Secvența „Open the app” de pe slide (02 p.33). | Deschiderea creează o instanță, cu onCreate. Revenirea nu (M25). | 02 p.33; diagrama 02 p.30, imagine |
| M24 | Press Home și Press Back | Home: pause → stop; instanța rămâne în memorie și în stivă [inferat]. Back: pause → stop → destroy; instanța e distrusă, pentru că onDestroy se ajunge doar din Stopped. | Cele două secvențe de pe slide (02 p.33). | Home păstrează instanța, Back o distruge. După Back, o nouă deschidere creează o instanță nouă (săgeata onDestroy → onCreate de pe p.31 [inferat]). | 02 p.33; diagrama 02 p.30, imagine |
| M25 | Revenirea (Come back): restart → start → resume | Activitatea oprită (Stopped) revine: se apelează onRestart, apoi onStart și onResume. În secvență nu apare onCreate, deci instanța existentă e refolosită [inferat]. | Secvența „Come back” de pe slide (02 p.33). | Triggerul revenirii nu e în material. Restart (fără onCreate) vs create (instanță nouă, M23). | 02 p.33; diagrama 02 p.31, imagine |
| M39 | Quick check, Q1: callback-ul la trecerea în fundal | Q1 întreabă ce callback rulează când aplicația trece în fundal. Răspunsul dedus: onPause, apoi onStop; onDestroy nu apare în scenariul Home [inferat]. Q2–Q4 țin de alte categorii (intenturi, manifest). | Întrebarea din slide (02 p.50); scenariul Home (02 p.33). | onPause (prim-planul se termină) vs onStop (activitatea nu mai e vizibilă). | 02 p.50; răspunsul din 02 p.33 |
| M42 | Diagrama de stări: șase stări și tranzițiile lor | Created, Started (visible), Resumed (visible), Paused (partially visible), Stopped (hidden), Destroyed. Fiecare tranziție e un callback; traseul complet e în blocul text de sub tabel. | Cele patru trasee din M23–M25 sunt drumuri în această diagramă. | Pe diagramă, Stopped se ajunge doar din Paused, iar Destroyed doar din Stopped [exact]. | 02 p.30, imagine |
| M43 | Diagrama intervalelor de viață (p.31): secvența completă | Ordinea din casete: onCreate → onStart → onRestoreInstanceState → onResume → onSaveInstanceState → onPause → onStop → onDestroy. Bucla onPause → onResume; onStop → onRestart → onStart; onDestroy → onCreate (săgeată de întoarcere). | Diagrama de pe p.31 (imagine). | Diagrama nu arată condițiile pentru onSaveInstanceState și onRestoreInstanceState (vezi M44). Săgeata onDestroy → onCreate înseamnă instanță nouă [inferat]. | 02 p.31, imagine |
| M44 | Capcană: onSaveInstanceState și onRestoreInstanceState în diagramă vs în text | Diagrama p.31 le pune pe calea normală. Textul p.27 le condiționează: onSaveInstanceState e apelat „before an activity must be destroyed”, iar onRestoreInstanceState „if a previous state of an activity was saved”. | Nu apare exemplu în material. | Diagrama arată ordinea posibilă, textul dă condițiile. Din diagramă nu se poate deduce când se apelează [concluzia e inferată]. | 02 p.27; 02 p.31, imagine |

```java
// 02 p.26: Anatomia unei Activity
public class DetailActivity extends AppCompatActivity {
    @Override
    protected void onCreate(Bundle savedInstanceState) {
        super.onCreate(savedInstanceState);
        setContentView(R.layout.activity_detail);
    }
}
// Manifest (02 p.26): <activity android:name=".DetailActivity" />
```

```text
Tranzițiile din diagrama p.30 (02 p.30, imagine):
(exterior)  -onCreate->                Created
Created     -onStart->                 Started     (visible)
Started     -onResume->                Resumed     (visible)
Resumed     -onPause->                 Paused      (partially visible)
Paused      -onResume->                Resumed
Paused      -onStop->                  Stopped     (hidden)
Stopped     -onRestart, onStart->      Started
Stopped     -onDestroy->               Destroyed
```

**Greșeli tipice**
- Concepție greșită: după onPause activitatea e oprită. → Corect: după onPause activitatea e în Paused (partially visible); oprirea e onStop, care duce în Stopped (hidden) (02 p.30).
- Concepție greșită: Press Home distruge activitatea. → Corect: Home dă pause → stop; onDestroy apare doar în scenariul Back (02 p.33).
- Concepție greșită: la revenire se apelează onCreate. → Corect: revenirea e restart → start → resume, fără onCreate (02 p.33); instanța refolosită e [inferat].
- Concepție greșită: diagrama din p.31 arată onSaveInstanceState și onRestoreInstanceState mereu. → Corect: textul le condiționează, înainte de distrugere, respectiv dacă există o stare salvată (02 p.27; 02 p.31, imagine).

## Intenturi și comunicare

**Mini-recapitulare**
- Intent (mesaj asincron) transportă ce se cere și datele: A creează intentul, sistemul găsește ținta, iar B e pornită (02 p.34–35).
- Explicit = numele clasei, țintă fixă, în aplicația ta. Implicit = acțiunea sau tipul de date, potrivit prin intent-filter; utilizatorul poate alege aplicația (02 p.36, p.49).
- Datele se pun cu putExtra și se citesc cu getLongExtra(cheie, valoare implicită) sau getStringExtra(cheie). Rezultatul revine prin registerForActivityResult, setResult(RESULT_OK, data) și finish() (02 p.38–39).

| ID | Comandă / cod / idee | Ce face | Exemple | Variante / cazuri | Teorie (sursă) |
|---|---|---|---|---|---|
| M26 | Intent (mesaj asincron), clasele Intent și Bundle | Mesaj cu care o componentă cere altei componente o acțiune: invocarea activităților, apelarea serviciilor, trimiterea de mesaje, partajarea datelor. Intent = ce se cere; Bundle = containerul de date atașat. | (nu apare în materiale) | Intent (ce se cere) vs Bundle (datele, vezi M33) | (02 p.34, p.42) |
| M27 | Cum funcționează un intent | Activitatea A creează un Intent cu „what + data”; sistemul (Android system) găsește ținta; activitatea B e pornită. Sistemul e intermediarul [inferat]. | Schema A → sistem → B (fără cod pe slide) | Cazul general; explicit (M29) și implicit (M37) sunt variantele concrete | (02 p.35) |
| M28 | Tipuri de intenturi | Explicit: numește clasa. Implicit: numește acțiunea sau tipul de date, potrivit prin intent-filter. Broadcast (difuzare) normal: ajunge la toți receiverii interesați. Broadcast ordered: ajunge la un singur receiver, care decide să-l transmită mai departe sau să-l blocheze. | (nu apare în materiale) | Normal (toți receiverii) vs ordered (un receiver cu decizia de a bloca) | (02 p.36) |
| M29 | Intent explicit | `new Intent(this, DetailActivity.class)`, apoi `startActivity(intent)`; `finish()` închide ecranul curent. `this` e contextul; startActivity e metodă a clasei Context. | Groceries → DetailActivity (vezi blocul java „Explicit”) | Țintă fixă, în aplicația ta (vezi M38) | (02 p.37, p.41) |
| M30 | Extras: putExtra, getLongExtra, getStringExtra | Trimiți cu `i.putExtra("note_id", 42L)`; în destinație citești cu `getLongExtra("note_id", -1)` și `getStringExtra("title")`. Dacă cheia lipsește, se întoarce valoarea implicită [inferat]. | note_id = 42L, title = "Groceries" (blocul java „Extras”) | Sfatul de pe slide: chei constante și valoare implicită; codul de pe slide folosește șiruri literale | (02 p.38) |
| M31 | Rezultat de la o activitate (registerForActivityResult) | `registerForActivityResult(new ActivityResultContracts.StartActivityForResult(), callback)` înregistrează callback-ul (codul complet e în blocul „Rezultat”); `launch(intent)` pornește activitatea. În EditActivity: `setResult(RESULT_OK, data)`, apoi `finish()`. Callback-ul verifică RESULT_OK și citește extra-ul. | `result.getData().getStringExtra("title")` (blocul java „Rezultat”) | p.24 vorbește de „sub-activities”; p.39 arată registerForActivityResult, deci forma din curs e aceasta | (02 p.39, p.24) |
| M32 | Ce poate călători în extras | Primitive și String (int, long, boolean); String[] și ArrayList; Parcelable (rapid, specific Android). Extra-urile trebuie să fie mici: tranzacțiile sunt limitate. | (nu apare în materiale) | Parcelable e singura opțiune de pe slide marcată „rapid, Android-specific”; Serializable nu apare pe slide | (02 p.40) |
| M33 | API-ul Bundle: putExtra, putExtras, getExtras | `putExtra(cheie, valoare)` adaugă o valoare; `putExtras(bundle)` adaugă un container întreg; `getFloatExtra()` și `getStringExtra()` citesc o valoare; `Bundle getExtras()` întoarce tot containerul. | `intent.getExtras()` (vezi M45) | putExtra (o cheie) vs putExtras (tot Bundle-ul) | (02 p.42) |
| M34 | Intent-filter: comunicarea între aplicații | O activitate ajunge la activitățile altor aplicații prin intent-filter cu action, category, data. Sistemul sau alte aplicații ajung la o activitate prin intent-filter, pentru intenturile difuzate. | (nu apare în materiale) | Intent-filter = ce acceptă activitatea; intent = ce se cere | (02 p.43–44) |
| M35 | Intent-filter: șir literal, nu constantă | În `<action>` și `<category>` scrii șirul literal, de ex. `android.intent.action.SEND`, nu constanta `Intent.ACTION_SEND`. `<data>` poate avea scheme, host, port, path și MIME type. | `android:name="android.intent.action.SEND"` (blocul xml „Intent-filter”) | Manifestul e XML, nu Java: constantele din clase nu se rezolvă acolo [inferat] | (02 p.45) |
| M36 | Receptor de intent implicit (ShareActivity) | Activitatea primește intenturi SEND cu MIME type text/plain și apare în share sheet. Intent-filter: action SEND, category DEFAULT, data mimeType text/plain; activitatea are exported="true". | Blocul xml „Intent-filter” | Rolul lui DEFAULT și al lui exported="true" nu e explicat în material (din afara materialelor) | (02 p.46) |
| M37 | Intenturi implicite: ACTION_VIEW, ACTION_DIAL, ACTION_SEND | `ACTION_VIEW` cu Uri https deschide o aplicație care poate afișa pagina (din afara materialelor). `ACTION_DIAL` cu `tel:` deschide dialer-ul cu numărul (din afara materialelor). `ACTION_SEND` cu `setType("text/plain")` și `createChooser` primește titlul „Share via” din codul de pe slide (02 p.47). | Blocul java „Implicit” | ACTION_DIAL afișează interfața, iar utilizatorul confirmă apelul (din afara materialelor). ACTION_CALL apelează direct și cere CALL_PHONE (nivel „dangerous”) (din afara materialelor). | (02 p.47) |
| M38 | Explicit vs implicit | Explicit: numește clasa; e în aplicația ta; țintă fixă. Implicit: numește acțiunea; orice aplicație capabilă; utilizatorul poate alege. | Explicit = M29; implicit = M37 | Explicit = „always same target”; implicit = „user may choose” (tabelul de pe slide) | (02 p.49) |
| M45 | Cod de receptor pentru intent (imagine) | În onCreate: `getIntent()`, `getAction()`, `getType()`; verifici `Intent.ACTION_SEND.equals(action) && type != null`. Pentru `"text/plain"` afișezi Toast „Text received” (apelul handleReceivedText e comentat). Pentru tipul care începe cu `image/` afișezi Toast „Image received”. handleReceivedText citește `intent.getExtras().getString("message")`. | Codul de pe p.48 (imagine verificată) | Pentru text, singurul efect e Toast-ul: handleReceivedText nu e apelat | (02 p.48, imagine) |
| M46 | Capcană: cheia extra, expeditor vs receptor | Expeditorul (p.47) pune textul cu `Intent.EXTRA_TEXT`; receptorul (p.48) are o metodă care citește cheia literală `"message"`, dar apelul ei din onCreate e comentat, deci pe p.48 nu se citește niciun extra. Cu aceste chei, receptorul nu găsește textul [inferat]. | DISCREPANȚĂ în material: `Intent.EXTRA_TEXT` nu e `"message"` | Valoarea lui EXTRA_TEXT e `"android.intent.extra.TEXT"` (din afara materialelor). Un extra se citește doar cu cheia cu care a fost pus [inferat]. | (02 p.47, p.48 imagine) |

**Cod de referință**

Explicit (02 p.37):
```java
Intent intent = new Intent(this, DetailActivity.class);
startActivity(intent); // lansează ținta
finish();              // închide ecranul curent
```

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

// în EditActivity; data este Intent-ul cu rezultatul (variabila nu e definită pe slide)
setResult(RESULT_OK, data);
finish();
```

Implicit (02 p.47):
```java
Intent web = new Intent(Intent.ACTION_VIEW, Uri.parse("https://developer.android.com"));
startActivity(web);

Intent call = new Intent(Intent.ACTION_DIAL, Uri.parse("tel:0212345678")); // deschide dialer-ul, nu apelează (comentariu adăugat)
startActivity(call);

Intent share = new Intent(Intent.ACTION_SEND);
share.setType("text/plain");
share.putExtra(Intent.EXTRA_TEXT, "Hello!");
startActivity(Intent.createChooser(share, "Share via"));
```

Intent-filter (02 p.46):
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

**Greșeli tipice**
- În manifest scrii șirul literal `"android.intent.action.SEND"`, nu `Intent.ACTION_SEND` (02 p.45). Constanta `Intent.ACTION_SEND` e corectă în codul Java (02 p.47–48).
- `startActivityForResult` nu apare în curs; forma din material este `registerForActivityResult` cu `launch` (02 p.39). Din afara materialelor: `Fragment.startActivityForResult` e deprecated din API 28; deprecarea pentru `Activity` nu am putut-o confirma (din afara materialelor).
- `ACTION_DIAL` nu apelează: deschide dialer-ul, iar utilizatorul confirmă apelul (din afara materialelor; slide-ul p.47 nu spune). Apelul direct e `ACTION_CALL`, care cere permisiunea `CALL_PHONE` (nivel „dangerous”); fără ea, SecurityException (din afara materialelor).
- Cheia extra trebuie să fie aceeași la expeditor și la receptor [inferat]: `Intent.EXTRA_TEXT`, cu valoarea `"android.intent.extra.TEXT"` (din afara materialelor), nu e `"message"` de pe p.48 (02 p.47–48, imagine).

## Unelte de dezvoltare

**Mini-recapitulare**
- Android Studio (IDE) reunește Code editor (Java, XML, refactoring), Layout editor (Design & blueprint), Emulator (virtual devices), Logcat, Profiler și SDK Manager (01 p.53).
- SDK-ul are trei seturi de unelte: Tools, Platform-tools (adb, sqlite3) și Build-tools (aapt, dx, zipalign) (01 p.55). SDK Manager instalează componente, iar AVD Manager definește și administrează emulatoarele (01 p.56, p.59).
- Diagnoza se face cu Logcat (loguri live, niveluri de la Log.v la Log.e, 01 p.53, p.65), Profiler (procese, memorie, rețea, senzori, sistem de fișiere, 01 p.63) și Device File Explorer (sistemul de fișiere al emulatorului, 01 p.67).

| ID | Comandă / cod / idee | Ce face | Exemple | Variante / cazuri | Teorie (sursă) |
|---|---|---|---|---|---|
| N24 | Android Studio (IDE) | Reunește în același mediu editarea codului, proiectarea interfeței, emulatorul și diagnoza: Code editor (Java, XML, refactoring), Layout editor (design și blueprint), Emulator (virtual devices), Logcat (live device logs), Profiler (CPU, memory, network) și SDK Manager (platforms și tools). | Code editor scrie Java și XML; Logcat arată logurile live. | Logcat și Profiler au roluri diferite: Logcat arată mesajele, Profiler arată resursele (CPU, memorie, rețea). | 01 p.53 (p.52 e doar titlul secțiunii) |
| N25 | SDK: Tools, Platform-tools, Build-tools | Tools (sdk/tools, independent de platformă): scripturi Ant pentru pachetul binar, Debug monitor (ddms), emulator-arm, emulator-x86. Platform-tools (sdk/platform-tools, dependent de platformă): adb (Android Debug Bridge, din afara materialelor; comunicarea cu dispozitivele) și sqlite3. Build-tools (sdk/build-tools/<versiune>): aapt (compilarea resurselor, clasa R, crearea APK-ului), dx (cod Java binar în cod Dalvik), zipalign (alinierea conținutului APK-ului). | adb comunică cu emulatorul prin ADB (01 p.58); aapt creează APK-ul (01 p.55). | Slide-ul din 01 p.49 scrie „appt”; numele corect este aapt (01 p.55). | 01 p.54–55 |
| N26 | SDK Manager | Gestionează platformele și uneltele SDK, direct sau din IDE. Conținutul: Libraries, Source code, Documentation, Emulators (01 p.56). | Documentația offline se instalează din SDK Manager (01 p.69). Captura de la p.57: tab-urile SDK Platforms, SDK Tools și SDK Update Sites; în SDK Platforms, API 30 (Android 10.0+, R) e „Partially installed”, restul rândurilor vizibile sunt „Not installed” (01 p.57, imagine). | Contrast: SDK Manager instalează componente, iar AVD Manager definește emulatoarele (01 p.59). Slide-ul 56 și captura 57 grupează componentele diferit; nu le reconciliez. | 01 p.56; 01 p.57 (imagine); 01 p.59 |
| N27 | AVD (Android Virtual Device) | Definește un dispozitiv virtual: procesor, ecran, cameră, memorie (RAM, internă, externă) și versiunea API. Emulează ARM sau x86/x64; comunicarea cu el se face prin ADB (01 p.58). | Emulatoare de la Google sau Genymotion (extern) (01 p.58). Exemplu complet în N38. | Emularea x86/x64 cere Intel HAXM și procesor cu suport de virtualizare (01 p.58). Că aceeași cerință nu se aplică la ARM e [inferat din structura textului]. Expansiunea HAXM și ce îl înlocuiește pe sistemele noi: (din afara materialelor). | 01 p.58–59 |
| N28 | Android Profiler | Monitorizează procesul aplicației: Process, Memory, Network, Messages (LogCat), Sensors, File system. Accesează dispozitive virtuale și fizice (01 p.63). | Se deschide din View > Tool Windows > Profiler (01 p.63). Pe captura de la p.64 (CPU, Sampled (Java), MainActivity): App 0 %, Others 11 %; în Top Down, main() de sus are Total 9 (100,00 %), Self 2, Children 7 (01 p.64, imagine). | Profiler monitorizează resursele, iar Logcat arată mesajele; în Profiler, Messages (LogCat) reunește mesajele (01 p.63, p.66). | 01 p.63–64 |
| N29 | Logcat și nivelurile Log | Afișează mesajele de log. Nivelul e dat de metoda apelată: Log.v (verbose), Log.d (debug), Log.i (info), Log.w (warning), Log.e (error). Apelul primește un TAG (String) și un mesaj; în exemplu, Log.e primește și o excepție. | Codul din blocul de mai jos (01 p.65). | Log.d și Log.e au aceeași formă de apel și nivel diferit. Excepția ca al treilea argument apare doar în exemplul cu Log.e; că e opțională e [inferat]. | 01 p.65–66 |
| N38 | Crearea unui AVD în trei pași | Creează un AVD în trei pași. (1) Select Hardware: categoria Phone, Pixel 2 (5,0 inch, 1080x1920, 420 dpi, cu Play Store). (2) System Image: fila Recommended, Nougat, API 25, Android 7.1.1, x86, Google Play. (3) Verify Configuration: AVD Name „Pixel 2 API 25”, Startup orientation Portrait, Camera Front Emulated și Back VirtualScene, Network Speed Full, Latency None, Boot option Quick boot, Multi-Core CPU 4; apoi Finish. | AVD „Pixel 2 API 25”: Pixel 2, Nougat cu API 25 (Android 7.1.1, x86) (01 p.62). | Pasul 1 fixează hardware-ul emulat, pasul 2 versiunea Android (API level), pasul 3 configurația (cameră, rețea, pornire, CPU) [inferat]. Boot option are Cold boot, Quick boot (selectat în captură) și Choose from snapshot (01 p.62). | 01 p.60–62 (capturi) |
| N39 | Device File Explorer | Afișează sistemul de fișiere al dispozitivului. Captura: emulatorul Pixel_2_API_25, Android 7.1.1, API 25; coloanele Name, Permissions, Date, Size (01 p.67). | data (drwxrwx--x), proc (dr-xr-xr-x), root (drwx------); property_contexts e fișier obișnuit (-rw-r--r--) (01 p.67). | Legături simbolice (lrwxrwxrwx): bugreports și charger, dar și d, etc, sdcard, var și vendor, care au aceeași permisiune în captură (01 p.67). Prima literă din permisiuni arată tipul: d director, l legătură, - fișier (din afara materialelor). Permisiunile r, w, x pentru proprietar, grup și alți utilizatori arată cine poate citi, scrie sau intra în director [inferat]. | 01 p.67 (captură); 01 p.63 (File system în Profiler) |

Codul Logcat din material (01 p.65):

```java
private static final String TAG = "MainActivity";
Log.d(TAG, "onCreate called");
Log.e(TAG, "Something failed", exception);
```

**Greșeli tipice**
- Concepție greșită: SDK Manager creează emulatoare → Corect: SDK Manager instalează componente, inclusiv categoria Emulators (01 p.56); dispozitivele virtuale se definesc în AVD Manager (01 p.59).
- Concepție greșită: adb construiește APK-ul → Corect: adb comunică cu dispozitivele (platform-tools, 01 p.55); APK-ul îl creează aapt din build-tools (01 p.55).
- Concepție greșită: orice emulator cere HAXM → Corect: slide-ul leagă HAXM de emularea x86/x64 și de procesorul cu virtualizare (01 p.58); lipsa cerinței la ARM e [inferat din structura textului]. Expansiunea HAXM și înlocuirea lui pe sistemele noi sunt din afara materialelor.


## C10 · UI, layouturi și controale

**Mini-recapitulare**
- ConstraintLayout cere „≥ 1 horizontal + 1 vertical constraint per view”; lipsa unei constrângeri face view-ul să sară în colțul din stânga sus la runtime, iar motivul layoutului e „Flat hierarchy, visual editor” (04 p.5) [exact].
- Interfața se construiește declarativ, în `res/layout/*.xml` („Describe WHAT it looks like”), sau programatic, în Java, la runtime („Build HOW, step by step”) (04 p.16) [exact]. `View` e widgetul, `ViewGroup` e containerul, iar ViewGroup extinde View (04 p.22–23).
- Evenimentul de tap trece de la View la Listener, apoi la callback-ul care rulează pe firul principal (04 p.36–37). Un singur `OnClickListener` are o metodă abstractă, deci poate fi lambda (04 p.47).

| ID | Comandă / cod / formulă / idee / principiu | Ce este și ce face | Exemple | Variante / flags / cazuri | Teorie (sursă) |
|---|---|---|---|---|---|
| P1 | ConstraintLayout | Layout care leagă fiecare view de margini sau de alte view-uri: „≥ 1 horizontal + 1 vertical constraint per view” [exact]. Scopul listat e „Flat hierarchy, visual editor”, iar la lipsa constrângerii „View jumps to top-left at runtime” [exact]. | În 04 p.5: Title și Send. În XML (04 p.6): `ImageView` cu `@+id/avatar`, 48dp / 48dp, legat de top și start; `TextView` cu `@+id/name`. | Chains, guidelines și bias (04 p.7); pentru child view se folosește `match_constraint`, nu `match_parent` (04 p.13). | 04 p.5–6 (citatele [exact]); 04 p.7; 04 p.13. |
| P2 | `app:layout_constraintTop_toTopOf`, `app:layout_constraintStart_toEndOf`, `layout_width="0dp"` | Atribute XML care plasează un view față de altul și îi lasă lățimea să ocupe spațiul rămas între constrângeri [inferat din cod]. | `app:layout_constraintTop_toTopOf="@id/avatar"`; `app:layout_constraintStart_toEndOf="@id/avatar"`; `app:layout_constraintEnd_toEndOf="parent"`. | „0dp” înseamnă match constraints în editor (04 p.9); exemplul din 04 p.6 are `48dp` pentru avatar. | 04 p.6 (codul [exact]); 04 p.9. |
| P3 | Chains / guidelines / bias (04 p.7) | Chain-ul distribuie un grup de view-uri; guideline-ul e o linie de aliniere invizibilă; bias-ul mută view-ul între constrângeri. | `spread`, `packed` pentru chains; `30%` pentru guideline; `bias = 0.3` (04 p.7). | Cele trei mecanisme sunt prezentate separat pe același slide [inferat]. | 04 p.7 (etichetele [exact]). |
| P4 | Keep hierarchies flat | „Fewer levels → faster measure & draw” [exact]: mai puține niveluri înseamnă măsurare și desenare mai rapide. | 04 p.8: trei LinearLayout-uri imbricate cu TextView și Button, înlocuite de un singur nivel ConstraintLayout cu TextView, Button, ImageView. | Contrast: „3 nested levels” vs „1 flat level” (04 p.8) [exact] – etichetele numerotate apar sub simbolurile ✗, respectiv ✓ [inferat din schemă]. | 04 p.8. |
| P5 | Fixed / Wrap content / Match constraints (Constraint Widget) | Cele trei moduri de dimensionare afișate în Layout Editor pentru width și height (04 p.9). | 04 p.10: wrap content pentru width și height; 04 p.11: wrap content pentru width, fixed height; 04 p.12: centrare orizontală. | `match_parent` nu e disponibil pentru child view: „Can't use match_parent on a child view, use match_constraint instead” [exact] (04 p.13). | 04 p.9–13. |
| P6 | Declarative XML vs programmatic Java | XML-ul descrie structura statică și are preview în designer; Java-ul construiește view-urile pas cu pas la runtime. | XML: „Describe WHAT it looks like”, „Layout editor preview”, `res/layout/*.xml`. Java: „Build HOW, step by step”, „Created at runtime”, `new TextView(this)` (04 p.16) [exact]. | XML e potrivit pentru „Static structure”, „Many screen sizes”, „Designer-friendly”; Java pentru „Views known at runtime”, „Server-driven content”, „Custom animations” (04 p.21) [exact]. | 04 p.16; 04 p.21. |
| P7 | `LinearLayout` + `TextView` + `Button` în XML | Layout declarativ vertical cu padding, care afișează textul „Hello!” și butonul „Tap me” (04 p.17). | Codul XML de mai jos; demo-ul din slide arată același ecran. | Atributele `match_parent`, `wrap_content`, `vertical`, `padding="16dp"` apar în exemplu [exact]. | 04 p.17 (codul și demo-ul). |
| P8 | `new LinearLayout(this)` + `setContentView(layout)` | Echivalentul programatic: se creează layoutul și view-urile în Java, se adaugă prin `addView`, apoi se setează conținutul activității. | `layout.setOrientation(LinearLayout.VERTICAL)`, `text.setText("Hello!")`, `layout.addView(text)`, `setContentView(layout)` (04 p.18). | Același rezultat vizual ca în XML (04 p.17–18) [inferat din demo]. | 04 p.18 (codul [exact]). |
| P9 | `View` / `ViewGroup` | `View` e clasa de bază pentru componente vizuale simple (widgeturi) și servește la proiectarea interfeței și gestionarea evenimentelor; `ViewGroup` extinde `View` și e baza controalelor complexe. Ambele sunt în `android.view` (04 p.22). | „Everything is a View” (04 p.23): ConstraintLayout, MaterialToolbar, LinearLayout sunt containere; ImageView, TextView, Button sunt widgeturi. | „ViewGroup = container”, „View = widget” (04 p.23) [exact]. | 04 p.22; 04 p.23. |
| P10 | Aceeași proprietate, două notații | Fiecare atribut XML are un corespondent setter în Java (04 p.20). | `android:text="Hi"` / `button.setText("Hi")`; `android:visibility="gone"` / `button.setVisibility(View.GONE)`; `android:enabled="false"` / `button.setEnabled(false)`. | `android:textSize="18sp"` / `button.setTextSize(18)`; unitatea `sp` apare doar în XML [inferat]. | 04 p.20 (tabelul [exact]). |
| P11 | `android.widget.*` | Pachetul care conține controalele: text static, text editabil, butoane, liste, progress bars (04 p.24). | Widgeturi uzuale: TextView, EditText, Button, ImageView, CheckBox, Switch, RadioButton, SeekBar (04 p.25). | „Lists” și „Progress bars” apar în lista pachetului (04 p.24) [exact]. | 04 p.24–25. |
| P12 | TextView / EditText / AutoCompleteTextView / Space | TextView afișează text static, read-only; EditText e control de input, iar `inputType` filtrează ce se poate tasta; AutoCompleteTextView extinde EditText și sugerează potriviri dintr-o listă; Space inserează spațiu gol între componente. | „Email / ana@ase.ro” pentru EditText; sugestii „Cluj-Napoca”, „Clinceni” pentru prefixul „Cl” (04 p.26). | „API 14+” e notat în dreptul lui „Space”, nu al lui „AutoCompleteTextView” (04 p.26) [inferat din pozițiile etichetelor]; textul de lângă AutoCompleteTextView e „Extends EditText and suggests matches from a list” (04 p.26) [exact]. | 04 p.26 (descrierile [exact]). |
| P13 | Button / RadioButton / CheckBox / ToggleButton / Switch | Button e buton standard care extinde TextView; RadioButton selectează exclusiv, de obicei grupat în RadioGroup, și extinde TextView; CheckBox permite selecție multiplă independentă; ToggleButton e buton cu două stări, pressed (ON) sau not (OFF); Switch e un toggle glisant între două stări. | Exemple din slide: Press / Cancel, Card / Cash, Wi-Fi / GPS, OFF / ON, Off / On (04 p.27). | „API 14+” pentru Switch (04 p.27) [exact]. | 04 p.27 (descrierile [exact]). |
| P14 | ImageView / ImageButton | ImageView afișează o imagine, de exemplu un drawable sau bitmap; ImageButton are comportament de buton cu imaginea drept conținut și extinde ImageView. | Iconițe și imagini în layout (04 p.28). | ImageButton e buton, nu simplă imagine [inferat din „Button behaviour with an image as its content”]. | 04 p.28 (descrierile [exact]). |
| P15 | ProgressBar / SeekBar | ProgressBar arată progresul: bară liniară cu limită superioară sau spinner infinit; SeekBar extinde ProgressBar și lasă utilizatorul să aleagă valoarea curentă prin glisarea cursorului (04 p.29). | „Determinate · max 100” cu 40%; „Indeterminate · no upper limit, cyclic”; SeekBar cu „Volume 60”. | `max 100` determină limita superioară [inferat]. | 04 p.29 (etichetele și descrierile [exact]). |
| P16 | AnalogClock / DatePicker / TimePicker | AnalogClock arată ora cu ace de ore și minute; DatePicker selectează data (zi, lună, an) în mod calendar sau spinner; TimePicker selectează ora în format 24h sau AM/PM. | Calendarul din 04 p.30 arată octombrie 2026; TimePicker arată „10:42 AM/PM”. | „deprecated since API 23” pentru AnalogClock (04 p.30) [exact]. | 04 p.30 (descrierile [exact]). |
| P17 | RadioGroup / Spinner | RadioGroup e container pentru RadioButton-uri: doar unul poate fi bifat odată. Spinner e o listă drop-down pentru alegerea unei valori, iar itemii vin de la un Adapter. | Card / Cash / Bank transfer în RadioGroup; Bucharest / Cluj-Napoca / Iași în Spinner (04 p.31). | Spinner-ul depinde de Adapter (C11) [inferat din „items come from an Adapter”]. | 04 p.31 (descrierile [exact]). |
| P18 | ListView / GridView / ExpandableListView | ListView e o listă verticală scrollabilă de itemi furnizați de un Adapter; GridView e o grilă bidimensională scrollabilă; ExpandableListView e o listă cu două niveluri, în care grupurile se extind pentru a arăta copiii. | Inbox / Sent / Drafts / Trash pentru ListView; cifrele 1–9 pentru GridView; Fruits / Apple, Banana și Vegetables / + pentru ExpandableListView (04 p.32). | La GridView coloanele se setează cu `numColumns` (04 p.32) [exact]. | 04 p.32 (descrierile [exact]). |
| P19 | Android Support Library (AndroidX / Material Components) | Biblioteci cu clase suplimentare, printre care ViewPager, DrawerLayout, RecyclerView, Floating button, Snackbar și Toolbar with motion (04 p.33). | Dependențele `com.google.android.material:material`, `androidx.recyclerview:recyclerview`, `androidx.viewpager2:viewpager2`, `androidx.drawerlayout:drawerlayout` (04 p.34). | `<version>` e un placeholder în slide, nu o versiune concretă [inferat]. | 04 p.33–34. |
| P20 | Lanțul unui tap | User taps → Touch event → Button (The touched View) → Listener → Your callback → Your code, care „Runs on main thread” (04 p.36). Gestionarea folosește interfețe listener (`View.OnClickListener`), metode (`onClick()`) și înregistrare (`setOnClickListener()`) (04 p.37). | Un tap pe buton declanșează `onClick(View v)` (04 p.37, p.43). | Listenerul se poate scrie în cinci feluri: Activity implements, clasă separată, clasă anonimă, lambda, `android:onClick` în XML (04 p.43). | 04 p.36; 04 p.37; 04 p.43. |
| P21 | `setOnClickListener(v -> ...)` | Lambda-ul e corpul callback-ului `onClick`; funcționează pentru că `OnClickListener` are o singură metodă abstractă, deci e interfață funcțională. `this` rămâne activitatea, spre deosebire de clasa anonimă (04 p.47). | `plus.setOnClickListener(v -> { count++; counter.setText(String.valueOf(count)); })` (04 p.38). | Variante: `button.setOnClickListener(this::onSaveClicked)` pentru handleri lungi (04 p.47); `Activity implements View.OnClickListener` cu `if / else` pe `view.getId()`, nu `switch`, pentru că valorile `R.id` nu sunt constante compile-time în Gradle-urile recente (04 p.44). | 04 p.38; 04 p.44; 04 p.47. |
| P22 | findViewById vs View Binding | findViewById caută fiecare view la runtime; ID greșit sau cast greșit duce la crash runtime. View Binding generează clasa la build, e type-safe și null-safe, iar fiecare view cu id devine câmp (04 p.41). | `android { buildFeatures { viewBinding = true } }`; `ActivityMainBinding.inflate(getLayoutInflater())`; `setContentView(binding.getRoot())`; `binding.sendButton.setOnClickListener(v -> send())` (04 p.42). | Alți listeneri: `setOnLongClickListener`, `setOnCheckedChangeListener`, `addTextChangedListener` (TextWatcher), `setOnSeekBarChangeListener`, `setOnEditorActionListener` pentru tasta „Done” (04 p.40). `android:onClick` cere semnătura exactă `public void methodName(View view)`, e verificat la runtime prin reflexie și nu ajunge la Fragment (04 p.48). | 04 p.40–42; 04 p.48. |

Cod din material (sursa e indicată deasupra fiecărui bloc):

```xml
<!-- 04 p.6 -->
<ImageView
    android:id="@+id/avatar"
    android:layout_width="48dp"
    android:layout_height="48dp"
    app:layout_constraintTop_toTopOf="parent"
    app:layout_constraintStart_toStartOf="parent" />
<TextView
    android:id="@+id/name"
    android:layout_width="0dp"
    android:layout_height="wrap_content"
    app:layout_constraintTop_toTopOf="@id/avatar"
    app:layout_constraintStart_toEndOf="@id/avatar"
    app:layout_constraintEnd_toEndOf="parent" />
```

```xml
<!-- 04 p.17 -->
<LinearLayout
    android:layout_width="match_parent"
    android:layout_height="match_parent"
    android:orientation="vertical"
    android:padding="16dp">
    <TextView
        android:layout_width="wrap_content"
        android:layout_height="wrap_content"
        android:text="Hello!" />
    <Button
        android:layout_width="wrap_content"
        android:layout_height="wrap_content"
        android:text="Tap me" />
</LinearLayout>
```

```java
// 04 p.18
LinearLayout layout = new LinearLayout(this);
layout.setOrientation(LinearLayout.VERTICAL);
TextView text = new TextView(this);
text.setText("Hello!");
Button button = new Button(this);
button.setText("Tap me");
layout.addView(text);
layout.addView(button);
setContentView(layout);
```

```text
// 04 p.20
android:text="Hi"         -> button.setText("Hi");
android:textSize="18sp"   -> button.setTextSize(18);
android:visibility="gone" -> button.setVisibility(View.GONE);
android:enabled="false"   -> button.setEnabled(false);
```

```java
// 04 p.38
private int count = 0;
Button plus = findViewById(R.id.plus);
TextView counter = findViewById(R.id.counter);
plus.setOnClickListener(v -> {
    count++;
    counter.setText(String.valueOf(count));
});
```

```java
// 04 p.39
String name = nameInput.getText().toString().trim();
if (name.isEmpty()) {
    nameInput.setError("Required");
    return;
}
Toast.makeText(this, "Hi " + name, Toast.LENGTH_SHORT).show();
```

```groovy
// 04 p.42
// build.gradle (module)
android {
    buildFeatures { viewBinding = true }
}
```

```java
// 04 p.42
private ActivityMainBinding binding;
@Override
protected void onCreate(Bundle savedInstanceState) {
    super.onCreate(savedInstanceState);
    binding = ActivityMainBinding.inflate(getLayoutInflater());
    setContentView(binding.getRoot());
    binding.sendButton.setOnClickListener(v -> send());
}
```

**Greșeli tipice**
- ConstraintLayout fără cel puțin o constrângere orizontală și una verticală: view-ul ajunge în colțul din stânga sus la runtime (04 p.5).
- `match_parent` pe child view în loc de `match_constraint` (04 p.13).
- Confundarea containerelor cu widgeturile: ViewGroup e container și extinde View, nu invers (04 p.22–23).
- `android:onClick` cu metodă inexistentă sau cu semnătură greșită: eroarea se vede doar la primul tap, nu la compilare (04 p.48).


## C11 · Adaptoare și liste

**Mini-recapitulare**
- Adaptorul face legătura între sursa de date și elementele unei colecții și creează câte un View pentru fiecare element (05 p.5–6). ListView-ul afișează și derulează rândurile, iar `lv.setAdapter(adapter)` le conectează (05 p.8).
- ArrayAdapter e pentru un rând cu o linie de text, SimpleAdapter pentru mai multe valori text, iar BaseAdapter plus ViewHolder pentru layouturi proprii, imagini sau logică proprie (05 p.9).
- RecyclerView reciclează rândurile ieșite de pe ecran: „1000 views in a ScrollView” versus „~12 views with RecyclerView” (05 p.20) [exact]. Are patru componente: RecyclerView, Adapter, ViewHolder, LayoutManager (05 p.22).

| ID | Comandă / cod / formulă / idee / principiu | Ce este și ce face | Exemple | Variante / flags / cazuri | Teorie (sursă) |
|---|---|---|---|---|---|
| R1 | Adapter (Adaptor) | „Used to manage the connection between a data source and the elements of a collection”, folosit de controalele listă pentru afișarea datelor și „Creates a View for each element from the data source” (05 p.6) [exact]. | Surse de date: Array, ArrayList, Cursor (05 p.5). Controale complexe (AdapterView): ListView, GridView, Spinner (05 p.5). | Layoutul rândului poate fi user defined sau implicit, `android.R.layout.*`, de exemplu `simple_spinner_dropdown_item` și `simple_list_item_1` (05 p.5). | 05 p.5–6. |
| R2 | Resurse predefinite pentru liste | View-urile din `android.R.layout.*` oferă rânduri cu una sau două linii de text și variante de selecție (05 p.7). | `simple_spinner_item`: single line text; `simple_spinner_dropdown_item`: single line text with selection support; `simple_list_item_1`: single line text; `simple_list_item_2`: text displayed with two lines. | Variante: `android.R.layout.simple_list_item_simple_choice` (selecție exclusivă), `simple_list_item_multiple_choice`, `simple_expandable_list_item_1`, `simple_expandable_list_item_2` (05 p.7) [exact]. | 05 p.7 (tabelul [exact]). |
| R3 | `lv.setAdapter(adapter)` / `adapter.notifyDataSetChanged()` | Prima legătură adaptorul de ListView; a doua reîmprospătează rândurile după modificarea datelor (05 p.8). | Data source: Array, List sau Map objects; Adapter: „Creates a View for each item”; ListView: „Displays and scrolls the rows” (05 p.8) [exact]. | Legătura cu actualizările din RecyclerView: vezi R17 [inferat]. | 05 p.8 (codul [exact]). |
| R4 | Alegerea adaptorului | ArrayAdapter când fiecare rând arată o linie de text; SimpleAdapter când rândul are mai multe valori text; BaseAdapter plus ViewHolder pentru layout propriu, imagini sau logică proprie (05 p.9). | ArrayAdapter afișează String-ul sau `toString()`-ul obiectului; SimpleAdapter „Maps keys to view IDs”; BaseAdapter „You set each view in getView()” (05 p.9) [exact]. | Tabelul din slide compară „Use it when” și „How data reaches the row” (05 p.9). | 05 p.9 (tabelul [exact]). |
| R5 | Modelul `Country` + `toString()` | Clasa model are `name`, `population` și `flag`; `toString()` returnează textul folosit de ArrayAdapter pentru obiecte. | `return "Name: " + name + ", population: " + population;` (05 p.10) [exact]. | Cu String-uri: `ArrayAdapter<String>` cu `android.R.layout.simple_list_item_1`; cu obiecte: `ArrayAdapter<Country>`—„Each row shows the object's toString() result” (05 p.11) [exact]. | 05 p.10–11. |
| R6 | SimpleAdapter în doi pași | Pasul 1 transformă obiectele în hărți (un map = un rând); pasul 2 potrivește cheile cu ID-urile view-urilor după poziție (05 p.12–13). | `row.put(NAME, country.getName())`; `row.put(POPULATION, String.valueOf(country.getPopulation()))`; `String[] from = {NAME, POPULATION}`; `int[] to = {android.R.id.text1, android.R.id.text2}`; `new SimpleAdapter(this, data, android.R.layout.simple_list_item_2, from, to)`. | Populația e convertită la String pentru că harta stochează valori String (05 p.12) [exact]. | 05 p.12–13 (codul [exact]). |
| R7 | BaseAdapter: patru metode | `getCount()` returnează numărul de itemi; `getItem(int position)` itemul de la poziție; `getItemId(int position)` ID-ul; `getView(...)` View-ul rândului, prin inflare sau reutilizare și setarea datelor (05 p.14). | `return countries.size();`, `return countries.get(position);`, `return position;` (05 p.14). | `getView(int position, View convertView, ViewGroup parent)` e locul unde se folosește convertView [inferat]. | 05 p.14 (tabelul [exact]). |
| R8 | `res/layout/element_lista.xml` | Layout propriu pentru rând: ImageView `imageViewFlag`, TextView `textViewName`, TextView `textViewPopulation`, într-un LinearLayout orizontal cu unul vertical în interior (05 p.15). | Rândul exemplu: „Romania”, „19,544,000 people” și steagul (05 p.15). | Structura e simplificată în slide; XML-ul complet e în notele prezentatorului (05 p.15) [exact]. | 05 p.15. |
| R9 | ViewHolder în `getView()` | ViewHolder ține referințele către view-urile rândului; când `convertView == null` se inflatează layoutul, se fac `findViewById` și `setTag(holder)`, altfel se recuperează cu `getTag()` (05 p.16–18). | `holder.flag.setImageBitmap(country.getFlag())`; `holder.name.setText(country.getName())`; `holder.population.setText(country.getPopulation() + " people")` (05 p.17). | „ViewHolder avoids repeated view lookups” (05 p.18) [exact]. CountryAdapter ține lista și `LayoutInflater.from(context)` (05 p.16). | 05 p.16–18. |
| R10 | De ce RecyclerView | „1000 views in a ScrollView” față de „~12 views with RecyclerView” (05 p.20) [exact]; rândurile sunt reciclate când ies de pe ecran (05 p.21). | Patru componente: RecyclerView = scrolling container; Adapter = creates and binds rows; ViewHolder = holds one row’s views; LayoutManager = linear, grid, staggered (05 p.22) [exact]. | Diferența de număr e ilustrată în slide; mecanismul reciclării e [inferat] din „Recycled when off-screen” (05 p.21). | 05 p.20–22. |
| R11 | `item_note.xml` și clasa `Note` | Rândul are două TextViews cu id-urile `title` și `date`; modelul `Note` are `id`, `title`, `date`, getters și `equals()` (05 p.23–24). | `android:textAppearance="?attr/textAppearanceTitleMedium"` pentru titlu; `?attr/textAppearanceBodySmall` pentru dată (05 p.23). | `equals()` e necesar comparației de conținut din DiffUtil (05 p.24, p.31) [inferat]. | 05 p.23–24; 05 p.31. |
| R12 | `NoteViewHolder` | Extinde `RecyclerView.ViewHolder`, ține binding-ul rândului și expune `bind(Note)` care pune datele în view-uri; e `static`, deci nu ține o referință la Activity (05 p.25). | `super(b.getRoot())`; `b.title.setText(note.getTitle())`; `b.date.setText(note.getDate())` (05 p.25). | „Caches row views”, „Uses View Binding”, „static: no Activity leak” (05 p.25) [exact]. | 05 p.25. |
| R13 | `RecyclerView.Adapter<NoteViewHolder>` | `onCreateViewHolder` inflates.rândul prin `ItemNoteBinding.inflate(...)`; `onBindViewHolder` apelează `h.bind(notes.get(pos))`; `getItemCount()` returnează `notes.size()` (05 p.26). | `LayoutInflater.from(parent.getContext()), parent, false` în `onCreateViewHolder` (05 p.26). | Adapterul primește `List<Note>` în constructor [inferat din cod]. | 05 p.26 (codul [exact]). |
| R14 | Când se cheamă fiecare metodă | `onCreateViewHolder` rulează „Only a few times”; `onBindViewHolder` „Every time a row appears”; rândul reciclat „reused rows go back to binding” (05 p.27) [exact]. | Un rând care revine pe ecran trece prin binding, nu printr-o nouă inflare [inferat]. | Regula „Create rarely, bind often” (05 p.36) [exact]. | 05 p.27; 05 p.36. |
| R15 | `setLayoutManager` + `setAdapter` | În Activity se setează LayoutManager-ul și adaptorul pentru listă (05 p.28). | `binding.list.setLayoutManager(new LinearLayoutManager(this)); binding.list.setAdapter(new NoteAdapter(notes));` (05 p.28). | „Always set a LayoutManager” (05 p.36) [exact]; fără el lista nu știe cum să aranjeze rândurile [inferat]. | 05 p.28; 05 p.36. |
| R16 | Click pe rând prin callback | Adapterul expune interfața `OnNoteClick`, ViewHolder-ul pune `setOnClickListener` pe rădăcina rândului, iar Activity decide ce se întâmplă (05 p.29). | `b.getRoot().setOnClickListener(v -> listener.onClick(note));`; `adapter = new NoteAdapter(notes, note -> openDetail(note.getId()));` (05 p.29). | „Adapter exposes an interface”, „Activity decides what to do” (05 p.29) [exact]. | 05 p.29. |
| R17 | `notifyDataSetChanged()` vs ListAdapter + DiffUtil | `notifyDataSetChanged()` „Rebinds everything”, fără animații și cu pierderea fluidității derulării; ListAdapter + DiffUtil „Computes the difference”, animates changes și se actualizează cu `submitList(newList)` (05 p.30) [exact]. | `areItemsTheSame(Note a, Note b)` compară `a.getId() == b.getId()`; `areContentsTheSame(Note a, Note b)` compară `a.equals(b)` (05 p.31). | DifUtil e util când rândurile au identitate stabilă [inferat]. | 05 p.30–31. |
| R18 | Layout manageri | LinearLayoutManager e vertical sau orizontal; GridLayoutManager are coloane fixe; StaggeredGridLayoutManager acceptă înălțimi variabile (05 p.32). | `new GridLayoutManager(this, 2)`; `new StaggeredGridLayoutManager(2, StaggeredGridLayoutManager.VERTICAL)` (05 p.33). | Alegerea managerului schimbă dispunerea, nu datele [inferat]. | 05 p.32–33. |
| R19 | Finisări pentru listă | DividerItemDecoration pentru separatori; ItemTouchHelper pentru swipe to delete; mesaj pentru lista goală; `?attr/selectableItemBackground` pentru feedback ripple (05 p.34). | `new ItemTouchHelper.SimpleCallback(0, ItemTouchHelper.LEFT / ItemTouchHelper.RIGHT)` și `onSwiped(...)` care apelează `deleteAt(h.getBindingAdapterPosition())` (05 p.35). | `onMove(...)` returnează `false`, deci drag-ul nu e activat în exemplu [inferat din cod]. | 05 p.34–35. |
| R20 | Ce acoperă unitatea | Rezumatul slide-ului listează: ArrayAdapter, SimpleAdapter, BaseAdapter, RecyclerView.Adapter (Adapters); ListView, Spinner, GridView (Lists); event handlers via callbacks (Selection event); Parcelable / Serializable implementation (Serialization) (05 p.3). | „Key takeaways”: rows are recycled; create rarely, bind often; always set a LayoutManager; clicks via callbacks; ListAdapter + DiffUtil (05 p.36) [exact]. | Slide-ul de sumar nu detaliază Parcelable / Serializable, deci detaliile lor sunt din afara materialelor. | 05 p.3; 05 p.36. |

Cod din material (sursa e indicată deasupra fiecărui bloc):

```java
// 05 p.8
lv.setAdapter(adapter);             // Connect the adapter to the list
adapter.notifyDataSetChanged();     // Refresh the rows after the data changes
```

```java
// 05 p.11
String[] countries = {"Romania", "Bulgaria", "Greece"};
ArrayAdapter<String> adapter = new ArrayAdapter<>(
        this, android.R.layout.simple_list_item_1, countries);
lv.setAdapter(adapter);
```

```java
// 05 p.13
String[] from = {NAME, POPULATION};
int[] to = {android.R.id.text1, android.R.id.text2};
SimpleAdapter adapter = new SimpleAdapter(
        this, data, android.R.layout.simple_list_item_2, from, to);
lv.setAdapter(adapter);
```

```java
// 05 p.17 - getView cu ViewHolder
if (convertView == null) {
    convertView = layoutInflater.inflate(R.layout.element_lista, parent, false);
    holder = new ViewHolder();
    holder.flag = convertView.findViewById(R.id.imageViewFlag);
    holder.name = convertView.findViewById(R.id.textViewName);
    holder.population = convertView.findViewById(R.id.textViewPopulation);
    convertView.setTag(holder);
} else {
    holder = (ViewHolder) convertView.getTag();
}
Country country = getItem(position);
holder.flag.setImageBitmap(country.getFlag());
holder.name.setText(country.getName());
holder.population.setText(country.getPopulation() + " people");
return convertView;
```

```java
// 05 p.26
public class NoteAdapter extends RecyclerView.Adapter<NoteViewHolder> {
    private final List<Note> notes;
    @Override
    public NoteViewHolder onCreateViewHolder(ViewGroup parent, int type) {
        return new NoteViewHolder(ItemNoteBinding.inflate(
                LayoutInflater.from(parent.getContext()), parent, false));
    }
    @Override
    public void onBindViewHolder(NoteViewHolder h, int pos) {
        h.bind(notes.get(pos));
    }
    @Override
    public int getItemCount() { return notes.size(); }
}
```

```java
// 05 p.29
public interface OnNoteClick {
    void onClick(Note note);
}
// in NoteViewHolder.bind()
b.getRoot().setOnClickListener(v -> listener.onClick(note));
// in the Activity
adapter = new NoteAdapter(notes, note -> openDetail(note.getId()));
```

```java
// 05 p.31
static final DiffUtil.ItemCallback<Note> DIFF =
        new DiffUtil.ItemCallback<Note>() {
    public boolean areItemsTheSame(Note a, Note b) {
        return a.getId() == b.getId();
    }
    public boolean areContentsTheSame(Note a, Note b) {
        return a.equals(b);
    }
};
```

```java
// 05 p.33
list.setLayoutManager(new LinearLayoutManager(this));
list.setLayoutManager(new GridLayoutManager(this, 2));
list.setLayoutManager(new StaggeredGridLayoutManager(
        2, StaggeredGridLayoutManager.VERTICAL));
```

```java
// 05 p.35
new ItemTouchHelper(new ItemTouchHelper.SimpleCallback(
        0, ItemTouchHelper.LEFT | ItemTouchHelper.RIGHT) {
    @Override
    public boolean onMove(RecyclerView rv, RecyclerView.ViewHolder a,
                          RecyclerView.ViewHolder b) {
        return false;
    }
    @Override
    public void onSwiped(RecyclerView.ViewHolder h, int direction) {
        deleteAt(h.getBindingAdapterPosition());
    }
}).attachToRecyclerView(binding.list);
```

**Greșeli tipice**
- ScrollView cu 1000 de elemente în loc de RecyclerView: slide-ul compară 1000 de view-uri cu aproximativ 12 (05 p.20).
- RecyclerView fără LayoutManager (05 p.36).
- `notifyDataSetChanged()` când diferențele contează: slide-ul indică ListAdapter + DiffUtil ca alternativă animată (05 p.30–31).
- Adaptor care nu reutilizează rândul prin `convertView` / ViewHolder: „ViewHolder avoids repeated view lookups” (05 p.18) [exact].


## C12 · Async și background work

**Mini-recapitulare**
- Firul principal primește input (touch, keys), rulează callbackuri (`onClick`, `onCreate`) și desenează cadrul (measure, layout, draw), „Repeats ~60–120 times per second” (06 p.5) [exact]. Un cadru la 60 Hz înseamnă 16 ms, iar „5 s blocked → ANR dialog” (06 p.6) [exact].
- Munca lungă, rețeaua, baza de date și fișierele merg pe background; view-urile, dialogurile și toast-urile rămân pe main thread (06 p.10).
- `Handler.post()` pune un Runnable în MessageQueue, Looper-ul ia următoarea sarcină și o rulează pe firul lui (06 p.18). WorkManager e pentru lucru garantat, care supraviețuiește ieșirii din aplicație și repornirii (06 p.22).

| ID | Comandă / cod / formulă / idee / principiu | Ce este și ce face | Exemple | Variante / flags / cazuri | Teorie (sursă) |
|---|---|---|---|---|---|
| T1 | Main thread (firul principal) | „One thread draws everything” (06 p.4) [exact]: primește touch și taste, rulează callbackurile și face measure, layout, draw pentru fiecare cadru. | 06 p.5: Input (Touch, keys) → Your callbacks (`onClick`, `onCreate`…) → Draw frame (Measure, layout, draw). | „Repeats ~60–120 times per second” (06 p.5) [exact]. | 06 p.4–5. |
| T2 | 16 ms / 5 s | „16 ms per frame at 60 Hz” și „5 s blocked → ANR dialog” (06 p.6) [exact]: un cadru durează 16 ms la 60 Hz, iar blocarea firului principal pentru 5 s duce la dialogul ANR. | 06 p.7 arată trei stări: Smooth (work in background), Frozen (main thread blocked), ANR („Close app / Wait”). | Cele două cifre sunt constante de referință în slide, nu rezultate ale unui calcul [inferat]. | 06 p.6–7. |
| T3 | ANR (Application Not Responding) | Pentru o activitate în foreground, ANR apare când aplicația nu răspunde la un input event sau BroadcastReceiver în 5 secunde; fără activitate în foreground, când BroadcastReceiver-ul nu termină execuția într-un timp considerabil (06 p.8). | Evenimente de input: key press, screen touch (06 p.8). | Blogul din slide dă două condiții distincte, cu și fără activitate în foreground (06 p.8) [exact]. | 06 p.8 (textul [exact]); 06 p.7. |
| T4 | Cauze ale blocării main thread-ului | Operații I/O lente, calcul lung, apel binder sincron către alt proces, așteptare la un bloc synchronized, deadlock cu alt fir (06 p.9). | „The main thread is in a deadlock with another thread, either in your process or via a binder call” (06 p.9) [exact]. | Lista e diagnostico, nu prescripție: fiecare cauză e doar enumerată în slide [inferat]. | 06 p.9 (lista [exact]). |
| T5 | Main thread only vs Background thread | Pe main thread: touch UI views, dialoguri, toasturi și muncă scurtă / rapidă; pe background: rețeaua („required”), baza de date, fișierele și calculul greu (06 p.10). | „Network (required)” e singura sarcină marcată ca obligatoriu în background (06 p.10) [exact]. | „Short, fast work” vs „Heavy computation” (06 p.10) [exact]. | 06 p.10. |
| T6 | `new Thread(() -> ...)` + `runOnUiThread(...)` | Un Thread simplu rulează munca în background, iar `runOnUiThread` readuce actualizarea pe firul principal (06 p.13). | `String data = download(url);` apoi `runOnUiThread(() -> resultText.setText(data));` (06 p.13). | „Simple to write”, „New thread every time”, „No lifecycle awareness” (06 p.13) [exact]. | 06 p.13 (codul [exact]). |
| T7 | Problemele thread-urilor brute | Creare nelimitată (threads are expensive), oprire grea, leak-uri de memorie (lambda ține Activity) și rezultat pentru o activitate dispărută după rotație (06 p.14). | Remediile asociate în slide: Executors / thread pools; `Future/ExecutorService.shutdownNow()`; ViewModel / WeakReference; ViewModel pentru rotație (06 p.14). | „so background work doesn't pin the Activity” (06 p.14) [exact]. | 06 p.14. |
| T8 | `ExecutorService` + `Handler` pe main | Task-ul merge în pool, iar rezultatul revine pe firul principal prin `main.post(...)` (06 p.15–16). | `Executors.newFixedThreadPool(4)`; `new Handler(Looper.getMainLooper())`; `dao.getAllSync();` pe worker; `adapter.submitList(notes)` în `main.post(...)` (06 p.15). | „postValue() does the last hop for you” (06 p.16) [exact]; diagrama arată Main thread → Thread pool → Main thread. | 06 p.15–16. |
| T9 | Looper / MessageQueue / Handler | `Handler.post()` adaugă un Runnable în MessageQueue; Looper-ul ia următoarea sarcină; `run()` se execută pe firul Looper-ului (06 p.18). | 06 p.18: Handler.post → MessageQueue (Waiting tasks) → Looper (Takes the next task) → run() (On the Looper’s thread). | Un Handler e legat de firul pe care a fost creat [inferat din „the thread where the Handler was created”, 06 p.19]. | 06 p.18; 06 p.19. |
| T10 | Metodele Handler | `post()` adaugă Runnable la coadă; `sendMessage()` pune un mesaj la coada firului unde a fost creat Handler-ul; `obtainMessage()` ia un Message din poolul global; `handleMessage()` e pentru subclase; `getMainLooper()` returnează Looper-ul principal; `dispatchMessage()` tratează mesajul pe firul unde e apelat (06 p.19). | Definițiile sunt date una câte una în slide, cu „message queue”, „global message pool” și „main thread” (06 p.19) [exact]. | `sendMessage()` pune mesajul „onto the end of the message queue” (06 p.19) [exact]. | 06 p.19 (textul [exact]). |
| T11 | `postDelayed` pentru sarcină repetată | Runnable-ul își reprogramează propriul apel cu `handler.postDelayed(this, 1000)`; `handler.post(tick)` pornește la `onStart`, iar `handler.removeCallbacks(tick)` oprește la `onStop` (06 p.20). | Codul complet e în blocul de mai jos; exemplul actualizează un ceas („updateClock()”). | Intervalul `1000` e în milisecunde [inferat]; slide-ul nu explică unitatea. | 06 p.20 (codul [exact]). |
| T12 | De ce WorkManager | „Guaranteed” – „Survives app exit & reboot”; „Constraints” – „Network, charging, battery”; „Retries” – „Backoff on failure”; „One-time or periodic” – „Min. every 15 minutes” (06 p.22, etichetele [exact]). | Munca periodică din 06 p.24 are 12 ore, peste minimul de 15 minute. | „Min. every 15 minutes” e limita inferioară pentru periodic work [inferat]. | 06 p.22 (etichetele separate [exact]). |
| T13 | `Worker` / `doWork()` | `SyncWorker extends Worker`; `doWork()` rulează „already on a background thread” și întoarce `Result.success()` sau `Result.retry()` când prinde `IOException` (06 p.23). | `uploadNotes();` în `try`, `return Result.retry();` în `catch (IOException e)` (06 p.23). | `Result.success()` e calea de succes; `Result.retry()` e pentru eșecul prins [inferat din cod]. | 06 p.23 (codul [exact]). |
| T14 | Programare cu constrângeri și periodicitate | `Constraints.Builder` cere rețea conectată și baterie nu scăzută; `PeriodicWorkRequest.Builder(SyncWorker.class, 12, TimeUnit.HOURS)` construiește cererea; `enqueueUniquePeriodicWork("sync", ExistingPeriodicWorkPolicy.KEEP, sync)` o introduce (06 p.24). | `setRequiredNetworkType(NetworkType.CONNECTED)`; `setRequiresBatteryNotLow(true)` (06 p.24). | `KEEP` păstrează munca existentă cu același nume [inferat din numele politicii]. | 06 p.24 (codul [exact]). |
| T15 | Alegerea uneltii | Main thread pentru update views și logică scurtă; ExecutorService pentru muncă scurtă cât ecranul e deschis; WorkManager când trebuie să se termine chiar și după închidere; Foreground service pentru muncă îndelungată vizibilă (music, navigation); AlarmManager pentru alarme la oră exactă, reminderi de calendar (06 p.26). | Tabelul din slide pune fiecare unealtă cu cazul ei de utilizare (06 p.26) [exact]. | „Must finish, even after app exit” e criteriul care diferențiază WorkManager de ExecutorService [inferat]. | 06 p.26 (tabelul [exact]). |
| T16 | AsyncTask (obsolete) | Clasă abstractă `AsyncTask<paramsType, progressType, resultType>`, apelată prin `execute(params)`; nu acceptă primitive, doar obiecte (06 p.27). | Schema din 06 p.29: „UI THREAD” [exact] – 1 `onPreExecute()`, 4 `onProgressUpdate()`, 5 `onPostExecute()`; „SECONDARY THREAD” [exact] – 2 `doInBackground()`, 3 `publishProgress()`. Repartizarea rezultă din gruparea și numerotarea de pe slide [inferat]. | Eticheta slide-ului e „AsyncTask class -obsolete” (06 p.27) [exact]. | 06 p.27 (eticheta [exact]); 06 p.29 (etichetele [exact], repartizarea pe thread [inferat]). |
| T17 | Metodele AsyncTask | `onPreExecute()` e prima metodă executată după inițializarea apelului, pe UI thread (06 p.28; 06 p.29); `doInBackground()` face procesarea grea, asincron; `onProgressUpdate()` afișează progresul trimis prin `publishProgress()`; `onPostExecute()` e chemat după terminarea lui `doInBackground` și primește rezultatul (06 p.28, p.31–34). | `class HeavyTask extends AsyncTask<String,Double,Bitmap>` (06 p.30) [exact]; `publishProgress((Double)values);` în `doInBackground` (06 p.30). | Cele trei tipuri parametrice corespund intrării, progresului și rezultatului [inferat din declarație și din paginile 32–34]. | 06 p.28; 06 p.29 (pentru apartenența lui `onPreExecute()` la UI thread); 06 p.30–34. |
| T18 | Reguli de bază | „Never block the main thread”, „Views only on main thread”, „Share one thread pool”, „Handler posts to a Looper”, „WorkManager for guaranteed work” (06 p.35) [exact]. | Lista celor cinci reguli e „Key takeaways” în slide (06 p.35). | Regulile sunt generalizări ale paginilor anterioare [inferat]. | 06 p.35. |

Cod din material (sursa e indicată deasupra fiecărui bloc):

```java
// 06 p.13
new Thread(() -> {
    // worker thread
    String data = download(url);
    // back to the main thread
    runOnUiThread(() -> resultText.setText(data));
}).start();
```

```java
// 06 p.15
private final ExecutorService io = Executors.newFixedThreadPool(4);
private final Handler main = new Handler(Looper.getMainLooper());
void loadNotes() {
    io.execute(() -> {
        List<Note> notes = dao.getAllSync();   // worker
        main.post(() -> adapter.submitList(notes));   // main
    });
}
```

```java
// 06 p.20
private final Handler handler = new Handler(Looper.getMainLooper());
private final Runnable tick = new Runnable() {
    @Override
    public void run() {
        updateClock();
        handler.postDelayed(this, 1000);
    }
};
@Override
protected void onStart() {
    super.onStart();
    handler.post(tick);
}
@Override
protected void onStop() {
    super.onStop();
    handler.removeCallbacks(tick);
}
```

```java
// 06 p.23
public class SyncWorker extends Worker {
    public SyncWorker(@NonNull Context ctx, @NonNull WorkerParameters p) {
        super(ctx, p);
    }
    @NonNull
    @Override
    public Result doWork() {        // already on a background thread
        try {
            uploadNotes();
            return Result.success();
        } catch (IOException e) {
            return Result.retry();
        }
    }
}
```

```java
// 06 p.24
Constraints constraints = new Constraints.Builder()
        .setRequiredNetworkType(NetworkType.CONNECTED)
        .setRequiresBatteryNotLow(true)
        .build();
PeriodicWorkRequest sync = new PeriodicWorkRequest.Builder(
        SyncWorker.class, 12, TimeUnit.HOURS)
        .setConstraints(constraints)
        .build();
WorkManager.getInstance(context).enqueueUniquePeriodicWork(
        "sync", ExistingPeriodicWorkPolicy.KEEP, sync);
```

```java
// 06 p.27 - semnătura claselor AsyncTask
AsyncTask<paramsType, progressType, resultType>
doInBackground(paramsType... pars)
onProgressUpdate(progressType...pars)
onPostExecute(resultType par)
onPreExecute()
execute(params)
```

```java
// 06 p.30
class HeavyTask extends AsyncTask<String,Double,Bitmap> {
    @Override
    protected void onPreExecute() {
        super.onPreExecute();
    }
    @Override
    protected Bitmap doInBackground(String... params) {
        publishProgress((Double)values);
        return null;
    }
    @Override
    protected void onProgressUpdate(Double... values) {
        super.onProgressUpdate(values);
    }
    @Override
    protected void onPostExecute(Bitmap bitmap) {
        super.onPostExecute(bitmap);
    }
}
```

**Greșeli tipice**
- Muncă de rețea sau calcul greu pe firul principal: slide-ul le pune explicit pe background (06 p.10).
- Actualizarea view-urilor direct de pe worker: regula e „Views only on main thread” (06 p.35) [exact].
- Thread nou pentru fiecare sarcină: slide-ul asociază problema „Unbounded creation” cu Executors / thread pools (06 p.14).
- WorkManager folosit pentru muncă de 15 minute sau mai scurtă: minimul pentru periodic work e 15 minute (06 p.22).

## Recapitulare

**Î:** Ce secvență de tranziții leagă stările din diagrama ciclului de viață (Activity lifecycle) de la p.30, de la Created până la Destroyed?

**R:** Created -onStart()-> Started -onResume()-> Resumed -onPause()-> Paused -onStop()-> Stopped -onDestroy()-> Destroyed. Pe diagramă mai există Paused -onResume()-> Resumed și Stopped -onRestart(), onStart()-> Started. (02 p.30) (C7)

**Î:** Care tip de memorie flash (flash memory) se folosește pentru codul care se execută, și care pentru stocarea datelor cu cost redus?

**R:** NOR, pentru citire rapidă a codului care rulează; NAND, optimizat pentru cost redus la stocarea datelor. (01 p.19) (C1)

**Î:** De ce e greșită afirmația: „Un intent implicit (implicit intent) numește clasa activității țintă, la fel ca intentul explicit”?

**R:** Intentul explicit identifică ținta prin numele clasei. Intentul implicit nu numește clasa; sistemul caută ținta prin intent-filter, deci ținta e aleasă prin potrivirea filtrului [inferat]. (02 p.36) (C8)

**Î:** Care unealtă din Android Studio arată sistemul de fișiere al emulatorului, și care arată mesajele de log live?

**R:** Device File Explorer arată sistemul de fișiere; Logcat arată mesajele de log live. (01 p.67; 01 p.53) (C9)

**Î:** De ce e greșită afirmația: „Dispozitivul Android rulează direct fișierele .class produse de javac”?

**R:** javac produce bytecode Java (Java bytecode) în .class. Unealta dx convertește .class în bytecode Dalvik (Dalvik bytecode) în .dex, iar pe dispozitiv rulează ART, care compilează .dex în .elf înainte de execuție. (01 p.47; 01 p.49; 01 p.51) (C3)

**Î:** Cum se declară în manifest permisiunea CAMERA, și față de ce element stă declarația?

**R:** Ca `<uses-permission android:name="android.permission.CAMERA"/>`, înaintea elementului `<application>`. (02 p.13) (C5)

**Î:** Ce înseamnă eticheta „2026” de pe graficul de cotă (share) StatCounter, și ce nu înseamnă?

**R:** Înseamnă august 2026, un singur punct; nu înseamnă media cotei pe întregul an. (01 p.38) (C2)

**Î:** CONFLICT: ce spune 01 p.37 despre momentul în care apare ART (ART, Android Runtime), și ce spune 01 p.47, fără a alege una?

**R:** 01 p.37 (timeline) asociază ART cu Lollipop (2014); 01 p.47 scrie „Starting with Android 4.4”. Materialul nu le reconciliază, deci ambele rămân notate. (01 p.37; 01 p.47) (C3)

**Î:** Când o activitate oprită (Stopped) revine, care callback nu apare în secvența de revenire?

**R:** onCreate(). Secvența de revenire e onRestart() → onStart() → onResume(). (02 p.33) (C7)

**Î:** Ce setare din build.gradle indică cea mai veche versiune Android pe care rulează aplicația?

**R:** minSdk (minimum SDK). (02 p.9) (C4)

**Î:** Ce generație aduce voce digitală, SMS (Short Message Service) și date de bază, până la 64 kbps?

**R:** 2G. (01 p.26) (C1)

**Î:** Ce verificare primește un APK cu semnătură v2 (APK Signature Scheme v2), și ce se întâmplă dacă nu trece?

**R:** Doar verificarea v2; dacă nu trece, APK-ul e respins (Reject APK). Verificarea v1 e pentru APK-urile fără semnătură v2. (02 p.7) (C4)

**Î:** Ce două apeluri trebuie să facă EditActivity, și în ce ordine, ca rezultatul să ajungă la activitatea apelantă?

**R:** setResult(RESULT_OK, data), apoi finish(). (02 p.39) (C8)

**Î:** Ce produce dex2oat din fișierul .dex, și când are loc asta față de execuția aplicației?

**R:** Un fișier .elf, înainte de execuție, în compilare ahead-of-time (AOT); .elf-ul rulează nativ. (01 p.51) (C3)
