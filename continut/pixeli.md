# Cum se face un pixel

## 1. Unde a dispărut portocaliul?

Ai pus pe ecranul robotului un disc portocaliu. Camera trebuie să-i găsească centrul. Până să pornești programul, apropii o lupă de mijlocul discului. Pe ecranul pe care îl vom studia vezi șiruri de fâșii roșii, verzi și albastre. Cele albastre abia se văd. Muți lupa pe marginea albă a ferestrei. Aceleași fâșii, de data asta toate aprinse. Unde e albul? Ridici lupa. A reapărut.

Te întorci la program. Alegi un loc din mijlocul discului și citești cele trei numere pe care le-ai scris acolo, \(255,180,40\). Îndrepți camera spre ecran. Dacă citești locul corespunzător din fotografie, ai dreptul să te aștepți la aceleași numere?

**Cum transformi trei numere într-o culoare pe care o vezi și ce ar trebui să se întâmple ca să le poți recupera din lumină?**

Numești **pixel** un loc din grila unei imagini, împreună cu valoarea de acolo. Pe ecran îi corespunde, în condițiile noastre, o celulă fizică. În cameră vei întâlni încă o grilă, făcută din mici colectoare de lumină. Pune pe masă trei foi de hârtie cu pătrățele diferite. Poți desena același disc pe fiecare. Nu ai motiv să crezi că pătrățelele se suprapun.

```text
    culoarea aleasă în program
                │
                ▼
    memoria cu imaginea gata de afișat
                │
                ▼
    citire în ordine și transport către ecran
                │
                ▼
    alegerea rândului și scrierea pe coloane
                │
                ▼
    sarcină electrică păstrată în celulă
                │
                ▼
    lumină filtrată sau produsă pe loc
                │
                ├─────────────────────► ochi ──► portocaliu
                ▼
    obiectivul camerei și filtrele de culoare
                │
                ▼
    electroni colectați și numărați indirect
                │
                ▼
    culori reconstruite ──► fotografie ──► fișier comprimat
```

Vom folosi un ecran cu \(1920\) de locuri pe orizontală și \(1080\) pe verticală. El primește \(60\) de imagini complete pe secundă. Păstrăm discul nemișcat. Alegem o zonă uniformă suficient de mare încât obiectivul să amestece fâșiile fără să prindă și fundalul. Spre sfârșit vom muta obiectivul la margine ca să vezi ce avantaj ne-a dat această alegere.

O precizare despre descoperirea cu lupa. La ecranul ales nu găsești o fâșie separată pentru alb. Lumina pe care o vezi ca alb există fizic, iar alte panouri pot avea chiar un element alb separat. Deocamdată ne interesează de ce funcționează atât de bine un ecran construit numai cu cele trei feluri de fâșii. Pentru asta merită să desfaci mai întâi capătul din dreapta al schemei, ochiul.

## 2. Câtă informație despre lumină încape într-o culoare?

### 2.1. Ce ar măsura un instrument

Îndreaptă spre ecran un aparat care separă lumina după cât de repede oscilează câmpul ei electric. Câmpul electric îți spune ce forță ar simți o sarcină electrică de probă. Într-o undă luminoasă direcția și mărimea lui se schimbă pe măsură ce unda trece. Distanța dintre două creste succesive, măsurată în direcția de mers, se numește **lungime de undă** și o scriem \(\lambda\). Poți urmări mișcarea în [Electricitate, magnetism și lumină](electricitate.html).

La ieșirea aparatului pui o riglă. De-a lungul ei găsești lungimi de undă diferite. În dreptul fiecărui interval îngust măsori puterea luminoasă primită, adică energia sosită într-o secundă. Lista puterilor pe intervale îți descrie **spectrul**. Dacă înjumătățești lățimea intervalelor, trebuie să ții seama că fiecare colectează acum o porțiune mai mică din lumină.

Îți propun să construiești un detector pe hârtie. Împarte spectrul în câteva benzi. Scrie \(P_i\) pentru puterea deja adunată în banda cu numărul \(i\). Să presupunem că detectorul dă un răspuns \(s_i\) pentru fiecare unitate de putere în acea bandă. Dacă dublezi puterea, se dublează răspunsul. Un dispozitiv care respectă această proporție și adună răspunsurile intră în categoria dispozitivelor **liniare**.

Pentru o singură bandă ai \(P_i s_i\). Deschizi pe rând toate trecerile și aduni. Litera grecească mare sigma îți scurtează munca de scriere.

\[
A=P_1s_1+P_2s_2+\cdots=\sum_i P_i s_i.
\]

Încearcă operația cu lumina albă de calibrare a ecranului. O vom descrie prin trei contribuții, câte una pentru fiecare sursă, în loc de multe benzi înguste. E permis fiindcă poți aduna întâi benzile din fiecare sursă și apoi cele trei rezultate. Dacă sursele lucrează la fracțiile \(r,g,b\) din puterea lor maximă, iar la maxim dau răspunsurile \(a_R,a_G,a_B\), obții

\[
A=a_Rr+a_Gg+a_Bb.
\]

Pentru detectorul de luminozitate pe care îl vom defini imediat, contribuțiile alese prin convenția de culoare sunt \(0{,}2126\), \(0{,}7152\) și \(0{,}0722\), rotunjite. Cu toate sursele la maxim ai \(0{,}2126+0{,}7152+0{,}0722=1\). Tocmai ai stabilit unitatea în care vei măsura portocaliul.

### 2.2. Ce păstrează ochiul

În spatele ochiului ai o peliculă vie sensibilă la lumină, **retina**. Celulele numite bastonașe te ajută să vezi când lumina e puțină. În condițiile luminoase ale experimentului nostru lucrezi mai ales cu alte celule, conurile. În vederea obișnuită în culori ai trei familii de conuri. Le spui S, M și L după preferința pentru unde scurte, mijlocii și lungi. Domeniile lor se suprapun, așa că aceeași undă poate stimula mai multe familii. [Webvision descrie receptorii și răspunsurile lor spectrale](https://www.ncbi.nlm.nih.gov/books/NBK83088/).

Imaginează-ți că fiecare familie face propria sumă de mai sus, cu propria listă de sensibilități. Este un model al captării inițiale. Mai departe, celulele comunică între ele, semnalele se adaptează la iluminare și creierul ține seama de împrejurimi. De aceea păstrăm fixate fundalul, iluminarea camerei și locul în care privești.

Cum pot două spectre diferite să dea același rezultat? Închipuie-ți că ai împărțit lumina în patru benzi independente și ai doar trei citiri. Schimbi puțin puterea din ultima bandă. Dacă primele trei benzi îți permit să modifici independent cele trei citiri, poți regla puterile lor astfel încât să anulezi exact efectul schimbării. Pleacă de la puteri pozitive și fă o schimbare suficient de mică încât să nu fii nevoit să scoți mai multă lumină decât aveai.

Ai rezolvat, în cuvinte, trei ecuații cu patru necunoscute. Ai ales liber o necunoscută și le-ai potrivit pe celelalte. Dacă unele ecuații repetă informație, ai chiar mai multă libertate. Acesta e motivul matematic pentru care pierderea informației despre spectru este inevitabilă. Două lumini cu spectre diferite care se potrivesc colorimetric în condițiile date se numesc [metamere, în terminologia CIE](https://cie.co.at/eilvterm/17-23-008). Fenomenul se numește **metamerism**.

Acum înțelegi și limita trucului. Un ecran poate doar adăuga lumină de la fiecare sursă, până la un maxim. Dacă rezolvarea celor trei ecuații cere o contribuție negativă de roșu, n-ai de unde s-o iei. Mulțimea culorilor realizabile cu sursele disponibile se numește *gamut*. În plus, un aparat de fotografiat cu alte sensibilități poate distinge două lumini care ție îți par identice.

### 2.3. Cum dai altcuiva o măsurătoare repetabilă

Ar fi incomod să precizezi pentru fiecare fotografie ai cui ochi au servit drept instrument. Comisia Internațională de Iluminat, prescurtat CIE, definește un observator standard prin funcții de ponderare. Aplici aceleași sume ca mai sus cu trei liste de ponderi și obții coordonatele \(X,Y,Z\). Ele sunt o alegere matematică de coordonate pentru potrivirea culorilor. Nu poți pune câte un electrod pe fiecare tip de con și să citești direct aceste numere. Vezi [definiția spațiului colorimetric](https://cie.co.at/eilv/193) și [funcțiile observatorului standard](https://cie.co.at/datatable/cie-1931-colour-matching-functions-2-degree-observer).

Coordonata \(Y\) are o proprietate folositoare. Cu scara fizică potrivită măsoară **luminanța**, adică lumina trimisă într-o direcție, raportată la suprafața aparentă a sursei și ponderată după sensibilitatea vizuală la lumină de zi. Unitatea este candela pe metru pătrat, scrisă \(\mathrm{cd/m^2}\). Cu albul fixat la unitate, lucrezi cu luminanța relativă. O suprafață cu jumătate din luminanță nu ți se va părea obligatoriu pe jumătate la fel de luminoasă.

Mai avem o piedică. În ecuațiile de mai sus intră fracții de putere. În program ai trei numere întregi. Înainte să le înmulțești cu ponderile, trebuie să afli ce lumină comandă.

## 3. Câtă lumină înseamnă verdele 180?

### 3.1. De la cod la putere

Fiecare fâșie comandată separat se numește **subpixel**. Luăm câte una roșie, verde și albastră, în ordinea literelor englezești R, G și B. Fiecare primește un număr scris cu opt cifre binare. O cifră binară, sau bit, poate fi zero sau unu. La fiecare poziție nouă dublezi numărul de șiruri posibile, fiindcă fiecărui șir vechi îi poți adăuga oricare dintre cele două cifre. Ai \(2^8=256\) șiruri și, începând de la zero, ultimul număr este \(256-1=255\).

```svg
<svg viewBox="0 0 640 256" role="img" aria-label="Un pixel cu trei fâșii egale și barele puterilor relative comandate">
<rect class="ajutor" x="30" y="40" width="180" height="164"/>
<rect class="plin c-r" x="36" y="46" width="52" height="152"/>
<rect class="plin2 c-g" x="94" y="46" width="52" height="152"/>
<rect class="plin3 c-b" x="152" y="46" width="52" height="152"/>
<text class="centru" x="120" y="25">sub lupă</text>
<text class="centru" x="62" y="229">R</text>
<text class="centru" x="120" y="229">G</text>
<text class="centru" x="178" y="229">B</text>
<text x="273" y="25">fracție din maximul propriu</text>
<path class="ajutor" d="M285 44V204"/>
<path class="linie" d="M285 66H565 M285 124H412.795 M285 182H290.941"/>
<text x="253" y="71">R</text><text x="253" y="129">G</text><text x="253" y="187">B</text>
<text x="578" y="71">1</text><text x="425" y="129">0,4564</text><text x="304" y="187">0,0212</text>
<text class="mic" x="271" y="231">Lungimea barei măsoară lumina.</text>
</svg>
```

Să numim \(c\) numărul întreg și \(u\) poziția lui pe o scară de la zero la unu. Regula de trei simplă dă \(u=c/255\). Pentru discul nostru ai

\[
u_R=1,\qquad u_G=180/255\approx0{,}705882,\qquad
u_B=40/255\approx0{,}156863.
\]

Dacă ai construi singur un ecran ai putea hotărî ca \(u\) să fie fracția de lumină. Ai împărți însă întunericul și zona foarte luminoasă în trepte fizice egale. În umbre ai vrea trepte mai fine, ca să eviți dungile vizibile pe o suprafață care se luminează lent. Poți redistribui treptele fără să adaugi vreun bit.

Ia întâi regula simplă \(l=u^2\), unde \(l\) e lumina relativă. Pasul de la \(u\) la \(u+h\) schimbă lumina cu \((u+h)^2-u^2=2uh+h^2\). Pentru același pas \(h\), schimbarea crește odată cu \(u\). Ai obținut exact felul de scară pe care îl căutai. O regulă de forma \(u^\gamma\) poartă numele de curbă de putere, iar exponentului \(\gamma\) i se spune *gama*.

Convenția **sRGB** fixează culorile surselor ideale, albul de referință și o curbă precisă. Are o porțiune dreaptă lângă zero, pentru o pantă finită și la codificarea în sens invers. Apoi urmează o putere aplicată unui număr puțin deplasat și rescalat. Coeficienții sunt aleși prin convenție. Nu îi poți deduce din anatomia ochiului. [W3C publică ambele transformări și conversia în XYZ](https://www.w3.org/TR/css-color-4/#color-conversion-code).

\[
l(u)=
\begin{cases}
u/12{,}92,&u\leq0{,}04045,\\
((u+0{,}055)/1{,}055)^{2{,}4},&u>0{,}04045.
\end{cases}
\]

De ce apare tocmai \(1{,}055\) la numitor? Odată aleasă deplasarea \(0{,}055\), trebuie să duci capătul \(u=1\) tot în unu. Împarți deci prin \(1+0{,}055\). Puterea fracționară pare mai misterioasă decât este. Cum \(2{,}4=12/5\), poți ridica baza la puterea a douăsprezecea și apoi căuta numărul care, ridicat la puterea a cincea, dă rezultatul.

Toate componentele noastre trec de prag. Păstrăm în calcule cifrele complete și rotunjim numai la afișare.

\[
r=1^{2{,}4}=1,\qquad
g=\left(\frac{180/255+0{,}055}{1{,}055}\right)^{2{,}4}
\approx0{,}721216^{2{,}4}\approx0{,}456411,
\]
\[
b=\left(\frac{40/255+0{,}055}{1{,}055}\right)^{2{,}4}
\approx0{,}200818^{2{,}4}\approx0{,}021219.
\]

Verdele cere mai puțin de jumătate din maximul său. Albastrul cere abia \(2{,}12\%\). Fiecare maxim aparține altei surse. Nu poți afla din aceste fracții câți wați emite ecranul.

```svg
<svg viewBox="0 0 640 316" role="img" aria-label="Lumina sRGB în funcție de cod, comparată cu o scară liniară punctată">
<path class="ajutor" d="M80 40V260H590"/>
<path class="ajutor punctat" d="M80 260L590 40"/>
<path class="linie" d="M80,260.000 90,259.666 100,259.332 110,258.949 120,258.461 130,257.861 140,257.144 150,256.302 160,255.332 170,254.227 180,252.983 190,251.595 200,250.059 210,248.371 220,246.526 230,244.521 240,242.352 250,240.015 260,237.507 270,234.824 280,231.964 290,228.922 300,225.696 310,222.283 320,218.679 330,214.883 340,210.890 350,206.698 360,202.305 370,197.707 380,192.903 390,187.889 400,182.663 410,177.222 420,171.565 430,165.688 440,159.590 450,153.267 460,146.718 470,139.941 480,132.932 490,125.691 500,118.214 510,110.501 520,102.547 530,94.353 540,85.914 550,77.231 560,68.299 570,59.118 580,49.686 590,40.000"/>
<path class="ajutor punctat" d="M80 159.590H440V260"/>
<circle class="plin2" cx="440" cy="159.590" r="5"/>
<text x="80" y="24">lumină relativă</text>
<text x="52" y="46">1</text><text x="8" y="154">0,4564</text>
<text class="centru" x="80" y="285">0</text>
<text class="centru" x="440" y="285">180</text>
<text class="centru" x="590" y="285">255</text>
<text x="306" y="305">cod</text>
<text x="224" y="105">scară liniară</text>
<text x="469" y="186">sRGB</text>
</svg>
```

### 3.2. Cele trei sume pentru discul tău

Pentru a transforma fracțiile în XYZ măsori sau calculezi mai întâi coordonatele fiecărei surse la maxim, cu celelalte stinse. Scrii rezultatele pe coloane. Această așezare dreptunghiulară se numește **matrice**. În tabel ai o aproximare cu patru zecimale a transformării sRGB, cu albul de referință numit D65. Folosim coeficienții rotunjiți din [tabelul de conversie al lui Bruce Lindbloom](http://www.brucelindbloom.com/index.html?Eqn_RGB_XYZ_Matrix.html) la precizia de lucru indicată mai jos, cu ponderile pentru \(Y\) din [definiția W3C](https://www.w3.org/TR/WCAG22/#dfn-relative-luminance).

| Răspuns | R singur | G singur | B singur |
|---|---:|---:|---:|
| \(X\) | 0,4124 | 0,3576 | 0,1805 |
| \(Y\) | 0,2126 | 0,7152 | 0,0722 |
| \(Z\) | 0,0193 | 0,1192 | 0,9505 |

Ia prima coloană întreagă, fiindcă roșul lucrează la maxim. Ia fracția \(g\) din a doua și fracția \(b\) din ultima. Adună pe orizontală. Aceasta este înmulțirea unei matrice cu o coloană de numere, dedusă aici din adunarea luminilor.

\[
X=0{,}4124r+0{,}3576g+0{,}1805b\approx0{,}579443,
\]
\[
Y=0{,}2126r+0{,}7152g+0{,}0722b
\approx0{,}212600+0{,}326425+0{,}001532,
\]
\[
Z=0{,}0193r+0{,}1192g+0{,}9505b\approx0{,}093873.
\]

\[
\boxed{Y\approx0{,}540557}
\]

Presupunem că albul măsurat perpendicular pe ecran are \(200\ \mathrm{cd/m^2}\), negrul ideal are zero și lumina din cameră nu se reflectă în ecran. Înmulțești fracția cu măsura albului și găsești \(200\cdot0{,}540557\approx108{,}11\ \mathrm{cd/m^2}\). Dacă ai folosi direct codurile împărțite la \(255\), ai prezice \(Y\approx0{,}728773\). E o eroare pe care o poți depista cu un instrument de măsură.

Încearcă să stingi pe rând verdele și roșul din portocaliul inițial și urmărește care schimbare coboară mai mult luminanța.

[[DEMO:subpixel]]

Pe ecran vei obține fracțiile calculate chiar dacă ele nu sunt scrise nicăieri ca numere în memoria programului. Ai nevoie ca întregul lanț dintre cod și lumină să respecte curba. Să vedem cine transportă codul și cine îl transformă în comandă electrică.

## 4. Cum găsește placa video locul potrivit

### 4.1. Adresa portocaliului

Întoarce-te în programul robotului. Ai desenat discul deasupra unei hărți. În memorie pot exista încă harta, descrierea cercului și instrucțiunea de desen. Pentru afișare alegem cazul simplu în care programul a calculat deja culoarea finală în fiecare punct. Zona de memorie din care sistemul poate citi imaginea unui cadru se numește *framebuffer*. Un **cadru** este imaginea corespunzătoare unei actualizări complete.

Grila e dreptunghiulară, dar memoria are adrese în șir. Un grup de opt biți se numește octet. Alegem un format cu patru octeți pe loc, în ordinea R, G, B și încă un octet pe care cititorul nostru îl ignoră. Presupunem că liniile sunt lipite una de alta. Acestea sunt alegeri de format. [Documentația Linux despre afișare](https://www.kernel.org/doc/html/next/gpu/drm-kms.html) arată de ce trebuie comunicate explicit formatul, distanța dintre începuturile liniilor și poziția datelor în memorie.

```text
    începutul unei linii
          │
          ▼
          R G B ·   R G B ·   R G B ·   ...
          └──┬──┘   └──┬──┘   └──┬──┘
             0         1         2       coloana
```

Numeri coloanele \(x\) și rândurile \(y\) de la zero, din stânga sus. Alegi \(x=960,\ y=540\), lângă centrul imaginii. Înaintea rândului tău se află exact \(y\) rânduri complete. Înaintea pixelului tău, pe rândul curent, se află exact \(x\) pixeli. Dacă \(S\) este distanța în octeți între începuturile a două rânduri și \(k\) este numărul de octeți pe pixel, distanța față de începutul imaginii este

\[
d=yS+xk,\qquad S=1920\cdot4=7680,
\]
\[
\boxed{d=540\cdot7680+960\cdot4=4\,151\,040\ \text{octeți}}.
\]

La distanța \(d\) găsești \(255\), la \(d+1\) găsești \(180\), la \(d+2\) găsești \(40\). Dacă citești câte trei octeți, după primul pixel vei lua octetul ignorat drept roșul următor. Dacă greșești numai distanța dintre linii, prima linie poate fi impecabilă, iar celelalte alunecă progresiv. E un indiciu bun când depanezi o imagine înclinată de la camera robotului.

### 4.2. Cine citește în timp ce tu desenezi

Placa video are circuite care calculează imagini și circuite care le citesc pentru afișare. Ele pot fi integrate și în procesorul unui dispozitiv. În cazul nostru, controlerul de afișare citește succesiv liniile cadrului. Poate combina mai multe suprafețe, de exemplu imaginea și indicatorul mouse-ului. Presupunem că peste discul tău nu se mai desenează nimic și că transformările de culoare păstrează codurile sRGB.

Dacă modifici discul în chiar memoria citită, controlerul poate prinde partea de sus înaintea schimbării și partea de jos după. Pe o imagine în mișcare apare o ruptură. O soluție este să desenezi următorul cadru într-o altă zonă și să schimbi adresa de citire la granița dintre cadre. Ai schimbat o adresă în loc să muți imaginea întreagă în acel moment.

Cât trebuie citit? Fiecare dintre cele \(1080\) de rânduri conține \(1920\) de locuri. La fiecare actualizare ai

\[
N_p=1920\cdot1080=2\,073\,600,\qquad
4N_p=8\,294\,400\ \text{octeți}.
\]

Alegem o legătură video digitală care transportă cele trei componente cu câte opt biți, fără compresie. Transmițătorul așază datele în ordinea cerută de legătură. Receptorul din monitor recuperează datele și sincronizarea necesară reconstruirii cadrului. Octetul pe care l-am ignorat în memorie poate rămâne acolo. Pentru \(f=60\) cadre pe secundă, debitul util al culorilor este

\[
D=N_p f\cdot3\cdot8
=2\,073\,600\cdot60\cdot24
=\boxed{2\,985\,984\,000\ \text{biți/s}}.
\]

Aceasta e suma biților de culoare activi. La alegerea unui cablu sau a unui transmițător contează și cum sunt reprezentate datele pe fir, ce informație suplimentară se trimite și ce intervale sunt rezervate sincronizării. O legătură poate organiza datele în pachete. Nu pleacă din calculator un fir pentru fiecare fâșie.

## 5. Cum scrii milioane de celule și le lași aprinse

### 5.1. Cât timp are un rând

În monitor, un circuit care coordonează momentele de scriere distribuie datele către circuitele de comandă, numite și *drivere*. Imaginează-ți o coală cu fire orizontale și verticale, izolate la treceri. Pe fiecare orizontală trimiți permisiunea de scriere. Pe verticale pui simultan valorile pe care vrei să le scrii. Pentru cele trei fâșii alăturate ale fiecărui pixel ai \(3\cdot1920=5760\) coloane de date în modelul nostru.

```svg
<svg viewBox="0 0 640 290" role="img" aria-label="Rând selectat, trei coloane de date și o celulă mărită cu întrerupător și condensator">
<text class="centru" x="100" y="24">R</text><text class="centru" x="170" y="24">G</text><text class="centru" x="240" y="24">B</text>
<path class="ajutor" d="M100 36V238 M170 36V238 M240 36V238 M35 70H285 M35 202H285"/>
<path class="linie2" d="M35 136H285"/>
<g class="fond"><circle cx="100" cy="70" r="8"/><circle cx="170" cy="70" r="8"/><circle cx="240" cy="70" r="8"/><circle cx="100" cy="202" r="8"/><circle cx="170" cy="202" r="8"/><circle cx="240" cy="202" r="8"/></g>
<g class="plin2"><circle cx="100" cy="136" r="9"/><circle cx="170" cy="136" r="9"/><circle cx="240" cy="136" r="9"/></g>
<path class="ajutor punctat" d="M181 125L324 46 M181 147L324 239"/>
<rect class="ajutor" x="324" y="46" width="294" height="193"/>
<text x="344" y="76">date</text><text x="463" y="76">contact</text>
<path class="linie" d="M345 106H418L470 90 M476 106H558V156 M530 156H586 M530 166H586 M558 166V207H514"/>
<path class="linie2" d="M345 184H445V124 M426 124H464"/>
<text class="mic" x="345" y="207">selecție</text>
<text class="mic" x="478" y="146">C</text>
<text class="centru" x="160" y="266">rândul activ la mijloc</text>
<text class="centru" x="470" y="266">o celulă mărită</text>
</svg>
```

O repetare pe secundă se măsoară în hertzi, prescurtat Hz. **Rata de reîmprospătare** de \(60\ \mathrm{Hz}\) îți spune cât de des se reia scrierea. Dacă \(f\) cadre ocupă o secundă, durata \(T\) a unuia satisface \(fT=1\ \mathrm{s}\) când folosești valoarea numerică a frecvenței în hertzi. O milisecundă este a mia parte dintr-o secundă, iar o microsecundă este a milioana parte.

\[
T=\frac1f=\frac1{60}\ \mathrm{s}\approx16{,}667\ \mathrm{ms}.
\]

Împarți timpul egal între \(n\) intervale de linie. În cazul ideal fără pauze folosești \(n=1080\). Apoi presupui că ai rezervat încă \(45\) de intervale echivalente pentru revenire și sincronizare. Nu deduci această rezervă din rezoluție.

| Ipoteză | Împărțirea unei secunde în microsecunde | Timp pe linie |
|---|---|---:|
| Numai liniile vizibile | \(10^6/(60\cdot1080)\) | 15,432 µs |
| Cu rezerva aleasă | \(10^6/(60\cdot1125)\) | 14,815 µs |

Ai găsit un buget de timp, din care o parte se consumă pentru stabilizarea semnalelor. Dacă ai dubla frecvența, ai înjumătăți bugetul. Iar dacă ai stinge fiecare rând imediat ce treci la următorul, el ar lumina doar o mică parte din cadru. Îți trebuie o memorie electrică chiar la intersecție.

### 5.2. Întrerupătorul și rezerva de sarcină

Un tranzistor este un dispozitiv în care un semnal electric controlează trecerea curentului. Aici folosești unul fabricat în pelicule subțiri pe suportul ecranului, de unde numele englezesc *thin-film transistor*, TFT. Electrodul de comandă, numit poartă, e separat printr-un izolator de calea pe care circulă sarcinile. Câmpul creat de poartă schimbă numărul de purtători mobili din acea cale. Găsești explicația materialului în [De la nisip la procesor](semiconductori.html).

Legi poarta la firul rândului. Când rândul e selectat, calea conduce și coloana poate încărca o mică pereche de plăci conductoare separate de izolator. Perechea este un **condensator**. Când rândul se închide, plăcile rămân încărcate, deși pe coloană apare deja valoarea destinată vecinului. Tocmai aceste dispozitive active la intersecții dau numele de **matrice activă**. [Capitolul despre afișaje cu cristale lichide](https://eprints.whiterose.ac.uk/120360/7/LCD%20Handbook%20Optoelectronics%20Accepted%20JCJ%20copy.pdf) descrie scrierea, păstrarea și inversarea polarității.

Cât păstrezi? Tensiunea \(V\) măsoară energia pe unitatea de sarcină între două puncte. La un condensator ideal, dublarea sarcinii \(Q\) dublează câmpul și deci tensiunea. Raportul constant \(Q/V\) se numește capacitate \(C\). De aici \(Q=CV\). Măsori sarcina în coulombi, tensiunea în volți și capacitatea în farazi. Prefixul pico înseamnă \(10^{-12}\).

Pentru a putea urmări o tensiune concretă presupunem că, după calibrare, driverul alege pentru verde o diferență de \(3\ \mathrm V\) și celula prezintă \(0{,}5\ \mathrm{pF}\). Sunt date ale unui circuit imaginar. Din codul \(180\) singur nu rezultă nicio tensiune universală.

\[
Q=0{,}5\cdot10^{-12}\cdot3
=1{,}5\cdot10^{-12}\ \mathrm C=1{,}5\ \mathrm{pC}.
\]

Dacă într-un cadru pierzi \(0{,}05\ \mathrm{pC}\), tensiunea scade cu \(\Delta V=\Delta Q/C=0{,}05/0{,}5=0{,}1\ \mathrm V\). O capacitate mai mare micșorează variația pentru aceeași pierdere. Dar trebuie să o și încarci la timp.

### 5.3. De ce tensiunea se apropie încet de țintă

Închipuie-ți că pornești de la zero. Calea deschisă opune o rezistență \(R\) curentului. În modelul nostru curentul este diferența de tensiune rămasă, \(V_s-V\), împărțită la rezistență. Aici \(V_s\) este ținta coloanei. Cum un curent \(I\) înseamnă sarcină transportată pe secundă, într-un timp foarte scurt \(\Delta t\) sosește aproximativ \(I\Delta t\). Împărțind la capacitate găsești

\[
\Delta V\approx\frac{V_s-V}{RC}\Delta t.
\]

Observă factorul \(V_s-V\). Pe măsură ce te apropii, primești tot mai puțină sarcină în același timp. Notează eroarea cu \(E=V_s-V\). După un pas îți rămâne \(E(1-\Delta t/(RC))\). Dacă tai timpul total \(t\) în \(m\) pași, înmulțești de \(m\) ori cu același factor. Când faci pașii oricât de mici, obții funcția exponențială.

\[
E(t)=E(0)\lim_{m\to\infty}\left(1-\frac{t}{mRC}\right)^m
=E(0)e^{-t/(RC)}.
\]

Semnul de limită spune că urmărești valoarea spre care se îndreaptă rezultatele. Ultima egalitate folosește chiar definiția exponențialei prin această limită. Las deoparte demonstrația convergenței, pe care o poți pregăti cu [Derivate, integrale și ecuații diferențiale](calcul.html).

Alegem o rezistență efectivă de \(2\) milioane de ohmi. Produsul \(RC=2\cdot10^6\cdot0{,}5\cdot10^{-12}\ \mathrm{s}=1\ \mathrm{µs}\) este timpul caracteristic. Dacă aloci \(5\ \mathrm{µs}\) din buget, eroarea rămasă e \(3e^{-5}\approx0{,}0202\ \mathrm V\). După numai \(1\ \mathrm{µs}\) ar fi \(3e^{-1}\approx1{,}104\ \mathrm V\). Într-un panou real și firele lungi au capacitate și rezistență, iar tranzistorul conduce diferit în funcție de tensiune. Calculul îți arată motivul pentru care prima întrebare la un panou mai rapid este cât timp rămâne efectiv pentru scriere.

## 6. Cum dozezi lumina într-un LCD

### 6.1. Lumina are și o direcție de oscilație

Celula pe care tocmai ai încărcat-o poate comanda un strat de cristale lichide. De aici vine prescurtarea LCD, de la *liquid crystal display*. O sursă din spate luminează panoul. Foi optice distribuie lumina, iar în dreptul fiecărei fâșii un filtru colorat lasă să treacă preferențial o parte din spectru. Ca să schimbi intensitatea verdelui trebuie să mai ai și un robinet reglabil pentru lumină.

Privește o undă care vine direct spre tine. Câmpul ei electric poate oscila în sus și în jos sau oblic în planul din fața ta. Când oscilația se păstrează pe o direcție fixă spui că lumina este polarizată liniar. O foaie numită **polarizor** transmite, în modelul ideal, numai componenta câmpului paralelă cu o direcție a foii, axa de transmisie.

```svg
<svg viewBox="0 0 640 256" role="img" aria-label="Proiecția câmpului electric la 45 de grade și traseul luminii printr-un LCD">
<path class="ajutor" d="M34 198H286 M62 221V22"/>
<path class="linie" d="M62 198L202 58 M184 62L202 58L198 76"/>
<path class="ajutor punctat" d="M202 58V198"/>
<path class="linie2" d="M62 198H202"/>
<text x="103" y="91">E</text><text x="146" y="177">45°</text>
<text class="centru" x="132" y="239">E cos θ</text>
<text class="mic" x="224" y="186">axă</text>
<rect class="plin3" x="336" y="24" width="275" height="26"/>
<rect class="plin2" x="336" y="67" width="275" height="26"/>
<rect class="fond" x="336" y="110" width="275" height="36"/>
<rect class="plin2" x="336" y="163" width="275" height="26"/>
<rect class="plin" x="336" y="206" width="275" height="26"/>
<g class="centru"><text x="473" y="43">spre ochi · filtru verde</text><text x="473" y="86">al doilea polarizor</text><text x="473" y="134">cristale lichide</text><text x="473" y="182">primul polarizor</text><text x="473" y="225">sursă de lumină</text></g>
</svg>
```

Ia două foi. Prima produce lumină polarizată liniar. Rotește-o pe a doua cu un unghi \(\theta\) față de prima. Desenează săgeata câmpului de lungime \(E\) și coboară perpendiculara din vârf pe axa celei de-a doua foi. În triunghiul dreptunghic, cosinusul unghiului este raportul dintre cateta alăturată și ipotenuză. De aceea lungimea cu semn a proiecției este \(E\cos\theta\).

Tentația este să spui că la ieșire lumina se înmulțește cu acest cosinus. Ai calculat însă amplitudinea câmpului. Un detector măsoară energie. De unde mai apare un cosinus?

Ca să construiești un câmp într-un condensator, muți sarcini de pe o placă pe alta. La început tensiunea e zero, la sfârșit e \(V\), iar creșterea e liniară în sarcina mutată. Energia cheltuită este sarcina totală înmulțită cu tensiunea medie, deci \(QV/2=CV^2/2\). La distanță fixă între plăci, tensiunea e proporțională cu intensitatea câmpului. Ai întâlnit astfel pătratul câmpului în energia electrică.

În unda luminoasă există și un câmp magnetic. Ecuațiile electromagnetismului arată că pentru o undă plană în același mediu puterea pe unitatea de suprafață, numită aici intensitate \(I\), este proporțională cu media pătratului câmpului electric. Am motivat pătratul și am omis deducerea transportului energiei din ecuațiile de câmp. [OpenStax explică proiecția și legea lui Malus](https://openstax.org/books/university-physics-volume-3/pages/1-7-polarization).

### 6.2. Legea lui Malus și unghiul verdelui

Fie \(I_0\) intensitatea după prima foaie. Același factor de proporționalitate se simplifică atunci când împarți intensitățile. Factorul \(\cos\theta\) apare la fiecare moment al oscilației și iese la pătrat din medie. Ai dedus **legea lui Malus**.

\[
\frac I{I_0}=\frac{(E\cos\theta)^2}{E^2}
\quad\Longrightarrow\quad
\boxed{I=I_0\cos^2\theta}.
\]

La \(45^\circ\) triunghiul are catete egale. Dacă ipotenuza are lungimea unu, teorema lui Pitagora dă \(a^2+a^2=1\), deci \(a=1/\sqrt2\). La ieșire rămâne \(a^2=1/2\) din intensitatea de după prima foaie. Pentru axe paralele trece tot, pentru axe perpendiculare nu trece nimic în modelul ideal.

Începe la 45°, apoi rotește a doua foaie până când lumina transmisă se apropie de fracția calculată pentru verde.

[[DEMO:malus]]

Dacă intrarea în prima foaie e nepolarizată, toate orientările echivalente sunt la fel de probabile. Grupează fiecare orientare cu cea perpendiculară pe ea. Pătratele proiecțiilor pe aceeași axă sunt \(\cos^2\theta\) și \(\sin^2\theta\), unde sinusul este raportul celeilalte catete la ipotenuză. Suma este unu prin Pitagora. Media perechii este deci \(1/2\). Prima foaie ideală transmite jumătate, iar a doua, la \(45^\circ\), transmite jumătate din ce rămâne. Față de sursă primești \(1/4\).

Pentru verde vrem \(I/I_0=g\). Pe intervalul dintre axe paralele și perpendiculare iei rădăcina pozitivă. Operația care găsește unghiul din cosinusul lui se numește arccosinus.

\[
\cos\theta_G=\sqrt{0{,}456411}\approx0{,}675582,
\qquad \theta_G=\arccos\sqrt g\approx47{,}50^\circ.
\]

### 6.3. Ce se mișcă de fapt în panou

Nimeni nu învârte o foiță în fiecare celulă. Moleculele alungite din cristalul lichid se pot reorienta împreună. Suprafețele care mărginesc stratul le dau orientări preferate. Câmpul electric dintre electrozi le poate schimba orientarea în interior. Pentru două direcții de oscilație, unda poate parcurge materialul cu viteze diferite. La ieșire, oscilațiile au avansat diferit în ciclul lor, iar combinarea lor schimbă polarizarea.

Într-o celulă cu orientare răsucită treptat, în condiții potrivite, direcția polarizării poate urmări răsucirea. Dacă așezi la ieșire o foaie cu axa perpendiculară pe prima, o rotație de un unghi drept lasă lumina să treacă. Un câmp suficient poate reduce răsucirea utilă și întuneca celula. Alte geometrii de electrozi dau alte relații între tensiune și transmisie. [Descrierea optică și electrică a celulelor LCD](https://eprints.whiterose.ac.uk/120360/7/LCD%20Handbook%20Optoelectronics%20Accepted%20JCJ%20copy.pdf) explică diferențele.

Unghiul de \(47{,}50^\circ\) este echivalentul într-un experiment cu foi ideale. Nu reprezintă unghiul fiecărei molecule la \(3\ \mathrm V\). În fabricație poți măsura lumina pentru o serie de tensiuni și construi un tabel care o ia în sens invers. Cauți transmisia dorită și citești tensiunea necesară. Așa legi curba sRGB de driver. La LCD se poate alterna și semnul tensiunii față de electrodul comun, pentru a evita aplicarea îndelungată a unei componente continue.

În sfârșit, ia în calcul timpul de reorientare. Dacă la începutul unui cadru ai scris corect sarcina, moleculele pot încă să se îndrepte spre noua stare. La o margine care se deplasează vezi o urmă. Iar cu discul nemișcat, lumina care scapă prin straturi chiar în comanda de întuneric ridică negrul. Merită să vezi ce se schimbă atunci când poți opri chiar sursa.

## 7. Ce se schimbă atunci când fâșia își produce lumina

### 7.1. Din sarcină electrică în lumină

La un ecran OLED, litera O vine de la materialele organice, bazate pe compuși ai carbonului. Restul literelor desemnează o diodă care emite lumină. O diodă este un dispozitiv electric cu două terminale care conduce mult mai ușor într-un sens decât în celălalt. În cazul nostru, trecerea curentului poate lăsa materialul într-o stare cu energie mai mare.

Ca să urmărești procesul, gândește-te la locurile pe care le pot ocupa electronii în material. Dacă dintr-un șir de locuri ocupate lipsește un electron, vecinul poate sări în acel loc. Acum locul liber e la vecin. Repetă mișcarea și vei vedea lipsa deplasându-se în sens opus electronilor. O descrii ca pe un purtător de sarcină pozitivă, numit **gol**. În [Atomul și legăturile chimice](atomi.html) poți vedea de ce electronii au doar anumite energii permise.

```text
    contact care introduce electroni
                  │
                  ▼
    strat care transportă electronii
                  │
                  ▼
    strat de emisie ───────────────► lumină
                  ▲
                  │
    strat care transportă golurile
                  ▲
                  │
    contact care introduce goluri
```

Un electron și un gol se pot întâlni în stratul de emisie și forma o pereche legată, numită *exciton*. La revenirea la o stare de energie mai mică, perechea dispare. Aceasta e recombinarea. Energia poate pleca sub forma unei porții de lumină, un **foton**, sau se poate pierde în alte procese, inclusiv în agitația materialului. Compoziția stratului schimbă energiile disponibile și astfel spectrul emis. [Departamentul Energiei din SUA descrie structura OLED](https://www.energy.gov/cmei/ssl/oled-basics).

Aici condensatorul de la intersecție capătă alt rol. Dacă ai încerca să alimentezi dioda numai din sarcina scrisă, ai descărca rezerva și lumina ar descrește. Într-o schemă simplă, un tranzistor scrie tensiunea pe condensator, iar tensiunea păstrată comandă un alt tranzistor care dozează curentul prin diodă. Energia vine continuu de pe liniile de alimentare. Circuitele mai elaborate compensează diferențe între tranzistoare și schimbări în timp. Vezi [comparația schemelor de comandă pentru ecrane emisive](https://pmc.ncbi.nlm.nih.gov/articles/PMC7303200/).

Când întrerupi curentul prin emițător, în regim stabil el nu mai produce lumină. Așa obții negru într-o cameră întunecată. Dacă vezi în zona neagră reflexia ferestrei, ai găsit o sursă de lumină care ocolește complet comanda electrică. Și dacă lași ani la rând aceeași formă luminoasă într-un loc, elementele solicitate diferit își pot pierde inegal eficiența. O urmă persistentă cauzată de această uzură diferențială se numește *burn-in*. [Apple explică diferența dintre persistența temporară și uzura de durată](https://support.apple.com/en-nz/109039).

### 7.2. Poți obține verdele și cu un întrerupător

Ai nevoie de \(g\approx0{,}456411\) din lumină. Poți regla curentul continuu sau poți aprinde sursa la o putere fixă și alege cât timp rămâne aprinsă. A doua metodă se numește modulația lățimii impulsurilor, prescurtat PWM. Desenează puterea în funcție de timp. Energia livrată într-o perioadă este aria dreptunghiului luminos, cu înălțimea \(P_{\rm pornit}\) și lățimea \(t_{\rm pornit}\).

Dacă perioada completă este \(T_p\), o sursă constantă cu aceeași energie ar trebui să respecte \(P_{\rm med}T_p=P_{\rm pornit}t_{\rm pornit}\). Prin împărțire obții fracția de timp activă, numită factor de umplere.

\[
\frac{P_{\rm med}}{P_{\rm pornit}}=\frac{t_{\rm pornit}}{T_p}=g.
\]

Alegem pentru experiment \(600\) de impulsuri pe secundă, deci \(600/60=10\) perioade într-un cadru. Presupunem că putem comanda separat fiecare subpixel astfel. Durata verde rezultă direct din arie.

\[
T_p=\frac{10^6}{600}\ \mathrm{µs}\approx1666{,}67\ \mathrm{µs},
\qquad t_{\rm pornit}=gT_p\approx760{,}69\ \mathrm{µs}.
\]

Roșul rămâne aprins toată perioada. Albastrul primește o fracție scurtă, \(bT_p\approx35{,}37\ \mathrm{µs}\). Frecvența acestor impulsuri și frecvența la care primești o imagine nouă sunt două reglaje independente. Unele dispozitive combină reglarea curentului cu impulsuri sau aplică impulsurile global. Am ales o comandă pe canal ca să poți calcula efectul timpului de fotografiere.

Dacă deschizi camera numai în pauza verdelui, poți fotografia un roșu intens. Dacă aduni exact un număr întreg de perioade identice pentru fiecare rând, prinzi aceeași arie indiferent de momentul de pornire. Ține minte observația când alegem expunerea.

### 7.3. Ce fac un microLED și un punct cuantic

Înlocuiește emițătorul organic cu o diodă microscopică din material semiconductor anorganic. Ai ajuns la un **microLED**. Poți forma grupul de surse din diode de culori diferite. O altă cale este să pornești cu diode albastre și să transformi o parte din lumină chiar deasupra lor. [Studiul despre realizarea ecranelor microLED color](https://pmc.ncbi.nlm.nih.gov/articles/PMC7764662/) compară aceste variante.

Un **punct cuantic** este un cristal atât de mic încât dimensiunile sale limitează stările electronice accesibile. Imaginează-ți o coardă prinsă la capete. Ca să încapă între prinderi, o undă staționară trebuie să aibă noduri la ambele capete. Scurtezi coarda și schimbi undele permise. În cristal, unda care descrie electronul e limitată în mai multe direcții. Pentru același material, dimensiunea poate regla energia luminii emise. Analogia explică restricția geometrică, iar calculul energiilor cere mecanica din [Fizica cuantică](cuantica.html).

O particulă poate absorbi un foton albastru și emite unul verde sau roșu, cu energie mai mică. Diferența se poate transforma în căldură. Un filtru verde simplu ar elimina mare parte dintr-o intrare numai albastră. Un strat de conversie poate crea efectiv lumină verde din ea. De aceea, când desfaci un ecran, întrebările despre sursa de energie, conversia culorii și dispozitivul care dozează lumina trebuie puse separat.

## 8. Cum construiești toate intersecțiile pe sticlă

### 8.1. Cum desenezi un întrerupător fără să-l montezi cu penseta

Pentru grila noastră ai \(2\,073\,600\cdot3=6\,220\,800\) poziții de subpixel. Dacă ai de făcut aceeași operație la fiecare poziție, merită să cauți o operație care acoperă întreaga suprafață. Tocmai asta face fabrica atunci când depune o peliculă și îi dă formă cu ajutorul luminii.

Urmărim o rețetă didactică pentru un tranzistor cu poarta dedesubt. Se poate schimba ordinea straturilor și se pot folosi alte materiale. [Samsung Display explică expunerea la fabricarea TFT](https://global.samsungdisplay.com/29457/). Privește desenul ca și cum ai tăiat panoul prin mijlocul unui singur întrerupător și te-ai uita din lateral.

```svg
<svg viewBox="0 0 640 276" role="img" aria-label="Secțiune schematică printr-un tranzistor cu poarta sub canal, pe sticlă">
<rect class="fond" x="30" y="215" width="345" height="42"/>
<rect class="plin2" x="130" y="187" width="145" height="28"/>
<path class="plin3" d="M30 215V152H375V215H275V187H130V215Z"/>
<rect class="plin" x="80" y="119" width="245" height="33"/>
<rect class="plin2" x="46" y="82" width="103" height="37"/>
<rect class="plin2" x="256" y="82" width="103" height="37"/>
<path class="ajutor" d="M360 100H407 M326 135H407 M376 169H407 M276 201H407 M376 237H407"/>
<text x="419" y="105">contact metalic</text><text x="419" y="140">semiconductor</text>
<text x="419" y="174">izolator</text><text x="419" y="206">poartă</text><text x="419" y="242">sticlă</text>
<path class="linie" d="M150 74V63H255V74"/>
<text class="centru" x="202" y="44">zona canalului</text>
</svg>
```

**Pregătești suportul.** Cureți sticla și fixezi repere pentru aliniere. O particulă rămasă sub un strat subțire poate ridica materialul sau poate întrerupe o legătură. Reperele îți vor spune unde să așezi următorul desen, chiar după ce ai acoperit o parte din sticlă.

**Depui materialul.** Acoperi suportul cu o peliculă conductoare pentru porți și liniile care le unesc. Prin depunere înțelegi aducerea materialului pe suprafață, de exemplu din vapori. În acest moment ai acoperit și locurile unde vei dori să fie izolator. Dacă ai lega tensiunea acum, toate porțile s-ar afla pe aceeași foaie conductoare.

**Copiezi desenul cu lumină.** Întinzi o peliculă sensibilă la lumină, numită fotorezist. Proiectezi pe ea imaginea unei măști, o placă având zone transparente și zone opace. Alegi un rezist pozitiv, la care zonele expuse devin mai ușor de îndepărtat în lichidul de developare. După developare rămân porțiuni protejate și ferestre deschise până la metal. Transferul desenului cu ajutorul luminii se numește fotolitografie.

**Îndepărtezi și repeți.** Prin ferestre îndepărtezi selectiv materialul de dedesubt, operație numită gravare. Cureți rezistul rămas. Acum metalul însuși are forma liniilor și porților. Depui izolatorul de poartă, apoi materialul semiconductor în care se va forma canalul. Definești insulele de semiconductor și contactele de la capete, numite sursă și drenă. Folosești alte desene pentru conexiuni, deschideri prin straturi izolatoare și electrozii celulelor.

Întreabă-te de ce cele două contacte din desen nu se ating. Dacă s-ar uni prin metal, comanda porții ar deveni inutilă. Dacă poarta ar fi mutată prea mult lateral, câmpul ei nu ar mai controla bine drumul dintre contacte. O eroare de aliniere poate afecta multe locuri simultan. Prin suprapunerea intenționată a două suprafețe conductoare separate de izolator poți realiza și condensatorul calculat mai devreme.

### 8.2. Unde se despart rețetele

Până aici ai construit partea de adresare. O poți verifica electric înainte de a investi în straturile care produc sau modifică lumina. Pentru LCD pregătești și suprafața cu filtrele colorate. Adaugi straturi care orientează moleculele, păstrezi distanța dintre plăci cu distanțiere, introduci cristalul lichid și etanșezi celula. Montezi polarizoarele și sistemul de iluminare. Poziția fiecărui filtru trebuie să corespundă deschiderii comandate de tranzistorul lui.

Pentru o variantă OLED cu emițători colorați separat, pregătești electrozii și deschiderile care delimitează zonele luminoase. Într-o cameră cu presiune redusă, materialul organic încălzit se evaporă și se depune pe suport prin orificiile unei **măști metalice fine**. O aliniezi astfel încât materialul destinat unei culori să ajungă în locurile potrivite. Repeți pentru celelalte culori și completezi straturile de transport și contactele în ordinea cerută de structură. [Procesul de evaporare prin mască fină](https://global.samsungdisplay.com/30929/) descrie această variantă.

Compară cele două măști din fabrică. Prima a desenat cu lumină într-un material fotosensibil. A doua oprește chiar moleculele care călătoresc spre suport. Dacă a doua mască se depărtează de suport, o particulă care vine oblic poate trece pe sub margine. Desenează un triunghi cu distanța \(h\) dintre mască și suport și deplasarea laterală \(s\). Pentru un unghi \(\alpha\) față de perpendiculară, raportul catetei opuse la cea alăturată se numește tangenta unghiului. Obții \(s=h\tan\alpha\). La unghi fix, dublarea distanței dublează abaterea. Acesta e un motiv geometric pentru care planeitatea contează.

La sfârșit protejezi straturile sensibile de oxigen și vapori de apă. Închiderea lor în spatele unei bariere se numește [încapsulare](https://global.samsungdisplay.com/29678/). Conectezi circuitele de comandă și afișezi pe rând câmpuri uniforme. O linie întreagă care rămâne stinsă te face să verifici conexiunile comune. Un singur punct blocat îți sugerează să cauți local. Testul îți restrânge căutarea, fără să identifice singur defectul.

## 9. La ce distanță se amestecă fâșiile?

### 9.1. De la diagonală la unghi

Cunoști rezoluția, dar încă nu știi cât de mare e pixelul. Imaginează-ți aceeași grilă tipărită pe un afiș și pe o carte de vizită. Ca să alegem o mărime concretă, presupunem o diagonală activă de \(24\) de inci, pixeli pătrați și o distanță de privire de \(600\ \mathrm{mm}\). Un inch are exact \(25{,}4\ \mathrm{mm}\), conform [tabelului de lungimi NIST](https://www.nist.gov/pml/owm/si-units-length).

Imaginează-ți un triunghi dreptunghic cu laturile egale cu lățimea și înălțimea ecranului. Măsoară-le întâi în pași de pixel. Prin Pitagora, diagonala are \(\sqrt{1920^2+1080^2}\) pași. Împarți la lungimea diagonală în inci și obții câți pași încap într-un inch, densitatea numită *pixels per inch*, ppi.

\[
\rho=\frac{\sqrt{1920^2+1080^2}}{24}\approx91{,}79\ \mathrm{ppi},
\qquad p=\frac{25{,}4}{\rho}\approx0{,}27673\ \mathrm{mm}.
\]

Pasul \(p\) măsoară distanța dintre centrele a două celule vecine. Deschiderea efectiv luminoasă poate fi mai mică. Dacă împarți pasul în trei fâșii de lățime egală, fiecăreia îi revine \(p/3\approx0{,}09224\ \mathrm{mm}\), cu tot cu partea sa de spațiu neluminos.

```svg
<svg viewBox="0 0 640 232" role="img" aria-label="Două raze de la ochi la marginile pixelului formează două triunghiuri dreptunghice">
<path class="linie" d="M70 116L514 36V196Z"/>
<path class="ajutor punctat" d="M70 116H514"/>
<path class="ajutor" d="M498 116V100H514 M538 36H555V196H538"/>
<circle class="plin" cx="70" cy="116" r="6"/>
<text x="43" y="148">ochi</text><text x="564" y="122">p</text>
<text x="275" y="106">α / 2</text><text x="373" y="139">d</text>
<text class="centru mic" x="320" y="221">Pasul a fost mult mărit față de distanță.</text>
</svg>
```

Din ochi duci câte o rază la cele două margini. Perpendiculara pe ecran taie unghiul total \(\alpha\) în jumătate dacă privești drept spre centrul celulei. Acum ai catetele \(p/2\) și \(d\), unde \(d\) este aici distanța de privire. Inversa tangentei, arctangenta, îți dă jumătatea de unghi.

\[
\tan(\alpha/2)=\frac{p}{2d},\qquad
\alpha=2\arctan\frac{p}{2d}.
\]

Cere calculatorului rezultatul în grade. Un grad se împarte în \(60\) de minute de arc. Pentru ecranul nostru rezultă \(2\arctan(0{,}27673/1200)\approx0{,}02643^\circ\), adică \(1{,}586\) minute de arc. O fâșie ocupă aproximativ \(0{,}529\) minute. La unghiuri atât de mici poți împărți unghiul aproape proporțional cu lățimea, iar scriptul recalculează separat cele două unghiuri.

Ca reper, la o [probă de acuitate vizuală standard](https://www.ncbi.nlm.nih.gov/books/NBK11509/figure/ch25kallspatial.F5/), detaliul critic al unei litere pentru vederea numită \(20/20\) ocupă un minut de arc. Compară cu cele două valori. Poți avea indicii despre grila pixelilor când încă îți este greu să separi fâșiile. Contrastul, direcția liniilor, focalizarea și tipul de detaliu contează. Reperul nu este un prag universal la care toate grilele dispar. Lupa mărește unghiurile și schimbă imediat experimentul.

### 9.2. Cât de departe sare marginea între două cadre?

Pune discul în mișcare pentru o clipă. Alege o viteză de \(600\) de pixeli pe secundă spre dreapta. Într-un cadru de durată \(T\), centrul înaintează cu viteza \(v\) înmulțită cu timpul. La \(60\ \mathrm{Hz}\) ai \(vT=v/f=600/60=10\) pixeli. Pe ecranul nostru asta înseamnă \(10p\approx2{,}77\ \mathrm{mm}\). Dacă ochiul urmărește lin mișcarea în timp ce discul rămâne aprins în același loc un cadru întreg, imaginea marginii alunecă pe retină chiar și cu un emițător care se aprinde instantaneu.

La \(120\ \mathrm{Hz}\) ai putea reduce saltul la \(600/120=5\) pixeli. Ce se întâmplă dacă programul calculează în continuare doar \(60\) de poziții pe secundă și trimiți fiecare poziție de două ori? Vei vedea tot salturi de zece pixeli. Ai nevoie să cunoști și ritmul în care programul produce poziții noi, și durata cât luminează celula, și timpul în care își schimbă starea. Oprește acum discul la locul lui.

### 9.3. Ce mai lipsește unei imagini cu multe puncte

Poți micșora pasul cât vrei fără să faci o reflexie de soare mai intensă. Mai ai o dimensiune a problemei, intervalul dintre zonele întunecate și cele luminoase. Să înlocuim pentru o clipă negrul ideal cu un negru măsurat de \(0{,}2\ \mathrm{cd/m^2}\). La albul nostru de \(200\ \mathrm{cd/m^2}\), raportul este \(200/0{,}2=1000\). Dacă o reflexie uniformă adaugă \(2\ \mathrm{cd/m^2}\) peste tot, raportul devine \(202/2{,}2\approx91{,}82\). Acum înțelegi de ce merită să umbrești ecranul robotului.

Imaginile cu interval dinamic extins, prescurtat HDR, folosesc convenții care permit reprezentarea unor diferențe mari de luminanță. [Recomandarea ITU-R BT.2100](https://www.itu.int/dms_pubrec/itu-r/rec/bt/R-REC-BT.2100-2-201807-S%21%21PDF-E.pdf) descrie două sisteme. În PQ codul este legat de o luminanță absolută de referință. În HLG semnalul se construiește pornind de la lumina relativă a scenei, iar afișarea ține seama de caracteristicile ecranului și ale mediului.

Când un panou nu poate produce toate luminanțele cerute, trebuie să alegi cum comprimi intervalul. Dacă tai totul la maxim, norii foarte luminoși devin o pată uniformă. Dacă reduci progresiv diferențele din acea zonă, păstrezi o parte din desenul lor. Această prelucrare se numește mapare tonală. În experimentul următor revenim la ecranul sRGB fără reflexii, cu luminanța portocaliului de \(108{,}11\ \mathrm{cd/m^2}\).

## 10. Cum prinzi portocaliul într-un puț de electroni

### 10.1. Ce intră prin obiectiv

Ia camera robotului și apropie-o până când pe fotografie apar dungi colorate. Depărteaz-o puțin sau schimbă focalizarea. Dungile se mută, deși discul stă pe loc. Obiectivul formează pe senzor o imagine a fâșiilor. Dacă distanța dintre ele în acea imagine e apropiată de pasul grilei care le citește, unele șiruri de colectoare pot nimeri mereu peste verde, apoi, după multe șiruri, mereu peste roșu. Ai făcut dintr-o diferență mică de pas o dungă lată. Fenomenul poartă numele de *moar*.

Revino la distanța la care fiecare colector primește un amestec de la multe fâșii din interiorul discului. Ai putea împărți acum \(108{,}11\) la energia unui foton ca să afli câți fotoni intră în cameră? Uită-te la unități. Ai candele pe metru pătrat. Îți lipsește energia adunată de colector. Chiar și două obiective îndreptate spre același ecran pot aduna cantități diferite de lumină dacă au deschideri diferite. Iar ponderile ochiului din \(Y\) nu descriu sensibilitatea camerei.

Facem deci o măsurătoare de calibrare imaginară. Afișezi alb, fixezi deschiderea obiectivului și lași senzorul să adune lumină timp de \(10\ \mathrm{ms}\). Acest interval se numește **timp de expunere**. Ai prins \(600\cdot0{,}010=6\) perioade complete ale impulsurilor noastre. Presupunem că prin fiecare tip de filtru ajung în medie \(16\,000\) de fotoni la locul sensibil corespunzător. Presupunem și că fiecare filtru izolează perfect sursa lui. Vom putea folosi direct fracțiile \(r,g,b\).

### 10.2. Unde se strâng sarcinile

Sub filtru ai o [fotodiodă de siliciu](https://www.hamamatsu.com/content/dam/hamamatsu-photonics/sites/documents/99_SALES_LIBRARY/ssd/si_pd_kspd9001e.pdf). În semiconductor, un foton absorbit cu suficientă energie poate ridica un electron într-o stare în care se poate deplasa prin cristal. Rămâne un gol. Acesta e efectul fotoelectric intern. Electronul a devenit mobil în material. Câmpul electric din fotodiodă desparte purtătorii, reducând șansa ca ei să se recombine imediat.

Imaginează-ți că desenezi pe verticală energia pe care ar avea-o un electron în fiecare loc. O regiune cu energie joasă înconjurată de margini mai înalte îi poate ține pe electroni laolaltă. De aici numele de **puț**. Pe măsură ce se adună, sarcinile schimbă chiar ele câmpul. Puțul are o capacitate finită. Presupunem că încape în el echivalentul a \(10\,000\) de electroni. Dincolo de acest prag pierzi informația despre cât de mult ai depășit limita. Spui că locul s-a saturat.

Câți electroni ajung să fie păstrați? Numești eficiență cuantică raportul \(\eta\) dintre numărul mediu colectat și numărul mediu de fotoni incidenți la intrarea aleasă. Dacă sosesc în medie \(\Phi\) fotoni pe secundă, în timpul \(t\) ai \(\Phi t\) fotoni. Înmulțești cu fracția colectată. Acesta este începutul [modelului de măsurare EMVA pentru camere](https://www.emva.org/wp-content/uploads/emva_1288_rela2.01_official.pdf).

\[
N=\eta\Phi t,\qquad
N_{\rm alb}=0{,}5\cdot16\,000=8000.
\]

Am ales \(\eta=0{,}5\) pentru toate cele trei benzi. Când înlocuiești albul cu portocaliu păstrezi timpul, optica și eficiența. Se modifică numai fluxul de fotoni din fiecare bandă.

| Filtru | Calculul mediei | Electroni în medie | O citire posibilă |
|---|---:|---:|---:|
| R | \(8000r\) | 8000 | 8000 |
| G | \(8000g\) | 3651,29 | 3652 |
| B | \(8000b\) | 169,75 | 170 |

N-ai prins o fracțiune de electron. Dacă repeți fotografia de multe ori, media unor numere întregi poate avea zecimale. Am ales intenționat o citire foarte apropiată de medie. Vom calcula cât de mult au voie să se împrăștie citirile chiar dacă toate piesele sunt perfecte.

### 10.3. Cum măsori fără să pierzi sarcina pe fir

Ai putea conecta fiecare puț direct la o coloană lungă. Dar firul adaugă capacitate. Pentru aceeași sarcină, \(V=Q/C\) îți dă atunci o schimbare mică de tensiune. Ai prefera să muți electronii pe o capacitate mică lângă puț și să trimiți mai departe o copie a tensiunii.

Iată cum lucrează o celulă **4T**, adică una cu patru tranzistoare, într-un senzor CMOS. CMOS este numele tehnologiei de fabricație care permite să construiești pe același cip circuite cu tranzistoare comandate prin câmp electric de tipuri complementare. Desenul urmărește [schema de citire cu fotodiodă și patru tranzistoare](https://pmc.ncbi.nlm.nih.gov/articles/PMC9570612/).

```text
                      tensiune de referință
                                │
                          [1. resetare]
                                │
    fotodiodă ──[2. transfer]───●──► [3. urmăritor]
                       loc de citire         │
                                       [4. selecție]
                                             │
                                             ▼
                                          coloană
```

Ții închisă trecerea dinspre fotodiodă cât timp aduni electroni. Spre sfârșitul expunerii, tranzistorul de resetare aduce locul de citire la o tensiune cunoscută aproximativ. Îl deconectezi. Prin tranzistorul de selecție legi la coloană ieșirea urmăritorului, un circuit a cărui tensiune de ieșire urmărește schimbările tensiunii de la intrare. Curentul necesar firului lung vine din alimentarea lui. Măsori nivelul de pornire.

Acum deschizi pentru scurt timp poarta de transfer. Electronii trec din fotodiodă în locul de citire. Au sarcină negativă, deci tensiunea scade. Măsori din nou prin același circuit. Scazi a doua citire din prima. Dacă ambele conțin aceeași abatere de pornire, aceasta se anulează, fiindcă \((V_0+a)-(V_1+a)=V_0-V_1\). Metoda se numește eșantionare dublă corelată. O eroare apărută numai la a doua citire rămâne.

Luăm o capacitate de citire \(C_s=10^{-14}\ \mathrm F\) și un urmăritor ideal. Modulul sarcinii unui electron este \(e=1{,}602\,176\,634\cdot10^{-19}\ \mathrm C\), conform [tabelului NIST](https://physics.nist.gov/cuu/pdf/wallet_2022.pdf). Pentru cei \(n=3652\) de electroni ai verdelui găsești mărimea scăderii.

\[
\Delta V=\frac{ne}{C_s}
=\frac{3652\cdot1{,}602\,176\,634\cdot10^{-19}}{10^{-14}}\ \mathrm V
\approx58{,}51\ \mathrm{mV}.
\]

Urmează un convertor din mărime analogică în număr digital, prescurtat ADC. Imaginează-ți o riglă cu diviziuni de tensiune. Cauți diviziunea cea mai apropiată și trimiți numărul ei. Alegem \(12\) biți, deci \(2^{12}=4096\) poziții numerotate de la zero la \(4095\). Alegem pasul \(q=2e/C_s\), adică tensiunea produsă de doi electroni. Împărțirea la pas îți spune câte diviziuni ai parcurs.

\[
k=\operatorname{rotunjire}(\Delta V/q)
=\operatorname{rotunjire}(n/2),\qquad k_G=3652/2=1826.
\]

Pentru roșu găsești \(4000\), iar pentru albastru \(85\). Limitezi orice rezultat la intervalul convertorului. Ultimul cod corespunde aici la \(4095\cdot2=8190\) de electroni. Poți deci să pierzi detalii în convertor când încă mai ai loc în puț. Dacă mărești amplificarea înaintea lui, fiecare diviziune reprezintă mai puțini electroni și ajungi și mai repede la capătul riglei.

## 11. De unde iei celelalte două culori?

### 11.1. Vecinii care au privit prin alt filtru

Până acum am scris rezultatele pentru cele trei filtre unul lângă altul. Pe cip, chiar sunt unul lângă altul. La locul unde ai citit \(4000\) prin roșu n-ai măsurat deloc verdele și albastrul. Dacă ai pune pe ecran numerele direct în canalele lor și ai completa cu zero, ai vedea o țesătură de puncte colorate.

Într-un **mozaic Bayer** repeți un pătrat cu un roșu și un verde pe primul rând, un verde și un albastru pe al doilea. Astfel măsori verdele în jumătate dintre locuri. Amintește-ți cât de mult cântărea verdele în luminanța sRGB. E folositor să ai multe informații despre variația lui atunci când cauți contururi. Filtrul verde al aparatului are însă propria curbă de sensibilitate.

Decupează un pătrat în jurul unei măsurători roșii. Am ales pentru vecini citiri care fluctuează ușor în jurul valorilor din experiment. În dreapta vezi numai contribuțiile la verdele din centru.

```svg
<svg viewBox="0 0 640 280" role="img" aria-label="Petic Bayer cu roșu central, patru măsurători verzi pe cruce și patru albastre pe diagonale">
<path class="ajutor" d="M22 30H295V249H22Z M113 30V249 M204 30V249 M22 103H295 M22 176H295"/>
<g class="centru">
<text x="67" y="72">B 82</text><text x="158" y="72">G 1810</text><text x="249" y="72">B 88</text>
<text x="67" y="145">G 1830</text><text x="158" y="145">R 4000</text><text x="249" y="145">G 1822</text>
<text x="67" y="218">B 86</text><text x="158" y="218">G 1842</text><text x="249" y="218">B 84</text>
<text x="470" y="52">1810</text><text x="470" y="238">1842</text>
<text x="354" y="145">1830</text><text x="586" y="145">1822</text>
<text x="470" y="145">G ?</text>
</g>
<path class="linie2" d="M470 65V111 M464 103L470 111L476 103 M470 215V169 M464 177L470 169L476 177 M382 140H438 M430 134L438 140L430 146 M558 140H502 M510 134L502 140L510 146"/>
</svg>
```

Cum alegi o valoare între două citiri? Dacă presupui că semnalul se schimbă în ritm constant, până la mijloc parcurge jumătate din diferență. Dinspre \(a\) spre \(b\) ajungi la \(a+(b-a)/2=(a+b)/2\). Fă media pe orizontală și pe verticală, apoi dă celor două direcții aceeași greutate. Fiecare vecin intră cu jumătate dintr-o jumătate.

\[
G_c=\frac{1830+1822+1810+1842}{4}
=\frac{7304}{4}=1826.
\]

Pentru albastru ai colțurile. Găsești mijlocul laturii de sus, \((82+88)/2=85\), și pe cel al laturii de jos, \((86+84)/2=85\). La jumătatea drumului dintre ele rămâne \(B_c=85\). Roșul îl copiezi. Ai refăcut tripletul \((4000,1826,85)\). La un loc verde cauți roșul pe direcția pe care ai vecini roșii și albastrul pe cealaltă. La un loc albastru schimbi între ele rolurile roșului și albastrului.

Estimarea între puncte cunoscute se numește interpolare. Refacerea imaginii color din mozaic se numește **demosaicare**. Mută acum peticul pe o margine oblică unde vecinii de sus și din stânga cad pe fundal negru. Dacă amândoi dau zero, obții \((1822+1842)/4=916\). Tocmai ai întunecat verdele unui punct care putea fi încă pe disc. Poți încerca să interpolezi de-a lungul conturului, unde măsurătorile se schimbă mai puțin. [Exemplul Basler](https://docs.baslerweb.com/visualapplets/files/manuals/content/examples%20Bayer%20Laroche%20Filter.html) arată diferența dintre metode pe aceeași imagine.

Compară în cele trei imagini mijlocul unei pete uniforme și marginea ei, apoi caută în mozaic vecinii care au furnizat culorile lipsă.

[[DEMO:bayer]]

### 11.2. Cum te întorci la codurile din program

Împarte fiecare citire la citirea de alb a canalului său. În exemplul nostru toate au același reper, \(8000/2=4000\). Rezultă \((1,0{,}4565,0{,}02125)\). Într-o cameră reală ai scădea întâi nivelul măsurat la întuneric. Ai potrivi apoi câștigurile canalelor astfel încât un obiect neutru să iasă neutru, operație numită balans de alb. Pentru filtre care amestecă sursele ai mai combina canalele printr-o matrice calibrată pe culori cunoscute, ca la trecerea în XYZ. Potrivirea poate fi imperfectă tocmai din cauza metamerismului.

Acum ai lumină liniară. Desfă operațiile de la început în ordine inversă. Pe ramura curbată scoți puterea ridicând la \(1/2{,}4\), înmulțești cu \(1{,}055\) și scazi deplasarea. Pe ramura dreaptă anulezi împărțirea prin înmulțire. Folosim pragul convențional al [codificării sRGB](https://www.w3.org/TR/css-color-4/#color-conversion-code).

\[
u(l)=\begin{cases}
12{,}92l,& l\leq0{,}0031308,\\
1{,}055l^{1/2{,}4}-0{,}055,& l>0{,}0031308.
\end{cases}
\]

Înmulțești cu \(255\). Pentru verde ai \(255(1{,}055\cdot0{,}4565^{1/2{,}4}-0{,}055)\approx180{,}016\). Pentru albastru obții \(40{,}033\). După rotunjire ai din nou \(\boxed{(255,180,40)}\). Ai reușit cu filtre potrivite, expunere aleasă, vecini favorabili și un pic de noroc la rotunjire. Cât noroc?

## 12. De ce două fotografii identice arată diferit

Acoperă ecranul cu discul uniform și fă o serie de fotografii. Alege același loc verde înainte de interpolare. Chiar cu un circuit fără erori, acolo nu ajunge de fiecare dată același număr de fotoni. Ca să măsori împrăștierea, scazi media din fiecare citire. Dacă faci media diferențelor, obții zero prin însăși alegerea mediei. Ridică deci diferențele la pătrat înainte să le aduni. Media acestor pătrate se numește **varianță**. Rădăcina ei se numește abatere standard, \(\sigma\), și are din nou unitatea citirilor.

De unde vine rădăcina numărului de electroni? Împarte expunerea în \(m\) intervale atât de scurte încât poți neglija două sosiri în același interval. Presupune momentan flux constant și sosiri independente. Într-un interval colectezi un electron cu probabilitatea \(p\) și niciunul cu probabilitatea \(1-p\). Media este \(1\cdot p+0\cdot(1-p)=p\). Abaterile posibile sunt \(1-p\) și \(-p\). Ponderează pătratele cu probabilitățile lor.

\[
\sigma_1^2=p(1-p)^2+(1-p)p^2
=p(1-p)[(1-p)+p]=p(1-p).
\]

Pentru suma intervalelor trebuie să ridici la pătrat suma abaterilor. La două intervale apar pătratele și încă produsul dublu, \((a+b)^2=a^2+b^2+2ab\). Dacă abaterile sunt independente, media produsului este produsul mediilor, deci zero. Același argument elimină fiecare pereche și când ai multe intervale. Rămâne suma varianțelor.

\[
N=mp,\qquad \sigma^2=mp(1-p)=N(1-p).
\]

Scurtează intervalele păstrând aceeași expunere. Atunci \(p=N/m\) tinde la zero. Și pentru impulsuri poți aduna varianțele intervalelor aprinse, cele stinse contribuind cu zero. În acest model al [zgomotului de fotoni](https://www.hamamatsu.com/content/dam/hamamatsu-photonics/sites/documents/99_SALES_LIBRARY/ssd/cmos_linear_kmpd9017e.pdf) obții

\[
\boxed{\sigma=\sqrt N,\qquad \frac{\sigma}{N}=\frac1{\sqrt N}}.
\]

| Canal | Abatere în electroni | Abatere raportată la medie |
|---|---:|---:|
| R | 89,44 | 1,12% |
| G | 60,43 | 1,65% |
| B | 13,03 | 7,68% |

Verdele fluctuează mai mult în număr de electroni decât albastrul. Dar dacă trebuie să deosebești două nuanțe apropiate după proporția de albastru, tocmai canalul albastru îți dă bătăi de cap. Abaterea standard descrie o scară a fluctuațiilor. O citire poate să se abată și mai mult.

Cum înjumătățești eroarea relativă? Ai nevoie ca rădăcina să se dubleze, deci să colectezi de patru ori mai mult. La \(40\ \mathrm{ms}\) ai cere roșului \(4\cdot8000=32\,000\) de electroni. Puțul nostru s-ar umple. Pentru discul nemișcat poți face în schimb patru expuneri separate de câte \(10\ \mathrm{ms}\). Aduni într-o memorie suficient de largă și împarți la patru. Suma are abaterea \(\sqrt{4N}=2\sqrt N\), așadar media are abaterea \(2\sqrt N/4=\sqrt N/2\).

Dacă robotul se mișcă, riști să suprapui margini din locuri diferite. Mai ai și zgomotul circuitului la fiecare citire, electroni generați termic chiar la întuneric și erori de rotunjire. O dungă produsă de o sincronizare proastă cu impulsurile se poate repeta identic. Media păstrează o asemenea dungă. Înainte să alegi o metodă de curățare, urmărește ce se schimbă între cadre și ce rămâne pe loc.

## 13. Ce păstrează JPEG din portocaliu

### 13.1. Cum scrii un petic prin modele

Ai fotografia în memorie și vrei s-o trimiți de pe robot. În mijlocul discului repeți aproape aceleași numere. Ai putea scrie o valoare comună și o listă de mici corecții. La margine, o corecție pentru fiecare loc ar putea costa la fel de mult ca imaginea inițială. Dar dacă ai descrie întreaga margine prin cât de mult diferă stânga de dreapta?

Urmărim varianta cu pierderi bazată pe cosinusuri din [standardul JPEG T.81](https://www.itu.int/itu-t/recommendations/rec.aspx?id=2633&lang=en). În [formatul uzual JFIF](https://www.w3.org/Graphics/JPEG/jfif.pdf) se separă o componentă de luminozitate calculată din coduri și două componente de diferență de culoare. Pe acestea din urmă le poți păstra la rezoluție mai mică, pierzând detalii fine de culoare. Ca să poți urmări verdele până în fișier alegem aici [varianta JPEG cu componente RGB](https://libjpeg-turbo.org/About/SIMDCoverage), fără micșorarea vreunei grile.

Începe cu două locuri vecine. Presupune că verdele are codul \(180\) în primul și \(178\) în al doilea. Pentru date pe opt biți, JPEG mută originea scăzând \(128\), mijlocul intervalului de \(256\) de trepte privit de la zero. Îți rămân \(52\) și \(50\). Caută o parte comună \(a\) și o diferență \(b\) care se adaugă în stânga și se scade în dreapta.

\[
a+b=52,\qquad a-b=50.
\]

Adună ecuațiile și apoi scade-le. Obții \(2a=102\), \(2b=2\), deci \(a=51\), \(b=1\). Dacă uiți diferența și pui la loc deplasarea primești \(179\) în ambele locuri. Ai văzut și avantajul, și prețul. Cât timp ai păstrat ambele numere ai putut reface totul.

De ce apare cosinusul? Desenează un semicerc și împarte arcul în două părți egale. La mijloacele lor, la \(45^\circ\) și \(135^\circ\), proiecțiile orizontale pe cercul de rază unu sunt \(1/\sqrt2\) și \(-1/\sqrt2\). Ai desenat chiar modelul care adaugă în stânga și scade în dreapta. Cu un unghi permanent zero obții modelul constant. Pentru amândouă alegi scara astfel încât suma pătratelor să fie unu. Împarți deci și perechea constantă \((1,1)\) la \(\sqrt2\).

Înmulțește fiecare valoare din fotografie cu valoarea corespunzătoare dintr-un model și adună. Obții \(102/\sqrt2\) pentru primul și \(2/\sqrt2\) pentru al doilea. Aceste numere se numesc coeficienți. La refacere înmulțești fiecare model cu coeficientul lui și aduni. În stânga găsești \(102/2+2/2=52\), în dreapta \(102/2-2/2=50\). Factorii de scară au făcut ca aceeași operație să meargă în ambele sensuri în acest exemplu.

### 13.2. Blocul adevărat și numărul care se pierde

JPEG lucrează aici cu blocuri de \(8\times8\) locuri. Pe fiecare rând împarți lățimea în opt intervale egale și măsori la mijlocul fiecăruia. Locul \(x\), numărat de la zero, e la fracția \((x+1/2)/8\) din lățime. Pentru modelul \(u\) vrei să parcurgi \(u\) semicercuri pe toată lățimea. Un semicerc măsoară \(\pi\) radiani, unități în care unghiul este lungimea arcului împărțită la rază. Așa apare argumentul cosinusului.

\[
w_u(x)=s_u\cos\left(\pi u\frac{x+1/2}{8}\right),
\qquad u=0,\ldots,7.
\]

La modelul constant ai opt pătrate egale cu unu, deci \(s_0=1/\sqrt8\). Pentru celelalte modele suma pătratelor cosinusurilor este patru, deci \(s_u=1/2\). Poți verifica prin adunare în script. Dacă înmulțești două modele diferite loc cu loc și aduni, rezultatul e zero. Spui că sunt ortogonale. Ideea demonstrației este să scrii produsul a două cosinusuri ca media cosinusurilor diferenței și sumei unghiurilor. Proiecțiile astfel obținute se anulează prin simetrie sau prin însumarea unor rotații egal distanțate pe cerc. Omit demonstrația formulei trigonometrice.

Fă același lucru pe verticală, cu modelul \(v\) și poziția \(y\). Înmulțești cele două modele pentru a forma o tablă. Dacă \(F(x,y)\) e codul după scăderea lui \(128\), coeficientul tablei este

\[
A_{uv}=\sum_{y=0}^{7}\sum_{x=0}^{7}F(x,y)w_u(x)w_v(y).
\]

Aceasta este **transformata discretă în cosinus**, DCT. „Discretă” îți amintește că ai un șir de puncte separate. De ce găsești exact cât din fiecare tablă ai folosit? Când aplici suma unei combinații de table, fiecare tablă diferită de cea căutată dă zero măcar pe o direcție. Cea căutată dă unu pe amândouă. Ai \(64\) de table independente pentru \(64\) de valori, deci poți descrie orice bloc.

Întoarce-te în centru și presupune că toate codurile verzi au ieșit \(180\). Ai \(F=52\) peste tot. Tabla constantă are în fiecare loc \(1/\sqrt8\cdot1/\sqrt8=1/8\). Prin urmare

\[
A_{00}=64\cdot52/8=416.
\]

Restul de \(63\) de coeficienți sunt zero. Acum alegi un pas \(Q\) pentru fiecare coeficient, împarți la el și rotunjești. Operația se numește **cuantizare**. Cu pasul ales \(Q_{00}=24\), scrii \(\operatorname{rotunjire}(416/24)=17\). La citire primești \(17\cdot24=408\). Aplici tabla constantă și pui la loc deplasarea.

\[
\boxed{408/8+128=179}.
\]

Aici s-a pierdut o unitate de verde. Dacă alegi pentru roșu și albastru pasul \(8\) la coeficientul constant, blocurile uniforme se refac exact, fiindcă acel coeficient este de opt ori codul deplasat. În ipotezele noastre fotografia redeschisă are în centru \((255,179,40)\).

Unde ai economisit spațiu? În varianta secvențială obișnuită scrii diferența coeficientului constant cuantizat față de precedentul aceleiași componente. Citești restul în zigzag, pornind de la variații lente spre cele rapide. Rotunjirea poate face zero multe detalii slabe. Un semn de sfârșit poate ține locul întregii cozi de zerouri. Un cod Huffman atribuie șiruri scurte de biți simbolurilor frecvente, fără ca un șir complet să fie începutul altuia. Cititorul știe unde să se oprească și poate recupera exact simbolurile. Ce s-a rotunjit înainte rămâne pierdut. Dacă alegi pași prea mari, blocurile vecine se pot reface cu niveluri vizibil diferite chiar pe o suprafață netedă.

## 14. Înapoi la discul robotului

Ia din nou lupa. De data asta poți spune ce s-a petrecut chiar înainte să vezi lumina și ce se va petrece după ce intră în cameră. Urmărește ramura cu impulsuri. În schemă am trecut citirile alese pentru un petic uniform, cu verdele și albastrul refăcute din vecini.

```text
    (960, 540) în cadrul de 1920 × 1080 la 60 Hz
                       │
                       ▼
    octetul 4 151 040 ─────► (255, 180, 40)
                                   │
                                   ▼
    14,815 µs pe linie ────► scriere și păstrare
                                   │
                                   ▼
    lumină relativă (1, 0,456411, 0,021219)
                       │
                       ├────────► ochi, 108,11 cd/m²
                       ▼
    10 ms de expunere, 6 perioade complete
                       │
                       ▼
    medii în electroni (8000, 3651,29, 169,75)
                       │
                       ▼
    ADC și vecini ──► (4000, 1826, 85)
                           │
                           ▼
    raportare la alb și sRGB ──► (255, 180, 40)
                                       │
                                       ▼
    JPEG cu pașii aleși ───────► (255, 179, 40)
```

Dacă programul tău caută numai egalitatea exactă cu tripletul inițial, tocmai a ratat centrul propriului disc. Uită-te întâi la mai multe fotografii ale aceleiași zone. Compară împrăștierea din interior cu schimbarea de la margine. Vei ști de ce ai nevoie de o plajă de culori acceptate și de ce merită să cauți o regiune întreagă de puncte apropiate.

| Ce vrei să afli | Relația folosită |
|---|---|
| Răspuns la un spectru | \(A=\sum_i P_i s_i\) |
| Cod normalizat pe opt biți | \(u=c/(2^8-1)\) |
| Lumină sRGB | \(u/12{,}92\) până la \(0{,}04045\), apoi \(((u+0{,}055)/1{,}055)^{2{,}4}\) |
| Coordonate de culoare | \((X,Y,Z)^{\mathsf T}=M(r,g,b)^{\mathsf T}\), unde \(M\) este matricea din secțiunea 3, iar exponentul \(\mathsf T\) întoarce un rând în coloană |
| Luminanță cu negru ideal | \(L=L_{\rm alb}(0{,}2126r+0{,}7152g+0{,}0722b)\) |
| Adresă relativă și debit util | \(d=yS+xk,\quad D=N_p f\cdot24\) |
| Deplasarea pe cadru | \(vT=v/f\) |
| Durata cadrului și a liniei | \(T=1/f,\quad T_{\rm linie}=T/n\) |
| Sarcină, energie și eroare de încărcare | \(Q=CV,\quad U=CV^2/2,\quad E(t)=E(0)e^{-t/(RC)}\) |
| Lumină polarizată transmisă | \(I=I_0\cos^2\theta,\quad\theta=\arccos\sqrt{I/I_0}\) pentru unghiuri ascuțite |
| Fracție de putere în impulsuri | \(P_{\rm med}/P_{\rm pornit}=t_{\rm pornit}/T_p\) |
| Abatere sub mască | \(s=h\tan\alpha\) |
| Densitate, pas și unghi | \(\rho=\sqrt{1920^2+1080^2}/24,\quad p=25{,}4/\rho,\quad\alpha=2\arctan(p/(2d))\) |
| Contrast cu reflexie uniformă \(L_a\) | \((L_{\rm alb}+L_a)/(L_{\rm negru}+L_a)\) |
| Colectare și citire | \(N=\eta\Phi t,\quad\Delta V=ne/C_s,\quad k=\operatorname{rotunjire}(\Delta V/q)\) în limitele ADC |
| Interpolare în centru | \(G_c=(G_{\rm sus}+G_{\rm jos}+G_{\rm stânga}+G_{\rm dreapta})/4\) |
| Cod sRGB din lumină | \(255\cdot12{,}92l\) până la \(0{,}0031308\), apoi \(255(1{,}055l^{1/2{,}4}-0{,}055)\), cu rotunjire |
| Zgomot de fotoni | \(\sigma=\sqrt N,\quad\sigma/N=1/\sqrt N\) |
| Proiecție pe o tablă DCT | \(A_{uv}=\sum_{x,y} F(x,y)w_u(x)w_v(y)\) |
| Coeficient refăcut | \(\widehat A=Q\operatorname{rotunjire}(A/Q)\) |

Gândește-te la o fotografie din ziar. De aproape vezi puncte de cerneală. De la capătul mesei vezi o portocală. Dacă o copiezi pe hârtie cu pătrățele, alegi pentru fiecare pătrățel o culoare după ce încape între marginile lui. Mută hârtia puțin și vei schimba câteva culori de pe contur, deși portocala a rămas pe loc. Exact asta ai făcut cu robotul. Ecranul a construit o imagine din punctele lui, iar camera a măsurat-o din nou cu propriile pătrățele.
