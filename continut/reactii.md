# Reacții chimice, energie și baterii

## 1. Ce pornește flacăra și ce împinge curentul?

Pe masa de lucru ai un chibrit în cutie și un telefon cu ecranul stins. Lași să treacă un minut. Chibritul rămâne rece. Apeși pe ecran și se aprinde o fotografie. Energia care luminează pixelii era, într-un sens precis, deja disponibilă în materialele bateriei. Și chibritul putea să elibereze energie. Pe el însă trebuie să-l freci de cutie.

**Ce anume hotărăște dacă o schimbare chimică poate să aibă loc, cât de repede se petrece și câtă energie poți scoate din ea printr-un fir?**

Uită-te întâi la cele trei întrebări separat. Dacă ai urcat robotul pe o rampă, știi că poate coborî. Dacă în fața roții e o bordură, s-ar putea să aștepți mult. Iar dacă vrei să recuperezi energia coborârii, contează dacă roata antrenează un generator sau alunecă pe rampă cu frâna blocată.

```text
               Ce particule ai la început?
                            │
                            ▼
               Cum se pot rearanja?
                            │
             ╭──────────────┴──────────────╮
             ▼                             ▼
    Ce câștigi la capăt?          Ce obstacol ai pe drum?
             │                             │
             ▼                             ▼
    În ce sens se schimbă?        Cât de repede se schimbă?
             │                             │
             ╰──────────────┬──────────────╯
                            ▼
                Pe unde trece energia?
                  ╱                 ╲
           încălzire             circuit electric
```

### 1.1. Ce ai vedea dacă ai putea urmări fiecare piesă

Un atom are în centru un nucleu cu sarcină electrică pozitivă. În jur se găsesc electroni, particule cu sarcină negativă. Sarcina este proprietatea prin care particulele se atrag sau se resping electric. Într-un atom neutru, sarcinile se compensează. Dacă atomul pierde un electron, rămâne cu un surplus pozitiv. O particulă cu sarcină totală diferită de zero se numește **ion**.

Felul atomului, adică elementul chimic, depinde de numărul de sarcini pozitive elementare din nucleu. Scrii C pentru carbon, H pentru hidrogen, O pentru oxigen. Într-o reacție chimică obișnuită nucleele își păstrează identitatea. Se schimbă locurile lor relative și felul în care sunt distribuiți electronii.

Când apropii doi atomi, uneori electronii se pot distribui astfel încât ansamblul să aibă energie mai mică decât atomii separați. Ca să-i desparți din nou trebuie să furnizezi energie. Spui că s-a format o **legătură chimică**. Un grup distinct de atomi legați formează o moleculă. Găsești explicația atracției și a distanței la care se oprește apropierea în [Atomul și legăturile chimice](atomi.html).

Ia o moleculă de metan. Are un carbon legat de patru hidrogeni. O scrii \(\mathrm{CH_4}\). Cifra mică de jos, numită indice, îți spune câți atomi de felul precedent ai în moleculă. Absența indicelui înseamnă unul. Oxigenul molecular din modelul nostru se scrie \(\mathrm{O_2}\). Într-o ardere completă a metanului, carbonul ajunge în dioxid de carbon, \(\mathrm{CO_2}\), iar hidrogenul în apă, \(\mathrm{H_2O}\).

Privește desenul ca pe un inventar. O liniuță reprezintă o legătură simplă, două reprezintă o legătură dublă. Unghiurile au fost alese ca să poți număra. În spațiu, hidrogenii metanului se îndreaptă spre vârfurile unei piramide cu patru fețe triunghiulare.

```svg
<svg viewBox="0 0 640 220" role="img" aria-label="Metan și două molecule de oxigen devin dioxid de carbon și două molecule de apă">
<text class="centru" x="143" y="24">Înainte</text>
<text class="centru" x="486" y="24">După</text>
<path class="linie" d="M56 115H81 M105 115H130 M93 78V101 M93 128V152 M192 76H222 M192 84H222 M192 146H222 M192 154H222"/>
<text x="39" y="120">H</text><text x="87" y="120">C</text><text x="136" y="120">H</text><text x="87" y="70">H</text><text x="87" y="171">H</text>
<text x="174" y="85">O</text><text x="228" y="85">O</text><text x="174" y="155">O</text><text x="228" y="155">O</text>
<path class="linie2" d="M265 115H330L318 106 M330 115L318 124"/>
<path class="linie" d="M372 111H402 M372 119H402 M424 111H454 M424 119H454 M519 88L540 68 M562 68L583 88 M519 163L540 143 M562 143L583 163"/>
<text x="354" y="120">O</text><text x="407" y="120">C</text><text x="460" y="120">O</text>
<text x="502" y="103">H</text><text x="545" y="64">O</text><text x="589" y="103">H</text><text x="502" y="178">H</text><text x="545" y="139">O</text><text x="589" y="178">H</text>
<text class="mic centru" x="320" y="207">Aceleași nuclee, alți vecini</text>
</svg>
```

### 1.2. Firul pe care îl vei urmări

Imaginează-ți că scrii un program care ține evidența transformărilor. Îi vei da de fiecare dată același lot de referință, cât conține proba de acid dintr-o măsurătoare pe care o vom face pe hârtie. Vei afla câte molecule reprezintă, ce energie ar elibera același număr de molecule de metan și ce sarcină ar trece prin fir pentru același număr de transformări într-o pilă electrică.

Păstrezi numărul de transformări când schimbi sistemul. Vei putea astfel compara mărimi care altfel par să n-aibă legătură. Metanul, soluția acidă și metalele pilei rămân în experimente distincte. Iar pentru a studia timpul vom folosi o reacție simplă, inventată, căreia îi putem schimba câte o proprietate fără să le încurcăm pe celelalte.

## 2. Cum numeri fără să vezi moleculele

### 2.1. Ecuația este un sistem de condiții

În stânga săgeții scrii substanțele consumate, numite reactanți. În dreapta scrii substanțele obținute, numite produși. În fața fiecărei formule lași un loc liber pentru numărul de molecule. Aceste numere mari din față sunt coeficienții.

\[
a\,\mathrm{CH_4}+b\,\mathrm{O_2}
\longrightarrow c\,\mathrm{CO_2}+d\,\mathrm{H_2O}.
\]

Acoperă cu degetul tot ce nu e carbon. Ai \(a\) atomi în stânga și \(c\) în dreapta. Fă același lucru pentru hidrogen și oxigen. Ai construit un sistem de ecuații, adică cerințe care trebuie să fie adevărate simultan.

\[
\begin{aligned}
\mathrm C &: a=c,\\
\mathrm H &: 4a=2d,\\
\mathrm O &: 2b=2c+d.
\end{aligned}
\]

Din prima linie iei \(c=a\). Din a doua împarți ambele părți la doi și obții \(d=2a\). În ultima înlocuiești ambele necunoscute. Ai \(2b=2a+2a=4a\), deci \(b=2a\). Lipsește o condiție? Poți lua orice număr de copii ale aceluiași desen. Alegi cel mai mic întreg pozitiv pentru \(a\).

\[
\boxed{\mathrm{CH_4+2O_2\longrightarrow CO_2+2H_2O}}
\]

Verifică oxigenul de la dreapta la stânga. Două molecule de apă conțin împreună doi atomi de oxigen. Dioxidul mai aduce doi. Pentru cei patru atomi ai nevoie de două molecule de oxigen. Dacă ai fi schimbat apa în \(\mathrm{H_2O_2}\), ai fi schimbat identitatea produsului. Programul ar putea să-ți confirme numărătoarea și totuși să rezolve altă problemă.

Într-o reacție cu ioni mai adaugi o linie pentru sarcina electrică totală. Păstrează ideea. Exact acea linie îți va spune câți electroni trec prin motor.

### 2.2. De ce chimistul numără în moli

Când comanzi șuruburi, poți comanda cutii întregi. Dacă toate cutiile au același număr de piese, raportul dintre numerele de cutii este și raportul dintre numerele de piese. În chimie, unitatea pentru cantitatea de substanță se numește **mol**. O asemenea „cutie” conține exact \(6{,}02214076\cdot10^{23}\) entități specificate. Puterea lui zece îți spune cu câte poziții deplasezi virgula spre dreapta. Pentru un exponent negativ o deplasezi spre stânga.

Numărul de entități pe mol este constanta lui Avogadro, \(N_A\). Vom folosi și constanta lui Boltzmann, \(k_B=1{,}380649\cdot10^{-23}\ \mathrm{J/K}\), care leagă temperatura de energia unei particule, precum și modulul sarcinii electronului, \(e_0=1{,}602176634\cdot10^{-19}\ \mathrm C\). Sunt valori exacte în [sistemul internațional de unități, tabelul NIST](https://physics.nist.gov/cuu/Constants/codata.pdf). J este joule, unitatea energiei, K este kelvin, unitatea temperaturii absolute, iar C după o valoare de sarcină înseamnă coulomb. Vom vedea fiecare unitate la lucru.

Dacă ai \(n\) moli și în fiecare ai \(N_A\) entități pe mol, numărul total \(N\) se obține înmulțind. Citită invers, relația îți permite să convertești o numărătoare într-o cantitate.

\[
N=nN_A,\qquad n=\frac{N}{N_A}.
\]

Spune mereu ce numeri. Un mol de molecule de oxigen conține doi moli de atomi de oxigen. La fel, un mol de transformări după ecuația noastră înseamnă că se consumă un mol de metan și doi de oxigen. Nu pretindem că moleculele se întâlnesc toate deodată în grupurile desenate.

### 2.3. Cum obții lotul dintr-o citire pe cilindru

O soluție este un amestec omogen. Din oricare regiune suficient de mare iei aceeași cantitate de substanță dizolvată pentru același volum. Împarte cantitatea \(n\) la volumul **final al soluției** \(V\). Obții concentrația molară \(c\), adică numărul de moli pe litru. Prescurtarea M înseamnă \(\mathrm{mol/L}\).

În problema noastră ai \(25\ \mathrm{mL}\) de soluție de acid clorhidric, scris HCl, cu concentrația declarată \(0{,}1\ \mathrm M\). Numeri aici cantitatea de HCl introdusă, chiar dacă în apă particulele se reorganizează. Un mililitru este a mia parte dintr-un litru.

\[
c=\frac nV\quad\Longrightarrow\quad
n_0=cV=0{,}1\cdot\frac{25}{1000}
=0{,}0025\ \mathrm{mol}.
\]

Un milimol, prescurtat mmol, este a mia parte dintr-un mol. Păstrează pe marginea foii cele două scrieri ale lotului.

\[
\boxed{n_0=2{,}5\ \mathrm{mmol},\qquad
N_0=0{,}0025\cdot6{,}02214076\cdot10^{23}
\approx1{,}506\cdot10^{21}}
\]

Dacă dublezi volumul adăugând doar apă și nu pierzi nimic, același numărător se împarte la un numitor dublu. Concentrația scade la \(0{,}05\ \mathrm M\). Va conta enorm la finalul măsurătorii de aciditate. Instrumentul simte ce găsește local, iar noi încercăm să aflăm cât există în tot vasul.

## 3. Cât poate avansa reacția și cât loc ocupă gazul

### 3.1. Piesa care se termină prima

Dacă o transmisie cere o curea și două roți, poți avea suficiente curele pentru toate echipele și totuși să te oprești din montaj când ai terminat roțile. **Stoechiometria** este aceeași socoteală făcută cu proporțiile din ecuația chimică.

Pentru a avea un exemplu în care chiar rămâne ceva, alocă pe hârtie \(3\ \mathrm{mmol}\) de metan și \(5\ \mathrm{mmol}\) de oxigen. Fie \(\xi\), litera grecească xi, cantitatea de transformări după ecuația scrisă. Se numește avansul reacției. Dacă îl exprimi în milimoli, toate cantitățile din tabel sunt în milimoli.

| Substanță | La început | Schimbare | La finalul ideal |
|---|---:|---:|---:|
| \(\mathrm{CH_4}\) | 3 | \(-\xi\) | 0,5 |
| \(\mathrm{O_2}\) | 5 | \(-2\xi\) | 0 |
| \(\mathrm{CO_2}\) | 0 | \(+\xi\) | 2,5 |
| \(\mathrm{H_2O}\) | 0 | \(+2\xi\) | 5 |

Înainte să completezi ultima coloană, cere să nu apară cantități negative. Din \(3-\xi\geq0\) rezultă \(\xi\leq3\). Din \(5-2\xi\geq0\) rezultă \(\xi\leq2{,}5\). Ca să le respecți pe amândouă, iei limita mai mică.

\[
\boxed{\xi_{\max}=\min\left(\frac31,\frac52\right)
=2{,}5\ \mathrm{mmol}=n_0}
\]

Oxigenul este **reactantul limitativ**, deși aveai mai mulți moli de oxigen decât de metan. La capăt rămân \(3-2{,}5=0{,}5\ \mathrm{mmol}\) de metan. Dacă ai calcula energia pentru tot metanul inițial, ai înmulți răspunsul corect cu \(3/2{,}5=1{,}2\).

Aceasta e limita permisă de inventar pentru singura reacție admisă în model. Într-un sistem real, reacția se poate opri practic mai devreme sau o parte din carbon poate ajunge în alți produși. Mai ales când oxigenul e insuficient, presupunerea că fiecare moleculă consumată arde complet cere atenție. Vom calcula o referință teoretică.

### 3.2. De la loviturile moleculelor la presiune

Avem \(n_0\) moli de dioxid de carbon. Ce volum ar ocupa separat? Un gaz își schimbă volumul dacă îl comprimi sau îl încălzești. Pentru o primă aproximare imaginează-ți puncte care zboară liber între ciocniri și ricoșează fără să piardă energie. Acesta e modelul gazului ideal.

```svg
<svg viewBox="0 0 640 222" role="img" aria-label="Particulă într-o cutie cu latura L și inversarea vitezei normale la perete">
<path class="linie" d="M55 35H291V171H55Z"/>
<path class="linie2" d="M92 143L180 108L166 107 M180 108L170 119 M180 108L286 66L216 40 M236 41L216 40L229 53"/>
<circle class="plin2" cx="286" cy="66" r="5"/>
<path class="ajutor punctat" d="M65 66H278"/>
<path class="ajutor" d="M55 181V202 M291 181V202 M55 192H152 M194 192H291"/>
<text class="centru" x="173" y="198">L</text>
<text x="340" y="53">Spre perete</text><path class="linie2" d="M342 77H526L514 69 M526 77L514 85"/>
<text x="548" y="82">+u</text><text x="340" y="125">După ricoșeu</text>
<path class="linie2" d="M526 148H342L354 140 M342 148L354 156"/><text x="548" y="153">−u</text>
<text class="mic" x="340" y="194">Se schimbă sensul pe orizontală.</text>
</svg>
```

Ia o cutie cubică de latură \(L\). O particulă de masă \(m\) are pe orizontală viteza \(u\) spre dreapta. Produsul dintre masă și viteză se numește impuls. La ricoșeu, impulsul orizontal trece de la \(mu\) la \(-mu\). Peretele primește diferența \(2mu\). Până revine la același perete, particula parcurge pe orizontală \(2L\), în timpul \(2L/u\).

Forța medie este impulsul primit împărțit la durata pe care îl contabilizezi. Presiunea \(p\) este forța împărțită la aria pe care apasă. Pentru această particulă, contribuția la presiune este deci

\[
\frac{2mu}{2L/u}\cdot\frac1{L^2}
=\frac{mu^2}{L^3}=\frac{mu^2}{V}.
\]

Adună pentru toate cele \(N\) particule identice. O bară deasupra unei expresii va însemna media ei. Cele trei direcții sunt echivalente într-un gaz liniștit. Prin teorema lui Pitagora aplicată în spațiu, pătratul vitezei totale \(v\) este suma celor trei pătrate. Prin urmare \(\overline{u^2}=\overline{v^2}/3\). Energia mișcării de translație, adică a deplasării întregii molecule, este \(E_t=mv^2/2\). Obții

\[
pV=\frac{Nm\overline{v^2}}3=\frac23N\overline{E_t}.
\]

Aici intră o punte din fizica statistică. La temperatura absolută \(T\), fiecare direcție liberă de mișcare contribuie în medie cu \(k_BT/2\) la energia de translație clasică. Rezultatul vine din numărarea stărilor accesibile la fiecare viteză. Vom vedea forma distribuției, dar lăsăm deoparte calculul complet al mediei. Cu trei direcții, factorii se reduc.

\[
pV=\frac23N\frac32k_BT=Nk_BT=nN_Ak_BT.
\]

Numești produsul \(N_Ak_B\) constanta gazelor \(R\). Din valorile de mai sus rezultă \(R\approx8{,}31446\ \mathrm{J/(mol\,K)}\).

\[
\boxed{pV=nRT}
\]

### 3.3. Un volum pe care îl poți desena

Alege presiunea de referință de un bar, adică \(100\,000\ \mathrm{Pa}\), și temperatura de \(25\,^\circ\mathrm C\), adică \(298{,}15\ \mathrm K\). Pentru a converti gradele Celsius în kelvini aduni \(273{,}15\), fiindcă scările au origini diferite. Vezi [unitățile și conversiile NIST](https://www.nist.gov/pml/special-publication-811/nist-guide-si-appendix-b-conversion-factors/nist-guide-si-appendix-b8).

Un pascal înseamnă un newton pe metru pătrat. Înmulțit cu un metru cub dă un newton-metru, adică un joule. De aceea obții direct metri cubi dacă folosești pascali și valoarea lui \(R\) de mai sus.

\[
V=\frac{0{,}0025\cdot8{,}31446\cdot298{,}15}{100\,000}
\approx0{,}000061974\ \mathrm{m^3}
=\boxed{61{,}974\ \mathrm{mL}}\quad\text{(rotunjit)}.
\]

Dacă dublezi presiunea la aceeași temperatură, volumul se înjumătățește. Dacă introduci în formulă valoarea în grade Celsius, pierzi tocmai distanța până la zero absolut. Iar dacă moleculele sunt foarte apropiate sau gazul e aproape să se transforme în lichid, dimensiunile și atracțiile dintre ele devin importante. Vom urmări cu atenție mai ales starea apei.

## 4. De ce se încălzește ceva când trebuie întâi să rupi legături

### 4.1. Două coloane în contul de energie

Imaginează-ți o bilă într-o adâncitură. Ca s-o scoți până la margine trebuie să-i dai energie. Dacă o lași să cadă într-o adâncitură mai mare, poate ceda la coborâre mai mult decât ai cheltuit la urcare. La scara moleculelor, adâncimea reprezintă energia necesară ca să desparți atomii legați.

Întoarce-te la desenul metanului. Imaginează-ți un drum ocolit pe care întâi desfaci toate moleculele în atomi gazoși separați. Apoi îi lași să formeze produșii. Dacă pentru o anumită legătură ai plătit energia \(D\) la desfacere, la refacerea exact aceleiași legături între aceleași fragmente recuperezi \(D\). Altfel ai putea repeta ciclul, întorcându-te de fiecare dată în aceeași stare și fabricând energie.

Folosim [energiile medii de legătură din Chemistry LibreTexts](https://chem.libretexts.org/Bookshelves/Physical_and_Theoretical_Chemistry_Textbook_Maps/Physical_Chemistry_%28Fleming%29/03%3A_First_Law_of_Thermodynamics/3.06%3A_Reaction_Enthalpies). Un kilojoule, kJ, înseamnă o mie de jouli. Valorile sunt pentru un mol de legături în fază gazoasă.

| Ce numeri | Câte pe transformare | \(D\) în kJ/mol | Contribuție în kJ/mol de transformări |
|---|---:|---:|---:|
| C–H desfăcute | 4 | 413 | \(+1652\) |
| O=O desfăcute | 2 | 495 | \(+990\) |
| C=O formate în dioxid | 2 | 799 | \(-1598\) |
| O–H formate | 4 | 463 | \(-1852\) |

Coloana pozitivă dă \(1652+990=2642\). Cea negativă dă \(-1598-1852=-3450\). Bilanțul este \(2642-3450=-808\ \mathrm{kJ/mol}\). Pentru lotul nostru, \(0{,}0025\cdot(-808)=-2{,}020\ \mathrm{kJ}\). Semnul minus este văzut dinspre substanțele care reacționează. Ele cedează energie vecinătății.

Un test bun pentru explicația ta e să te întrebi ce ai prezice dacă ai ține cont doar de legăturile rupte. Ai obține o cheltuială mare și ai prezice că mediul se răcește. Câștigul vine la formarea noilor legături. Mai rămâne de înțeles ce măsori când spui că ai încasat diferența.

### 4.2. Unde intră lucrul făcut asupra aerului

Trasează în minte o graniță în jurul materiei urmărite. Ce e înăuntru formează sistemul. Restul este mediul. Energia internă \(U\) include mișcarea dezordonată și interacțiunile particulelor. Căldura \(q\) este energie care traversează granița din cauza unei diferențe de temperatură. O luăm pozitivă când intră. Scriem \(\Delta U=U_{\mathrm{final}}-U_{\mathrm{inițial}}\), cu aceeași convenție pentru orice schimbare \(\Delta\).

Imaginează-ți un piston de arie \(A\). Mediul apasă cu presiunea constantă \(p\), deci cu forța \(pA\). Când gazul împinge pistonul pe distanța \(s\), face un lucru mecanic egal cu forța înmulțită cu distanța. Felia de volum câștigată are baza \(A\) și grosimea \(s\).

\[
W=pAs=p\Delta V,\qquad \Delta U=q-p\Delta V.
\]

Ultima egalitate exprimă conservarea energiei când acesta este singurul lucru mecanic și nu scoți energie prin alte căi. Dacă volumul scade, semnul se inversează singur. Mediul comprimă gazul și îi dă energie.

Pentru un experiment la presiune constantă vrei să citești direct căldura din diferența dintre două stări. Muți termenul cu volumul în stânga și observi că \(p\Delta V=\Delta(pV)\) tocmai fiindcă \(p\) rămâne fixă. Așa apare o mărime nouă, **entalpia** \(H\).

\[
H=U+pV,\qquad \boxed{q_p=\Delta H=\Delta U+p\Delta V}.
\]

Indicele \(p\) îți amintește condiția. Într-un vas rigid, în aceleași ipoteze despre transferuri, ai în schimb \(q_V=\Delta U\). Dacă scoți și energie electrică prin fire, trebuie să o treci separat în bilanț. Vom face asta la pilă.

### 4.3. Cum măsori diferența fără să vizitezi drumul imaginar

Altitudinea câștigată între două puncte este aceeași pe orice traseu. Entalpia are această proprietate fiindcă \(U,p,V\) sunt determinate de starea sistemului. Dacă treci prin punctul intermediar B, în suma \((H_B-H_A)+(H_C-H_B)\) termenii cu B se anulează. Aplicată reacțiilor, observația poartă numele de **legea lui Hess**.

Alegem drept reper elementele în formele lor de referință. Entalpia standard de formare \(\Delta_f H^\circ\) măsoară schimbarea când formezi un mol de substanță din aceste elemente. Cercul indică stările de referință convenite, aici la un bar. Precizăm separat temperatura de \(298{,}15\ \mathrm K\). Oxigenul molecular este deja în forma lui de referință, deci are zero în această coloană prin definiție.

| Substanță și date NIST, seria Chase | \(\Delta_f H^\circ\) în kJ/mol |
|---|---:|
| [Metan gazos](https://webbook.nist.gov/cgi/cbook.cgi?ID=C74828&Mask=1) | −74,87 |
| [Oxigen gazos](https://webbook.nist.gov/cgi/cbook.cgi?ID=C7782447&Mask=1) | 0 |
| [Dioxid de carbon gazos](https://webbook.nist.gov/cgi/cbook.cgi?ID=C124389&Mask=1) | −393,52 |
| [Apă gazoasă](https://webbook.nist.gov/cgi/cbook.cgi?ID=C7732185&Mask=1) | −241,83 |
| [Apă lichidă](https://webbook.nist.gov/cgi/cbook.cgi?ID=C7732185&Mask=2) | −285,83 |

Desfaci imaginar reactanții în elemente, deci schimbi semnul datelor lor de formare. Formezi apoi produșii, fiecare de câte ori cere ecuația. Pentru apă gazoasă obții pe mol de transformări

\[
\begin{aligned}
\Delta_r H^\circ
&=[-393{,}52+2(-241{,}83)]-[-74{,}87+2\cdot0]\\
&=-877{,}18+74{,}87=-802{,}31\ \mathrm{kJ/mol},\\
n_0\Delta_r H^\circ&\approx\boxed{-2{,}006\ \mathrm{kJ}}.
\end{aligned}
\]

Diferența față de estimarea cu legături apare fiindcă vecinii modifică energia fiecărei legături. Tabelul de formare ține cont de molecula concretă. Pentru apă lichidă mai câștigi \(285{,}83-241{,}83=44{,}00\ \mathrm{kJ}\) pe mol de apă prin condensare. Sunt doi moli de apă pe mol de reacție. Rezultatul devine \(-890{,}31\ \mathrm{kJ/mol}\), adică aproximativ \(-2{,}226\ \mathrm{kJ}\) pentru lot.

Datele compară stări aduse la aceeași temperatură. Starea standard a vaporilor este o referință idealizată, chiar dacă apa pură la temperatura și presiunea alese ar prefera să fie lichidă. Nu ai calculat temperatura flăcării. Pentru ea ar trebui să afli cum se împarte energia între produșii fierbinți și ce mai reacționează la acea temperatură.

## 5. Cum aleg particulele o direcție fără să se înțeleagă între ele

### 5.1. O cameră cu două jumătăți

Dacă tot ce ar conta ar fi scăderea entalpiei, de ce s-ar răspândi un gaz ideal într-un spațiu gol? În modelul nostru particulele își pot continua zborul fără să se atragă și fără să piardă energie. Cu toate acestea, dacă scoți un perete despărțitor, aproape sigur vei găsi gaz în ambele jumătăți.

Numerotează patru particule ca să le poți urmări. Pentru fiecare notează S dacă e în stânga și D dacă e în dreapta. O listă completă, cum e SDSD, descrie o posibilitate în modelul nostru. O observație grosieră, cum e „două în stânga”, cuprinde mai multe liste. Numim lista o microstare a modelului, iar observația comună o macrostare.

```text
   toate în stânga          două în fiecare jumătate
       SSSS                 SSDD    SDSD    SDDS
                            DSSD    DSDS    DDSS
```

Pentru fiecare literă ai două opțiuni. Înmulțești pentru că fiecare alegere de până acum se poate continua în ambele feluri. Obții \(2^4=16\) liste. Pentru două particule în stânga poți alege prima particulă în patru feluri și pe următoarea în trei. Ai numărat fiecare pereche de două ori, deci rămân \(4\cdot3/2=6\) liste.

| Particule în stânga | 0 | 1 | 2 | 3 | 4 |
|---|---:|---:|---:|---:|---:|
| Liste posibile | 1 | 4 | 6 | 4 | 1 |

Cu poziții independente și jumătăți egale, fiecare listă are aceeași probabilitate. Șansa să le găsești pe toate în stânga e \(1/16\). Pentru lotul de \(N_0\) particule ar fi \(1/2^{N_0}\). Mai important, aproape toate listele mari au o proporție apropiată de jumătate în stânga. Nu e nevoie ca vreo particulă să știe ce fac celelalte.

### 5.2. De ce apare logaritmul

Vrem o mărime care să crească odată cu numărul de posibilități \(W\) și să se adune când pui alături sisteme independente. Dacă primul are \(W_A\) liste, fiecare poate fi asociată cu oricare dintre cele \(W_B\) ale celuilalt. Listele se înmulțesc. Cum transformi o înmulțire în adunare?

Amintește-ți că \(2^a2^b=2^{a+b}\). Operația inversă ridicării la putere se numește logaritm. De exemplu \(\log_2 16=4\), fiindcă \(2^4=16\). Când baza este numărul \(\mathrm e\approx2{,}71828\), scrii \(\ln\) și spui logaritm natural. Vom vedea imediat de ce această bază face calculele de viteză mai simple. Pentru orice numere pozitive,

\[
\ln(W_AW_B)=\ln W_A+\ln W_B.
\]

Aceasta explică forma **entropiei** \(S\) pentru microstări echiprobabile. Factorul \(k_B\) fixează unitățile și face legătura cu temperatura măsurată. Pentru trecerea de la lista unică la grupul de șase liste,

\[
S=k_B\ln W,\qquad
\Delta S=k_B\ln\frac61
\approx2{,}474\cdot10^{-23}\ \mathrm{J/K}.
\]

Dacă în schimb ridici restricția și permiți toate cele șaisprezece liste, creșterea entropiei ansamblului uniform este \(k_B\ln16\). Sunt întrebări diferite. Prima fixează câte particule vezi în fiecare jumătate. A doua lasă și această observație liberă.

În chimie trebuie să numeri și felurile de a distribui energia între mișcări, rotații și vibrații. Pentru a înțelege de ce intervine temperatura, imaginează-ți un corp mare care primește o cantitate mică de energie. Măsori cu cât crește entropia la fiecare joule primit, la volum și compoziție fixe. Această pantă definește în termodinamică inversul temperaturii absolute, \(1/T\). Justificarea faptului că ea corespunde termometrului cu gaz cere un calcul statistic pe care îl omitem.

Verifică sensul definiției. Dacă energia \(q\) pleacă dintr-un corp cald spre unul rece, cel rece câștigă \(q/T_{\mathrm{rece}}\), cel cald pierde \(q/T_{\mathrm{cald}}\). Pentru același numărător, fracția cu numitor mai mic e mai mare. Totalul crește. Am tratat corpurile ca fiind suficient de mari încât temperaturile să rămână practic fixe.

### 5.3. Cum pui sistemul și camera pe același rând

Revenim la arderea cu vapori. Din aceleași tabele NIST citești entropiile standard pe mol în \(\mathrm{J/(mol\,K)}\). În ordinea metan, oxigen, dioxid de carbon și vapori de apă sunt \(186{,}25\), \(205{,}15\), \(213{,}79\) și \(188{,}84\). Entropia oxigenului nu dispare odată cu alegerea zeroului pentru entalpia de formare. Molecula are în continuare o mulțime de mișcări posibile.

\[
\Delta_r S^\circ=213{,}79+2\cdot188{,}84
-186{,}25-2\cdot205{,}15
=-5{,}08\ \mathrm{J/(mol\,K)}.
\]

Deci entropia substanțelor scade puțin. Cum se împacă asta cu direcția observată? La presiune constantă, fără lucru electric, mediul primește căldura pierdută de sistem. Dacă îl ții la temperatura \(T\), câștigă \(-\Delta H/T\). Pentru fiecare mol de reacție standard găsești \(802310/298{,}15\approx2690{,}96\ \mathrm{J/K}\). Scazi pierderea de \(5{,}08\) și rămân \(2685{,}88\ \mathrm{J/K}\) în plus pentru ansamblu.

Înmulțește bilanțul general cu \(-T\). Semnul se inversează. La temperatură și presiune constante poți lua decizia privind numai stările sistemului. Mărimea folosită se numește **energia liberă Gibbs**.

\[
\begin{aligned}
\Delta S_{\mathrm{total}}&=\Delta S-\frac{\Delta H}{T},\\
-T\Delta S_{\mathrm{total}}&=\Delta H-T\Delta S=\Delta G,\\
G&=H-TS.
\end{aligned}
\]

Un pas cu \(\Delta G<0\) este favorabil în condițiile respective. Dacă e pozitiv, sensul invers este favorabil. La echilibru, un pas infinitezimal permis nu mai oferă un câștig de ordinul întâi. Vom calcula mai târziu cum se schimbă această decizie când se acumulează produși.

\[
\begin{aligned}
\Delta_r G^\circ&=-802{,}31-298{,}15\frac{-5{,}08}{1000}\\
&\approx-800{,}795\ \mathrm{kJ/mol},\\
n_0\Delta_rG^\circ&\approx\boxed{-2{,}002\ \mathrm{kJ}}.
\end{aligned}
\]

Ai împărțit la o mie ca să aduni kilojouli cu kilojouli. Ai obținut o diferență între stări standard pentru lot, utilă ca reper. Ce parte poți trimite într-un circuit? Dacă scoți lucrul electric \(W_{\mathrm{el}}\), în sistem trebuie să intre căldura \(q_p=\Delta H+W_{\mathrm{el}}\), conform conservării energiei. Mediul pierde tocmai această căldură. Cere ca entropia totală să nu scadă.

\[
0\leq\Delta S-\frac{\Delta H+W_{\mathrm{el}}}{T}
\quad\Longrightarrow\quad\boxed{W_{\mathrm{el}}\leq-\Delta G}.
\]

Egalitatea descrie limita reversibilă. La fiecare pas ai putea inversa mersul cu o schimbare oricât de mică a condițiilor. La o viteză utilă apar pierderi. Ca să înțelegi de ce ai uneori nevoie să aștepți chiar și pentru o transformare foarte favorabilă, avem nevoie de un ceas.

## 6. Cum citești mecanismul dintr-o serie de măsurători

### 6.1. Ce măsoară panta

Într-un model separat, imaginează-ți că lotul \(n_0\) se află în volumul inițial de \(25\ \mathrm{mL}\) sub forma unei substanțe A care se transformă în B. Ai deci \(c_0=0{,}1\ \mathrm M\). Ții volumul și temperatura fixe. La momentul \(t\), concentrația lui A este \(c(t)\). Vrei să afli cât va rămâne când programul de pe robot citește din nou senzorul.

Dacă două citiri sunt separate de timpul \(\Delta t\), pierderea medie pe secundă e \(-\Delta c/\Delta t\). Minusul face pozitivă viteza de consum. Micșorează intervalul până când vezi doar o bucățică aproape dreaptă din grafic. Limita raportului este viteza instantanee \(v=-dc/dt\). Simbolul \(dc/dt\) se numește derivată și exprimă panta locală. Găsești construcția geometrică în [Derivate, integrale și ecuații diferențiale](calcul.html).

### 6.2. Când fiecare particulă are același risc de a dispărea

Presupune că, într-un timp foarte scurt \(h\), fiecare particulă A are probabilitatea aproximativă \(kh\) să se transforme, independent de vecine. Litera \(k\) măsoară riscul pe unitatea de timp. Atunci dintr-o concentrație \(c\) pierzi aproximativ \(ckh\). Împărțind la \(h\) și micșorând intervalul, obții

\[
-\frac{dc}{dt}=kc.
\]

Spui că reacția e de **ordinul întâi** în A fiindcă puterea concentrației este unu. Dacă dublezi câte particule ai, dublezi numărul probabil de dispariții în următoarea clipă. Ca să afli ce rămâne după mai mult timp, ai grijă să aplici aceeași fracție la ce a rămas după fiecare pas.

Împarte timpul \(t\) în \(m\) părți. După prima rămâne fracția \(1-kt/m\). După două, pătratul ei. După toate,

\[
c(t)\approx c_0\left(1-\frac{kt}{m}\right)^m.
\]

Când \(m\) crește fără limită, expresia \((1+x/m)^m\) tinde la \(\mathrm e^x\). Poți lua aceasta drept definiția exponențialei. Pentru \(x=1\) obții chiar baza logaritmului natural. Avantajul ei este că în pași foarte mici fracția de creștere coincide la primul ordin cu exponentul mic. Folosești aici \(x=-kt\).

\[
\boxed{c(t)=c_0\mathrm e^{-kt}}.
\]

Ia \(k=0{,}3\ \mathrm{s^{-1}}\). După \(5\ \mathrm s\), exponentul este \(-0{,}3\cdot5=-1{,}5\). Rămân \(0{,}1\mathrm e^{-1{,}5}\approx0{,}02231\ \mathrm M\), deci \(0{,}02231\cdot25\approx0{,}558\ \mathrm{mmol}\). Dacă ai fi folosit viteza inițială \(0{,}03\ \mathrm{M/s}\) pe tot intervalul, ai fi scăzut \(0{,}15\ \mathrm M\) din \(0{,}1\ \mathrm M\). Concentrația negativă îți arată unde a cedat aproximația.

Cât aștepți ca să rămână jumătate? Împarți ecuația la \(c_0\), iei logaritmul și folosești \(\ln(1/2)=-\ln2\).

\[
\mathrm e^{-kt_{1/2}}=\frac12
\quad\Longrightarrow\quad t_{1/2}=\frac{\ln2}{k}
\approx2{,}310\ \mathrm s.
\]

Indiferent de concentrația de la care pornești, următoarea înjumătățire cere același timp.

### 6.3. Când trebuie să se întâlnească doi parteneri

Consideră acum reacția \(\mathrm{A+B\to P}\), cu cantități inițiale egale de A și B, câte \(n_0\). La fiecare pas dispar tot atâtea particule din fiecare, deci concentrațiile rămân egale. Într-un model bine amestecat, fiecare A găsește parteneri proporțional cu concentrația lui B. Înmulțești cu numărul de A disponibile. Ai un produs de concentrații, aici \(c^2\).

\[
-\frac{dc}{dt}=k_2c^2.
\]

Acesta este un caz de **ordin total doi**. Constanta \(k_2\) trebuie să aibă unitatea \(\mathrm{M^{-1}s^{-1}}\) ca rezultatul să fie tot concentrație pe secundă. Nu poți compara direct valorile numerice ale celor două constante. Alegi \(k_2=3\ \mathrm{M^{-1}s^{-1}}\) ca vitezele inițiale să coincidă, \(3\cdot0{,}1^2=0{,}03\ \mathrm{M/s}\).

Cum scapi de pătrat? Uită-te la diferența dintre două valori ale inversului concentrației. Aducerea la același numitor face exact ce îți trebuie.

\[
\frac{1/(c+\Delta c)-1/c}{\Delta t}
=\frac{-\Delta c/\Delta t}{c(c+\Delta c)}
\longrightarrow\frac{k_2c^2}{c^2}=k_2.
\]

Inversul crește cu pantă constantă. Pe o dreaptă, valoarea finală este valoarea inițială plus panta înmulțită cu timpul. Întorci fracția după ce ai adunat.

\[
\frac1{c(t)}=\frac1{c_0}+k_2t,\qquad
\boxed{c(t)=\frac{c_0}{1+k_2c_0t}}.
\]

După aceleași cinci secunde ai \(0{,}1/(1+3\cdot0{,}1\cdot5)=0{,}04\ \mathrm M\). Au rămas \(1\ \mathrm{mmol}\) de A. La jumătate, numitorul trebuie să fie doi, deci \(t_{1/2}=1/(k_2c_0)\approx3{,}333\ \mathrm s\). Dacă pornești cu jumătate din concentrație, timpul se dublează.

```svg
<svg viewBox="0 0 640 298" role="img" aria-label="Concentrația lui A în mol/L">
<text class="mic centru" x="320" y="18">Concentrația lui A în mol/L</text>
<path class="ajutor" d="M68 54V238H614"/>
<path class="ajutor" d="M68 238v5"/>
<text class="mic centru" x="68" y="260">0</text>
<path class="ajutor" d="M176 238v5"/>
<text class="mic centru" x="176" y="260">2</text>
<path class="ajutor" d="M284 238v5"/>
<text class="mic centru" x="284" y="260">4</text>
<path class="ajutor" d="M392 238v5"/>
<text class="mic centru" x="392" y="260">6</text>
<path class="ajutor" d="M500 238v5"/>
<text class="mic centru" x="500" y="260">8</text>
<path class="ajutor" d="M608 238v5"/>
<text class="mic centru" x="608" y="260">10</text>
<text class="mic centru" x="32" y="242">0</text>
<path class="ajutor" d="M62 238h6"/>
<text class="mic centru" x="32" y="154.5">0,05</text>
<path class="ajutor" d="M62 150.5h6"/>
<text class="mic centru" x="32" y="67">0,1</text>
<path class="ajutor" d="M62 63h6"/>
<path class="linie" d="M96 39h38"/>
<text class="mic centru" x="222" y="43">ordinul întâi</text>
<path class="linie" d="M68.00,63.00 73.40,68.17 78.80,73.19 84.20,78.06 89.60,82.79 95.00,87.38 100.40,91.83 105.80,96.15 111.20,100.34 116.60,104.41 122.00,108.36 127.40,112.19 132.80,115.91 138.20,119.52 143.60,123.02 149.00,126.42 154.40,129.71 159.80,132.91 165.20,136.02 170.60,139.03 176.00,141.96 181.40,144.80 186.80,147.55 192.20,150.22 197.60,152.82 203.00,155.34 208.40,157.78 213.80,160.15 219.20,162.45 224.60,164.68 230.00,166.85 235.40,168.95 240.80,170.99 246.20,172.97 251.60,174.90 257.00,176.76 262.40,178.57 267.80,180.33 273.20,182.03 278.60,183.69 284.00,185.29 289.40,186.85 294.80,188.36 300.20,189.83 305.60,191.25 311.00,192.63 316.40,193.97 321.80,195.27 327.20,196.54 332.60,197.76 338.00,198.95 343.40,200.11 348.80,201.23 354.20,202.31 359.60,203.37 365.00,204.39 370.40,205.38 375.80,206.35 381.20,207.28 386.60,208.19 392.00,209.07 397.40,209.93 402.80,210.76 408.20,211.56 413.60,212.34 419.00,213.10 424.40,213.84 429.80,214.55 435.20,215.24 440.60,215.92 446.00,216.57 451.40,217.20 456.80,217.82 462.20,218.41 467.60,218.99 473.00,219.56 478.40,220.10 483.80,220.63 489.20,221.14 494.60,221.64 500.00,222.12 505.40,222.59 510.80,223.05 516.20,223.49 521.60,223.92 527.00,224.34 532.40,224.74 537.80,225.13 543.20,225.51 548.60,225.88 554.00,226.24 559.40,226.59 564.80,226.92 570.20,227.25 575.60,227.57 581.00,227.88 586.40,228.18 591.80,228.47 597.20,228.75 602.60,229.02 608.00,229.29"/>
<path class="linie2 punctat" d="M366 39h38"/>
<text class="mic centru" x="492" y="43">ordinul doi</text>
<path class="linie2 punctat" d="M68.00,63.00 73.40,68.10 78.80,72.91 84.20,77.45 89.60,81.75 95.00,85.83 100.40,89.69 105.80,93.37 111.20,96.87 116.60,100.20 122.00,103.38 127.40,106.42 132.80,109.32 138.20,112.10 143.60,114.76 149.00,117.31 154.40,119.76 159.80,122.11 165.20,124.36 170.60,126.54 176.00,128.62 181.40,130.64 186.80,132.58 192.20,134.45 197.60,136.26 203.00,138.00 208.40,139.69 213.80,141.31 219.20,142.89 224.60,144.42 230.00,145.89 235.40,147.33 240.80,148.71 246.20,150.06 251.60,151.37 257.00,152.63 262.40,153.87 267.80,155.06 273.20,156.22 278.60,157.35 284.00,158.45 289.40,159.52 294.80,160.57 300.20,161.58 305.60,162.57 311.00,163.53 316.40,164.47 321.80,165.39 327.20,166.28 332.60,167.15 338.00,168.00 343.40,168.83 348.80,169.64 354.20,170.43 359.60,171.21 365.00,171.96 370.40,172.70 375.80,173.42 381.20,174.13 386.60,174.82 392.00,175.50 397.40,176.16 402.80,176.81 408.20,177.45 413.60,178.07 419.00,178.68 424.40,179.28 429.80,179.86 435.20,180.43 440.60,181.00 446.00,181.55 451.40,182.09 456.80,182.62 462.20,183.14 467.60,183.65 473.00,184.15 478.40,184.65 483.80,185.13 489.20,185.60 494.60,186.07 500.00,186.53 505.40,186.98 510.80,187.42 516.20,187.86 521.60,188.28 527.00,188.70 532.40,189.12 537.80,189.52 543.20,189.92 548.60,190.32 554.00,190.70 559.40,191.08 564.80,191.46 570.20,191.83 575.60,192.19 581.00,192.55 586.40,192.90 591.80,193.24 597.20,193.58 602.60,193.92 608.00,194.25"/>
<text class="mic centru" x="320" y="285">timp în secunde</text>
</svg>
```

Dacă ai date experimentale, încearcă două desene. Pentru primul ordin, \(\ln(c/c_0)=-kt\) este o dreaptă. Pentru al doilea caz, \(1/c\) e o dreaptă. O potrivire bună îți spune ce lege descrie datele în intervalul măsurat. Mai multe mecanisme pot da aceeași lege. În particular, dacă B este atât de abundent încât concentrația lui aproape nu se modifică, produsul \(k_2c_B\) pare o singură constantă și A pare să dispară după primul model. De aceea nu citești automat ordinul din coeficienții ecuației globale.

## 7. De ce pornește chibritul când îl freci

### 7.1. Obstacolul dintre două stări

Închipuie-ți că urmărești o singură întâlnire între două molecule. Ca să schimbe partenerii, trebuie să se apropie cu orientarea potrivită. Pot ajunge într-o configurație în care legăturile vechi sunt deja slăbite, iar cele noi încă nu compensează costul. Vecinătatea vârfului de pe acest drum se numește stare de tranziție.

În desen, înălțimea față de plecare reprezintă un obstacol energetic. Deplasarea pe orizontală înseamnă progresul rearanjării, fără să pretindă că etapele durează la fel. Curbele sunt modele geometrice pentru două drumuri imaginare cu aceleași capete.

```svg
<svg viewBox="0 0 640 298" role="img" aria-label="Energie relativă în unități arbitrare">
<text class="mic centru" x="320" y="18">Energie relativă în unități arbitrare</text>
<path class="ajutor" d="M68 54V238H614"/>
<text class="mic centru" x="32" y="232.278">-30</text>
<path class="ajutor" d="M62 228.278h6"/>
<text class="mic centru" x="32" y="173.944">0</text>
<path class="ajutor" d="M62 169.944h6"/>
<text class="mic centru" x="32" y="115.611">30</text>
<path class="ajutor" d="M62 111.611h6"/>
<text class="mic centru" x="32" y="76.7222">50</text>
<path class="ajutor" d="M62 72.7222h6"/>
<path class="linie" d="M96 39h38"/>
<text class="mic centru" x="222" y="43">fără catalizator</text>
<path class="linie" d="M68.00,169.94 73.40,169.83 78.80,169.49 84.20,168.94 89.60,168.18 95.00,167.22 100.40,166.08 105.80,164.76 111.20,163.27 116.60,161.63 122.00,159.83 127.40,157.90 132.80,155.83 138.20,153.65 143.60,151.35 149.00,148.94 154.40,146.45 159.80,143.87 165.20,141.22 170.60,138.50 176.00,135.72 181.40,132.90 186.80,130.04 192.20,127.15 197.60,124.25 203.00,121.33 208.40,118.42 213.80,115.51 219.20,112.63 224.60,109.77 230.00,106.94 235.40,104.17 240.80,101.45 246.20,98.80 251.60,96.22 257.00,93.72 262.40,91.32 267.80,89.02 273.20,86.83 278.60,84.77 284.00,82.83 289.40,81.04 294.80,79.39 300.20,77.91 305.60,76.59 311.00,75.44 316.40,74.49 321.80,73.73 327.20,73.18 332.60,72.84 338.00,72.72 343.40,72.91 348.80,73.45 354.20,74.34 359.60,75.55 365.00,77.08 370.40,78.90 375.80,81.02 381.20,83.39 386.60,86.03 392.00,88.90 397.40,92.00 402.80,95.30 408.20,98.80 413.60,102.48 419.00,106.32 424.40,110.31 429.80,114.44 435.20,118.69 440.60,123.04 446.00,127.48 451.40,131.99 456.80,136.57 462.20,141.19 467.60,145.84 473.00,150.50 478.40,155.16 483.80,159.81 489.20,164.43 494.60,169.01 500.00,173.52 505.40,177.96 510.80,182.31 516.20,186.56 521.60,190.69 527.00,194.68 532.40,198.52 537.80,202.20 543.20,205.70 548.60,209.00 554.00,212.10 559.40,214.97 564.80,217.61 570.20,219.98 575.60,222.10 581.00,223.92 586.40,225.45 591.80,226.66 597.20,227.55 602.60,228.09 608.00,228.28"/>
<path class="linie2 punctat" d="M366 39h38"/>
<text class="mic centru" x="492" y="43">cu catalizator</text>
<path class="linie2 punctat" d="M68.00,169.94 73.40,169.88 78.80,169.67 84.20,169.34 89.60,168.88 95.00,168.31 100.40,167.63 105.80,166.83 111.20,165.94 116.60,164.95 122.00,163.88 127.40,162.72 132.80,161.48 138.20,160.16 143.60,158.79 149.00,157.34 154.40,155.85 159.80,154.30 165.20,152.71 170.60,151.08 176.00,149.41 181.40,147.72 186.80,146.00 192.20,144.27 197.60,142.53 203.00,140.78 208.40,139.03 213.80,137.29 219.20,135.55 224.60,133.84 230.00,132.14 235.40,130.48 240.80,128.85 246.20,127.26 251.60,125.71 257.00,124.21 262.40,122.77 267.80,121.39 273.20,120.08 278.60,118.84 284.00,117.68 289.40,116.60 294.80,115.61 300.20,114.72 305.60,113.93 311.00,113.24 316.40,112.67 321.80,112.22 327.20,111.88 332.60,111.68 338.00,111.61 343.40,111.75 348.80,112.16 354.20,112.82 359.60,113.73 365.00,114.88 370.40,116.25 375.80,117.83 381.20,119.62 386.60,121.59 392.00,123.74 397.40,126.07 402.80,128.55 408.20,131.17 413.60,133.93 419.00,136.81 424.40,139.81 429.80,142.90 435.20,146.08 440.60,149.35 446.00,152.68 451.40,156.06 456.80,159.49 462.20,162.96 467.60,166.45 473.00,169.94 478.40,173.44 483.80,176.93 489.20,180.39 494.60,183.82 500.00,187.21 505.40,190.54 510.80,193.80 516.20,196.99 521.60,200.08 527.00,203.08 532.40,205.96 537.80,208.72 543.20,211.34 548.60,213.82 554.00,216.14 559.40,218.30 564.80,220.27 570.20,222.06 575.60,223.64 581.00,225.01 586.40,226.16 591.80,227.07 597.20,227.73 602.60,228.14 608.00,228.28"/>
<text class="mic centru" x="320" y="285">progresul rearanjării</text>
</svg>
```

Poți coborî mult la capăt și totuși să ai de urcat la început. La un chibrit de siguranță, frecarea pune în contact materiale de pe suprafețele potrivite și produce încălzire locală. Primele transformări eliberează energie, încălzesc regiunea vecină și permit continuarea reacțiilor dacă energia eliberată compensează pierderile. Vezi [explicația Royal Society of Chemistry despre chibrituri](https://edu.rsc.org/download?ac=13209#page=1). Acum putem calcula sensibilitatea unei viteze la încălzire, fără să avem nevoie de compoziția chibritului.

### 7.2. Ce înseamnă coada unei distribuții

La aceeași temperatură, particulele schimbă permanent energie prin ciocniri. Dacă le-ai fotografia, unele s-ar mișca încet, altele repede. Împarte axa energiilor în intervale înguste. Pentru fiecare interval împarte fracția de particule găsite acolo la lățimea intervalului. Obții o înălțime pentru care aria dreptunghiului este chiar fracția căutată. Fă intervalele tot mai înguste și obții o curbă de densitate. Aria totală de sub ea este unu.

De unde vine forma? Dacă o particulă ia energia \(\varepsilon\) de la restul unui sistem mare, restul pierde aproximativ entropia \(\varepsilon/T\). Din \(S=k_B\ln W\), diferența entropiilor este \(k_B\) înmulțit cu logaritmul raportului numerelor de posibilități. Întoarce logaritmul cu exponențiala. Pentru o anumită stare a particulei, ponderea relativă față de o stare cu energia zero este

\[
\frac{W_{\mathrm{rest}}(\varepsilon)}{W_{\mathrm{rest}}(0)}
\approx\mathrm e^{-\varepsilon/(k_BT)}.
\]

Acesta este factorul Boltzmann. Ca să găsești câte particule au o anumită energie de translație, mai ai de numărat câte viteze diferite duc acolo. Un punct cu coordonatele date de cele trei componente ale vitezei stă pe o sferă de rază \(v\) dacă modulul vitezei este \(v\). Un strat subțire de grosime \(dv\) are volum proporțional cu \(v^2dv\). Din \(\varepsilon=mv^2/2\) rezultă pentru schimbări mici \(d\varepsilon=mv\,dv\), deoarece la dezvoltarea pătratului termenul cu \(dv^2\) devine neglijabil. Rămâne un factor proporțional cu \(v\), adică cu \(\sqrt{\varepsilon}\).

Scrie energia pe mol \(E=N_A\varepsilon\). Produsul \(N_Ak_B\) este \(R\). Densitatea energiilor de translație pentru gazul ideal clasic, numită distribuția Maxwell–Boltzmann a energiilor, devine

\[
f_T(E)=\frac{2}{\sqrt{\pi}}\,
\frac{\sqrt E}{(RT)^{3/2}}\mathrm e^{-E/(RT)}.
\]

Factorul din față face aria egală cu unu. Am sărit evaluarea exactă a ariei, care folosește integrala funcției clopot \(\mathrm e^{-x^2}\). Poți aproxima orice bucată de arie adunând produsele \(f_T(E)\Delta E\) pe fâșii tot mai înguste. În desen, temperatura mai mare mută o parte din arie spre dreapta. Am ales pentru comparația vizuală și o temperatură dublă, ca să distingi clar curbele.

```svg
<svg viewBox="0 0 640 298" role="img" aria-label="Densitatea probabilității în mol/kJ">
<text class="mic centru" x="320" y="18">Densitatea probabilității în mol/kJ</text>
<path class="ajutor" d="M68 54V238H614"/>
<path class="ajutor" d="M68 238v5"/>
<text class="mic centru" x="68" y="260">0</text>
<path class="ajutor" d="M203 238v5"/>
<text class="mic centru" x="203" y="260">5</text>
<path class="ajutor" d="M338 238v5"/>
<text class="mic centru" x="338" y="260">10</text>
<path class="ajutor" d="M473 238v5"/>
<text class="mic centru" x="473" y="260">15</text>
<path class="ajutor" d="M608 238v5"/>
<text class="mic centru" x="608" y="260">20</text>
<text class="mic centru" x="32" y="242">0</text>
<path class="ajutor" d="M62 238h6"/>
<text class="mic centru" x="32" y="154.5">0,1</text>
<path class="ajutor" d="M62 150.5h6"/>
<text class="mic centru" x="32" y="67">0,2</text>
<path class="ajutor" d="M62 63h6"/>
<path class="linie" d="M96 39h38"/>
<text class="mic centru" x="222" y="43">298 K</text>
<path class="linie" d="M68.00,238.00 68.05,226.69 68.22,215.43 68.49,204.28 68.86,193.30 69.35,182.52 69.94,172.02 70.65,161.82 71.46,151.99 72.37,142.56 73.40,133.56 74.53,125.05 75.78,117.05 77.13,109.59 78.58,102.69 80.15,96.38 81.82,90.67 83.61,85.58 85.50,81.11 87.49,77.27 89.60,74.05 91.81,71.46 94.14,69.48 96.57,68.10 99.10,67.32 101.75,67.10 104.50,67.43 107.37,68.29 110.34,69.65 113.41,71.48 116.60,73.74 119.89,76.42 123.30,79.48 126.81,82.88 130.42,86.60 134.15,90.59 137.98,94.82 141.93,99.27 145.98,103.89 150.13,108.65 154.40,113.53 158.77,118.49 163.26,123.51 167.85,128.56 172.54,133.61 177.35,138.64 182.26,143.62 187.29,148.54 192.42,153.38 197.65,158.13 203.00,162.76 208.45,167.26 214.02,171.63 219.69,175.85 225.46,179.92 231.35,183.82 237.34,187.57 243.45,191.14 249.66,194.54 255.97,197.78 262.40,200.84 268.93,203.74 275.58,206.47 282.33,209.04 289.18,211.44 296.15,213.70 303.22,215.80 310.41,217.76 317.70,219.57 325.09,221.26 332.60,222.82 340.21,224.26 347.94,225.59 355.77,226.80 363.70,227.92 371.75,228.94 379.90,229.87 388.17,230.72 396.54,231.50 405.01,232.20 413.60,232.83 422.29,233.40 431.10,233.92 440.01,234.39 449.02,234.80 458.15,235.18 467.38,235.51 476.73,235.81 486.18,236.08 495.73,236.32 505.40,236.53 515.17,236.71 525.06,236.88 535.05,237.02 545.14,237.15 555.35,237.26 565.66,237.36 576.09,237.45 586.62,237.52 597.25,237.59 608.00,237.65"/>
<path class="linie2 punctat" d="M366 39h38"/>
<text class="mic centru" x="492" y="43">596 K</text>
<path class="linie2 punctat" d="M68.00,238.00 68.05,234.00 68.22,230.01 68.49,226.04 68.86,222.09 69.35,218.19 69.94,214.33 70.65,210.53 71.46,206.79 72.37,203.13 73.40,199.56 74.53,196.07 75.78,192.68 77.13,189.40 78.58,186.22 80.15,183.17 81.82,180.24 83.61,177.44 85.50,174.78 87.49,172.26 89.60,169.88 91.81,167.65 94.14,165.57 96.57,163.64 99.10,161.86 101.75,160.24 104.50,158.78 107.37,157.47 110.34,156.32 113.41,155.33 116.60,154.49 119.89,153.81 123.30,153.27 126.81,152.89 130.42,152.65 134.15,152.55 137.98,152.59 141.93,152.77 145.98,153.07 150.13,153.51 154.40,154.06 158.77,154.73 163.26,155.51 167.85,156.39 172.54,157.38 177.35,158.45 182.26,159.62 187.29,160.86 192.42,162.19 197.65,163.58 203.00,165.03 208.45,166.55 214.02,168.11 219.69,169.72 225.46,171.38 231.35,173.06 237.34,174.78 243.45,176.52 249.66,178.28 255.97,180.05 262.40,181.83 268.93,183.62 275.58,185.40 282.33,187.18 289.18,188.96 296.15,190.72 303.22,192.46 310.41,194.19 317.70,195.89 325.09,197.57 332.60,199.22 340.21,200.84 347.94,202.43 355.77,203.99 363.70,205.51 371.75,206.99 379.90,208.44 388.17,209.84 396.54,211.21 405.01,212.53 413.60,213.81 422.29,215.05 431.10,216.24 440.01,217.40 449.02,218.51 458.15,219.58 467.38,220.60 476.73,221.59 486.18,222.53 495.73,223.43 505.40,224.30 515.17,225.12 525.06,225.91 535.05,226.65 545.14,227.37 555.35,228.04 565.66,228.68 576.09,229.29 586.62,229.87 597.25,230.41 608.00,230.93"/>
<text class="mic centru" x="320" y="285">energie în kJ/mol</text>
</svg>
```

### 7.3. Ce calculezi cu legea lui Arrhenius

Pentru multe reacții, pe un interval limitat de temperaturi, constanta de viteză se descrie bine prin relația lui Arrhenius. Se numește energie de activare \(E_a\) parametrul care măsoară sensibilitatea la temperatură. Factorul \(A\) din față cuprinde, în modelul simplu, frecvența încercărilor și cât de potrivite sunt orientările. Are unitățile lui \(k\).

\[
\boxed{k(T)=A\mathrm e^{-E_a/(RT)}}.
\]

Există un model simplu în care vezi exact de unde ar veni această exponențială. Dacă energia disponibilă pentru pasul decisiv are densitatea \(\mathrm e^{-E/(RT)}/(RT)\), translatează toate fâșiile de la zero până la infinit spre dreapta cu \(E_a\). Fiecare înălțime se înmulțește cu \(\mathrm e^{-E_a/(RT)}\). Aria de după prag este chiar acel factor. Uită-te din nou la distribuția de translație. Ea conține și \(\sqrt E\), deci argumentul nu mai dă aceeași arie. În reacții reale mai contează mișcarea relativă, coliziunile și energia internă. Legea lui Arrhenius este o descriere a vitezei observate, cu parametri determinați experimental.

Pentru reacția noastră ipotetică alegem \(E_a=50\ \mathrm{kJ/mol}\) și \(T_0=298\ \mathrm K\), ușor diferită de temperatura tabelelor. Folosești jouli în numărător.

\[
\frac{E_a}{RT_0}=\frac{50000}{8{,}31446\cdot298}
\approx20{,}180,\qquad
\frac{k(T_0)}A\approx1{,}722\cdot10^{-9}.
\]

Pentru comparație, aria distribuției de translație de la același prag în sus este aproximativ \(8{,}939\cdot10^{-9}\), calculată numeric. Pe un grafic obișnuit, o asemenea coadă pare lipită de axă. O fracție minusculă poate conta când numărul încercărilor e uriaș.

Cum afli viteza la \(308\ \mathrm K\) fără să cunoști \(A\)? Împarți cele două legi presupunând că \(A\) și \(E_a\) rămân constante. La împărțirea puterilor scazi exponenții.

\[
\frac{k(T)}{k(T_0)}
=\exp\left[\frac{E_a}{R}\left(\frac1{T_0}-\frac1T\right)\right]
\approx\boxed{1{,}926}\quad(T=308\ \mathrm K).
\]

Aici \(\exp(x)\) înseamnă \(\mathrm e^x\). Dacă la \(298\ \mathrm K\) constanta de ordin întâi era \(0{,}3\ \mathrm{s^{-1}}\), acum este aproximativ \(0{,}578\ \mathrm{s^{-1}}\). La concentrații identice, vitezele au același raport. După ce una dintre probe a consumat mai mult A, trebuie să incluzi și concentrațiile.

Pornește de la \(298\ \mathrm K\) și \(50\ \mathrm{kJ/mol}\), urcă la \(308\ \mathrm K\), apoi schimbă energia de activare și compară curba energiilor cu raportul vitezelor față de \(298\ \mathrm K\).

[[DEMO:arrhenius]]

Un **catalizator** participă la pași intermediari și este regenerat în bilanțul ciclului. Poate oferi un drum cu obstacole mai mici. Dacă în model reduci \(E_a\) de la \(50\) la \(40\ \mathrm{kJ/mol}\) păstrând același \(A\), la \(298\ \mathrm K\) raportul este \(\exp[10000/(R\cdot298)]\approx56{,}60\). În realitate se poate modifica și \(A\). Capetele drumului rămân aceleași. Acesta e motivul pentru care un catalizator poate grăbi apropierea de echilibru fără să schimbe poziția lui.

## 8. Când două reacții rapide dau împreună o linie orizontală

### 8.1. Cât B se adună dacă se poate întoarce în A

Redeschide modelul de ordin întâi. Acum și B se poate transforma în A. Săgeata dublă \(\mathrm{A\rightleftharpoons B}\) îți amintește că ambele sensuri funcționează simultan. Alegem \(k_d=0{,}3\ \mathrm{s^{-1}}\) pentru sensul direct și \(k_i=0{,}1\ \mathrm{s^{-1}}\) pentru cel invers, la \(298\ \mathrm K\). Pornești cu tot lotul în A.

Notează cu \(b\) fracția aflată în B. Rămâne \(1-b\) în A. Fiecare transformare directă adaugă la B și fiecare transformare inversă scade din B. Prin urmare,

\[
\frac{db}{dt}=k_d(1-b)-k_i b=k_d-(k_d+k_i)b.
\]

La început, \(b=0\) și viteza inversă e nulă. Pe măsură ce B se adună, primul termen de producție scade, iar consumul crește. Când derivata se anulează, găsești fracția de echilibru \(b_*\).

\[
b_*=\frac{k_d}{k_d+k_i}=\frac{0{,}3}{0{,}4}=0{,}75.
\]

Ai \(0{,}75\cdot2{,}5=1{,}875\ \mathrm{mmol}\) de B și \(0{,}625\ \mathrm{mmol}\) de A. Pe secundă se transformă în medie \(0{,}3\cdot0{,}625=0{,}1875\ \mathrm{mmol}\) în sens direct și \(0{,}1\cdot1{,}875=0{,}1875\ \mathrm{mmol}\) în sens invers. Acesta e **echilibrul dinamic**. Dacă ai marca unele particule fără să le schimbi comportamentul, le-ai vedea trecând în continuare dintr-o familie în alta.

Vrei și forma curbei? Urmărește cât lipsește până la echilibru, \(y=b_*-b\). Deoarece \(b_*\) este constant, viteza lui \(y\) este opusul vitezei lui \(b\). Înlocuiești \(k_d=(k_d+k_i)b_*\) și recunoști legea de ordin întâi.

\[
\frac{dy}{dt}=-(k_d+k_i)y,\qquad
b(t)=b_*\left(1-\mathrm e^{-(k_d+k_i)t}\right).
\]

Am folosit \(y(0)=b_*\). La cinci secunde ai \(0{,}75(1-\mathrm e^{-2})\approx0{,}6485\), sub valoarea finală. Dacă dublezi ambele constante, fracția finală rămâne identică și ajungi la același punct în jumătate din timp.

Pornește cu \(100\%\) A, cu \(k_d=0{,}3\) și \(k_i=0{,}1\) pe secundă, dublează ambele constante și apoi schimbă numai una dintre ele.

[[DEMO:echilibru]]

### 8.2. De ce apar concentrațiile în energia disponibilă

În modelul nostru, la echilibru \(k_dc_A=k_ic_B\). Deci raportul \(c_B/c_A=k_d/k_i=3\). Ce faci când nu cunoști drumul, iar reacția are mai mulți pași? Revino la numărarea posibilităților.

Imaginează-ți o moleculă care poate ocupa oricare dintre multe căsuțe de volum egal. Dacă dublezi volumul, dublezi posibilitățile ei de poziție. Pentru \(N\) molecule independente, factorul devine \(2^N\). Creșterea entropiei este \(k_B\ln(2^N)=Nk_B\ln2\). Pe mol, aceasta înseamnă \(R\ln2\). La temperatura fixă, pentru un gaz ideal entalpia nu se schimbă prin această diluare. Energia Gibbs pe mol scade cu \(RT\ln2\).

Înlocuiește dublarea cu orice raport de volume. Cum concentrația variază invers cu volumul, apare un semn schimbat pentru logaritmul concentrației. Pentru a compara stări, împarți concentrația la o concentrație de referință. Raportul nu are unitate și poți lua logaritmul lui fără să conteze dacă ai lucrat în litri sau în metri cubi.

Forma generală folosește **activitatea** \(a\), o măsură fără unitate a concentrației efective. Pentru soluții ideale diluate iei \(a\approx c/c^\circ\), cu \(c^\circ=1\ \mathrm M\). Pentru un gaz ideal dintr-un amestec iei \(a=p_i/p^\circ\), unde \(p_i\) este presiunea pe care ar exercita-o singur în același volum. Pentru un solid pur în starea lui de referință iei activitatea unu.

Energia Gibbs adăugată pe mol când mai introduci foarte puțin dintr-o componentă la temperatură și presiune fixe se numește **potențial chimic**, \(\mu\). Argumentul cu volumul ne dă dependența logaritmică pentru gazul ideal. Extinderea riguroasă la amestecuri cere să urmărești separat variația fiecărei componente. O rezumăm prin

\[
\mu_i=\mu_i^\circ+RT\ln a_i.
\]

Dacă transformi A în B, scoți un mol de A pentru fiecare mol de B adăugat. Diferența locală pe mol de reacție este \(\mu_B-\mu_A\). Logaritmii se scad, deci în interiorul logaritmului activitățile se împart. Dacă apar doi B, apare \(2\ln a_B=\ln(a_B^2)\). Așa obții **câtul de reacție** \(Q\), produsul activităților produșilor împărțit la cel al reactanților, fiecare ridicată la coeficientul ei.

\[
Q_{\mathrm{A\rightleftharpoons B}}=\frac{a_B}{a_A},
\qquad Q_{\mathrm{ardere}}=
\frac{a_{\mathrm{CO_2}}a_{\mathrm{H_2O}}^2}
{a_{\mathrm{CH_4}}a_{\mathrm{O_2}}^2},
\qquad \Delta_rG=\Delta_rG^\circ+RT\ln Q.
\]

### 8.3. De unde vine constanta de echilibru

La echilibru, dacă o transformare minusculă într-un sens ar mai scădea energia Gibbs, sistemul ar continua să evolueze în acel sens. Deci \(\Delta_rG=0\) pentru reacția reversibilă aflată la echilibru în interiorul domeniului permis. Numești \(K\) valoarea lui \(Q\) acolo. Muți termenul cu logaritmul și înlocuiești apoi în ecuația generală.

\[
\boxed{\Delta_rG^\circ=-RT\ln K},\qquad
\boxed{\Delta_rG=RT\ln(Q/K)}.
\]

Pentru A și B ideale, \(K=3\), deci \(\Delta_rG^\circ=-8{,}31446\cdot298\ln3\approx-2{,}722\ \mathrm{kJ/mol}\). Pentru arderea cu vapori la temperatura tabelelor, împarți logaritmul natural la \(\ln10\) ca să obții exponentul în baza zece.

\[
\log_{10}K=\frac{800795{,}398}{R\cdot298{,}15\ln10}
\approx140{,}29,\qquad K\approx1{,}96\cdot10^{140}.
\]

Asta explică de ce folosim adesea limita stoechiometrică pentru o transformare atât de favorabilă. Numărul nu măsoară durata. Pentru o variație mare a compoziției, nici energia efectivă nu se află în general înmulțind valoarea inițială a lui \(\Delta_rG\) cu tot avansul. Aduni contribuțiile pașilor mici pe măsură ce se schimbă \(Q\).

Dacă la echilibru dublezi brusc concentrația lui B păstrând-o pe a lui A, \(Q\) sare de la \(3\) la \(6\). Logaritmul lui \(Q/K=2\) este pozitiv. Sensul invers devine favorabil și consumă o parte din B. Aceasta este explicația principiului lui **Le Chatelier** pentru schimbarea compoziției. Dacă dublezi ambele concentrații, raportul rămâne trei și nu ai acest efect.

La o comprimare izotermă a unor gaze ideale, toate presiunile parțiale sunt înmulțite cu același factor. În ecuația arderii cu vapori ai trei puteri sus și trei jos. Factorii se anulează. Dacă apa este lichid pur, activitatea ei rămâne practic fixă și concluzia se schimbă. Dacă schimbi temperatura, poți schimba chiar \(K\). Din \(\ln K=\Delta_rS^\circ/R-\Delta_rH^\circ/(RT)\), presupunând entalpia și entropia aproape constante pe un interval mic, încălzirea scade \(K\) pentru o reacție cu entalpie negativă. Ambele sensuri pot deveni mai rapide în același timp.

## 9. Cum afli câți moli de acid au fost în vas

### 9.1. Ce se transferă în apă

Un atom obișnuit de hidrogen care și-a pierdut electronul rămâne cu un nucleu format dintr-un proton. Îl scrii \(\mathrm{H^+}\). În apă, protonul este preluat de moleculele din jur. Folosim \(\mathrm{H_3O^+}\), ionul hidroniu, ca reprezentare simplă a unui proton preluat de o moleculă de apă.

În definiția Brønsted–Lowry, un acid poate ceda un proton, iar o bază îl poate primi. În soluția noastră, HCl cedează practic întreaga cantitate disponibilă apei. De aceea îl numim acid tare. Un acid slab ar ceda doar o parte la aceeași concentrație. Tăria descrie tendința de transfer, în timp ce concentrația măsoară cât ai introdus pe litru.

\[
\mathrm{HCl+H_2O\longrightarrow H_3O^++Cl^-}.
\]

Ionul clorură \(\mathrm{Cl^-}\) echilibrează sarcina pozitivă. Hidroxidul de sodiu, \(\mathrm{NaOH}\), furnizează în soluție ioni de sodiu \(\mathrm{Na^+}\) și ioni hidroxid \(\mathrm{OH^-}\). Hidroxidul poate primi protonul suplimentar al hidroniului. Dacă urmărești numai particulele care se schimbă, rămâne ecuația **neutralizării**.

\[
\mathrm{H_3O^++OH^-\longrightarrow 2H_2O}.
\]

Sunt patru hidrogeni și doi oxigeni de fiecare parte. Sarcina inițială este \(+1-1=0\). Sodiul și clorura rămân în soluție. Le spunem ioni spectatori pentru această ecuație. Îi vom folosi totuși imediat ca să verificăm sarcina totală.

### 9.2. De ce pH-ul neutru are o valoare finită

Două molecule de apă pot schimba un proton chiar și fără acid adăugat. Una devine hidroniu și cealaltă hidroxid. Reacția inversă le reface. Folosești exact regula pentru \(K\) învățată mai sus, luând activitatea apei lichide aproape de unu.

\[
\mathrm{2H_2O\rightleftharpoons H_3O^++OH^-},\qquad
K_w=a_{\mathrm{H_3O^+}}a_{\mathrm{OH^-}}
\approx10^{-14}.
\]

Aceasta este valoarea rotunjită folosită la \(25\,^\circ\mathrm C\) în [modelul de autoionizare a apei din OpenStax](https://openstax.org/books/chemistry/pages/14-1-bronsted-lowry-acids-and-bases). Pentru a lucra cu numere ușor de comparat, definești

\[
\boxed{\mathrm{pH}=-\log_{10}a_{\mathrm{H_3O^+}}},\qquad
\mathrm{pOH}=-\log_{10}a_{\mathrm{OH^-}}.
\]

Logaritmul produsului este suma logaritmilor. Deci \(\mathrm{pH}+\mathrm{pOH}\approx14\). În apă neutră cele două activități sunt egale în model, astfel că fiecare este \(\sqrt{10^{-14}}=10^{-7}\). Rezultă \(\mathrm{pH}=7\). La altă temperatură produsul se schimbă și neutralitatea poate corespunde altui pH.

În proba inițială luăm activitatea hidroniului aproximativ egală cu \(0{,}1=10^{-1}\). Ai pH-ul unu. Când pH-ul crește cu o unitate, activitatea hidroniului se împarte la zece. Un electrod care măsoară pH-ul răspunde la activitate, deci în soluții reale interacțiunile ionilor pot produce diferențe față de calculele cu concentrații.

### 9.3. Cum reconstruiești curba unei titrări

O titrare este o măsurătoare în care folosești o soluție de concentrație cunoscută ca să afli câtă substanță din altă soluție a reacționat. În exemplu știm deja răspunsul. Îl ascundem și încercăm să-l recuperăm din volumul de bază necesar.

Notează cu \(V_b\) volumul adăugat de soluție de NaOH de concentrație \(0{,}1\ \mathrm M\). Când măsori volumul în mililitri, produsul numeric \(0{,}1V_b\) dă direct milimoli, fiindcă și litrii și molii au fost împărțiți în miimi. Din ecuația neutralizării, un hidroxid consumă un hidroniu. Punctul în care cantitățile adăugate sunt în raportul exact din ecuație se numește **echivalență**.

\[
0{,}1V_{\mathrm{ech}}=2{,}5
\quad\Longrightarrow\quad\boxed{V_{\mathrm{ech}}=25\ \mathrm{mL}}.
\]

La \(24\ \mathrm{mL}\) ai adăugat \(2{,}4\ \mathrm{mmol}\). Rămâne un exces acid de \(0{,}1\ \mathrm{mmol}\) în \(25+24=49\ \mathrm{mL}\), presupunând că volumele se adună. Concentrația este \(0{,}1/49\approx0{,}002041\ \mathrm M\). Aplici minus logaritmul și obții pH-ul \(2{,}690\).

La \(26\ \mathrm{mL}\) excesul de \(0{,}1\ \mathrm{mmol}\) este de partea hidroxidului. Volumul total este acum \(51\ \mathrm{mL}\). Calculezi întâi \(\mathrm{pOH}=-\log_{10}(0{,}1/51)\approx2{,}708\) și apoi \(\mathrm{pH}=14-2{,}708=11{,}292\). Observă mica asimetrie produsă de diluare.

```svg
<svg viewBox="0 0 640 298" role="img" aria-label="Titrarea acidului clorhidric">
<text class="mic centru" x="320" y="18">Titrarea acidului clorhidric</text>
<path class="ajutor" d="M68 54V238H614"/>
<path class="ajutor" d="M68 238v5"/>
<text class="mic centru" x="68" y="260">0</text>
<path class="ajutor" d="M122 238v5"/>
<text class="mic centru" x="122" y="260">5</text>
<path class="ajutor" d="M176 238v5"/>
<text class="mic centru" x="176" y="260">10</text>
<path class="ajutor" d="M230 238v5"/>
<text class="mic centru" x="230" y="260">15</text>
<path class="ajutor" d="M284 238v5"/>
<text class="mic centru" x="284" y="260">20</text>
<path class="ajutor" d="M338 238v5"/>
<text class="mic centru" x="338" y="260">25</text>
<path class="ajutor" d="M392 238v5"/>
<text class="mic centru" x="392" y="260">30</text>
<path class="ajutor" d="M446 238v5"/>
<text class="mic centru" x="446" y="260">35</text>
<path class="ajutor" d="M500 238v5"/>
<text class="mic centru" x="500" y="260">40</text>
<path class="ajutor" d="M554 238v5"/>
<text class="mic centru" x="554" y="260">45</text>
<path class="ajutor" d="M608 238v5"/>
<text class="mic centru" x="608" y="260">50</text>
<text class="mic centru" x="32" y="242">0</text>
<path class="ajutor" d="M62 238h6"/>
<text class="mic centru" x="32" y="154.5">7</text>
<path class="ajutor" d="M62 150.5h6"/>
<text class="mic centru" x="32" y="67">14</text>
<path class="ajutor" d="M62 63h6"/>
<path class="linie" d="M215 39h38"/>
<text class="mic centru" x="341" y="43">pH ideal</text>
<path class="linie" d="M68.00,225.50 73.40,225.28 78.80,225.07 84.20,224.85 89.60,224.63 95.00,224.41 100.40,224.19 105.80,223.97 111.20,223.75 116.60,223.52 122.00,223.30 127.40,223.07 132.80,222.84 138.20,222.61 143.60,222.38 149.00,222.14 154.40,221.90 159.80,221.66 165.20,221.41 170.60,221.16 176.00,220.90 181.40,220.64 186.80,220.37 192.20,220.10 197.60,219.82 203.00,219.54 208.40,219.24 213.80,218.94 219.20,218.63 224.60,218.31 230.00,217.97 235.40,217.63 240.80,217.27 246.20,216.89 251.60,216.50 257.00,216.08 262.40,215.65 267.80,215.18 273.20,214.68 278.60,214.15 284.00,213.57 289.40,212.94 294.80,212.24 300.20,211.46 305.60,210.56 311.00,209.52 316.40,208.25 321.80,206.63 327.20,204.37 331.19,201.83 332.60,200.55 333.70,199.31 335.29,196.79 336.29,194.28 336.92,191.77 337.32,189.27 337.57,186.77 337.73,184.27 337.83,181.76 337.89,179.26 337.93,176.76 337.96,174.26 337.97,171.77 337.98,169.27 337.99,166.78 337.99,164.30 338.00,161.85 338.00,159.47 338.00,157.24 338.00,155.28 338.00,153.73 338.00,152.61 338.00,151.85 338.00,151.36 338.00,151.04 338.00,150.84 338.00,150.72 338.00,150.64 338.00,150.59 338.00,150.55 338.00,150.53 338.00,150.52 338.00,150.51 338.00,150.51 338.00,150.51 338.00,150.50 338.00,150.49 338.00,150.49 338.00,150.49 338.00,150.48 338.00,150.47 338.00,150.45 338.00,150.41 338.00,150.36 338.00,150.28 338.00,150.16 338.00,149.96 338.00,149.64 338.00,149.15 338.00,148.39 338.00,147.27 338.00,145.72 338.00,143.76 338.00,141.53 338.00,139.15 338.01,136.70 338.01,134.22 338.02,131.73 338.03,129.24 338.04,126.74 338.07,124.24 338.11,121.74 338.17,119.24 338.27,116.74 338.43,114.24 338.68,111.74 339.08,109.25 339.71,106.75 340.71,104.26 342.30,101.78 343.40,100.55 344.81,99.31 348.80,96.84 354.20,94.70 359.60,93.19 365.00,92.03 370.40,91.09 375.80,90.30 381.20,89.63 386.60,89.04 392.00,88.52 397.40,88.05 402.80,87.63 408.20,87.24 413.60,86.88 419.00,86.56 424.40,86.25 429.80,85.97 435.20,85.71 440.60,85.46 446.00,85.23 451.40,85.01 456.80,84.80 462.20,84.60 467.60,84.42 473.00,84.24 478.40,84.07 483.80,83.91 489.20,83.75 494.60,83.60 500.00,83.46 505.40,83.32 510.80,83.19 516.20,83.07 521.60,82.95 527.00,82.83 532.40,82.72 537.80,82.61 543.20,82.50 548.60,82.40 554.00,82.30 559.40,82.21 564.80,82.11 570.20,82.02 575.60,81.94 581.00,81.85 586.40,81.77 591.80,81.69 597.20,81.61 602.60,81.54 608.00,81.46"/>
<text class="mic centru" x="320" y="285">volum de NaOH în mL</text>
</svg>
```

| Bază adăugată în mL | 0 | 12,5 | 24,9 | 25 | 25,1 | 50 |
|---|---:|---:|---:|---:|---:|---:|
| pH ideal | 1,000 | 1,477 | 3,698 | 7,000 | 10,300 | 12,523 |

Ce faci chiar în mijloc? Dacă ai scădea cantitățile și ai lua logaritmul diferenței, ai încerca să calculezi \(\log_{10}0\). Nicio putere finită a lui zece nu e zero. Apa însă continuă să schimbe protoni.

Scrie \(h\) și \(o\) pentru valorile numerice ale concentrațiilor de hidroniu și hidroxid în moli pe litru. Pentru neutralitate electrică, suma concentrațiilor ionilor pozitivi trebuie să fie egală cu cea a ionilor negativi, deoarece aici fiecare poartă câte o sarcină elementară. Mutând sodiul și clorura de cealaltă parte, obții diferența \(d\) impusă de ce ai turnat.

\[
h-o=d=\frac{2{,}5-0{,}1V_b}{25+V_b},\qquad ho=10^{-14}.
\]

Înlocuiește \(o=h-d\). Rezultă \(h^2-dh=10^{-14}\). Adună \(d^2/4\) în ambele părți ca să faci un pătrat perfect. Atunci \((h-d/2)^2=d^2/4+10^{-14}\). Alegi rădăcina care dă concentrație pozitivă.

\[
\boxed{h=\frac{d+\sqrt{d^2+4\cdot10^{-14}}}{2}}.
\]

Pentru \(d=0\) regăsești \(10^{-7}\). Pentru \(d<0\), calculatorul ar putea scădea două numere aproape egale. Înmulțești sus și jos cu \(\sqrt{d^2+4\cdot10^{-14}}-d\) și obții forma mai stabilă \(h=2\cdot10^{-14}/(\sqrt{d^2+4\cdot10^{-14}}-d)\). Scriptul folosește această variantă pe partea bazică.

Adaugă în simulare între \(0\) și \(50\ \mathrm{mL}\) de NaOH și micșorează pașii lângă \(25\ \mathrm{mL}\) pentru a vedea cum se schimbă pH-ul.

[[DEMO:titrare]]

Acum poți lucra invers. Dacă ai identificat echivalența la \(25\ \mathrm{mL}\), rezultă \(n_{\mathrm{acid}}=c_bV_{\mathrm{ech}}=2{,}5\ \mathrm{mmol}\), iar împărțind la volumul inițial recuperezi \(0{,}1\ \mathrm M\). Un indicator care își schimbă culoarea într-un interval de pH îți dă un punct final observabil, care poate fi ușor deplasat față de echivalență. Vezi [curbele de titrare OpenStax](https://openstax.org/books/chemistry-2e/pages/14-7-acid-base-titrations).

### 9.4. Cum îmblânzești saltul cu o soluție tampon

Înlocuiește mental HCl cu un acid slab \(\mathrm{HA}\). După ce cedează protonul rămâne \(\mathrm{A^-}\), baza lui conjugată, adică partenerul care îl poate primi înapoi. Dacă ai cantități apreciabile din ambele forme, baza conjugată preia mult din acidul suplimentar, iar HA poate neutraliza baza adăugată. Perechea formează o soluție **tampon**.

Din echilibrul \(\mathrm{HA+H_2O\rightleftharpoons H_3O^++A^-}\) scrii constanta acidului \(K_a\). Izolezi activitatea hidroniului, iei minus logaritmul și notezi \(\mathrm pK_a=-\log_{10}K_a\).

\[
K_a=\frac{a_{\mathrm{H_3O^+}}a_{\mathrm{A^-}}}{a_{\mathrm{HA}}},
\qquad
\mathrm{pH}=\mathrm pK_a+\log_{10}\frac{a_{\mathrm{A^-}}}{a_{\mathrm{HA}}}.
\]

Alege un acid imaginar cu \(K_a=10^{-5}\). La jumătatea neutralizării lotului ai aproximativ \(1{,}25\ \mathrm{mmol}\) din fiecare formă, neglijând mica disociere suplimentară. Volumul comun se simplifică din raport. Ai \(\mathrm{pH}\approx5+\log_{10}1=5\). Mai adaugă în calcul \(0{,}25\ \mathrm{mmol}\) de bază. Rămâne \(1\ \mathrm{mmol}\) de HA și ai \(1{,}5\ \mathrm{mmol}\) de bază conjugată. Noul pH este \(5+\log_{10}1{,}5\approx5{,}176\).

Odată ce consumi aproape toată rezerva unei forme, tamponul își pierde eficiența. Nici echivalența unui acid slab cu o bază tare nu mai cade în general la șapte. Baza conjugată rămasă poate lua protoni de la apă și lasă hidroxid în soluție.

## 10. Cum obligi electronii să treacă prin fir

### 10.1. Aceeași contabilitate, altă particulă transferată

Numim specie chimică un anumit fel de atom, moleculă sau ion. Într-o reacție de oxidare o specie pierde electroni. Într-o reducere o specie primește electroni. Cele două schimbări se însoțesc, fiindcă electronii trebuie să ajungă undeva. Ansamblul se numește reacție redox. Pentru un metal care trece în soluție ca ion poți vedea transferul direct din sarcină.

Ia modelul pilei Daniell. O pilă este un sistem care transformă energia disponibilă a unei reacții în lucru electric. La o suprafață de zinc, un atom neutru poate lăsa doi electroni în metal și poate trece în soluție ca ion pozitiv. La o suprafață de cupru, un ion din soluție poate lua doi electroni și se poate alătura metalului solid. Fiecare suprafață conductoare la care are loc schimbul cu mediul ionic se numește electrod.

\[
\begin{aligned}
\mathrm{Zn}&\longrightarrow\mathrm{Zn^{2+}}+2\mathrm e^- ,\\
\mathrm{Cu^{2+}}+2\mathrm e^-&\longrightarrow\mathrm{Cu}.
\end{aligned}
\]

Acestea sunt semireacții. În prima, \(0=+2-2\). În a doua, \(+2-2=0\). Adună ecuațiile și taie electronii care apar de ambele părți. Rămâne

\[
\boxed{\mathrm{Zn+Cu^{2+}\longrightarrow Zn^{2+}+Cu}}.
\]

Dacă transferul se face direct la aceeași suprafață, electronii pot parcurge o distanță microscopică. Ca să obții lucru în exterior, separi locurile unde se eliberează și unde se primesc electronii. Pui pe drumul lor consumatorul, de exemplu un motor idealizat.

```text
          electroni prin circuitul exterior
     ╭────────────────► motor ────────────────╮
     │                                        ▼
  zinc solid                              cupru solid
     │                                        ▲
     ▼                                        │
  apar ioni pozitivi                  dispar ioni pozitivi
     │                                        │
     ╰── ioni negativi ◄──┬──► ioni pozitivi ─╯
                    punte ionică
```

Locul oxidării se numește **anod**, iar locul reducerii **catod**. În pila care se descarcă, zincul este anodul negativ, iar cuprul catodul pozitiv. Electronii merg prin exterior de la zinc la cupru. Sensul convențional al curentului este sensul în care s-ar mișca o sarcină pozitivă, deci invers în fir.

### 10.2. De ce ai nevoie de al doilea drum

O soluție sau un material în care ionii mobili transportă sarcină se numește electrolit. Între regiunile pilei ai o legătură conductoare pentru ioni, numită aici punte salină. Pe partea zincului apar sarcini pozitive în soluție. Ionii negativi din punte se pot deplasa într-acolo. Pe partea cuprului dispar sarcini pozitive, iar deplasarea ionilor pozitivi din punte compensează deficitul.

Întrerupe mental puntea, dar lasă firul. Primele transferuri produc o separare de sarcină. Câmpul electric rezultat se opune transferului următor și curentul susținut se oprește. Întrerupe în schimb firul și lasă puntea. Poți măsura o tensiune între borne cu un instrument care absoarbe foarte puțin curent, deși motorul nu primește energie în ritm util.

Merită să distingi două mișcări și în metal. Electronii mobili sunt deja prezenți de-a lungul firului. Când închizi circuitul, câmpul electric se reorganizează și produce o deplasare medie locală. Motorul nu trebuie să aștepte ca un anumit electron plecat din zinc să traverseze tot cablul. Găsești explicația câmpului în [Electricitate, magnetism și lumină](electricitate.html).

### 10.3. Din milimoli în coulombi și în secunde

Un mol de electroni poartă în modul sarcina \(N_Ae_0\). Aceasta se numește constanta Faraday \(F\). Înmulțește numerele de la început. Puterile lui zece se adună în exponent.

\[
F=N_Ae_0\approx96485{,}33\ \mathrm{C/mol}.
\]

Dacă o transformare mută \(z\) electroni, pentru avansul \(\xi\) muți \(z\xi\) moli de electroni. Notăm sarcina transportată în modul cu \(q_{\mathrm{el}}\), ca să o deosebim de căldură și de câtul de reacție \(Q\).

\[
\boxed{q_{\mathrm{el}}=zF\xi}
=2\cdot96485{,}33\cdot0{,}0025
\approx482{,}43\ \mathrm C.
\]

Curentul \(I\) măsoară sarcina care trece pe secundă. Un amper, A, înseamnă un coulomb pe secundă. Pentru un curent ipotetic constant de \(0{,}5\ \mathrm A\), timpul ideal este \(t=q_{\mathrm{el}}/I\approx964{,}85\ \mathrm s\), adică \(16{,}08\) minute. Ai presupus că tot curentul provine din reacția urmărită și că poți folosi întregul lot la acest curent.

Un amper-oră, Ah, este sarcina trecută într-o oră la un amper. O oră are \(60\cdot60=3600\) secunde. Deci lotul corespunde la \(482{,}43/3600\approx0{,}1340\ \mathrm{Ah}\), adică aproximativ \(134\ \mathrm{mAh}\). Încă nu știi cât poate ridica motorul. Pentru asta ai nevoie de energia fiecărui coulomb.

## 11. De unde apar volții și de ce se schimbă

### 11.1. Pila Daniell în stări standard

Tensiunea între două borne este energia transferată pe unitatea de sarcină. Un volt înseamnă un joule pe coulomb. Vom nota tensiunea reversibilă a pilei cu \(E\). Când ea rămâne constantă, sarcina \(q_{\mathrm{el}}\) poate furniza lucrul \(q_{\mathrm{el}}E\). Pentru un mol de reacție ai sarcina \(zF\). Din limita pentru lucru electric dedusă la energia Gibbs rezultă

\[
zFE=-\Delta_rG,\qquad \boxed{E=-\frac{\Delta_rG}{zF}}.
\]

O tensiune pozitivă corespunde unei reacții favorabile în sensul ales. Poți compara electrozii separat dacă îi măsori față de același reper. Tabelele scriu ambele semireacții în sens de reducere. Pentru cuplul ionilor de cupru cu metalul ai aproximativ \(+0{,}34\ \mathrm V\), iar pentru zinc \(-0{,}76\ \mathrm V\), conform [tabelului și exemplului OpenStax](https://openstax.org/books/chemistry/pages/17-3-standard-reduction-potentials). Diferența elimină reperul comun. La zinc reacția merge invers față de tabel.

\[
E^\circ=E^\circ_{\mathrm{catod,red}}-E^\circ_{\mathrm{anod,red}}
=0{,}34-(-0{,}76)=\boxed{1{,}10\ \mathrm V}.
\]

Dacă dublezi întreaga ecuație, dublezi atât energia, cât și sarcina. Raportul rămâne același. Din același motiv, când egalezi electronii în două semireacții, înmulțești coeficienții, dar păstrezi potențialele din tabel.

\[
\Delta_rG^\circ=-2\cdot96485{,}33\cdot1{,}10
\approx-212{,}27\ \mathrm{kJ/mol}.
\]

Pentru lotul nostru, dacă activitățile rămân practic standard datorită unor rezerve mari, lucrul maxim este \(482{,}43\cdot1{,}10\approx530{,}67\ \mathrm J\). Este altă reacție decât arderea. Faptul că am numărat la fel de multe transformări face vizibilă diferența dintre energiile pe transformare.

### 11.2. Ecuația lui Nernst

Ce se schimbă dacă ai tot mai mult zinc dizolvat și tot mai puțini ioni de cupru? Înlocuiești în formula tensiunii expresia lui \(\Delta_rG\) din capitolul despre echilibru. Desparți fracția și recunoști termenul standard.

\[
E=-\frac{\Delta_rG^\circ+RT\ln Q}{zF}
=\boxed{E^\circ-\frac{RT}{zF}\ln Q}.
\]

Aceasta este ecuația lui Nernst. În pila Daniell metalele pure au activitate unu, deci \(Q=a_{\mathrm{Zn^{2+}}}/a_{\mathrm{Cu^{2+}}}\). Dacă raportul crește de la unu la zece la \(298{,}15\ \mathrm K\), pierzi

\[
\frac{8{,}31446\cdot298{,}15}{2\cdot96485{,}33}\ln10
\approx0{,}02958\ \mathrm V.
\]

Rămân aproximativ \(1{,}0704\ \mathrm V\). Dacă raportul ajunge la \(K\), energia disponibilă pentru pasul următor este zero și tensiunea reversibilă a reacției se anulează. O pilă poate înceta să alimenteze un aparat mult mai devreme, de îndată ce tensiunea sub sarcină coboară sub limita acceptată de aparat.

### 11.3. Cum întorci sensul și unde pierzi energie

Dacă o sursă externă forțează o reacție în sensul în care energia Gibbs crește, faci **electroliză**. Sursa retrage electroni de la locul oxidării și îi trimite la locul reducerii. Anodul rămâne locul oxidării, acum legat la borna pozitivă a sursei. Catodul rămâne locul reducerii, legat la borna negativă. De aceea e mai sigur să începi identificarea electrozilor de la reacții.

Pentru reacția ideală inversă a pilei, fiecare doi electroni pot transforma un ion de zinc în atom metalic. Din \(q_{\mathrm{el}}=It=zF\xi\) obții \(\xi=It/(zF)\). Dacă numai fracția \(\eta\) a curentului deservește reacția dorită, avansul este \(\eta It/(zF)\). Pentru aceeași sarcină de mai sus și un randament ipotetic de \(90\%\), obții \(0{,}9\cdot2{,}5=2{,}25\ \mathrm{mmol}\). Restul sarcinii alimentează alte transformări. Inversarea unei ecuații pe hârtie nu garantează că dispozitivul suportă reîncărcarea.

La curent finit, transferul de sarcină la suprafață are nevoie de o abatere de la echilibru. În plus, ionii trebuie să ajungă la suprafață și apar diferențe de concentrație. Diferența suplimentară de potențial asociată unui proces la electrod se numește supratensiune. Pentru o primă estimare locală poți grupa pierderile într-o rezistență internă efectivă \(r\). La descărcare,

\[
U_{\mathrm{borne}}\approx E-Ir,\qquad
P_{\mathrm{pierdere}}\approx I(E-U_{\mathrm{borne}})=I^2r.
\]

Rezistența se măsoară în ohmi, cu simbolul \(\Omega\). Un ohm înseamnă o cădere de un volt la un amper. Puterea \(P\) este energia pe secundă, măsurată în wați. Produsul dintre coulombi pe secundă și jouli pe coulomb dă jouli pe secundă, de unde \(P=IU\). Cu \(r=0{,}2\ \Omega\) ales pentru exercițiu și \(I=0{,}5\ \mathrm A\), pierzi \(0{,}1\ \mathrm V\) și \(0{,}05\ \mathrm W\). Din \(1{,}10\ \mathrm V\) rămâne \(1{,}00\ \mathrm V\) la borne. Dacă dublezi curentul, puterea pierdută se multiplică de patru ori cât timp aproximația cu \(r\) constant rămâne bună.

## 12. De ce scrie 3,7 V pe o celulă litiu-ion

### 12.1. Urmărește un singur loc liber

Întoarce-te la telefon. Ai vrea ca după descărcare să poți pune atomii înapoi fără să reconstruiești electrozii. Imaginează-ți două rafturi cu locuri libere între etaje. Muți ocupanții, iar rafturile rămân în mare parte la locul lor. Introducerea unei particule între straturile unei structuri gazdă se numește **intercalare**.

Alegem o celulă cu grafit, o formă a carbonului cu atomii legați în foi, și un oxid de litiu și cobalt, \(\mathrm{LiCoO_2}\). Li înseamnă litiu, Co înseamnă cobalt. Distinge Co de CO, unde a doua majusculă începe simbolul oxigenului. Urmărește [modelul celor doi electrozi stratificați](https://escholarship.org/content/qt7km6q87m/qt7km6q87m_noSplash_3861d62964cce262c17cba8414dbd086.pdf#page=27) la descărcare.

```svg
<svg viewBox="0 0 640 290" role="img" aria-label="La descărcare electronii merg prin consumator, iar ionii de litiu prin porii separatorului spre oxid">
<text class="centru" x="320" y="23">electroni prin consumator</text>
<path class="linie" d="M105 81V42H535V81 M389 34L401 42L389 50"/>
<text class="centru" x="105" y="103">grafit (−)</text>
<text class="centru" x="535" y="103">oxid (+)</text>
<text class="mic centru" x="320" y="103">separator</text>
<path class="linie" d="M30 120H180 M30 158H180 M30 196H180 M30 234H180 M460 120H610 M460 158H610 M460 196H610 M460 234H610"/>
<path class="ajutor" d="M300 115H340V162H300Z M300 192H340V239H300Z"/>
<circle class="plin2" cx="70" cy="139" r="8"/><circle class="plin2" cx="140" cy="139" r="8"/>
<circle class="plin2" cx="140" cy="177" r="8"/><circle class="plin2" cx="70" cy="215" r="8"/>
<circle class="plin2" cx="570" cy="139" r="8"/><circle class="plin2" cx="500" cy="215" r="8"/>
<circle class="ajutor punctat" cx="500" cy="177" r="9"/>
<path class="linie2" d="M157 177H481L468 169 M481 177L468 185"/>
<text x="219" y="162">Li⁺</text>
<text class="mic centru" x="320" y="268">Ionul trece prin electrolit spre un loc liber în oxid.</text>
</svg>
```

Un ion \(\mathrm{Li^+}\) părăsește grafitul. În electrolit se deplasează înconjurat de molecule ale lichidului. La intrarea în gazda cealaltă trebuie să [se desprindă de acest înveliș](https://www.osti.gov/pages/servlets/purl/1407804#page=2). Electronul corespunzător trece prin circuitul telefonului. La electrodul pozitiv, materialul primește împreună ionul și electronul, astfel încât rămâne în ansamblu neutru. În modelul simplu, cobaltul preia electronul. Ionul de litiu își păstrează sarcina pozitivă.

Între electrozi se află o foaie izolatoare electric, cu pori umpluți de electrolit. Acest **separator** împiedică atingerea electrozilor și lasă ionii să treacă. Dacă electronii găsesc o cale internă ușoară, energia se poate disipa rapid în interior. Dacă blochezi porii, regăsești problema punții întrerupte din pila Daniell. Vezi [schema Departamentului Energiei din SUA](https://www.energy.gov/documents/final-fonsi-ea-2222-kore-power-appendices-2023-09pdf#page=2).

### 12.2. Cum scrii o formulă cu o fracție de atom

Alege ca unități de numărare un grup de șase atomi de carbon și un grup \(\mathrm{CoO_2}\). Pentru desenul algebric ia același număr de grupuri din fiecare. Fie \(x\) numărul mediu de ioni de litiu pe grup din grafit și \(1-x\) cel din oxid. Dacă \(x=0{,}4\), în zece grupuri din grafit numeri patru ioni, iar în zece din oxid numeri șase. Niciun ion nu a fost tăiat.

Lasă să treacă o cantitate care micșorează media din grafit cu \(s\). Verifică fiecare rând, inclusiv sarcina.

\[
\begin{aligned}
\mathrm{Li}_{x}\mathrm C_6
&\longrightarrow\mathrm{Li}_{x-s}\mathrm C_6+s\mathrm{Li^+}+s\mathrm e^-,\\
\mathrm{Li}_{1-x}\mathrm{CoO_2}+s\mathrm{Li^+}+s\mathrm e^-
&\longrightarrow\mathrm{Li}_{1-x+s}\mathrm{CoO_2}.
\end{aligned}
\]

Pentru \(s=0{,}1\), mediile devin \(0{,}3\) și \(0{,}7\). Din zece grupuri a plecat în total un ion și a trecut prin fir un electron. La încărcare, sursa externă face lucru ca să inverseze ambele săgeți. În practică, electrozii pot avea capacități diferite și numai o parte dintre locuri se folosesc reversibil. Dacă scoți prea mult litiu din oxid, structura lui poate deveni instabilă. Găsești limitele modelului și curba caracteristică în [descrierea celulei grafit–oxid de la Universitatea Waterloo](https://dspacemainprd01.lib.uwaterloo.ca/server/api/core/bitstreams/dc241bcd-b5c0-481a-ae0e-63af377bdce1/content#page=31).

### 12.3. Ce îți spune eticheta despre drum

Cât câștigi mutând următorul litiu, împreună cu electronul lui? Ca să afli variația energiei Gibbs, pornești de la potențialul chimic al litiului în gazda de sosire și îl scazi pe cel din gazda de plecare. Ai inclus astfel și contribuția electronului. Pentru un mol transferat trece un mol de electroni. Când calculezi tensiunea, semnul minus din fața variației inversează ordinea scăderii. Cu \(z=1\), formula de la pilă devine

\[
E(x)=\frac{\mu_{\mathrm{Li,grafit}}(x)-
\mu_{\mathrm{Li,oxid}}(1-x)}{F}.
\]

Locurile libere și interacțiunile dintre vecini se schimbă pe parcurs. Cele două solide își schimbă compoziția, deci nu poți șterge dependența de \(x\) invocând regula solidului pur. Ca să prezici tensiunea din structura atomică ar trebui să calculezi energiile și să numeri configurațiile în ambele materiale. Aici folosim valoarea observată în regiunea aproape orizontală a curbei din sursa de mai sus, aproximativ \(3{,}7\ \mathrm V\). Este o valoare reprezentativă, numită **nominală** pe o etichetă, și depinde de chimia celulei.

Citește acum numărul invers. La o tensiune reversibilă de \(3{,}7\ \mathrm V\), scăderea energiei Gibbs pe mol transferat este \(96485{,}33\cdot3{,}7\approx357000\ \mathrm J\). Ca să compari la aceeași sarcină cu pila Daniell, ai nevoie de \(2n_0=5\ \mathrm{mmol}\) de litiu transferat. Pentru un singur lot ai avea jumătate din sarcină.

Dacă tensiunea variază, împarte descărcarea în felii mici de sarcină \(\Delta q_j\). Pe fiecare felie înmulțești tensiunea la borne \(U_j\) cu sarcina și aduni. Tensiunea medie ponderată cu sarcina este tocmai suma împărțită la sarcina totală.

\[
W_{\mathrm{livrat}}\approx\sum_j U_j\Delta q_j
=\overline U\,q_{\mathrm{el}}.
\]

Presupune pentru exercițiu că media la borne este chiar \(3{,}7\ \mathrm V\). Obții \(3{,}7\cdot482{,}43\approx1785\ \mathrm J\). Un watt-oră înseamnă un joule pe secundă timp de o oră, deci împarți la \(3600\) și obții \(\boxed{0{,}496\ \mathrm{Wh}}\). Acum poți explica de ce două baterii cu același număr de mAh pot ține același robot în mișcare durate diferite.

## 13. Ce legătură are rugina cu foaia dintre electrozi

### 13.1. O pilă ascunsă sub o picătură

Ai zgâriat vopseaua unei piese de oțel. Sub o picătură de apă, două regiuni ale aceluiași metal pot juca rolurile electrozilor. Spre marginea picăturii oxigenul din aer ajunge mai ușor. Acolo poate primi electroni. Într-o regiune mai săracă în oxigen, fierul, Fe, poate pierde electroni. Metalul însuși ține loc de fir, iar apa cu ioni dizolvați închide circuitul.

\[
\begin{aligned}
\mathrm{Fe}&\longrightarrow\mathrm{Fe^{2+}}+2\mathrm e^-,\\
\mathrm{O_2}+2\mathrm{H_2O}+4\mathrm e^-&\longrightarrow4\mathrm{OH^-}.
\end{aligned}
\]

Înmulțești primul rând cu doi ca să acoperi cererea de patru electroni. Din doi ioni de fier și patru ioni hidroxid se pot forma două unități de hidroxid de fier, \(\mathrm{Fe(OH)_2}\). Paranteza dublează întregul grup OH. Pentru aceeași sarcină de \(482{,}43\ \mathrm C\), dacă numai fierul furnizează electronii, pierzi din metal \(482{,}43/(2F)\approx2{,}5\ \mathrm{mmol}\) de fier. Nu ai alimentat niciun motor.

Degradarea materialului prin asemenea reacții cu mediul se numește **coroziune**. Alte reacții cu oxigenul duc la amestecul de compuși ai fierului pe care îl numim rugină. Ionii pot călători înainte să formeze un solid, deci pata vizibilă poate fi deplasată față de locul unde s-a pierdut metal. Vopseaua întreagă limitează accesul apei și al oxigenului. Un strat de zinc în contact electric cu fierul poate proteja și o zgârietură, oxidându-se preferențial cât timp mai există zinc accesibil. Vezi [explicația protecției prin zinc în OpenStax](https://openstax.org/books/chemistry/pages/17-6-corrosion).

### 13.2. Cum faci din molecule mici o foaie izolatoare

La piesa de oțel vrei să oprești accesul lichidului. La separator vrei să poată intra lichidul în pori, iar pereții dintre pori să izoleze electric. Un material folosit pentru acești pereți este [polietilena, descrisă în studiul despre separatoare](https://publikationen.bibliothek.kit.edu/1000162410/157161045#page=4). Cum ajungi de la carbonul metanului la un lanț lung și flexibil?

În chimia organică urmărești scheletele de carbon și grupurile legate de ele. În moleculele neutre simple de aici, carbonul formează în total patru legături dacă numeri o legătură dublă de două ori. În etenă, \(\mathrm{CH_2{=}CH_2}\), fiecare carbon are două legături cu hidrogenul și două cu celălalt carbon. Înlocuiește una dintre cele două legături dintre atomi cu posibilitatea de a lega fiecare carbon de câte un vecin din altă unitate.

\[
m\,\mathrm{CH_2{=}CH_2}\longrightarrow
[\mathrm{{-}CH_2{-}CH_2{-}}]_m.
\]

Molecula de plecare este **monomerul**. Molecula mare alcătuită din unități repetate este **polimerul**. Într-un mecanism posibil, capătul în creștere are un electron fără pereche. Când se leagă de un carbon al etenei, unul dintre electronii dublei legături formează cu el noua legătură. Celălalt rămâne nepereche pe carbonul următor. Ai mutat capătul activ cu o unitate și poți repeta pasul.

Pentru \(m=100\), porțiunea repetată conține \(200\) de atomi de carbon și \(400\) de hidrogen. Liniuțele care ies din paranteză te avertizează că mai trebuie să precizezi capetele. Dacă fiecare primește câte un hidrogen, ai în total \(402\) hidrogeni. Într-o probă reală poți avea lanțuri de lungimi diferite. Ele se pot îndoi prin rotații în jurul legăturilor simple și se pot încâlci unele cu altele.

### 13.3. Ce recunoști dintr-o bucată de formulă

O porțiune care dă unor molecule diferite un comportament chimic asemănător se numește **grupă funcțională**. Scrie \(R'\) pentru restul unui schelet de carbon. Uită-te mai ales la vecinii oxigenului.

| Fragment | Ce recunoști | Ce poți anticipa |
|---|---|---|
| \(\mathrm{C{=}C}\) | legătura dublă dintr-o alchenă | se pot adăuga atomi la ambii atomi de carbon |
| \(R'{-}\mathrm{OH}\) | grupa hidroxil a unui alcool | poate atrage molecule de apă prin hidrogenul legat de oxigen |
| \(R'{-}\mathrm{C(=O)OH}\) | grupa carboxil a unui acid | poate ceda protonul din OH |
| \(R'{-}\mathrm{C(=O)O}{-}R''\) | grupa ester, cu încă un rest organic \(R''\) | poate lega două fragmente într-un lanț |

De ce contează oxigenul vecin în acid? După cedarea protonului, sarcina negativă se poate distribui pe ambii oxigeni ai grupării. Aceasta stabilizează baza conjugată. Ai întâlnit din nou perechea \(\mathrm{HA/A^-}\) de la tampon, de data aceasta cu atomii la vedere.

## 14. De la citirea unui volum la energia din fir

Acoperă rezultatele și încearcă să refaci calculele pornind de la echivalență. Din concentrația bazei și volumul citit recuperezi lotul. Îl folosești pe rând în fiecare model. Singura ramură în care schimbi numărul de transformări este ultima, ca să păstrezi sarcina care trece prin fir.

```text
     25 mL de bază × 0,1 mmol/mL la echivalență
                         │
                         ▼
                    2,5 mmol
                         │
     ╭───────────────────┼────────────────────╮
     ▼                   ▼                    ▼
  metan ars          A în 25 mL          zinc oxidat
  5 mmol O₂          0,1 mol/L           5 mmol de e⁻
     │                   │                    │
     ▼                   ▼                    ▼
  2,5 mmol CO₂       0,3 pe secundă       482,43 C
  61,974 mL          la 298 K                 │
     │                   │             ╭──────┴────────╮
     ▼                   ▼             ▼               ▼
  apă gazoasă        după 5 s       Daniell         Li-ion
  ΔH° ≈ −2,006 kJ    0,558 mmol A   1,10 V          3,7 V
                                    530,67 J        1785 J
```

Volumul gazului este cel de la un bar și \(298{,}15\ \mathrm K\). Pentru A ai ales ordinul întâi fără întoarcere. La Daniell ai limita reversibilă standard, iar la litiu ai presupus o medie la borne. Dacă schimbi una dintre ipoteze, caută primul rând din tabel unde trebuie schimbat calculul.

| Ce cauți | Relația folosită |
|---|---|
| Particule și concentrație | \(N=nN_A,\quad n=cV\) |
| Limita dată de reactanți cu coeficienți pozitivi \(b_i\) | \(\xi_{\max}=\min_i(n_i/b_i)\) |
| Gaz ideal | \(pV=nRT,\quad R=N_Ak_B\) |
| Estimarea din legături | \(\Delta_rH\approx\sum D_{\rm rupte}-\sum D_{\rm formate}\) |
| Entalpie și căldură cu lucru doar de expansiune | \(H=U+pV,\quad q_p=\Delta H\) |
| Hess, cu coeficienții incluși în sume | \(\Delta_rH^\circ=\sum_{\rm produși}\Delta_fH^\circ-\sum_{\rm reactanți}\Delta_fH^\circ\) |
| Entropie și energie disponibilă | \(S=k_B\ln W,\quad G=H-TS,\quad W_{\rm el}\leq-\Delta G\) |
| Ordinul întâi | \(v=kc,\quad c=c_0\mathrm e^{-kt},\quad t_{1/2}=\ln2/k\) |
| Ordinul doi cu parteneri în cantități egale | \(v=k_2c^2,\quad 1/c=1/c_0+k_2t,\quad t_{1/2}=1/(k_2c_0)\) |
| Temperatură și viteză | \(k=A\exp[-E_a/(RT)]\) |
| Fracția de B pornind din A | \(b=b_*(1-\mathrm e^{-(k_d+k_i)t}),\quad b_*=k_d/(k_d+k_i)\) |
| Compoziție și echilibru | \(\mu_i=\mu_i^\circ+RT\ln a_i,\quad\Delta_rG=RT\ln(Q/K),\quad\Delta_rG^\circ=-RT\ln K\) |
| Aciditate | \(\mathrm{pH}=-\log_{10}a_{\mathrm{H_3O^+}},\quad ho\approx K_w\) |
| Titrarea din exemplu | \(c_aV_a=c_bV_{\rm ech},\quad h=(d+\sqrt{d^2+4K_w})/2\) |
| Tampon | \(\mathrm{pH}=\mathrm pK_a+\log_{10}(a_{\mathrm{A^-}}/a_{\mathrm{HA}})\) |
| Sarcină și electroliză la curent constant | \(F=N_Ae_0,\quad q_{\rm el}=It,\quad\xi=\eta It/(zF)\) |
| Tensiune reversibilă | \(E=-\Delta_rG/(zF)=E^\circ-RT\ln Q/(zF)\) |
| Borne și energie livrată | \(U\approx E-Ir,\quad P=UI,\quad W=\overline U q_{\rm el}\) |

Gândește-te la apa dintr-un rezervor ridicat. Înălțimea îți spune câtă energie poate da fiecare litru, volumul îți spune câți litri ai, iar robinetul hotărăște cât de repede curg. La baterie, citești volții ca pe înălțime și coulombii ca pe volum. La chibrit, frecarea ajută primele particule să treacă obstacolul care ținea robinetul închis. Iar dacă vrei să învârți o roată, mai ai o alegere de făcut. Pe unde lași apa să curgă?
