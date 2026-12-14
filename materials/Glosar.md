# Glosar — Dispozitive și aplicații mobile · Semestrul 1, 2026-2027

Termenii sunt în engleză, ca în curs. Traducerea din coloana a doua e uzul din acest material. Sursele: F001 = EN_DMA_01 (Intro), F002 = EN_DMA_02 (Basics); vezi `Surse si acoperire.md`.

| Termen (EN) | Traducere / uz în română | Definiție (o propoziție) | Sursă | Note (variante, confuzii) |
|---|---|---|---|---|
| Activity | activitate (ecran) | Componentă cu interfață cu utilizatorul, care reprezintă un ecran. | F002 p.21, p.24 | Nu confunda cu Service (fără UI). |
| AppCompatActivity | AppCompatActivity (clasă de bază) | Clasă de bază din care se extinde activitatea în exemplul cursului (DetailActivity). | F002 p.26 | Pagina arată doar extinderea. Că vine din biblioteca AppCompat e din afara materialelor. |
| Service | serviciu | Componentă care lucrează fără interfață cu utilizatorul. | F002 p.21 | |
| BroadcastReceiver | receptor de difuzare (message receiver) | Componentă care reacționează la evenimente de sistem sau la intenturi difuzate. | F002 p.21-22, p.36 | Slide-ul scrie "message receiver". |
| ContentProvider | furnizor de conținut | Componentă care partajează date între aplicații. | F002 p.21-22 | |
| Application | clasa Application | Clasă de bază pentru starea globală, prima instanțiată din pachet. | F002 p.18 | Are un context pe toată durata aplicației. |
| Context | context | Clasă abstractă din android.content, care dă acces la resurse, activități, servicii și fișiere. | F002 p.19 | |
| Intent | intent (mesaj) | Mesaj asincron prin care o componentă cere o acțiune sau transmite date. | F002 p.34-35 | Nu e componentă, e mesaj. |
| Explicit intent | intent explicit | Intent care numește clasa țintă. | F002 p.36-37 | |
| Implicit intent | intent implicit | Intent care numește o acțiune sau un tip de date, iar sistemul alege ținta. | F002 p.36, p.47 | |
| URI | adresă URI | Adresă care indică resursa cu care lucrează un intent [inferat din p.47], de ex. un link web pentru ACTION_VIEW sau tel: pentru ACTION_DIAL. | F002 p.45, p.47 | Pagina nu definește termenul; extinderea Uniform Resource Identifier e din afara materialelor. |
| mimeType | tip MIME (mimeType) | Tipul de conținut al datelor [inferat din p.45], de ex. text/plain, declarat în intent-filter (p.46) sau setat cu setType (p.47). | F002 p.45-46, p.47 | Pagina nu definește MIME; extinderea Multipurpose Internet Mail Extensions e din afara materialelor. |
| Intent filter (intent-filter) | filtru de intenturi (intent-filter) | Declarație din manifest cu action, category și data pe care o activitate le acceptă. | F002 p.43-45 | În XML se scriu șiruri literale. |
| Extras | extras | Date atașate unui intent, ca perechi cheie-valoare. | F002 p.38, p.42 | Cheie constantă și valoare implicită. |
| Bundle | pachet (Bundle) | Container cheie-valoare, folosit pentru extras (F002 p.34, p.42) și pentru starea activității (F002 p.26) [inferat]. | F002 p.34, p.42 | |
| Parcelable | Parcelable (interfață Android) | Format rapid, specific Android, pentru obiecte trimise în extras. | F002 p.40 | Alternativa lentă nu e detaliată în slide. |
| Manifest | manifest (AndroidManifest.xml) | Fișier care declară identitatea aplicației, componentele și permisiunile. | F001 p.48; F002 p.10, p.13 | |
| Permission | permisiune (uses-permission) | Declarație din manifest a unei capacități protejate, cerută de aplicație. | F002 p.13-14 | |
| uses-feature | feature hardware sau software | Declarație din manifest a unei capacități de dispozitiv, opțională sau obligatorie. | F002 p.15-16 | required="false" = opțional. |
| Sandbox | sandbox | Izolarea aplicației: user Linux unic, proces propriu, memorie izolată. | F002 p.12 | |
| APK | APK (Android Package) | Arhivă instalabilă cu cod Dalvik, resurse, manifest compilat și semnătură. | F002 p.6; F001 p.50 | |
| AAB | Android App Bundle | Pachet de build (AAB), ieșirea din appt tool, pentru distribuție (din afara materialelor). | F001 p.49 | Numele complet și livrarea APK-urilor sunt din afara materialelor. |
| build.gradle | fișier de build Gradle | Configurația modulului: applicationId, minSdk, targetSdk, compileSdk, versiuni. | F002 p.9 | Sintaxa din slide e Groovy (din afara materialelor). |
| minSdk | versiunea minimă suportată | Cea mai veche versiune de Android pe care rulează aplicația (slide). | F002 p.9; F001 p.68 (întrebarea) | Că sistemul blochează instalarea sub minSdk e din afara materialelor. |
| targetSdk | versiunea țintă (testată) | Versiunea pe care ai testat aplicația (slide). | F002 p.9 | Că nu blochează instalarea e din afara materialelor. |
| compileSdk | versiunea de compilare | API-urile împotriva cărora compilezi. | F002 p.9 | |
| API level | nivel API | Număr care identifică o versiune de platformă Android. | F001 p.32-35 | Asocierile din PDF sunt reconstruite, verifică vizual. |
| Dalvik VM | mașina virtuală Dalvik | VM Android proprie, care rulează fișiere .dex cu bytecode Dalvik. | F001 p.45, p.47 | Compilare JIT. |
| .dex | fișier dex (Dalvik Executable) | Format de bytecode Dalvik, produs din .class/.jar la build. | F001 p.45, p.49 | |
| ART | Android Runtime | Runtime cu compilare AOT, [inferat] înlocuitor al Dalvik. | F001 p.47, p.51 | CONFLICT: p.37 spune că ART apare cu Lollipop, p.47 spune "starting with Android 4.4". Ambele surse sunt notate, nu se alege una. |
| AOT | compilare ahead-of-time | Compilare înainte de execuție, cum face dex2oat în ART. | F001 p.47, p.51 | |
| JIT | compilare just-in-time | Compilare în timpul execuției, cum face dexopt în Dalvik. | F001 p.51 | |
| dx | unealtă dx | Unealtă din SDK care convertește bytecode Java (.class) în .dex. | F001 p.49, p.55 | Înlocuită în Gradle modern (din afara materialelor). |
| aapt | Android Asset Packaging Tool | Unealtă care compilează resursele, generează clasa R și creează APK-ul. | F001 p.55 | Slide-ul pe p.49 scrie "appt". |
| adb | Android Debug Bridge | Unealtă din platform-tools care comunică cu dispozitivul sau emulatorul. | F001 p.55; F002 p.11 | |
| AVD | Android Virtual Device | Dispozitiv virtual (emulator) configurat din AVD Manager. | F001 p.58-62 | HAXM e cerința din slide. |
| Profiler | Profiler | Unealtă din Android Studio pentru monitorizarea procesului, memoriei, rețelei și senzorilor. | F001 p.63-64 | Acces: View > Tool Windows > Profiler. |
| Logcat | Logcat | Consolă cu mesajele de log live ale dispozitivului. | F001 p.65-66 | |
| Log (TAG) | identificatorul de log (TAG) | Șir care identifică sursa mesajului în Logcat [inferat]. | F001 p.65 | |
| Kernel | nucleu (Linux kernel) | Stratul de bază al stivei, care gestionează procesele, memoria, securitatea și driverele. | F001 p.29, p.41 | |
| HAL | strat de abstractizare hardware (Hardware abstraction) | Strat care expune camera, senzorii și audio fără ca aplicația să vadă driverele. | F001 p.41; acronimul HAL apare pe p.42 și p.44 (imagini), denumirea completă pe p.43 (imagine) | Textul din p.41 scrie "Hardware abstraction"; acronimul HAL apare pe p.42 și p.44, denumirea completă pe p.43. |
| SoC | System on a Chip | Cip care integrează procesorul de comunicație, CPU și GPU; RAM, flash, audio și SIM sunt în afara lui. | F001 p.18 (diagramă) | Verificat pe imagine: chenarul SoC conține doar cele trei blocuri. |
| RISC | arhitectură RISC | Arhitectură de procesor folosită de application processor. | F001 p.17 | |
| WPAN / WLAN / WWAN | rețele personale, locale, celulare (denumirile din afara materialelor) | Categorii de rețele wireless după arie: mică (WPAN); la WLAN, slide-ul 24 scrie „Extended” lângă Wi-Fi 802.11, dar numele standard înseamnă rețea locală (din afara materialelor): CONFLICT; celulară (WWAN). | F001 p.24-25 | |
| Lifetime | durată de viață (entire, visible, foreground) | Intervale din ciclul de viață al Activity: onCreate-onDestroy, onStart-onStop, onResume-onPause. | F002 p.31 | |
| onCreate | callback de creare | Apelat prima dată, unde se face layout-ul și inițializarea. | F002 p.26, p.32 | |
| onStart | callback de start | Activitatea devine vizibilă. | F002 p.31-32 | |
| onResume | callback de reluare | Activitatea e în prim-plan. | F002 p.31-33 | |
| onPause | callback de pauză | Activitatea pierde prim-planul; trebuie să fie rapid. | F002 p.31-32 | |
| onStop | callback de oprire | Activitatea nu mai e vizibilă; eliberează resursele grele. | F002 p.31-32 | |
| onRestart | callback de repornire | Apelat când o activitate oprită (Stopped, p.30) revine pe ecran, înainte de onStart. | F002 p.30 (diagramă, imagine); p.31 (diagramă, imagine); p.33 [inferat] | onRestart() apare în diagramele p.30 și p.31; p.33 scrie „restart” (fără „on”) în scenariul „Come back”. Lanțul onStop() → onRestart() → onStart() e din diagrama p.31. „Stopped (hidden)” e scris pe p.30 (imagine). |
| onDestroy | callback de distrugere | Curățarea finală, apelată după Back. | F002 p.31-33 | Apelul la finish() e din afara materialelor. |
| onSaveInstanceState | salvarea stării | Apelat înainte de distrugere, salvează starea UI. | F002 p.27 | |
| onRestoreInstanceState | restaurarea stării | Apelat când există o stare salvată anterior. | F002 p.27 | |
| Activity stack | stiva de activități | Stivă gestionată la nivel de aplicație; activitatea de sus e activă. | F002 p.28 | Slide-ul spune "first". |
| registerForActivityResult | înregistrare pentru rezultat | Metoda cu care se înregistrează un callback pentru rezultatul unei activități. | F002 p.39 | Slide-ul p.24 spune doar "started as sub-activities". Numele startActivityForResult nu apare în material (din afara materialelor). |
| Android Studio | IDE-ul Android Studio | Mediul integrat de dezvoltare (IDE) pentru aplicații Android, din care se pornește aplicația cu Run. | F001 p.53; F002 p.11 | Nu confunda cu Android SDK (F001 p.54); SDK Manager e în IDE (F001 p.53). |
| Genymotion | emulator extern (nume propriu) | Emulator extern, nu de la Google, folosit ca alternativă pentru dispozitive Android virtuale. | F001 p.58 | Apare doar la AVD; nu e în lista SDK din F001 p.55. |
| Emulator | emulator (program) | Program care simulează un dispozitiv Android; specificațiile (procesor, ecran, memorie, versiune API) se configurează în AVD (F001 p.58). | F001 p.58 | Apare și în F001 p.53 (Emulator în IDE) și p.55 (emulator-arm, emulator-x86). Nu confunda cu AVD, dispozitivul virtual configurat (F001 p.58). |
| zipalign | zipalign (nume de unealtă) | Unealtă din build-tools care aliniază conținutul fișierului APK. | F001 p.55 | Face parte din build-tools, nu din platform-tools. |
| platform-tools | platform-tools (pachet din SDK) | Pachet din SDK care conține adb, unealta de comunicare cu dispozitivele Android. | F001 p.55 | Dependent de platformă, spre deosebire de SDK Tools (independent, F001 p.55). Nu confunda cu build-tools. |
| build-tools | build-tools (pachet din SDK) | Pachet din SDK cu unelte de compilare a aplicației, precum aapt, dx și zipalign. | F001 p.55 | Se găsește în directorul sdk/build-tools/version/ (F001 p.55). |
| ddms | ddms (nume de unealtă) | Monitor de depanare (debug monitor) inclus în pachetul SDK Tools. | F001 p.55 | Apare doar ca denumire în curs; funcțiile nu sunt detaliate. |
| Process | proces | Fiecare aplicație Android rulează într-un proces propriu. | F001 p.47; F002 p.12 | F002 p.12: procesul propriu are memorie izolată și face parte din sandbox-ul aplicației. |
| Kotlin | Kotlin (limbaj) | Limbaj de programare, alternativ la Java, cu care se scriu aplicațiile Android native. | F001 p.31, p.40 | Nu confunda cu Java (F001 p.31). |
| Java | Java (limbaj) | Limbaj de programare cu care se scriu aplicațiile Android, alături de Kotlin. | F001 p.31 | Nu confunda cu Java SE: codul Android e bytecode Dalvik (.dex), care nu e compatibil cu Java SE (F001 p.45, p.47). |
| CPU | procesor (CPU) | Procesor integrat în SoC (System on a Chip), afișat alături de GPU și de Communication Processor. | F001 p.14, p.18 | Extinderea Central Processing Unit nu apare în pagini [inferat]. „Communication Processor” (p.18) e alt bloc din SoC, nu CPU. |
| GPU | procesor grafic (GPU) | Procesorul grafic integrat în SoC, inclus în caracteristica de performanță CPU/GPU. | F001 p.14, p.18 | Extinderea Graphics Processing Unit [inferat]. Pe p.18 e legat de ecran (Screen) și de CPU. |
| RAM | memorie RAM (memorie cu acces aleatoriu) | Memorie cu acces aleatoriu a dispozitivului, separată de memoria internă nevolatilă (flash). | F001 p.14, p.18, p.19 | Pe p.18 (imagine) RAM e în afara chenarului SoC, spre deosebire de CPU și GPU. P.19 indică „up to 6GB” ca exemplu de slide, nu ca limită generală. |
| NAND | memorie flash NAND | Tip de memorie flash nevolatilă, cu acces ieftin, folosită pentru stocarea datelor. | F001 p.19 | Confuzie cu NOR; pe p.19 NAND e pentru date, nu pentru cod. |
| NOR | memorie flash NOR | Tip de memorie flash nevolatilă, cu citire mai rapidă, folosită pentru execuția codului. | F001 p.19 | Confuzie cu NAND; pe p.19 NOR e pentru cod. |
| DRM | sigla DRM (gestionarea drepturilor digitale) | Componentă listată în stratul HAL (Hardware Abstraction Layer) al stivei Android, alături de audio, cameră și senzori. | F001 p.42 (imagine) | Sigla nu e explicată în curs; extinderea Digital Rights Management este [inferat]. |
| Sensors | senzori | Componentă hardware accesată prin stratul de abstractizare hardware (HAL), alături de cameră și driverele audio. | F001 p.41, p.63 | Pe p.63 „Sensors” e o zonă de monitorizare din Android Profiler, cu alt sens decât hardware-ul. |
| Telephony | telefonie | Componentă a sistemului de operare mobil dedicată funcțiilor de telefonie. | F001 p.29; F002 p.14 | Accesul din aplicații e controlat de permisiunea CALL_PHONE (F002 p.14, „TELEPHONY ACCESS”). Pe F001 p.42 (imagine) apare și ca manager în Android Framework. |
| Lollipop | Lollipop (nume de cod, se păstrează în engleză) | Versiune Android din 2014 (nume de cod Lemon Meringue Pie), cu API level 21 și 22. | F001 p.33, p.37 | CONFLICT (ART): p.37 asociază ART cu Lollipop, dar p.47 scrie „Starting with Android 4.4” (vezi ART). Numărul de versiune (5.x) nu apare în curs (din afara materialelor). |
| Binder (IPC) | Binder (IPC), se păstrează în engleză | Driver din nucleul Linux pentru comunicarea între procese (IPC), listat în stratul kernel al stivei Android. | F001 p.42 (imagine); p.44 (imagine) | Pe p.44 apare ca „Binder IPC Proxies”, între Application Framework și Android System Services, deci la alt nivel decât driverul. IPC = inter-process communication, nu e scris pe pagini [inferat]. |
| Broadcast | intent de difuzare (broadcast) | Intent trimis tuturor aplicațiilor care au înregistrat un Broadcast Receiver interesat. | F002 p.21, p.36 | Normal (asincron) ajunge la toți receiverii; ordered ajunge la un singur receiver, care îl poate transmite mai departe sau bloca (p.36). Nu confunda cu Broadcast Receiver, componenta care reacționează la evenimente de sistem (p.21). |
| launcher | lansator (lansatorul aplicațiilor) | Lansatorul aplicațiilor este locul în care apar activitățile marcate cu MAIN și LAUNCHER în AndroidManifest.xml. | F002 p.10 | F001 p.68 (Q2) doar întreabă ce fișier declară activitatea de lansare, fără definiție. Nu confunda cu ActivityResultLauncher din F002 p.39, care are alt sens. |
| exported | atribut android:exported | Atribut android:exported al unei componente din AndroidManifest.xml, setat la "true" în exemplele cursului. | F002 p.10, p.46 | Semnificația nu e explicată în paginile citate; p.46 arată doar că un ShareActivity cu exported="true" apare în share sheet. |
| RESULT_OK | cod de rezultat RESULT_OK | Constantă pe care activitatea apelată o transmite cu setResult(RESULT_OK, data) înainte de finish(). | F002 p.39 | Activitatea apelantă o verifică în callback cu result.getResultCode() == RESULT_OK; pagina nu arată alte coduri de rezultat. |
| dynamic state | stare dinamică | Starea UI sau starea instanței activității, una dintre cele două stări din perspectiva ciclului de viață. | F002 p.27 | Opusul lui persistent state; se salvează în onSaveInstanceState, apelat înainte de distrugere, și se restaurează în onRestoreInstanceState (p.27). |
| persistent state | stare persistentă | Starea activității stocată în baze de date, content providers sau fișiere, cealaltă dintre cele două stări din perspectiva ciclului de viață. | F002 p.27 | Opusul lui dynamic state. |
| createChooser | metodă Intent.createChooser | Metodă a clasei Intent care primește un Intent implicit (ex. ACTION_SEND) și un titlu, iar rezultatul se pornește cu startActivity. | F002 p.47 | Pagina arată doar apelul, cu titlul "Share via", și nu explică ce afișează; că apare un selector de aplicații e [inferat] din nume. |
| versionCode | cod de versiune | Câmp numeric din defaultConfig din build.gradle (module), setat la 1 în exemplu. | F002 p.9 | Pagina nu explică rolul; „număr al versiunii aplicației” e [inferat]. |
| namespace | namespace (spațiu de nume) | Câmp din blocul android din build.gradle (module), setat la "com.example.hello" în exemplu. | F002 p.9 | Pagina nu explică rolul; are aceeași valoare ca applicationId din defaultConfig, iar diferența dintre ele nu e explicată. |
| MAIN | acțiune MAIN | Acțiune din intent-filter (android.intent.action.MAIN) care, împreună cu categoria LAUNCHER, face activitatea vizibilă în lansatorul aplicațiilor. | F002 p.10 | Are sens doar împreună cu LAUNCHER; este acțiune (action), nu categorie. |
| LAUNCHER | categorie LAUNCHER | Categorie din intent-filter (android.intent.category.LAUNCHER) care, combinată cu acțiunea MAIN, face activitatea afișată în lansatorul aplicațiilor. | F002 p.10 | Este categorie (category), nu acțiune; ambele apar în același intent-filter. |
| Serializable | serializare (interfață Java) | Interfață Java care permite transformarea unui obiect în octeți pentru transport sau stocare. | (din afara materialelor) | F002 p.40 listează Parcelable, nu și Serializable; definiția e din afara materialelor. |
| bytecode | bytecode (cod intermediar) | Cod intermediar rulat de mașina virtuală Dalvik. | F001 p.45 | Nu confunda cu bytecode-ul Java (.class), care e convertit în .dex la build (F001 p.45). Același termen apare în F001 p.68 (Q4: „the bytecode that runs on Android devices”). |
| elf | elf (fișier dex compilat) | Fișier dex compilat, produs de ART prin compilare AOT. | F001 p.51 [inferat] | Asocierea cu ART/AOT vine din poziția în tabel (coloana din dreapta). Nu confunda cu .odex (dex optimizat, Dalvik). Forma ELF e din afara materialelor; slide-ul scrie „elf”. |
| odex | odex (fișier .odex) | Fișier dex optimizat, specific mediului Dalvik. | F001 p.51 [inferat] | Nu confunda cu elf (dex compilat, ART). Legătura cu dexopt vine din poziția în tabel (coloana din stânga). |
| classes.dex | classes.dex (nu se traduce) | Fișierul .dex din pachetul APK, care conține codul aplicației. | F001 p.50; „conține codul aplicației” [inferat] (F001 p.45) | Pagina îl listează doar în structura APK, alături de AndroidManifest.xml și resources.arsc. „Conține codul aplicației” e inferat din F001 p.45 (clasele Java sunt convertite în .dex la build). |
| dex2oat | dex2oat (compilator AOT din ART) | Compilatorul AOT (ahead of time) din ART, care produce cod nativ executat direct. | F001 p.51 [inferat] | Opus lui dexopt (Dalvik, JIT). Asocierea cu ART/AOT vine din poziția în tabel. |
| dexopt | dexopt (optimizator Dalvik, JIT) | Mecanism Dalvik de optimizare a fișierelor dex, bazat pe compilare just-in-time. | F001 p.51 [inferat] | Opus lui dex2oat (ART, AOT). Legătura cu .odex vine din poziția în tabel (coloana din stânga). |
| ConstraintLayout | layout cu constrângeri | Layout în care fiecare view are cel puțin o constrângere orizontală și una verticală [inferat]. | 04 p.5-6 [inferat] | „Flat hierarchy, visual editor”; fără constrângere, view-ul „jumps to top-left at runtime” (p.5). |
| chain | lanț (de view-uri) | Grup de view-uri distribuite împreună de un layout [inferat]. | 04 p.7 [inferat] | Variante: `spread`, `packed` (p.7). |
| guideline | linie de ghidaj | „Invisible alignment line” [exact]. | 04 p.7 [exact] | Exemplul din slide marchează poziția cu „30%” (p.7). |
| bias | bias (deplasare între constrângeri) | „Shift between constraints” [exact]. | 04 p.7 [exact] | Exemplu: `bias = 0.3` (p.7). |
| match_constraint | potrivire la constrângeri | Dimensionare care ocupă spațiul rămas între constrângeri [inferat]. | 04 p.9, p.13 [inferat] | În XML se scrie `0dp` (p.6); „Can't use match_parent on a child view, use match_constraint instead” (p.13). |
| wrap_content | dimensiune după conținut | Dimensionare în care view-ul își ia mărimea după conținut [inferat]. | 04 p.9-10, p.17 [inferat] | Variante în slide: „width and height” (p.10), „width, fixed height” (p.11); atribut XML `wrap_content` (p.17). |
| View Binding | legare de view-uri (View Binding) | Clasă de legare generată la build, care transformă fiecare view cu id într-un câmp [inferat]. | 04 p.41-42 [inferat] | „Type-safe and null-safe: compile-time errors” (p.41); se activează cu `buildFeatures { viewBinding = true }` (p.42). |
| findViewById | căutare după id | Metodă care caută un view la runtime după id [inferat]. | 04 p.41 [inferat] | „Wrong ID or cast → crash at runtime”; câte un apel per view (p.41). |
| OnClickListener | ascultător de click | Interfață de listener înregistrată cu `setOnClickListener()`, al cărei callback `onClick(View v)` rulează la fiecare tap [inferat]. | 04 p.37, p.43 [inferat] | Are o singură metodă abstractă, deci e interfață funcțională (p.47); cinci moduri de scriere în p.43-49. |
| lambda | expresie lambda | Formă scurtă de handler, `v -> { ... }`, folosită în curs pentru `onClick` [inferat]. | 04 p.47 [inferat] | „Java 8+”; „Today's default”; spre deosebire de clasa anonimă, nu adaugă un scope nou (p.47). |
| RadioGroup | grup de butoane radio | „Container for RadioButtons: only one can be checked at a time” [exact]. | 04 p.31 [exact] | Exemplu: Card / Cash / Bank transfer (p.31). |
| SeekBar | bară de progres reglabilă | „Extends ProgressBar and lets the user choose the current value” [exact]. | 04 p.29 [exact] | „Drag the thumb to pick a value” (p.29). |
| DatePicker | selector de dată | „Selects a date (day, month, year) in calendar or spinner mode” [exact]. | 04 p.30 [exact] | — |
| TimePicker | selector de oră | „Selects a time of day, in 24-hour or AM/PM format” [exact]. | 04 p.30 [exact] | — |
| AndroidX | AndroidX (biblioteci) | Familie de biblioteci Android menționată în curs sub Android Support Library [inferat]. | 04 p.33 [inferat] | Dependență `androidx.recyclerview:recyclerview:<version>` (p.34). |
| Material Components | componente Material | Bibliotecă de componente UI listată în Support Library [inferat]. | 04 p.33 [inferat] | Dependență `com.google.android.material:material:<version>` (p.34). |
| adapter | adaptor | „Used to manage the connection between a data source and the elements of a collection” [exact]. | 05 p.6 [exact] | Creează un View pentru fiecare element (p.6); `lv.setAdapter(adapter)` (p.8). |
| ArrayAdapter | adaptor de șiruri | Adaptor pentru rânduri cu o singură linie de text [inferat]. | 05 p.9, p.11 [inferat] | Afișează `String`-ul sau `toString()`-ul obiectului (p.9, p.11). |
| SimpleAdapter | adaptor simplu | Adaptor pentru rânduri cu mai multe valori text, care potrivește chei cu id-uri de view [inferat]. | 05 p.9, p.12-13 [inferat] | `from = {NAME, POPULATION}`, `to = {android.R.id.text1, android.R.id.text2}`; potrivirea se face prin poziție (p.13). |
| BaseAdapter | adaptor de bază | Adaptor care cere patru metode și lasă fiecare view din rând setat în `getView()` [inferat]. | 05 p.9, p.14 [inferat] | `getCount()`, `getItem()`, `getItemId()`, `getView()` (p.14). |
| ViewHolder | deținător de view-uri | Obiect care păstrează view-urile unui rând pentru a evita căutări repetate [inferat]. | 05 p.16-18, p.25 [inferat] | În RecyclerView: „Caches row views”, folosește View Binding, `static` fără leak de Activity (p.25). |
| convertView | view de rând reutilizabil | Parametru al lui `getView()` care reprezintă rândul ce poate fi reutilizat [inferat]. | 05 p.14, p.17-18 [inferat] | Dacă e `null`: inflate + `findViewById` + `setTag`; altfel `getTag()` (p.17-18). |
| RecyclerView | listă reciclabilă | Container de derulare care reutilizează rândurile ieșite de pe ecran [inferat]. | 05 p.20-22 [inferat] | 1000 de itemi: ~12 view-uri, față de 1000 în ScrollView (p.20). |
| LayoutManager | manager de layout | Componentă a RecyclerView care aranjează rândurile linear, în grilă sau staggered [inferat]. | 05 p.22, p.32-33 [inferat] | `LinearLayoutManager`, `GridLayoutManager`, `StaggeredGridLayoutManager` (p.32-33); „Always set a LayoutManager” (p.36). |
| DiffUtil | utilitar de diferențe | Utilitar care calculează diferența dintre două liste pentru actualizări animate [inferat]. | 05 p.30-31 [inferat] | `areItemsTheSame()` compară id-ul, `areContentsTheSame()` compară `equals()` (p.31). |
| ListAdapter | adaptor de listă | Adaptor de RecyclerView care lucrează cu DiffUtil și primește lista nouă prin `submitList()` [inferat]. | 05 p.30-31 [inferat] | `extends ListAdapter<Note, NoteViewHolder>` cu `super(DIFF)` (p.31). |
| ItemTouchHelper | ajutor pentru gesturi | Clasă folosită în curs pentru ștergerea la glisare a unui rând [inferat]. | 05 p.34-35 [inferat] | `ItemTouchHelper.LEFT | ItemTouchHelper.RIGHT` și `onSwiped()` (p.35). |
| empty state | stare goală | Stare a listei fără elemente în care se afișează un mesaj [inferat]. | 05 p.34 [inferat] | „Empty state — Show a message” (p.34). |
| main thread | fir principal | Firul care procesează inputul și callback-urile și desenează cadrele aplicației [inferat]. | 06 p.4-5, p.10 [inferat] | ~60–120 cadre/s (p.5); doar aici se ating view-urile și se arată dialoguri sau toast-uri (p.10). |
| ANR | Application Not Responding (nerăspundere) | „Application Not Responding” [exact]. | 06 p.8 [exact] | 5 s blocat → dialog ANR (p.6, p.8); cauze: I/O, calcule lungi, deadlock (p.9). |
| Handler | handler (de mesaje) | Obiect care adaugă un Runnable în coada de mesaje a firului său [inferat]. | 06 p.18-19 [inferat] | `post()`, `sendMessage()`, `obtainMessage()`, `handleMessage()`, `getMainLooper()` (p.19); `new Handler(Looper.getMainLooper())` (p.15). |
| Looper | buclă de mesaje | „Takes the next task” [exact]. | 06 p.18 [exact] | Rulează sarcina „On the Looper's thread” (p.18); `getMainLooper()` returnează Looper-ul firului principal (p.19). |
| MessageQueue | coadă de mesaje | „Waiting tasks” [exact]. | 06 p.18 [exact] | `sendMessage()` pune mesajul la coada firului pe care a fost creat Handler-ul (p.19). |
| postDelayed | postare cu întârziere | Metodă a Handler care programează un Runnable după un interval de timp [inferat]. | 06 p.20 [inferat] | `handler.postDelayed(this, 1000)` și `removeCallbacks(tick)` în `onStop()` (p.20). |
| ExecutorService | serviciu de execuție | Serviciu care execută sarcini pe fire de lucru [inferat]. | 06 p.14-15 [inferat] | `Executors.newFixedThreadPool(4)` și `io.execute(...)` (p.15); `shutdownNow()` (p.14). |
| thread pool | pool de fire | Grup de fire de lucru reutilizate, folosit în curs ca alternativă la crearea nelimitată de fire [inferat]. | 06 p.14-15 [inferat] | „Share one thread pool” (p.35). |
| WorkManager | manager de lucru în fundal | Sistem pentru lucru în fundal garantat, care supraviețuiește ieșirii din aplicație și repornirii dispozitivului [inferat]. | 06 p.21-22 [inferat] | „Must finish, even after app exit” (p.26); interval minim 15 minute pentru munca periodică (p.22). |
| Worker | lucrător | Clasă de bază a unei sarcini WorkManager, cu `doWork()` deja pe un fir de fundal [inferat]. | 06 p.23 [inferat] | `Result.success()` / `Result.retry()` (p.23). |
| Constraints | constrângeri | Condiții de rețea, încărcare sau baterie impuse unei sarcini [inferat]. | 06 p.22, p.24 [inferat] | `setRequiredNetworkType(NetworkType.CONNECTED)`, `setRequiresBatteryNotLow(true)` (p.24). |
| PeriodicWorkRequest | cerere periodică | Cerere WorkManager care repetă o sarcină la un interval fix [inferat]. | 06 p.24 [inferat] | `SyncWorker.class, 12, TimeUnit.HOURS` (p.24); „Min. every 15 minutes” (p.22). |
| AsyncTask | sarcină asincronă (învechită) | Clasă abstractă învechită în curs, cu parametri pentru progres și rezultat [inferat]. | 06 p.27-28 [inferat] | `AsyncTask<paramsType, progressType, resultType>` (p.27); „Does not accept primitives, only object type values” (p.27). |
| publishProgress | publicare a progresului | Apel din `doInBackground()` care trimite valori către `onProgressUpdate()` [inferat]. | 06 p.27, p.29, p.34 [inferat] | `onProgressUpdate()` rulează pe UI thread (p.29, p.34). |
| postValue | postare a unei valori | Mecanism care face ultimul pas înapoi pe firul principal după lucrul în fundal [inferat]. | 06 p.16, p.37 [inferat] | „postValue() does the last hop for you” (p.16); slide-urile nu dau clasa sau sintaxa. |

Notă pentru adăugări: `04` = `EN_DMA_04 - Android (UI-UX Controls.pdf`, `05` = `EN_DMA_05 - Android (UI-UX Adapters.pdf`, `06` = `EN_DMA_06 - Android (Async Op.pdf`. Pagina citată e indexul fișierului PDF, nu numărul tipărit. `[exact]` marchează o definiție identică cu textul slide-ului; `[inferat]` marchează traducerea sau explicația dedusă. Definițiile vechi (F001, F002) rămân nemodificate.

## Repere de sintaxă (aceleași surse)

| Comandă / cod / formulă / idee / principiu | Ce este și ce face | Exemple | Variante / flags / cazuri | Teorie (sursă) |
|---|---|---|---|---|
| `app:layout_constraintTop_toTopOf="parent"` | Atașează marginea de sus a view-ului de părinte [inferat]. | `avatar` în XML | Se combină cu cel puțin o constrângere verticală (p.5). | 04 p.5-6 [inferat] |
| `bias = 0.3` | Deplasează un view între constrângeri [inferat]. | 30% în slide | Face parte din grupul „Chains, guidelines & bias” (p.7). | 04 p.7 [inferat] |
| `buildFeatures { viewBinding = true }` | Activează generarea clasei de binding [inferat]. | `build.gradle` (module) | Alternativa din slide e `findViewById()` (p.41). | 04 p.41-42 [inferat] |
| `lv.setAdapter(adapter)` | Conectează adaptorul la listă [inferat]. | `adapter.notifyDataSetChanged()` (p.8) | `notifyDataSetChanged()` reface toate rândurile (p.30). | 05 p.8 [inferat]; p.30 |
| `submitList(newList)` | Trimite lista nouă către ListAdapter [inferat]. | `NoteAdapter extends ListAdapter` (p.31) | Alternativa `notifyDataSetChanged()` nu are animații (p.30). | 05 p.30-31 [inferat] |
| `setRequiredNetworkType(NetworkType.CONNECTED)` | Cere rețea pentru executarea sarcinii [inferat]. | `Constraints.Builder()` (p.24) | Alte constrângeri: baterie, încărcare (p.22). | 06 p.22, p.24 [inferat] |
