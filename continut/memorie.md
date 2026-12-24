# Unde stau datele în laptop

## 1. Stingi laptopul. Unde a rămas litera A?

În atelier, deschizi un editor de text ca să notezi rezultatele probelor cu robotul. Ții apăsat Shift și lovești tasta A. Pe foaia albă apare litera. Continui să scrii, salvezi fișierul sub numele `probe.txt`, închizi laptopul complet și îl lași peste noapte. Dimineața îl pornești, deschizi fișierul și găsești același A la început.

**Ce anume a rămas în laptop cât a fost oprit și cum știe el de unde să înceapă ca să-ți dea litera înapoi?**

Poți face o primă experiență fără să desfaci nimic. Mărește textul până când A umple fereastra. Salvează același text simplu. Deschide-l într-un editor cu altă formă de litere. Vârful lui A poate fi acum rotunjit, iar bara orizontală poate sta mai sus. Fișierul a rămas identic. Undeva, înainte de desen, laptopul trebuie să fi păstrat o alegere abstractă, „vreau litera mare A”.

Urmărește bifurcația din mijlocul desenului. Cele două drumuri pot fi parcurse la momente foarte diferite.

```text
             degetul închide un contact
                         │
                         ▼
           cipul tastaturii anunță tasta
                         │
                         ▼
         sistemul interpretează Shift și A
                         │
                         ▼
            editorul ține textul în lucru
                         │
            ╭────────────┴────────────╮
            ▼                         ▼
     alegi cum se vede          alegi să salvezi
            │                         │
            ▼                         ▼
     desenul literei            numere în ordine
            │                         │
            ▼                         ▼
     puncte luminoase           fișier cu un nume
                                      │
                                      ▼
                            sarcini electrice izolate
```

### 1.1. Ce poate afla un fir de metal

Alegem un laptop imaginar și o tastatură simplă. Prin **tensiune** înțelegi o diferență de energie electrică pe unitatea de sarcină. O măsori în volți, prescurtat V, între două puncte. Alegem un conductor comun drept reper de zero volți. **Curentul** îți spune câtă sarcină traversează o secțiune de fir într-o secundă. Îl măsori în amperi, A. Când apare după o valoare de curent, A e numele unității.

În tastatura noastră, firele sunt așezate în rânduri și coloane. Sub fiecare tastă, un contact poate lega un rând de o coloană. Cipul care supraveghează tastatura aduce pe rând câte un fir de rând la zero și citește coloanele. Presupunem că celelalte rânduri sunt deconectate și urmărim doar contactul literei în momentul testării rândului ei.

```text
        3,3 V
          │
     rezistență de 10 000 Ω
          │
          ●────────────► intrarea cipului
          │
       contact
          │
     rând la 0 V
```

Rezistența limitează curentul. Unitatea ei este ohmul, scris Ω. Cu tasta ridicată, intrarea ia un curent atât de mic încât îl aproximăm cu zero. Aproape toată coloana se află la 3,3 V. Cu tasta apăsată, capătul de jos al rezistenței ajunge aproape de zero. Pentru un rezistor, raportul dintre tensiunea de la capete și curent este constant. Îl numim rezistență, deci din \(R=U/I\) scoți curentul înmulțind cu \(I\) și împărțind la \(R\).

\[
I=\frac{U}{R}=\frac{3{,}3}{10\,000}\ \mathrm A
=0{,}00033\ \mathrm A=0{,}33\ \mathrm{mA}.
\]

Un miliamper este a mia parte dintr-un amper. Ai acum o explicație pentru piesa de pe fir. Ea ține coloana sus când contactul e liber și limitează curentul când îl închizi. Dacă ai lega direct alimentarea la rândul de zero volți, ai crea un scurtcircuit. Dacă ai scoate de tot legătura spre alimentare, tensiunea coloanei libere ar putea depinde de zgomotul electric din jur. Vezi și [Electricitate, magnetism și lumină](electricitate.html).

### 1.2. Unde apare sensul

Cipul reține ce contact s-a schimbat. Programul care coordonează laptopul, numit **sistem de operare**, primește un eveniment de tastatură. Din tasta detectată, starea lui Shift și aranjamentul de tastatură ales, sistemul poate produce caracterul A. Schimbă aranjamentul și aceeași poziție fizică poate da alt caracter. [Documentația despre intrarea de la tastatură](https://learn.microsoft.com/en-us/windows/win32/learnwin32/keyboard-input) separă explicit evenimentele de tastă de mesajele care conțin text.

Editorul primește caracterul. Pentru afișare, un program caută desenul potrivit în colecția de forme numită font și stabilește ce parte din fiecare punct al ecranului acoperă conturul. Cipul grafic poate ajuta la compunerea imaginii. Mai departe, circuitele ecranului comandă lumina fiecărui punct, cum vezi în [Cum se face un pixel](pixeli.html). Noi rămânem la bifurcație. Ca să păstrezi alegerea făcută, ai nevoie de o convenție pe care s-o înțeleagă și editorul de mâine.

## 2. Cum încape o literă într-un număr

Pe firul coloanei ai deosebit două situații. Un circuit poate conveni să numească una dintre ele 0 și cealaltă 1. O alegere între două posibilități se numește **bit**. În exemplul tastaturii, tensiunea joasă indica apăsarea. Într-o memorie putem alege tensiunea înaltă pentru bitul 1. Sensul îl stabilește circuitul care citește.

Cu un bit poți alege între două litere. Pune încă un bit la stânga. Pentru fiecare șir vechi ai acum o copie care începe cu 0 și una care începe cu 1. Numărul posibilităților se dublează la fiecare pas. După \(n\) pași ai înmulțit de \(n\) ori cu doi, deci ai \(2^n\) șiruri. Grupăm opt biți într-un **octet**. Obținem \(2^8=256\) șiruri, de la numărul 0 la numărul 255 inclusiv.

### 2.1. De ce scriem 01000001

În scrierea zecimală, după ce folosești toate cifrele unei poziții, treci la poziția din stânga. Acolo o unitate valorează zece din cele vechi. În scrierea binară ai numai cifrele 0 și 1. Următoarea valoare după 1 se scrie 10, adică o pereche și zero unități. Pozițiile valorează, de la dreapta spre stânga, o unitate, o pereche, o pereche de perechi și tot așa.

Convenția ASCII atribuie literei A numărul 65. Unicode îi păstrează valoarea și atribuie numere și caracterelor altor sisteme de scriere. Găsești A în [tabelul Unicode pentru alfabetul latin de bază](https://www.unicode.org/Public/UCD/latest/charts/nameslist/0000/). Ca să descompui 65, alegi cea mai mare putere a lui doi care încape în el. Iei 64, rămâne 1. Pui un 1 la unități și completezi locurile nefolosite cu zerouri.

```svg
<svg viewBox="0 0 640 158" role="img" aria-label="Pozițiile octetului A și contribuțiile de 64 și 1">
<rect class="plin2" x="104" y="46" width="72" height="48"/>
<rect class="plin2" x="536" y="46" width="72" height="48"/>
<path class="linie" d="M32 46H608V94H32Z M104 46V94 M176 46V94 M248 46V94 M320 46V94 M392 46V94 M464 46V94 M536 46V94"/>
<g class="centru">
<text x="68" y="30">128</text><text x="140" y="30">64</text><text x="212" y="30">32</text><text x="284" y="30">16</text><text x="356" y="30">8</text><text x="428" y="30">4</text><text x="500" y="30">2</text><text x="572" y="30">1</text>
<text x="68" y="76">0</text><text x="140" y="76">1</text><text x="212" y="76">0</text><text x="284" y="76">0</text><text x="356" y="76">0</text><text x="428" y="76">0</text><text x="500" y="76">0</text><text x="572" y="76">1</text>
<text x="356" y="144">64 + 1 = 65</text>
</g>
<path class="linie2" d="M140 98V114H572V98 M356 114V124"/>
</svg>
```

Dacă numerotezi locurile de la dreapta începând cu zero și numești cifra de pe locul \(i\) prin \(b_i\), fiecare loc contribuie cu \(b_i\cdot 2^i\). Aduni contribuțiile.

\[
N=b_7\cdot128+b_6\cdot64+\ldots+b_1\cdot2+b_0
=\boxed{64+1=65}.
\]

Pentru a scrie mai scurt, grupezi câte patru biți. Ai \(2^4=16\) valori pe grup. În baza șaisprezece, numită **hexazecimală**, după 9 urmează cifrele A, B, C, D, E, F cu valorile de la 10 la 15. Grupurile noastre sunt 0100 și 0001, adică 4 și 1. Scriem `41` în hexazecimal, fiindcă \(4\cdot16+1=65\). Notația Unicode pentru acest număr de caracter, numit **punct de cod**, este U+0041.

### 2.2. Ce se întâmplă când treci de alfabetul englezesc

Trebuie să stabilim și cum așezăm numerele Unicode în octeți. Alegem UTF-8. [Regulile din RFC 3629](https://www.rfc-editor.org/rfc/rfc3629.html#section-3) lasă caracterele ASCII într-un singur octet început cu 0. Pentru celelalte, începutul primului octet anunță lungimea, iar fiecare continuare începe cu 10. Litera x din schemă reprezintă un loc disponibil pentru număr.

```text
0xxxxxxx
110xxxxx 10xxxxxx
1110xxxx 10xxxxxx 10xxxxxx
11110xxx 10xxxxxx 10xxxxxx 10xxxxxx
```

Alegi cea mai scurtă formă permisă pentru valoarea ta. Un singur octet oferă șapte locuri, deci valori până la \(2^7-1=127\). A rămâne `01000001`. Pentru [ă](https://www.unicode.org/Public/UCD/latest/charts/nameslist/0100/) ai U+0103, adică \(1\cdot16^2+3=259\). Încape în cele \(5+6=11\) locuri ale formei următoare. Ca să separi ultimele șase cifre binare, împarți la \(2^6=64\). Câtul dă partea de sus, restul dă partea de jos.

\[
259=4\cdot64+3.
\]

Scrii 4 pe cinci locuri, `00100`, și 3 pe șase, `000011`. Lipești prefixele și obții `11000100 10000011`, adică `C4 83`. La întoarcere scoți prefixele și lipești cifrele utile. Dacă pierzi al doilea octet, primul anunță o continuare pe care nu o mai ai. Un cititor strict semnalează eroarea.

Pentru [🙂](https://www.unicode.org/Public/UCD/latest/charts/nameslist/1f600/) ai U+1F642. Dezvolți numărul după poziții.

\[
1\cdot65\,536+15\cdot4\,096+6\cdot256+4\cdot16+2=128\,578.
\]

Forma cu trei octeți are \(4+6+6=16\) locuri, insuficiente. Împarți repetat la 64 și citești resturile de jos în sus, după ultimul cât.

```text
128578 = 2009 × 64 + 2
  2009 =   31 × 64 + 25
    31 =    0 × 64 + 31

     000    011111    011001    000010
11110000  10011111  10011001  10000010
      F0        9F        99        82
```

Încearcă întâi „Aă”, apoi adaugă 🙂 și urmărește câte grupuri noi apar pentru fiecare caracter.

[[DEMO:litera]]

În fișierul nostru, primul rând începe cu aceste trei caractere. Ele ocupă \(1+2+4=7\) octeți. Adăugăm exact 9 993 de octeți de observații ASCII, inclusiv trecerile la rând nou. Alegem text simplu fără marcaj introductiv. Rezultă \(7+9\,993=10\,000\) octeți, adică **10 kB** în convenția zecimală. Primul octet este chiar cel căutat. La poziția următoare începe ă, dar două poziții mai încolo te afli încă în ă dacă numeri de la A. De aici încolo vom număra pozițiile în octeți, începând cu zero.

## 3. Ce înțelege procesorul din aceiași biți

Pune degetul pe `C4`, primul octet din ă. Ca număr obișnuit, fără semn, el valorează \(12\cdot16+4=196\). Imaginează-ți acum că, în loc de text, un senzor al robotului trimite aceeași configurație de biți drept corecție de poziție. Corecția poate fi negativă. Cum faci adunătorul din procesor să lucreze și cu ea?

### 3.1. O roată care se închide după 256 de pași

Desenează toate valorile unui octet pe o roată. În registrul procesorului, adică într-un mic grup de circuite care păstrează operanzii unui calcul, rezervăm doar opt poziții pentru rezultat. Când aduni 1 la `11111111`, fiecare poziție trimite un transport spre stânga. Obții `1 00000000`. Primul 1 cade în afara celor opt locuri. În ele a rămas zero.

```text
        sensul adunării ───────────►

    253      254      255       0       1       2
     ●────────●────────●────────●───────●───────●
    −3       −2       −1        0       1       2
```

Cauți o valoare care, adunată cu 60, să dea zero în registru. Poți ținti primul tur complet, deci \(60+x=256\). Rezultă \(x=256-60=196\). Exact octetul nostru! Dacă îl aduni la 65, obții \(65+196=261\), din care după un tur rămân \(261-256=5\). Același rezultat ca la \(65-60=5\).

Această convenție se numește **complement față de doi**. Păstrezi jumătatea de jos pentru zero și numere pozitive. În jumătatea de sus scazi un tur din valoarea citită fără semn. Pentru \(n\) biți turul are \(2^n\) poziții, iar jumătatea lui se află la \(2^{n-1}\). Dacă \(u\) e valoarea fără semn, interpretarea cu semn este

\[
s=\begin{cases}
u,&u<2^{n-1},\\
u-2^n,&u\ge 2^{n-1}.
\end{cases}
\]

Pentru opt biți obții intervalul de la \(128-256=-128\) până la \(128-1=127\). Bitul din stânga îți spune în ce jumătate ești. Încearcă \(127+1\). Rezultatul matematic e 128, dar configurația rezultată în registrul nostru se citește drept −128. Ai depășit intervalul. Dacă programul comandă un motor, contează enorm dacă verifici depășirea înainte de a trimite comanda. Într-un limbaj de programare, regulile pentru depășire pot diferi de comportamentul acestui registru idealizat.

### 3.2. Unde pui capătul mic

Editorul mai are de păstrat o informație, lungimea de 10 000 de octeți. Pentru exercițiu îi rezervăm doi octeți separați de text. Numim **adresă** numărul locului din memorie la care poți cere un octet. La două adrese consecutive putem pune în oricare ordine partea mare și partea mică a lungimii. Fiecare octet mic poate lua 256 de valori, deci o unitate în octetul mare valorează 256 de unități mici.

\[
10\,000=39\cdot256+16=9\,984+16.
\]

În hexazecimal, \(39=2\cdot16+7\) se scrie `27`, iar 16 se scrie `10`. Citește tabelul de la adresa mai mică la cea mai mare.

| Convenție | Adresa inițială | Adresa următoare |
|---|---|---|
| Little-endian, partea mică întâi | `10` | `27` |
| Big-endian, partea mare întâi | `27` | `10` |

Dacă scrii după primul rând și citești după al doilea, obții \(16\cdot256+39=4\,135\). Cititorul s-ar opri cu \(10\,000-4\,135=5\,865\) de octeți prea devreme. Poți reproduce ambele interpretări cu [operațiile pentru întregi și octeți din Python](https://docs.python.org/3/library/stdtypes.html#int.from_bytes).

Ordinea aceasta privește bucățile unui singur număr împărțit pe mai mulți octeți. Textul UTF-8 are deja o ordine stabilită. Pe ambele calculatoare, imediat după `41` vin `C4 83`. Cei doi octeți ai lungimii din exercițiu aparțin evidenței editorului. Dacă i-ai pune în fața textului, ai schimba fișierul și A n-ar mai fi la adresa de început.

## 4. De ce găsești aceeași literă în mai multe locuri

În timp ce scrii, editorul are nevoie de text pentru desen, pentru deplasarea cursorului și pentru corecturi. Dacă, la fiecare clipire a cursorului, ar aștepta citirea întregului fișier din dispozitivul de stocare, ar repeta inutil multă muncă. Uită-te la ce faci tu când verifici o formulă. Ții minte numărul tocmai calculat, ai foaia deschisă pe masă și lași restul caietelor în dulap.

În laptop, procesorul execută instrucțiunile editorului. În apropierea circuitelor de calcul are registrele și câteva memorii rapide, numite **cache**, care rețin copii ale unor porțiuni folosite recent. Dincolo de ele se află memoria principală cu acces direct la adrese, RAM. Dispozitivul de stocare cu cipuri care păstrează datele fără alimentare se numește SSD. [Cursul MIT despre ierarhia memoriei](https://ocw.mit.edu/courses/6-004-computation-structures-spring-2017/pages/c14/c14s1/) dezvoltă motivul pentru care merită să combini memorii de mărimi și viteze diferite.

### 4.1. Două întrebări diferite despre viteză

Prima întrebare este cât aștepți până începe să vină răspunsul. Numim durata **latență**. Următoarea este câți octeți pot veni în fiecare secundă după ce transferul a început. Aceasta este **lățimea de bandă** exprimată ca debit de date. Pentru primul octet te apasă latența. Pentru un șir lung contează tot mai mult debitul.

Alegem următoarele valori rotunde pentru un exercițiu de calcul. Sunt ipoteze despre accesul la fiecare nivel luat separat, fără coadă de cereri. Capacitățile se referă la partea pe care o urmărim, de exemplu memoria de date a unui singur nucleu la primul nivel. O nanosecundă, ns, este a miliarda parte dintr-o secundă. O microsecundă, µs, cuprinde 1 000 ns.

| Loc | Capacitate aleasă | Latență aleasă |
|---|---:|---:|
| Registre urmărite | 256 B | 0,5 ns |
| Cache L1 | 32 KiB | 1 ns |
| Cache L2 | 1 MiB | 4 ns |
| Cache L3 comun | 16 MiB | 15 ns |
| RAM, acces complet prin procesor | 16 GiB | 80 ns |
| SSD, citire mică | 512 GB | 100 µs |

B înseamnă octet. Zece dublări dau \(2^{10}=1\,024\), deci un kibioctet, KiB. Încă zece dublări dau un mebioctet, \(1\ \mathrm{MiB}=1\,024^2\ \mathrm B\), iar alte zece dau un gibioctet, \(1\ \mathrm{GiB}=1\,024^3\ \mathrm B\). În schimb, GB folosește un miliard de octeți. În tabelul nostru SSD-ul ar începe să răspundă după \(100\cdot1\,000/80=1\,250\) durate de acces complet la RAM.

### 4.2. Cât câștigi dacă aduci și vecinii

Presupunem că editorul a construit pentru salvare un șir continuu de octeți UTF-8. În alegerea noastră, memoria cache mută porțiuni de 64 de octeți, numite **linii**. Începem chiar la marginea unei linii. Pentru a afla linia unui octet cu poziția \(p\), scoți grupe întregi de 64 și păstrezi restul. Dacă \(q\) e numărul grupei și \(r\) locul din grupă, atunci \(p=64q+r\), cu \(0\le r<64\).

A este la \(p=0\). Ultimul octet este la \(p=9\,999=156\cdot64+15\). Folosim liniile de la 0 la 156, deci 157 de linii. Ultima conține 16 octeți de text. Dacă ai rotunji în jos împărțirea lungimii, tocmai aceștia ar lipsi.

Imaginează-ți o parcurgere în care, la început, fiecare linie lipsește din L1. Prima cerere din fiecare grupă așteaptă 1 ns pentru verificare și încă 80 ns pentru aducere. Celelalte găsesc linia. Sărim peste nivelurile intermediare și facem cererile pe rând. Pentru timpul mediu împarți suma duratelor la numărul de cereri.

\[
\overline t=\frac{10\,000\cdot1+157\cdot80}{10\,000}\ \mathrm{ns}
=\boxed{2{,}256\ \mathrm{ns}}.
\]

Ai plătit aducerea vecinilor o dată și i-ai folosit imediat. Această tendință se numește **localitate spațială**. Dacă sari de fiecare dată într-o zonă îndepărtată, poți plăti cei 81 ns pentru fiecare octet. În procesorul real, cererile se pot suprapune, iar circuitele pot anticipa următoarea linie. Calculul izolează numai câștigul obținut din vecinătate.


## 5. Cum ții un bit pe loc cât timp scrii

Alege ultimul bit din dreapta al lui A. Este 1. Procesorul tocmai l-a calculat și are nevoie de aceleași fire pentru altă operație. Dacă firul pe care se află acum 1 va coborî la zero, ce anume poate continua să spună 1?

### 5.1. Două circuite care se confirmă reciproc

Începem cu un **tranzistor**, o piesă în care tensiunea aplicată unui electrod numit poartă controlează cât de ușor trece curentul între alte două contacte. Între ele se poate forma o cale conductoare numită canal. Pentru primul desen îl tratăm ca pe un întrerupător comandat electric. În realitate, curentul variază treptat și chiar când piesa e blocată poate trece un curent mic. Vezi [De la nisip la procesor](semiconductori.html).

Alege pentru cache o alimentare de 0,9 V. Un **inversor** primește o tensiune apropiată de zero și scoate aproape 0,9 V sau primește aproape 0,9 V și scoate aproape zero. Îl construiești cu două tranzistoare complementare comandate de aceeași intrare. La intrare joasă conduce cel care leagă ieșirea de alimentare. La intrare înaltă conduce cel care o leagă de reperul de zero.

Leagă acum ieșirea fiecărui inversor la intrarea celuilalt. Urmărește săgețile pornind de la punctul din stânga.

```svg
<svg viewBox="0 0 640 210" role="img" aria-label="Două inversoare legate în buclă păstrează tensiuni opuse">
<path class="linie" d="M130 105V55H270 M330 55H510V155H370 M310 155H130V105"/>
<path class="linie2" d="M270 31V79L318 55Z M370 131V179L322 155Z"/>
<circle class="linie2" cx="324" cy="55" r="6"/><circle class="linie2" cx="316" cy="155" r="6"/>
<path class="linie" d="M210 49L220 55L210 61 M430 149L420 155L430 161"/>
<circle class="plin" cx="130" cy="105" r="5"/><circle class="plin" cx="510" cy="105" r="5"/>
<g class="centru"><text x="74" y="110">0,9 V</text><text x="561" y="110">0 V</text>
<text x="298" y="21" class="mic">primul inversor</text><text x="344" y="202" class="mic">al doilea inversor</text>
<text x="320" y="110">1 devine 0, apoi 0 devine 1</text></g>
</svg>
```

Scrie \(x\) pentru bitul din stânga și \(y\) pentru cel din dreapta. Inversarea cifrei binare se scrie \(1-x\), fiindcă din 1 scazi fie zero, fie unu. Primul circuit impune \(y=1-x\), al doilea impune \(x=1-y\). Încearcă \(x=1\). Obții \(y=0\), apoi \(x=1\). Încearcă și \(x=0\). Obții perechea inversă, la fel de consecventă.

De ce rezistă la o mică perturbație? Dacă tensiunea din stânga coboară puțin, primul inversor încă recunoaște o intrare înaltă. Ieșirea lui rămâne joasă, iar al doilea trage punctul din stânga înapoi spre alimentare. Energia pentru corecție vine de la sursă. Ecuațiile cu cifre îți arată stările posibile. Ca să demonstrezi stabilitatea electrică ar trebui să urmărești curenții ambelor inversoare pentru tensiuni intermediare. Am păstrat aici doar comportarea din jurul capetelor.

### 5.2. Cum schimbi o stare atât de încăpățânată

Mai pui câte un tranzistor de acces la fiecare punct. Le comanzi împreună dintr-un fir care selectează celula. Pentru scriere, circuitele de la capetele a două fire de date impun tensiuni opuse. Deschizi accesul și lași circuitul de scriere suficient de puternic să răstoarne starea veche. Închizi accesul. Bucla întreține singură starea nouă.

Pentru citire pregătești ambele fire la tensiune înaltă și deschizi scurt accesul. Prin partea care păstrează zero începe să se descarce unul dintre fire. Un circuit compară firele și observă care a coborât primul. Tranzistoarele sunt dimensionate astfel încât citirea să lase bucla în starea inițială. Dacă ai cupla prea puternic firul încărcat la punctul jos, ai putea scrie fără să vrei.

Ai folosit \(2\cdot2+2=6\) tranzistoare pentru un bit. Pentru cei \(64\cdot8=512\) biți ai unei linii ai deja \(512\cdot6=3\,072\) tranzistoare, înainte să pui circuitele care aleg linia sau rețin ce adresă îi corespunde. Aceasta este o realizare a memoriei **SRAM**, adică RAM statică. Cât timp are alimentare, poate păstra starea fără să revii periodic s-o rescrii. [Notele despre circuite secvențiale de la MIT](https://computationstructures.org/notes/sequential_logic/notes.html) prezintă celulele statice și alternativa folosită pentru memoria principală.

Închide laptopul complet și lasă alimentarea să dispară. Ambele puncte își pierd tensiunile. La repornire, micile diferențe dintre piese pot favoriza una dintre stări, dar nimic din această construcție nu garantează că vei primi starea de ieri. Pentru moment ne mai preocupă spațiul. Cât de puține piese poți folosi dacă accepți să îngrijești periodic bitul?

## 6. Cum citești o sarcină atât de mică încât citirea o schimbă

În cipul de memorie principală înlocuiești bucla cu un **condensator**. Imaginează-ți două suprafețe conductoare separate de un izolator. Muți sarcină de pe una pe cealaltă prin circuitul exterior. Între ele apare o tensiune. La geometrie fixă și cu un izolator pe care îl presupunem liniar, dublarea sarcinii dublează câmpul electric și tensiunea. Raportul dintre sarcina \(Q\) de pe placa urmărită și tensiunea \(U\) este constant. Îl numim capacitate electrică \(C\).

\[
C=\frac{Q}{U}\quad\Longrightarrow\quad Q=CU.
\]

Sarcina se măsoară în coulombi, C după o valoare numerică. Un farad, F, înseamnă un coulomb pe volt. Prefixul femto înseamnă \(10^{-15}\), deci când înmulțești femtofarazi cu volți obții direct femtocoulombi. Alegem \(C_c=10\ \mathrm{fF}\) pentru celulă. Cu placa de referință la zero în modelul nostru, bitul 1 înseamnă \(10\cdot1{,}1=11\ \mathrm{fC}\), iar bitul 0 înseamnă \(10\cdot0=0\ \mathrm{fC}\).

### 6.1. Un tranzistor și un condensator

Construcția se prescurtează **1T1C**. Pe desen, firul orizontal, numit **linie de cuvânt**, comandă poarta tranzistorului. Firul vertical, **linia de bit**, face legătura cu circuitul de citire. Spațiul dintre poartă și canal arată că prin poartă comanzi trecerea, fără să amesteci sarcina firului de comandă cu cea măsurată.

```svg
<svg viewBox="0 0 640 284" role="img" aria-label="Celulă DRAM conectată printr-un tranzistor la linia de bit cu propria capacitate">
<text x="24" y="24">linie de cuvânt</text>
<path class="linie2" d="M24 39H586 M326 39V90 M291 90H361"/>
<path class="linie" d="M190 70V222 M190 101H291 M361 101H480V155 M443 155H517 M443 165H517 M480 165V198 M461 198H499"/>
<path class="linie punctat" d="M291 101H361"/>
<path class="ajutor" d="M190 127H89V155 M61 155H117 M61 165H117 M89 165V198 M70 198H108"/>
<circle class="plin" cx="190" cy="101" r="4"/><circle class="plin" cx="190" cy="127" r="4"/>
<text x="208" y="79" class="mic">poartă</text><text x="326" y="127" class="centru">canal</text>
<text x="24" y="88">linie de bit</text><text x="89" y="224" class="centru">90 fF</text>
<text x="480" y="224" class="centru">celulă de 10 fF</text>
<rect class="fond" x="115" y="222" width="150" height="46"/><rect class="linie" x="115" y="222" width="150" height="46"/>
<text x="190" y="251" class="centru">comparator</text>
<path class="linie2" d="M265 245H339"/><text x="351" y="251">reper de 0,55 V</text>
</svg>
```

Când tranzistorul e blocat, placa rămâne aproape izolată. Pentru scrierea lui 1, circuitul coloanei ține linia la 1,1 V și cel al rândului ridică poarta suficient ca să permită încărcarea. Curentul scade pe măsură ce tensiunile se apropie. Închizi accesul. Am presupus un comutator ideal în conducție. Într-un cip, tensiunea de comandă trebuie aleasă ținând seama de câtă tensiune îi trebuie tranzistorului pentru a conduce.

Problema apare la citire. Firul lung trece pe lângă alte conductoare separate de izolatori. Tocmai ai descris încă un condensator! Îi atribuim capacitatea \(C_b=90\ \mathrm{fF}\), reprezentată separat în stânga. Înainte de citire, un circuit aduce firul la jumătatea alimentării, \(U_b=1{,}1/2=0{,}55\ \mathrm V\), apoi îl deconectează de la sursa care l-a pregătit. Această pregătire se numește **preîncărcare**. Dacă sursa ar rămâne legată rigid, ar ține firul la aceeași tensiune indiferent de bit.

### 6.2. Unde se duc cei 11 femtocoulombi

Deschizi tranzistorul. Celula are tensiunea \(U_c\), iar firul pornește la \(U_b\). Pentru o clipă trece curent între ele. În model ne oprim când nu mai există diferență de tensiune între punctele legate. Numim tensiunea comună \(U_f\). Neglijăm pierderile de sarcină către exterior și aportul porții. Tot ce pleacă dintr-o parte ajunge în cealaltă.

\[
C_cU_c+C_bU_b=C_cU_f+C_bU_f=(C_c+C_b)U_f.
\]

Împarți la capacitatea totală. Pentru ultimul bit al lui A găsești

\[
U_f=\frac{C_cU_c+C_bU_b}{C_c+C_b}
=\frac{11+90\cdot0{,}55}{10+90}
=\frac{60{,}5}{100}=\boxed{0{,}605\ \mathrm V}.
\]

Verifică balanța sarcinilor. Firul avea \(90\cdot0{,}55=49{,}5\ \mathrm{fC}\) și are acum \(90\cdot0{,}605=54{,}45\ \mathrm{fC}\). A primit \(4{,}95\ \mathrm{fC}\). În celulă au rămas \(10\cdot0{,}605=6{,}05\ \mathrm{fC}\). Adună ce a rămas cu ce a plecat și regăsești 11. Energia electrică stocată se poate micșora, fiindcă trecerea curentului încălzește canalul. Am conservat sarcina.

Pentru bitul vecin, zero, numărătorul devine \(0+49{,}5\). Obții \(0{,}495\ \mathrm V\). Ca să vezi ce trebuie să distingă circuitul, scazi reperul din fracție. Termenii cu \(C_bU_b\) se anulează.

\[
\Delta U=U_f-U_b=\frac{C_c}{C_c+C_b}(U_c-U_b)
=\frac{10}{100}(\pm0{,}55)\ \mathrm V
=\boxed{\pm55\ \mathrm{mV}}.
\]

Un milivolt e a mia parte dintr-un volt. Firul a primit doar o zecime din abaterea inițială. Dacă îl faci mai lung și îi crești capacitatea, numitorul crește și semnalul se micșorează. Iată un motiv electric pentru a împărți memoria în regiuni cu fire locale.

### 6.3. Cine pune bitul la loc

Un **amplificator de citire** compară linia cu o a doua linie rămasă la reper. În interior poți recunoaște ideea inversoarelor în buclă. O parte pornește puțin mai sus, împinge cealaltă parte în jos și astfel primește la rândul ei o comandă mai puternică în sus. Alimentarea asigură energia. Pentru bitul nostru, 0,605 V urcă spre 1,1 V. Celula e încă legată și se încarcă din nou. Pentru zero, 0,495 V coboară spre zero și celula se descarcă.

Citirea simplă e **distructivă**. Dacă ai întrerupe legătura la 0,605 V, apoi ai repeta citirea cu firul pregătit din nou, semnalul ar fi numai \(0{,}1\cdot(0{,}605-0{,}55)=0{,}0055\ \mathrm V\), adică 5,5 mV. De aceea refacerea face parte din operație. [Studiul despre păstrarea datelor în DRAM](https://www.pdl.cmu.edu/PDL-FTP/NVM/dram-retention_isca13.pdf) descrie activarea, refacerea și variația timpului de păstrare între celule.

Chiar și lăsată în pace, celula pierde treptat informație prin curenți de scurgere. Dacă un 1 a coborât la 0,66 V, semnalul disponibil e \(0{,}1\cdot(0{,}66-0{,}55)=0{,}011\ \mathrm V\), adică 11 mV. La reper a dispărut. Înainte ca zgomotul sau dezechilibrul amplificatorului să poată decide în locul celulei, circuitele revin periodic și refac stările. Operația se numește **reîmprospătare**. De aici numele de RAM dinamică, **DRAM**. După oprirea alimentării dispar și aceste intervenții.

Poți estima cât timp ai la dispoziție dacă alegi un curent de scurgere. Presupune că pierzi constant 0,1 pA, unde un picoamper înseamnă \(10^{-12}\) amperi. Cât ar dura coborârea de la 1,1 la 0,66 V? Din \(Q=CU\), sarcina pierdută este \(10\cdot(1{,}1-0{,}66)=4{,}4\ \mathrm{fC}\). Curentul fiind sarcină pe timp, împarți pierderea la curent.

\[
t=\frac{C_c(U_i-U_f)}{I}
=\frac{4{,}4\cdot10^{-15}}{0{,}1\cdot10^{-12}}\ \mathrm s
=44\ \mathrm{ms}.
\]

O milisecundă, ms, este a mia parte dintr-o secundă. Dacă ai dubla scurgerea, ai ajunge la același prag în 22 ms. Într-un cip, scurgerea depinde inclusiv de temperatură și poate varia în timp. Cele 44 ms descriu ipoteza aleasă, fără să stabilească intervalul de reîmprospătare al unui modul real.

## 7. De ce aceeași memorie răspunde când repede, când încet

Pe desenul celulei prelungește linia de cuvânt spre dreapta. Leagă la ea porțile multor celule, fiecare cu propria coloană. Când ridici tensiunea firului comun, toate aceste celule își împart simultan sarcina cu liniile lor. La capetele coloanelor, amplificatoarele refac și păstrează împreună un **rând** întreg. Dacă vrei doar A, urmează să alegi din acel rând coloanele potrivite.

```svg
<svg viewBox="0 0 640 276" role="img" aria-label="O bancă simplificată cu un rând activ și o coloană selectată pentru ieșire">
<rect class="plin2" x="146" y="88" width="374" height="32"/>
<rect class="plin3" x="370" y="30" width="30" height="176"/>
<path class="ajutor" d="M146 54H520 M146 154H520 M185 30V184 M235 30V184 M285 30V184 M335 30V184 M435 30V184 M485 30V184"/>
<path class="linie2" d="M146 104H520"/>
<path class="linie" d="M385 30V184"/>
<g class="plin"><circle cx="185" cy="104" r="6"/><circle cx="235" cy="104" r="6"/><circle cx="285" cy="104" r="6"/><circle cx="335" cy="104" r="6"/><circle cx="385" cy="104" r="6"/><circle cx="435" cy="104" r="6"/><circle cx="485" cy="104" r="6"/></g>
<text x="20" y="109">rând activ</text><text x="385" y="19" class="centru">coloana aleasă</text>
<rect class="fond" x="146" y="184" width="374" height="40"/><rect class="linie" x="146" y="184" width="374" height="40"/>
<text x="333" y="210" class="centru">rând păstrat în amplificatoare</text>
<path class="linie" d="M385 224V257H471 M462 251L471 257L462 263"/><text x="484" y="262">spre ieșire</text>
</svg>
```

O regiune cu propria posibilitate de a ține un rând deschis se numește **bancă** în modelul nostru. Cipul are mai multe bănci. În procesor există un circuit numit **controler de memorie**. El transformă adresa cerută în alegeri de canal, grup de cipuri, bancă, rând și coloană. Canalul este legătura prin care circulă comenzile și datele. Împărțirea exactă a adreselor depinde de proiectant. Vom fixa direct destinațiile, ca să separăm efectul ordinii cererilor.

### 7.1. Trei așteptări pe care le poți vedea în desen

Pornești cu liniile preîncărcate. Controlerul trimite comanda de activare a rândului. Mai întâi trebuie să apară și să crească acei 55 mV. Intervalul minim dintre activare și comanda de acces la coloană se notează \(t_{\mathrm{RCD}}\). După comanda de citire a coloanei, trece încă un interval până apar primele date la ieșire. Este latența de coloană, **CL**, pe care o exprimăm aici în timp.

Dacă ai nevoie de alt rând din aceeași bancă, apare un obstacol fizic. Amplificatoarele încă țin liniile la tensiunile vechi. Dacă ai deschide direct noile celule, semnalele mici s-ar pierde. Trebuie să termini refacerea, să izolezi celulele și să aduci liniile din nou la reper. De la comanda de preîncărcare până când poți activa alt rând aștepți \(t_{\mathrm{RP}}\). Vezi [descrierea comenzilor și a timpilor DRAM](https://arxiv.org/pdf/2507.05556).

Presupunem că fiecare interval durează 14 ns și că, la fiecare cerere, orice restricție anterioară asupra închiderii rândului a expirat. Cerem începutul textului, apoi o porțiune vecină din același rând, apoi o porțiune din alt rând al aceleiași bănci. Numărăm până la primele date ale fiecărei cereri.

| Ce găsești | Operații în ordine | Timp |
|---|---|---:|
| Bancă pregătită, fără rând deschis | activare, citire | \(14+14=28\) ns |
| Rândul dorit e deschis | citire | \(14\) ns |
| Alt rând e deschis | preîncărcare, activare, citire | \(14+14+14=42\) ns |

Citește de două ori din același rând, apoi schimbă rândul în aceeași bancă și încearcă să obții în ordine 28, 14 și 42 ns.

[[DEMO:dram]]

Adunate, așteptările dau \(28+14+42=84\ \mathrm{ns}\) pentru cele trei cereri. Cei 80 ns din tabelul ierarhiei erau o ipoteză pentru o singură cerere văzută de procesor. Aici ai cronometrat numai o parte din drum. Mai există așteptarea în controler, drumul semnalelor, transferul restului liniei și întoarcerea spre nucleu. Pe de altă parte, în timp ce o bancă își pregătește rândul, alta poate avea deja date gata de trimis.

### 7.2. Cât încape pe firele modulului

Un semnal periodic de sincronizare, numit ceas, urcă și coboară o dată pe perioadă. La DDR, prescurtare pentru transfer cu rată dublă, poți transfera date pe ambele fronturi ale semnalului de sincronizare a datelor. Alegem un modul DDR5-5600 cu două subcanale independente de câte 32 de biți utili, conform organizării descrise în [prezentarea DDR5 de la Kingston](https://www.kingston.com/en/blog/pc-performance/ddr-memory-generation-differences). Cifra 5600 dă deja milioane de transferuri pe secundă pe fiecare fir de date. Ritmul corespunzător de cicluri este \(5\,600/2=2\,800\) milioane pe secundă.

La receptor, un circuit compară fiecare tensiune de date cu un reper la momentul indicat de semnalul de sincronizare. Cei 55 mV au rămas în interiorul matricei. La ieșire, alte tranzistoare încarcă și descarcă firele către procesor. Nivelurile măsurate la pini depind de circuitul de ieșire și de rezistențele de pe traseu. Nu poți deduce aceste tensiuni din capacitatea celulei.

Pe un subcanal primești \(32/8=4\) octeți la un transfer. Dacă ambele lucrează continuu, împreună livrează 8. Pentru debitul \(D\) înmulțești numărul de transferuri pe secundă \(f\) cu lățimea utilă \(w\) în biți și împarți la opt.

\[
D=f\frac{w}{8}=5\,600\cdot10^6\frac{64}{8}
=\boxed{44{,}8\ \mathrm{GB/s}}.
\]

Un singur subcanal ar da 22,4 GB/s. O a doua înmulțire cu doi pentru DDR ar număra fiecare front de două ori. Dacă ai încă un canal complet, cu propriile fire, debitele se pot aduna numai cât timp ambele au ce transmite.

Cele 157 de linii ocupă \(157\cdot64=10\,048\) octeți. Prin ultima trec și \(10\,048-10\,000=48\) de octeți din afara textului. Pentru o singură trecere ideală prin legătura agregată, împarți cantitatea la debit, așa cum împarți distanța la viteză.

\[
t=\frac{10\,048}{44{,}8\cdot10^9}\ \mathrm s
\approx 224{,}286\ \mathrm{ns}.
\]

Acest timp măsoară ocuparea ideală a firelor. Poți avea pauze pentru reîmprospătare, pentru schimbarea sensului între citire și scriere sau pentru deschiderea rândurilor. Acum poți explica de ce o memorie cu debit mare poate totuși să te facă să aștepți după o singură adresă necunoscută până în ultimul moment.

## 8. Cum afli care bit s-a schimbat fără să păstrezi încă un A

Să presupunem că un circuit a decis greșit la citire. Primești opt cifre binare perfect plauzibile. Din simpla lor privire nu poți ști ce ai scris. Toate cele 256 de combinații sunt permise pentru un octet oarecare. Ca să recunoști greșeli, trebuie să lași intenționat unele combinații nefolosite.

Ia prima jumătate a literei, 0100. Adaugă un bit ales astfel încât numărul total de cifre 1 să fie par. Ai deja un singur 1, deci adaugi 1. Aceasta este **paritatea pară**. Schimbă orice cifră și totalul devine impar. Știi că s-a stricat ceva, dar toate locurile produc același răspuns. Schimbă două cifre și totalul redevine par.

### 8.1. De câte întrebări ai nevoie?

Vrem să corectăm o singură cifră greșită, inclusiv atunci când greșeala lovește chiar un bit de verificare. Dacă pui \(r\) verificări lângă cei patru biți, ai \(4+r\) poziții posibile ale erorii. Mai rezervi un răspuns pentru „totul e în regulă”. Fiecare verificare spune da sau nu, deci împreună pot da cel mult \(2^r\) răspunsuri.

\[
2^r\ge 4+r+1.
\]

Cu două verificări ai patru răspunsuri pentru șapte situații. Cu trei ai opt răspunsuri pentru opt situații. Încă trebuie să arăți că poți folosi fiecare răspuns exact o dată. Numerotează locurile de la 1 la 7, de data aceasta de la stânga la dreapta. Scrie sub ele numerele lor binare. În fiecare verificare include exact locurile care au 1 pe o anumită linie a numerelor binare.

| Poziția | 1 | 2 | 3 | 4 | 5 | 6 | 7 |
|---|---:|---:|---:|---:|---:|---:|---:|
| Cifra de greutate 4 | 0 | 0 | 0 | 1 | 1 | 1 | 1 |
| Cifra de greutate 2 | 0 | 1 | 1 | 0 | 0 | 1 | 1 |
| Cifra de greutate 1 | 1 | 0 | 1 | 0 | 1 | 0 | 1 |
| Ce așezi | \(p_1\) | \(p_2\) | 0 | \(p_4\) | 1 | 0 | 0 |

Locurile 1, 2 și 4 apar fiecare într-o singură verificare. Tocmai de aceea le-ai rezervat. Poți regla fiecare paritate fără să strici celelalte două. La locurile 1, 3, 5, 7 găsești deja un 1 printre date, deci \(p_1=1\). La 2, 3, 6, 7 toate datele sunt zero, deci \(p_2=0\). La 4, 5, 6, 7 ai un 1, deci \(p_4=1\). Citești pe orizontală **1001100**.

### 8.2. Cum devine răspunsul o adresă

Inversează cifra de pe locul 6. Primești 1001110. Verificarea de greutate 4 găsește trei cifre 1, cea de greutate 2 găsește una, iar cea de greutate 1 găsește două. Scrie 1 pentru eșec și 0 pentru succes. Șirul rezultatelor, numit **sindrom**, este 110.

\[
s=4\cdot1+2\cdot1+1\cdot0=\boxed{6}.
\]

Funcționează pentru orice poziție deoarece schimbarea unui bit răstoarnă exact paritățile în care apare. Coloana lui din tabel era chiar adresa sa. Îl inversezi la loc și extragi pozițiile 3, 5, 6, 7. Ai recuperat 0100. Pentru jumătatea 0001, ultimul 1 apare în toate verificările. Pui toate cele trei parități pe 1 și obții 1101001. La citire reunești jumătățile și ai din nou A.

Acesta este [codul Hamming cu șapte poziții pentru patru date](https://www.cs.princeton.edu/courses/archive/spring18/cos463/lectures/L08-error-control.pdf). Caută-i limita chiar în tabel. Dacă se inversează locurile 3 și 6, verificarea de greutate 2 le vede pe amândouă și rămâne pară. Celelalte două eșuează. Obții \(4+1=5\), iar o corecție oarbă ar strica și locul 5. O paritate suplimentară peste întregul cuvânt îți permite să deosebești o eroare simplă de una dublă, dacă presupui cel mult două erori.

În cipuri, porți logice combină tensiunile care reprezintă biții. O operație utilă este „sau exclusiv”, cu rezultat 1 când intrările diferă. Aplicată succesiv, își schimbă rezultatul la fiecare 1 întâlnit, deci calculează exact paritatea. Un circuit de corecție din cip poate proteja datele din interiorul lui. O eroare apărută pe fire după acea verificare ar necesita protecție care să acopere și drumul. Exercițiul arată principiul. Nu presupunem că modulul nostru transmite aceste șapte poziții sau că le vei găsi printre octeții fișierului.

## 9. Ce rămâne în cip după ce scoți alimentarea

Până acum am ținut un tranzistor închis ca să păstrăm sarcină pe un condensator. Tot am avut pierderi. Încearcă altă construcție. În interiorul tranzistorului, între poarta de comandă și canal, pune un loc de păstrare a sarcinii înconjurat de izolator. Nu îi da niciun fir de ieșire. Cum mai citești ceva de acolo? Observi din exterior cât de greu îți este să deschizi canalul.

### 9.1. Cum cântărești electric sarcina fără s-o scoți

Fixează o mică diferență de tensiune între capetele canalului. Ridică treptat tensiunea pe poarta de comandă. La început măsori foarte puțin curent. Pe măsură ce câmpul porții atrage purtători de sarcină în canal, curentul crește. Alegi un curent de probă și notezi tensiunea porții la care îl atingi. În acest experiment ea definește **tensiunea de prag**, \(U_T\).

În tranzistorul ales, electronii păstrați între poartă și canal au sarcină negativă și se opun efectului porții pozitive. Cu mai mulți electroni captivi trebuie să ridici mai mult tensiunea porții ca să obții același curent. Ai transformat o cantitate greu de atins într-o diferență pe care o poți măsura la borne.

```svg
<svg viewBox="0 0 640 264" role="img" aria-label="Secțiune printr-o celulă flash cu sarcină izolată între poarta de comandă și canal">
<path class="linie" d="M320 10V37"/>
<rect class="plin2" x="146" y="37" width="348" height="37"/>
<rect class="fond" x="146" y="74" width="348" height="104"/>
<rect class="plin3" x="162" y="105" width="316" height="40"/>
<path class="linie" d="M146 37H494V178H146Z M146 74H494 M162 105H478V145H162Z"/>
<rect class="plin" x="57" y="178" width="89" height="39"/><rect class="plin" x="494" y="178" width="89" height="39"/>
<path class="linie2" d="M146 198H494 M480 191L494 198L480 205"/>
<g class="centru"><text x="320" y="62">poartă de comandă</text>
<text x="320" y="96" class="mic">izolator</text>
<text x="320" y="131">−   −   −   sarcină   −   −   −</text>
<text x="320" y="168" class="mic">izolator de tunel</text>
<text x="320" y="225">canal conductor</text><text x="101" y="244">contact</text><text x="538" y="244">contact</text></g>
</svg>
```

Într-o celulă cu **poartă flotantă**, regiunea din mijloc este o insulă conductoare izolată. Flotantă înseamnă că niciun conductor exterior nu îi fixează direct tensiunea. Într-o celulă cu **capcane de sarcină**, materialul izolator însuși oferă locuri în care electronii pot rămâne localizați. Desenul e o secțiune simplificată pentru ambele idei. Găsești mecanismul porții în [studiul despre păstrarea datelor în flash](https://istc-cc.cmu.edu/publications/papers/2015/flash-memory-data-retention_hpca15.pdf) și un exemplu de strat cu capcane în [descrierea Kioxia](https://www.kioxia.com/en-jp/rd/technology/topics/topics-95.html).

### 9.2. Dacă e izolat, cum intră electronii?

Un electron întâlnește în izolator o barieră de energie. În fizica cuantică descrii posibilitatea de a-l găsi într-un loc printr-o amplitudine. În barieră, amplitudinea poate scădea foarte repede fără să ajungă exact la zero la marginea opusă. Există deci o probabilitate de traversare, numită **efect tunel**. Pentru deducerea probabilității ar trebui să rezolvăm ecuația care descrie electronul în bariera respectivă, pas pe care îl lăsăm pentru [Fizica cuantică](cuantica.html).

Cipul flash produce intern impulsuri de tensiune. Câmpul puternic înclină bariera de energie și micșorează porțiunea pe care electronul trebuie să o traverseze prin tunel. Trece un curent mic prin izolator, suficient să schimbe sarcina păstrată. Această scriere controlată se numește **programare**. Circuitele aplică un impuls, verifică pragul și repetă pentru celulele care încă n-au ajuns unde trebuie. La ștergere, alte tensiuni modifică sarcina în sensul revenirii spre starea inițială. [Prezentarea mecanismelor flash](https://courses.ece.ucsb.edu/ECE122/122_F15Banerjee/Slides/Lecture%2016.pdf) explică rolul câmpului electric.

După impuls, câmpul care a făcut trecerea ușoară dispare. Fără alimentare, sarcina poate rămâne captivă foarte mult timp. Niciun circuit nu trebuie să măsoare pragul peste noapte. Abia dimineața, când revine curentul, cipul poate măsura din nou efectul ei. Izolația imperfectă și uzura fac posibilă deplasarea pragului în timp. Tocmai de aceea următoarea întrebare este cât loc lași între valori.

### 9.3. Câte cifre poți încredința unui singur prag

Imaginează-ți o riglă de tensiuni de la 0 la 4 V. Aceste limite sunt alese pentru desen, fără legătură cu tensiunile de programare ale unui produs. Dacă vrei \(b\) biți într-o celulă, ai nevoie de \(2^b\) regiuni. Împarți lățimea \(W\) a riglei în părți egale. Între două regiuni vecine pui un reper de decizie, deci ai cu unul mai puține repere decât regiuni.

| Denumire uzuală | Biți pe celulă | Regiuni | Repere | Lățime \(W/2^b\) |
|---|---:|---:|---:|---:|
| SLC | 1 | 2 | 1 | 2 V |
| MLC în sensul restrâns | 2 | 4 | 3 | 1 V |
| TLC | 3 | 8 | 7 | 0,5 V |
| QLC | 4 | 16 | 15 | 0,25 V |

SLC desemnează păstrarea unui singur bit. MLC poate desemna în general mai multe niveluri de informație, iar în această enumerare indică doi biți. TLC și QLC indică trei și patru biți. Vezi [comparația tehnologiilor NAND](https://www.solidigm.com/products/technology/qlc-considerations-for-mainstream-workloads-data-center.html).

```svg
<svg viewBox="0 0 640 228" role="img" aria-label="Același interval de tensiune împărțit în două, patru, opt și șaisprezece regiuni">
<rect class="plin2" x="228" y="75" width="128" height="26"/>
<path class="linie" d="M100 31H612V57H100Z M356 31V57 M100 75H612V101H100Z M228 75V101 M356 75V101 M484 75V101 M100 119H612V145H100Z M164 119V145 M228 119V145 M292 119V145 M356 119V145 M420 119V145 M484 119V145 M548 119V145 M100 163H612V189H100Z M132 163V189 M164 163V189 M196 163V189 M228 163V189 M260 163V189 M292 163V189 M324 163V189 M356 163V189 M388 163V189 M420 163V189 M452 163V189 M484 163V189 M516 163V189 M548 163V189 M580 163V189"/>
<text x="23" y="50">SLC</text><text x="23" y="94">MLC</text><text x="23" y="138">TLC</text><text x="23" y="182">QLC</text>
<g class="centru"><text x="164" y="94">00</text><text x="292" y="94">01</text><text x="420" y="94">11</text><text x="548" y="94">10</text>
<text x="100" y="215">0 V</text><text x="228" y="215">1 V</text><text x="356" y="215">2 V</text><text x="484" y="215">3 V</text><text x="612" y="215">4 V</text></g>
</svg>
```

Alege pentru exercițiu rândul MLC. Am pus etichetele în ordinea 00, 01, 11, 10. Trecerea peste o singură graniță schimbă o singură cifră. Desparte A în perechi, \(01\;00\;00\;01\). Pentru prima celulă țintești 1,5 V. La proba cu 1 V canalul încă nu atinge curentul ales. La 2 V îl atinge. Ai încadrat pragul între reperele care dau 01. Ai câte 0,5 V până la margini. Dacă pragul coboară sub 1 V, vei citi 00.

În realitate celulele programate pentru aceeași etichetă au praguri răspândite în jurul unei ținte. Regiunile pot avea lățimi diferite. Controlerul poate rearanja biții și adăuga informație de corecție. Cele patru celule în ordine sunt o lupă didactică. Chiar și cu această simplificare vezi prețul densității mai mari. Aceeași deplasare a pragului poate încăpea confortabil într-o regiune largă și poate depăși o regiune îngustă.

## 10. De ce o literă corectată ajunge în alt loc

Urmărește curentul de citire dincolo de celula desenată. În memoria **NAND**, mai multe tranzistoare de memorie sunt înșirate pe aceeași cale de curent. Dacă unul blochează calea, curentul prin tot șirul scade. Ca să întrebi o anumită celulă ce prag are, aplici celorlalte porți tensiuni suficient de mari ca să lase curentul să treacă indiferent de starea lor. Pe poarta aleasă aplici tensiunea de probă. Acum răspunsul șirului depinde de ea.

În **NAND 3D** poți ridica șirurile pe verticală. Imaginează-ți straturi conductoare separate prin izolatori și străpunse de canale verticale. În dreptul fiecărui strat, poarta înconjoară canalul, cu materialul de păstrare a sarcinii între ele. Ai câștigat celule pe aceeași suprafață de bază. [Prezentarea Samsung despre NAND](https://download.semiconductor.samsung.com/resources/white-paper/Samsung_SSD_White_Paper.pdf) arată trecerea de la structura plană la cea verticală.

```svg
<svg viewBox="0 0 640 256" role="img" aria-label="Secțiune schematică prin trei șiruri verticale NAND cu un nivel ales pentru citire">
<g class="plin3"><rect x="36" y="46" width="344" height="22"/><rect x="36" y="94" width="344" height="22"/><rect x="36" y="190" width="344" height="22"/></g>
<rect class="plin2" x="36" y="142" width="344" height="22"/>
<path class="linie" d="M92 18V230 M208 18V230 M324 18V230 M58 230H358"/>
<path class="linie2" d="M81 36V218 M103 36V218 M197 36V218 M219 36V218 M313 36V218 M335 36V218"/>
<path class="ajutor" d="M341 22H407 M380 57H407 M380 153H407 M358 230H407"/>
<text x="418" y="28">spre citire</text><text x="418" y="63">poartă de trecere</text><text x="418" y="159">nivel testat</text><text x="418" y="236">contact comun</text>
</svg>
```

### 10.1. Trei unități care merită nume diferite

Pe același nivel poți comanda multe șiruri în paralel. Circuitele de la capete strâng rezultatele într-o memorie temporară. O **pagină NAND** este grupul de date pe care îl urmărim la o operație de programare. Alegem \(16\ \mathrm{KiB}=16\cdot1\,024=16\,384\) octeți utili pe pagină. Pentru capacitatea echivalentă în MLC ai nevoie de \(16\,384\cdot8/2=65\,536\) celule. Acesta e un bilanț de capacitate. Biții aceleiași celule pot aparține unor pagini diferite, iar informația de corecție ocupă și ea spațiu fizic.

Pentru **ștergere**, cipul comandă împreună o regiune mult mai mare, numită bloc de ștergere. Alegem 256 de pagini în ea. Capacitatea utilă rezultă din adunarea a 256 de cantități egale.

\[
B=256\cdot16\,384=4\,194\,304\ \mathrm B=\boxed{4\ \mathrm{MiB}}.
\]

Programarea deplasează pragurile în sensul permis pornind din starea ștearsă. Dacă modifici o pereche din 01 în 00 în exemplul cu rigla, ai nevoie să cobori pragul. Un nou impuls care îl ridică nu te ajută. Chiar și pentru modificări în sens permis există restricții de ordine și de programare parțială. Prin urmare controlerul evită să trateze o pagină programată ca pe o foaie pe care poți corecta liber orice semn.

A treia unitate o vede sistemul de operare. SSD-ul îi oferă o succesiune de **blocuri logice**, numerotate începând cu zero. Alegem 4 KiB, adică 4 096 de octeți, pentru unul. Numărul lui se numește LBA, adresa logică a blocului. Într-o pagină de-a noastră încap \(16\,384/4\,096=4\) astfel de unități. Laptopul poate cere din nou același număr chiar dacă între timp datele au călătorit în altă parte.

### 10.2. Tabelul din SSD

SSD-ul are propriul procesor de comandă, **controlerul SSD**. Programul lui întreține o corespondență între adresele logice și locurile fizice. Această parte se numește **FTL**, stratul de traducere al memoriei flash. Pentru exercițiu grupăm adresele de la 400 la 403 într-o pagină. Împărțirea \(400=100\cdot4+0\) îți arată că primul bloc e chiar la începutul grupei 100.

Presupune că grupa e în pagina P. Schimbi ceva în primul bloc. Controlerul poate citi ce trebuie păstrat din P, combina datele cu modificarea și programa o pagină liberă Q. După verificare, trebuie să poată regăsi noua corespondență inclusiv după repornire. Abia când noua versiune e asigurată poate renunța la cea veche. Mecanismele de păstrare și refacere a tabelului diferă între dispozitive. Un tabel ținut exclusiv într-o memorie volatilă ar pierde la oprire tocmai drumul spre litera ta.

```text
               înainte                 după
grupa 100 ────────► P       grupa 100 ────────► Q
                    │                           │
                    ▼                           ▼
             date curente                date curente
                                    P rămâne învechită
```

### 10.3. Cine face loc pentru următoarea salvare

O pagină învechită încă are praguri programate. Ca să refolosești locul, trebuie să ștergi blocul din care face parte. Dacă în el mai există date utile, întâi le copiezi în pagini libere din alt bloc și le actualizezi corespondențele. Operația de recuperare a spațiului se numește **colectarea gunoiului**. Vezi [capitolul despre SSD-uri din manualul OSTEP](https://pages.cs.wisc.edu/~remzi/OSTEP/file-ssd.pdf).

Micșorează dispozitivul la patru blocuri de câte patru pagini, adică 16 pagini în total. Într-un bloc plin, o pagină a devenit inutilă. Muți cele trei pagini valide și ștergi blocul. Ai obținut patru locuri goale, dar ai cheltuit trei în altă parte. Câștigul net este o singură pagină. Dacă n-ai păstrat deloc spațiu liber pentru mutări, chiar acest pas se poate bloca.

Pentru a măsura munca suplimentară, împarți câți octeți a programat cipul la câți a cerut calculatorul să scrie în același interval. Raportul se numește **factor de amplificare a scrierii**, WAF. Presupunem o cerere de o pagină și cele trei mutări, fără alte scrieri de evidență. Mărimea comună \(P\) se simplifică.

\[
\mathrm{WAF}=\frac{P+3P}{P}=\boxed{4}.
\]

Rescrie același fișier de câteva ori, urmărește ce pagini devin inutile și compară factorul înainte și după prima colectare.

[[DEMO:ssd]]

Dacă toate paginile din bloc ar fi învechite, ai recupera blocul fără să copiezi nimic din el. Contează deci ce află controlerul despre datele abandonate. Comanda numită frecvent **TRIM** îi comunică faptul că sistemul nu mai are nevoie de anumite intervale logice. Poate astfel evita mutarea lor. Pentru dispozitive diferite există comenzi corespunzătoare de eliberare, descrise în [documentația despre TRIM și Unmap](https://learn.microsoft.com/en-us/windows/compatibility/new-api-allows-apps-to-send-trim-and-unmap-hints).

Câmpurile intense folosite repetat la programare și ștergere modifică în timp proprietățile izolatorului. Dacă ai folosi mereu același bloc pentru jurnalul robotului, l-ai uza disproporționat. Controlerul distribuie ciclurile între blocuri și uneori mută inclusiv date care nu s-au schimbat, ca să elibereze blocuri puțin folosite. Această uniformizare a uzurii poate costa scrieri suplimentare. [Explicația Kioxia despre uzură și WAF](https://americas.kioxia.com/content/dam/kioxia/en-us/business/memory/mlc-nand/asset/KIOXIA_TBW_WAF_NAND_Endurance_Technical_Brief.pdf) leagă tocmai aceste două efecte.

## 11. Cine știe că blocul 400 începe cu A

Imaginează-ți că primești înapoi toate blocurile logice în ordine, fără niciun nume. Poți căuta șirul de la începutul textului, dar s-ar putea să găsești aceeași observație în mai multe fișiere. Chiar dacă nimerești începutul, cum afli unde se termină? Și cum faci dacă între două bucăți ale observațiilor s-a strecurat fotografia robotului?

### 11.1. De la nume la lungime

**Sistemul de fișiere** este ansamblul regulilor după care sistemul de operare organizează datele și evidența lor pe dispozitiv. Începem cu o variantă desenată pe hârtie. Faci un tabel în care fiecare rând leagă un nume de lungime și de lista blocurilor ocupate. Separat marchezi locurile disponibile. Ca să citești, cauți numele, apoi ceri blocurile din listă în ordinea scrisă.

Ce se întâmplă dacă vrei ca două nume să trimită la același conținut? Dacă dublezi întreaga evidență, orice schimbare de lungime trebuie făcută în ambele locuri. Poți separa tabelul de nume de fișele care descriu fișierele. Un **director** conține asocieri între nume și numere de fișă. Fișa numită **inode** conține lungimea, drepturile de acces și informații despre localizarea datelor. Numele rămâne în director. Aceste informații despre date se numesc **metadate**.

Alegem drept exemplu organizarea sistemului de fișiere ext4 din Linux. Poți urmări [intrările de director](https://docs.kernel.org/filesystems/ext4/directory.html), [câmpurile unui inode](https://cdn.kernel.org/doc/html/latest/filesystems/ext4/inodes.html) și [descrierea intervalelor de blocuri](https://cdn.kernel.org/doc/html/latest/filesystems/ext4/ifork.html). Pentru a ține vizibile adresele, presupunem că sistemul de fișiere începe chiar la începutul dispozitivului și folosește blocuri de aceeași mărime ca blocurile logice ale SSD-ului. Ignorăm orice decalaj introdus prin împărțirea discului în regiuni separate.

```text
 directorul atelierului
          │
          └── probe.txt ──► număr de inode
                                  │
                       ╭──────────┴──────────╮
                       ▼                     ▼
                lungime 10 000 B       blocuri de date
                                             │
                               ╭─────────────┼─────────────╮
                               ▼             ▼             ▼
                              400           401           402
```

### 11.2. Unde se termină textul

Împarte cei 10 000 de octeți în grupe de 4 096. Două grupe ocupă \(2\cdot4\,096=8\,192\) octeți. Rămân \(10\,000-8\,192=1\,808\). Ai nevoie de încă un bloc. Pentru o lungime \(L\) și blocuri de \(S\) octeți, numărul de blocuri pentru un fișier obișnuit, complet alocat și fără comprimare, este \(N=\lceil L/S\rceil\). Parantezele ridicate înseamnă că alegi cel mai mic întreg cel puțin egal cu raportul. Dacă restul este zero, câtul e deja suficient.

| Poziții în fișier, inclusiv capetele | Bloc în fișier | LBA pe SSD | Octeți de text |
|---|---:|---:|---:|
| 0 până la 4 095 | 0 | 400 | 4 096 |
| 4 096 până la 8 191 | 1 | 401 | 4 096 |
| 8 192 până la 9 999 | 2 | 402 | 1 808 |

Ai rezervat \(3\cdot4\,096=12\,288\) octeți. Ultimii \(12\,288-10\,000=2\,288\) nu fac parte din text. Când citești, lungimea din inode trasează sfârșitul. Un octet cu valoarea zero ar putea face parte din datele unui fișier, deci căutarea primului zero nu poate înlocui evidența lungimii.

Cum ajungi direct la o poziție \(p\)? Scrii \(p=qS+r\), unde \(0\le r<S\). Pentru intervalul nostru continuu aduni \(q\) la 400 și alegi octetul \(r\) din blocul respectiv. Ultimul octet satisface \(9\,999=2\cdot4\,096+1\,807\). Îl găsești în blocul 402, la poziția 1 807. Pentru A, câtul și restul sunt zero, deci ceri începutul blocului 400.

Poți descrie toate cele trei blocuri consecutive printr-o singură înregistrare care spune că de la poziția de bloc zero în fișier urmează trei blocuri începând la 400. O asemenea întindere se numește **extent**. Dacă următorul bloc liber se află departe, începi o altă întindere. Ceea ce sistemul de fișiere consideră adresă fizică pe dispozitiv rămâne o adresă logică pentru FTL. Aceste două tabele răspund la întrebări diferite.

### 11.3. Ce se întâmplă cu vecinul din pagină

Blocul 403 încheie grupa din SSD. Poate aparține altui fișier. Dacă presupunem că e valid și că SSD-ul combină cele trei scrieri într-o pagină nouă, controlerul păstrează și cei \(16\,384-12\,288=4\,096\) de octeți ai vecinului. În această ipoteză, fără colectare sau alte scrieri, WAF pentru comenzile de date este \(16\,384/12\,288=4/3\). Raportul față de textul editorului ar fi \(16\,384/10\,000=1{,}6384\). Numitorii diferă fiindcă între editor și SSD sistemul a format deja blocuri întregi. Niciuna dintre valori nu prezice singură uzura unui laptop real.

## 12. Când poți spune că ai salvat

Ai acum toate piesele pentru a face o probă mai interesantă decât redeschiderea fișierului. Imaginează-ți că poți opri alimentarea în orice punct dintre apăsarea butonului și terminarea scrierii. La ce moment versiunea nouă încetează să mai depindă de curent? Urmărește cine a dat fiecare confirmare și pentru ce anume.

### 12.1. Prima confirmare poate veni din RAM

Editorul pregătește octeții UTF-8. Dacă folosește o bibliotecă ce adună bucăți mici înainte de trimitere, trebuie mai întâi să golească acea memorie temporară spre sistemul de operare. În varianta noastră, programul cere apoi scrierea datelor, verifică numărul de octeți acceptați și continuă dacă o cerere a fost satisfăcută numai parțial.

În Linux, o scriere obișnuită poate modifica întâi copia din RAM pe care sistemul o întreține pentru conținutul fișierelor. Această zonă se numește **cache de pagini**. O pagină de memorie a sistemului de operare este o porțiune de memorie administrată ca unitate. Cuvântul pagină reapare aici cu alt sens decât în cipul NAND. Sistemul marchează porțiunile modificate care mai trebuie trimise la stocare. [Documentația Linux despre memorie](https://docs.kernel.org/admin-guide/mm/concepts.html) explică această evidență.

Închizi fereastra și redeschizi imediat textul. Sistemul poate satisface citirea chiar din copia modificată. Vezi toate observațiile corecte, deși în acest scenariu SSD-ul ar putea încă să nu fi primit comanda. Testul tău a demonstrat că poți reciti datele în sesiunea curentă. Pentru păstrarea după oprire ai nevoie de o garanție suplimentară.

### 12.2. Cum primește SSD-ul o comandă

Sistemul traduce bucățile fișierului în cereri pentru blocurile alese. Componenta software care știe să comande dispozitivul se numește **driver**. Alegem un SSD care folosește **NVMe**, un set de reguli pentru comenzi și răspunsuri, peste **PCI Express**, legătura electrică de mare viteză dintre sistem și dispozitiv.

Driverul pregătește în RAM o listă de cereri așteptând să fie preluate, numită coadă de trimitere. Într-o comandă de scriere indică adresa logică inițială, cantitatea și unde poate găsi controlerul datele în memorie. Apoi procesorul scrie într-un registru al dispozitivului pentru a anunța până unde a completat coada. E ca atunci când depui formulare într-o tavă și apeși o sonerie. În [descrierea unei cereri NVMe din SPDK](https://spdk.io/doc/nvme_spec.html) chiar vei întâlni termenul englezesc „doorbell”.

Controlerul poate transfera datele între memoria sistemului și dispozitiv fără ca procesorul să copieze fiecare octet prin registrele sale. Mecanismul se numește **acces direct la memorie**, DMA. Pe legătură circulă mesaje împărțite în pachete. Pe o [pereche de conductoare](https://www.ti.com/lit/an/spracp4a/spracp4a.pdf) receptorul urmărește diferența dintre tensiuni. Dacă perturbația adaugă aceeași tensiune \(z\) ambelor fire, obții \((U_+-U_-)\) chiar și după perturbare, fiindcă \((U_++z)-(U_-+z)=U_+-U_-\). Aceasta e ideea transmisiei diferențiale. Am omis codarea semnalului și recuperarea ritmului de citire. Vezi și [Placa de bază, electric](placa.html).

După prelucrare, controlerul depune rezultatul în coada de finalizări. Procesorul poate fi anunțat printr-un semnal logic de întrerupere sau driverul poate verifica el coada. O finalizare poate semnala și o eroare. Chiar la succes trebuie să știi dacă dispozitivului i s-a permis să răspundă cât încă păstrează datele într-un cache de scriere volatil.

### 12.3. Ce apără jurnalul

Presupune că fișierul a crescut. Trebuie să marchezi un bloc ocupat, să îl adaugi la fișa fișierului și să actualizezi lungimea. Dacă se întrerupe alimentarea după ce ai adăugat blocul în fișă, dar înainte de a-l marca ocupat, același loc ar putea fi oferit altui fișier. Fiecare operație avea sens. Împreună au rămas la jumătate.

Un **jurnal** rezervă spațiu pentru a consemna schimbările asociate unei operații înainte să le instalezi definitiv la locurile obișnuite. În modelul nostru scrii în jurnal versiunile noi ale metadatelor, asiguri păstrarea lor, apoi înregistrezi faptul că grupul de schimbări e complet. Acest grup poartă numele de tranzacție. Mai târziu poți copia schimbările la destinație și recupera spațiul din jurnal.

La repornire, o tranzacție complet înregistrată poate fi reaplicată dacă actualizarea destinațiilor s-a întrerupt. Una incompletă poate fi ignorată în acest model. Reaplicarea aceleiași imagini a unui bloc îl lasă cu același conținut, proprietate utilă chiar dacă alimentarea cade iar în timpul recuperării. În modul obișnuit descris de [documentația jurnalului ext4](https://www.kernel.org/doc/html/latest/filesystems/ext4/journal.html), jurnalul protejează metadatele și există reguli privind ordinea scrierii datelor. Nu primești automat o copie în jurnal a fiecărei litere înlocuite.

### 12.4. O salvare care ține cont de întreruperi

Să presupunem că actualizezi o versiune deja salvată. Alege un editor care pregătește un fișier temporar separat în același director. Pentru versiunea nouă păstrăm alocarea 400–402 din calcul. Versiunea veche are propriile blocuri. Urmărește succesiunea pe Linux, într-un sistem local care acceptă sincronizarea directoarelor.

```text
 scrii textul în fișierul temporar
                 │
                 ▼
 ceri sincronizarea fișierului și verifici succesul
                 │
                 ▼
 înlocuiești numele probe.txt prin redenumire
                 │
                 ▼
 sincronizezi directorul și verifici succesul
                 │
                 ▼
 anunți că noua versiune a fost salvată
```

Apelul [fsync](https://man7.org/linux/man-pages/man2/fsync.2.html) cere sincronizarea datelor și a metadatelor fișierului cu stocarea persistentă. Dacă pasul eșuează, editorul are încă posibilitatea să lase vechiul nume în pace și să raporteze problema. [Redenumirea cu înlocuire](https://man7.org/linux/man-pages/man2/rename.2.html) permite ca un cititor care caută numele să vadă versiunea veche sau pe cea nouă, fără o pauză în care numele lipsește. Intrarea de nume aparține directorului, de aceea urmează sincronizarea lui. Dacă ultima operație eșuează, numele nou poate fi deja vizibil, iar persistența schimbării rămâne incertă.

Cum ajunge cererea de sincronizare dincolo de cache-ul SSD-ului? Sistemul poate trimite o comandă de golire, **Flush**, care cere ca scrierile vizate să fie trecute în stocare persistentă. O altă posibilitate pentru o anumită scriere este cerința **FUA**, prin care dispozitivul trebuie să asigure persistența acelei scrieri înainte să o confirme. [Documentația Linux pentru cache-ul volatil de scriere](https://docs.kernel.org/block/writeback_cache_control.html) explică rolurile lor.

Garanția depinde de respectarea comenzilor de către dispozitiv și de verificarea erorilor pe tot drumul. Dacă scoți brusc un dispozitiv în timp ce copia cea mai nouă există numai în RAM sau într-un cache volatil, acea copie se poate pierde. Oprirea ordonată sau ejectarea prin sistem îi dă timp să termine scrierile și să raporteze problemele. Din simpla dispariție a ferestrei editorului nu poți deduce ce succesiune a folosit.

## 13. Ce poți pierde și ce poate rămâne după ștergere

Dimineața pornești laptopul. Memoriile de lucru au fost inițializate din nou. Sistemul de operare poate încărca de pe SSD evidența directoarelor și a fișierelor. Controlerul poate regăsi paginile curente. Ai nevoie de ambele evidențe, de date lizibile și, dacă ai protejat discul prin criptare, de cheia potrivită. Merită să separi câteva situații în care lipsește câte o piesă.

### 13.1. Dacă în loc de SSD ai un hard disk

Pe un **hard disk** informația persistentă stă în orientarea magnetică a unor regiuni de pe platane acoperite cu material magnetic. La scriere, curentul din capul de scriere produce un câmp care modifică orientarea locală. La citire, câmpul întâlnit modifică răspunsul electric al unui senzor. Circuitele amplifică semnalul și recuperează biții. Sistemul de fișiere poate cere tot blocul logic 400. În interior trebuie acum să aduci capul la pista potrivită și să aștepți ca regiunea dorită să treacă pe sub el. Vezi [capitolul despre discuri magnetice](https://pages.cs.wisc.edu/~remzi/OSTEP/file-disks.pdf).

Alege pentru calcul o rotație uniformă de 6 000 de ture pe minut. Într-o secundă încap \(6\,000/60=100\) ture. O tură durează \(1/100\ \mathrm s=10\ \mathrm{ms}\). Dacă ajungi la pistă într-un moment aleator, uniform distribuit de-a lungul rotației, poți aștepta de la aproape zero la aproape 10 ms. Fiecărei așteptări \(t\) îi corespunde una la fel de probabilă de \(10-t\) milisecunde. Media fiecărei perechi este 5 ms. Mai adaugi deplasarea capului și transferul. Pe SSD lipsește această așteptare mecanică.

### 13.2. Dacă ștergi numele

Revino la SSD. Când elimini ultima legătură de nume și niciun program nu mai ține fișierul deschis, sistemul poate elibera blocurile. Dacă trimite și indicația de eliberare către SSD, controlerul poate renunța la corespondențe. Înainte de ștergerea fizică a blocului NAND, unele praguri pot încă reflecta datele vechi. Asta nu înseamnă că o nouă cerere pentru blocul 400 va ajunge la ele.

Nici rescrierea intenționată a aceluiași fișier nu demonstrează dispariția tuturor copiilor. Ai văzut cum pagina P poate rămâne în urmă după ce tabelul indică Q. [Studiul experimental publicat la USENIX despre ștergerea SSD-urilor](https://static.usenix.org/event/fast11/tech/full_papers/Wei.pdf) arată limitele suprascrierii la nivel de fișier. Pentru retragerea definitivă a unui dispozitiv contează funcțiile de sanitizare ale modelului și verificarea rezultatului. Ștergerea unui nume, eliberarea unei adrese și eliminarea fizică a informației sunt evenimente distincte.

### 13.3. Dacă altcineva ia laptopul sau dacă SSD-ul se defectează

**Criptarea discului** transformă datele înainte de a le trimite la stocare, folosind o cheie secretă. La citire, sistemul deblocat folosește cheia pentru transformarea inversă. Într-o astfel de configurație, octetul 65 apare în textul citit de editor, dar la intrarea în SSD urmărești deja date transformate. [Prezentarea BitLocker](https://learn.microsoft.com/en-us/windows/security/operating-system-security/data-protection/bitlocker) descrie protecția volumelor în cazul pierderii dispozitivului. Dacă pierzi și accesul la cheie, și mijlocul de recuperare, poți pierde accesul la propriile observații.

Pentru defectarea SSD-ului ai nevoie de o copie independentă, numită **backup**. Un al doilea nume pentru același inode nici măcar nu dublează datele. O copie în alt director pe același SSD rămâne expusă defectării lui. Păstrează o versiune pe un suport separat, deconectat după copiere, și verifică dacă poți restaura fișierul într-un director de probă. Compară toți octeții. Două texte cu aceeași lungime pot diferi chiar la prima literă. Vezi și [recomandările CISA despre copii separate și testarea restaurării](https://www.cisa.gov/resources-tools/resources/stopransomware-guide).

## 14. Înapoi la primul octet

Refă drumul fără să sari de la tasta fizică direct la fișier. În momentul apăsării, prin rezistența coloanei trec 0,33 mA. Cipul tastaturii recunoaște contactul, iar sistemul interpretează evenimentul împreună cu Shift. Editorul primește A. Una dintre operațiile lui cere desenarea formei pe ecran. Alta pregătește, la salvare, octeții textului.

În șirul UTF-8 găsești la început 41 în hexazecimal. Ultima lui cifră binară este 1. Într-o copie din SRAM, o buclă alimentată întreține starea. În copia din DRAM, dacă urmărești celula aleasă imediat după refacere, găsești 11 fC în modelul nostru. La citire, amplificatorul recunoaște o abatere pozitivă de 55 mV și reface valoarea. Între timp, din punctul de vedere al programului, ai primit pur și simplu octetul cerut.

Pentru schema finală alegem salvarea fără criptare și păstrăm alocarea continuă din exemplu. Săgețile arată dependențele dintre etape. Cache-urile pot conține simultan copii, iar momentul când o linie ajunge efectiv în DRAM depinde de ce mai face procesorul.

```text
           Shift și A ──► coloană aproape de 0 V
                                   │
                                   ▼
                         A = 65 = 01000001
                                   │
                 ╭─────────────────┴─────────────────╮
                 ▼                                   ▼
           formă din font                 41 C4 83 F0 9F 99 82
                 │                                   │
                 ▼                                   ▼
         imagine pe ecran                 text de 10 000 octeți
                                                     │
                SRAM și DRAM ◄───────────────────────┘
                  157 linii
                      │
                      ▼
          probe.txt ──► inode ──► 400, 401, 402
                                       │
                                       ▼
                            NVMe, 12 288 octeți
                                       │
                                       ▼
                       FTL, grupa 100 cu vecinul 403
                                       │
                                       ▼
                        pagină NAND de 16 384 octeți
                                       │
                                       ▼
                       praguri care rămân fără curent
```

Dimineața alegi numele. Din inode afli că ai de citit 10 000 de octeți. Pentru poziția zero ceri blocul 400. Controlerul regăsește pagina curentă, cipul testează pragurile, iar circuitele de citire și corecție reconstruiesc datele. Primul octet începe cu 0, așa că cititorul UTF-8 îl poate interpreta singur. Din \(64+1\) obții 65. Fontul de astăzi îi va da din nou o formă.

### 14.1. Formulele pe care le-ai folosit

| Întrebare | Relație | Rezultat în exemplu |
|---|---|---|
| Cât curent trece prin rezistență? | \(I=U/R\) | 0,33 mA |
| Câte șiruri încap pe \(n\) biți? | \(2^n\) | 256 pe octet |
| Ce valoare au cifrele? | \(N=\sum_i b_i2^i\) | 65 |
| Cum separi grupuri de \(k\) biți? | \(N=q2^k+r\) | \(259=4\cdot64+3\) |
| Cum citești jumătatea de sus cu semn? | \(s=u-2^n\) | −60 |
| Cum unești octetul mare și cel mic? | \(N=256M+m\) | 10 000 |
| Câte grupe de mărime \(S\) ocupi? | \(\lceil L/S\rceil\) | 157 linii sau 3 blocuri |
| Unde cade poziția \(p\)? | \(p=qS+r\) | blocul 402, poziția 1 807 |
| Cât durează în medie o cerere? | \(\overline t=t_{\rm verificare}+p_{\rm ratare}t_{\rm suplimentar}\) | 2,256 ns |
| Ce păstrează inversoarele? | \(y=1-x,\ x=1-y\) | 1 și 0 |
| Câtă sarcină are celula? | \(Q=CU\) | 11 fC |
| Ce tensiune comună obții? | \(U_f=(C_cU_c+C_bU_b)/(C_c+C_b)\) | 0,605 V |
| Ce vede amplificatorul? | \(\Delta U=U_f-U_b\) | +55 mV sau −55 mV |
| Cât durează pierderea unei sarcini la curent constant? | \(t=\Delta Q/I\) | 44 ms |
| Cât aștepți la schimbarea rândului? | \(t_{\rm RP}+t_{\rm RCD}+\mathrm{CL}\) | 42 ns |
| Ce debit și timp ideal obții? | \(D=fw/8,\ t=L/D\) | 44,8 GB/s și 224,286 ns |
| Câte verificări cer patru biți? | \(2^r\ge4+r+1\) | 3 |
| Unde e eroarea simplă? | \(s=4s_4+2s_2+s_1\) | locul 6 |
| Cât loc are o stare flash? | \(W/2^b\) | 1 V pentru MLC |
| Cât încape într-un bloc NAND? | pagini × octeți pe pagină | 4 MiB |
| Cât scrii fizic față de cerere? | \(\mathrm{WAF}=B_{\rm NAND}/B_{\rm cerut}\) | 4 în exemplul cu mutări |
| Ce diferență rămâne pe pereche? | \((U_++z)-(U_-+z)=U_+-U_-\) | perturbația comună se anulează |
| Cât aștepți în medie rotația? | jumătate din durata unei ture | 5 ms |

### 14.2. Ce să-i arăți unui coleg

Ia un caiet cu foi detașabile și scrie în cuprins „Probe, foaia albastră”. Pe foaie scrie A cu creionul. Mută foaia în alt buzunar al caietului și actualizează locul în evidență. Colegul găsește tot A. Stinge lumina. Urma de grafit rămâne, deși nimeni nu o mai poate vedea până dimineață.

În laptop, urma care rezistă este sarcina izolată care schimbă pragul unor tranzistoare. Ca să regăsești litera ai nevoie și de cuprins, și de regula după care citești urmele. **Curentul îți trebuie din nou ca să măsori ce a rămas.**
