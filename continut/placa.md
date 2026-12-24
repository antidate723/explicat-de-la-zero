# Placa de bază, de la butonul de pornire la litera A

## 1. Cine ascultă când procesorul e oprit?

Ai laptopul pe masă. Ridici capacul, apeși scurt butonul de pornire și iei degetul. Ecranul încă e negru. După o vreme deschizi editorul, ții Shift și apeși tasta A. Apare litera. Salvezi, închizi laptopul și, când îl redeschizi, găsești litera în fișier.

Întoarce-te la clipa în care ai ridicat degetul. Contactul din buton s-a desfăcut. Prin el nu mai trece curent. Totuși, abia acum încep să consume serios piesele din laptop. **Ce curent ai întrerupt când ai luat degetul și cine îi dă procesorului voie să execute prima instrucțiune?**

Urmărește separat drumul energiei și drumul comenzilor. O să le întâlnești la fiecare pas. Săgeata dinspre buton spune că apăsarea schimbă o decizie. Săgeata dinspre baterie arată de unde vine energia pentru a pune decizia în practică.

```text
 Baterie sau alimentator
          │
          ├──► Alimentare de veghe ──► Mic calculator de veghe
          │                                     ▲       │
          │                                 Buton       │ comenzi
          ▼                                             │
 Circuite care schimbă tensiunea ◄──────────────────────╯
          │
          ▼
 Alimentări stabile + ritm stabil ──► Eliberarea procesorului
                                                │
 Programul de pornire ──────────────────────────┤
                                                ▼
 Tastatură ──► Sistem de operare ──► Editor ──► Memorie de lucru
                                                │
                              ┌─────────────────┴──────────────┐
                              ▼                                ▼
                       Imagine pe ecran                Fișier pe disc
```

Construim pe hârtie un singur laptop. Îi alegem componentele și timpii ca să putem verifica toate legăturile dintre calcule. Când vom cere mult procesorului, îl vom alimenta la \(1{,}2\) volți și îi vom da \(40\) de amperi. Aceasta este o stare de lucru aleasă pentru dimensionare. La prima instrucțiune și în așteptarea unei taste consumul poate fi mult mai mic. Nu poți afla energia necesară scrierii unei litere din puterea maximă a unui procesor.

### 1.1. Ce ai putea măsura între două puncte

Imaginează-ți o buclă închisă, cu o sursă și o piesă care se încălzește. În metal există deja particule încărcate electric, electronii. Când închizi bucla, câmpul electric le pune în mișcare ordonată. Prin convenție, săgeata curentului arată sensul în care s-ar mișca o sarcină pozitivă, invers față de deplasarea ordonată a electronilor din cupru.

```text
              curent convențional
         ╭───────────►────────────╮
         │                        │
       + ●                        ●
        sursă              piesă care se încălzește
       − ●                        ●
         │                        │
         ╰───────────◄────────────╯
                     retur
```

Măsori cantitatea de sarcină \(Q\) în coulombi, cu simbolul C. Imaginează-ți o secțiune prin fir și numără câtă sarcină trece prin ea într-un timp \(t\), în secunde. Împarți la timp ca să afli cât trece în fiecare secundă, în medie. Ai definit curentul \(I\). Un amper, scris A, înseamnă un coulomb pe secundă. Dacă în regimul nostru trec \(40\) C în fiecare secundă, în \(0{,}5\) s trec

\[
 I=\frac{Q}{t},\qquad Q=It=40\cdot0{,}5=20\ \mathrm C.
\]

Unde se duc acești coulombi? Revin pe celălalt conductor. Piesa primește energie. Măsurăm energia \(E\) în jouli, scriși J. Diferența de energie disponibilă pentru fiecare coulomb între două puncte se numește **tensiune** \(U\). Un volt, V, înseamnă un joule pe coulomb. La \(1{,}2\) V, cei \(20\) C transferă \(1{,}2\cdot20=24\) J. Puterea \(P\) îți spune câtă energie se transferă într-o secundă. Un joule pe secundă se numește watt, W. Pentru tensiune și curent constante,

\[
 U=\frac E Q,\qquad P=\frac E t=\frac{UQ}{t}=UI,
 \qquad \boxed{P=\frac{24}{0{,}5}=48\ \mathrm W}.
\]

Acum poți întoarce întrebarea. Dacă ai nevoie de \(48\) W la numai \(1{,}2\) V, împarți \(48\) la \(1{,}2\) și obții inevitabil \(40\) A. Mai târziu vom vedea de ce merită să lucrezi la tensiune mică, deși ai de transportat atâta curent.

Alegem drept reper conductorul comun de întoarcere. Îi spunem **masă**, îl scriem GND și îi atribuim \(0\) V. Poți ridica laptopul de pe masă și poți scoate alimentatorul din priză. Reperul electric al plăcii rămâne acolo. Când spunem că un punct are \(3{,}3\) V, completarea subînțeleasă este „față de GND”. Dacă schimbi reperul, se schimbă și numărul citit.

## 2. Prin ce trec cei 40 de amperi?

### 2.1. Taie imaginar placa pe grosime

Sub piesele lipite vezi o peliculă colorată. Ea protejează cuprul și lasă libere suprafețele unde se lipesc terminalele pieselor. Un asemenea loc de contact se numește *pad*. Imaginează-ți acum că îndepărtezi pelicula. Între contacte vezi fâșii de cupru, numite **trasee**. Unele par să se termine brusc într-un cerc minuscul. Ca să vezi continuarea trebuie să privești placa din lateral.

```svg
<svg viewBox="0 0 640 274" role="img" aria-label="Secțiune prin placă. Un tub metalizat unește două trasee și trece fără contact prin deschideri în planuri.">
<rect x="30" y="58" width="580" height="154" class="fond"/>
<path d="M30 58H610M30 212H610" class="ajutor"/>
<path d="M60 52H316V63H60Z M324 201H555V212H324Z" class="plin"/>
<path d="M30 99H286V108H30Z M354 99H610V108H354Z M30 158H286V167H30Z M354 158H610V167H354Z" class="plin2"/>
<path d="M308 52H317V212H308Z M323 52H332V212H323Z" class="plin"/>
<path d="M320 45V28H398" class="ajutor"/>
<text x="60" y="36">Traseu de sus</text>
<text x="408" y="33">Trecere metalizată</text>
<text x="42" y="91" class="mic">Plan de masă</text>
<text x="42" y="150" class="mic">Plan de alimentare</text>
<text x="376" y="140">Izolator</text>
<path d="M293 111L255 236H196" class="ajutor"/>
<text x="40" y="241" class="mic">Spațiu izolator</text>
<text x="365" y="242">Traseu de jos</text>
</svg>
```

Cercul este capătul unei găuri cu pereții îmbrăcați în metal. Această trecere, numită *via*, conectează straturile unde cuprul ajunge până la peretele ei. În desen am lăsat loc liber în jurul găurii pe ambele straturi interioare. Altfel ai lega semnalul direct la alimentare sau la masă. Materialul dintre straturi izolează electric. Poate însă susține un câmp electric, lucru care va conta când schimbăm repede tensiunea.

O întindere lată de cupru se numește **plan**. Pe unul îl folosim drept masă. Pe altul distribuim o tensiune către mai multe piese. Întregii rețele care distribuie aceeași alimentare îi spunem **șină**. Ea poate cuprinde bucăți de plan, trasee, treceri și contacte în conectori. Un desen cu aceeași etichetă peste tot ascunde astfel un drum fizic destul de complicat. Vezi și [exemplele de trasee și planuri de retur de la Analog Devices](https://www.analog.com/media/en/technical-documentation/application-notes/EE380.pdf).

### 2.2. Cât costă o îngustare

Un fir real se opune curentului. Pentru o bucată de metal la temperatură fixă observi, în domeniul nostru de lucru, că dublarea curentului dublează căderea de tensiune între capete. Raportul aproape constant dintre cădere și curent se numește **rezistență** \(R\). Un ohm, \(\Omega\), înseamnă un volt pe amper. Această proporționalitate se află prin măsurare. Este legea lui Ohm pentru un conductor obișnuit. Un cip întreg poate avea un comportament mult mai complicat.

Presupunem că porțiunea comună dintre regulatorul care produce tensiunea și procesor are \(1\) miliohm. Prefixul *mili* împarte unitatea la o mie. Din definiția rezistenței scoți căderea \(U_R\), apoi folosești puterea de mai devreme.

\[
 R=\frac{U_R}{I},\qquad U_R=IR=40\cdot0{,}001
 =0{,}040\ \mathrm V=40\ \mathrm{mV}.
\]
\[
 P_R=U_RI=I^2R=40^2\cdot0{,}001
 =\boxed{1{,}6\ \mathrm W}.
\]

Dacă regulatorul menține \(1{,}2\) V la capătul lui și returul este ideal, procesorul vede numai \(1{,}2-0{,}040=1{,}16\) V. A dispărut aproximativ \(3{,}33\%\) din tensiunea dorită. Poți măsura tensiunea chiar lângă procesor cu două trasee separate care duc informația înapoi la regulator. Ca acolo să rămână \(1{,}2\) V, în acest exemplu regulatorul trebuie să dea \(1{,}24\) V la plecare. Tot pierzi căldura din drum.

De ce ajută să lățești cuprul? Desenează două drumuri identice între aceleași capete. Au aceeași cădere \(U_R\). Prin fiecare trece \(U_R/R\), deci împreună conduc \(2U_R/R\). Rezistența echivalentă este căderea împărțită la curentul total, adică \(R/2\). Cu două drumuri de câte \(1\) mΩ obții \(0{,}5\) mΩ și pierzi numai \(0{,}8\) W la același curent total. Dacă le pui unul în continuarea celuilalt, curentul este același, căderile se adună și pierzi \(3{,}2\) W.

Tocmai ai folosit două reguli pe care le vom lua cu noi. La o ramificație, cât curent intră trebuie să și iasă dacă acolo nu se adună sarcină. Iar dacă aduni diferențele de potențial cu semn de-a lungul unui drum închis, ajungi la valoarea de la care ai plecat. Pentru circuitele compacte descrise prin piese separate vom ține cont și de tensiunile induse în acele piese. Când drumul însuși începe să întârzie semnalul, îl vom împărți în bucăți mici.

## 3. De la desenul electric la piesele de pe masă

### 3.1. Cum găsești firul butonului

Pe schema electrică, distanța dintre simboluri nu spune nimic despre lungimea traseului. Citește mai întâi literele, apoi caută punctele pline. Fiecare punct plin marchează o legătură. În convenția desenului nostru două linii care se încrucișează fără punct trec separat. Toate punctele unite prin conductoare ideale formează o **rețea**. Același nume de rețea, în același domeniu al schemei, continuă legătura chiar pe altă foaie.

```text
                  +3V3_ALW
                      │
                  ┌───┴───┐
                  │  R1   │  10 kΩ
                  └───┬───┘
                      │                  ┌───────────────┐
 TP1 ○────────────────●──── PWRBTN# ─────┤ intrare EC    │
                      │                  └───────────────┘
                      ●
                       ╲    SW1
                        ╲
                      ●
                      │
                     GND
```

ALW vine de la *always*. Șina de veghe rămâne alimentată cât timp există o sursă disponibilă și starea laptopului permite asta. R1 este o piesă făcută să aibă o rezistență cunoscută, un **rezistor**. Litera k înseamnă o mie. SW1 este întrerupătorul din buton, desenat deschis. TP1 este un punct de test, adică un loc accesibil legat la firul pe care vrei să-l urmărești. Numerele de după litere identifică piesele pe placă. Nu îți spun valoarea lor.

În dreapta găsești un cip, adică un circuit cu multe componente realizate împreună într-o bucățică de semiconductor și legate la terminalele unei capsule. Pe acesta îl numim **controler încorporat**, în engleză *embedded controller*, prescurtat EC. Are propriul program și poate lucra în timp ce procesorul principal este oprit. Un terminal de intrare îi permite să citească tensiunea de pe fir. PWRBTN vine de la *power button*. Semnul # spune că cererea este activă când tensiunea este joasă. Pe alte scheme vei întâlni un nume care se termină în _N sau o bară deasupra numelui. Verifică legenda înainte să interpretezi semnul.

Fără deget pe buton, intrarea cere un curent atât de mic încât îl luăm drept zero. Căderea pe R1 este atunci \(0\cdot10\,000=0\) V. La intrare ai \(3{,}3\) V. Rezistorul trage punctul în sus, de unde numele englezesc **pull-up**. Apasă. Contactul ideal leagă punctul la masă. Acum între capetele lui R1 ai toată tensiunea șinei.

\[
 I_{\text{buton}}=\frac{3{,}3}{10\,000}
 =0{,}00033\ \mathrm A=\boxed{0{,}33\ \mathrm{mA}}.
\]

Acesta este curentul continuu prin contact după stabilizare. La închidere se mai descarcă pentru scurt timp sarcina aflată deja pe fir. Cei \(40\) A calculați mai devreme au un drum separat. Dacă ai scoate rezistorul și ai uni direct șina cu butonul, apăsarea ar lega alimentarea la masă printr-o rezistență foarte mică. Ai făcut un **scurtcircuit**. Dacă în schimb ai lăsa ramura de sus complet întreruptă, intrarea ar rămâne fără nivel garantat când ridici degetul.

### 3.2. Harta unei plăci posibile

Pune degetul pe EC și caută ce piese poate comanda. În jurul procesorului vei găsi circuite care măsoară tensiuni și decid când să deschidă sau să închidă întrerupătoare electronice. Acestea sunt controlerele de tensiune. Lângă ele stau piesele prin care trece efectiv curentul mare. Le vom desface în desen imediat.

```text
 Tastatură ── EC ──┬── Controlere de tensiune ── Alimentări
                   │
 Cip de pornire ── Ansamblu de interfețe ─── Procesor ── Memorie
                   │                         │    │
                   ├── Sunet                 │    └── Grafică ── Ecran
                   ├── Rețea                 │
                   └── Mufe externe          └── Unitate de stocare
```

Procesorul execută instrucțiuni. Memoria de lucru păstrează temporar datele și instrucțiunile folosite. Ansamblul care coordonează o parte dintre legăturile cu exteriorul se numește *chipset*. În laptopul nostru îl desenăm separat ca să poți urmări traseele. Într-un alt proiect, multe dintre aceste funcții pot sta în aceeași capsulă cu procesorul. Un controler este circuitul care știe regulile unei anumite legături și le aplică în locul programului.

Cipul de pornire este o memorie care își păstrează conținutul fără curent, de tip *flash*. Aici punem programul care pregătește calculatorul, numit *firmware*. Când cineva îți arată „cipul BIOS”, de obicei îți arată această memorie. BIOS este denumirea istorică a sistemului de bază de intrare și ieșire. În proiectul nostru programul oferă interfața modernă [UEFI](https://uefi.org/specs/UEFI/2.9_A/01_Introduction.html), adică un set de reguli prin care programele de pornire pot cere servicii platformei. Cipul în sine știe să livreze octeți de la o adresă.

Mai ai de recunoscut câteva drumuri. Pentru sunet, un circuit numit *codec* transformă numerele în tensiuni care urmăresc forma sunetului și face conversia inversă pentru microfon. Un amplificator poate furniza curentul cerut de difuzoare. Interfața de rețea transformă pachetele de date în semnale potrivite cablului sau lucrează cu un circuit radio și antene. Conectorii fixează mecanic cablurile și continuă electric rețelele prin contacte separate. Dacă o mufă are alimentare, încă nu ai dovedit că perechile ei de date sunt întregi.

Lipsește ceva din hartă. Cum știe un circuit când să citească ce a trimis vecinul? Avem nevoie de un ritm. Îl vom construi la pornire. Mai întâi trebuie să aflăm cât durează până când firul butonului revine sus.

## 4. Ce se întâmplă între zero și unu

### 4.1. Firul ține minte pentru puțin timp

Apropie două suprafețe metalice și lasă între ele un izolator. Dacă muți electroni de pe una pe cealaltă, una capătă sarcină negativă și pe cealaltă rămâne un deficit egal de electroni. Între ele apare un câmp electric. Ansamblul se numește **condensator**. Pentru o geometrie fixă și un izolator obișnuit, de două ori mai multă sarcină înseamnă de două ori mai multă tensiune. Raportul \(C=Q/U\) se numește capacitate și se măsoară în farazi, F. Litera \(C\) din formulă este numele mărimii. Simbolul \(\mathrm C\) după un număr este unitatea de sarcină.

Pe placa ta, traseul butonului este deja una dintre suprafețe. Planul de masă este cealaltă. Adaugă intrarea cipului și presupune că împreună au \(50\) picofarazi. Prefixul *pico* înseamnă \(10^{-12}\). Ca să aduci firul de la masă la tensiunea de veghe, trebuie să muți

\[
 Q=CU=50\cdot10^{-12}\cdot3{,}3
 =165\cdot10^{-12}\ \mathrm C=165\ \mathrm{pC}.
\]

La ridicarea degetului, prin rezistor vin la început \(0{,}33\) mA. Dacă ar continua așa, ai termina în \(Q/I=165\cdot10^{-12}/0{,}00033=500\cdot10^{-9}\) s. O miliardime de secundă se numește nanosecundă, ns. Dar chiar sarcina sosită între timp ridică tensiunea firului. Rămâne mai puțină tensiune pe rezistor, deci scade curentul. Ce am calculat de fapt?

### 4.2. Cum obții curba din pași mici

Scrie \(U_s\) pentru tensiunea sursei și \(u\) pentru tensiunea de acum a firului. Pe rezistor rămân \(U_s-u\) volți. Într-un interval foarte mic \(\Delta t\), unde \(\Delta\) înseamnă schimbare, presupune curentul aproape constant. Înmulțește curentul cu timpul și împarte sarcina primită la capacitate.

\[
 I=\frac{U_s-u}{R},\qquad
 \Delta u\simeq\frac{I\Delta t}{C}
 =(U_s-u)\frac{\Delta t}{RC}.
\]

Observă factorul din dreapta. La fiecare pas recuperezi aceeași fracție din cât îți mai lipsește. Produsul \(\tau=RC=10\,000\cdot50\cdot10^{-12}=500\) ns are dimensiunea unui timp. Este exact timpul calculat cu curentul inițial. Se numește **constantă de timp**.

Împarte acum timpul total \(t\) în \(m\) pași. La fiecare pas, diferența rămasă se înmulțește cu \(1-t/(m\tau)\). Pornești de la diferența \(U_s\). După toți pașii rămâne \(U_s[1-t/(m\tau)]^m\). Dacă faci pașii din ce în ce mai fini, expresia din paranteză ridicată la putere se apropie de un număr bine determinat. Această limită definește funcția exponențială \(\exp(-t/\tau)\), scrisă și \(e^{-t/\tau}\). Lăsăm demonstrația existenței limitei pentru [pagina despre calcul](calcul.html). Scazi diferența rămasă din valoarea finală și obții

\[
 \boxed{u(t)=U_s(1-e^{-t/\tau})}.
\]

```svg
<svg viewBox="0 0 640 278" role="img" aria-label="Încărcarea firului prin rezistor. La 500 de nanosecunde tensiunea este încă sub pragul superior.">
<path d="M70 29V220H593" class="linie"/>
<path d="M70 55H570M70 104.5H570M70 170.5H570M195 220V55" class="ajutor punctat"/>
<polyline points="70,220.0 75,213.5 80,207.3 85,201.3 90,195.6 95,190.1 100,184.8 105,179.7 110,174.8 115,170.1 120,165.6 125,161.3 130,157.1 135,153.1 140,149.2 145,145.6 150,142.0 155,138.6 160,135.3 165,132.2 170,129.1 175,126.2 180,123.4 185,120.8 190,118.2 195,115.7 200,113.3 205,111.0 210,108.8 215,106.7 220,104.7 225,102.7 230,100.9 235,99.1 240,97.3 245,95.7 250,94.1 255,92.6 260,91.1 265,89.7 270,88.3 275,87.0 280,85.8 285,84.5 290,83.4 295,82.3 300,81.2 305,80.2 310,79.2 315,78.2 320,77.3 325,76.5 330,75.6 335,74.8 340,74.0 345,73.3 350,72.6 355,71.9 360,71.2 365,70.6 370,70.0 375,69.4 380,68.8 385,68.3 390,67.8 395,67.3 400,66.8 405,66.3 410,65.9 415,65.4 420,65.0 425,64.6 430,64.3 435,63.9 440,63.6 445,63.2 450,62.9 455,62.6 460,62.3 465,62.0 470,61.7 475,61.5 480,61.2 485,61.0 490,60.7 495,60.5 500,60.3 505,60.1 510,59.9 515,59.7 520,59.5 525,59.3 530,59.2 535,59.0 540,58.8 545,58.7 550,58.5 555,58.4 560,58.3 565,58.1 570,58.0" class="linie2"/>
<text x="16" y="24">V</text>
<text x="19" y="60">3,3</text>
<text x="12" y="110">2,31</text>
<text x="12" y="176">0,99</text>
<text x="70" y="242" class="centru">0</text>
<text x="195" y="242" class="centru">500</text>
<text x="570" y="242" class="centru">2000</text>
<text x="320" y="265" class="centru">Timp după eliberare (ns)</text>
</svg>
```

Pune \(t=\tau\). Calculatorul îți dă \(3{,}3(1-e^{-1})\approx2{,}086\) V. Firul încă urcă. Programul are însă nevoie de un răspuns simplu. Alegem o intrare care garantează citirea lui zero până la \(30\%\) din alimentare și a lui unu de la \(70\%\) în sus. Asta înseamnă \(0{,}99\) V și \(2{,}31\) V. Între ele nu ne bazăm pe un rezultat anume. Un **bit** este tocmai alegerea între cele două valori, zero și unu.

Când ajungi la fracția \(a\) din tensiunea finală? Împarte formula la \(U_s\). Rămâne \(e^{-t/\tau}=1-a\). Tasta \(\ln\) de pe calculator îți spune la ce putere trebuie ridicat \(e\) pentru a da numărul introdus. Astfel \(-t/\tau=\ln(1-a)\). Pentru pragurile alese obții

\[
 t_{30}=-500\ln(0{,}7)\approx178{,}34\ \mathrm{ns},
 \qquad t_{70}=-500\ln(0{,}3)\approx601{,}99\ \mathrm{ns}.
\]
\[
 \boxed{t_{70}-t_{30}=RC\ln(7/3)\approx423{,}65\ \mathrm{ns}}.
\]

### 4.3. Ce se întâmplă dacă mai legi un cip

Înlocuiește degetul cu un tranzistor, o piesă la care o tensiune de comandă poate deschide sau închide o cale pentru curent. Leagă la același fir mai multe asemenea întrerupătoare spre masă. Oricare poate coborî firul. Pentru ca el să urce trebuie ca toate să îi dea drumul. Aceasta este o ieșire *open-drain*, cu terminalul numit drenă lăsat liber spre rezistorul exterior. Avantajul se vede când două cipuri vor lucruri diferite. Unul închide spre masă, celălalt se retrage, iar rezistorul limitează curentul.

Acest mecanism se folosește pe **I²C**, o legătură comună mai multor cipuri, adică o magistrală. Un fir, SDA, duce datele. Celălalt, SCL, marchează momentele de citire. Într-un transfer obișnuit datele se stabilesc cât SCL este jos și rămân stabile cât e sus. Schimbările speciale ale lui SDA cu SCL sus marchează începutul și sfârșitul. Emițătorul trimite adresa destinatarului, apoi lasă loc pentru confirmare. După fiecare grup de opt biți, numit **octet**, receptorul poate trage SDA jos în al nouălea interval de ceas. Vezi [nota Texas Instruments despre rezistorul și timpul de creștere pe I²C](https://www.ti.com/lit/an/slva689/slva689.pdf).

Să folosim aceleași valori electrice pe firul unui senzor de temperatură citit de EC. Modul standard admite până la \(1\,000\) ns între praguri, iar modul rapid admite \(300\) ns. Cu \(423{,}65\) ns te încadrezi numai în primul dintre ele. Dacă legăturile noi dublează capacitatea, timpul devine \(847{,}3\) ns. Revino la \(50\) pF și schimbă rezistorul cu \(4{,}7\) kΩ. Obții \(4\,700\cdot50\cdot10^{-12}\ln(7/3)\approx199{,}11\) ns. Prețul este curentul de aproape \(3{,}3/4\,700=0{,}702\) mA când firul stă jos. Verifici dacă fiecare participant îl poate conduce păstrând tensiunea suficient de joasă.

Un buton mecanic mai are un necaz. Contactele pot sări la atingere, producând mai multe închideri succesive. EC așteaptă ca starea să rămână stabilă o perioadă aleasă. Vei vedea în cronologia pornirii că această așteptare poate fi mult mai lungă decât încărcarea electrică a firului.

## 5. Cum faci din 12 V o alimentare de 1,2 V

### 5.1. De ce să întrerupi curentul de la sursă

Între baterie, alimentator și placa noastră punem un circuit care alege sursa disponibilă și pregătește o șină de \(12\) V. Aceasta este intrarea aleasă pentru calcul. Tensiunea de pe celulele bateriei variază pe măsură ce le descarci. Vezi cum ajungi de acolo la o alimentare utilă în [pagina despre energie](energie.html).

Ai putea așeza în drumul celor \(40\) A o piesă care să preia diferența de \(12-1{,}2=10{,}8\) V. Ar încălzi placa cu \(10{,}8\cdot40=432\) W ca să livreze procesorului \(48\) W. În plus, dacă piesa ar fi un simplu rezistor, la înjumătățirea curentului s-ar înjumătăți căderea pe el. Procesorul ar primi \(12-5{,}4=6{,}6\) V. Ai nevoie să schimbi felul în care iei energia din sursă.

Gândește-te la un întrerupător ideal. Când conduce, tensiunea între contactele lui este zero. Când stă deschis, curentul este zero. În ambele situații produsul lor este zero. Îți vine o idee bună pentru economie și foarte proastă pentru procesor dacă te oprești aici. Ai putea conecta cei \(12\) V pentru o mică parte din timp. Cum faci însă ca la cip să nu ajungă niciodată vârful de \(12\) V?

Într-un **convertor coborâtor**, numit și *buck*, așezi între punctul care sare de la o tensiune la alta și ieșire o înfășurare conductoare, **bobina**. Completezi ieșirea cu un condensator. Desenăm o singură ramură dintre cele patru identice pe care le vom uni la ieșire. Fiecare ramură se numește fază.

```text
       12 V
         │
   comutator sus
         │          bobină
         ● X ────────LLLL────────●────────► spre procesor
         │                       │
   comutator jos               ──┴──
         │                     ──┬── condensator
         │                       │
 GND ────●───────────────────────●───────── retur
```

Când conduce comutatorul de sus, curentul trece din sursă prin bobină spre ieșire. Când conduce cel de jos, urmărește bucla începând de la GND. Urcă prin comutatorul de jos la X, traversează bobina în același sens ca înainte, trece prin consumator și revine la GND. Dacă le-ai închide pe amândouă simultan, ai uni direct șina de intrare cu masa. Controlerul real lasă o pauză scurtă între comenzi. În acea pauză curentul își poate continua drumul printr-o cale internă a tranzistorului de jos, o diodă care conduce preferențial într-un sens. În calcule luăm pauza drept zero.

### 5.2. Ce ține curentul în mișcare

Curentul produce în jurul conductorului un câmp magnetic. Spirele bobinei fac ca efectele lor să se adune. Când schimbi curentul, schimbi și câmpul, iar în spire se induce o tensiune care se opune schimbării. Poți vedea originea fenomenului în [electricitate și magnetism](electricitate.html). Aici pornim de la legea măsurată pentru o bobină în care câmpul crește proporțional cu curentul.

Numește \(L\) inductanța, măsura opoziției la schimbarea curentului. Măsoară tensiunea \(u_L\) de la stânga la dreapta, în sensul curentului. Dacă tensiunea rămâne constantă, ai

\[
 u_L=L\frac{\Delta I}{\Delta t},\qquad
 \boxed{\Delta I=\frac{u_L}{L}\Delta t}.
\]

Un henry, H, înseamnă că un volt schimbă curentul cu un amper într-o secundă. Prefixul *micro*, \(\mu\), împarte la un milion. Alegem \(L=0{,}47\ \mu\mathrm H\). Dacă la dreapta bobinei condensatorul păstrează aproape \(1{,}2\) V, ai două pante posibile.

| Ce conduce | Tensiunea pe bobină | Schimbarea într-o microsecundă dacă menții starea |
|---|---|---|
| Sus | \(12-1{,}2=10{,}8\) V | \(10{,}8/0{,}47\approx22{,}98\) A |
| Jos | \(0-1{,}2=-1{,}2\) V | \(-1{,}2/0{,}47\approx-2{,}55\) A |

În al doilea rând curentul încă merge spre dreapta. Semnul minus îți spune că scade. Puterea primită de bobină devine negativă, deci bobina cedează energie circuitului. De unde o are? La creșterea de la zero până la \(I\), sub tensiune constantă, curentul mediu este \(I/2\). Înmulțește puterea medie cu durata și înlocuiește \(u_L\Delta t\) prin \(LI\).

\[
 E_L=u_L\frac I2\Delta t=\frac{LI^2}{2}
 =\frac{0{,}47\cdot10^{-6}\cdot10^2}{2}
 =23{,}5\ \mu\mathrm J.
\]

Am ales \(10\) A fiindcă \(40/4=10\) A este media dorită pe fază. Energia calculată este cea din câmp chiar în clipa în care curentul trece prin medie. La vârf vei avea mai multă. Dacă materialul din interiorul bobinei ajunge să nu mai răspundă proporțional, inductanța poate scădea. Aceeași comandă produce atunci o creștere mai mare de curent. De aceea contează vârful la alegerea piesei.

### 5.3. Cât timp lași comutatorul de sus închis

O repetare completă durează o perioadă \(T\). Numărul de repetări pe secundă este frecvența \(f\), în hertzi, Hz. Cum \(f\) perioade ocupă o secundă, \(T=1/f\). Alegem \(500\) kHz, deci \(T=1/500\,000\) s, adică \(2\ \mu\mathrm s\). Fracția \(D\) din perioadă în care conduce comutatorul de sus se numește **factor de umplere**. Jos rămâne fracția \(1-D\).

Dacă la sfârșitul perioadei ai avea mai mult curent decât la început, după multe perioade identice ai depăși orice limită. Pentru ca forma să se repete, creșterea trebuie să egaleze scăderea în valoare absolută. Scrie \(U_i\) pentru intrare și \(U_o\) pentru ieșire. Egalăm cele două schimbări și simplificăm cu \(T/L\).

\[
 (U_i-U_o)\frac{DT}{L}=U_o\frac{(1-D)T}{L},
 \qquad U_iD-U_oD=U_o-U_oD.
\]
\[
 \boxed{U_o=DU_i},\qquad D=\frac{1{,}2}{12}=0{,}1=10\%.
\]

Rezultatul presupune că prin bobină curentul continuă să circule pe toată perioada, iar pierderile sunt neglijabile. La consum mic, controlerul poate opri unele faze sau sări impulsuri. Vezi [deducțiile pentru etajul de putere de la Analog Devices](https://www.analog.com/en/resources/app-notes/buck-power-stage-design-equations.html).

Pune acum numerele la loc. Sus ai \(0{,}1\cdot2=0{,}2\) µs, jos \(2-0{,}2=1{,}8\) µs. Diferența dintre maxim și minim, numită **ondulație vârf la vârf**, se poate calcula pe oricare dintre porțiuni.

\[
 \boxed{\Delta I=\frac{10{,}8\cdot0{,}2}{0{,}47}
 =\frac{1{,}2\cdot1{,}8}{0{,}47}\approx4{,}596\ \mathrm A}.
\]

Pe fiecare segment drept media este la jumătatea distanței dintre extreme, chiar dacă segmentele durează diferit. Scade și adună jumătate din ondulație la \(10\) A. Obții \(7{,}702\) A și \(12{,}298\) A. Minimul pozitiv confirmă presupunerea despre conducția continuă.

Pornește de la 12 V și 500 kHz, ridică factorul de umplere de la 10% la 12% ca să obții 1,44 V, apoi revino la 10% și dublează frecvența ca să vezi ce se înjumătățește la curentul bobinei de 0,47 µH cu media de 10 A.

[[DEMO:buck]]

## 6. Cine livrează curentul în prima clipă

### 6.1. Patru bobine care își împart munca

Imaginează-ți că toate cele patru comutatoare de sus primesc comanda în aceeași clipă. Ai împărțit curentul între piese, dar toate ating maximul simultan. Suma se mișcă între limite depărtate cu \(4\cdot4{,}596\approx18{,}38\) A. Condensatorul de la ieșire trebuie să absoarbă tot surplusul și să acopere tot deficitul. Hai să mutăm doar momentele la care încep impulsurile.

Decalăm începuturile uniform, cu \(T/4=0{,}5\) µs. Cum impulsul de sus durează \(0{,}2\) µs, încape complet între două începuturi. În timp ce o bobină urcă, celelalte trei coboară. Adunăm schimbările cu semn. În restul de \(0{,}5-0{,}2=0{,}3\) µs coboară toate.

\[
 \Delta I_{\rm total}
 =\frac{(10{,}8-3\cdot1{,}2)\cdot0{,}2}{0{,}47}
 =\frac{4\cdot1{,}2\cdot0{,}3}{0{,}47}
 \approx\boxed{3{,}064\ \mathrm A}.
\]

```svg
<svg viewBox="0 0 640 342" role="img" aria-label="Curentul unei faze și suma curenților celor patru faze decalate, la aceeași scară în amperi.">
<text x="70" y="27">O fază (A)</text>
<path d="M70 42V156H582M70 203V292H582" class="ajutor"/>
<path d="M70 99H570M70 248H570" class="ajutor punctat"/>
<polyline points="70,145.0 120,53.0 570,145.0" class="linie"/>
<text x="32" y="104">10</text>
<text x="70" y="185">Suma celor patru faze (A)</text>
<polyline points="70,278.6 120,217.4 195,278.6 245,217.4 320,278.6 370,217.4 445,278.6 495,217.4 570,278.6" class="linie2"/>
<text x="32" y="253">40</text>
<text x="70" y="314" class="centru">0</text>
<text x="195" y="314" class="centru">0,5</text>
<text x="320" y="314" class="centru">1</text>
<text x="445" y="314" class="centru">1,5</text>
<text x="570" y="314" class="centru">2</text>
<text x="320" y="336" class="centru mic">Timp (µs)</text>
</svg>
```

Suma repetă desenul de patru ori într-o perioadă. Frecvența ei este \(4\cdot500\) kHz, adică \(2\) milioane de cicluri pe secundă sau \(2\) MHz. Ai redus și intervalul în care condensatorul trebuie să se descurce singur. Pentru alte valori ale lui \(D\) impulsurile se pot suprapune. Atunci refaci socoteala numărând câte bobine urcă în fiecare interval. Găsești și cazul general în [analiza Texas Instruments despre convertoarele cu mai multe faze](https://www.ti.com/lit/an/slyt449/slyt449.pdf).

### 6.2. Citește sarcina electrică din aria unui triunghi

Trage cu creionul o linie orizontală la \(40\) A pe desenul de jos. Presupune că procesorul cere exact atât. Deasupra liniei ai curent care intră în condensator. Dedesubt ai curent pe care trebuie să îl dea înapoi. Pentru un dreptunghi, lățimea în secunde înmulțită cu înălțimea în amperi dă sarcina în coulombi. Poți tăia o formă oblică în fâșii tot mai subțiri și aduna aceleași produse. De aceea aria dintre curbă și linie îți spune câtă sarcină a trecut.

Partea de deasupra mediei are forma unui triunghi. Fiecare latură oblică trece prin medie la jumătatea duratei ei. Baza triunghiului este deci jumătate din noua perioadă \(T_s=0{,}5\) µs. Înălțimea este jumătate din ondulația totală. Mai împarți o dată la doi pentru aria triunghiului.

\[
 \Delta Q=\frac12\frac{T_s}{2}\frac{\Delta I_{\rm total}}{2}
 =\frac{0{,}5\cdot3{,}064}{8}\approx0{,}1915\ \mu\mathrm C.
\]

Alegem o capacitate totală efectivă \(C_o=200\) µF. Condensatoarele legate între aceleași două puncte primesc aceeași variație de tensiune. Sarcinile lor se adună, deci \(\Delta Q=(C_1+C_2+\ldots)\Delta U\). Așa poți înlocui în calcul toate piesele cu una singură. În modelul ideal,

\[
 \boxed{\Delta U=\frac{\Delta Q}{C_o}
 \approx\frac{0{,}1915}{200}\ \mathrm V
 \approx0{,}957\ \mathrm{mV}}.
\]

Piesele au și o rezistență pe care o reprezinți în serie cu partea ideală, prescurtată ESR. Presupune \(2\) mΩ pentru grup. Curentul variabil produce pe ea o variație de \(3{,}064\cdot0{,}002\approx0{,}00613\) V, adică \(6{,}13\) mV. E deja mai mare decât rezultatul ideal. Maximele contribuțiilor nu coincid neapărat. Când curentul prin condensator trece prin zero, sarcina atinge o extremă, iar căderea rezistivă tocmai trece prin zero. Pentru forma exactă aduni tensiunile clipă cu clipă.

### 6.3. Ce se întâmplă când procesorul începe să calculeze

Lasă consumul să sară de la \(30\) la \(40\) A. Bobinele nu își pot schimba instantaneu curentul. Presupune pentru un calcul prudent că timp de \(0{,}5\) µs lipsesc toți cei \(10\) A. Dreptunghiul deficitului are aria \(10\cdot0{,}5=5\) µC. Tensiunea condensatorului scade cu \(5/200=0{,}025\) V, adică \(25\) mV. Chiar la început, pe rezistența grupului mai apar \(10\cdot0{,}002=0{,}020\) V, adică \(20\) mV.

Există o problemă și mai rapidă. Orice buclă de cupru are inductanță. Să presupunem că drumul de la grup la cip și înapoi are doar \(0{,}2\) nanohenry. Dacă îi ceri o creștere de \(10\) A în \(20\) ns, numai pentru a schimba curentul îți trebuie

\[
 u_L=\frac{0{,}2\cdot10^{-9}\cdot10}{20\cdot10^{-9}}
 =0{,}1\ \mathrm V=100\ \mathrm{mV}.
\]

Acesta este un test al drumului presupus. În circuitul complet, tensiunea disponibilă limitează ea însăși panta. Ar fi greșit să aduni toate cele trei rezultate ca și cum ai fi măsurat simultan aceeași situație.

Aici intră în joc **decuplarea**. Așezi o rezervă de sarcină chiar lângă terminalele de alimentare și masă ale consumatorului. Bucla scurtă permite o schimbare rapidă de curent. Pentru o porțiune din cip care cere încă \(1\) A timp de \(2\) ns și admite o scădere ideală de \(20\) mV, ai nevoie de cel puțin

\[
 C_{\rm local}=\frac{\Delta I\Delta t}{\Delta U}
 =\frac{1\cdot2\cdot10^{-9}}{0{,}020}
 =0{,}1\ \mu\mathrm F.
\]

Acesta este calculul sarcinii necesare. Mai verifici dacă legăturile permit livrarea ei la timp. În ordine, pot contribui capacitățile din cip, din capsulă și de pe placă. Ulterior regulatorul trebuie să alimenteze consumatorul și să refacă rezerva. Dacă montezi o capacitate mare departe, poți îmbunătăți partea lentă fără să rezolvi prima scădere.

### 6.4. Cum află regulatorul că a rămas în urmă

Controlerul compară tensiunea măsurată lângă procesor cu tensiunea cerută. Diferența dintre valoarea cerută și cea măsurată se numește eroare. Când ieșirea scade, controlerul poate prelungi impulsurile de sus. Crește curentul bobinelor, se reîncarcă grupul de condensatoare și eroarea se micșorează. Ai închis o buclă de **reacție negativă**. Un al doilea control poate compara curenții fazelor pentru a nu lăsa o singură ramură să se încălzească excesiv.

De ce să nu corectezi cât poți de tare? Când tensiunea tocmai a revenit la valoarea cerută, bobinele pot duce încă prea mult curent. Surplusul continuă să încarce condensatoarele. Urmează o corecție inversă și poți obține oscilații. Proiectantul ajustează cât răspunde controlerul la eroarea de acum și cât la erorile acumulate. Pentru a demonstra stabilitatea ar trebui să modelăm și întârzierile controlerului. Aici am urmărit sensul corecției și am calculat starea la care vrem să ajungă.

Cu miliohmul de la început, la sarcină maximă ai vrea \(1{,}24\) V înainte de traseu. Doar pentru această compensare, factorul ideal devine \(1{,}24/12\approx10{,}33\%\). În calculele ondulației am păstrat cazul fără cădere pe traseu. Într-un proiect poți chiar alege o mică scădere controlată a tensiunii cu sarcina, ca să lași loc pentru creșterea care urmează când procesorul încetează brusc să consume.

### 6.5. De ce merită efortul la tensiune mică

Revino la condensatorul minuscul al unei intrări. Ca să îl încarci de la zero până la \(U\), sursa la tensiune fixă livrează \(Q=CU\), deci energia \(UQ=CU^2\). Tensiunea pe condensator urcă proporțional cu sarcina. Media ei în raport cu sarcina primită este \(U/2\), deci stochează \(CU^2/2\). Într-o încărcare obișnuită prin rezistență, restul se transformă în căldură. La descărcarea spre masă pierzi și energia stocată.

Dacă se produc \(N\) asemenea cicluri complete pe secundă pe o capacitate dată, puterea este \(NCU^2\). La același ritm, înjumătățirea tensiunii reduce această componentă la un sfert. Într-un procesor se comută o mulțime de noduri. Există și curenți care trec în repaus, iar dacă reduci prea mult tensiunea tranzistoarele nu mai schimbă starea la timp. Ai acum motivul pentru care merită să aduci zeci de amperi la o tensiune atât de mică.

Verifică bilanțul. Ideal, cei \(48\) W ar cere \(48/12=4\) A în medie la intrare. Același rezultat îți iese din impulsuri, fiindcă fiecare fază ia din intrare în medie \(10\cdot0{,}1=1\) A pe durata unei perioade întregi. În realitate tranzistoarele au rezistență când conduc, în timpul comutării pot avea simultan tensiune și curent, iar bobinele și cuprul se încălzesc.

Alegem pentru întregul drum de la șina de \(12\) V până la cip un randament \(\eta=P_{\rm util}/P_{\rm intrare}=90\%\). Intrarea livrează \(48/0{,}9\approx53{,}33\) W, adică \(53{,}33/12\approx4{,}44\) A. Diferența de \(5{,}33\) W include deja cei \(1{,}6\) W din traseu. Pentru restul laptopului trebuie să faci bilanțuri separate.

## 7. Cine ridică resetul și ce citește procesorul

### 7.1. O pornire văzută cu încetinitorul

Până acum am desenat sursa procesorului ca și cum ar fi mers dintotdeauna. Întoarce-te la apăsare. Pe placa noastră, EC are deja alimentare, un ritm propriu și un program în memoria lui internă. Poate păstra într-o variabilă faptul că ai cerut pornirea. De îndată ce a acceptat apăsarea, eliberarea butonului nu mai anulează cererea.

Pe controlerul fiecărei alimentări alegem o intrare EN, de la *enable*. Sus înseamnă „începe să ridici tensiunea”. Controlerul crește treptat valoarea cerută ca să încarce condensatoarele fără un curent inițial excesiv. La ieșirea PG, de la *power good*, anunță când tensiunea se află în intervalul acceptat suficient de mult timp. EN este cererea, PG este confirmarea. Dacă ai vedea doar EN, încă nu ai ști dacă bobina este legată la ieșire.

Un alt circuit păstrează procesorul într-o stare inițială cunoscută, numită **reset**. Pe desenul nostru RESET# jos ține procesorul pe loc. Pentru comenzile lente alegem nivelurile ideale de \(0\) și \(3{,}3\) V. Acolo unde cipul acceptă altă tensiune, un circuit de adaptare traduce aceste niveluri. La intrarea în procesor nu presupui niciodată că este permisă orice tensiune disponibilă pe placă.

Iată cronologia aleasă pentru laptopul imaginar. Pornim cronometrul la închiderea stabilă a contactului. O milisecundă, ms, este a mia parte dintr-o secundă. Toți timpii sunt ipoteze de lucru. La fiecare rând am trecut momentul la care condiția din dreapta a devenit adevărată.

| Pas | Moment | Ce s-a întâmplat |
|---|---|---|
| 1 | Înainte de apăsare | Șina de veghe de 3,3 V ține EC activ. |
| 2 | 10 ms | EC a citit PWRBTN# jos timp de 10 ms și a memorat cererea. |
| 3 | 14 ms | După încă 4 ms, șinele principale de 5 V și 3,3 V au confirmat. |
| 4 | 17 ms | După 3 ms, alimentarea memoriei este la 1,2 V. |
| 5 | 19 ms | După 2 ms, regulatorul procesorului confirmă 1,2 V. |
| 6 | 20 ms | După 1 ms, circuitul de ceas confirmă un ritm stabil. |
| 7 | 21 ms | După 1 ms de verificare, semnalul comun POWER GOOD urcă. |
| 8 | 22 ms | După încă 1 ms, RESET# urcă și permite pornirea. |
| 9 | 22 ms + durata citirii | În modelul nostru, controlerul citește primul octet din memoria de pornire. |

Observă că există două șine de \(3{,}3\) V. Dacă le-ai uni, cea de veghe ar încerca să alimenteze și piesele pe care tocmai ai vrut să le oprești. La fel, am ales aceeași tensiune pentru memorie și procesor, dar controlere independente. O schimbare cerută ulterior de procesor nu trebuie să modifice alimentarea memoriei.

Încearcă să elimini confirmarea memoriei. EC poate activa alimentarea ei, însă nu ajunge la condiția pentru pasul următor. După o limită de așteptare poate opri ordonat șinele deja pornite și păstra un cod de eroare. Un proiect real poate porni ramuri în paralel, poate împărți decizia între EC și chipset și poate verifica memoria de pornire înainte să elibereze procesorul. Uite cum se definesc [stările și semnalele de alimentare într-un proiect de EC din ChromiumOS](https://chromium.googlesource.com/chromiumos/platform/ec/+/HEAD/docs/configuration/ap_power_sequencing.md).

Avansează de la buton până la prima citire, apoi întrerupe șina memoriei și caută prima confirmare care lipsește.

[[DEMO:butonul]]

### 7.2. Ce promite ceasul

Imaginează-ți două circuite care păstrează fiecare câte un bit. Primul îl schimbă, semnalul traversează traseul, iar al doilea trebuie să îl prindă după ce s-a stabilizat. Alegem o trecere de jos în sus a unei tensiuni periodice drept moment de captură. O astfel de trecere se numește front crescător. Semnalul periodic este **ceasul**. Între două fronturi crescătoare ai o perioadă în care trebuie să încapă calculul și transportul.

Pentru un reper regulat folosim un cristal de cuarț. Aplicarea unei tensiuni îl deformează puțin, iar deformarea produce la rândul ei un semnal electric. Cristalul vibrează deosebit de ușor în apropierea unei anumite frecvențe. Un amplificator îi întoarce o parte din semnal în faza potrivită ca să întrețină oscilația, așa cum împingi periodic un leagăn. La început amplitudinea trebuie să crească. [Microchip explică de ce pornirea oscilatorului durează](https://onlinedocs.microchip.com/oxy/GUID-E1A9010A-4FFF-4CCD-912A-926ED28D22D6-en-US-8/GUID-319429C0-CC5F-4F30-A0B2-23B193609DD4.html).

Alegem un reper de \(20\) MHz. O perioadă durează \(1/(20\cdot10^6)=50\) ns. În milisecunda rezervată stabilizării ar încăpea \(10^{-3}/(50\cdot10^{-9})=20\,000\) perioade la ritmul final. Aceasta este o comparație de durate. Nu presupunem că toate acele impulsuri sunt deja bune. Alte circuite pot împărți ritmul numărând impulsuri sau pot regla un oscilator mai rapid până când, după împărțire, acesta urmărește reperul. Așa poți avea pe placă mai multe ceasuri înrudite.

### 7.3. Ce înseamnă prima citire

La eliberarea resetului, procesorul are o regulă pentru locul de unde cere primele instrucțiuni. Adresa de pornire este un număr interpretat de circuitele platformei. În modelul nostru, chipsetul recunoaște regiunea din adresă și transformă cererea într-o citire din flash. Alegem ca locul cerut să corespundă poziției zero din cip și presupunem că datele nu au fost citite anticipat. Adresa văzută de procesor poate fi cu totul alta.

Folosim **SPI**, o interfață în care biții merg unul după altul, în ritmul impus de controler. În [schema SPI cu patru fire](https://www.analog.com/en/resources/analog-dialogue/articles/2018/08/13/15/31/introduction-to-spi-interface.html), CS# selectează cipul, SCLK aduce ceasul, MOSI duce biții de la controler la memorie și MISO îi aduce înapoi. Masa este reperul comun. Alegem \(3{,}3\) V pentru nivelul înalt și un ceas obținut prin împărțirea reperului la doi, deci \(10\) MHz.

```text
                 comandă          adresă            răspuns
 SCLK           8 impulsuri     24 impulsuri       8 impulsuri
 MOSI           00000011        toate zero         ignorat
 MISO           ignorat         ignorat            10100101
 CS#       ───╮                                            ╭───
              ╰────────────────────────────────────────────╯
```

Am ales comanda de citire simplă cu valoarea trei, scrisă în baza doi ca \(00000011\), urmată de o adresă de \(24\) biți, ca în [exemplul de memorie serială Microchip](https://ww1.microchip.com/downloads/en/DeviceDoc/SST26VF020A-2.5V-3.0V-2-Mbit-Serial-Quad-IO-Flash-Memory-20006279C.pdf). Presupunem că am scris la poziția aleasă octetul \(10100101\). Este un conținut de probă. Comanda de citire este înțeleasă de memorie, iar octetul întors intră în datele pe care le primește procesorul. Ce instrucțiune formează depinde de arhitectură și eventual de octeții următori.

În modul ales se citește câte un bit pe perioadă. La \(10\) MHz ai \(100\) ns pe bit. Neglijăm pauzele și timpul dintre eliberarea resetului și selectarea memoriei.

\[
 t_{\rm citire}=\frac{8+24+8}{10\cdot10^6}
 =4\ \mu\mathrm s,\qquad
 \boxed{t_{\rm octet}=22{,}004\ \mathrm{ms}}.
\]

O citire mai lungă poate continua fără repetarea comenzii pentru fiecare octet. Pornirea reală include și operații interne, verificări și inițializarea memoriei. Faptul că șina memoriei e bună nu dovedește că poți deja stoca și reciti date. Pentru asta trebuie să rezolvi și problema timpului de zbor al fiecărui bit. Vezi apoi [cum preia sistemul de operare controlul](sistem.html).

## 8. De ce un traseu care nu duce nicăieri pare să aibă 50 Ω

### 8.1. Împarte drumul în bucăți

Ia un traseu de probă de \(10\) cm de pe placa noastră. La capăt nu legăm încă nimic. La început aplicăm brusc o tensiune. Dacă ai considera tot cuprul un singur punct, ai spune că potențialul s-a schimbat simultan peste tot. Atunci cum ar putea sursa să afle dacă la celălalt capăt cineva tocmai a conectat un rezistor?

Privește o bucățică de traseu împreună cu fâșia de plan aflată sub ea. Cele două suprafețe separate prin izolator formează o mică parte dintr-un condensator. Curentul dus și cel întors produc și un câmp magnetic. Reprezentăm efectul printr-o inductanță pe drum. Repetă desenul până la receptor. O asemenea cale, pe care tensiunea și curentul se propagă împreună, este o **linie de transmisie**.

```text
        L′Δx            L′Δx            L′Δx
 ───────LLLL────●───────LLLL────●───────LLLL────●────►
                │               │               │
              ──┴──           ──┴──           ──┴──
              ──┬── C′Δx      ──┬── C′Δx      ──┬── C′Δx
                │               │               │
 ───────────────●───────────────●───────────────●─────
                      plan de retur
```

\(\Delta x\) este lungimea unei bucăți. Semnul prim de pe \(L'\) și \(C'\) înseamnă aici „pe metru”. Alegem parametri rotunjiți de \(333{,}33\) nH/m și \(133{,}33\) pF/m. Pe \(0{,}1\) m revin în total circa \(33{,}33\) nH și \(13{,}33\) pF. Valorile sunt ipoteze despre geometria traseului și materialul plăcii. Nu le poți afla doar cu rigla din lungime. Pentru calculul lor din lățime, grosime și distanța față de plan ar trebui să găsim distribuția câmpurilor în secțiune.

### 8.2. Deducem viteza și raportul dintre tensiune și curent

Presupunem o linie uniformă, fără pierderi, inițial descărcată. În spatele frontului care înaintează spre dreapta ai tensiunea \(U\) și curentul \(I\). În fața lui ambele sunt încă zero. Într-un timp \(\Delta t\), frontul care merge cu viteza \(v\) acoperă distanța \(v\Delta t\). În acel timp trebuie să încarci exact capacitatea porțiunii nou atinse. Egalăm sarcina intrată prin stânga cu cea rămasă pe suprafețe.

\[
 I\Delta t=C'v\Delta t\,U,\qquad I=C'vU.
\]

Acum privește același front prin ochii bobinelor. Ca să ridici curentul de la zero la \(I\) într-o inductanță mică ai nevoie de produsul tensiune ori timp egal cu inductanța ori schimbarea de curent. Dacă frontul are o lățime oarecare, poți lua o porțiune în care urcarea e liniară. Pentru o durată de urcare \(\Delta t\), rampa ocupă lungimea \(v\Delta t\). Toate bucățile din rampă își schimbă curentul cu panta \(I/\Delta t\). Căderile de tensiune se adună de la capătul din urmă al rampei până la cel din față.

\[
 U=(L'v\Delta t)\frac{I}{\Delta t}=L'vI.
\]

Prima relație se aplică și rampei, fiindcă suma curenților de încărcare este \((C'v\Delta t)U/\Delta t\). Avem două expresii pentru același raport \(U/I\). Egalându-le obții \(L'v=1/(C'v)\), adică \(v^2=1/(L'C')\). Alegem rădăcina pozitivă pentru viteza de înaintare și o punem înapoi în raport.

\[
 \boxed{v=\frac1{\sqrt{L'C'}}},\qquad
 \boxed{Z_0=\frac UI=L'v=\sqrt{\frac{L'}{C'}}}.
\]

Acest \(Z_0\) este **impedanța caracteristică**. Pune unitățile în henry și farazi înainte de împărțire.

\[
 v\approx\frac{1}{\sqrt{333{,}33\cdot10^{-9}\cdot133{,}33\cdot10^{-12}}}
 \approx150\,000\,000\ \mathrm{m/s}=15\ \mathrm{cm/ns},
\]
\[
 Z_0\approx\sqrt{\frac{333{,}33\cdot10^{-9}}{133{,}33\cdot10^{-12}}}
 \approx50\ \Omega,\qquad
 t_d=\frac{10}{15}\ \mathrm{ns}\approx0{,}667\ \mathrm{ns}.
\]

Unde s-a dus energia dacă linia nu pierde nimic? În câmpurile electric și magnetic ale porțiunii pe care tocmai ai umplut-o cu semnal. Un aparat care măsoară rezistența între traseu și masă după stabilizare va vedea circuit deschis la o linie ideală lăsată în aer. În timpul înaintării frontului, pentru fiecare volt al undei ai însă un curent de \(1/50=0{,}020\) A. Aceste măsurători răspund la întrebări diferite.

### 8.3. Ce se întoarce de la capăt

Alegem o sursă care ar da \(1\) V în gol și are în serie \(R_s=20\) Ω. Înainte de întoarcerea vreunui ecou, sursa vede raportul de \(50\) Ω. Prin rezistența ei și la intrarea liniei ai același curent. Adună căderile pentru a reface tensiunea sursei.

\[
 1=I(20+50),\quad I=\frac1{70}\ \mathrm A\approx14{,}286\ \mathrm{mA},
 \quad U_+=50I\approx0{,}7143\ \mathrm V.
\]

Semnul plus indică unda care merge la dreapta. La destinație punem o rezistență \(R_T\), numită **terminare**. Dacă ea cere alt raport între tensiune și curent, la capăt trebuie să apară și o undă care merge spre stânga. Numește-i tensiunea \(U_-\). Tensiunile se adună. Curentul undei întoarse are sensul de referință invers, deci îl scazi când numeri ce intră în rezistor.

\[
 U_T=U_++U_-,\qquad I_T=\frac{U_+-U_-}{Z_0},
 \qquad U_T=R_TI_T.
\]

Înmulțește ultima egalitate cu \(Z_0\) după înlocuire. Treci termenii cu \(U_-\) de aceeași parte și obții \((Z_0+R_T)U_-=(R_T-Z_0)U_+\). Fracția din amplitudine care se întoarce se numește coeficient de reflexie, scris cu litera grecească gamma.

\[
 \boxed{\Gamma_T=\frac{U_-}{U_+}=\frac{R_T-Z_0}{R_T+Z_0}}.
\]

| Capăt | Ce trebuie să fie adevărat | Ce vezi la prima sosire |
|---|---|---|
| Deschis | Curent total zero, \(\Gamma_T=1\) | \(2\cdot0{,}7143\approx1{,}429\) V |
| \(50\) Ω | \(\Gamma_T=0\) | \(0{,}7143\) V fără ecou |
| Scurt la masă | Tensiune zero, \(\Gamma_T=-1\) | \(0\) V |

Cu capăt deschis ai depășit tensiunea sursei. Energia pentru vârf vine din unda care ajunge acolo. După încă un drum, ecoul întâlnește rezistența sursei. Pentru schimbarea adusă de ecou, tensiunea internă a sursei rămâne fixă. Aplici aceeași formulă cu \(20\) Ω și obții \(\Gamma_s=(20-50)/(20+50)=-3/7\). Pleacă spre dreapta o corecție de \((-3/7)\cdot0{,}7143\approx-0{,}3061\) V.

Corecția ajunge la destinație după trei drumuri, deci la \(3t_d=2\) ns de la plecare. Și ea se dublează la capătul deschis. Nivelul devine \(1{,}4286-2\cdot0{,}3061\approx0{,}816\) V. La fiecare dus și întors amplitudinea se înmulțește iar cu \(-3/7\). Pașii alternează și se micșorează până când rămâne tensiunea în gol de \(1\) V.

```svg
<svg viewBox="0 0 640 316" role="img" aria-label="Tensiunea la receptor în primele cinci nanosecunde. Capătul deschis oscilează, rezistența adaptată păstrează prima treaptă.">
<path d="M70 29V235H585" class="ajutor"/>
<path d="M70 105H570" class="ajutor punctat"/>
<polyline points="70.0,235.0 136.7,235.0 136.7,49.3 270.0,49.3 270.0,128.9 403.3,128.9 403.3,94.8 536.7,94.8 536.7,109.4 570.0,109.4" class="linie"/>
<polyline points="70.0,235.0 136.7,235.0 136.7,142.1 270.0,142.1 270.0,142.1 403.3,142.1 403.3,142.1 536.7,142.1 536.7,142.1 570.0,142.1" class="linie2"/>
<text x="20" y="24">V</text>
<text x="12" y="54" class="mic">1,429</text>
<text x="36" y="110">1</text>
<text x="12" y="147" class="mic">0,714</text>
<text x="70" y="258" class="centru">0</text>
<text x="270" y="258" class="centru">2</text>
<text x="570" y="258" class="centru">5 ns</text>
<path d="M75 289H118" class="linie"/>
<text x="129" y="294">Capăt deschis</text>
<path d="M335 289H378" class="linie2"/>
<text x="389" y="294">Terminare de 50 Ω</text>
</svg>
```

Compară capătul deschis cu terminarea de 50 Ω pentru sursa de 1 V cu rezistență internă de 20 Ω și urmărește ce se întâmplă la 2 ns pe linia de 10 cm.

[[DEMO:reflexie]]

Terminarea de \(50\) Ω la masă consumă permanent curent cât timp sursa stă sus. Pentru un singur receptor cu intrare aproape deschisă mai ai o soluție. Adaugi \(50-20=30\) Ω lângă sursă. Unda lansată are acum \(50/(50+50)=0{,}5\) V. Se dublează la receptor până la \(1\) V, iar la întoarcere găsește la sursă exact \(50\) Ω. Acolo nu se mai reflectă. Un receptor aflat la mijlocul traseului ar vedea însă o treaptă intermediară. Alegerea depinde de locul în care citești.

Am neglijat pierderile și durata frontului. O trecere lentă întinde fiecare treaptă în timp. Când durata frontului este comparabilă cu drumul dus și întors sau mai scurtă, efectul poate deveni vizibil chiar dacă impulsurile se repetă rar. Vezi și [ghidul TI despre traseele rapide și drumurile de întoarcere](https://www.ti.com/lit/an/scaa082a/scaa082a.pdf).

## 9. Cum ajung biții împreună la memorie

### 9.1. Locul în care ai voie să citești

Desenează pe hârtie un interval în care un bit stă sigur la valoarea corectă. La stânga tocmai s-a terminat trecerea de la bitul precedent. La dreapta începe trecerea la următorul. Receptorul are nevoie ca intrarea să fie stabilă puțin înainte de momentul capturii și să rămână stabilă puțin după el. Prima durată se numește timp de pregătire, a doua timp de menținere. Dacă le încalci, circuitul care păstrează bitul poate avea nevoie de timp suplimentar ca să se decidă și poate reține valoarea greșită.

În legătura noastră cu memoria, un grup de fire de date, notate DQ, călătorește împreună cu un semnal de sincronizare, DQS. Cel care trimite datele trimite și acest reper. Receptorul poate întârzia intern reperul ca să aleagă locul potrivit pentru citire. Într-o memorie de tip DDR, de la *double data rate*, se transferă date pe ambele fronturi ale semnalului de sincronizare. Vezi cum se grupează traseele în [ghidul TI pentru conectarea memoriei DDR](https://www.ti.com/lit/an/sprad06c/sprad06c.pdf).

```text
 Date ideale       ╳───────── bit stabil ─────────╳
 Date întârziate        ╳───────── bit stabil ─────────╳
                        │                         │
 Interval comun         ├────────────●────────────┤
                                     ▲
                                captură aleasă
```

Presupunem două miliarde de transferuri pe secundă pe fiecare fir. Un bit ocupă \(1/(2\cdot10^9)\) s, adică \(0{,}5\) ns sau \(500\) picosecunde, ps. Ai observat că drumul de \(0{,}667\) ns e mai lung decât un bit? Poți avea deja începutul bitului următor la emițător când primul încă n-a ajuns la receptor. Important este ca biții succesivi să ajungă în ordine și să poți localiza fereastra fiecăruia.

Să lăsăm unul dintre trasee cu \(1{,}5\) cm mai lung decât vecinul. La viteza calculată, diferența dintre sosiri este

\[
 \Delta t=\frac{\Delta \ell}{v}=\frac{1{,}5}{15}\ \mathrm{ns}
 =100\ \mathrm{ps}.
\]

Dacă ferestrele ideale au fiecare \(500\) ps și una e mutată cu \(100\) ps, intersecția mai are \(400\) ps. Presupune că rezervi \(60\) ps înainte de citire și \(40\) ps după. Pentru poziția frontului de captură rămân \(400-60-40=300\) ps. Dacă îl așezi la mijlocul intervalului permis ai o rezervă de \(150\) ps în fiecare direcție. Din ea mai consumă variațiile ritmului, fronturile rotunjite și zgomotul de pe alimentare.

Acum înțelegi micile ocoluri pe care le vezi pe unele trasee. Proiectantul lungește drumul care ar aduce bitul prea devreme. Ținta este potrivirea întârzierilor în grupul relevant. Două trasee la fel de lungi pe straturi diferite pot avea alte viteze, iar o trecere între straturi poate adăuga întârziere. La pornire, controlerul poate scrie și reciti modele cunoscute, mutând momentul de captură până găsește marginile regiunii în care primește date corecte. Acest reglaj explică o parte din munca dintre alimentarea memoriei și folosirea ei de către programe.

### 9.2. Ce câștigi dacă trimiți un singur bit pe două fire

Pentru o legătură rapidă în serie, pune alături două trasee și numește-le P și N. Receptorul măsoară diferența \(U_d=U_P-U_N\). Alegem pentru exercițiu \(0{,}7\) V pe P și \(0{,}5\) V pe N. Diferența este \(+0{,}2\) V. La inversarea nivelurilor ai \(-0{,}2\) V. Semnul îți permite să deosebești stările. Media \((0{,}7+0{,}5)/2=0{,}6\) V se numește tensiune de mod comun.

Un câmp perturbator adaugă \(0{,}1\) V pe ambele fire. Receptorul vede \(0{,}8-0{,}6=0{,}2\) V. Algebric, \((U_P+b)-(U_N+b)=U_P-U_N\) pentru orice perturbație comună \(b\), cât timp intrările rămân în domeniul permis. Dacă pe un fir ajung \(0{,}1\) V în plus și pe celălalt numai \(0{,}06\) V, rămân \(0{,}04\) V eroare.

De aceea traseele unei **perechi diferențiale** stau aproape și văd geometrii asemănătoare. Dacă unul își schimbă nivelul înaintea celuilalt, pentru scurt timp le poți avea pe amândouă la aceeași tensiune. Diferența utilă dispare tocmai acolo unde vrei o trecere bine definită. Și distanța dintre trasee contează, fiindcă fiecare participă la câmpul celuilalt. Impedanța văzută între fire trebuie calculată pentru pereche. Nu poți lua automat de două ori valoarea traseului izolat. Nivelurile de aici ilustrează scăderea și nu sunt specificațiile electrice ale tuturor mufelor de pe laptop.

## 10. De la contactul tastei A la fișier

### 10.1. Ce știe de fapt tastatura

Editorul este deschis. În loc să ducă un fir separat de la fiecare tastă la EC, proiectantul așază contactele la intersecțiile unor rânduri cu niște coloane. Aceasta este o matrice. Imaginează-ți că ai desprins folia de sus și privești doar firele. La fiecare intersecție marcată poți închide un contact între rând și coloană.

```text
                     Coloană stânga     Coloană dreapta
                           │                   │
 Rând selectat ────────── [A] ─────────────── [S]
                           │                   │
 Rând eliberat ────────── [Z] ─────────────── [X]
                           │                   │
                           ▼                   ▼
                       intrare EC          intrare EC
```

Să punem pe fiecare coloană rezistorul de \(10\) kΩ spre \(3{,}3\) V și să presupunem iar \(50\) pF. EC leagă la masă pe rând câte o linie orizontală și le lasă libere pe celelalte. Dacă ții apăsat A, în momentul selectării rândului său coloana din stânga cade aproape la \(0\) V. Prin contact trec, după stabilizare, aceiași \(0{,}33\) mA ca prin butonul de pornire. Când rândul este eliberat, coloana trebuie să urce singură.

Presupune că EC așteaptă numai \(500\) ns înainte să citească rândul următor. Ai calculat deja tensiunea de \(2{,}086\) V. E sub pragul garantat de \(2{,}31\) V. Ai putea raporta o apăsare și pe rândul următor. Alegem o așteptare de \(2\) µs. Sunt patru constante de timp, deci \(3{,}3(1-e^{-4})\approx3{,}240\) V. Acum intrarea are o rezervă de aproximativ \(3{,}240-2{,}31=0{,}930\) V față de prag.

EC compară matricea cu starea anterioară și filtrează contactele instabile. Cu mai multe contacte închise pot apărea drumuri ocolite prin celelalte taste. De pildă, dacă ții apăsate A, S și X, curentul de pe coloana stângă poate trece prin A, prin rândul de sus, prin S și prin X până la rândul de jos selectat. Ar părea apăsat și Z. Proiectantul poate adăuga diode care blochează sensul nedorit sau programul poate trata separat combinațiile ambigue. Poți urmări [scanarea într-o implementare de EC](https://chromium.googlesource.com/chromiumos/platform/ec/+/ab57a1807aa39c0e611fde939b6f33fcd8e8ff08/common/keyboard_scan.c).

În cazul nostru, Shift și A sunt detectate fără ambiguitate. EC pune evenimentul într-o zonă din care chipsetul îl poate citi și schimbă nivelul unui fir de avertizare. Alegem o ieșire open-drain care coboară de la \(3{,}3\) V spre masă. Un asemenea anunț care cere atenția procesorului se numește întrerupere. Programul care știe să comunice cu dispozitivul, numit driver, citește evenimentul. Firul de avertizare spune doar că există ceva de citit.

Sistemul ține minte că Shift este apăsat, aplică aranjamentul de tastatură ales și, în editorul nostru cu majusculele permanente dezactivate, produce caracterul A. În alt context, aceeași poziție fizică poate declanșa o comandă. De aceea n-ai fi găsit numărul \(65\) măsurând coloana.

### 10.2. Unde apare 01000001

Un bit ocupă o poziție într-un număr în baza doi. Pleci de la unu în dreapta și dublezi valoarea la fiecare pas spre stânga. Cu un bit poți alege două stări. Adăugând încă unul ai câte două variante pentru fiecare stare anterioară, de unde dublarea.

| Pondere | 128 | 64 | 32 | 16 | 8 | 4 | 2 | 1 |
|---|---|---|---|---|---|---|---|---|
| Bitul din A | 0 | 1 | 0 | 0 | 0 | 0 | 0 | 1 |

În [tabelul ASCII](https://www.rfc-editor.org/rfc/rfc20), literei mari A îi corespunde numărul \(65\). Pentru fișier alegem UTF-8, o regulă de reprezentare a caracterelor care [păstrează valorile ASCII într-un singur octet](https://datatracker.ietf.org/doc/html/rfc3629). Ponderile selectate îți dau

\[
 \boxed{01000001_2=2^6+2^0=64+1=65}.
\]

Editorul poate păstra intern textul în altă reprezentare. Alegem un document care conține doar litera, fără sfârșit de rând sau marcaj suplimentar la început. La salvare, conținutul logic al fișierului ocupă atunci un octet. Urmărește ce pleacă pe cele două drumuri de la editor.

### 10.3. Ce trece prin cablul ecranului

Pentru afișare, programul găsește forma literei în font, adică în colecția de forme ale caracterelor. Circuitul grafic calculează cât din fiecare mic pătrat al imaginii acoperă conturul. Numim fiecare asemenea element al imaginii un pixel. În memoria folosită pentru afișare ajung valori de culoare. Controlerul de afișaj citește imaginea în ordinea cerută de panou. Vezi [cum se construiește imaginea](gpu.html) și [cum un pixel produce lumină](pixeli.html).

Alegem pentru laptop legătura internă [Embedded DisplayPort, eDP, descrisă de VESA](https://vesa.org/featured-articles/vesa-publishes-embedded-displayport-standard-version-1-5/). Prin conector trec perechi diferențiale de date și semnale auxiliare pentru configurare. Alimentarea panoului are contacte separate. În proiectul nostru logica panoului primește \(3{,}3\) V. Prezența acestei tensiuni nu îți spune dacă receptorul a reușit să se sincronizeze cu semnalul de date.

Să alegem o imagine de \(1920\) pe \(1080\) pixeli, actualizată de \(60\) de ori pe secundă. Păstrăm pentru roșu, verde și albastru câte \(8\) biți, în total \(24\) biți pe pixel. Fără compresie, pentru imaginea activă obții

\[
 1920\cdot1080=2\,073\,600\ \mathrm{pixeli},
\]
\[
 2\,073\,600\cdot24\cdot60=2\,985\,984\,000\ \mathrm{biți/s}.
\]

Sunt aproape \(2{,}986\) miliarde de biți pe secundă înainte de informațiile suplimentare de transport. Calculul presupune retrimiterea fiecărei imagini complete. Dacă panoul păstrează local o imagine neschimbată, traficul poate fi diferit. Chiar și pentru o singură literă, semnalul de imagine descrie culorile unor pixeli. Panoul nu trebuie să cunoască alfabetul.

### 10.4. Ce trece spre SSD când apeși Salvare

SSD este unitatea care păstrează datele în memorie electronică și după oprire. Alegem pentru ea o șină de \(3{,}3\) V și o conexiune PCI Express, prescurtat PCIe. Controlerul din SSD primește comenzi, mută date și le asociază cu locuri din memoria persistentă. Sistemul de fișiere păstrează informațiile care leagă numele documentului de conținutul său. Vezi [unde stau datele în laptop](memorie.html).

O **bandă** PCIe cuprinde o pereche diferențială pentru emisie și una pentru recepție. Poți transfera simultan în ambele sensuri. Grupăm patru benzi, configurație scrisă ×4. Emițătorul împarte traficul între ele, iar receptorul îl reunește. Ceasul de citire este recuperat urmărind tranzițiile din flux. Înainte de transfer, cele două capete stabilesc viteza și benzile utilizabile.

Luăm [valorile PCI-SIG pentru PCIe 3.0](https://pcisig.com/faq?field_category_value%5B%5D=pci_express_3.0). O bandă face \(8\) miliarde de transferuri pe secundă, scris \(8\) GT/s. În generația aleasă, fiecare transfer duce un bit codificat. La fiecare \(128\) biți ai blocului se adaugă doi biți de identificare, deci trimiți \(130\). Dintr-o secundă de trafic, fracția disponibilă după această codare este \(128/130\).

\[
 B=4\cdot8\cdot10^9\cdot\frac{128}{130}
 \approx31{,}508\cdot10^9\ \mathrm{biți/s}.
\]
\[
 \boxed{B/8\approx3{,}938\ \mathrm{GB/s}\text{ într-un sens}}.
\]

Am împărțit la opt pentru octeți și am folosit un miliard de octeți pentru un GB. Pe fir, un transfer durează \(1/(8\cdot10^9)=125\) ps. Compară cu cei \(100\) ps pierduți la nepotrivirea traseelor de memorie. Înțelegi de ce receptorul unei legături rapide are nevoie de un ritm foarte precis. Calculul de debit este o limită după codare. Mai trebuie să transporți adrese, comenzi, informații de control și verificare, iar unitatea are propriul timp de lucru.

La salvare, sistemul poate ține temporar date în memoria de lucru și poate grupa mai multe scrieri. Ca să ai o garanție de persistență contează ce solicită programul și ce confirmă dispozitivul. Vezi [explicația Microsoft despre golirea memoriei tampon](https://learn.microsoft.com/en-us/windows/win32/fileio/flushing-system-buffered-i-o-data-to-disk). Timpul de salvare al literei nu se obține împărțind un octet la debitul maxim. Nici nu ai garanția că vei distinge șirul \(01000001\) direct pe fire după împachetarea și codarea datelor.

### 10.5. Unde se potrivesc celelalte mufe

Dacă ai fi folosit o tastatură externă pe [USB 2.0](https://www.usb.org/document-library/usb-20-specification), scanarea contactelor s-ar fi făcut în tastatura externă. Controlerul USB al laptopului ar fi cerut periodic raportul tastaturii. În exemplul nostru mufa oferă \(5\) V pentru alimentare, iar perechea D+ și D− transportă datele în ambele sensuri, pe rând. Un cablu cu firele de alimentare întregi și cu un fir de date întrerupt poate aprinde un indicator fără să livreze vreo apăsare.

O altă unitate de stocare ar putea folosi [Serial ATA, SATA](https://sata-io.org/system/files/specifications/SerialATA_Revision_3_5_Gold.pdf). Aici ai o pereche pentru transmisie și una pentru recepție, cu propria regulă de comunicare între controler și unitate. Alimentarea se asigură separat de perechile de date. În laptopul urmărit de noi, salvarea a folosit doar PCIe. USB și SATA sunt exemple care te ajută să citești alte ramuri ale hărții fără să le pui din greșeală în serie cu SSD-ul.

## 11. Ce poți afla în siguranță de pe o placă oprită

Laptopul nu mai pornește. Un coleg îți spune că a găsit „zero pe procesor”. Înainte să alegi o piesă de schimb, cere unitatea de măsură. Zero volți pe o șină oprită poate fi exact ce ai prevăzut. O indicație apropiată de zero ohmi între șină și masă cere o interpretare diferită. Iar zero volți între două puncte ale aceluiași traseu nu îți spune cât au ele față de masă.

### 11.1. De ce ecranul negru nu înseamnă lipsa alimentării

Ai întâlnit deja șina de veghe. Ea poate rămâne activă când laptopul pare oprit. În plus, bateria poate livra un curent mare printr-o unealtă care unește accidental două contacte. **Nu deschide alimentatorul de rețea. Nu perfora, nu îndoi și nu scurtcircuita bateria.** Dacă observi o baterie umflată, fierbinte sau deteriorată, oprește lucrul și apelează la un service. Nu încerca să o desprinzi forțat.

Un tehnician consultă manualul exact al aparatului, oprește sistemul, scoate alimentatorul și toate cablurile externe, apoi izolează bateria conform procedurii producătorului. Ține cont și de sursele auxiliare. Lasă condensatoarele să se descarce conform manualului, fără să le unească terminalele cu o unealtă. Dacă nu poate confirma izolarea, oprește verificarea. Vezi ca exemplu [instrucțiunile de service Dell](https://dl.dell.com/topicspdf/xps-13-9305-laptop_service-manual_en-us.pdf).

Chiar și acum poți aduce energie din exterior. Frecarea hainelor poate încărca electric corpul. La atingerea unei piese, sarcina se poate transfera printr-un impuls foarte scurt numit descărcare electrostatică, ESD. Impulsul poate deteriora un strat izolator minuscul fără să simți o scânteie. Tehnicianul folosește un post de lucru protejat ESD, cu covoraș și brățară antistatică legate conform instrucțiunilor echipamentului, și ține placa de margini. La mufe, piesele de protecție oferă impulsurilor o cale controlată spre retur.

### 11.2. Ce îți spune aparatul

Un multimetru poate măsura mai multe mărimi. Cu sondele în bornele comune și de tensiune/rezistență, tehnicianul verifică mai întâi în modul de tensiune continuă, față de GND, că pe punctele vizate nu a rămas tensiune. Abia pe circuitul izolat și descărcat trece la rezistență. În acest mod aparatul aplică propriul semnal mic de test și deduce rezistența din tensiune și curent. O alimentare externă ar invalida măsurarea și poate deteriora aparatul. Vezi [manualul Fluke pentru măsurarea rezistenței și continuității](https://assets.fluke.com/manuals/15b17b__umeng0300.pdf).

Pe schemă alege punctul de test al șinei și un punct de masă identificat sigur. Compară cu o placă bună de același tip, izolată la fel, cu sondele în aceeași ordine. Iată ce merită să urmărești.

| Observație fără alimentare | Ce poate explica rezultatul |
|---|---|
| Rezistența indicată pornește jos și crește | Aparatul încarcă grupul de condensatoare. |
| Mai multe puncte ale șinei dau aceeași indicație mică | Toate văd aceleași ramuri în paralel, inclusiv consumatorul. |
| Inversezi sondele și indicația se schimbă | Unele căi prin semiconductor conduc diferit după sens. |
| Două puncte unite direct în schemă nu au continuitate | Verifici contactul sondelor, traseul, trecerea și eventualele piese dintre ele. |

Funcția de continuitate emite un sunet sub un prag al aparatului. Un bip pe șina procesorului nu identifică singur un scurtcircuit. Chiar în funcționare raportul \(1{,}2/40=0{,}030\) Ω este foarte mic. Acesta descrie un punct de lucru al cipului activ. Nu este rezistența pe care trebuie să o găsești cu aparatul pe placa oprită. Și rezistența sondelor poate depăși miliohmul pe care încercai să-l observi.

Separă acum diagnosticul static de cronologia din secțiunea despre pornire. Pe placa izolată poți căuta o legătură întreruptă sau o cale neobișnuit de conductoare. Nu poți afla dintr-o rezistență dacă PG a sosit la timp. Dacă primești o înregistrare de service în care EN pentru memorie a urcat, dar confirmarea ei lipsește, începi cu acea ramură și cu circuitul care raportează starea. Lipsa tensiunii procesorului în aceeași înregistrare poate fi consecința opririi secvenței. Poți exersa acest diagnostic în demonstrația de pornire fără să lucrezi pe o placă alimentată.

## 12. Refă drumul fără să pierzi legătura dintre fire și program

### 12.1. Laptopul întreg, cu numerele la locul lor

```text
 Veghe 3,3 V ── 10 kΩ ──●── buton apăsat ── GND
                        │   0,33 mA
                        ▼
                   EC acceptă la 10 ms
                        │
                        ▼
 14 ms ── 5 V și 3,3 V principale
 17 ms ── 1,2 V memorie
 19 ms ── 1,2 V procesor ◄──── 12 V ── 4 faze la 500 kHz
                        │               10 A/fază la sarcină
 20 ms ── ceas stabil   │
 21 ms ── POWER GOOD    │
 22 ms ── RESET# sus ───╯
          │
          ▼
 SPI la 10 MHz ── 40 impulsuri ── primul octet la 22,004 ms
          │
          ▼
 Firmware ── memorie pregătită ── sistem ── editor
                                               │
 Shift + A ── matrice ── EC ── eveniment ──────┤
                                               ▼
                                      A = 65 = 01000001
                                               │
                      ╭────────────────────────┴──────────────╮
                      ▼                                       ▼
             Imagine 1920 × 1080                   Fișier UTF-8, 1 octet
                      │                                       │
                  eDP ▼                              PCIe ×4  ▼
                    Panou                                    SSD
```

Citește schema încă o dată cu ochii pe unități. Cei \(40\) A descriu dimensionarea alimentării în regim de sarcină mare. Cele \(40\) de impulsuri descriu o tranzacție aleasă pentru citirea din flash. Iar cei \(40\) mV pierduți în cupru îți spun unde merită măsurată tensiunea. Egalitatea numerelor este întâmplătoare. Legătura fizică este că instrucțiunea poate fi citită corect numai dacă tensiunile și momentele de captură sunt potrivite.

### 12.2. Formulele pe care le poți reconstrui

| Ce urmărești | Relația | Rezultatul din exemplu |
|---|---|---|
| Sarcină și curent mediu | \(I=Q/t\) | 20 C în 0,5 s |
| Tensiune, energie și putere constantă | \(U=E/Q,\ P=E/t=UI\) | 24 J, 48 W |
| Rezistență și încălzire | \(U_R=IR,\ P_R=I^2R\) | 40 mV, 1,6 W |
| Două rezistențe egale | \(R_s=2R,\ R_p=R/2\) | 2 mΩ, 0,5 mΩ |
| Buton apăsat | \(I=U_s/R\) | 0,33 mA |
| Condensator | \(Q=CU,\ E_C=CU^2/2\) | 165 pC pe fir |
| Încărcare din zero | \(\tau=RC,\ u=U_s(1-e^{-t/\tau})\) | 2,086 V după 500 ns |
| Prag și urcare | \(t_a=-RC\ln(1-a),\ t_{70}-t_{30}=RC\ln(7/3)\) | 601,99 ns până la 70%, 423,65 ns între praguri |
| Perioadă și comandă | \(T=1/f,\ D=t_{\rm sus}/T=U_o/U_i\) | 2 µs, 10% |
| Bobină | \(u_L=L\Delta I/\Delta t,\ E_L=LI^2/2\) | 23,5 µJ la 10 A |
| Ondulație pe fază | \(\Delta I=(U_i-U_o)DT/L\) | 4,596 A |
| Faze decalate, un singur impuls activ | \(T_s=T/n,\ \Delta I_{\rm total}=(U_i-nU_o)DT/L\) | 0,5 µs, 3,064 A |
| Filtrare | \(\Delta U=\Delta I_{\rm total}T_s/(8C_o)\) | 0,957 mV |
| Salt de consum | \(\Delta U_C=\Delta I\Delta t/C_o,\ \Delta U_R=\Delta I R\) | 25 mV și 20 mV |
| Comutare și randament | \(P_{\rm din}=NCU^2,\ \eta=P_{\rm util}/P_{\rm intrare}\) | 53,33 W la intrare pentru 90% |
| Citire serială | \(t=\text{număr de biți}/f\) la un bit pe ciclu | 4 µs |
| Linie uniformă | \(v=1/\sqrt{L'C'},\ Z_0=\sqrt{L'/C'}\) | 15 cm/ns, 50 Ω |
| Drum și decalaj | \(t_d=\ell/v,\ \Delta t=\Delta\ell/v\) | 0,667 ns, respectiv 100 ps |
| Undă lansată de sursa \(U_s\) | \(U_+=U_sZ_0/(R_s+Z_0)\) | 0,714 V |
| Reflexie la capăt | \(\Gamma_T=(R_T-Z_0)/(R_T+Z_0),\ U_T=U_+(1+\Gamma_T)\) la prima sosire | 1,429 V în gol |
| Pereche | \(U_d=U_P-U_N,\ U_{\rm comun}=(U_P+U_N)/2\) | 0,2 V și 0,6 V |
| Imagine activă | pixeli × biți pe pixel × imagini pe secundă | 2,986 Gbit/s |
| Debit PCIe în octeți pe secundă | benzi × transferuri pe secundă × \((128/130)/8\) | 3,938 GB/s |

### 12.3. Ce să-i povestești unui coleg

Gândește-te la pornirea unui spectacol. Apeși soneria la intrare. Cineva care era deja de serviciu o aude, aprinde luminile și așteaptă confirmarea de la fiecare echipă. Dirijorul dă intrarea când toți sunt pregătiți. Curentul din sonerie nu a aprins reflectoarele, iar faptul că reflectoarele s-au aprins încă nu înseamnă că muzicienii au primit semnul de început.

Pe schema plăcii poți identifica fiecare rol. EC a auzit butonul, regulatoarele au adus energia, ceasul a dat ritmul, iar circuitul de reset a permis începerea execuției. Când ai apăsat A, același EC a recunoscut încă un contact. De data aceasta exista deja un program pregătit să îi dea un înțeles.
