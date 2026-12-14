# Concepte esențiale · Dispozitive și aplicații mobile · Semestrul 1, 2026-2027

Ghid complet, concept cu concept, pentru **toate cele 6 cursuri** predate până la 2026-11-17.

**Surse:** `01` = EN_DMA_01 - Android (Intro) · `02` = EN_DMA_02 - Android (Basics) · `03` = EN_DMA_03 - Android (UI-UX) · `04` = EN_DMA_04 - Android (UI-UX Controls) · `05` = EN_DMA_05 - Android (UI-UX Adapters) · `06` = EN_DMA_06 - Android (Async Op). Numerele de pagină sunt cele ale **PDF-ului** (a N-a pagină a fișierului), nu numărul tipărit pe slide.

**Legendă:** `[exact]` = formularea din curs · `[inferat]` = dedus din material · `(din afara materialelor)` = nu este în cele 6 cursuri.

**Cum se folosește:** fiecare concept are aceeași structură — *Ce este* · *De ce contează* · *Cum funcționează* · *Cod minim* · *Greșeli tipice* · *Sursă*. Pentru recapitulare rapidă, vezi [tabelul de sinteză](#14-tabel-de-sinteză) și [greșelile tipice](#15-greșeli-tipice-adunate).

---

## Cuprins

1. [Platforma Android](#1-platforma-android)
2. [Structura unei aplicații](#2-structura-unei-aplicații)
3. [Componentele aplicației](#3-componentele-aplicației)
4. [Intents](#4-intents)
5. [UI: View, ViewGroup și layout-uri](#5-ui-view-viewgroup-și-layout-uri)
6. [Controale (widgets)](#6-controale-widgets)
7. [Evenimente](#7-evenimente)
8. [Binding](#8-binding)
9. [Adaptoare și liste](#9-adaptoare-și-liste)
10. [Serializare](#10-serializare)
11. [Persistența datelor](#11-persistența-datelor)
12. [Material Design și tema](#12-material-design-și-tema)
13. [Operații asincrone](#13-operații-asincrone)
14. [Tabel de sinteză](#14-tabel-de-sinteză)
15. [Greșeli tipice adunate](#15-greșeli-tipice-adunate)

---

## 1. Platforma Android

### 1.1 Dispozitivul mobil: caracteristicile care dictează aplicația

**Ce este.** Un telefon este un sistem cu resurse limitate: portabilitate, form factor mic, autonomie, conectivitate, performanță, securitate (01 p.14).

**De ce contează.** Fiecare constrângere de hardware devine o decizie de proiectare: ecran mic → layout-uri adaptive; baterie → puțin background work; memorie puțină → liste reciclate (vezi §9.5).

**Cum funcționează.**
- **SoC (System on a Chip)** integrează CPU, GPU și procesorul de comunicație pe același cip; RAM, flash, ecran, I/O, audio și SIM sunt în afara lui (01 p.18).
- **Procesorul de aplicații**: RISC (ARM/Intel), 32/64 biți, ~2,7 GHz, 1–8 nuclee, consum redus (01 p.17).
- **Memoria**: RAM pentru lucru; flash NOR pentru cod (citire rapidă) și NAND pentru date (cost mic); card SD ca memorie externă (01 p.19).
- **Ecranul**: diagonală, rezoluție (px), densitate (ppi), tehnologie (LCD/OLED), touchscreen rezistiv sau capacitiv (01 p.21–22).
- **Conectivitatea**: WPAN (NFC, Bluetooth), WLAN (Wi-Fi), WWAN (celular); de la 1G la 5G debitul crește și latența scade (01 p.24–26).

**Greșeli tipice.**
- Se confundă **rezoluția** (numărul total de pixeli) cu **densitatea** (ppi) — 01 p.21.
- Se crede că totul e pe SoC: SIM-ul, RAM-ul și ecranul nu sunt (01 p.18).

**Sursă.** 01 p.13–26.

---

### 1.2 Stiva Android

**Ce este.** Cinci straturi suprapuse (01 p.41):

| Strat | Conținut |
|---|---|
| Apps | aplicația ta + aplicațiile de sistem |
| Java API framework | Activity, View, Location etc. |
| ART + native libraries | runtime, SQLite, OpenGL, WebKit |
| Hardware abstraction (HAL) | cameră, senzori, audio |
| Linux kernel | procese, memorie, securitate, drivere |

**De ce contează.** Explică de ce o aplicație Java poate vorbi cu camera: fiecare strat expune stratului de deasupra o interfață stabilă.

**Greșeli tipice.** Confuzia din curs: 01 p.28–29 desenează driverele ca strat separat sub kernel, iar 01 p.42–44 le pune în kernel. Ambele variante apar în materiale; nu e clarificat (vezi `README.md`, secțiunea Conflicte).

**Sursă.** 01 p.28–29, 41–44.

---

### 1.3 Dalvik, ART, `.dex` și APK

**Ce este.** Codul Java nu rulează direct pe Android: se compilează în **bytecode Dalvik** (`.dex`), împachetat într-un **APK** (01 p.45–51).

**Cum funcționează.**
- `.java` → `javac` → `.class` → `dx`/`d8` → `.dex` → `aapt` → **APK/AAB** → rulează pe **ART** (01 p.49).
- **Dalvik** (istoric): VM cu **JIT** (just-in-time), fișiere `.odex` optimizate cu `dexopt` (01 p.45, 51).
- **ART** (Android Runtime, din Android 4.4): compilare **AOT** (ahead-of-time) cu `dex2oat`, fișiere `.elf` (01 p.47, 51).
- APK conține: `META-INF/`, `lib/`, `res/`, `assets/`, `AndroidManifest.xml`, `classes.dex`, `resources.arsc` (01 p.50).

**Greșeli tipice.**
- Se spune „Android rulează Java SE” — fals: bytecode-ul este `.dex`, incompatibil cu Java SE (01 p.47).
- Anul ART: timeline-ul zice Lollipop 2014 (01 p.37), textul zice „starting with Android 4.4” (01 p.47). Conflict nerezolvat în materiale.

**Sursă.** 01 p.45–51.

---

### 1.4 API levels, SDK și uneltele

**Ce este.** Fiecare versiune Android are un **API level** (Android 15 = 35, Android 16 = 36, Android 17 = 37) (01 p.32–35).

**Cum funcționează.**
- `minSdk` = cea mai veche versiune suportată; `targetSdk` = versiunea pe care ai testat; `compileSdk` = API-urile față de care compilezi (02 p.9).
- **SDK** = biblioteci, emulatoare, unelte: `adb` (comunicare cu dispozitivul), `aapt` (resurse + clasa R + APK), `dx` (Java → Dalvik), `zipalign` (02 p.55–56 din 01).
- **AVD** = dispozitiv virtual (emulator) cu procesor, ecran, cameră, memorie și API configurabile (01 p.58–62).
- **Logcat**: `Log.d(TAG, "...")`, nivele `v/d/i/w/e` (01 p.65).
- **Android Studio**: editor, layout editor, emulator, Logcat, Profiler, SDK Manager (01 p.53).

**Greșeli tipice.** Se confundă `minSdk` cu `targetSdk` — primul e compatibilitatea, al doilea e versiunea testată (02 p.9).

**Sursă.** 01 p.32–35, 53–65; 02 p.9.

---

## 2. Structura unei aplicații

### 2.1 Proiectul Android

**Ce este.** Un proiect are patru zone (02 p.8):

```
app/
├── manifests/AndroidManifest.xml   ← identitatea și componentele
├── java/…/MainActivity.java        ← codul sursă
├── res/layout/, res/values/, res/drawable/  ← UI, texte, imagini
└── build.gradle                    ← configurația de build
```

**De ce contează.** `res/` nu conține cod: conține **resurse** referite din XML și din Java prin `R.<tip>.<nume>`.

**Greșeli tipice.** Se editează fișiere din `build/` (generate) în loc de surse.

**Sursă.** 02 p.8.

---

### 2.2 `AndroidManifest.xml`

**Ce este.** Fișierul care declară identitatea aplicației și componentele ei (02 p.5, 10).

**Cum funcționează.**
- `<application>`: nume, icon, temă.
- `<activity>`, `<service>`, `<provider>`, `<receiver>`: componentele.
- `<intent-filter>`: ce intenții poate primi componenta.
- `MAIN` + `LAUNCHER` = activity-ul care apare în launcher (02 p.10).
- `<uses-permission>` și `<uses-feature>`: permisiuni și cerințe de hardware (02 p.13–16).

**Greșeli tipice.** O Activity nedeclarată în manifest nu poate fi pornită — crapă la runtime (02 p.10, 50).

**Sursă.** 02 p.5, 10, 13–16.

---

### 2.3 `build.gradle`

**Ce este.** Configurația de build a modulului (02 p.9).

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
    buildFeatures { viewBinding = true }   // pentru View Binding (§8.2)
}
```

**Sursă.** 02 p.9; 04 p.42.

---

### 2.4 Sandbox și permisiuni

**Ce este.** Fiecare aplicație rulează izolat: user Linux propriu, ID unic, proces propriu, memorie izolată (02 p.12).

**Cum funcționează.**
- Permisiunile se declară în manifest: `<uses-permission android:name="android.permission.CAMERA"/>` (02 p.13).
- Exemple: `INTERNET`, `READ_CONTACTS`, `READ_CALENDAR`, `SEND_SMS`, `CALL_PHONE`, `READ_EXTERNAL_STORAGE`, `ACCESS_FINE_LOCATION` (02 p.14).
- Cerințele de hardware: `<uses-feature android:name="android.hardware.camera" android:required="false"/>` (02 p.15).
- Fluxul: declarare → cerere la runtime → utilizatorul acordă/refuză (02 p.17).

**Greșeli tipice.** Se declară permisiunea în manifest și se crede că e și acordată — pentru permisiunile periculoase mai trebuie cerută la runtime (02 p.17).

**Sursă.** 02 p.12–17.

---

### 2.5 `Context` și clasa `Application`

**Ce este.** `Context` (android.content) este interfața către mediul aplicației: resurse, lansare de activity-uri, servicii de sistem, fișiere și baze de date (02 p.19).

**Cum funcționează.**
- `Application` este prima clasă instanțiată; ține starea globală și are un `Context` valabil pe tot ciclul aplicației: `getApplicationContext()` (02 p.18).
- Se declară în manifest: `<application android:name=".NotesApp" ...>` (03 p.6).

**Greșeli tipice.** Se ține o referință la un `Activity` ca `Context` într-un obiect cu viață lungă → scurgere de memorie (leak) (din afară, dar consecința e vizibilă în 05 p.25: `static` în ViewHolder pentru a evita leak-ul).

**Sursă.** 02 p.18–19; 03 p.6.

---

## 3. Componentele aplicației

### 3.1 Cele patru componente

| Componentă | Clasă de bază | Rol | Sursă |
|---|---|---|---|
| **Activity** | `android.app.Activity` | un ecran cu UI | 02 p.21–22 |
| **Service** | `android.app.Service` | lucrează fără UI | 02 p.21–22 |
| **BroadcastReceiver** | `android.content.BroadcastReceiver` | reacționează la evenimente de sistem | 02 p.21–22 |
| **ContentProvider** | `android.content.ContentProvider` | partajează date între aplicații | 02 p.21–22 |

**De ce contează.** O aplicație nu e un „program” care rulează continuu: e un set de componente pe care sistemul le pornește și le oprește după nevoie.

**Sursă.** 02 p.21–22.

---

### 3.2 Activity

**Ce este.** Un modul autonom de funcționalitate, cu o fereastră și un layout XML asociat (02 p.24, 26).

**Cum funcționează.**
- Extinde `AppCompatActivity`, suprascrie `onCreate()`, apelează `setContentView(R.layout.…)` (02 p.26).
- O singură activitate principală; celelalte se lansează cu **Intents** (§4).
- Pentru rezultate, se pornește ca sub-activity (§4.4).
- Fiecare activity e declarată în manifest (02 p.26).

**Cod minim.**

```java
public class DetailActivity extends AppCompatActivity {
    @Override
    protected void onCreate(Bundle savedInstanceState) {
        super.onCreate(savedInstanceState);
        setContentView(R.layout.activity_detail);
    }
}
```

**Greșeli tipice.** `setContentView()` înainte de `super.onCreate()`; activity lipsă din manifest.

**Sursă.** 02 p.24–26.

---

### 3.3 Ciclul de viață al Activity

**Ce este.** Șapte callback-uri apelate de ART (02 p.27–33):

```
onCreate → onStart → onResume → [rulează] → onPause → onStop → onDestroy
```

**Cum funcționează.**
- **Entire lifetime**: `onCreate()` → `onDestroy()`.
- **Visible lifetime**: `onStart()` → `onStop()`.
- **Foreground lifetime**: `onResume()` → `onPause()` (02 p.31).
- Ce faci în fiecare: `onCreate` = inflate layout, `findViewById`, listeneri; `onStart` = observă date; `onResume` = cameră, animații; `onPause` = oprește animațiile, rapid; `onStop` = eliberează resurse grele, salvează drafturi; `onDestroy` = curățenie finală (02 p.32).
- Scenarii: deschidere = create→start→resume; Home = pause→stop; revenire = restart→start→resume; Back = pause→stop→destroy (02 p.33).
- Starea se salvează cu `onSaveInstanceState()` și se restaurează cu `onRestoreInstanceState()` (02 p.27).

**De ce contează.** Orice lucru scump (cameră, senzori, animații) se pornește în `onResume` și se oprește în `onPause`, altfel consumă baterie în fundal.

**Greșeli tipice.** Se pornește camera în `onCreate` și nu se oprește niciodată; se face muncă grea în `onPause` (trebuie să fie rapid).

**Sursă.** 02 p.27–33.

---

### 3.4 Starea: persistentă vs dinamică

**Ce este.** Din perspectiva ciclului de viață există două stări (02 p.27):

| Stare | Unde trăiește | Supraviețuiește la |
|---|---|---|
| **Persistentă** | baze de date, content providers, fișiere | orice, inclusiv proces ucis |
| **Dinamică** (UI / instance state) | memorie, `Bundle` | recrearea activity-ului (rotire ecran) |

**De ce contează.** Rotirea ecranului distruge și recreează activity-ul: ce nu e în `Bundle` sau pe disc se pierde.

**Sursă.** 02 p.27.

---

## 4. Intents

### 4.1 Ce este un Intent

**Ce este.** Un mesaj asincron prin care o componentă cere sistemului să facă ceva: să pornească o activity, să apeleze un service, să trimită un mesaj, să partajeze date (02 p.34).

**De ce contează.** Este singurul mecanism standard de comunicare între componente și între aplicații.

**Cum funcționează.** Activity A creează `Intent` (ce + date) → sistemul găsește ținta → Activity B pornește (02 p.35).

**Sursă.** 02 p.34–35.

---

### 4.2 Explicit vs implicit

| | **Explicit** | **Implicit** |
|---|---|---|
| Ce numește | clasa exactă | o acțiune |
| Unde | în aplicația ta | orice aplicație capabilă |
| Ținta | mereu aceeași | aleasă de sistem / utilizator |
| Sursă | 02 p.36, 49 | 02 p.36, 49 |

**Cod — explicit.**

```java
Intent intent = new Intent(this, DetailActivity.class);
startActivity(intent);
finish();                       // închide ecranul curent
```

**Cod — implicit.**

```java
Intent web = new Intent(Intent.ACTION_VIEW, Uri.parse("https://developer.android.com"));
startActivity(web);

Intent call = new Intent(Intent.ACTION_DIAL, Uri.parse("tel:0212345678"));
startActivity(call);

Intent share = new Intent(Intent.ACTION_SEND);
share.setType("text/plain");
share.putExtra(Intent.EXTRA_TEXT, "Hello!");
startActivity(Intent.createChooser(share, "Share via"));
```

**Greșeli tipice.** Se folosește implicit când ținta e în aceeași aplicație (fragil); se folosește explicit pentru „deschide un link” (nu poți deschide browserul altcuiva direct).

**Sursă.** 02 p.36–37, 47, 49.

---

### 4.3 Extras și `Bundle`

**Ce este.** Datele atașate unui Intent, transportate într-un `Bundle` (02 p.38, 42).

**Cum funcționează.**
- Trimitere: `putExtra(key, value)`, `putExtras(bundle)`.
- Citire: `getIntent().getStringExtra("title")`, `getLongExtra("note_id", -1)`, `getExtras()`.
- Ce poate călători: primitive, `String`, arrays, liste, `Parcelable`; ține-le mici, tranzacțiile sunt limitate (02 p.40).

**Cod minim.**

```java
// expeditor
Intent i = new Intent(this, DetailActivity.class);
i.putExtra("note_id", 42L);
i.putExtra("title", "Groceries");
startActivity(i);

// destinatar, în onCreate()
long id = getIntent().getLongExtra("note_id", -1);
String title = getIntent().getStringExtra("title");
```

**Greșeli tipice.** Chei scrise de mână în două locuri (folosește constante); lipsa valorii implicite la citire.

**Sursă.** 02 p.38, 40, 42.

---

### 4.4 Rezultat de la altă Activity

**Ce este.** Un activity poate returna un rezultat celui care l-a lansat (02 p.39).

**Cod minim.**

```java
ActivityResultLauncher<Intent> editNote = registerForActivityResult(
    new ActivityResultContracts.StartActivityForResult(),
    result -> {
        if (result.getResultCode() == RESULT_OK) {
            String t = result.getData().getStringExtra("title");
            titleView.setText(t);
        }
    });
editNote.launch(new Intent(this, EditActivity.class));

// în EditActivity:
setResult(RESULT_OK, data);
finish();
```

**Greșeli tipice.** Se folosește API-ul vechi `startActivityForResult` (depreciat) în loc de `ActivityResultLauncher`.

**Sursă.** 02 p.39.

---

### 4.5 Intent filters

**Ce este.** Declarația din manifest prin care o componentă anunță ce intenții acceptă (02 p.43–46).

```xml
<activity android:name=".ShareActivity" android:exported="true">
    <intent-filter>
        <action android:name="android.intent.action.SEND" />
        <category android:name="android.intent.category.DEFAULT" />
        <data android:mimeType="text/plain" />
    </intent-filter>
</activity>
```

**Cum funcționează.** Filtrul are trei părți: `<action>`, `<category>`, `<data>` (02 p.45). Cu el, aplicația apare în share sheet (02 p.46).

**Greșeli tipice.** `exported="false"` pe o componentă care trebuie apelată din afară; lipsa `DEFAULT` la filtrele implicite.

**Sursă.** 02 p.43–46.

---

### 4.6 Broadcast intents

**Ce este.** Intenții de sistem trimise tuturor receptorilor interesați (02 p.36).

**Cum funcționează.**
- **Normal** (asincron): ajunge la toți receptorii.
- **Ordered**: ajunge la un receptor, care decide dacă îl trimite mai departe sau îl blochează.

**Sursă.** 02 p.36.

---

## 5. UI: View, ViewGroup și layout-uri

### 5.1 View vs ViewGroup

**Ce este.** Tot ce se vede este un `View`; containerele sunt `ViewGroup` (extinde `View`) (04 p.22–23).

- `View` = widget: `TextView`, `Button`, `ImageView`…
- `ViewGroup` = container: `LinearLayout`, `ConstraintLayout`, `ScrollView`…

**De ce contează.** Layout-ul este un arbore de `View`/`ViewGroup`; performanța depinde de adâncimea arborelui (04 p.8).

**Sursă.** 04 p.22–23; 03 p.29.

---

### 5.2 Declarativ (XML) vs procedural (Java)

| | **XML** | **Java** |
|---|---|---|
| Ce descrie | *ce* se vede | *cum* se construiește, pas cu pas |
| Când | structură statică, multe dimensiuni | view-uri cunoscute la runtime, animații |
| Sursă | 04 p.16, 21 | 04 p.16, 21 |

**Cod — XML.**

```xml
<LinearLayout
    android:layout_width="match_parent"
    android:layout_height="match_parent"
    android:orientation="vertical"
    android:padding="16dp">
    <TextView android:layout_width="wrap_content"
              android:layout_height="wrap_content"
              android:text="Hello!" />
    <Button android:layout_width="wrap_content"
            android:layout_height="wrap_content"
            android:text="Tap me" />
</LinearLayout>
```

**Cod — Java.**

```java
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

**Aceeași proprietate, două notații:** `android:text="Hi"` ↔ `button.setText("Hi")`; `android:visibility="gone"` ↔ `setVisibility(View.GONE)` (04 p.20).

**Sursă.** 04 p.16–21; 03 p.23–24, 44–52.

---

### 5.3 Layout-uri

| Layout | Cum așază | Când | Sursă |
|---|---|---|---|
| **LinearLayout** | într-o direcție (vertical/horizontal), cu `layout_weight` pentru proporții | formulare simple, rânduri/coloane | 03 p.56–58 |
| **FrameLayout** | stivă, ultimul copil deasupra | un singur element, suprapuneri | 03 p.60–61 |
| **ScrollView** | un singur copil, derulare | conținut mai înalt decât ecranul | 03 p.62 |
| **TableLayout** (legacy) | rânduri și coloane | tabele simple | 03 p.63–65 |
| **GridLayout** | grilă cu `columnCount`, `rowSpan`, `columnSpan` | grile fixe | 03 p.66–67 |
| **RelativeLayout** (legacy) | relativ la părinte și la frați | predecesorul ConstraintLayout | 03 p.68–69 |
| **ConstraintLayout** | constrângeri: ≥1 orizontală + 1 verticală per view | layout-uri plate, complexe | 04 p.5–13 |

**ConstraintLayout — reguli.**
- Fiecare view are nevoie de cel puțin o constrângere orizontală și una verticală; altfel „sare” în colțul stânga-sus la runtime (04 p.5).
- `match_constraint` (`0dp`) în loc de `match_parent` pe un copil (04 p.13).
- Chains distribuie un grup; guidelines = linii invizibile de aliniere; bias deplasează între constrângeri (04 p.7).
- Ierarhie plată = măsurare și desenare mai rapide (04 p.8).

**Cod — constrângeri.**

```xml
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

**Greșeli tipice.** `match_parent` pe copil într-un ConstraintLayout; lipsa unei constrângeri → view în colț.

**Sursă.** 03 p.56–69; 04 p.5–13.

---

### 5.4 Proprietăți, dimensiuni și unități

**Ce este.** Fiecare view are proprietăți (`android:*`) și parametri de layout (`android:layout_*`, trimiși părintelui) (03 p.25).

**Proprietăți esențiale** (03 p.42):

| Proprietate | Efect |
|---|---|
| `android:id` | identificator; `@+id/nume` la definire, `@id/nume` / `R.id.nume` la folosire |
| `android:layout_width/height` | `wrap_content`, `match_parent` sau valoare fixă |
| `android:padding` | spațiu **în interior**, între margine și conținut |
| `android:layout_margin` | spațiu **în exterior**, între view și vecini |
| `android:gravity` | alinierea conținutului în view |
| `android:layout_gravity` | alinierea view-ului în părinte |
| `android:visibility` | `visible`, `invisible` (ocupă loc), `gone` (nu ocupă loc) |

**Unități** (03 p.32–35):
- `px` = pixeli reali — de evitat.
- `dp` = density-independent pixels, pentru dimensiuni.
- `sp` = scale-independent pixels, pentru fonturi (respectă preferința utilizatorului).
- `pt`, `mm`, `in` = dimensiuni fizice.
- Buckets: ldpi ~120, mdpi ~160 (bază), hdpi ~240, xhdpi ~320, xxhdpi ~480, xxxhdpi ~640 (03 p.34).
- Regula imaginilor: **3:4:6:8:12:16** (36/48/72/96/144/192 px) (03 p.37).
- Conversie: `TypedValue.applyDimension(COMPLEX_UNIT_DIP, dp, dm)` sau `dm.density * dp` (03 p.39).

**Greșeli tipice.** `px` în loc de `dp`; `sp` pentru dimensiuni de layout; confuzia padding/margin.

**Sursă.** 03 p.25–42.

---

### 5.5 Resurse

**Ce este.** Valori și fișiere referite prin `@tip/nume` (03 p.26).

- În proiect: `@dimen/dim_font`, `@color/culoare_fundal`, `@string/app_name`.
- Predefinite: `@android:color/background_light`, `@android:string/dialog_alert_title`.
- În Java: `R.id.nume`, `R.layout.nume`, `R.string.nume`.

**Sursă.** 03 p.26, 41.

---

### 5.6 `findViewById`

**Ce este.** Metoda prin care obții referința la un view declarat în XML (03 p.31).

```java
TextView tv = (TextView) findViewById(R.id.textViewTitlul);
tv.setText("text stabilit din cod");
```

**De ce contează.** Se apelează **după** `setContentView()` — înainte, arborele nu există.

**Greșeli tipice.** Cast greșit → `ClassCastException`; ID greșit → `NullPointerException` la runtime (04 p.41).

**Sursă.** 03 p.31; 04 p.41.

---

### 5.7 Include, Merge, ViewStub

**Ce este.** Trei mecanisme de compunere a layout-urilor (03 p.70):
- **include** — inserează un layout într-altul (reutilizare).
- **merge** — unește elemente în același părinte (fără nivel suplimentar).
- **ViewStub** — încarcă un layout la runtime, la cerere (deferred inflation).

**Sursă.** 03 p.70.

---

## 6. Controale (widgets)

Toate sunt în `android.widget.*` și extind `View` (04 p.24).

### 6.1 Text

| Control | Rol | Sursă |
|---|---|---|
| **TextView** | text static, read-only | 04 p.26 |
| **EditText** | input; `inputType` filtrează ce se poate tasta | 04 p.26 |
| **AutoCompleteTextView** | EditText cu sugestii dintr-o listă | 04 p.26 |

**Citire și validare.**

```java
String name = nameInput.getText().toString().trim();
if (name.isEmpty()) {
    nameInput.setError("Required");
    return;
}
Toast.makeText(this, "Hi " + name, Toast.LENGTH_SHORT).show();
```

**Sursă.** 04 p.26, 39.

---

### 6.2 Butoane și selecție

| Control | Rol | Sursă |
|---|---|---|
| **Button** | buton standard (extinde TextView) | 04 p.27 |
| **RadioButton** | selecție exclusivă, grupat în **RadioGroup** | 04 p.27, 31 |
| **CheckBox** | selecție multiplă, independentă | 04 p.27 |
| **ToggleButton** | două stări (ON/OFF) | 04 p.27 |
| **Switch** | toggle glisant (API 14+) | 04 p.27 |

**Sursă.** 04 p.27, 31.

---

### 6.3 Imagini

| Control | Rol | Sursă |
|---|---|---|
| **ImageView** | afișează o imagine (drawable/bitmap) | 04 p.28 |
| **ImageButton** | buton cu imagine (extinde ImageView) | 04 p.28 |

**Sursă.** 04 p.28.

---

### 6.4 Progres și valori

| Control | Rol | Sursă |
|---|---|---|
| **ProgressBar** | determinate (max 100) sau indeterminate (spinner) | 04 p.29 |
| **SeekBar** | alegere valoare prin glisare (extinde ProgressBar) | 04 p.29 |

**Sursă.** 04 p.29.

---

### 6.5 Dată și timp

| Control | Rol | Sursă |
|---|---|---|
| **DatePicker** | selectează data (calendar sau spinner) | 04 p.30 |
| **TimePicker** | selectează ora (24h sau AM/PM) | 04 p.30 |
| **AnalogClock** | ceas analogic — depreciat din API 23 | 04 p.30 |

**Sursă.** 04 p.30.

---

### 6.6 Liste și drop-down

| Control | Rol | Sursă |
|---|---|---|
| **Spinner** | drop-down cu o singură valoare; itemii vin din **Adapter** | 04 p.31 |
| **ListView** | listă verticală derulantă, alimentată de **Adapter** | 04 p.32 |
| **GridView** | grilă 2D, `numColumns` | 04 p.32 |
| **ExpandableListView** | listă cu două niveluri (grupuri → copii) | 04 p.32 |
| **RecyclerView** | listă modernă, reciclată (AndroidX) | 04 p.33; 05 p.19–36 |

**Sursă.** 04 p.31–33.

---

### 6.7 Biblioteci de suport

**Ce este.** AndroidX (Jetpack) și Material Components aduc componente noi: `ViewPager`, `DrawerLayout`, `RecyclerView`, Floating Action Button, `Snackbar`, `Toolbar` (04 p.33).

```groovy
implementation 'com.google.android.material:material:<version>'
implementation 'androidx.recyclerview:recyclerview:<version>'
implementation 'androidx.viewpager2:viewpager2:<version>'
implementation 'androidx.drawerlayout:drawerlayout:<version>'
```

**Sursă.** 04 p.33–34.

---

## 7. Evenimente

### 7.1 Modelul listener

**Ce este.** Un tap parcurge: utilizator → eveniment tactil → View atins → listener → callback-ul tău, pe **main thread** (04 p.36).

**Cum funcționează.** Trei piese (04 p.37):
1. **Interfața listener**: `View.OnClickListener`.
2. **Metoda de handling**: `onClick(View v)`.
3. **Înregistrarea**: `setOnClickListener(...)`.

**Cod minim.**

```java
private int count = 0;
Button plus = findViewById(R.id.plus);
TextView counter = findViewById(R.id.counter);
plus.setOnClickListener(v -> {
    count++;
    counter.setText(String.valueOf(count));
});
```

**Sursă.** 04 p.36–38.

---

### 7.2 Cele patru moduri de a scrie un listener

| # | Mod | Unde stă handler-ul | Bun pentru | Atenție | Sursă |
|---|---|---|---|---|---|
| 1a | Activity implementează interfața | în Activity | view-uri cu logică comună | testează `view.getId()`; `if/else`, nu `switch` | 04 p.44 |
| 1b | Clasă separată | fișier propriu | reutilizare între ecrane | nu vede câmpurile Activity-ului; primește `Context` | 04 p.45 |
| 2 | Clasă anonimă | inline, la înregistrare | handler-uri unicat, pre-Java 8 | boilerplate; `MainActivity.this` | 04 p.46 |
| 3 | Lambda | inline, la înregistrare | majoritatea cazurilor azi | corp lung → method reference | 04 p.47 |
| 4 | `android:onClick` în XML | Activity, numit în XML | layout-uri mici | căutare la runtime, doar Activity | 04 p.48 |

**Cod — 1a.**

```java
public class MainActivity extends AppCompatActivity implements View.OnClickListener {
    @Override protected void onCreate(Bundle savedInstanceState) {
        super.onCreate(savedInstanceState);
        btnSave.setOnClickListener(this);
        btnCancel.setOnClickListener(this);
    }
    @Override public void onClick(View view) {
        if (view.getId() == R.id.btnSave) { /* save */ }
        else if (view.getId() == R.id.btnCancel) { /* cancel */ }
    }
}
```

**Cod — 3.**

```java
button.setOnClickListener(v -> {
    Toast.makeText(this, "Clicked", Toast.LENGTH_SHORT).show();
});
// sau method reference:
button.setOnClickListener(this::onSaveClicked);
```

**Greșeli tipice.** `switch` pe `R.id` — valorile nu mai sunt constante de compilare în pluginurile Gradle recente (04 p.44); `android:onClick` cu nume greșit crapă la primul tap (04 p.48).

**Sursă.** 04 p.43–49.

---

### 7.3 Alți listeneri utili

| Listener | Se declanșează la | Sursă |
|---|---|---|
| `setOnLongClickListener` | apăsare lungă | 04 p.40 |
| `setOnCheckedChangeListener` | CheckBox, Switch, RadioGroup | 04 p.40 |
| `addTextChangedListener` | fiecare tastă (TextWatcher) | 04 p.40 |
| `setOnSeekBarChangeListener` | slider mișcat | 04 p.40 |
| `setOnEditorActionListener` | tasta „Done” de pe tastatură | 04 p.40 |

**Sursă.** 04 p.40.

---

## 8. Binding

### 8.1 `findViewById` vs View Binding

| | **findViewById** | **View Binding** |
|---|---|---|
| Când se rezolvă | la runtime | la build time |
| Siguranță | ID greșit / cast greșit → crash la runtime | type-safe și null-safe, erori la compilare |
| Cod | un apel per view | un câmp per view cu id |
| Sursă | 04 p.41 | 04 p.41 |

**De ce contează.** View Binding elimină întreaga clasă de bug-uri „am greșit ID-ul” și face codul mai scurt.

**Sursă.** 04 p.41.

---

### 8.2 View Binding pas cu pas

**1. Activează în `build.gradle`.**

```groovy
android {
    buildFeatures { viewBinding = true }
}
```

**2. Folosește clasa generată** (numele = numele layout-ului în PascalCase + `Binding`).

```java
private ActivityMainBinding binding;

@Override
protected void onCreate(Bundle savedInstanceState) {
    super.onCreate(savedInstanceState);
    binding = ActivityMainBinding.inflate(getLayoutInflater());
    setContentView(binding.getRoot());
    binding.sendButton.setOnClickListener(v -> send());
}
```

**Greșeli tipice.** Uiți `buildFeatures` → clasa nu există; folosești `binding` înainte de `inflate`; numele câmpului diferă de id (se transformă în camelCase).

**Sursă.** 04 p.42.

---

## 9. Adaptoare și liste

### 9.1 Ce este un adapter

**Ce este.** Puntea dintre **sursa de date** (Array, ArrayList, Cursor) și **controlul de listă** (ListView, Spinner, GridView): creează un `View` pentru fiecare element (05 p.5–6, 8).

**De ce contează.** Listele nu stochează view-uri pentru toate elementele — adapterul le creează și le refolosește la cerere.

**Sursă.** 05 p.5–8.

---

### 9.2 ArrayAdapter

**Ce este.** Cel mai simplu adapter: un rând = o linie de text (05 p.9, 11).

**Cum funcționează.** Afișează `String`-ul sau `toString()`-ul obiectului (05 p.9).

```java
String[] countries = {"Romania", "Bulgaria", "Greece"};
ArrayAdapter<String> adapter = new ArrayAdapter<>(
    this, android.R.layout.simple_list_item_1, countries);
lv.setAdapter(adapter);
```

**Greșeli tipice.** Te aștepți să afișeze altceva decât `toString()` — suprascrie-l în model (05 p.10).

**Sursă.** 05 p.9–11.

---

### 9.3 SimpleAdapter

**Ce este.** Adapter pentru rânduri cu mai multe valori text (05 p.9, 12–13).

**Cum funcționează.** Fiecare rând este un `Map<String,String>`; cheile se asociază cu ID-uri de view prin două array-uri paralele `from` / `to` (05 p.12–13).

```java
final String NAME = "name";
final String POPULATION = "population";
List<Map<String, String>> data = new ArrayList<>();
for (Country country : countryList) {
    Map<String, String> row = new HashMap<>();
    row.put(NAME, country.getName());
    row.put(POPULATION, String.valueOf(country.getPopulation()));
    data.add(row);
}

String[] from = {NAME, POPULATION};
int[] to = {android.R.id.text1, android.R.id.text2};
SimpleAdapter adapter = new SimpleAdapter(
    this, data, android.R.layout.simple_list_item_2, from, to);
lv.setAdapter(adapter);
```

**Greșeli tipice.** Ordinea din `from` și `to` trebuie să corespundă pozițional (05 p.13); valorile numerice se convertesc la `String`.

**Sursă.** 05 p.12–13.

---

### 9.4 BaseAdapter + ViewHolder

**Ce este.** Adapter custom pentru rânduri cu layout propriu, imagini sau logică (05 p.9, 14–18).

**Cele patru metode** (05 p.14):

| Metodă | Rol |
|---|---|
| `int getCount()` | numărul de elemente |
| `Object getItem(int position)` | elementul de la poziția dată |
| `long getItemId(int position)` | ID-ul elementului |
| `View getView(int position, View convertView, ViewGroup parent)` | construiește/refolosește rândul |

**Pattern-ul ViewHolder** (05 p.16–18): view-urile rândului se caută o singură dată, se stochează într-un obiect și se atașează rândului cu `setTag()`; la refolosire se recuperează cu `getTag()`.

```java
public class CountryAdapter extends BaseAdapter {
    private static class ViewHolder {
        ImageView flag;
        TextView name;
        TextView population;
    }
    private final List<Country> countries;
    private final LayoutInflater layoutInflater;

    public CountryAdapter(Context context, List<Country> countries) {
        this.layoutInflater = LayoutInflater.from(context);
        this.countries = countries;
    }

    @Override public int getCount() { return countries.size(); }
    @Override public Country getItem(int position) { return countries.get(position); }
    @Override public long getItemId(int position) { return position; }

    @Override
    public View getView(int position, View convertView, ViewGroup parent) {
        ViewHolder holder;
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
    }
}
```

**Greșeli tipice.** `findViewById` la fiecare `getView` (lent); uiți ramura `else` și recreezi rândul; uiți `setTag`/`getTag`.

**Sursă.** 05 p.14–18.

---

### 9.5 RecyclerView

**Ce este.** Lista modernă: reciclează rândurile care ies din ecran (05 p.19–28).

**De ce contează.** 1000 de elemente într-un `ScrollView` = 1000 de view-uri; cu RecyclerView = ~12 (05 p.20).

**Patru componente** (05 p.22):

| Componentă | Rol |
|---|---|
| **RecyclerView** | containerul care derulează |
| **Adapter** | creează și leagă rândurile |
| **ViewHolder** | ține view-urile unui rând |
| **LayoutManager** | aranjarea: linear, grid, staggered |

**Cum funcționează** (05 p.26–27):
- `onCreateViewHolder()` — se apelează de puține ori: inflatează rândul.
- `onBindViewHolder()` — se apelează la fiecare apariție a rândului: pune datele.
- `getItemCount()` — numărul de elemente.
- Rândurile reciclate se întorc în `onBindViewHolder`.

```java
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

**Wiring în Activity** (05 p.28):

```java
binding.list.setLayoutManager(new LinearLayoutManager(this));
binding.list.setAdapter(new NoteAdapter(notes));
```

**Greșeli tipice.** Uiți `setLayoutManager` → listă goală, fără eroare (05 p.37, Q3); uiți `getItemCount` → nimic nu apare.

**Sursă.** 05 p.19–28, 36–37.

---

### 9.6 ListAdapter + DiffUtil

**Ce este.** Varianta care calculează diferențele dintre liste și animează schimbările (05 p.30–31).

| | `notifyDataSetChanged()` | `ListAdapter` + `DiffUtil` |
|---|---|---|
| Ce face | re-leagă tot | calculează diferența |
| Animații | nu | da |
| Scroll | pierde fluiditatea | păstrează |

```java
public class NoteAdapter extends ListAdapter<Note, NoteViewHolder> {
    public NoteAdapter() { super(DIFF); }
    static final DiffUtil.ItemCallback<Note> DIFF =
        new DiffUtil.ItemCallback<Note>() {
            public boolean areItemsTheSame(Note a, Note b) {
                return a.getId() == b.getId();
            }
            public boolean areContentsTheSame(Note a, Note b) {
                return a.equals(b);
            }
        };
}
// actualizare:
adapter.submitList(newList);
```

**Greșeli tipice.** `areItemsTheSame` compară identitatea (id), `areContentsTheSame` compară conținutul (equals) — inversarea lor strică animațiile (05 p.31).

**Sursă.** 05 p.30–31.

---

### 9.7 Click pe rând

**Ce este.** Adapterul expune o interfață; Activity-ul decide ce se întâmplă (05 p.29).

```java
public interface OnNoteClick {
    void onClick(Note note);
}
// în ViewHolder.bind():
b.getRoot().setOnClickListener(v -> listener.onClick(note));

// în Activity:
adapter = new NoteAdapter(notes, note -> openDetail(note.getId()));
```

**Sursă.** 05 p.29.

---

### 9.8 Layout managers

| Manager | Aranjare | Sursă |
|---|---|---|
| `LinearLayoutManager` | vertical sau orizontal | 05 p.32–33 |
| `GridLayoutManager` | coloane fixe | 05 p.32–33 |
| `StaggeredGridLayoutManager` | înălțimi variabile | 05 p.32–33 |

```java
list.setLayoutManager(new LinearLayoutManager(this));
list.setLayoutManager(new GridLayoutManager(this, 2));
list.setLayoutManager(new StaggeredGridLayoutManager(
    2, StaggeredGridLayoutManager.VERTICAL));
```

**Sursă.** 05 p.32–33.

---

### 9.9 Finisaje de listă

- **Divider**: `DividerItemDecoration` (05 p.34).
- **Swipe to delete**: `ItemTouchHelper` (05 p.34–35).
- **Empty state**: mesaj când lista e goală (05 p.34).
- **Ripple**: `?attr/selectableItemBackground` (05 p.34).

**Sursă.** 05 p.34–35.

---

## 10. Serializare

**Ce este.** Mecanismul prin care un obiect devine transportabil (în `Bundle`, între procese) (05 p.3).

**Cum funcționează.**
- **Parcelable** — specific Android, rapid, necesită implementare manuală (05 p.3, 40 din 02).
- **Serializable** — interfață Java standard, mai lentă.
- În extras pot călători primitive, `String`, arrays, liste și `Parcelable` (02 p.40).

**Greșeli tipice.** Se trimit obiecte mari prin `Bundle` — tranzacțiile au limită (02 p.40).

**Sursă.** 05 p.3; 02 p.40.

---

## 11. Persistența datelor

### 11.1 Ce spune cursul

**Atenție:** persistența **nu a fost predată** în cursurile 1–5. Apare doar în planul de curs: Unit 3 (7 săptămâni) acoperă „App Architecture, Data Persistence, Display Lists, Connect to Internet, Background Work, Persistency” (01 p.11).

Singura idee legată de persistență care apare în materiale este clasificarea stării:

- **Stare persistentă** — baza de date, content providers sau fișiere; supraviețuiește oricărei distrugeri (02 p.27).
- **Stare dinamică** — starea UI / instance state; se salvează în `Bundle` cu `onSaveInstanceState()` (02 p.27).

### 11.2 Opțiunile Android (din afara materialelor)

Următoarele **nu sunt în cele 5 cursuri** — sunt puse aici doar ca hartă pentru când vor fi predate:

| Mecanism | Ce stochează | Când se folosește |
|---|---|---|
| `SharedPreferences` | perechi cheie–valoare simple | setări, preferințe, flag-uri |
| Fișiere interne (`openFileOutput`) | text/binare în sandbox | fișiere mici, cache |
| **SQLite** / Room | date structurate, interogări | liste, relații, date mari |
| `ContentProvider` | date partajate între aplicații | contacte, media, partajare |
| Stocare externă / MediaStore | fișiere vizibile utilizatorului | imagini, documente |

**De ce contează.** La test și la proiect, orice dată care trebuie să supraviețuiască închiderii aplicației merge în stocare persistentă, nu în câmpuri statice.

**Sursă.** 01 p.11; 02 p.27 (pentru clasificare). Tabelul 11.2 este `(din afara materialelor)`.

---

## 12. Material Design și tema

### 12.1 Material Design 3

**Ce este.** Sistemul de design Google: 2014 Material Design → 2018 Material Theming → 2021 Material You (M3, culoare dinamică) → 2025 M3 Expressive (03 p.4).

**Culoare.** Se folosesc **roluri**, nu culori brute: Primary, Primary Container, Secondary, Secondary Container, Tertiary, Error, Surface (03 p.5). Culoarea dinamică preia paleta din wallpaper pe Android 12+ (03 p.6).

**Tipografie.** Scală: Display 57sp, Headline 32sp, Title 22sp, Body 16sp, Label 14sp (03 p.7).

**Butoane.** După emphasis: Filled, Tonal, Elevated, Outlined, Text (03 p.8).

**Sursă.** 03 p.4–8.

---

### 12.2 Temă vs stil

| | **Theme** | **Style** |
|---|---|---|
| Aplicare | tot app-ul sau un Activity | un singur view |
| Conținut | roluri de culoare, fonturi | dimensiune, culoare, padding |
| Atribut | `android:theme` | `style="@style/…"` |
| Sursă | 03 p.10 | 03 p.10 |

```xml
<!-- res/values/themes.xml -->
<style name="Theme.Notes" parent="Theme.Material3.DayNight.NoActionBar">
    <item name="colorPrimary">@color/brand</item>
    <item name="colorSecondary">@color/accent</item>
</style>
```

**Light/dark:** `values/` pentru tema luminoasă, `values-night/` pentru cea întunecată (03 p.12).

**Greșeli tipice.** Culori hardcodate în loc de `?attr/colorPrimary` → tema dark nu mai funcționează (03 p.11).

**Sursă.** 03 p.9–12.

---

### 12.3 Toolbar și meniuri

**Toolbar.** Se adaugă `MaterialToolbar` în layout și se înregistrează cu `setSupportActionBar(findViewById(R.id.toolbar))` (03 p.13). Anatomie: navigație, titlu, acțiuni, overflow (03 p.14).

**Meniuri** (03 p.18):
- **Options menu** — bara de sus, `⋮`.
- **Context menu** — apăsare lungă pe un element.
- **Popup menu** — ancorat la un view.

```xml
<!-- res/menu/main_menu.xml -->
<menu xmlns:app="http://schemas.android.com/apk/res-auto">
    <item android:id="@+id/search"
          android:icon="@drawable/ic_search"
          android:title="@string/search"
          app:showAsAction="ifRoom" />
    <item android:id="@+id/settings"
          android:title="@string/settings"
          app:showAsAction="never" />
</menu>
```

**`showAsAction`:** `always` = mereu pe bară; `ifRoom` = pe bară dacă încape, altfel în overflow; `never` = doar în overflow (03 p.16).

**Handling:** `onCreateOptionsMenu()` pentru inflate, `onOptionsItemSelected()` pentru click (03 p.17).

**Sursă.** 03 p.13–19.

---

### 12.4 Feedback: Toast, Snackbar, Dialog

| | **Toast** | **Snackbar** | **Dialog** |
|---|---|---|---|
| Durată | scurtă | scurtă | până la decizie |
| Acțiune | nu | da (una) | da (butoane) |
| Când | confirmare simplă | „Deleted – Undo” | decizie necesară |
| Sursă | 03 p.20 | 03 p.20–21 | 03 p.20–21 |

```java
Snackbar.make(binding.getRoot(), "Note deleted", Snackbar.LENGTH_LONG)
    .setAction("Undo", v -> restore(note))
    .show();

new MaterialAlertDialogBuilder(this)
    .setTitle("Delete note?")
    .setMessage("This cannot be undone.")
    .setPositiveButton("Delete", (dialog, which) -> delete(note))
    .setNegativeButton("Cancel", null)
    .show();
```

**Sursă.** 03 p.20–21.

---

## 13. Operații asincrone

Sursa acestui capitol este `06` = EN_DMA_06 - Android (Async Op), 39 de pagini. Citarea `06 p.N` folosește indexul paginii din fișierul PDF, nu numărul tipărit pe slide. Capitolul extinde ghidul cu munca în fundal anunțată în planul Unit 3 (01 p.11).

### 13.1 Main thread și ANR (`06` p.4–10)

**Ce este.**
- „One thread draws everything” [exact] (`06` p.4).
- Main thread-ul primește input: „Touch, keys” [exact] (`06` p.5).
- Main thread-ul apelează callback-urile aplicației: „onClick, onCreate…” [exact] (`06` p.5).
- Main thread-ul desenează cadrul: „Measure, layout, draw” [exact] (`06` p.5).
- Desenarea se repetă: „Repeats ~60–120 times per second” [exact] (`06` p.5).

**Cifre de reținut.**
- „16 ms per frame at 60 Hz” [exact] (`06` p.6).
- „5 s blocked → ANR dialog” [exact] (`06` p.6).
- „Application Not Responding” este sensul acronimului ANR [exact] (`06` p.8).

**Declanșatori ANR.**
- Inputul nu primește răspuns în 5 secunde cât timp activity-ul e în prim-plan [inferat] (`06` p.8).
- Un BroadcastReceiver din prim-plan nu răspunde la un eveniment de intrare (apăsare de tastă sau atingere a ecranului) în 5 secunde [inferat] (`06` p.8).
- Un BroadcastReceiver fără activity în prim-plan nu termină execuția într-un interval considerabil de timp [inferat] (`06` p.8).

**Diagnosticate în curs.**
- Operații I/O lente pe main thread [inferat] (`06` p.9).
- Un calcul lung pe main thread [inferat] (`06` p.9).
- Un apel binder sincron către alt proces, cu răspuns întârziat [inferat] (`06` p.9).
- Așteptarea unui bloc `synchronized` după o operație lungă din alt thread [inferat] (`06` p.9).
- Deadlock între main thread și alt thread, în același proces sau prin binder [inferat] (`06` p.9).

**Ce rulează unde.**
- Pe main thread se ating view-urile [inferat] (`06` p.10).
- Pe main thread se afișează dialoguri și toast-uri [inferat] (`06` p.10).
- Pe main thread se rulează doar lucru scurt și rapid [inferat] (`06` p.10).
- Rețeaua rulează obligatoriu pe background thread [inferat] (`06` p.10).
- Baza de date și fișierele rulează pe background thread [inferat] (`06` p.10).
- Calculele grele rulează pe background thread [inferat] (`06` p.10).
- Un main thread blocat îngheață interfața, iar utilizatorul poate închide aplicația la dialogul ANR [inferat] (`06` p.6–7).

**Greșeli tipice.** Mutarea unei operații de rețea pe main thread blochează desenarea cadrelor [inferat] (`06` p.5, 10).

**Sursă.** `06` p.4–10 (index PDF).

---

### 13.2 Thread și executor (`06` p.11–16)

**Ce este.**
- Un worker thread lasă main thread-ul să deseneze cadre în timp ce munca rulează: „UI keeps drawing frames while work runs” [exact] (`06` p.12).
- Un `Thread` brut se pornește cu `new Thread(() -> {...}).start()` [inferat] (`06` p.13).
- `runOnUiThread(() -> resultText.setText(data))` readuce rezultatul pe main thread [inferat] (`06` p.13).
- Evaluarea `Thread`-ului brut: „Simple to write” [exact] (`06` p.13).
- Evaluarea `Thread`-ului brut: „New thread every time” [exact] (`06` p.13).
- Evaluarea `Thread`-ului brut: „No lifecycle awareness” [exact] (`06` p.13).

```java
new Thread(() -> {
    // worker thread
    String data = download(url);
    // back to the main thread
    runOnUiThread(() -> resultText.setText(data));
}).start();
```

**Problemele thread-urilor brute și remedierile din slide.**
- „Unbounded creation” → „Threads are expensive” → „Executors / thread pools” [exact] (`06` p.14).
- „Hard to cancel” → „Keeps running after exit” → `Future/ExecutorService.shutdownNow()` [inferat] (`06` p.14).
- „Memory leaks” → „Lambda holds the Activity” → „ViewModel / WeakReference” [exact] (`06` p.14).
- „Rotation” → „Result for a dead Activity” → „use a ViewModel” [exact] (`06` p.14).

**Cum funcționează cu executorul.**
- `Executors.newFixedThreadPool(4)` creează un pool fix de patru fire de lucru [inferat] (`06` p.15).
- `new Handler(Looper.getMainLooper())` leagă un Handler de looper-ul principal [inferat] (`06` p.15).
- `io.execute(() -> ...)` trimite sarcina pe pool [inferat] (`06` p.15).
- `main.post(() -> adapter.submitList(notes))` trimite actualizarea înapoi pe main thread [inferat] (`06` p.15).

```java
private final ExecutorService io = Executors.newFixedThreadPool(4);
private final Handler main = new Handler(Looper.getMainLooper());
void loadNotes() {
    io.execute(() -> {
        List<Note> notes = dao.getAllSync();   // worker
        main.post(() -> adapter.submitList(notes));   // main
    });
}
```

**Drumul dus-întors.**
- Main thread-ul depune sarcina, iar pool-ul o execută [inferat] (`06` p.16).
- „Data ready” marchează momentul în care rezultatul e disponibil [exact] (`06` p.16).
- Main thread-ul actualizează interfața după ce datele sunt gata [inferat] (`06` p.16).
- „postValue() does the last hop for you” [exact] (`06` p.16); slide-ul atribuie ultimul salt lui `postValue()`, nu lui `Handler.post()` [inferat] (`06` p.16).

**Greșeli tipice.** Un Handler care ține o referință la Activity poate preveni eliberarea acesteia [inferat] (`06` p.14).

**Sursă.** `06` p.12–16 (index PDF).

---

### 13.3 Handler, Looper și MessageQueue (`06` p.17–20)

**Ce este.**
- `Handler.post()` „Adds a Runnable” [exact] (`06` p.18).
- `MessageQueue` conține sarcinile în așteptare: „Waiting tasks” [exact] (`06` p.18).
- `Looper` „Takes the next task” [exact] (`06` p.18).
- `run()` se execută „On the Looper’s thread” [exact] (`06` p.18).

**Metodele lui Handler din slide.**
- `post()` — „causes the Runnable object to be added to the message queue” [exact] (`06` p.19).
- `dispatchMessage()` — „handle system message on the thread where it is called” [exact] (`06` p.19).
- `sendMessage()` — „pushes a message onto the end of the message queue of the thread where the Handler was created” [exact] (`06` p.19).
- `obtainMessage()` — „returns a new Message from the global message pool” [exact] (`06` p.19).
- `handleMessage()` — „used to handle the message into subclasses” [exact] (`06` p.19).
- `getMainLooper()` — „returns the Looper for the main thread” [exact] (`06` p.19).

**Repetarea unei sarcini.**
- `handler.postDelayed(this, 1000)` reprogramează sarcina la fiecare secundă [inferat] (`06` p.20).
- `handler.removeCallbacks(tick)` în `onStop()` oprește sarcina repetată [inferat] (`06` p.20).

```java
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

**Greșeli tipice.** Un `Runnable` reprogramat fără `removeCallbacks()` continuă și după ce ecranul nu mai e activ [inferat] (`06` p.20).

**Sursă.** `06` p.18–20 (index PDF).

---

### 13.4 WorkManager (`06` p.21–24)

**De ce WorkManager.**
- „Guaranteed” — „Survives app exit & reboot” [exact] (`06` p.22).
- „Constraints” — „Network, charging, battery” [exact] (`06` p.22).
- „Retries” — „Backoff on failure” [exact] (`06` p.22).
- Munca poate fi „One-time or periodic”, cu minim „every 15 minutes” pentru cea periodică [exact] (`06` p.22).

**Definirea unui Worker.**
- `SyncWorker extends Worker` definește lucrarea [inferat] (`06` p.23).
- `doWork()` rulează „already on a background thread” [exact] (`06` p.23).
- `Result.success()` încheie lucrarea cu succes [inferat] (`06` p.23).
- `Result.retry()` programează o reîncercare după `IOException` [inferat] (`06` p.23).

```java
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

**Programarea unei lucrări.**
- `Constraints.Builder` construiește condițiile [inferat] (`06` p.24).
- `setRequiredNetworkType(NetworkType.CONNECTED)` cere rețea disponibilă [inferat] (`06` p.24).
- `setRequiresBatteryNotLow(true)` cere baterie nu scăzută [inferat] (`06` p.24).
- `new PeriodicWorkRequest.Builder(SyncWorker.class, 12, TimeUnit.HOURS)` definește o lucrare periodică la 12 ore [inferat] (`06` p.24).
- `enqueueUniquePeriodicWork("sync", ExistingPeriodicWorkPolicy.KEEP, sync)` evită duplicatele păstrând lucrarea existentă [inferat] (`06` p.24).

```java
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

**Greșeli tipice.** Folosirea unui thread obișnuit pentru muncă ce trebuie să supraviețuiască închiderii aplicației nu oferă garanția din slide [inferat] (`06` p.22).

**Sursă.** `06` p.22–24 (index PDF).

---

### 13.5 Alegerea uneltei (`06` p.25–26)

| Unealtă | Pentru ce | Teorie (sursă) |
|---|---|---|
| Main thread | „Update views, short logic” | [exact] (`06` p.26) |
| ExecutorService | „Short work while the screen is open” | [exact] (`06` p.26) |
| WorkManager | „Must finish, even after app exit” | [exact] (`06` p.26) |
| Foreground service | „Ongoing, user-visible (music, navigation)” | [exact] (`06` p.26) |
| AlarmManager | „Exact-time alarms, calendar reminders” | [exact] (`06` p.26) |

**Regulile din sinteză.**
- „Never block the main thread” [exact] (`06` p.35).
- „Views only on main thread” [exact] (`06` p.35).
- „Share one thread pool” [exact] (`06` p.35).
- „Handler posts to a Looper” [exact] (`06` p.35).
- „WorkManager for guaranteed work” [exact] (`06` p.35).

**Sursă.** `06` p.26, 35 (index PDF).

---

### 13.6 AsyncTask, etichetat obsolete (`06` p.27–34)

**Eticheta din slide.**
- Slide-ul poartă titlul „AsyncTask class -obsolete” [exact] (`06` p.27).
- Aceeași sursă prezintă și metodele clasice ale clasei [inferat] (`06` p.27–34); aici sunt prezentate ambele aspecte, fără a alege unilateral [inferat] (`06` p.27–34).

**Declarație și apel.**
- Clasa e abstractă: „AsyncTask<paramsType, progressType, resultType>” [exact] (`06` p.27).
- `doInBackground(paramsType… pars)` e o metodă implementată [inferat] (`06` p.27).
- `onProgressUpdate(progressType…pars)` e o metodă implementată [inferat] (`06` p.27).
- `onPostExecute(resultType par)` e o metodă implementată [inferat] (`06` p.27).
- `onPreExecute()` e o metodă implementată [inferat] (`06` p.27).
- Pornirea se face prin „execute(params) method” [exact] (`06` p.27).
- „Does not accept primitives, only object type values” [exact] (`06` p.27).

**Rolul metodelor.**
- `onPreExecute()` — „The first method executed after initializing a call” [exact] (`06` p.28).
- `doInBackground()` — „Heavily resource processing” [exact] (`06` p.28).
- `doInBackground()` — „Runs asynchronously” [exact] (`06` p.28).
- `onProgressUpdate()` — „It is constantly executed for displaying the progress of the doInBackground operations” [exact] (`06` p.28).
- `publishProgress()` declanșează actualizarea progresului [inferat] (`06` p.28).
- `onPostExecute()` — „Called after the doInBackground has finished processing” [exact] (`06` p.28).
- `onPostExecute()` — „Receives the result returned by the processing stage” [exact] (`06` p.28).

**Firele callback-urilor.**
- Pe UI thread: 1. `onPreExecute()` [inferat] (`06` p.29).
- Pe UI thread: 4. `onProgressUpdate()` [inferat] (`06` p.29).
- Pe UI thread: 5. `onPostExecute()` [inferat] (`06` p.29).
- Pe secondary thread: 2. `doInBackground()` [inferat] (`06` p.29).
- Pe secondary thread: 3. `publishProgress()` [inferat] (`06` p.29).

```java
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

**Detalii per metodă.**
- `onPreExecute()` „called once before the doInBackground() method” [exact] (`06` p.31).
- `onPreExecute()` inițializează ce e necesar pentru afișarea progresului [inferat] (`06` p.31).
- `doInBackground()` primește „variable number of arguments, an array of strings” [exact] (`06` p.32).
- Parametrii lui `doInBackground()` sunt trimiși din UI thread [inferat] (`06` p.32).
- `doInBackground()` returnează un parametru de tipul declarat de `AsyncTask` [inferat] (`06` p.32).
- `onPostExecute()` primește al treilea parametru din declarația `AsyncTask` [inferat] (`06` p.33).
- `onPostExecute()` rulează pe UI thread și poate interacționa cu controalele UI [inferat] (`06` p.33).
- `onProgressUpdate()` primește valorile trimise de `publishProgress()` din `doInBackground()` [inferat] (`06` p.34).
- `onProgressUpdate()` rulează pe UI thread și poate interacționa cu controalele UI [inferat] (`06` p.34).

**Greșeli tipice.** Trimiterea unui tip primitiv către `AsyncTask` e exclusă de declarația din slide [inferat] (`06` p.27).

**Sursă.** `06` p.27–34 (index PDF).

---

### 13.7 Tabel de recapitulare

| Comandă / cod / formulă / idee / principiu | Ce este și ce face | Exemple | Variante / flags / cazuri | Teorie (sursă) |
|---|---|---|---|---|
| `16 ms` / `60 Hz` | Bugetul unui cadru la 60 Hz | Un cadru desenat în 16 ms | ~60–120 cadre/s | [inferat] (`06` p.5–6) |
| `5 s` / ANR | Pragul după care apare dialogul ANR | Input fără răspuns în prim-plan | Și BroadcastReceiver fără răspuns | [inferat] (`06` p.6, 8) |
| Main thread | Desenează și rulează callback-urile UI | `onClick`, `onCreate`, „Measure, layout, draw” | Doar lucru scurt | [exact] (`06` p.5, 10) |
| `new Thread(...)` | Pornește un fir de lucru | `download(url)` | `runOnUiThread` pentru rezultat | [inferat] (`06` p.13) |
| `ExecutorService` | Pool care înlocuiește crearea nelimitată | `newFixedThreadPool(4)` | `shutdownNow()` la oprire | [inferat] (`06` p.14–15) |
| `main.post(...)` | Trimite rezultatul pe main thread | `adapter.submitList(notes)` | `postValue()` e altă cale | [inferat] (`06` p.15–16) |
| `Handler` / `MessageQueue` / `Looper` | Postează, păstrează și execută sarcinile | `post()`, `run()` | `sendMessage()`, `obtainMessage()` | [inferat] (`06` p.18–19) |
| `postDelayed` / `removeCallbacks` | Repetă și oprește o sarcină | Ceas care ticăie la 1 s | `onStop()` oprește ciclul | [inferat] (`06` p.20) |
| `WorkManager` | Muncă garantată, cu condiții | `enqueueUniquePeriodicWork` | One-time / periodic, min. 15 min | [inferat] (`06` p.22–24) |
| `Result.retry()` | Programează reîncercarea | Eșec `IOException` | Backoff la eșec | [inferat] (`06` p.22–23) |
| Alegerea uneltei | Potrivește unealta cu sarcina | Foreground service pentru muzică | AlarmManager pentru alarme exacte | [inferat] (`06` p.26) |
| `AsyncTask` (obsolete) | Clasă abstractă cu trei parametri generici | `<String,Double,Bitmap>` | Doar tipuri obiect, nu primitive | [inferat] (`06` p.27, 30) |
| Ordinea AsyncTask | Secvența callback-urilor pe două fire | `onPreExecute` → `doInBackground` → `onProgressUpdate` → `onPostExecute` | `publishProgress` pe firul secundar | [inferat] (`06` p.29) |

**Sursă.** `06` p.4–35 (index PDF); fiecare celulă din coloana `Teorie (sursă)` poartă citarea completă.

---

## 14. Tabel de sinteză

| Concept | Într-o propoziție | Curs |
|---|---|---|
| SoC | CPU + GPU + comunicație pe un cip | 01 p.18 |
| Dalvik / ART | `.dex` rulat de VM (JIT) / compilat AOT | 01 p.45–47 |
| APK | arhiva cu `.dex`, resurse, manifest, semnătură | 01 p.50 |
| minSdk / targetSdk / compileSdk | compatibilitate / testat / compilat | 02 p.9 |
| Manifest | identitatea + componentele + permisiunile | 02 p.5, 10 |
| Sandbox | user, ID, proces și memorie separate | 02 p.12 |
| Context | acces la resurse, servicii, fișiere, lansări | 02 p.19 |
| Activity | un ecran cu UI și ciclu de viață | 02 p.24–33 |
| Ciclu de viață | create → start → resume → pause → stop → destroy | 02 p.31 |
| Intent | mesaj asincron către o componentă | 02 p.34 |
| Explicit / implicit | clasă exactă / acțiune | 02 p.36, 49 |
| Extras | date în `Bundle`, chei + valori mici | 02 p.38, 40 |
| Intent filter | ce intenții acceptă o componentă | 02 p.43–46 |
| View / ViewGroup | widget / container | 04 p.22–23 |
| XML vs Java | declarativ / procedural | 04 p.16 |
| LinearLayout | o direcție + weight | 03 p.56–58 |
| ConstraintLayout | constrângeri, ierarhie plată | 04 p.5–13 |
| dp / sp | dimensiuni / fonturi scalate | 03 p.32–35 |
| findViewById | caută view-ul la runtime | 03 p.31 |
| View Binding | câmpuri type-safe generate la build | 04 p.41–42 |
| Listener | interfață + metodă + înregistrare | 04 p.37 |
| Lambda | forma scurtă a listenerului | 04 p.47 |
| Adapter | leagă datele de rânduri | 05 p.6 |
| ArrayAdapter | un rând = un text | 05 p.11 |
| SimpleAdapter | un rând = mai multe texte (map → view) | 05 p.12–13 |
| BaseAdapter + ViewHolder | rând custom, view-uri cache-uite | 05 p.14–18 |
| RecyclerView | reciclează rândurile | 05 p.19–28 |
| LayoutManager | aranjarea rândurilor | 05 p.32–33 |
| DiffUtil | diferențe + animații | 05 p.30–31 |
| Parcelable | serializare rapidă Android | 05 p.3; 02 p.40 |
| Persistență | **nepredat** — doar în planul Unit 3 | 01 p.11 |

---

## 15. Greșeli tipice adunate

1. **Activity nedeclarată în manifest** → crash la lansare (02 p.10).
2. **`setContentView()` înainte de `super.onCreate()`** → excepție (02 p.26).
3. **Camera/animаții pornite în `onCreate`** și neoprite în `onPause` → baterie consumată (02 p.32).
4. **Chei de extras scrise de mână** în două locuri → `null` la citire (02 p.38).
5. **`match_parent` pe copil în ConstraintLayout** → folosește `match_constraint` / `0dp` (04 p.13).
6. **Lipsă constrângere** → view-ul „sare” în colțul stânga-sus (04 p.5).
7. **`px` în loc de `dp`** → arată diferit pe ecrane diferite (03 p.32).
8. **Padding confundat cu margin** → spațiu în interior vs exterior (03 p.28).
9. **`switch` pe `R.id`** → valorile nu sunt constante de compilare (04 p.44).
10. **`android:onClick` cu nume greșit** → crash la primul tap (04 p.48).
11. **`findViewById` la fiecare `getView`** → listă lentă; folosește ViewHolder (05 p.18).
12. **Uiți `setLayoutManager`** → RecyclerView gol, fără eroare (05 p.37).
13. **Uiți `getItemCount`** → nimic nu apare în listă (05 p.26).
14. **`areItemsTheSame` vs `areContentsTheSame` inversate** → animații greșite (05 p.31).
15. **Culori hardcodate** → tema dark nu funcționează (03 p.11).
16. **Permisiune declarată, dar necerută la runtime** → apelul eșuează (02 p.17).

---

## Surse și acoperire

| Fișier | Curs | Pagini | Ce acoperă |
|---|---|---|---|
| `01` | EN_DMA_01 - Android (Intro) | 70 | dispozitiv, OS, stivă, runtime, SDK, unelte |
| `02` | EN_DMA_02 - Android (Basics) | 52 | proiect, manifest, permisiuni, componente, ciclu de viață, intents |
| `03` | EN_DMA_03 - Android (UI-UX) | 73 | Material Design, toolbar, meniuri, layout-uri, unități, UI procedural |
| `04` | EN_DMA_04 - Android (UI-UX Controls) | 51 | ConstraintLayout, controale, listeneri, View Binding |
| `05` | EN_DMA_05 - Android (UI-UX Adapters) | 39 | adaptoare, ListView, RecyclerView, DiffUtil, layout managers |
| `06` | EN_DMA_06 - Android (Async Op) | 39 | operații asincrone: main thread și ANR, thread/executor, Handler/Looper, WorkManager, alegerea uneltei, AsyncTask |

**Nu este acoperit de cursuri (la 2026-11-17):** persistența datelor (doar anunțată în plan, 01 p.11), arhitectura aplicației (MVVM etc.), conectarea la internet, background work — acum predat în `06` p.4–34 (main thread, thread/executor, Handler/Looper, WorkManager, alegerea uneltei, AsyncTask), Kotlin + Compose (Unit 4).

**Documente înrudite:** `Cheatsheet.md` (tabel pe unități, cursurile 1–2), `Sinteza teorie.md` (sinteză narativă, cursurile 1–2), `Glosar.md` (termeni EN–RO), `Surse si acoperire.md` (manifest), `Pe saptamani/9 noiembrie - 15 noiembrie - cheatsheet.md`, `Pe saptamani/9 noiembrie - 15 noiembrie - quiz.md`, `Pe saptamani/9 noiembrie - 15 noiembrie - flashcards.md` (materiale săptămânale pentru cursul 6).
