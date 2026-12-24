# De la nisip la procesor

## 1. Ce se schimbă în robot când aduni?

Ai ridicat robotul pe un suport și învârți roata cu mâna. Pe ax ai un disc cu fante. De fiecare dată când o fantă lasă lumina să treacă, un senzor trimite un impuls electric. Programul tău a numărat deja cinci impulsuri. Până citești din nou senzorul, modulul de pe roată a mai numărat trei. Oprești programul chiar înaintea adunării. Apeși tasta care îl lasă să execute încă o instrucțiune. În fereastra de pe calculator apare 8.

Scoate din poveste ecranul și omul care știe tabla adunării. În cutia de pe robot au rămas o baterie, câteva fire și o bucățică de cristal acoperită cu straturi foarte fine. **Ce proprietate a materiei face ca, dacă îi dai 5 și 3, să găsești tocmai 8 la următoarea citire?**

Uite drumul. În stânga ai ce construiești o singură dată în fabrică. În dreapta ai ce se întâmplă de fiecare dată când miști roata.

```text
 Nisip cu cuarț                  Impulsurile roții
       │                                 │
       ▼                                 ▼
 Siliciu purificat               Două numere, 5 și 3
       │                                 │
       ▼                                 ▼
 Cristal cu zone diferite        Două grupuri de fire
       │                                 │
       ▼                                 ▼
 Întrerupătoare electrice ─────► Drumuri deschise și închise
                                         │
                                         ▼
                                 Patru tensiuni noi
                                         │
                                         ▼
                                 Rezultatul păstrat, 8
```

### 1.1. Ce ai vedea cu voltmetrul

Alege un punct comun al circuitului, numit **masă**. Acolo ții sonda neagră. Cu cea roșie atingi pe rând firele. Tensiunea îți spune câtă energie revine unei unități de sarcină electrică la trecerea între două puncte. Sarcina e proprietatea prin care particulele se atrag sau se resping electric. O măsori în coulombi, cu simbolul C. Energia o măsori în jouli, J. Un volt, V, înseamnă un joule pe coulomb.

Pentru circuitul pe care îl vom proiecta alegi o alimentare de \(3\,\mathrm V\). Convenția ta e că un fir aproape de masă spune „nu”, iar unul aproape de alimentare spune „da”. Răspunsul la o singură întrebare cu două variante se numește **bit**. Îl scrii cu cifra 0 sau 1. Deocamdată presupui că tensiunile ajung exact la capetele intervalului.

Pune pe masă patru cartonașe. Pe primul din dreapta scrie o unitate. Vrei ca următorul să valoreze cât toate posibilitățile de pe primul, plus pasul până la prima valoare pe care încă n-o poți scrie. Cu primul faci 0 sau 1, deci pe următorul scrii 2. Cu ambele ajungi la 3, deci urmează 4. Cu toate trei ajungi la 7, deci urmează 8. Ai descoperit scrierea în **baza doi**, numită și scriere binară.

| Ce citești | Opturi | Patruri | Doiuri | Unități |
|---|---:|---:|---:|---:|
| Prima citire, 5 | 0 V | 3 V | 0 V | 3 V |
| Creșterea, 3 | 0 V | 0 V | 3 V | 3 V |
| Ce vrei să păstrezi, 8 | 3 V | 0 V | 0 V | 0 V |

Numește \(b_i\) cifra de pe poziția \(i\), numărând de la zero din dreapta. Fiecare poziție valorează dublul precedentei. După \(i\) dublări ai \(2^i\), cu \(2^0=1\). Aduni numai cartonașele selectate.

\[
 N=8b_3+4b_2+2b_1+b_0,\qquad
 0101_2=4+1=5,\quad 0011_2=2+1=3.
\]

Încearcă să aduni direct tensiunile de pe firele unităților. Ai cere \(3+3=6\,\mathrm V\) și ai vrea, de fapt, să citești zero acolo. Mai trebuie și să anunți firul vecin că a primit un doi. Prin urmare ai nevoie de ceva care să aleagă un drum electric în funcție de tensiunea de pe alt drum. Ca să vezi cum îl poți construi, intră în cristal.

## 2. Ce se poate mișca într-un cristal

### 2.1. Cum scoți siliciul din povestea nisipului

Alege din nisip grăunțe de cuarț. Cuarțul este o formă ordonată de dioxid de siliciu, \(\mathrm{SiO_2}\). Indicele de lângă oxigen îți spune că la fiecare atom de siliciu revin doi atomi de oxigen. Un atom are un centru greu, pozitiv, înconjurat de electroni cu sarcină negativă. Felul în care atomii își împart electronii exteriori determină ce material ai în mână. Găsești mecanismul în [Atomul și legăturile chimice](atomi.html).

Ca să obții siliciu, trebuie să scoți oxigenul. În bilanțul simplificat al reacției la temperatură înaltă, fiecare atom de carbon pleacă împreună cu un oxigen, sub formă de monoxid de carbon. Numără atomii din fiecare parte și obții singur coeficienții.

\[
 \mathrm{SiO_2+2C\longrightarrow Si+2CO}.
\]

Asta rezolvă bilanțul materiei. Pentru electronică mai ai de separat urmele altor elemente. O cale industrială transformă siliciul brut în compuși volatili, pe care îi separi după cât de ușor trec în vapori. Din compusul purificat depui din nou siliciu solid. Vezi [etapele obținerii siliciului de puritate electronică](https://www.pveducation.org/pvcdrom/manufacturing-si-cells/refining-silicon). Vom reveni la creșterea cristalului după ce știm ce forme vrem să construim în el.

### 2.2. Legătura și locul rămas liber

Într-un cristal, același aranjament de atomi se repetă în spațiu. Siliciul are patru electroni exteriori implicați în legături. Fiecare atom oferă câte unul unei perechi comune cu fiecare dintre cei patru vecini apropiați. Vecinul oferă partenerul. Dacă numeri legăturile pornind de la fiecare atom, ai numărat-o pe fiecare din ambele capete. În interiorul unui cristal mare, la \(M\) atomi revin astfel aproximativ \(4M/2=2M\) legături. La suprafață se întrerupe repetiția.

În desen ai întins pe hârtie vecinii care în realitate se află spre colțurile unei piramide cu fețe triunghiulare, un tetraedru. Urmărește perechea din dreapta.

```svg
<svg viewBox="0 0 640 244" role="img" aria-label="Patru legături ale siliciului și deplasarea unui loc liber prin două salturi electronice">
<path class="ajutor" d="M140 60V90M140 130V160M80 110H120M160 110H200"/>
<g class="plin"><circle cx="140" cy="110" r="20"/><circle cx="140" cy="40" r="20"/><circle cx="140" cy="180" r="20"/><circle cx="60" cy="110" r="20"/><circle cx="220" cy="110" r="20"/></g>
<g class="centru"><text x="140" y="115">Si</text><text x="140" y="45">Si</text><text x="140" y="185">Si</text><text x="60" y="115">Si</text><text x="220" y="115">Si</text></g>
<g class="plin2"><circle cx="133" cy="75" r="5"/><circle cx="147" cy="75" r="5"/><circle cx="133" cy="145" r="5"/><circle cx="147" cy="145" r="5"/><circle cx="100" cy="103" r="5"/><circle cx="100" cy="117" r="5"/><circle cx="180" cy="103" r="5"/><circle cx="180" cy="117" r="5"/></g>
<path class="ajutor" d="M282 16V220"/>
<g class="plin2"><circle cx="450" cy="48" r="10"/><circle cx="550" cy="48" r="10"/><circle cx="350" cy="110" r="10"/><circle cx="550" cy="110" r="10"/><circle cx="350" cy="172" r="10"/><circle cx="450" cy="172" r="10"/></g>
<g class="linie punctat"><circle cx="350" cy="48" r="12"/><circle cx="450" cy="110" r="12"/><circle cx="550" cy="172" r="12"/></g>
<path class="linie2" d="M436 63L365 95L373 84M365 95L379 96 M536 125L465 157L473 146M465 157L479 158"/>
<text class="centru mic" x="140" y="231">Perechi de electroni</text><text class="centru mic" x="458" y="211">Electronii merg spre stânga.</text><text class="centru mic" x="458" y="232">Locul liber merge spre dreapta.</text>
</svg>
```

Dacă dai destulă energie unui electron, el poate trece într-o stare în care străbate cristalul. În urmă ai o legătură cu un electron lipsă. Un electron vecin îi poate ocupa locul. Uită-te acum unde lipsește electronul. De fiecare dată când un electron sare la stânga, lipsa se mută la dreapta. Față de situația inițială ai scos o sarcină negativă, deci variația locală a sarcinii e pozitivă. Acest loc mobil, cu comportament de particulă pozitivă, se numește **gol**.

Ai putea ține o listă cu toți electronii și să actualizezi lista la fiecare salt. Pentru o mulțime aproape completă e mult mai ușor să urmărești puținele locuri goale. Obții același transport de sarcină. Un electron eliberat și golul rămas formează o pereche. Când un electron ocupă din nou o stare liberă din grupul inferior, perechea dispare. Procesul se numește **recombinare**, iar energia trebuie să ajungă undeva.

### 2.3. De ce contează energia permisă

Imaginează-ți o coardă prinsă la capete. Poate vibra stabil cu anumite desene de unde, fiindcă la capete deplasarea trebuie să fie zero. Și unda care descrie un electron trebuie să satisfacă anumite condiții. De aici apar stări cu energii permise. În [Fizica cuantică](cuantica.html) poți urmări de ce o undă descrie aici probabilitatea de a găsi particula.

Apropie mulți atomi identici. Undele lor se suprapun. Combinații diferite ale undelor ajung să aibă energii ușor diferite. Un nivel atomic se desface în foarte multe niveluri apropiate, o **bandă**. Între două benzi poți avea un interval fără stări permise în cristalul ideal. Ca să deduci lățimea intervalului din pozițiile atomilor ar trebui să rezolvi ecuația undei în câmpul periodic al cristalului. Vom lua lățimea măsurată drept intrare.

```svg
<svg viewBox="0 0 640 246" role="img" aria-label="Energia crește în sus, între banda de valență și cea de conducție un electron trece peste intervalul interzis">
<path class="linie" d="M47 220V20L40 31M47 20L54 31"/>
<text x="67" y="27">Energie</text>
<rect class="plin" x="86" y="43" width="510" height="48"/>
<rect class="plin3" x="86" y="163" width="510" height="48"/>
<text x="103" y="72">Bandă de conducție</text><text x="103" y="193">Bandă de valență</text>
<path class="linie2" d="M353 169V86L346 96M353 86L360 96"/>
<circle class="plin2" cx="353" cy="67" r="9"/><circle class="linie punctat" cx="353" cy="188" r="9"/>
<text x="380" y="72">electron</text><text x="380" y="193">gol</text>
<path class="ajutor" d="M108 91V163M99 91H117M99 163H117"/>
<text x="126" y="133">1,12 eV</text><text class="mic" x="380" y="132">energie absorbită</text>
</svg>
```

Banda aproape plină se numește **bandă de valență**. Într-o bandă complet plină, mișcările cu sensuri opuse se compensează și lipsesc stările libere apropiate în care să redistribui electronii. În banda de deasupra, **banda de conducție**, găsești multe locuri libere. Siliciul e un semiconductor fiindcă poți schimba enorm numărul purtătorilor mobili printr-un aport de energie sau prin câțiva atomi străini.

Notează cu \(q\) mărimea sarcinii electronului. Electronul are sarcina \(-q\). Energia corespunzătoare deplasării unei sarcini de mărime \(q\) printr-o diferență de un volt se numește electronvolt, eV. Din definiția tensiunii ai \(E=qV\) pentru mărimea energiei schimbate. Folosești [constantele din tabelele NIST](https://physics.nist.gov/cuu/Constants/Table/allascii.txt) și [datele pentru benzile siliciului](https://www.ioffe.ru/SVA/NSM/Semicond/Si/bandstr.html) la temperatura absolută \(T=300\,\mathrm K\), măsurată în kelvini.

\[
 q=1{,}602176634\cdot10^{-19}\,\mathrm C,\qquad
 E_g=1{,}12\,\mathrm{eV}
 \approx1{,}7944\cdot10^{-19}\,\mathrm J.
\]

Litera \(g\) vine de la *gap*, interval. Acum știi cât costă energetic trecerea. Ca să proiectezi un întrerupător îți trebuie însă răspunsul la altă întrebare. Câți electroni poți pune în mișcare într-o bucățică de volum cunoscut?

## 3. Cum alegi purtătorii de sarcină

### 3.1. O impuritate la câteva milioane de atomi

Taie imaginar din cristal un cub cu latura de un micrometru, adică o milionime de metru. Un centimetru are o sutime de metru, deci latura cubului este \(10^{-4}\,\mathrm{cm}\). Înmulțești lungimea cu lățimea și cu înălțimea. Obții volumul \(\mathcal V=(10^{-4})^3=10^{-12}\,\mathrm{cm^3}\). O **concentrație** îți spune câte particule revin unității de volum. Înmulțind-o cu volumul afli numărul mediu din cub.

Într-un centimetru cub ai aproximativ \(5\cdot10^{22}\) [atomi de siliciu](https://www.ioffe.ru/SVA/NSM/Semicond/Si/basic.html). În siliciul pur, numit și intrinsec, la temperatura aleasă ai aproximativ \(n_i=10^{10}\) [electroni de conducție pe centimetru cub](https://www.ioffe.ru/SVA/NSM/Semicond/Si/bandstr.html) și tot atâtea goluri. Electronii și golurile apar împreună.

\[
 M=5\cdot10^{22}\cdot10^{-12}=5\cdot10^{10},\qquad
 n_i\mathcal V=10^{10}\cdot10^{-12}=0{,}01.
\]

Cum poți avea o sutime de electron? Dacă ai fotografia multe asemenea volume, numărul total de electroni mobili împărțit la numărul cuburilor ar da acea medie. Într-un cub dat găsești un număr întreg. Pentru a obține o cale conductoare repetabilă vrei să controlezi mult mai bine populația mobilă.

Înlocuiește câțiva atomi de siliciu cu fosfor. Din cei cinci electroni exteriori, patru participă la legături. Cel rămas e slab legat și poate deveni mobil cu puțină energie. Atomul care l-a cedat rămâne fix, cu sarcină pozitivă. Îi spui **donor**. Cu bor se întâmplă invers. Cei trei electroni exteriori lasă o legătură incompletă. Borul poate accepta un electron de la vecini, rămânând fix și negativ, în timp ce lipsa mobilă circulă. Îi spui **acceptor**. Introducerea controlată a acestor atomi se numește **dopaj**. Vezi și [capitolul despre electroni și goluri din manualul lui Chenming Hu](https://www.chu.berkeley.edu/modern-semiconductor-devices-for-integrated-circuits-chenming-calvin-hu-2010/).

Alege în jumătatea din dreapta a cristalului \(N_D=10^{16}\) donori pe centimetru cub. În stânga alegi separat \(N_A=10^{16}\) acceptori pe centimetru cub. Presupui că toți au cedat sau au acceptat electronul disponibil. În fiecare cub din interiorul unei regiuni obții în medie

\[
 10^{16}\cdot10^{-12}=10^4=10\,000
 \quad\text{atomi introduși},\qquad
 \frac{5\cdot10^{22}}{10^{16}}=5\,000\,000.
\]

Ai schimbat aproximativ un atom din cinci milioane. În dreapta predomină purtătorii negativi, de unde numele **tip n**. În stânga predomină cei pozitivi, **tip p**. Ambele bucăți rămân în ansamblu neutre. Dacă uiți sarcinile fixe, vei prezice greșit chiar sensul câmpului electric la întâlnirea lor.

### 3.2. Unde au dispărut purtătorii puțini?

Scrie \(n\) pentru concentrația electronilor mobili și \(p\) pentru cea a golurilor. Presupune că agitația termică produce perechi cu aceeași rată pe unitatea de volum ca în cristalul pur. Ca să dispară o pereche trebuie să se întâlnească un electron și un gol. Dacă dublezi numai electronii, fiecare gol are de două ori mai mulți parteneri posibili. Dacă dublezi și golurile, obții de patru ori mai multe întâlniri posibile.

În acest model simplu rata disparițiilor este \(Bnp\), unde \(B\) descrie cât de eficientă e întâlnirea. La echilibru, populațiile medii rămân constante, deci disparițiile egalează generările. Compară cu materialul pur, la aceeași temperatură, și împarte prin \(B\).

\[
 Bnp=Bn_i^2\quad\Longrightarrow\quad\boxed{np=n_i^2}.
\]

Acesta e un argument intuitiv. În siliciu există și procese cu stări intermediare. Relația de echilibru rezultă mai general din ocuparea stărilor permise când populațiile sunt suficient de diluate. Nu o impune unei diode prin care injectezi curent.

În dreapta, neutralitatea cere \(n=p+N_D\). Introdu expresia în produs. Ai \(p^2+N_Dp=n_i^2\). Încearcă întâi să neglijezi \(p^2\), apoi verifică decizia.

\[
 p\simeq\frac{10^{20}}{10^{16}}=10^4\,\mathrm{cm^{-3}},
 \qquad \frac{p^2}{N_Dp}=\frac p{N_D}\simeq10^{-12}.
\]

Termenul omis e într-adevăr foarte mic. În stânga schimbi rolurile. Păstrează tabelul, fiindcă raportul dintre capetele fiecărui rând va decide tensiunea din interiorul cristalului.

| Purtători pe centimetru cub | Stânga, p | Dreapta, n |
|---|---:|---:|
| Electroni mobili | \(10^4\) | \(10^{16}\) |
| Goluri | \(10^{16}\) | \(10^4\) |

## 4. Cum își construiește cristalul propria barieră

### 4.1. Două mișcări care se opresc reciproc

Zona în care dopajul trece din p în n se numește **joncțiune pn**. Imaginează-ți pentru o clipă că ai putea porni mișcarea particulelor abia după ce ai pregătit tabelul. Electronii se agită în toate direcțiile. Aproape de graniță trec din dreapta spre stânga mult mai mulți decât invers, fiindcă în dreapta pornesc mult mai mulți. Această răspândire netă din regiunea aglomerată se numește **difuzie**. Golurile difuzează în sens opus.

Cei care trec se pot recombina. Lângă graniță rămân expuși acceptorii negativi în stânga și donorii pozitivi în dreapta. Nu pot pleca după purtători, fiindcă sunt prinși în cristal. Ai format o **regiune golită** de majoritatea sarcinilor mobile. Ea conține tocmai sarcinile fixe care vor opri extinderea ei.

Un câmp electric îți spune ce forță ar simți o unitate de sarcină pozitivă. Aici el arată de la plus spre minus, adică spre stânga. Împinge golurile înapoi spre stânga și electronii spre dreapta. Deplasarea medie produsă de câmp se numește **derivă**. Pe măsură ce dispar mai mulți purtători din vecinătatea graniței, câmpul crește. La echilibru deriva compensează difuzia pentru fiecare specie. Particulele se mișcă încă.

```svg
<svg viewBox="0 0 640 310" role="img" aria-label="Joncțiune simetrică cu ioni negativi la stânga și pozitivi la dreapta, modulul câmpului are profil triunghiular">
<rect class="plin3" x="30" y="46" width="290" height="76"/><rect class="plin" x="320" y="46" width="290" height="76"/>
<rect class="fond" x="200" y="46" width="240" height="76"/>
<path class="ajutor punctat" d="M200 37V262M440 37V262M320 42V262"/>
<text class="centru" x="320" y="25">Regiune golită</text>
<text x="54" y="89">tip p</text><text x="528" y="89">tip n</text>
<text x="215" y="76">−  −  −  −</text><text x="215" y="106">−  −  −  −</text>
<text x="335" y="76">+  +  +  +</text><text x="335" y="106">+  +  +  +</text>
<path class="linie2" d="M422 140H218L229 133M218 140L229 147"/>
<text class="mic" x="447" y="145">câmp</text>
<text class="mic" x="32" y="181">Modulul câmpului</text>
<path class="ajutor" d="M30 261H610"/>
<path class="linie" d="M30 261H200L320 166L440 261H610"/>
<text class="mic" x="337" y="177">maxim</text>
<text class="centru mic" x="200" y="284">−0,215 µm</text><text class="centru mic" x="320" y="284">0</text><text class="centru mic" x="440" y="284">+0,215 µm</text>
<text class="mic" x="515" y="284">poziție</text>
</svg>
```

### 4.2. De ce apare un logaritm

Ca să afli cât de înaltă este bariera, ai nevoie de o regulă despre agitația termică. Dacă o treaptă de energie lasă să treacă o anumită fracție din populație, două trepte identice lasă fracția înmulțită cu ea însăși. Funcția care transformă adunarea treptelor în înmulțirea fracțiilor este exponențiala. Scrii \(\exp(x)=e^x\). Operația inversă, \(\ln(y)\), îți răspunde la întrebarea „la ce putere ridic \(e\) ca să obțin \(y\)?”.

Într-o populație diluată la echilibru, pentru stări altfel echivalente separate prin energia \(\Delta E\), raportul ocupărilor este \(\exp(-\Delta E/(k_BT))\). Acesta e factorul Boltzmann. Constanta \(k_B\) transformă temperatura în scara de energie a agitației. Argumentul cu treptele explică forma, iar pentru justificarea scării ar trebui să numeri stările întregului material care schimbă energie cu electronul. Folosim aici rezultatul acelei numărători.

Împarte energia termică la sarcina elementară. Obții o tensiune, pe care o notezi \(U_T\) ca să o deosebești de pragul tranzistorului.

\[
 U_T=\frac{k_BT}{q}
 =\frac{1{,}380649\cdot10^{-23}\cdot300}{1{,}602176634\cdot10^{-19}}
 \simeq0{,}025852\,\mathrm V.
\]

Un electron care pleacă din n spre p trebuie să urce energia \(qV_{bi}\), unde \(V_{bi}\) e diferența de potențial electric construită în interior. Cele două capete au același material și aceleași tipuri de stări. Compară populația rară din stânga cu cea abundentă din dreapta. Pune apoi concentrațiile din tabel și inversează raportul pentru a scăpa de semnul minus.

\[
 \frac{n_{\mathrm p}}{n_{\mathrm n}}=e^{-V_{bi}/U_T},\qquad
 e^{V_{bi}/U_T}=\frac{N_D}{n_i^2/N_A}.
\]
\[
 \boxed{V_{bi}=U_T\ln\frac{N_AN_D}{n_i^2}}
 \simeq0{,}025852\ln(10^{12})\simeq0{,}7143\,\mathrm V.
\]

Poți alimenta ceva cu această tensiune? Urmărește un electron pe drumul închis, inclusiv prin contactele spre aparat. La echilibru, diferențele de potențial de la celelalte contacte compensează câștigul pe care credeai că l-ai găsit. Un voltmetru obișnuit conectat la terminalele diodei în întuneric, la temperatură uniformă, măsoară zero în lipsa alimentării.

### 4.3. Cât de lată este zona golită

Alege o fâșie de secțiune \(A\). Dacă golirea pătrunde pe distanțele \(x_p\) și \(x_n\), numărul ionilor descoperiți este concentrația înmulțită cu volumul pe fiecare parte. Sarcinile opuse trebuie să se compenseze ca să nu rămână câmp în exterior. Simplifică factorul comun \(qA\).

\[
 qAN_Ax_p=qAN_Dx_n,\qquad
 N_Ax_p=N_Dx_n,\qquad W=x_p+x_n.
\]

Ai dopaje egale, deci fiecare parte ocupă jumătate din lățimea totală \(W\). Dacă ai pune mai mulți donori, ai ajunge la aceeași sarcină într-o fâșie mai îngustă pe partea n. Asta explică de ce zona intră mai adânc în materialul mai slab dopat.

De unde vine triunghiul din desen? O regulă a electricității, legea lui Gauss, leagă câmpul care iese dintr-o cutie de sarcina dinăuntru. Pentru o felie plană de grosime \(\Delta x\), prin fețele laterale nu iese câmp. Rămâne diferența dintre cele două fețe mari. Dacă \(\varepsilon_s\) descrie răspunsul electric al siliciului, în valori absolute ai

\[
 A|\Delta E|=\frac{qNA\Delta x}{\varepsilon_s},
 \qquad |\Delta E|=\frac{qN}{\varepsilon_s}\Delta x.
\]

Aici \(E\) desemnează câmpul, iar \(N\) concentrația locală de ioni. Felii egale adaugă variații egale. De aceea ai o dreaptă pe fiecare parte. Semnul sarcinii se schimbă la mijloc, deci se schimbă și panta. Am înlocuit trecerea treptată la marginile zonei printr-o tăiere bruscă. Aceasta este aproximația de golire.

Tensiunea pe o fâșie îngustă este câmpul înmulțit cu distanța, fiindcă forța înmulțită cu drumul dă energia, iar aici lucrezi pe unitatea de sarcină. Adună fâșiile. Ai aria de sub grafic, adică o integrală. Pentru un triunghi poți face suma fără tehnici noi, din jumătatea dreptunghiului care îl cuprinde. Găsești explicația generală în [Derivate, integrale și ecuații diferențiale](calcul.html).

\[
 E_{\max}=\frac{qN_Ax_p}{\varepsilon_s}
 =\frac{qN_Dx_n}{\varepsilon_s},\qquad
 V_{bi}=\frac{WE_{\max}}2.
\]

Rezolvă primele egalități după distanțe, apoi adună. Obții \(W=(\varepsilon_s E_{\max}/q)(1/N_A+1/N_D)\). Pune \(E_{\max}=2V_{bi}/W\), înmulțește cu \(W\) și păstrează rădăcina pozitivă.

\[
 \boxed{W=\sqrt{\frac{2\varepsilon_s V_{bi}}q
 \left(\frac1{N_A}+\frac1{N_D}\right)}}.
\]

Unitatea de capacitate electrică, faradul, F, înseamnă un coulomb pe volt. Folosești [permitivitatea vidului](https://physics.nist.gov/cuu/Constants/Table/allascii.txt) rotunjită și [factorul relativ al siliciului](https://www.ioffe.ru/SVA/NSM/Semicond/Si/basic.html). Rămâi în centimetri, altfel concentrațiile te vor încurca.

\[
 \varepsilon_s=11{,}7\cdot8{,}85419\cdot10^{-14}
 \simeq1{,}03594\cdot10^{-12}\,\mathrm{F/cm},
\]
\[
 W\simeq\sqrt{\frac{2\cdot1{,}03594\cdot10^{-12}\cdot0{,}7143}
 {1{,}60218\cdot10^{-19}}\cdot2\cdot10^{-16}}
 \simeq4{,}298\cdot10^{-5}\,\mathrm{cm}=0{,}4298\,\mathrm{\mu m}.
\]

Fiecare jumătate are aproximativ \(0{,}215\,\mathrm{\mu m}\). Verifică înălțimea din aria calculată. Obții \(2\cdot0{,}7143/(4{,}298\cdot10^{-5})\simeq33\,240\,\mathrm{V/cm}\). Ai trecut de la un raport între populații la o dimensiune pe care trebuie să o ia în calcul cel care desenează circuitul.

## 5. Ce obții dacă modifici bariera din exterior

### 5.1. Dioda și curentul care crește foarte repede

Pune câte un contact pe fiecare parte a joncțiunii. Ai construit o **diodă**. Definește \(V\) ca tensiunea contactului p față de contactul n. La tensiune pozitivă, câmpul impus din exterior se opune celui intern. În modelul nostru, căderea de potențial din regiunea golită scade la \(V_{bi}-V\). Încearcă \(V=0{,}6\,\mathrm V\). Din bariera de \(0{,}7143\,\mathrm V\) rămân aproximativ \(0{,}1143\,\mathrm V\).

Câtă sarcină ajunge pe secundă la contact? Aceasta este definiția **curentului** \(I=\Delta Q/\Delta t\). Simbolul \(\Delta\) înseamnă variație, \(Q\) este sarcina, iar \(t\) timpul. Un amper, A, înseamnă un coulomb pe secundă. Sensul convențional al curentului este sensul în care ar merge o sarcină pozitivă. Electronii se deplasează în sens opus lui.

Întoarce-te la factorul Boltzmann. Împarte fracția care poate trece acum bariera la fracția care trecea inițial. La împărțirea puterilor cu aceeași bază scazi exponenții.

\[
 \frac{\exp(-(V_{bi}-V)/U_T)}{\exp(-V_{bi}/U_T)}
 =\exp(V/U_T).
\]

La marginea zonei golite, populația purtătorilor ajunși pe partea unde sunt puțini crește cu acest factor. Departe de graniță, recombinarea o readuce spre valoarea de echilibru. Imaginează-ți o pantă care coboară de la noua concentrație la cea veche. La aceeași distanță caracteristică de revenire, dublarea excesului dublează panta și curentul de difuzie. Excesul este populația nouă minus cea veche. De aici vine acel minus unu pe care e ușor să-l uiți.

Adună contribuțiile electronilor și golurilor, strânge factorii de proporționalitate într-un curent \(I_S\) și obții ecuația ideală Shockley. Într-o formă folosită și pentru ajustarea măsurătorilor apare un factor de idealitate \(n_d\). Îl alegi egal cu unu. Am sărit rezolvarea ecuației care descrie simultan difuzia și recombinarea. Ea ar da valoarea lui \(I_S\) din geometrie, duratele de viață și proprietățile materialului. Aici ai primit \(I_S=10^{-12}\,\mathrm A\).

\[
 \boxed{I=I_S\left[\exp\left(\frac V{n_dU_T}\right)-1\right]}.
\]
\[
 \frac{0{,}6}{1\cdot0{,}025852}\simeq23{,}209,\qquad
 I\simeq10^{-12}(1{,}20104\cdot10^{10}-1)\,\mathrm A
 \simeq12{,}010\,\mathrm{mA}.
\]

Un miliamper este o miime de amper. La \(V=0\) exponențiala e unu și curentul net e zero, cum cere echilibrul. Pentru tensiuni suficient de negative exponențiala devine foarte mică și rămâne aproximativ \(-I_S\). La câmp invers puternic pot apărea mecanisme suplimentare de generare a purtătorilor, iar curentul invers crește brusc. Se numește străpungere și e în afara formulei.

```svg
<svg viewBox="0 0 640 284" role="img" aria-label="Curentul ideal al diodei de la 0,50 la 0,65 volți pe o scară liniară în miliamperi">
<text x="20" y="22">Curent (mA)</text>
<path class="ajutor punctat" d="M75 60H555M75 100H555M75 140H555M75 180H555"/>
<path class="linie" d="M75 34V220H575"/>
<g class="mic"><text x="43" y="65">80</text><text x="43" y="105">60</text><text x="43" y="145">40</text><text x="43" y="185">20</text><text x="52" y="225">0</text></g>
<g class="mic centru"><text x="75" y="242">0,50</text><text x="235" y="242">0,55</text><text x="395" y="242">0,60</text><text x="555" y="242">0,65</text></g>
<text class="centru" x="315" y="272">Tensiune (V)</text>
<polyline class="linie2" points="75,219.498 79,219.473 83,219.447 87,219.420 91,219.391 95,219.361 99,219.329 103,219.296 107,219.261 111,219.224 115,219.186 119,219.146 123,219.103 127,219.059 131,219.012 135,218.963 139,218.912 143,218.858 147,218.801 151,218.742 155,218.680 159,218.614 163,218.546 167,218.474 171,218.398 175,218.319 179,218.235 183,218.148 187,218.056 191,217.960 195,217.859 199,217.753 203,217.642 207,217.525 211,217.402 215,217.273 219,217.138 223,216.997 227,216.848 231,216.692 235,216.528 239,216.356 243,216.175 247,215.986 251,215.787 255,215.578 259,215.359 263,215.129 267,214.888 271,214.634 275,214.369 279,214.090 283,213.797 287,213.490 291,213.167 295,212.829 299,212.473 303,212.100 307,211.709 311,211.298 315,210.867 319,210.415 323,209.940 327,209.442 331,208.918 335,208.369 339,207.793 343,207.189 347,206.554 351,205.888 355,205.189 359,204.455 363,203.685 367,202.876 371,202.028 375,201.138 379,200.203 383,199.223 387,198.193 391,197.113 395,195.979 399,194.789 403,193.540 407,192.230 411,190.854 415,189.410 419,187.894 423,186.304 427,184.635 431,182.883 435,181.044 439,179.114 443,177.088 447,174.962 451,172.731 455,170.390 459,167.932 463,165.352 467,162.645 471,159.804 475,156.822 479,153.692 483,150.407 487,146.959 491,143.341 495,139.543 499,135.557 503,131.374 507,126.983 511,122.375 515,117.539 519,112.463 523,107.136 527,101.544 531,95.676 535,89.517 539,83.053 543,76.268 547,69.148 551,61.675 555,53.831"/>
<circle class="plin2" cx="395" cy="195.979" r="4"/>
<text class="mic" x="275" y="166">12,010 mA</text>
</svg>
```

Încearcă să ghicești tensiunea necesară ca să înzecești curentul. Când exponențiala e deja mare, raportul curenților este aproximativ \(e^{\Delta V/U_T}\). Pentru un raport de zece ai \(\Delta V=U_T\ln 10\simeq59{,}53\,\mathrm{mV}\). Un milivolt e o miime de volt. Așa înțelegi de ce o mică eroare de tensiune contează atât de mult. La curenți mari, rezistența materialului și a contactelor consumă o parte din tensiune, iar încălzirea schimbă parametrii. Nu extrapola graficul ideal până la tensiunea de alimentare a robotului.

Pornește de la \(0{,}6\,\mathrm V\), \(300\,\mathrm K\), \(I_S=10^{-12}\,\mathrm A\) și \(n=1\), apoi coboară la \(0{,}55\,\mathrm V\) și caută pe curbă curentul de aproximativ \(1{,}736\,\mathrm{mA}\).

[[DEMO:dioda]]

### 5.2. Lumina iese dintr-o joncțiune și intră în alta

Revino la discul cu fante. Pe o parte ai o diodă emițătoare de lumină, prescurtat **LED**. Când împingi electroni și goluri în aceeași regiune, la recombinare energia poate pleca într-un pachet de lumină numit foton. Trebuie conservată și o mărime legată de mișcarea undei în cristal, numită impuls cristalin. Într-un material cu interval direct, electronul poate face trecerea între marginile benzilor fără să schimbe mult acest impuls. În siliciu, cu interval indirect, e necesară de obicei și participarea unei vibrații a cristalului. Emisia luminoasă e mult mai puțin eficientă. Vezi [explicația despre recombinare în LED-uri](https://www.ele.uri.edu/courses/ele432/spring08/LEDs.pdf#page=5).

Alege pentru emițător un material ipotetic cu energie emisă de \(2\,\mathrm{eV}\) pe foton. O undă de frecvență \(\nu\) face \(\nu\) oscilații pe secundă. Dacă fiecare ocupă lungimea \(\lambda\), într-o secundă înaintează cu \(\lambda\nu=c\) în vid. Regula cuantică \(E_\gamma=h\nu\) leagă energia fotonului de frecvență prin constanta lui Planck \(h\). Elimină frecvența și introdu [valorile lui \(h\) și ale vitezei luminii \(c\)](https://physics.nist.gov/cuu/Constants/Table/allascii.txt).

\[
 \lambda=\frac{hc}{E_\gamma}
 =\frac{6{,}62607015\cdot10^{-34}\cdot299\,792\,458}
 {2\cdot1{,}602176634\cdot10^{-19}}\,\mathrm m
 \simeq620\,\mathrm{nm}.
\]

Un nanometru, nm, e o miliardime de metru. Pe partea cealaltă a fantei, fotonul are energie suficientă pentru intervalul de \(1{,}12\,\mathrm{eV}\) din siliciu. Dacă e absorbit și creează o pereche aproape de joncțiune, câmpul poate separa electronul și golul înainte să se recombine. Electronul ajunge spre n, golul spre p. Purtătorii generați în afara regiunii golite pot ajunge la ea prin difuzie.

O fotodiodă îți permite să detectezi trecerea fantei. O [celulă solară](https://www.energy.gov/cmei/systems/solar-photovoltaic-cell-basics) folosește separarea pentru a livra energie unei sarcini exterioare. Păstrează dioda ideală de mai sus ca model și presupune că lumina produce un curent \(I_L=10\,\mathrm{mA}\) opus curentului direct. Lasă contactele în aer. Nu poate pleca prin fire niciun curent, deci cele două componente trebuie să fie egale. Rezolvă ecuația după tensiunea în circuit deschis \(V_{oc}\).

\[
 I_S(e^{V_{oc}/U_T}-1)=I_L,\qquad
 V_{oc}=U_T\ln(1+I_L/I_S)
 =U_T\ln(1+10^{10})\simeq0{,}5953\,\mathrm V.
\]

Acum ai o tensiune măsurabilă din exterior. Energia care întreține dezechilibrul vine din lumină. În circuit deschis nu livrezi putere, fiindcă nu trece curent prin consumator. Dacă unești ideal bornele, obții curent, dar tensiunea devine zero. Pentru putere utilă ai nevoie de un punct între cele două extreme.

### 5.3. Ce îți aduce al treilea contact

Pune o regiune p îngustă între două regiuni n. Prima, **emitorul**, trimite electroni în regiunea p, numită **bază**, printr-o joncțiune cu bariera coborâtă. Dacă baza e suficient de subțire, mulți electroni o traversează înainte de recombinare. Câmpul celeilalte joncțiuni, polarizată invers, îi preia spre **colector**. Acesta e un tranzistor bipolar npn. Numele amintește că intervin ambele tipuri de purtători. Două diode separate conectate printr-un fir pierd tocmai baza comună subțire care face posibil transferul.

Să presupunem că la colector ajunge fracția \(a=0{,}99\) din curentul emitorului, luat în modul. Sarcina nu se acumulează în regim staționar, deci \(I_E=I_C+I_B\). Prin urmare \(I_B=(1-a)I_E\), iar raportul \(I_C/I_B=a/(1-a)=99\). E o ilustrare a amplificării într-un anumit regim. Sursa circuitului furnizează energia. Pentru sutele de comenzi pe care ai putea dori să le dai simultan ai prefera însă o intrare izolată, la care poți menține o tensiune aproape fără curent continuu.

## 6. Cum desenezi un drum cu un câmp electric

### 6.1. O secțiune prin întrerupător

Pornește din nou de la siliciul p cu \(N_A=10^{16}\,\mathrm{cm^{-3}}\). Fă în el două zone n mult mai puternic dopate, notate n+. Adu un contact la fiecare. Pe unul îl numești **sursă**, S, pe celălalt **drenă**, D. Între ele, deasupra suprafeței, așază o peliculă izolatoare și peste ea o placă conductoare, **poarta**, G. Mai ai un contact la corpul de siliciu, B. În exemplu legi corpul la sursă și ambele la masă.

```svg
<svg viewBox="0 0 640 302" role="img" aria-label="Secțiune printr-un tranzistor n cu poartă izolată, canal de electroni și corp p">
<rect class="plin3" x="36" y="138" width="568" height="134"/>
<rect class="plin" x="62" y="138" width="134" height="66"/><rect class="plin" x="444" y="138" width="134" height="66"/>
<rect class="plin2" x="196" y="138" width="248" height="10"/>
<rect class="fond" x="196" y="115" width="248" height="23"/>
<rect class="linie" x="196" y="115" width="248" height="23"/>
<rect class="plin" x="196" y="71" width="248" height="44"/>
<path class="linie" d="M127 138V63M510 138V63M320 71V30M320 272V287H388"/>
<g class="centru"><text x="127" y="49">Sursă</text><text x="510" y="49">Drenă</text><text x="320" y="21">G</text><text x="320" y="98">Poartă</text><text class="mic" x="320" y="131">izolator</text><text x="127" y="178">n+</text><text x="510" y="178">n+</text><text x="320" y="246">Corp p</text></g>
<path class="ajutor" d="M240 149V176H267"/>
<text class="mic" x="275" y="181">canal de electroni</text><text class="mic" x="397" y="292">B</text>
</svg>
```

Inițial, între cele două regiuni n ai material p. Oricare ar fi sensul în care încerci să treci pe acolo la o tensiune mică, una dintre joncțiuni se opune. Ridică acum tensiunea porții. Sarcina pozitivă de pe placă respinge golurile de la suprafață. Rămân acceptori negativi imobili, exact ca la joncțiune. Dacă ridici în continuare tensiunea, atragi destui electroni încât suprafața devine de tip opus corpului. Schimbarea se numește **inversie**. Fâșia mobilă care unește sursa și drena este **canalul**.

Ai un tranzistor cu efect de câmp, cu structură metal, oxid, semiconductor, de unde numele **MOSFET**. Versiunea cu canal de electroni se numește nMOS. O poartă izolată poate modifica populația de sub ea fără ca electronii canalului să traverseze izolatorul. Înțelegi acum de ce e util să poți fabrica atât siliciu pur, cât și oxid izolator în locuri alese cu precizie.

### 6.2. Câtă tensiune trebuie să aplici

Două regiuni conductoare separate de un izolator formează un **condensator**. Dacă dublezi sarcina pe plăci, dublezi câmpul și deci tensiunea, câtă vreme materialul răspunde liniar. Raportul constant \(C=Q/V\) se numește capacitate. Pentru o placă de arie \(A\), legea lui Gauss dă câmpul \(Q/(\varepsilon A)\). Înmulțește cu grosimea \(d\) a izolatorului și rearanjează.

\[
 V=\frac{Qd}{\varepsilon A},\qquad C=\frac{\varepsilon A}d,\qquad
 C_{ox}=\frac CA=\frac{\varepsilon_{ox}}d.
\]

În continuare \(C_{ox}\) este capacitatea izolatorului pe unitatea de arie. Alegi \(3{,}45\cdot10^{-7}\,\mathrm{F/cm^2}\) ca ipoteză de proiectare. Pentru aceeași sarcină pe suprafață, un izolator mai gros din același material cere tensiune mai mare.

Când spui că suprafața s-a inversat suficient? Adoptă convenția uzuală a modelului cu canal lung. Concentrația electronilor la suprafață a ajuns egală cu cea a golurilor din adâncime. Pleci de la \(10^4\) și urci la \(10^{16}\) pe centimetru cub. Potențialul suprafeței \(\psi_s\) coboară energia electronilor cu \(q\psi_s\). Folosești exact raportul exponențial de la joncțiune.

\[
 10^4e^{\psi_s/U_T}=10^{16},\qquad
 \psi_s=U_T\ln(10^{12})\simeq0{,}7143\,\mathrm V.
\]

Coincidența cu bariera anterioară vine din alegerea unor dopaje egale. Sub poartă ai de data asta numai triunghiul câmpului din partea p. Pentru adâncimea golită \(x\), vârful e \(qN_Ax/\varepsilon_s\), iar aria e \(\psi_s=qN_Ax^2/(2\varepsilon_s)\). Înmulțește soluția pentru \(x\) cu \(qN_A\). Obții modulul sarcinii fixe pe unitatea de arie \(Q'_d\).

\[
 Q'_d=\sqrt{2\varepsilon_s qN_A\psi_s}
 \simeq4{,}8695\cdot10^{-8}\,\mathrm{C/cm^2},
 \qquad V_{ox}=\frac{Q'_d}{C_{ox}}\simeq0{,}1411\,\mathrm V.
\]

Mai ai un decalaj \(V_{FB}\), tensiunea necesară pentru a anula curbarea benzilor în siliciu. Depinde de materialele alese și de sarcinile fixe din structură. Proiectezi exemplul cu \(V_{FB}\simeq0{,}14454\,\mathrm V\), ales tocmai pentru a obține pragul cerut. Aduni decalajul, tensiunea din siliciu și căderea pe izolator.

\[
 \boxed{V_{th}=V_{FB}+\psi_s+Q'_d/C_{ox}}
 \simeq0{,}14454+0{,}71432+0{,}14114=1\,\mathrm V.
\]

Pragul e o convenție utilă pe o curbă continuă. Și sub prag există electroni și curent. Modelul de calcul care urmează îi neglijează. Pentru deducerea mai completă, inclusiv efectul tensiunii corpului, vezi [capitolele despre condensatorul MOS și tranzistorul MOS din manualul lui Hu](https://www.chu.berkeley.edu/modern-semiconductor-devices-for-integrated-circuits-chenming-calvin-hu-2010/).

## 7. De la canal la un curent calculabil

### 7.1. De ce canalul se subțiază spre drenă

Notează cu \(V_{GS}=V_G-V_S\) tensiunea porții față de sursă și cu \(V_{DS}=V_D-V_S\) tensiunea drenei față de sursă. Alegi \(V_{GS}=3\,\mathrm V\) și \(V_{DS}=1\,\mathrm V\). Ce rămâne din comanda porții după ce ai format canalul la sursă? Îi spui supratensiune de comandă \(u=V_{GS}-V_{th}=3-1=2\,\mathrm V\).

Mergi de la sursă la drenă. La un punct unde canalul se află la potențialul \(v\) față de sursă, poarta îl depășește doar cu \(V_{GS}-v\). Din această diferență scazi pragul. Restul încarcă acel petic de condensator cu electroni mobili. În modul, sarcina mobilă pe unitatea de arie e aproximativ \(C_{ox}(u-v)\). La sursă ai \(2C_{ox}\) înmulțit cu unitatea de tensiune, la drenă numai \(1C_{ox}\) înmulțit cu aceeași unitate.

```svg
<svg viewBox="0 0 640 276" role="img" aria-label="Aria trapezului până la un volt și aria triunghiului până la doi volți explică cele două regimuri">
<text x="22" y="24">Comandă locală (V)</text>
<path class="plin" d="M75 55L295 135V215H75Z"/>
<path class="plin3" d="M295 135L515 215H295Z"/>
<path class="linie" d="M75 39V215H595M75 55L515 215"/>
<path class="ajutor punctat" d="M75 135H295V215"/>
<g class="mic"><text x="51" y="60">2</text><text x="51" y="140">1</text><text x="51" y="220">0</text><text x="132" y="170">trapez</text><text x="316" y="196">rest</text></g>
<g class="mic centru"><text x="75" y="236">0</text><text x="295" y="236">1</text><text x="515" y="236">2</text></g>
<text class="centru" x="320" y="264">Potențial local v (V)</text>
</svg>
```

Privește atent axa orizontală. Pe ea ai tensiunea locală, nicidecum distanța fizică. Dacă ai lua media celor două capete ca medie geometrică de-a lungul canalului, ai face o presupunere ascunsă despre felul în care cade tensiunea. Putem evita presupunerea.

### 7.2. Cum transformi aria în curent

Numește \(L\) lungimea canalului, \(Z\) lățimea lui și \(\mu\) mobilitatea, adică raportul dintre viteza medie de derivă și câmp pentru câmpuri suficient de mici. Într-o fâșie scurtă de lungime \(\Delta x\), câmpul are modulul aproximativ \(\Delta v/\Delta x\). Într-o secundă, electronii străbat în medie o distanță dată de viteza lor înmulțită cu o secundă. Înmulțești distanța cu lățimea și obții suprafața de canal al cărei conținut trece printr-o secțiune. Înmulțești cu sarcina pe suprafață și împarți la timp.

\[
 I\simeq ZC_{ox}(u-v)\mu\frac{\Delta v}{\Delta x},
 \qquad I\Delta x\simeq\mu ZC_{ox}(u-v)\Delta v.
\]

În regim stabil același curent trece prin fiecare felie. Altfel, o felie ar acumula sarcină. Adună toate egalitățile. În stânga, lungimile însumate dau \(L\). În dreapta ai dreptunghiuri cu înălțimea \(u-v\) și baza \(\Delta v\). Când faci feliile tot mai înguste, suma lor devine exact aria trapezului din desen.

\[
 IL=\mu ZC_{ox}\int_0^{V_{DS}}(u-v)\,dv,\qquad
 k=\mu C_{ox}\frac ZL.
\]

Calculează aria ca dreptunghiul \(uV_{DS}\) din care tai un triunghi cu ambele catete de mărime \(V_{DS}\). Pentru \(u>0\) și \(0\le V_{DS}\le u\) obții **regimul liniar**, numit și triodă.

\[
 \boxed{I=k\left(uV_{DS}-\frac{V_{DS}^2}{2}\right)}.
\]

Cu parametrul ales \(k=2\,\mathrm{mA/V^2}\), curentul este \(2(2\cdot1-1^2/2)=3\,\mathrm{mA}\). De ce spui liniar dacă vezi un pătrat? La tensiune foarte mică termenul pătratic contează puțin. Rămâne \(I\simeq kuV_{DS}\). Raportul \(V_{DS}/I\), numit rezistență, e atunci aproape constant. Îl măsori în ohmi, adică volți pe amper. Aici obții \(1/(0{,}002\cdot2)=250\,\Omega\) foarte aproape de origine. La un volt raportul a ajuns deja la aproximativ \(333\,\Omega\).

### 7.3. Ce se întâmplă când trapezul devine triunghi

Ridică drena până la \(V_{DS}=u=2\,\mathrm V\). La capătul din dreapta dispare sarcina de inversie din model. Trapezul a devenit triunghi. Dacă ridici drena și mai mult, nu poți continua desenul sub axă, fiindcă ai presupus un canal de electroni cu sarcină în modul pozitivă. Capătul canalului se retrage puțin. Electronii care ajung acolo sunt preluați de câmpul intens din regiunea apropiată drenei. Trec în continuare.

Neglijează scurtarea canalului și presupune că tensiunea suplimentară cade în acea regiune. Aria utilă rămâne cea a triunghiului. Ai dedus **regimul de saturație** pentru \(V_{DS}\ge u>0\).

\[
 \boxed{I=\frac k2u^2=\frac{2}{2}(3-1)^2\,\mathrm{mA}=4\,\mathrm{mA}}.
\]

La limită, prima formulă dă \(2(2\cdot2-2^2/2)=4\,\mathrm{mA}\). Potrivirea îți verifică factorul din fața pătratului. Cu \(V_{GS}\le V_{th}\) pui \(I=0\) în ambele situații. Un dispozitiv scurt poate avea viteza electronilor limitată de câmpul mare, iar curentul poate continua să crească după intrarea în saturație. Păstrează modelul pentru a înțelege forma curbei.

Pornește cu \(V_{GS}=3\,\mathrm V\) și \(V_{DS}=1\,\mathrm V\), apoi treci cu drena prin \(2\,\mathrm V\) și urmărește cum curentul ajunge de la \(3\) la \(4\,\mathrm{mA}\).

[[DEMO:mosfet]]

## 8. Cum faci o decizie din două drumuri electrice

### 8.1. Un întrerupător care îl completează pe celălalt

Ai obținut un nMOS care poate lega ieșirea la masă când comanda e sus. Dacă îi cobori poarta, ieșirea rămâne izolată. Ce o ridică? Inversează tipurile de dopaj și semnele tensiunilor. Obții un pMOS, cu un canal de goluri. Îi legi sursa și corpul la alimentarea \(V_{DD}=3\,\mathrm V\). El conduce când sursa depășește poarta cu mai mult decât modulul pragului său. Pentru simetrie alegi același modul de un volt și același \(k\), ajustând dimensiunile.

Leagă porțile la intrarea \(A\), iar drenele la ieșirea \(Y\). Acest circuit este un **inversor**. Familia de circuite cu tranzistoare MOS complementare poartă numele [CMOS](https://computationstructures.org/notes/cmos/notes.html).

```text
                3 V
                 │
 A ───┬──────► pMOS
      │          │
      │          ●────► Y
      │          │
      ╰──────► nMOS
                 │
                0 V
```

Cu \(A=0\,\mathrm V\), pMOS vede între sursă și poartă \(3-0=3\,\mathrm V\), iar nMOS vede zero. Ieșirea se încarcă spre alimentare. Cu \(A=3\,\mathrm V\), pMOS vede \(3-3=0\,\mathrm V\), iar nMOS vede \(3\,\mathrm V\). Dacă ieșirea era încă sus, nMOS începe cu \(V_{DS}=3\,\mathrm V\) și descarcă nodul cu \(4\,\mathrm{mA}\). Când ieșirea trece printr-un volt, ai chiar măsurătoarea de \(3\,\mathrm{mA}\) de mai devreme. La zero volți, curentul calculat este zero, deși canalul rămâne format.

Ce se întâmplă la mijloc? Caută punctul în care intrarea și ieșirea sunt egale cu o valoare \(v\). Fiecare tranzistor care conduce are atunci poarta la tensiunea drenei și e în saturație. Ca ieșirea să stea pe loc, curentul care vine de sus trebuie să egaleze curentul care pleacă în jos.

\[
 \frac k2(v-1)^2=\frac k2(3-v-1)^2,\quad
 v-1=2-v,\quad v=1{,}5\,\mathrm V.
\]

Ambele diferențe sunt pozitive aici. Fiecare curent are \(0{,}25\,\mathrm{mA}\). Dacă ții intrarea în această zonă, ai un drum conductor între alimentare și masă. Nici ieșirea nu mai e o cifră sigură. Într-un circuit real precizezi intervale garantate. De exemplu, cere ca o ieșire joasă să fie cel mult \(0{,}2\,\mathrm V\) și ca intrarea următoare să accepte drept zero până la \(0{,}8\,\mathrm V\). Ai o rezervă de \(0{,}8-0{,}2=0{,}6\,\mathrm V\) la zgomot. Sunt cerințe ipotetice, pe care ar trebui să le verifici pe caracteristica dispozitivelor fabricate.

### 8.2. De ce merită să construiești tocmai NAND

Pune doi nMOS unul după altul spre masă. Curentul îi poate traversa numai dacă amândoi conduc. Sus pune doi pMOS pe drumuri paralele. Ajunge ca unul să conducă pentru a ridica ieșirea. Fiecare intrare comandă un pMOS și un nMOS.

```text
                    3 V
                     │
            ╭────────┴────────╮
            │                 │
          pMOS A            pMOS B
            │                 │
            ╰────────┬────────╯
                     ●────────────► Y
                     │
                   nMOS A
                     │
                   nMOS B
                     │
                    0 V
```

| A | B | Drumul spre alimentare | Drumul spre masă | Y |
|---:|---:|---|---|---:|
| 0 | 0 | Ambele ramuri | Întrerupt | 1 |
| 0 | 1 | Prin A | Întrerupt | 1 |
| 1 | 0 | Prin B | Întrerupt | 1 |
| 1 | 1 | Întrerupt | Complet | 0 |

Ai făcut o **poartă logică**, un circuit care aplică o regulă cifrelor de intrare. Cuvântul „poartă” desemnează aici întregul circuit. Regula ȘI, scrisă \(A\land B\), dă unu când ambele intrări sunt unu. Regula NU, scrisă \(\neg A\), schimbă cifrele între ele. Tabelul tău realizează NU aplicat lui ȘI, în engleză *NOT AND*, prescurtat NAND. Noteaz-o \(D(A,B)=\neg(A\land B)\).

Regulile cu care combini propoziții adevărate sau false alcătuiesc **algebra booleană**. Încearcă să legi ambele intrări la același fir. Condiția „A și A” spune exact A. Ai un inversor. Aplică apoi acest inversor rezultatului unui NAND și recuperezi ȘI. Pentru SAU, care cere cel puțin o intrare activă, observă că singurul caz fals e când ambele intrări sunt false. Ai dedus una dintre legile lui De Morgan.

\[
 \neg A=D(A,A),\qquad A\land B=D(D(A,B),D(A,B)),
\]
\[
 A\lor B=\neg(\neg A\land\neg B)=D(D(A,A),D(B,B)).
\]

De ce sunt suficiente aceste operații pentru orice tabel finit? Alege un rând care trebuie să dea unu. Ia fiecare intrare direct dacă rândul cere unu și inversată dacă cere zero. Leagă toate condițiile prin ȘI. Ai recunoscut exact acel rând. Repetă pentru fiecare rând dorit și unește răspunsurile prin SAU. Metoda poate cere multe piese, dar dovedește că poți transforma orice astfel de regulă într-un desen cu tranzistori.

## 9. Cum trece un doi dintr-o coloană în alta

### 9.1. Întâi adună numai două cifre

Așază sub fiecare fir un bec imaginar care se aprinde la trei volți. Pentru o pereche de cifre \(A,B\), becul unităților trebuie să se aprindă numai dacă vezi exact un bec aprins la intrare. Dacă le vezi pe amândouă aprinse, se aprinde în schimb becul din coloana următoare. Prima condiție se numește SAU exclusiv, scris XOR sau \(\oplus\). A doua este chiar ȘI.

\[
 P=A\oplus B=(A\land\neg B)\lor(\neg A\land B),\qquad
 G=A\land B,\qquad A+B=P+2G.
\]

În ultima egalitate plusul înseamnă adunare obișnuită. Termenul \(2G\) spune cât valorează un transport în unitățile coloanei curente. Ai construit un semisumator. Folosește de două ori aceeași idee ca să primești și ce vine din dreapta.

### 9.2. Nouă porți care adună trei cifre

Numește \(C\) transportul primit. Adună-l cu \(P\). Rezultă cifra \(S=P\oplus C\) și încă un transport posibil \(H=P\land C\). Dacă \(G=1\), ambele intrări erau unu, deci \(P=0\) și \(H=0\). Cele două transporturi nu pot apărea simultan. Poți reuni ieșirile lor prin SAU. Ai un **sumator complet**.

\[
 A+B+C=P+2G+C=S+2H+2G,\qquad
 \boxed{C_{\mathrm{out}}=G\lor H,\quad A+B+C=S+2C_{\mathrm{out}}}.
\]

Verifică inclusiv cazul în care vin trei unități. Una rămâne, două se mută în stânga. Nu ai nevoie de un fir care să poarte cifra trei.

| A | B | C | P | G | H | S | Transport nou |
|---:|---:|---:|---:|---:|---:|---:|---:|
| 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 |
| 0 | 0 | 1 | 0 | 0 | 0 | 1 | 0 |
| 0 | 1 | 0 | 1 | 0 | 0 | 1 | 0 |
| 0 | 1 | 1 | 1 | 0 | 1 | 0 | 1 |
| 1 | 0 | 0 | 1 | 0 | 0 | 1 | 0 |
| 1 | 0 | 1 | 1 | 0 | 1 | 0 | 1 |
| 1 | 1 | 0 | 0 | 1 | 0 | 0 | 1 |
| 1 | 1 | 1 | 0 | 1 | 0 | 1 | 1 |

Poți ajunge până la tranzistori fără să construiești separat fiecare operație din formule. Calculează întâi \(d=D(A,B)\). Apoi \(e=D(A,d)\) și \(f=D(B,d)\). Dacă ambele intrări sunt unu, \(d=0\) le blochează pe amândouă și obții \(e=f=1\). Dacă ambele sunt zero, tot \(e=f=1\). Când diferă, \(d=1\), iar una dintre ieșirile intermediare e zero. Așadar \(D(e,f)\) recunoaște exact cazul diferit.

\[
 d=D(A,B),\quad e=D(A,d),\quad f=D(B,d),\quad P=D(e,f).
\]
\[
 j=D(P,C),\quad r=D(P,j),\quad s=D(C,j),\quad S=D(r,s).
\]

Ai deja \(d=\neg G\) și \(j=\neg H\). Încă o aplicare a legii lui De Morgan îți dă \(C_{\mathrm{out}}=D(d,j)\). Numără porțile. Sunt \(4+4+1=9\), fiecare cu patru tranzistori. Pentru patru coloane identice ai \(4\cdot9\cdot4=144\) de tranzistori, înainte de stocare și circuitele de comandă. Am păstrat toate piesele inclusiv unde știm că primul transport este zero.

### 9.3. Urmărește firele robotului

Pe prima coloană ai \(A=B=1\), adică trei volți pe ambele porți ale tranzistorilor de jos din primul NAND. Nodul \(d\) coboară la masă. Nodurile \(e,f\) urcă la alimentare, deci \(P\) coboară. Cu \(C=0\) ai \(j=1\), iar ultimul NAND primește zero și unu. Ieșirea lui urcă la trei volți. Acela este firul care spune următoarei coloane că a primit un doi.

| Poziția \(i\) | \(A_i\) | \(B_i\) | \(C_i\) | \(P_i\) | \(S_i\) | \(C_{i+1}\) |
|---:|---:|---:|---:|---:|---:|---:|
| 0 | 1 | 1 | 0 | 0 | 0 | 1 |
| 1 | 0 | 1 | 1 | 1 | 0 | 1 |
| 2 | 1 | 0 | 1 | 1 | 0 | 1 |
| 3 | 0 | 0 | 1 | 0 | 1 | 0 |

Citește rezultatul de jos în sus, de la coloana cea mai valoroasă. Găsești \(1000_2\). În coloana doiurilor ai adunat un doi adus cu un doi deja prezent. Ai trimis un patru. În coloana patrurilor ai găsit încă un patru, deci ai trimis un opt. Acolo nu te mai aștepta nimic și ai putut păstra cifra unu.

De ce merge pentru toate intrările? Înmulțește egalitatea fiecărei coloane cu \(2^i\). Transportul din dreapta egalității valorează \(2^{i+1}C_{i+1}\), exact cât transportul de la intrarea coloanei următoare. Când aduni egalitățile, acești termeni se reduc. Rămâne \(A+B+C_0=S+16C_4\), unde acum literele mari fără indice reprezintă numerele complete. Dacă pierzi ultimul fir, din \(15+1=16\) păstrezi \(0000_2\). Acesta e prețul unei lățimi fixe pentru numere fără semn.

Încearcă întâi 5 și 3 pe câte patru biți, urmărește transportul prin fiecare sumator complet, apoi încearcă 15 și 1 și caută firul care salvează informația pierdută.

[[DEMO:sumator]]

## 10. Cum păstrezi un răspuns după ce a dispărut întrebarea

### 10.1. Închide drumul în cerc

Schimbă acum cele două numere de la intrare. După ce semnalele străbat porțile, ai pierdut optul. Ca să-l păstrezi, încearcă o legătură pe care până aici ai evitat-o. Du ieșirea unui inversor în alt inversor și întoarce-te la intrare.

```text
       ╭────────────────────────────────╮
       ▼                                │
       ●────► NU ────► ● ────► NU ──────╯
       Q               opusul lui Q
```

Pornește cu \(Q=3\,\mathrm V\). Primul inversor trage nodul vecin la zero. Tocmai acest zero ține deschis pMOS-ul celui de-al doilea inversor, care alimentează din nou nodul \(Q\). Dacă o perturbație mică îi fură puțină sarcină, o primește înapoi. Pornește cu zero și urmărește singur drumul prin nMOS. Ai găsit ambele stări stabile ale unui **bistabil**.

Dar nu găsisem și o tensiune de \(1{,}5\,\mathrm V\) care se reproduce prin inversare? Da. Într-un inversor real proiectat pentru logică, în acea zonă o mică variație la intrare produce o variație mai mare, de semn opus, la ieșire. După două inversări eroarea revine cu același semn, amplificată. Echilibrul din mijloc e instabil.

Ca să scrii fără să te lupți cu inversorul, taie firul de întoarcere și pune acolo un selector. Numește \(D\) cifra dorită și \(E\) permisiunea de scriere. Dacă \(E=1\), la intrarea perechii lași să treacă \(D\). Dacă \(E=0\), lași să treacă ieșirea perechii. Scrie câte un ȘI pentru fiecare drum permis, apoi unește drumurile prin SAU.

\[
 Q_{\mathrm{nou}}=(E\land D)\lor(\neg E\land Q_{\mathrm{vechi}}).
\]

Cu \(E=1\) ieșirea urmărește datele inclusiv dacă le schimbi de mai multe ori. Cu \(E=0\) bucla se întreține singură cât timp are alimentare. Acesta e un **latch** transparent pe nivelul unu. Dacă întorci prin sumator ieșirea la intrarea aceluiași latch și îl lași deschis, riști să aduni trei de mai multe ori. Cum lași rezultatul să treacă o singură dată?

### 10.2. Unde pui granița între două adunări

Generează un semnal care alternează periodic între zero și unu. Îi spui **ceas**. Leagă două latch-uri în șir. Primul e transparent cât ceasul e jos, al doilea cât ceasul e sus. Presupune că îl închizi pe primul înainte să-l deschizi pe al doilea.

```text
 Date ───► [deschis jos] ───► [deschis sus] ───► Q
                 ▲                   ▲
                 │                   │
 Ceas ───┬────► NU                   │
         ╰───────────────────────────╯
```

La trecerea de jos în sus, numită **front crescător**, primul reține datele. Al doilea copiază acea fotografie și o arată sumatorului. La coborâre, al doilea se închide înainte să primească alte date. Ai un bistabil comandat pe front, numit și *flip-flop*. Pune patru în paralel, cu același ceas. Ai un **registru**. Pe front, cele patru intrări \(3,0,0,0\) în volți devin noul cuvânt memorat, \(1000_2\).

Cât de repede poți repeta fotografia? Presupune că după front registrul sursă are nevoie de cel mult o nanosecundă ca să prezinte datele. O nanosecundă, ns, e o miliardime de secundă. Acordă întregului drum prin porți și fire cel mult \(7\,\mathrm{ns}\). Registrul destinație cere date stabile cu \(2\,\mathrm{ns}\) înaintea frontului următor. Acest avans se numește timp de pregătire, *setup*. Adună intervalele consecutive, presupunând că frontul ajunge simultan la ambele registre.

\[
 T_{\min}=t_{\mathrm{ieșire}}+t_{\mathrm{logică}}+t_{\mathrm{setup}}
 =1+7+2=10\,\mathrm{ns}.
\]

Perioada \(T\) e distanța în timp dintre două fronturi crescătoare. Într-o secundă încap \(1/T\) perioade. Un ciclu pe secundă e un hertz, Hz, iar un milion fac un megahertz, MHz.

\[
 \boxed{f_{\max}=1/T_{\min}=1/(10\cdot10^{-9})=100\,\mathrm{MHz}}.
\]

Verifică și drumul cel mai scurt. Dacă datele trebuie păstrate încă \(0{,}5\,\mathrm{ns}\) după front, iar prima schimbare poate sosi după \(0{,}8\,\mathrm{ns}\), ai o rezervă de \(0{,}3\,\mathrm{ns}\). Această cerință de menținere, *hold*, privește același front. Încetinirea ceasului nu o repară. O schimbare în fereastra interzisă poate lăsa bistabilul un timp imprevizibil lângă echilibrul instabil. Vezi [cum se stabilesc condițiile de timp](https://computationstructures.org/notes/sequential_logic/notes.html). Vom presupune că modulul roții a terminat deja transferul în ritmul ceasului nostru.

### 10.3. Ce rămâne când scoți bateria

Vrei să alegi o citire dintre multe. Așază cuvintele pe rânduri și dă fiecăruia un număr, **adresa**. Cu doi biți ai câte două alegeri independente, deci \(2^2=4\) rânduri. Pentru adresa \(10_2\), circuitul care selectează rândul cere primul bit direct și al doilea inversat, legate prin ȘI. Repetă pentru fiecare combinație. Ai construit un decodor. Cu patru coloane păstrezi \(4\cdot4=16\) biți.

Într-o memorie cu acces direct poți alege orice rând fără să le parcurgi pe cele dinainte. Prescurtarea engleză e RAM. Urmărește ce se află la întâlnirea unui rând cu o coloană în [cele două variante de RAM](https://computationstructures.org/lectures/lectures.pdf#page=393).

În [varianta statică, **SRAM**](https://shd.mit.edu/2025/lectures/readings/6191-fall2023/L12.pdf#page=5), recunoști cei doi inversori legați în cerc. Mai pui câte un tranzistor de acces la fiecare nod. Obții \(2\cdot2+2=6\) tranzistori pe bit. Înainte de citire încarci două fire de coloană la aceeași tensiune ridicată. Selectezi rândul. Nodul aflat jos descarcă puțin unul dintre fire. Un amplificator detectează care fir a coborât. La scriere impui tu tensiuni opuse pe fire, suficient de ferm ca să răstorni bucla. Tranzistorii trebuie dimensionați astfel încât simpla citire să n-o răstoarne.

În varianta dinamică, **DRAM**, păstrezi sarcina pe un condensator și îl legi la fir printr-un tranzistor. Să zicem că firul are capacitatea \(9C\), celula are \(C\), iar firul a fost pregătit la jumătatea alimentării. Când le unești, sarcinile se adună. La final ai aceeași tensiune pe ambele, deci împarți sarcina totală la capacitatea totală.

\[
 V_f=\frac{CV_{\mathrm{celulă}}+9C\cdot1{,}5}{10C}
 =\begin{cases}1{,}65\,\mathrm V & \text{pentru }3\,\mathrm V,\\
 1{,}35\,\mathrm V & \text{pentru }0\,\mathrm V.\end{cases}
\]

Ai de detectat doar \(0{,}15\,\mathrm V\) de o parte sau de alta a mijlocului. Tocmai ai stricat tensiunea inițială din celulă. Amplificatorul o reface cât rândul e selectat. Chiar și rândurile uitate trebuie reîmprospătate periodic, fiindcă sarcina se scurge.

Ambele memorii pierd datele fără alimentare. Pentru programul robotului poți folosi **flash**. În [celula cu poartă flotantă](https://www.micron.com/content/dam/micron/educatorhub/intro-to-memory/micron-intro-to-memory-presentation.pdf#page=58) mai ai un conductor izolat în care poți introduce electroni aplicând un câmp suficient de intens. Unda electronului poate traversa o barieră izolatoare subțire, fenomen numit tunelare. La câmp mic probabilitatea scade foarte mult. Sarcina captivă poate rămâne după deconectare și schimbă tensiunea de prag. Dacă alegi la citire o tensiune între cele două praguri, canalul conduce într-o stare și rămâne blocat în cealaltă. Ai citit un bit măsurând un curent.

## 11. Cine alege ce se întâmplă la următorul front

### 11.1. Cum îi dai sumatorului mai multe întrebuințări

Pe robot ai vrea uneori să aduni impulsurile, alteori să afli doar dacă numărul lor e impar. Ajunge să păstrezi cifra unităților. Încearcă un ȘI între fiecare cifră din \(0101\) și cifra corespunzătoare din \(0001\). Obții \(0001\). Al doilea număr se numește mască, fiindcă a ascuns toate coloanele în afară de una.

Construiește alături de sumator aceste patru porți ȘI. Ai două răspunsuri disponibile simultan. Pune câte un selector la fiecare ieșire, exact ca la latch. Folosește același fir \(m\) pentru toate. Dacă \(S_i\) este cifra sumei și \(L_i\) rezultatul logic, alegi

\[
 Y_i=(\neg m\land S_i)\lor(m\land L_i).
\]

Ai o **unitate aritmetică și logică**, prescurtat ALU după numele englezesc. Pentru intrările robotului, la \(m=0\) obții \(1000\), iar la \(m=1\) obții \(0001\), fiindcă numai unitățile sunt comune lui \(0101\) și \(0011\).

### 11.2. Un program pe care îl poți executa cu degetul

Pune primul număr la adresa \(00\) din memoria de date și creșterea la \(01\). Rezervă rândul \(10\) pentru rezultat. Un registru numit **acumulator**, A, va ține primul operand și va primi răspunsul. La pornire alegi zero pentru el și pentru rândul rezultatului.

Mai pune o memorie, separată, pentru program. Din fiecare cuvânt de patru biți, primii doi spun ce să faci, ultimii doi aleg adresa din memoria de date. Registrul care indică rândul curent din program se numește contor de program, PC. Îl pornești de la zero.

```text
 PC ──► program ──┬──► operație ──► decodor ──► comenzi
                  ╰──► adresă ────► memorie de date
                                          │
                                          ▼
 A ────────────────────────────► ALU ◄────┤
                                  │       │
                                  ▼       ▼
                              selector pentru A ──► A nou
```

Pentru a urmări legăturile, ține minte ce poate primi fiecare registru. La încărcare, selectorul lui A copiază direct datele citite. La adunare copiază ieșirea ALU cu \(m=0\). La salvare, A își păstrează conținutul și îl trimite memoriei. La oprire toate scrierile sunt dezactivate și PC rămâne pe loc. Pentru celelalte comenzi un mic sumator calculează \(PC+1\). Am folosit toate combinațiile de comandă. Dacă vrei să ceri și operația logică din program, trebuie să schimbi codificarea.

Cine înțelege aceste instrucțiuni? Notează cei doi biți de comandă cu \(a,b\), de la stânga. Firul de adunare e \(\neg a\land b\), iar permisiunea de scriere în memorie e \(a\land\neg b\). Pentru actualizarea lui A ajunge \(\neg a\). Poți verifica fiecare fir punând degetul pe primele două cifre din tabel.

Presupune că memoriile oferă la citire datele în același ciclu, că scrierile au loc pe frontul final și că tot drumul încape în bugetul de timp ales. Citește PC la începutul rândului și ultimele două coloane după front.

| Ciclul | PC | Instrucțiune | Ce trece prin circuit | A după | Rândul 10 după |
|---:|---|---|---|---|---|
| 1 | 00 | 00 00 | Încarcă 0101 de la 00 | 0101 | 0000 |
| 2 | 01 | 01 01 | Adună 0011 de la 01 | 1000 | 0000 |
| 3 | 10 | 10 10 | Scrie A la 10 | 1000 | 1000 |
| 4 | 11 | 11 00 | Oprește, ignoră adresa | 1000 | 1000 |

La \(20\,\mathrm{ns}\) acumulatorul preia optul. Îl vezi la ieșire cel târziu la \(21\,\mathrm{ns}\). La \(30\,\mathrm{ns}\) memoria îl preia. La \(40\,\mathrm{ns}\) ai urmărit și ciclul de oprire. Schimbă numai a doua instrucțiune în \(01\ 00\). Acum citești încă o dată cinci și găsești \(1010_2=10\) în același circuit. Tocmai ai programat un procesor schimbând un singur bit în memoria de program.

## 12. Câte adunări încap într-o secundă

### 12.1. Ce câștigi dacă împarți drumul

În timp ce sumatorul lucrează, memoria de program ar putea prezenta deja instrucțiunea următoare. Separă citirea instrucțiunii, execuția și scrierea prin registre. Fiecare păstrează și comenzile care aparțin datelor sale. Ai o conductă de prelucrare, în engleză **pipeline**. Încearcă întâi cu trei operații independente, numite A, B și C.

| Etapa | Ciclul 1 | 2 | 3 | 4 | 5 |
|---|---|---|---|---|---|
| Citești | A | B | C | — | — |
| Execuți | — | A | B | C | — |
| Scrii | — | — | A | B | C |

Prima termină după trei perioade. Fiecare operație următoare mai cere o perioadă până la ieșire. Pentru \(N\) operații și \(s\) etape obții \(s+(N-1)\) cicluri ideale. Presupune că ai împărțit cele șapte nanosecunde de logică în \(2,3,2\). Etapa cea mai lentă fixează noua perioadă la \(1+3+2=6\,\mathrm{ns}\). Prima operație durează acum \(3\cdot6=18\,\mathrm{ns}\). Pentru toate trei ai \(5\cdot6=30\,\mathrm{ns}\), exact cât înainte. Pentru zece ai \(12\cdot6=72\,\mathrm{ns}\) în loc de \(100\,\mathrm{ns}\). Ai separat [timpul de așteptare al unui rezultat de ritmul livrării rezultatelor](https://computationstructures.org/notes/performance/notes.html).

Încearcă acum programul nostru. În ciclul al treilea adunarea ar citi A înainte ca încărcarea să-l scrie la sfârșitul ciclului. Ai aduna zero cu trei. Poți aștepta un ciclu sau poți duce valoarea deja calculată din registrul dintre etape direct la intrarea ALU. Ai nevoie de aceeași grijă când salvarea cere suma. Tabelul ideal ascundea tocmai aceste dependențe.

### 12.2. Dacă memoria întârzie

La fiecare tură a roții ai putea reciti aceleași instrucțiuni. Ține aproape de procesor o copie a unui grup de cuvinte vecine, împreună cu adresa de început și un bit care spune dacă ai încărcat copia. La citire verifici dacă adresa cerută aparține grupului valid. Dacă da, folosești copia. Dacă nu, aduci grupul din memoria mare. Această memorie intermediară se numește [cache](https://computationstructures.org/lectures/caches/caches.html). Pentru date modificabile trebuie să decizi și când actualizezi originalul.

Presupune că verificarea durează \(2\,\mathrm{ns}\) la fiecare cerere și că din o sută de citiri cinci mai cer câte \(60\,\mathrm{ns}\). Împarte timpul total la numărul de cereri. Cu \(p\) fracția de ratări și \(t_r\) costul suplimentar al uneia, ai

\[
 \bar t=t_{\mathrm{verificare}}+p\,t_r
 =\frac{100\cdot2+5\cdot60}{100}=5\,\mathrm{ns}.
\]

Media încape în șase nanosecunde. O ratare individuală durează \(62\,\mathrm{ns}\). Dacă ai nevoie chiar acum de acele date, trebuie să oprești avansul etapelor care le așteaptă.

### 12.3. Ce plătește bateria pentru un unu

Revino la ieșirea inversorului. Firele și porțile comandate formează împreună o capacitate \(C\). Ca să urci de la zero la \(V\), sursa livrează \(Q=CV\). Fiecare coulomb plecat din sursa cu tensiune constantă costă \(V\) jouli. Energia luată e deci \(VQ=CV^2\).

De ce găsești uneori în formulă o jumătate? Pe condensator tensiunea crește liniar cu sarcina, de la zero la \(V\). Aria de sub dreapta tensiune în funcție de sarcină e triunghiul \(QV/2\). Atât rămâne stocat. Restul se disipă la încărcare. La descărcarea obișnuită prin nMOS se disipă și jumătatea păstrată.

Numără în medie \(\alpha\) urcări pe ciclu. La frecvența \(f\) ai \(\alpha f\) încărcări pe secundă. Energia pe secundă e puterea, măsurată în wați, W. Alege pentru un fir \(C=20\,\mathrm{fF}\), unde un femtofarad înseamnă \(10^{-15}\,\mathrm F\), și o urcare la patru cicluri în medie. Revino la ceasul inițial.

\[
 \boxed{P_{\mathrm{din}}=\alpha CV^2f}
 =\tfrac14\cdot20\cdot10^{-15}\cdot3^2\cdot10^8
 =4{,}5\cdot10^{-6}\,\mathrm W.
\]

În trecerea lui A din \(0101\) în \(1000\) ai o singură urcare, pe firul opturilor. Pentru el sursa a dat \(180\cdot10^{-15}\,\mathrm J\). Două fire au coborât, eliberând energie stocată anterior. Pentru consumul întregului procesor trebuie să numeri și nodurile interioare, ceasul, curentul din timpul conducerii simultane și scurgerile. Dacă înjumătățești tensiunea, termenul calculat scade de patru ori la aceeași activitate și frecvență. Dar cu poarta la \(1{,}5\,\mathrm V\) ai doar \(0{,}25\,\mathrm{mA}\) la saturație. Verifică din nou cât durează comutarea.

## 13. Cum ajunge desenul în cristal

### 13.1. De la lingou la primul fir

Întoarce-te la siliciul purificat. Dacă îl lași să se solidifice pornind din multe locuri, poți obține cristale orientate diferit. Vrei să alegi tu orientarea. Atingi topitura cu un cristal mic, numit sămânță. Îl rotești și îl ridici încet, controlând temperatura. Atomii care se solidifică la suprafața lui continuă aranjamentul existent. Obții un corp lung, **lingoul**. Îl tai în discuri, le netezești și le lustruiești. Poți urmări [procesul de creștere și pregătire a plachetelor la SUMCO](https://www.sumcosi.com/english/products/process/).

Imaginează-ți că ai de făcut cele două insule n+ de la sursă și drenă. Cum ferești fâșia dintre ele? Acoperă placheta cu un strat protector și peste el întinde o peliculă sensibilă la lumină, numită fotorezist. Proiectează pe ea desenul unei măști, asemenea unui diapozitiv. Alege un rezist pozitiv. Porțiunile luminate devin mai ușor de dizolvat la developare. Rămân ferestre unde ai trimis lumină. Această copiere a desenului se numește **fotolitografie**.

Prin ferestre îndepărtezi materialul de dedesubt cu o reacție chimică bine aleasă. Operația se numește **corodare**. Îndepărtezi rezistul rămas. Prin deschiderile din protecție poți trimite atomi de dopant încărcați electric, accelerați de un câmp. Aceasta e **implantarea ionică**. Un tratament termic ajută la repararea cristalului și la așezarea dopanților în poziții în care devin activi. Vezi [pașii de fabricație descriși de ASML](https://www.asml.com/en/news/stories/2021/semiconductor-manufacturing-process-steps) și [capitolul despre tehnologia de fabricație din manualul lui Hu](https://www.chu.berkeley.edu/modern-semiconductor-devices-for-integrated-circuits-chenming-calvin-hu-2010/).

Poți lega implantarea de cubul de la început. Imaginează-ți pentru corpul slab dopat o distribuție uniformă până la adâncimea \(d=1\,\mathrm{\mu m}\), cu toți atomii activi. Sub aria \(A\) ai \(NAd\) atomi introduși. Împarte la arie și obții doza necesară pe suprafață.

\[
 \Phi=Nd=10^{16}\cdot10^{-4}=10^{12}\,\mathrm{cm^{-2}}.
\]

Pe pătratul de un micrometru latură regăsești \(10^{12}\cdot10^{-8}=10^4\) atomi. În realitate ionii se opresc la adâncimi diferite. Pentru regiunile n+ îți trebuie alt profil și o concentrație mai mare. Am izolat rolul ferestrelor. Într-un proces în care poarta însăși maschează implantarea, construiești întâi poarta și astfel marginile se aliniază singure.

Repetând depunerea, desenarea și îndepărtarea selectivă, obții izolatorul, poarta și contactele. Mai ai de unit drenele inversorului. Depui izolator, deschizi șanțuri orizontale și găuri spre nivelul inferior, apoi le umpli cu metal și îndepărtezi surplusul. Aceasta e [metalizarea cu legături între niveluri](https://www.appliedmaterials.com/us/en/semiconductor/products/processes/ecd.html). Două fire se pot încrucișa la înălțimi diferite. Dacă uiți gaura dintre ele acolo unde vrei contact, desenul văzut de sus poate părea perfect și totuși transportul nu ajunge la coloana vecină.

### 13.2. Cât de îngustă poate fi o linie de lumină

La o margine, undele se răspândesc și în alte direcții. Efectul se numește difracție. Cu cât liniile se repetă mai des, cu atât trebuie să prinzi raze mai înclinate ca să reconstruiești alternanța luminos, întunecat. Dacă prinzi numai lumina care merge drept înainte, vezi media.

Desenează două raze paralele plecate de la puncte vecine ale modelului, separate prin pasul \(p\). Dacă razele fac unghiul \(\theta\) cu perpendiculara pe mască, una are un avans de \(p\sin\theta\). Îl obții proiectând distanța dintre puncte pe direcția razei. Sinusul este raportul catetei opuse unghiului la ipotenuză. În vid, prima întărire laterală apare când avansul e o lungime de undă, deci \(p\sin\theta=\lambda\).

Într-un mediu cu indice de refracție \(n\), lumina merge de \(n\) ori mai încet și lungimea de undă devine \(\lambda/n\). Dacă cel mai mare unghi acceptat e \(\theta_{\max}\), produsul \(NA=n\sin\theta_{\max}\) se numește apertură numerică. Ai găsit scara \(\lambda/NA\) pentru pas. La linii și spații egale, lățimea unei linii e jumătate din pas. Felul în care iluminezi masca și pragul la care reacționează rezistul schimbă coeficientul. Le cuprinzi în \(k_1\) în [formula Rayleigh pentru litografie](https://www.asml.com/en/technology/lithography-principles/rayleigh-criterion). Argumentul geometric explică dependența, fără să prezică valoarea tehnologică a lui \(k_1\).

Alege \(k_1=0{,}40\) pentru exercițiu și folosește [apertura de \(0{,}33\) a unui sistem de proiecție EUV](https://www.asml.com/en/products/euv-lithography-systems/twinscan-nxe-3600d). EUV înseamnă ultraviolet extrem. [Lumina de \(13{,}5\,\mathrm{nm}\)](https://www.asml.com/en/products/euv-lithography-systems) provine din picături de staniu lovite cu impulsuri laser. Materialul devine un gaz de ioni și electroni care emite lumină. Aerul și sticla absorb puternic această radiație. Lucrezi în vid, cu mască reflectantă și oglinzi din multe straturi.

\[
 \boxed{CD=k_1\frac{\lambda}{NA}
 =0{,}40\frac{13{,}5}{0{,}33}\,\mathrm{nm}
 \simeq16{,}36\,\mathrm{nm}}.
\]

\(CD\) este dimensiunea critică estimată pentru desenul ales. Cum poți atunci să auzi de un proces de „3 nm”? [Numele nodului tehnologic](https://www-inst.eecs.berkeley.edu/~eecs151/fa24/static/lectures/lec09.pdf#page=28) identifică o generație de fabricație. Din el singur nu poți deduce lungimea porții, distanța dintre fire sau rezoluția unei expuneri. Cere dimensiunea concretă și precizează ce ai măsurat.

### 13.3. De ce ridici canalul de pe plachetă

Scurtează distanța dintre sursă și drenă. Câmpul drenei începe să coboare bariera de lângă sursă chiar când poarta cere oprirea. Cum îi dai porții mai mult control? Privește tranzistorul dinspre sursă, de-a lungul drumului electronilor. Conturul exterior reprezintă poarta, spațiul dintre ea și canal e izolatorul. Desenul arată fețele accesibile, fără scară.

```svg
<svg viewBox="0 0 640 220" role="img" aria-label="Secțiuni prin canal cu poarta pe o față la tranzistorul plan, pe trei la FinFET și de jur împrejur la GAA">
<g class="centru"><text x="110" y="27">Plan</text><text x="320" y="27">FinFET</text><text x="530" y="27">GAA</text></g>
<path class="ajutor punctat" d="M215 44V182M425 44V182"/>
<rect class="plin" x="44" y="120" width="132" height="48"/>
<rect class="plin" x="296" y="76" width="48" height="92"/>
<rect class="plin" x="473" y="93" width="114" height="40"/>
<path class="linie2" d="M44 108H176M284 168V64H356V168M461 81H599V145H461Z"/>
<g class="centru mic"><text x="110" y="149">canal</text><text x="530" y="118">canal</text><text x="110" y="202">deasupra</text><text x="320" y="202">și pe laterale</text><text x="530" y="202">și dedesubt</text></g>
</svg>
```

Ridică o nervură îngustă de siliciu, ca o înotătoare, în engleză *fin*. Poarta unui **FinFET** comandă partea de sus și ambii pereți. Pentru o secțiune dreptunghiulară de lățime \(w\) și înălțime \(h\) ai un contur comandat \(w+2h\). Desprinde apoi canalul și treci poarta și pe dedesubt. Obții \(2w+2h\). Aceasta e geometria **GAA**, din *gate-all-around*. Poți suprapune mai multe foi subțiri, fiecare înconjurată de poartă. Vezi [secțiunile explicate de imec](https://www.imec-int.com/en/imec-magazine/imec-magazine-december-2019/scaling-cmos-beyond-finfets-from-nanosheets-and-forksheets-to-cfets). Conturul îți arată unde acționează câmpul. Pentru curentul real al acestor structuri nu mai ajunge formula cu canal lung.

### 13.4. Câte exemplare funcționează

Pe aceeași plachetă repeți procesorul de multe ori. Testezi exemplarele și împarți numărul celor bune la numărul celor testate. Aceasta e fracția de fabricație reușită, numită **randament**. De ce poate fi scump să dublezi aria unui circuit?

Presupune că defectele fatale cad independent și uniform, în medie \(D=0{,}2\) pe centimetru pătrat. Împarte aria \(A\) a unui exemplar în \(m\) petice egale, atât de mici încât șansa a două defecte în același petic devine neglijabilă. Șansa ca un petic să fie curat e aproximativ \(1-DA/m\). Ca toate să fie curate, înmulțești probabilitățile.

\[
 Y\simeq(1-DA/m)^m,\qquad \boxed{Y=e^{-DA}}\quad
 \text{la limita peticelor foarte mici}.
\]

Am folosit limita \((1+x/m)^m\to e^x\), o definiție a exponențialei. Pentru \(A=1\,\mathrm{cm^2}\) obții \(e^{-0{,}2}\simeq81{,}87\%\). Pentru două asemenea suprafețe lipite trebuie ca ambele să fie bune. Obții \(Y^2=e^{-0{,}4}\simeq67{,}03\%\). Acestea sunt șanse în modelul ales. Defectele grupate și posibilitatea de a înlocui un rând defect de memorie schimbă predicția.

## 14. Înapoi la roată

Acoperă ultima linie și încearcă să o refaci. Pe ramura din stânga ai câteva rezultate de proiectare. În dreapta ai o execuție a programului pe circuitul proiectat. Dioda și tranzistorul au roluri diferite. Curentul diodei nu se varsă în sumator.

```text
 Cuarț ──► siliciu ──► cristal          Disc cu fante
                          │                   │
 Dopaj 10¹⁶ pe cm³ ───────┤                   ▼
                          ▼             5 și încă 3
 Joncțiune la echilibru, 0,7143 V       0101 și 0011
                          │                   │
 Poartă izolată, prag 1 V │                   ▼
                          ▼             Fire la 0 sau 3 V
 CMOS ──► 36 porți NAND ──────────────► 4 sumatoare complete
                                              │
 Transporturi de la dreapta ──► 1, 1, 1, 0    │
                                              ▼
 Front la 20 ns ──────────────────────► A primește 1000
                                              │
 Front la 30 ns ──────────────────────► Memoria păstrează 8
```

| Ce vrei să refaci | Relația de folosit |
|---|---|
| Valoarea unui cuvânt | \(N=\sum_i 2^ib_i\), aduni contribuțiile pozițiilor |
| Legături și particule în volum | \(4M/2=2M,\quad M=N\mathcal V\) pentru concentrația \(N\) |
| Energie, curent și lumină | \(E=qV,\ I=\Delta Q/\Delta t,\ E_\gamma=h\nu=hc/\lambda\) |
| Populații la echilibru | \(np=n_i^2,\ n-p=N_D-N_A\) |
| Barieră și agitație termică | \(U_T=k_BT/q,\ V_{bi}=U_T\ln(N_AN_D/n_i^2)\) |
| Regiune golită | \(N_Ax_p=N_Dx_n,\ W=x_p+x_n=\sqrt{2\varepsilon_sV_{bi}(1/N_A+1/N_D)/q}\) |
| Vârful câmpului | \(E_{\max}=qN_Ax_p/\varepsilon_s=2V_{bi}/W\) |
| Diodă și iluminare | \(I=I_S(e^{V/(n_dU_T)}-1),\ V_{oc}=U_T\ln(1+I_L/I_S)\) pentru \(n_d=1\) |
| Bipolar | \(I_E=I_C+I_B,\ I_C/I_B=a/(1-a)\) |
| Condensator și prag | \(C=Q/V=\varepsilon A/d,\ V_{th}=V_{FB}+\psi_s+\sqrt{2\varepsilon_s qN_A\psi_s}/C_{ox}\) |
| Canal lung | \(k=\mu C_{ox}Z/L,\ u=V_{GS}-V_{th},\ I=0\) dacă \(u\le0\) |
| Canal deschis | \(I=k(uV_{DS}-V_{DS}^2/2)\) până la \(V_{DS}=u\), apoi \(ku^2/2\) |
| Logică și transport | \(D(A,B)=\neg(A\land B),\ P=A\oplus B,\ S=P\oplus C,\ C_{\mathrm{out}}=(A\land B)\lor(P\land C)\) |
| Selector și memorare | \(Y=(\neg m\land X_0)\lor(m\land X_1)\), cu \(X_0=Q\) pentru păstrare |
| Citire prin împărțirea sarcinii | \(V_f=(C_1V_1+C_2V_2)/(C_1+C_2)\) |
| Ceas și etape | \(T\ge t_{\mathrm{ieșire}}+t_{\mathrm{logică}}+t_{\mathrm{setup}},\ f=1/T,\ t_{\mathrm{ideal}}=(s+N-1)T\) |
| Memorie și consum | \(\bar t=t_{\mathrm{verificare}}+pt_r,\ E_C=CV^2/2,\ P_{\mathrm{din}}=\alpha CV^2f\) |
| Implantare și expunere | \(\Phi=Nd,\ NA=n\sin\theta_{\max},\ CD=k_1\lambda/NA\) |
| Contur și randament | \(w+2h,\ 2(w+h),\ Y=e^{-DA}\) în modelele de mai sus |

Închipuie-ți că la un târg plătești cu jetoane de 1, 2, 4 și 8 puncte. La primul ghișeu dai două jetoane de un punct și primești unul de două puncte. Mai ai unul de două puncte, așa că la ghișeul următor le schimbi pe unul de patru. Împreună cu cel de patru pe care îl aveai deja, îl poți schimba pe unul de opt. Fiecare casier vede numai ce are pe tejgheaua lui și ce i-a întins vecinul. În cristal, firul de transport ține locul mâinii întinse. La ultimul ghișeu rămâne un singur jeton, iar valoarea lui vine din locul în care a ajuns. De aceea, când oprești roata, trei fire la masă și unul la trei volți îți spun că au trecut opt fante.
