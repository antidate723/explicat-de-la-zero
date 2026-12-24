# Procesorul din interior

## 1. Ce încape într-o nanosecundă când scrii A?

Ții apăsat Shift și atingi tasta A. În editor apare o literă neagră, cu o bară la mijloc. Îi schimbi fontul. Acum are piciorușe. Salvezi documentul ca text simplu, îl deschizi pe alt laptop și găsești aceeași literă, desenată puțin altfel. Ce anume a rămas la fel în tot acest timp?

**Cum pot niște fire pe care tensiunea doar urcă și coboară să păstreze litera A, să execute un program care o folosește și să facă toate astea în timp ce primești alte apăsări de taste?**

Desparte întâi trei lucruri pe care le vezi aproape simultan. Există poziția unei taste, caracterul ales de program și desenul caracterului. Poți obține același caracter folosind tastatura de pe ecran. Poți obține alt caracter apăsând aceeași tastă cu alt aranjament de tastatură. Iar desenul depinde de font, mărime și poziție.

```text
Contact sub tastă
       │
       ▼
Controlerul tastaturii ──► eveniment de apăsare
                                   │
                                   ▼
                     Sistem de operare și editor
                                   │
                                   ▼
                        A în textul din memorie
                             │            │
                    afișare  │            │  salvare
                             ▼            ▼
                      desen în pixeli   fișier
                             │            │
                             ▼            ▼
                           ecran         SSD
```

Pe laptopul nostru imaginar, un cip mic al tastaturii activează pe rând conductoare așezate pe rânduri și citește conductoarele coloanelor. Alegem o coloană ținută printr-o rezistență aproape de \(3{,}3\) volți. Când rândul selectat este la \(0\) volți și contactul se închide, coloana coboară aproape de zero. Cipul cunoaște rândul pe care tocmai l-a activat. Din rând și coloană află locul. Repetă citirea pentru a deosebi apăsarea de micile reveniri ale contactului mecanic. Acesta e un circuit ales pentru explicație. Alte tastaturi pot detecta mișcarea altfel.

Tensiunea este o diferență de potențial electric. O măsurăm aici față de conductorul comun numit masă. Curentul măsoară câtă sarcină electrică trece într-un interval de timp. Dacă alegem rezistența \(R=3\,300\,\Omega\) și neglijăm rezistența contactului, legea lui Ohm dă pentru diferența de tensiune \(U\) un curent \(I\) de

\[
I=\frac{U}{R}=\frac{3{,}3}{3\,300}\,\mathrm A
=0{,}001\,\mathrm A=1\,\mathrm{mA}.
\]

Litera dreaptă \(\mathrm A\) după număr înseamnă aici amper. Cu contactul deschis, prin acea cale nu mai curge curent. Dacă ai lega direct alimentarea la masă prin tastă, ai pierde tocmai rezistența care limitează curentul. Găsești explicația relației dintre tensiune și curent în [Electricitate, magnetism și lumină](electricitate.html).

Mai departe, electronica de intrare anunță sistemul de operare, programul care împarte resursele calculatorului între aplicații. În [interfața de intrare Linux](https://docs.kernel.org/input/event-codes.html), de exemplu, evenimentul poate spune că o anumită tastă a fost apăsată sau eliberată. Alegem un aranjament în care, cu Shift activ, editorul primește A mare. Alegem și o reprezentare a textului, UTF-8, în care acest caracter ocupă un singur grup de opt cifre binare, adică un **octet**. Poți verifica poziția lui A în [tabelul ASCII](https://www.rfc-editor.org/rfc/rfc20.html) și păstrarea acestor valori în [definiția UTF-8](https://www.rfc-editor.org/rfc/rfc3629.html).

O cifră binară, numită **bit**, poate fi zero sau unu. În scrierea zecimală, după ce termini cifrele unei poziții, treci la o poziție care valorează de zece ori mai mult. În baza doi epuizezi cifrele după unu. De aceea fiecare loc din stânga valorează cât două locuri de valoarea celui din dreapta.

```text
Pondere     128   64   32   16    8    4    2    1
Bit           0    1    0    0    0    0    0    1
                   │                             │
                   └────────── 64 + 1 ───────────┘
```

\[
\boxed{01000001_2=1\cdot 2^6+1\cdot 2^0=64+1=65}
\]

Ca să poți urmări fiecare adunare din procesor, îți propun să adaugi editorului o verificare de laborator. Ai în memorie opt valori de test, \(3,5,7,9,11,13,8,9\). Programul le adună și compară suma cu octetul primit. Am ales valorile ca verificarea să reușească pentru A. Editorul are deja caracterul de la tastatură. Suma este un martor independent, ușor de urmărit chiar dacă deschizi procesorul până la ultimul fir. O asemenea verificare artificială nu face parte din tastarea obișnuită.

Vom cronometra doar bucla care calculează martorul. Unitatea centrală de prelucrare, pe scurt **CPU**, conține circuitele care execută pașii programului. Vom porni cu o singură asemenea mașină de executat pași, numită **nucleu**. Îi dăm un ritm de \(4\) miliarde de bătăi pe secundă. Până să vezi litera, multe alte circuite vor fi lucrat la ritmurile lor.

## 2. Unde stă suma între două bătăi ale ceasului?

Pune o sondă imaginară pe firele din nucleu. Alegem pentru logica lui o alimentare de \(0{,}8\,\mathrm V\). În model, o tensiune stabilă aproape de masă reprezintă zero, iar una aproape de alimentare reprezintă unu. Un receptor real admite intervale de tensiuni. La trecerea dintre ele există o zonă în care nu poți cere o interpretare sigură. Semnalul de la tastatură trece prin circuite de interfață, fiecare cu propria alimentare. Nu conectăm coloana tastaturii direct la intrarea nucleului.

Un tranzistor este aici un comutator comandat electric. Tensiunea de pe un conductor îi schimbă capacitatea de a conduce curent între alte două contacte. Combinând comutatoare poți construi o **poartă logică**, un circuit care produce un bit din alți biți. De pildă, poarta NU leagă ieșirea spre alimentare când intrarea e joasă și spre masă când intrarea e înaltă. [De la nisip la procesor](semiconductori.html) explică ce se schimbă în material.

Leagă două porți NU astfel încât ieșirea fiecăreia să comande intrarea celeilalte. Dacă prima ieșire e sus, a doua e jos, iar tocmai acel jos susține prima ieșire sus. Și situația inversă se susține singură. Ai două stări care se pot păstra cât timp există alimentare. Ca să scrii un bit nou, mai ai nevoie de comutatoare care să lase intrarea să schimbe starea, apoi să refacă legătura de păstrare.

```svg
<svg viewBox="0 0 640 174" role="img" aria-label="Două inversoare legate în cerc păstrează tensiuni opuse">
<rect x="114" y="52" width="104" height="48" class="plin"/>
<rect x="420" y="52" width="104" height="48" class="plin2"/>
<text x="166" y="82" class="centru">NU</text>
<text x="472" y="82" class="centru">NU</text>
<path d="M218 76H420M410 70L420 76L410 82" class="linie"/>
<path d="M524 76H578V139H60V76H114M104 70L114 76L104 82" class="linie2"/>
<text x="320" y="56" class="centru">0,8 V</text>
<text x="320" y="129" class="centru">0 V</text>
<text x="320" y="23" class="mic centru">Una dintre stările stabile</text>
</svg>
```

Un **registru** păstrează împreună mai mulți biți. Construim registre cu câte \(32\) de poziții, fiecare cu propria intrare. Un semnal comun stabilește când se acceptă un cuvânt nou, adică întregul grup de biți. Desenul arată miezul păstrării unui bit. Pentru a prinde datele la un moment bine definit poți folosi două celule care se deschid alternativ. Prima urmărește intrarea cât a doua e închisă. Când prima se închide, a doua preia ce a rămas în prima. Așa eviți ca o schimbare nouă să străbată deodată mai multe registre.

### 2.1. Cum se adună firele

Între registre punem o **unitate aritmetică și logică**, prescurtat ALU. Ea poate calcula, printre altele, suma. Ia coloana cea mai din dreapta. Dacă intrările \(a,b\) sunt amândouă unu, ai două unități. Le schimbi pe o unitate de ordinul următor și scrii zero în coloana curentă. Bitul trimis spre stânga se numește transport.

| \(a\) | \(b\) | Bit scris | Transport |
|---|---|---|---|
| 0 | 0 | 0 | 0 |
| 0 | 1 | 1 | 0 |
| 1 | 0 | 1 | 0 |
| 1 | 1 | 0 | 1 |

Coloana „Bit scris” este poarta SAU exclusiv, simbol \(\oplus\), care recunoaște intrări diferite. Transportul este poarta ȘI, simbol \(\land\), care cere ca ambele intrări să fie unu. În coloanele următoare apare și transportul primit \(c\). Aduni întâi \(a,b\), apoi aduni la bitul scris acel \(c\). Ai de trimis transport dacă l-a produs prima adunare sau dacă l-a produs a doua. Poarta SAU, simbol \(\lor\), acceptă oricare dintre cazuri.

\[
p=a\oplus b,\qquad s=p\oplus c,\qquad
t=(a\land b)\lor(p\land c).
\]

Aici \(p\) e rezultatul intermediar pe un bit, \(s\) bitul final și \(t\) transportul nou. Verificarea care explică tot circuitul este \(a+b+c=s+2t\). De ce doi? În coloana de destinație, un transport valorează două unități ale coloanei de plecare.

La ultima adunare a buclei vei avea deja \(56\). Urmărește ce se întâmplă cu \(9\).

```text
Poziție             7 6 5 4 3 2 1 0
Transport primit    0 1 1 1 0 0 0 0
Suma veche          0 0 1 1 1 0 0 0
Valoarea citită     0 0 0 0 1 0 0 1
                    ───────────────
Suma nouă           0 1 0 0 0 0 0 1
```

La poziția \(3\) se întâlnesc cei doi de unu. La pozițiile \(4\) și \(5\) transportul întâlnește încă un unu și merge mai departe. Abia la poziția \(6\) rămâne scris unu. Dacă tai firul de transport imediat după poziția \(3\), pierzi \(2^4=16\) și obții \(49\). Niciun fir nu transportă o tensiune de \(65\) de volți. Pe fiecare ai tot aproximativ zero sau \(0{,}8\,\mathrm V\).

### 2.2. Când e sigur să citești rezultatul

Firul are nevoie de sarcină electrică pentru a-și schimba tensiunea. Tranzistorul lasă să treacă un curent finit, deci schimbarea durează. Dacă transportul trece prin multe porți, ultima poziție poate fi încă veche în timp ce primele s-au stabilizat. Proiectantul poate calcula în paralel ce grupuri produc sau propagă transportul. Relația pentru \(t\) arată chiar cele două condiții. Vom păstra pentru desen circuitul simplu.

**Ceasul** este un semnal periodic. Alegem ca registrele să preia date la trecerea lui din jos în sus, numită front crescător. Un ciclu durează de la un asemenea front până la următorul. Dacă într-o secundă încap \(f\) cicluri egale, fiecare de durată \(T\), ai \(fT=1\) când lucrezi în secunde și cicluri pe secundă. Un gigahertz înseamnă un miliard de cicluri pe secundă, iar o nanosecundă este a miliarda parte dintr-o secundă.

\[
\boxed{T=\frac{1}{f}=\frac{1}{4\cdot10^9}\,\mathrm s
=0{,}25\,\mathrm{ns}}
\]

```svg
<svg viewBox="0 0 640 208" role="img" aria-label="Patru perioade de ceas într-o nanosecundă și intervalul în care datele se stabilesc">
<path class="ajutor punctat" d="M100 42V172M220 42V172M340 42V172M460 42V172M580 42V172"/>
<path class="linie" d="M72 92H100V52H160V92H220V52H280V92H340V52H400V92H460V52H520V92H580V52H616"/>
<text x="12" y="78">ceas</text>
<text x="100" y="29" class="centru">0</text>
<text x="220" y="29" class="centru">0,25</text>
<text x="340" y="29" class="centru">0,50</text>
<text x="460" y="29" class="centru">0,75</text>
<text x="580" y="29" class="centru">1 ns</text>
<rect class="plin3" x="100" y="123" width="96" height="36"/>
<path class="linie2" d="M72 155H115L131 126L150 155L171 126H252"/>
<text x="12" y="147">date</text>
<text x="206" y="190" class="mic centru">La frontul următor, datele sunt stabile.</text>
</svg>
```

Bugetul dintre fronturi trebuie să acopere întârzierea de la ceas până la ieșirea registrului sursă, drumul prin logică și timpul în care intrarea destinației trebuie să fie stabilă înainte de captură. Rezervăm și o marjă pentru diferențele de sosire ale ceasului. Alegem, în picosecunde, adică miimi de nanosecundă,

\[
t_{\rm necesar}=30+170+30+20=250\,\mathrm{ps}.
\]

Am consumat întreaga perioadă. Încă \(10\,\mathrm{ps}\) pe drumul logic ar duce la \(260\,\mathrm{ps}\). Captura corectă nu mai e garantată. Separat, datele vechi trebuie să rămână stabile puțin și după front. Un drum prea scurt poate strica această a doua condiție chiar la ceas lent. Sunt două verificări diferite. Avem acum unde ține suma, cu ce s-o calculăm și când s-o preluăm. Cine alege tocmai firele sumei?

## 3. Cum îi spui circuitului ce să facă

Imaginează-ți că toate registrele au ieșiri, dar ALU are loc doar pentru două numere. Pentru fiecare poziție a primului număr construiești un selector. El primește biții acelei poziții din toate registrele și lasă să treacă unul singur. La fel procedezi pentru al doilea număr. Câte fire de comandă îți trebuie ca să alegi un registru dintre \(32\)?

Cu un fir ai două combinații. Fiecare fir adăugat dublează lista, fiindcă poți lua întreaga listă veche întâi cu zero în față, apoi cu unu. Cu \(k\) fire ai \(2^k\) alegeri. Cum \(2^4=16\) și \(2^5=32\), îți trebuie cinci. Dacă pe ele ai `00110`, ai ales \(4+2=6\).

O **instrucțiune** este un șir de biți din care circuitul poate afla aceste alegeri și operația dorită. Convenția comună dintre autorul programului și constructorul procesorului se numește **set de instrucțiuni**, sau ISA. Ea spune ce registre vede programul, ce efect are fiecare operație și cum se indică locul de unde continuă execuția. Organizarea internă prin care un nucleu respectă convenția se numește **microarhitectură**. Putem schimba circuitul de transport sau numărul de adunătoare păstrând aceeași convenție.

În familia [x86](https://www.intel.com/content/www/us/en/newsroom/tech101/client-computing/x86-architecture-foundation-of-modern-computing.html) găsești [adunări](https://www.felixcloutier.com/x86/add) care pot lua un operand direct din memorie. Un operand este o valoare asupra căreia lucrează operația. În [Arm A64](https://documentation-service.arm.com/static/6245c734b059dc5ff9a8bdab) și în baza [RISC-V RV32I](https://docs.riscv.org/reference/isa/unpriv/rv32), separi în mod obișnuit aducerea unui întreg din memorie de adunarea între registre. Toate permit să păstrezi rezultate, să calculezi și să alegi următorul pas în funcție de date. Șirurile de biți care cer aceste lucruri diferă. De aceea alegem explicit RV32I pentru mașina de laborator, indiferent de procesorul laptopului pe care citești.

### 3.1. Programul pe care îl poți executa cu creionul

Memoria noastră este un șir de octeți numerotați. Numărul unui loc se numește **adresă**. Un întreg din tabel ocupă \(32/8=4\) octeți consecutivi. Alegem prima adresă \(4\,672\). După primul număr, următorul începe la \(4\,672+4=4\,676\). În general, dacă numeri elementele de la zero, înainte de elementul \(i\) sunt \(i\) grupuri de câte patru octeți. Adresa lui este

\[
A_i=B+4i,\qquad B=4\,672.
\]

Programul vede registrele `x0` până la `x31`. În această arhitectură, `x0` se citește mereu ca zero. Pregătim `x10` cu adresa de început, `x11` cu numărul de elemente rămase, adică \(8\), și `x6` cu zero. `x5` va ține valoarea proaspăt citită. Alegem aceste roluri doar pentru fragmentul nostru. O funcție care colaborează cu alte funcții trebuie să respecte și regulile lor de folosire a registrelor.

```text
bucla:
    lw    x5, 0(x10)
    add   x6, x6, x5
    addi  x10, x10, 4
    addi  x11, x11, -1
    bne   x11, x0, bucla
```

Aceasta este scrierea în limbaj de asamblare. Un program numit asamblor transformă numele operațiilor și ale locurilor în biți. `bucla` marchează locul la care putem reveni. Nu consumă o instrucțiune. Citește rândurile de sus în jos.

**`lw`**, de la *load word*, adună zero la adresa din `x10`, citește de acolo un cuvânt de patru octeți și îl depune în `x5`. În prima trecere obții \(3\). **`add`** citește valorile vechi ale lui `x6` și `x5`, le adună și scrie în primul registru numit, `x6`. Obții \(0+3=3\). Aceeași denumire poate apărea și ca destinație, și ca sursă, fiindcă ai definit când citești și când înlocuiești.

**`addi`** înseamnă adunare cu o constantă cuprinsă chiar în instrucțiune. Prima asemenea operație pregătește \(4\,676\), a doua lasă \(8-1=7\) valori de citit. **`bne`** compară registrele și sare la locul indicat dacă valorile sunt diferite. Cum \(7\ne0\), următorul pas este iar `lw`. Aceasta este o ramificație. Drumul se desparte în întoarcere și continuare.

| Trecere | Adresa citită | `x5` | `x6` după adunare | `x10` nou | `x11` nou | Sare? |
|---|---|---|---|---|---|---|
| 1 | 4672 | 3 | 3 | 4676 | 7 | da |
| 2 | 4676 | 5 | 8 | 4680 | 6 | da |
| 3 | 4680 | 7 | 15 | 4684 | 5 | da |
| 4 | 4684 | 9 | 24 | 4688 | 4 | da |
| 5 | 4688 | 11 | 35 | 4692 | 3 | da |
| 6 | 4692 | 13 | 48 | 4696 | 2 | da |
| 7 | 4696 | 8 | 56 | 4700 | 1 | da |
| 8 | 4700 | 9 | 65 | 4704 | 0 | nu |

După fiecare rând poți verifica o proprietate care rămâne adevărată. După \(j\) treceri, suma cuprinde exact primele \(j\) valori, adresa a avansat cu \(4j\), iar contorul este \(8-j\). La început proprietatea e adevărată pentru \(j=0\). Dacă e adevărată acum, `lw` găsește exact valoarea următoare, `add` o include o singură dată, iar cele două `addi` refac proprietatea pentru \(j+1\). Tocmai ai demonstrat prin inducție ce calculează bucla. Când contorul ajunge la zero, adresa indică primul loc de după tabel. Nu îl mai citim.

Dacă omiți avansul adresei, contorul se consumă frumos, dar suma devine \(8\cdot3=24\). Dacă pornești cu zero elemente, prima citire tot se produce. Pentru un program general trebuie să verifici înainte de intrare dacă ai ceva de adunat. La noi, cele opt elemente sunt o condiție declarată.

## 4. Anatomia unei instrucțiuni și unitatea de control

Ia a doua instrucțiune. În [codificarea RV32I](https://docs.riscv.org/reference/isa/unpriv/rv32), cele \(32\) de poziții ale ei sunt numerotate de la dreapta, începând cu zero. Despărțim șirul în câmpuri, adică grupuri de poziții cu rol stabilit.

```svg
<svg viewBox="0 0 640 157" role="img" aria-label="Câmpurile instrucțiunii add x6, x6, x5 proporționale cu numărul de biți">
<rect x="32" y="52" width="126" height="46" class="plin3"/>
<rect x="158" y="52" width="90" height="46" class="plin"/>
<rect x="248" y="52" width="90" height="46" class="plin2"/>
<rect x="338" y="52" width="54" height="46" class="plin3"/>
<rect x="392" y="52" width="90" height="46" class="plin2"/>
<rect x="482" y="52" width="126" height="46" class="plin3"/>
<text x="95" y="35" class="mic centru">31…25</text>
<text x="203" y="35" class="mic centru">24…20</text>
<text x="293" y="35" class="mic centru">19…15</text>
<text x="365" y="35" class="mic centru">14…12</text>
<text x="437" y="35" class="mic centru">11…7</text>
<text x="545" y="35" class="mic centru">6…0</text>
<text x="95" y="81" class="centru">0000000</text>
<text x="203" y="81" class="centru">00101</text>
<text x="293" y="81" class="centru">00110</text>
<text x="365" y="81" class="centru">000</text>
<text x="437" y="81" class="centru">00110</text>
<text x="545" y="81" class="centru">0110011</text>
<text x="95" y="125" class="mic centru">funcție</text>
<text x="203" y="125" class="mic centru">sursa B</text>
<text x="293" y="125" class="mic centru">sursa A</text>
<text x="365" y="125" class="mic centru">tip</text>
<text x="437" y="125" class="mic centru">destinație</text>
<text x="545" y="125" class="mic centru">familie</text>
</svg>
```

Verifică lungimea, \(7+5+5+3+5+7=32\). Codul din dreapta alege familia operațiilor între registre. Cele două câmpuri de funcție, aici ambele zero, aleg adunarea. Sursa A și destinația au combinația pe care ai construit-o pentru registrul șase. Sursa B are `00101`, adică \(4+1=5\). Poți schimba valoarea din `x5` de câte ori vrei. Instrucțiunea continuă să arate la fel.

Ca să scriem compact șirurile, grupăm câte patru biți. Ai \(16\) combinații, deci folosești cifrele obișnuite și literele A până la F pentru valorile de la \(10\) până la \(15\). Aceasta e baza șaisprezece, numită și hexazecimală. Prefixul `0x` anunță baza. De pildă, `0x1240` înseamnă \(1\cdot4096+2\cdot256+4\cdot16+0=4672\). Litera A dintr-un număr hexazecimal are valoarea zece. Caracterul A din text are codul `0x41`.

| Adresa instrucțiunii | Operație | Cuvânt hexazecimal |
|---|---|---|
| `0x1000` | citire | `00052283` |
| `0x1004` | adunare | `00530333` |
| `0x1008` | avans | `00450513` |
| `0x100C` | decrementare | `FFF58593` |
| `0x1010` | comparație și salt | `FE0598E3` |

Alegem ordinea de stocare numită *little-endian*. Octetul cu ponderile mici stă la adresa mică. Astfel, dacă inspectezi memoria începând la `0x1004` vezi `33 03 53 00`. Circuitul reunește octeții înainte să separe câmpurile. Dacă îi citești în ordinea greșită, se schimbă până și familia operației.

### 4.1. Cum încape minus unu în fire fără semn

În `addi` ai un câmp de \(12\) biți pentru constantă. Cel mai mare șir fără semn, cu toți biții unu, valorează \(2^{12}-1=4095\). Poți vedea asta adăugând unu. Toate pozițiile devin zero și apare un transport în poziția următoare, de pondere \(4096\). Dacă păstrezi doar cele douăsprezece poziții, \(4095+1\) dă zero. Iată de ce același șir poate reprezenta \(-1\).

În reprezentarea numită **complement față de doi**, când bitul cel mai din stânga e unu, scazi \(2^k\) din valoarea fără semn a celor \(k\) biți. Astfel \(4095-4096=-1\). Ca să păstrezi valoarea la lărgirea la \(32\) de biți, copiezi bitul din stânga în toate pozițiile noi. Pentru minus unu obții \(4\,294\,967\,295-4\,294\,967\,296=-1\). Același adunător, cu transportul final aruncat, transformă \(8\) în \(7\). Dacă ai completa cu zerouri, ai obține \(8+4095=4103\).

### 4.2. Cine mută adresa programului

Un registru special, **PC**, ține adresa instrucțiunii de adus. În fragment toate instrucțiunile ocupă patru octeți. Calea obișnuită calculează \(PC+4\). La ramificație, o altă cale adună deplasarea la adresa ramificației. De la `0x1010` la `0x1000` diferența este \(4096-4112=-16\) octeți. RV32I împrăștie biții acestei deplasări în mai multe câmpuri și lasă implicit zero pe poziția unităților. În script îi poți urmări atât la împachetare, cât și la despachetare.

**Unitatea de control** recunoaște combinații de biți și comandă selectoarele, citirea memoriei și permisiunea de scriere. Cum recunoști, fizic, `0110011`? Inversezi firele unde aștepți zero și aplici ȘI tuturor celor șapte rezultate, folosind direct firele unde aștepți unu. Numai combinația căutată produce unu. Mai verifici câmpurile de funcție. Comenzile rezultate sunt alte tensiuni din nucleu.

| Operație | Ce primește circuitul de calcul | Ce scrie în registre | Următorul PC |
|---|---|---|---|
| `lw` | adresă și constantă | cuvânt din memorie | succesiv |
| `add` | două registre | sumă | succesiv |
| `addi` | registru și constantă | sumă | succesiv |
| `bne` | valori de comparat | nimic | ales după comparație |

La ultima trecere, comparația găsește zero pe ambele intrări. Selectorul PC trece adresa \(4112+4=4116\). Dacă semnalul de alegere ar rămâne blocat pe salt, ai citi dincolo de tabel chiar dacă toate adunările ar fi perfecte.

## 5. Cum lucrează cinci instrucțiuni în același timp

Pe foaie ai terminat o instrucțiune înainte să începi alta. Încearcă să construiești circuitul așa. Cât timp adunătorul calculează adresa primului număr, circuitul care a adus instrucțiunea stă degeaba. Ar putea deja să citească instrucțiunea de la adresa următoare. Ce anume îl împiedică?

Dacă schimbi biții instrucțiunii la intrarea decodorului, îi schimbi și comenzile. Tocmai când adresa e gata, memoria poate pierde semnalul de citire. Rezolvi problema punând între porțiuni registre ca acelea în care ai ținut suma. La fiecare front, fiecare porțiune predă celei următoare atât datele, cât și comenzile care le aparțin. Acum poți avea pe același cip o comandă de citire pentru prima instrucțiune și o comandă de adunare pentru a doua.

Împărțim drumul în cinci **etape**. Folosim prescurtările întâlnite în [construcția didactică de la Brown](https://cs.brown.edu/courses/csci1952y/2024/notes/pipelined_cpu.html). Presupunem momentan că fiecare etapă încape într-un ciclu, inclusiv citirea unui cuvânt de date. Vom desface tocmai această presupunere când ajungem la memoria rapidă din nucleu.

| Etapă | Întrebarea circuitului | Prima citire din buclă |
|---|---|---|
| IF, aducere | Ce biți sunt la PC? | La 4096 găsește `00052283` |
| ID, decodificare | Ce trebuie citit și comandat? | Citește 4672 din `x10`, pregătește destinația `x5` |
| EX, execuție | Ce calculează ALU? | Adresa 4672 + 0 |
| MEM, memorie | Trebuie transferate date? | Primește 3 |
| WB, scriere | Unde trebuie pus rezultatul? | Scrie 3 în `x5` |

Urmărește și adunarea. Ea are nevoie de ALU pentru suma propriu-zisă. În MEM doar trece rezultatul mai departe. La WB trebuie să știe încă numărul registrului destinație. Dacă l-ar lua din instrucțiunea aflată acum la ID, ar putea scrie suma în contor. De aceea numărul destinației călătorește cu rezultatul. Pentru salt păstrăm și adresa de la care am pornit, fiindcă între timp PC a înaintat.

### 5.1. Timpul unei piese și ritmul de ieșire

Încearcă întâi cinci instrucțiuni independente, pe care le numim a până la e. Fiecare coloană reprezintă un interval între două fronturi. Citește un rând pentru a urmări o instrucțiune și o coloană pentru a vedea de ce circuite ai nevoie simultan.

```text
Ciclu    1    2    3    4    5    6    7    8    9
a       IF   ID   EX  MEM   WB
b            IF   ID   EX  MEM   WB
c                 IF   ID   EX  MEM   WB
d                      IF   ID   EX  MEM   WB
e                           IF   ID   EX  MEM   WB
```

În ciclul cinci trebuie să poți citi instrucțiunea e și să servești eventual datele lui b. Presupunem că au căi separate. Dacă ai o singură cale de acces, una va aștepta. Această organizare în care lucrările avansează suprapus se numește **bandă de asamblare**, în engleză *pipeline*.

Timpul de la intrarea unei lucrări până la ieșirea ei se numește **latență**. Aici rămâne \(5\cdot0{,}25=1{,}25\,\mathrm{ns}\). Numărul lucrărilor terminate într-o unitate de timp se numește **debit**. După umplere poți termina câte una la fiecare \(0{,}25\,\mathrm{ns}\). Într-o nanosecundă pot ieși patru, deși niciuna nu a străbătut singură banda într-o nanosecundă.

Pentru \(N\) instrucțiuni și \(k\) etape, aștepți \(k\) cicluri până la prima ieșire. Au rămas \(N-1\) ieșiri, distanțate la câte un ciclu. Fără opriri, numărul de cicluri este

\[
C_0=k+(N-1)=N+k-1.
\]

În buclă treci de opt ori prin cinci instrucțiuni, deci \(N=8\cdot5=40\). Numărăm și salturile până la capătul benzii, chiar dacă nu scriu un registru. Pornim cu banda goală și ne oprim când iese ultimul salt. Fără suprapunere ar trece \(40\cdot5=200\) cicluri. Cu suprapunere perfectă ar trece \(40+5-1=44\), adică \(11\,\mathrm{ns}\). Am comparat două mașini cu aceeași perioadă și aceleași etape. Când schimbi împărțirea circuitelor, trebuie să refaci și calculul perioadei.

Acum pune în locul lui a citirea, iar în locul lui b adunarea. În coloana patru adunătorul vrea deja numărul pe care memoria abia îl caută. Tocmai ai găsit motivul pentru care cele \(44\) de cicluri sunt doar un punct de plecare.

## 6. Ce faci când adunătorul cere un rezultat prea devreme

O situație în care următorul pas ar putea folosi date greșite, o resursă ocupată sau o adresă de program greșită se numește **hazard**. Ai văzut deja conflictul pentru aceeași memorie, un hazard de resurse. Între `lw` și `add` ai un hazard de date. Chiar dacă ai două adunătoare, niciunul nu poate aduna corect o valoare care încă lipsește.

### 6.1. Așteptarea și drumul scurt

Stabilim precis când lucrează registrele din tabelul de registre al acestui model. WB scrie în prima jumătate a ciclului, ID citește în a doua. Cu perioada aleasă, fiecărei jumătăți îi revin \(0{,}25/2=0{,}125\,\mathrm{ns}\). Registrele dintre etape continuă să delimiteze ciclurile întregi. Dacă singura cale spre adunător trece prin tabel, ID al adunării trebuie să se prelungească până în ciclul cinci.

```text
Ciclu              1    2    3    4    5    6    7    8
Citire            IF   ID   EX  MEM   WB
Adunare                IF   ID   ID   ID   EX  MEM   WB
Bule în EX                   ●    ●
```

Compari destinația instrucțiunii mai vechi cu fiecare sursă folosită de cea nouă. Ceri și ca prima să scrie efectiv un registru diferit de `x0`. Dacă valorile coincid și rezultatul nu poate ajunge la timp, blochezi actualizarea PC și păstrezi instrucțiunea la ID. Lași citirea să înainteze. În EX trimiți, în locul adunării, o poziție fără permisiune de scriere sau de salt. Acest loc gol care înaintează prin bandă se numește **bulă**. Dacă ai opri inclusiv citirea de care depinzi, ai aștepta la nesfârșit.

Există însă o copie a lui \(3\) chiar la ieșirea memoriei, la sfârșitul ciclului patru. Pune un fir de acolo, prin registrul dintre etape, până la un selector aflat chiar înaintea adunătorului. În ciclul cinci poți folosi copia. Această **trecere directă** se numește și *forwarding*. Valoarea citită mai devreme din tabel poate fi veche, fiindcă selectorul o înlocuiește.

```text
Ciclu              1    2    3    4    5    6    7
Citire            IF   ID   EX  MEM   WB
Adunare                IF   ID   ID   EX  MEM   WB
                                  │    ▲
                                  └────┘
```

Ai economisit un ciclu. Mai rămâne unul pierdut, fiindcă nu poți lua la începutul ciclului patru ceva care sosește la sfârșitul lui. În schimb, dacă următoarea operație ar scădea ceva din suma produsă în EX, ai putea trece suma de la sfârșitul unui EX direct la începutul următorului. Aici nu mai pierzi niciun ciclu. Dacă două operații mai vechi scriu aceeași destinație, selectorul trebuie să prefere rezultatul celei mai recente dintre ele care precedă citirea.

În demonstrație, `sub` scade, `beq` sare la egalitate, iar `and` aplică ȘI între pozițiile corespunzătoare ale registrelor. Decizia saltului vine la sfârșitul EX. În acel moment ai deja o instrucțiune în ID și alta în IF. Dacă ai mers pe drumul greșit, anulezi ambele poziții. Pierzi două ocazii de a introduce instrucțiuni utile. Acesta e hazardul de control.

Pornește trecerea directă, urmărește când poate intra `add` în EX, apoi schimbă predicția ramurii și caută cele două poziții pierdute.

[[DEMO:banda]]

### 6.2. Cât costă o instrucțiune în medie

În bucla noastră, cele două `addi` lucrează cu alte registre decât suma. Ultimul `addi` produce chiar contorul necesar lui `bne`. Am pus trecere directă și la comparatorul din EX. De aceea perechea aceasta se comportă ca două calcule consecutive. În schimb, fiecare dintre cele opt perechi citire–adunare introduce câte o bulă.

Definim **CPI**, cicluri pe instrucțiune, împărțind timpul exprimat în cicluri la numărul de instrucțiuni utile terminate. O instrucțiune anulată consumă timp, dar nu o numeri ca muncă terminată. Dacă \(S\) reprezintă ciclurile suplimentare de așteptare și \(G\) numărul predicțiilor greșite, fiecare cu penalizarea \(p\), în modelul în care pierderile nu se suprapun obținem

\[
C=N+k-1+S+pG,\qquad
\boxed{\mathrm{CPI}=\frac C N},\qquad
t=\frac{N\cdot\mathrm{CPI}}{f}.
\]

Ultima egalitate vine din faptul că \(N\cdot\mathrm{CPI}\) reface numărul de cicluri, iar fiecare durează \(1/f\). Dacă toate salturile ar fi prezise corect, ai avea \(C=44+8=52\), deci \(52/40=1{,}3\) cicluri pe instrucțiune. Ca să aflăm valoarea lui \(G\), trebuie să construim circuitul care alege drumul înainte să vadă contorul buclei.

## 7. Cum ghicești dacă urmează încă o tură

La prima întâlnire cu `bne`, ai două adrese candidate. Dacă ramura este **luată**, continui de la \(4096\). Dacă nu e luată, continui de la \(4116\). Pentru a aduce imediat o instrucțiune îți trebuie atât o alegere, cât și adresa aleasă. Presupunem că un tabel consultat cu adresa ramurii conține deja destinația corectă. Un circuit separat, **predictorul**, încearcă să ghicească direcția. Dacă lipsește destinația, chiar și direcția corectă poate fi insuficientă.

Să păstrăm întâi un singur bit, răspunsul de data trecută. La sfârșitul buclei ai învățat „nu”. Când rulezi iar bucla, greșești la prima întoarcere. Înveți „da” și greșești din nou la ieșire. Un singur rezultat neobișnuit a șters toate dovezile anterioare. Ai vrea o memorie care să poată slăbi o convingere înainte de a o răsturna.

Cu doi biți ai \(2^2=4\) stări. Le numerotăm cu \(q\) de la zero până la trei. Bitul din stânga dă predicția. Celălalt permite două grade de încredere pentru fiecare direcție.

```svg
<svg viewBox="0 0 640 182" role="img" aria-label="Contor cu patru stări care avansează la dreapta pentru salt luat și la stânga pentru salt neluat">
<text x="320" y="23" class="centru">Luată → crești până la 3</text>
<rect x="14" y="58" width="126" height="62" class="plin3"/>
<rect x="176" y="58" width="126" height="62" class="plin3"/>
<rect x="338" y="58" width="126" height="62" class="plin2"/>
<rect x="500" y="58" width="126" height="62" class="plin2"/>
<path class="linie" d="M140 74H176M168 68L176 74L168 80M302 74H338M330 68L338 74L330 80M464 74H500M492 68L500 74L492 80"/>
<path class="linie2" d="M176 104H140M148 98L140 104L148 110M338 104H302M310 98L302 104L310 110M500 104H464M472 98L464 104L472 110"/>
<text x="77" y="81" class="centru">00</text>
<text x="239" y="81" class="centru">01</text>
<text x="401" y="81" class="centru">10</text>
<text x="563" y="81" class="centru">11</text>
<text x="77" y="105" class="mic centru">ferm nu</text>
<text x="239" y="105" class="mic centru">slab nu</text>
<text x="401" y="105" class="mic centru">slab da</text>
<text x="563" y="105" class="mic centru">ferm da</text>
<text x="320" y="156" class="centru">Neluată ← scazi până la 0</text>
</svg>
```

Când saltul are loc, aduni unu, dar alegi rezultatul mai mic dintre \(q+1\) și \(3\). Când nu are loc, scazi unu, dar alegi rezultatul mai mare dintre \(q-1\) și \(0\). Aceste alegeri se scriu cu \(\min\) și \(\max\). La capete contorul se oprește, proprietate numită **saturație**.

\[
q_{\rm nou}=
\begin{cases}
\min(3,q+1)&\text{dacă sare},\\
\max(0,q-1)&\text{dacă nu sare}.
\end{cases}
\]

Dacă ai lăsa un adunător de doi biți să arunce transportul la \(3+1\), ai trece din `11` în `00`. Încă o confirmare ar produce convingerea opusă. Pentru a evita asta, la capăt selectorul trimite înapoi în registru chiar starea curentă.

| Tura | Contorul buclei după scădere | \(q\) înainte | Prezici | Observi | \(q\) după | Greșești? |
|---|---|---|---|---|---|---|
| 1 | 7 | 2 | da | da | 3 | nu |
| 2 | 6 | 3 | da | da | 3 | nu |
| 3 | 5 | 3 | da | da | 3 | nu |
| 4 | 4 | 3 | da | da | 3 | nu |
| 5 | 3 | 3 | da | da | 3 | nu |
| 6 | 2 | 3 | da | da | 3 | nu |
| 7 | 1 | 3 | da | da | 3 | nu |
| 8 | 0 | 3 | da | nu | 2 | da |

Contorul din `x11` aparține programului. Contorul \(q\) aparține circuitului care încearcă să-i anticipeze comportamentul. La o nouă rulare, programul trebuie să pună din nou opt în `x11`. Predictorul a revenit singur în starea lui inițială. Rata erorilor pe ramuri este \(1/8=12{,}5\%\). Raportată la toate instrucțiunile, aceeași eroare înseamnă \(1/40=2{,}5\%\). Numește întotdeauna mulțimea la care te raportezi.

Rulează bucla de opt repetări de mai multe ori, apoi redu lungimea la o singură repetare și urmărește cum se schimbă prima predicție a rulării următoare.

[[DEMO:predictor]]

Cu \(G=1\) și \(p=2\), bugetul convențional al benzii devine \(52+2=54\) cicluri, adică \(\boxed{\mathrm{CPI}=54/40=1{,}35}\) și \(13{,}5\,\mathrm{ns}\). Aici trebuie să fim atenți la capătul cronometrării. Eroarea e chiar la ultimul salt. Dacă oprești ceasul când iese acel salt, așa cum am făcut la început, anularea instrucțiunilor mai tinere nu îl întârzie. Măsori \(52\) de cicluri. Cele \(54\) includ costul revenirii atribuit buclei în programul care continuă. Poți verifica diferența urmărind până la ieșire și prima instrucțiune utilă de după buclă. Ea încheie ciclul \(55\), în loc de \(53\).

### 7.1. Ce se întâmplă cu munca de pe drumul greșit

În banda scurtă, la aflarea răspunsului ai apucat doar să aduci și să decodifici. Imaginează-ți acum o comparație care așteaptă mult după un număr. Dacă lași instrucțiunile mai tinere să și calculeze între timp, ai făcut **execuție speculativă**. Rezultatele au valoare provizorie. Va trebui să poți anula tot ce depinde de alegerea greșită. [Documentația predictorului BOOM](https://docs.boom-core.org/en/latest/sections/branch-prediction/backing-predictor.html) arată cum se păstrează informații pentru revenire într-un nucleu RISC-V.

Există o subtilitate fizică. Poți anula schimbarea unui registru al programului, iar o copie a unei date aduse între timp să rămână în memoria rapidă, numită **cache**. O citire ulterioară poate dura mai puțin. Timpul devine astfel o urmă observabilă a muncii anulate. În cazul [Spectre](https://www.kernel.org/doc/html/latest/admin-guide/hw-vuln/spectre.html), predicțiile greșite pot conduce temporar execuția pe o cale care lasă asemenea urme dependente de informații protejate. În cazul [Meltdown](https://meltdownattack.com/meltdown.pdf), pe procesoarele afectate, o valoare inaccesibilă programului putea influența temporar alte calcule înainte ca încălcarea permisiunilor să fie tratată. Distincția esențială este între rezultatul pe care ai voie să-l păstrezi și efectele fizice ale încercării de a-l calcula.

## 8. Cum poate termina contorul înaintea sumei

Când prima citire încă așteaptă, poți calcula liniștit \(4672+4\) și \(8-1\). Niciuna dintre adunări nu folosește valoarea citită. De ce să ții ocupat locul din fața adunătorului cu o instrucțiune care încă nu are toate datele?

Pune operațiile decodificate într-o listă de așteptare. Lângă fiecare sursă păstrează o indicație dacă valoarea este disponibilă. Când un rezultat sosește, compari numele lui cu numele așteptate de operațiile din listă. Ridici semnalul „gata” pe intrările potrivite. Un circuit de selecție poate trimite o operație pregătită la o unitate liberă chiar dacă alta mai veche încă așteaptă. Aceasta este **execuția în altă ordine**. Poți urmări circuitele de selecție într-un exemplu real de proiect deschis, [unitatea de lansare BOOM](https://docs.boom-core.org/en/latest/sections/issue-units.html).

Dacă ai și două căi de lansare cu unități potrivite, poți porni ambele `addi` în același ciclu. Nucleul capabil să pornească mai multe instrucțiuni într-un ciclu se numește **superscalar**. Cele două idei sunt independente. Ai putea lansa o singură operație, aleasă din întreaga listă, sau ai putea lansa două, obligându-le să fie următoarele în ordinea programului.

Definim IPC drept numărul de instrucțiuni încheiate pe ciclu. Cum împarți aceleași mărimi în ordine inversă, \(\mathrm{IPC}=N/C=1/\mathrm{CPI}\). La două instrucțiuni încheiate în fiecare ciclu ai \(\mathrm{IPC}=2\) și \(\mathrm{CPI}=0{,}5\). Pentru patruzeci de instrucțiuni îți trebuie cel puțin \(40/2=20\) de cicluri cu această limită de ieșire. Este o limită inferioară. Umplerea benzii, așteptările și lanțul adunărilor pot cere timp în plus.

### 8.1. Cum deosebești două valori numite x5

Privește acum primele două treceri împreună. Prima adunare vrea valoarea \(3\) din `x5`. A doua citire vrea să scrie \(5\) tot în `x5`. Dacă a doua citire termină prima, ai putea distruge valoarea de care depinde adunarea. De fapt, ce obligație ai să folosești aceeași bucată de siliciu pentru valori diferite?

Construiești mai multe registre fizice decât numele din program. Ții un tabel care spune ce registru fizic corespunde acum fiecărui nume. Operația se numește **redenumire**. În exemplu, la intrare `x6` indică P6, `x10` indică P10 și `x11` indică P11. Alegem locuri libere începând cu P32. Parcurgem instrucțiunile în ordinea programului. Pentru fiecare, întâi copiem numele fizice ale surselor, abia apoi atribuim un loc liber destinației.

| Operație | Surse deja fixate | Loc nou | Valoare când e gata |
|---|---|---|---|
| Prima citire | P10 | P32 pentru `x5` | 3 |
| Prima sumă | P6 și P32 | P33 pentru `x6` | 3 |
| Avans | P10 | P34 pentru `x10` | 4676 |
| Scădere | P11 | P35 pentru `x11` | 7 |
| Salt | P35 și zero | fără destinație | luat |
| A doua citire | P34 | P36 pentru `x5` | 5 |
| A doua sumă | P33 și P36 | P37 pentru `x6` | 8 |

A doua citire poate umple P36 oricând după ce are adresa și permisiunea de a citi. Prima sumă așteaptă în continuare P32. A dispărut conflictul creat numai de reutilizarea unui nume. A rămas o dependență adevărată între P33 și calculul lui P37. Niciun tabel de nume nu poate afla \(3+5\) fără cele două valori. Dacă ai actualiza tabelul înainte să citești sursele primei sume, ai cere lui P33 să se aștepte pe sine.

### 8.2. Cum păstrezi ordinea pe care o vede programul

Mai pune o listă, de data aceasta în ordinea strictă a instrucțiunilor aduse. Fiecare poziție ține minte dacă lucrarea s-a terminat, destinația ei, locul vechi și eventualele erori. Aceasta este memoria tampon de reordonare, numită **ROB**. La coadă adaugi instrucțiuni. Din față scoți numai un grup consecutiv de instrucțiuni gata și fără erori. Acest pas prin care rezultatul devine definitiv se numește retragere.

```text
Mai vechi                                           Mai noi
    │                                                   │
    ▼                                                   ▼
╭───────────┬───────────┬───────────┬───────────┬───────────╮
│ citire    │ sumă      │ avans     │ scădere   │ salt      │
│ așteaptă  │ așteaptă  │ gata      │ gata      │ gata      │
╰───────────┴───────────┴───────────┴───────────┴───────────╯
    ▲
    └── retragerea așteaptă aici
```

Să presupunem că prima citire semnalează că adresa este interzisă. Programul care tratează eroarea trebuie să găsească adresa și contorul de dinaintea citirii. P34 și P35 pot conține deja rezultate, dar tabelul valorilor definitive încă indică P10 și P11. Le poți recupera. Din același motiv, o scriere speculativă în memorie trebuie ținută în așteptare până când e sigur că poate deveni vizibilă.

La o predicție greșită păstrezi lucrările mai vechi și refaci corespondențele de la ramură, de exemplu dintr-o copie salvată atunci. Locurile alocate pe drumul anulat redevin disponibile. La retragerea normală a unei instrucțiuni eliberezi vechiul loc pe care l-a înlocuit, după ce cititorii mai vechi au trecut. Vezi [tabelul de redenumire](https://docs.boom-core.org/en/latest/sections/rename-stage.html) și [regulile de retragere](https://docs.boom-core.org/en/latest/sections/reorder-buffer.html) din BOOM. Am omis logica prin care se verifică dacă două adrese de memorie se referă la aceiași octeți. Pentru memorie, numele sursei poate deveni cunoscut abia după ce ALU a terminat adunarea.

## 9. Cum găsești patru octeți printre alte mii

Până acum am scris „memorie” într-o singură căsuță. Alegem pentru memoria principală a laptopului o latență de \(80\,\mathrm{ns}\) de la trimiterea cererii către ea până la primirea datelor. La ceasul nostru înseamnă \(80/0{,}25=320\) de cicluri. Dacă fiecare citire din buclă ar aștepta separat atât, chiar și un adunător instantaneu ar petrece aproape tot timpul așteptând.

Ținem deci aproape de nucleu copii ale unor porțiuni din memoria principală. Primul nivel, **L1**, este cel pe care îl întrebăm întâi. Alegem un L1 pentru date separat de cel pentru instrucțiuni. Dacă nu găsim datele, întrebăm un nivel mai mare, L2, apoi unul și mai mare, L3, înainte să ajungem la memoria principală. Am ales o ierarhie pentru calcul. Un proiect poate împărți nivelurile între nuclee în alt fel sau poate sări un nivel.

În modelul nostru, în L1 fiecare bit e păstrat într-o celulă cu reacție ca aceea din prima figură. La citire, un conductor selectează un rând de celule. Fiecare celulă selectată poate descărca puțin unul dintre două fire pregătite inițial la aceeași tensiune. Un amplificator detectează care fir a coborât și reface un zero sau un unu deplin. Alegem aceeași alimentare de \(0{,}8\,\mathrm V\) pentru această matrice. Diferența mică de la intrarea amplificatorului nu trebuie confundată cu tensiunea finală a bitului. [Unde stau datele în laptop](memorie.html) urmărește și celulele memoriei principale.

### 9.1. De ce aduci și vecinii

Dacă ai cerut adresa \(4672\), programul nostru va cere curând \(4676\). Tendința de a folosi locuri apropiate se numește **localitate spațială**. A doua oară când verifici aceeași literă, poți reciti exact aceleași adrese. Refolosirea după un timp scurt se numește **localitate temporală**. Instrucțiunile buclei au ambele proprietăți. Sunt vecine și te întorci la ele la fiecare tură.

Transferăm o bucată întreagă, numită **linie de cache**, de \(64\) de octeți. În ea încap \(64/4=16\) întregi. Liniile încep la multipli de \(64\). Cum \(4672=73\cdot64\), primul nostru întreg începe chiar la margine. Ultimul ocupă adresele \(4700\) până la \(4703\). Linia se încheie abia la \(4672+64-1=4735\). Am folosit \(8\cdot4=32\) de octeți din ea. Dacă primul întreg ar începe la \(4708\), ultimul ar începe la \(4708+28=4736\). Ar fi nevoie de încă o linie.

### 9.2. Unde poate locui linia 73

Un kibioctet, scris KiB, înseamnă \(2^{10}=1024\) octeți. Alegem \(32\,\mathrm{KiB}\) de date în L1, fără a număra biții care descriu copiile. Împărțind capacitatea \(K\) la lungimea \(L\) a unei linii, obții numărul de locuri. Ar fi costisitor să compari în paralel adresa cerută cu toate locurile. Le grupăm în **seturi**. Fiecare linie de memorie poate merge într-un singur set, dar acolo poate ocupa oricare dintre cele opt locuri, numite **căi**.

\[
K=32\cdot1024=32768,\qquad
\frac K L=\frac{32768}{64}=512,\qquad
S_{\rm set}=\frac{512}{8}=64.
\]

Cum alegi un set fără un tabel uriaș? Repartizezi liniile pe rând, de la setul zero până la ultimul, apoi o iei de la capăt. După o tură completă, numărul setului se repetă. Ca să deosebești liniile din ture diferite, păstrezi și numărul turei, numit **etichetă**. Aceasta este organizarea asociativă pe seturi din [cursul Cornell despre cache](https://www.cs.cornell.edu/courses/cs3410/2025fa/lectures/16-guidi-caches-2.pdf).

Aplici de două ori împărțirea cu rest. Pentru adresa \(A\), câtul primei împărțiri este numărul liniei \(b\), iar restul \(o\) este poziția octetului în linie. Împarți apoi \(b\) la numărul de seturi. Câtul devine eticheta \(e\), iar restul alege setul \(s\).

\[
A=L b+o,\qquad b=S_{\rm set}e+s,\qquad
\boxed{A=L(S_{\rm set}e+s)+o}.
\]

Pentru ultima citire, \(4700=64\cdot73+28\), apoi \(73=64\cdot1+9\). Deci cauți eticheta unu în setul nouă și iei octeții de la pozițiile \(28,29,30,31\). Poți reconstrui adresa exactă fără să știi în care dintre cele opt căi se găsește copia.

```svg
<svg viewBox="0 0 640 215" role="img" aria-label="Adresa 4700 împărțită în douăzeci de biți de etichetă, șase de set și șase de poziție">
<text x="320" y="24" class="centru">4700 = 0x125C</text>
<rect x="32" y="46" width="360" height="48" class="plin3"/>
<rect x="392" y="46" width="108" height="48" class="plin"/>
<rect x="500" y="46" width="108" height="48" class="plin2"/>
<text x="212" y="76" class="centru">00000000000000000001</text>
<text x="446" y="76" class="centru">001001</text>
<text x="554" y="76" class="centru">011100</text>
<text x="212" y="117" class="mic centru">etichetă 1</text>
<text x="446" y="117" class="mic centru">set 9</text>
<text x="554" y="117" class="mic centru">poziție 28</text>
<path d="M446 127V150H320V163M313 155L320 163L327 155" class="linie"/>
<text x="320" y="188" class="centru">Compari cele 8 etichete din setul ales</text>
</svg>
```

De ce nu vezi aici niciun circuit de împărțire? Cum \(64=2^6\), ultimele șase poziții pot reprezenta exact resturile de la zero la \(63\). Toate ponderile mai mari sunt multipli de \(64\). Tăind acei șase biți obții câtul. Repeți operația încă o dată și rămân \(32-6-6=20\) de biți pentru etichetă. Am folosit adrese de \(32\) de biți identice în program și la intrarea acestui cache. Într-un sistem cu traducere de adrese, sistemul de operare stabilește corespondența dintre locurile văzute de program și cele fizice. Aici presupunem traducerea deja rezolvată.

În setul ales, opt comparatoare verifică etichetele. Fiecare loc are și un bit de validitate. La pornire, o etichetă întâmplător egală nu trebuie să dea dreptul la citire. Dacă un loc valid corespunde, ai o **reușită**. Semnalul comparatorului selectează calea, iar poziția alege datele. Altfel ai o **ratare**. Aduci linia și o așezi într-un loc liber. Dacă toate sunt ocupate, alegem pentru laborator să înlocuim linia folosită cel mai demult. Dacă ea conține modificări care nu au ajuns mai departe, trebuie să le păstrezi înainte să refolosești locul.

## 10. Cât aștepți cu adevărat după memorie

Alegem timpi suplimentari, măsurați de la intrarea cererii în fiecare nivel. L1 cere patru cicluri, L2 încă douăsprezece dacă ajungi la el, L3 încă treizeci și șase, iar memoria principală încă \(320\). Presupunem că aceste costuri includ transportul aferent și că nu pornești căutarea următoare până nu afli rezultatul celei curente. Excludem așteptarea după alte cereri și scrierea liniilor modificate.

| Unde găsești datele | Cicluri cumulate | Durată |
|---|---|---|
| L1 | 4 | 1 ns |
| L2 | 4 + 12 = 16 | 4 ns |
| L3 | 16 + 36 = 52 | 13 ns |
| Memoria principală | 52 + 320 = 372 | 93 ns |

Începem cu linia absentă din toate nivelurile de date. Prima citire aduce linia, celelalte șapte o găsesc în L1. Presupunem că nimeni nu o înlocuiește între timp. Timpul mediu de acces, prescurtat AMAT în engleză, se obține adunând timpii tuturor acceselor și împărțind la numărul lor.

\[
\boxed{\overline t=\frac{93+7\cdot1}{8}=12{,}5\,\mathrm{ns}}
\]

Niciuna dintre citiri nu a durat exact atât. Dacă repeți bucla imediat și linia a rămas acolo, media următoarelor opt citiri este \(1\,\mathrm{ns}\). De aceea contează ce se afla în cache înainte să pornești măsurarea.

### 10.1. Cum combini ratele de ratare

Imaginează-ți că notezi costurile pe coloane. Toate cererile plătesc timpul \(t_1\) pentru L1. O fracție \(m_1\) dintre ele mai plătește \(t_2\). Dintre cele ajunse la L2, fracția \(m_2\) merge mai departe. Din cererile inițiale au rămas deci \(m_1m_2\). Continui identic pentru L3, cu rata locală \(m_3\) și timpul memoriei principale \(t_M\). Adunând contribuțiile pe cerere și scoțând factorii comuni obții

\[
\overline t=t_1+m_1t_2+m_1m_2t_3+m_1m_2m_3t_M
=t_1+m_1\bigl(t_2+m_2(t_3+m_3t_M)\bigr).
\]

Aici \(m_1=1/8\), iar \(m_2=m_3=1\), fiindcă unica cerere care ajunge acolo ratează. În nanosecunde regăsești \(1+(3+9+80)/8=12{,}5\). Dacă ai folosi \(1/8\) și pentru L2, ai împărți de două ori la numărul inițial de cereri. Când niciuna nu ajunge la un nivel, contribuția lui este zero și nu mai ai nevoie de o rată locală pentru el.

### 10.2. Cum schimbă ordinea citirilor timpul aceleiași sume

Extinde tabelul la o matrice pătrată cu \(1024\) de întregi pe rând. Stocăm rândurile unul după altul, de la începutul unei linii. Pentru rândul \(i\) și coloana \(j\), numerotate de la zero, sari peste \(i\) rânduri complete și încă \(j\) elemente. La latura \(D\) adresa devine \(B+4(iD+j)\).

Pe rânduri, prima citire din fiecare linie ratează și următoarele cincisprezece reușesc. Ai \(1024^2=1\,048\,576\) de citiri și \(1\,048\,576/16=65\,536\) de ratări, deci \(6{,}25\%\). Pe coloane, distanța dintre două citiri consecutive din aceeași coloană este \(4\cdot1024=4096\) octeți. Ai sărit exact \(4096/64=64\) de linii. Ajungi iar în același set, cu altă etichetă.

După opt rânduri ai umplut toate căile acelui set. Al nouălea scoate prima linie. Când revii la primul rând pentru coloana următoare, ai trecut deja prin toate celelalte rânduri. Cu regula noastră de înlocuire, fiecare acces ratează în L1. Ai putea avea multe seturi goale și totuși să ratezi la fiecare pas. Acesta e un conflict între adrese.

Ca să izolezi efectul, poți reduce ierarhia la L1 și o penalizare fixă suplimentară de \(80\,\mathrm{ns}\) pentru fiecare ratare. În acest model media devine \(1+0{,}0625\cdot80=6\,\mathrm{ns}\) pe rânduri și \(1+1\cdot80=81\,\mathrm{ns}\) pe coloane. Cu L2 și L3 active ai nevoie și de ratele lor. Aceste medii descriu accesul individual. Dacă pornești mai multe citiri simultan, timpii lor se pot suprapune.

Încearcă latura 1024 în ambele direcții, apoi schimb-o la 1025 și verifică ce se întâmplă când pasul crește cu un singur întreg.

[[DEMO:cache]]

### 10.3. Înapoi la ciclurile buclei

Revenim la toate nivelurile și la cele opt valori. Păstrăm banda simplă, în ordine, cu o singură cerere de date în lucru. Lăsăm instrucțiunea în MEM până vine răspunsul și ținem în loc ce vine din urmă. Presupunem instrucțiunile disponibile fără opriri, predicția de mai sus și trecere directă. Prima citire intră în MEM în ciclul patru. Dacă găsește date în L1, ocupă ciclurile patru până la șapte inclusiv. Adunarea intră în EX abia în ciclul opt, față de ciclul cinci din desenul cu memorie de un ciclu.

Fiecare citire care durează patru cicluri adaugă astfel trei cicluri la timpul calculat deja cu o bulă. Pentru prima citire rece adaugi și \(372-4=368\) de cicluri peste accesul L1. Celelalte șapte nu mai plătesc acest supliment. Până la ieșirea ultimului salt avem

\[
C_{\rm cald}=52+8(4-1)=76,\qquad
C_{\rm rece}=76+368=444.
\]

În timp, obții \(19\,\mathrm{ns}\) și respectiv \(111\,\mathrm{ns}\). Pentru bucla rece, \(\mathrm{CPI}=444/40=11{,}1\). Dacă atribui buclei și revenirea de la predicția greșită, bugetul devine \(446\) de cicluri, adică \(111{,}5\,\mathrm{ns}\). Nu mai adăuga încă o dată media acceselor. Cele opt așteptări sunt deja în aceste numere.

## 11. Cine mai poate lucra la aceeași literă

Deschide din nou desenul laptopului. Pe cipul nostru alegem patru nuclee, fiecare cu propriile registre, propriul L1 și propriul L2. Împart un L3 și comunică printr-o rețea de legături interne. Un **controler de memorie** primește cererile care trebuie să ajungă la cipurile memoriei principale, le ordonează și generează semnalele cerute de acestea. Mai punem pe cip un procesor grafic, prescurtat GPU, pentru operații asupra imaginii, și circuite de legătură cu dispozitivele externe. Un exemplu comercial de integrare a nucleelor, graficii și interfețelor pe același cip este [sistemul descris de Apple](https://www.apple.com/newsroom/2020/11/apple-unleashes-m1/). Desenul nostru arată legăturile logice ale laptopului imaginar. Ariile nu reprezintă suprafețe măsurate.

```svg
<svg viewBox="0 0 640 290" role="img" aria-label="Patru nuclee cu memorii locale, legate de memoria comună, grafică și controlere">
<rect x="14" y="12" width="612" height="233" class="ajutor"/>
<rect x="30" y="28" width="130" height="62" class="plin"/>
<rect x="180" y="28" width="130" height="62" class="plin"/>
<rect x="330" y="28" width="130" height="62" class="plin"/>
<rect x="480" y="28" width="130" height="62" class="plin"/>
<text x="95" y="52" class="centru">Nucleu 0</text>
<text x="245" y="52" class="centru">Nucleu 1</text>
<text x="395" y="52" class="centru">Nucleu 2</text>
<text x="545" y="52" class="centru">Nucleu 3</text>
<text x="95" y="76" class="mic centru">L1 și L2</text>
<text x="245" y="76" class="mic centru">L1 și L2</text>
<text x="395" y="76" class="mic centru">L1 și L2</text>
<text x="545" y="76" class="mic centru">L1 și L2</text>
<path d="M95 90V111M245 90V111M395 90V111M545 90V111" class="linie"/>
<rect x="30" y="111" width="580" height="38" class="plin3"/>
<text x="320" y="136" class="centru">Rețea internă</text>
<path d="M95 149V176M245 149V176M395 149V176M545 149V176" class="linie"/>
<rect x="30" y="176" width="130" height="50" class="plin2"/>
<rect x="180" y="176" width="130" height="50" class="plin2"/>
<rect x="330" y="176" width="130" height="50" class="plin2"/>
<rect x="480" y="176" width="130" height="50" class="plin2"/>
<text x="95" y="207" class="centru">L3 comun</text>
<text x="245" y="207" class="centru">GPU</text>
<text x="395" y="197" class="mic centru">Controler de</text>
<text x="395" y="215" class="mic centru">memorie</text>
<text x="545" y="207" class="centru">Interfețe</text>
<path d="M395 226V259M545 226V259" class="linie2"/>
<text x="395" y="278" class="mic centru">Memorie</text>
<text x="545" y="278" class="mic centru">Dispozitive</text>
</svg>
```

Un **fir de execuție** este o succesiune de pași cu propria poziție în program și propriile valori de lucru. Imaginează-ți că un fir al editorului primește tastele, iar altul pregătește afișarea. Ele pot vedea același document în memorie, deși fiecare are propria sumă temporară în registre. [Descrierea firelor POSIX](https://man7.org/linux/man-pages/man7/pthreads.7.html) distinge resursele comune de cele individuale. Sistemul de operare poate salva starea unui fir și o poate încărca pe a altuia. Astfel, mai multe fire pot înainta pe rând și pe un singur nucleu. Pe două nuclee pot lucra efectiv în același timp.

### 11.1. Cum ajunge o modificare la celălalt nucleu

Alege o linie separată pentru textul editorului. Înainte de inserare, octetul rezervat literei conține zero. Ambele nuclee vor dori să-l citească. Dacă unul îl schimbă în \(65\) doar în copia sa, celălalt ar putea continua să vadă zero. Avem nevoie de **coerență**, adică de reguli prin care toate nucleele să respecte aceeași ordine a modificărilor aceleiași locații.

Folosim o versiune simplificată a protocolului [MESI, descris în simulatorul gem5](https://www.gem5.org/documentation/general_docs/ruby/MESI_Two_Level/). Fiecare copie privată a unei linii are o stare. **M**, modificată, înseamnă că ai singura copie privată validă, iar nivelul de dedesubt poate fi în urmă. **E**, exclusivă, înseamnă că ai singura copie privată și ea este curată, egală cu cea de dedesubt. **S**, partajată, permite copii curate și la alții. **I**, invalidă, interzice folosirea copiei.

| Eveniment în ordine | Nucleul 0 | Nucleul 1 | Ce circulă pe legături |
|---|---|---|---|
| Înainte de citiri | I | I | Nicio copie privată |
| Primul citește zero | E | I | Linia și dreptul exclusiv |
| Al doilea citește zero | S | S | O copie și cererea de partajare |
| Primul vrea să scrie | S | I | Cerere de invalidare și confirmare |
| Primul a primit dreptul și scrie A | M | I | Valoarea locală devine 65 |
| Al doilea cere litera | S | S | Datele actualizate ajung și la nivelul comun |

În rândul cu invalidarea am fotografiat doar ce copii mai pot fi citite cât timp confirmarea circulă. Circuitul real are și stări temporare pentru cererile în curs. Înainte să scrie, primul așteaptă dreptul exclusiv. Dacă ar fi avut deja E, putea trece direct în M. La ultima citire, sistemul trebuie să țină seama de proprietarul copiei modificate. O citire oarbă a copiei vechi ar întoarce zero.

Pentru patru stări stabile ajung doi biți, deoarece \(2^2=4\). La \(512\) locuri ai avea \(512\cdot2=1024\) biți, adică \(128\) de octeți numai pentru aceste stări. Starea I poate îndeplini rolul bitului de validitate discutat anterior. Mesajele sunt și ele șiruri de biți. Pe legăturile interne ale modelului, circuitele de ieșire încarcă și descarcă fire pentru a transmite tipul cererii, adresa liniei și, când e nevoie, datele.

Dacă două fire schimbă octeți diferiți din aceeași linie, tot pot pierde timpul trimițându-și dreptul asupra liniei. Fenomenul se numește **partajare falsă**. Invers, coerența unui singur octet nu îți garantează că întregul document e gata. Pentru a publica împreună textul și lungimea lui, alegem o încuietoare software. Scriitorul o ia, modifică ambele date și o eliberează. Cititorul ia aceeași încuietoare înainte de a citi. Astfel nu intră la jumătatea actualizării.

### 11.2. Mai multe numere sub aceeași comandă

Poți împărți și munca dintr-un singur nucleu. Pregătește două grupuri de câte patru întregi și trimite aceeași comandă de adunare către patru adunătoare. Fiecare lucrează pe poziția sa, numită bandă de date. Aceasta este ideea **SIMD**, o singură instrucțiune aplicată mai multor date. Pentru patru întregi de câte \(32\) de biți ai nevoie de \(4\cdot32=128\) de biți pe grup. Adăugăm această posibilitate modelului de bază. [Extensia vectorială RISC-V](https://docs.riscv.org/reference/isa/unpriv/v-st-ext) descrie operații pe grupuri de lungime configurabilă și operații care combină elementele într-un rezultat.

```text
Grupul întâi      3     5     7     9
Grupul al doilea 11    13     8     9
                  │     │     │     │
Sume pe poziții  14    18    15    18
                  └──┬──┘     └──┬──┘
                    32          33
                     └────┬──────┘
                         65
```

Ai reorganizat suma într-un arbore. La fiecare nivel înjumătățești numărul de rezultate până rămâne unul. Din opt obții patru, apoi două, apoi unul. Sunt \(4+2+1=7\) adunări utile în trei niveluri dependente, deoarece \(2^3=8\). În bucla inițială făceai și adunarea primului termen cu zero. Cele trei niveluri nu îți promit trei cicluri. Trebuie încă să aduci grupurile și să muți valorile între poziții. Regruparea păstrează suma exactă aici, fiindcă lucrăm cu întregi mici. La calcule în care rotunjești după fiecare pas, ordinea poate schimba rezultatul.

## 12. De ce nu dublăm pur și simplu ceasul

Revino la firul pe care scrii un bit. Două conductoare separate de un izolator pot păstra sarcini opuse. Mărimea care spune câtă sarcină \(Q\) trebuie să aduci pentru o tensiune \(U\) se numește **capacitate** \(C_e\). Prin definiție, \(C_e=Q/U\), deci \(Q=C_eU\). Unitatea este faradul. Alegem pentru un nod de probă \(2\) femtofarazi, adică \(2\cdot10^{-15}\,\mathrm F\). La \(0{,}8\,\mathrm V\) trebuie să aduci \(1{,}6\cdot10^{-15}\) coulombi, unitatea sarcinii electrice.

Dacă vrei să faci asta în \(20\,\mathrm{ps}\), curentul mediu în acel interval trebuie să fie

\[
I=\frac{Q}{\Delta t}
=\frac{1{,}6\cdot10^{-15}}{20\cdot10^{-12}}\,\mathrm A
=80\cdot10^{-6}\,\mathrm A=80\,\mathrm{\mu A}.
\]

Acesta este curentul mediu al unei singure încărcări ipotetice. Când bitul rămâne stabil, nu trebuie să-i aduci din nou aceeași sarcină la fiecare front.

### 12.1. De unde vine pătratul tensiunii

Un volt înseamnă un joule de energie pentru fiecare coulomb transportat între două potențiale. Sursa la tensiune constantă \(U\) livrează energia \(E=UQ\). Înlocuiești sarcina și găsești \(E=C_eU^2\). Un factor \(U\) vine din cantitatea de sarcină cerută, celălalt din energia plătită pentru fiecare unitate de sarcină.

Unde se duce energia? În timpul încărcării ideale printr-o rezistență, tensiunea pe capacitate crește proporțional cu sarcina deja depusă, de la zero până la \(U\). Pentru porții egale de sarcină, media acestor tensiuni este \(U/2\). De aceea rămâne stocată energia \(QU/2\). Cealaltă jumătate se pierde sub formă de căldură pe traseul de încărcare. La descărcarea obișnuită pierzi și energia stocată. Pentru o urcare urmată de o coborâre, întregul \(C_eU^2\) devine căldură.

Într-un ciclu unele fire urcă, altele rămân pe loc. Adunăm capacitățile firelor care trec de la zero la unu și facem media pe ciclu. Numim suma medie \(C_{\rm activ}\). Înmulțind energia pe ciclu cu numărul de cicluri pe secundă obținem puterea din comutări, în wați, adică jouli pe secundă. Este [modelul de putere dinamică pentru circuite CMOS](https://www.cse.psu.edu/~kxc104/class/cmpen411/09s/lec/C411L13LowPower.pdf).

\[
\boxed{P_{\rm din}=C_{\rm activ}U^2f}
\]

Alegem pentru partea activă a cipului \(C_{\rm activ}=5\,\mathrm{nF}=5\cdot10^{-9}\,\mathrm F\). La frecvența buclei obții \(5\cdot10^{-9}\cdot0{,}8^2\cdot4\cdot10^9=12{,}8\,\mathrm W\). Curentul mediu corespunzător din alimentare este \(P/U=16\,\mathrm A\). Multe căi mici trag curent în paralel. Rezultatul privește alimentarea internă la tensiune joasă. Pentru curentul din baterie trebuie să ții seama și de transformarea tensiunii, explicată în [Curentul din laptop](energie.html).

La \(5\,\mathrm{GHz}\) perioada ar fi \(200\,\mathrm{ps}\). Drumul nostru de \(250\,\mathrm{ps}\) ar întârzia cu \(50\,\mathrm{ps}\). Să presupunem că reproiectezi circuitul și că pentru ritmul nou ai nevoie de \(0{,}9\,\mathrm V\), cu aceeași capacitate activă. Obții \(5\cdot0{,}9^2\cdot5=20{,}25\,\mathrm W\). Frecvența crește cu \(25\%\), iar puterea dinamică cu aproximativ \(58{,}2\%\). În plus există curenți de pierdere chiar și în repaus și curent în timpul comutării când ambele căi ale unei porți conduc puțin.

Căldura trebuie evacuată printr-o suprafață finită. Controlul frecvenței ține seama de limitele de putere și temperatură, după cum arată [documentația Linux despre reglarea performanței](https://docs.kernel.org/admin-guide/pm/cpufreq.html). Mai observă ceva. Memoria de \(80\,\mathrm{ns}\) ar costa acum \(400\) de cicluri. Ceasul mai rapid al nucleului nu i-a scurtat așteptarea în secunde.

### 12.2. Cât câștigi din patru nuclee

Aplică aceeași întrebare unei versiuni mai mari a verificării editorului. Alegem ipotetic ca fracția \(p=0{,}8\) din timpul inițial să poată fi împărțită perfect între nuclee. Restul trebuie executat în ordine. Dacă timpul inițial este \(t_1\), partea care rămâne neschimbată durează \((1-p)t_1\), iar partea împărțită între \(r\) nuclee durează \(pt_1/r\). Câștigul este raportul timpului vechi la cel nou. Simplifici prin \(t_1\) și obții [legea lui Amdahl](https://cvw.cac.cornell.edu/parallel/efficiency/amdahls-law).

\[
\boxed{\frac{t_1}{t_r}=\frac{1}{(1-p)+p/r}}
=\frac{1}{0{,}2+0{,}8/4}=2{,}5.
\]

Oricâte nuclee ai adăuga, nu poți coborî sub fracția \(0{,}2\) rămasă în ordine. Limita câștigului este \(1/0{,}2=5\). Am ținut fixă munca și am ignorat costul împărțirii ei. Pentru numai opt numere, pregătirea firelor și comunicarea sumelor pot costa mai mult decât adunările economisite.

## 13. De la contactul tastei până la fișier

Mai avem de legat începutul de sfârșit. Ce îl face pe procesor să lase programul la care lucra și să ia în seamă tastatura? În laptopul nostru, controlerul de intrare păstrează evenimentul și trimite o cerere unui circuit care distribuie anunțurile către nuclee. Cererea poate fi reprezentată printr-un nivel logic sau printr-un mesaj. Alegem un semnal intern care urcă de la zero la \(0{,}8\,\mathrm V\) și rămâne activ până la confirmare. El spune că există ceva de preluat. Pentru a afla ce tastă este, trebuie citite datele evenimentului.

O **întrerupere** este transferul controlului către un program de tratare a unui asemenea eveniment extern. Dacă întreruperea e permisă, nucleul alege o graniță între instrucțiuni, păstrează adresa de reluare și informația despre cauză, apoi schimbă PC spre codul de tratare. Pe mașina cu ROB poți lăsa definitive instrucțiunile dinaintea graniței și abandona lucrările provizorii de după ea. Programul de tratare salvează registrele pe care le-ar strica. Altfel ar putea înlocui suma \(56\) exact înainte de ultima adunare.

În [arhitectura privilegiată RISC-V](https://docs.riscv.org/reference/isa/priv/machine.html) găsești registrele pentru cauză și reluare. [Tratarea întreruperilor în Linux](https://www.kernel.org/doc/html/latest/core-api/genericirq.html) arată și rolul confirmării către controler. În exemplul nostru, sistemul preia evenimentul, îl pune într-o coadă și face posibilă reluarea firului care aștepta intrare. Editorul va primi caracterul după interpretarea tastei și a lui Shift. Nu trebuie să desenezi litera în programul care confirmă întreruperea.

### 13.1. Ultima trecere, apoi două destinații

Reia verificarea de laborator. La începutul ultimei treceri ai \(56\) în `x6`, \(4700\) în `x10` și unu în `x11`. În setul nouă găsești eticheta unu. Din poziția \(28\) începe cuvântul `09 00 00 00`. Trecerea directă duce valoarea nouă la ALU. Transportul înaintează până la poziția șase și suma devine \(65\). Avansul pregătește \(4704\), contorul devine zero, iar saltul prezis spre \(4096\) este corectat spre \(4116\).

Alegem ca instrucțiunea de după buclă să compare suma cu registrul care păstrează caracterul primit. Poți compara doi întregi aplicând SAU exclusiv între biții corespunzători, apoi SAU peste toate rezultatele. Dacă diferă măcar o poziție, iese unu. Aici \(65\oplus65=0\). Editorul acceptă octetul primit și o instrucțiune de scriere a unui octet, `sb` în RV32I, îl pune la adresa rezervată textului. Dacă ai fi citit din greșeală numai prima valoare de opt ori, \(24\) ar fi diferit de \(65\) și testul ar fi semnalat eroarea.

Pentru **afișare**, programul alege din font forma literei, numită glif. În laptopul ales, procesorul grafic primește comenzi și date despre formă, calculează cât din fiecare pixel este acoperit și depune culorile într-o zonă de memorie pentru imagine. Controlerul de afișare citește imaginea și trimite datele spre panou. [Documentația subsistemului grafic Linux](https://www.kernel.org/doc/html/latest/gpu/drm-kms.html) descrie legătura dintre memoria imaginii și ieșirea de afișare. Alegem un panou cu cristale lichide. Circuitele lui stabilesc tensiuni pe electrozi în funcție de intensitățile cerute. [Cum se face un pixel](pixeli.html) explică transformarea tensiunii în lumină vizibilă.

Pentru **salvare**, alegem un fișier nou care conține doar A în UTF-8, fără marcaj de început sau sfârșit de rând. Conținutul are un octet. Sistemul de fișiere poate grupa această schimbare cu alte date și cu informații despre fișier. În model, controlerul SSD preia blocurile din memorie printr-un transfer direct, numit [DMA](https://docs.kernel.org/core-api/dma-api-howto.html). Procesorul pregătește descrierea transferului. Controlerul unității decide unde pune datele și comandă programarea celulelor de stocare, în care sarcina păstrată schimbă pragul electric detectat la citire.

Faptul că aplicația a predat octetul sistemului de operare nu garantează că poți tăia alimentarea. Pentru a cere păstrarea datelor, pe Linux există [operația de sincronizare a fișierului](https://man7.org/linux/man-pages/man2/fsync.2.html) și [comenzi pentru golirea memoriilor temporare ale unității](https://docs.kernel.org/block/writeback_cache_control.html). Pentru un fișier nou poate fi necesară și sincronizarea directorului. Interfețele ecranului și SSD-ului au propriile circuite electrice. Nu am presupus că refolosesc nivelurile de tensiune din nucleu.

```text
Contact închis       3,3 V prin 3300 Ω ──► 1 mA
                                          │
                                          ▼
Tastă și Shift ──► eveniment ──► editor primește 01000001
                                          │
                ╭─────────────────────────┘
                ▼
Verificare la 4 GHz, cu L1 de date inițial gol
                │
                ├── 4672…4703 ──► linia 73, set 9, eticheta 1
                ├── 1 acces de 93 ns și 7 de 1 ns
                ├── 40 de instrucțiuni, 444 cicluri până la salt
                ▼
       56 + 9 = 65 ──► egalitate ──► octetul 0x41 în text
                                          │
                              ╭───────────┴───────────╮
                              ▼                       ▼
                       glif și pixeli           fișier de 1 octet
                              ▼                       ▼
                            ecran                    SSD
```

Cele \(111\,\mathrm{ns}\) măsoară doar bucla rece până la ieșirea ultimului salt. Citirea tastaturii, așteptarea firului, comparația de după buclă, afișarea și salvarea au propriile durate. Nu le poți deduce din frecvența nucleului.

### 13.2. Formulele pe care le poți reconstrui

| Ce urmărești | Relația | În exemplu |
|---|---|---|
| Curent prin rezistență | \(I=U/R\) | \(1\,\mathrm{mA}\) |
| Valoarea biților \(b_i\) | \(\sum_i b_i2^i\) | \(64+1=65\) |
| Alegeri pe \(k\) fire | \(2^k\) | 32 registre |
| Întreg cu semn, bit superior unu | \(v_{\rm brut}-2^k\) | \(4095-4096=-1\) |
| Adunare pe o poziție | \(a+b+c=s+2t\) | transport de valoare 2 |
| Perioadă și întârzieri | \(T=1/f\ge t_{\rm necesar}\) | \(250\,\mathrm{ps}\) |
| Adresă de element | \(B+4i\) | \(4700\) la \(i=7\) |
| Următoarea instrucțiune | \(PC+4\) sau \(PC+d\) | \(4116\) sau \(4096\) |
| Bandă simplă cu penalizări distincte | \(N+k-1+S+pG\) | 54 cu revenirea |
| Cost și debit | \(\mathrm{CPI}=C/N,\ \mathrm{IPC}=N/C\) | \(444/40\) și \(40/444\) |
| Timp de execuție | \(C/f\) | \(111\,\mathrm{ns}\) |
| Contor saturat | \(\min(3,q+1)\) sau \(\max(0,q-1)\) | \(3\to2\) la ieșire |
| Număr de seturi la \(w\) căi | \(K/(Lw)\) | 64 |
| Adresă din câmpuri | \(L(S_{\rm set}e+s)+o\) | \(64(64+9)+28\) |
| Matrice pe rânduri | \(B+4(iD+j)\) | pas vertical 4096 |
| Acces mediu | \(t_1+m_1(t_2+m_2(t_3+m_3t_M))\) | \(12{,}5\,\mathrm{ns}\) |
| Niveluri de înjumătățire | \(2^h=n\) pentru \(n\) putere a lui doi | \(h=3\) |
| Sarcină și curent mediu | \(Q=C_eU,\ I=Q/\Delta t\) | \(80\,\mathrm{\mu A}\) |
| Energie din sursă și energie stocată | \(C_eU^2,\ C_eU^2/2\) | jumătate rămâne la încărcare |
| Putere din comutări | \(C_{\rm activ}U^2f\) | \(12{,}8\,\mathrm W\) |
| Accelerare ideală | \(1/(1-p+p/r)\) | de \(2{,}5\) ori |

Gândește-te la o tipografie. Pe biletul de comandă scrie A. Un lucrător caută forma potrivită, altul pregătește hârtia, altul imprimă. Pot pregăti mai multe comenzi deodată, dar cel care imprimă trebuie să primească forma potrivită pentru foaia lui. Dacă schimbă fontul, pe bilet rămâne același A. În laptop poți urmări acum separat biletul, lucrările și rezultatul. **În fișier găsești codul literei, pe ecran vezi desenul ei, iar în procesor poți explica ce fire au făcut ca pașii să se lege în ordinea corectă.**
