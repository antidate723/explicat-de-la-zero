# Fizica cuantică. Pe unde a trecut electronul?

## 1. Deschizi încă o fantă și dispar niște puncte

Ai pe masă o sursă de electroni, o plăcuță cu două tăieturi înguste și un ecran care îți dă coordonatele fiecărui impact. Legi ecranul la calculator. Programul tău desenează un punct la fiecare mesaj primit. Reglezi sursa atât de slab încât, practic, un electron a ajuns deja la ecran când pleacă următorul.

Închizi tăietura de jos. După multe lansări vezi o pată lată. Închizi sus și deschizi jos. Obții o pată asemănătoare. Alegi cu mouse-ul o fâșie în care ambele încercări au dat multe puncte. Lași deschise ambele tăieturi, numite **fante**, și pornești iar numărătoarea. În fâșia ta abia dacă mai cade ceva.

**Cum poate o cale în plus să împiedice sosirea unui electron și ce poți spune despre drumul lui dacă pe ecran ai primit un singur punct?**

Merită să vezi chiar imaginile din [experimentul cu electroni al lui Bach și al colegilor săi](https://arxiv.org/abs/1210.6243). Uită-te întâi la imaginile cu câte o fantă deschisă, apoi urmărește cum se formează benzile din evenimente individuale. În ce urmează construim un experiment de calcul cu dimensiunile noastre. Nu încercăm să reproducem dimensiunile acelui aparat.

Iată programul pe care ai vrea să îl scrii. O să înveți de ce are nevoie de săgeți și cum le calculezi.

```text
  Pregătești sursa și alegi ce vei măsura
                    │
                    ▼
  Calculezi câte o săgeată pentru fiecare cale
                    │
                    ▼
  Rămâne undeva o înregistrare distinctă a căii?
                    │
          ╭─────────┴─────────╮
          ▼                   ▼
          nu                  da, perfectă
          │                   │
  aduni săgețile       ridici lungimile
          │            la pătrat separat
          ▼                   │
  ridici lungimea             ▼
  sumei la pătrat      aduni pătratele
          │                   │
          ╰─────────┬─────────╯
                    ▼
  Afli șansa pentru fiecare zonă a ecranului
                    │
                    ▼
  Compari cu punctele după multe lansări
```

Încearcă întâi să scrii un program pentru bile. Dacă fiecare bilă alege una dintre fante și deschiderea celeilalte nu îi schimbă mișcarea, numărul așteptat în fâșie este suma contribuțiilor. Ai grijă la numitor. Păstrezi același flux incident și același timp de expunere la fiecare încercare. Dacă în schimb repartizezi un lot fix de bile în mod egal între drumuri, faci media celor două distribuții condiționate de drum. Niciuna dintre operații nu poate da zero acolo unde ambele contribuții sunt pozitive.

Aici se rupe modelul. Poți inventa un mecanism prin care deschiderea celeilalte fante schimbă ce se petrece cu bila. Atunci îi datorezi cititorului o predicție. Unde vor apărea zonele goale când depărtezi fantele? Cât se mută ele dacă dublezi energia electronului? Mecanica cuantică îți dă tocmai astfel de predicții.

Vom ține un singur carnet de laborator. Începem cu lumină, fiindcă putem alege o lungime de undă care dă benzi vizibile pe o riglă. Folosim energia luminii ca să pregătim electroni, apoi păstrăm geometria și schimbăm particula. După aceea refolosim masa, energia sau dimensiunile din carnet în mai multe montaje. Un electron absorbit de ecran și-a terminat călătoria. Pentru următoarea probă pregătim altul la fel. Când vom avea nevoie de o pereche, vom spune și cum se schimbă pregătirea.

## 2. Câtă energie poartă lumina din aparat?

### 2.1. Numără trecerile prin dreptul unui reper

Întinde o sfoară și mișcă regulat capătul în sus și în jos. Marchează cu cretă poziția unei creste pe podea. Distanța până la creasta următoare este **lungimea de undă** \(\lambda\). Numărul de creste care trec într-o secundă pe la semn este **frecvența** \(f\), în hertzi, pe scurt Hz. Într-o secundă trec \(f\) intervale de lungime \(\lambda\). Viteza este deci produsul lor.

În lumină oscilează câmpul electric și cel magnetic. Prin câmp înțelegi aici mărimi pe care le poți atribui fiecărui loc și care determină forțele asupra sarcinilor electrice. În vid, unda se propagă cu viteza \(c\). Vezi și [Electricitate, magnetism și lumină](electricitate.html).

Luăm din [tabelul de constante NIST](https://physics.nist.gov/cuu/Constants/Table/allascii.txt) viteza \(c=299\,792\,458\ \mathrm{m/s}\). Prefixul nano înseamnă o miliardime, micro o milionime și mili o miime. Pentru lumina aleasă ai

\[
\lambda=500\ \mathrm{nm}=5\cdot10^{-7}\ \mathrm m,\qquad
f=\frac c\lambda=\frac{299\,792\,458}{5\cdot10^{-7}}
=5{,}99584916\cdot10^{14}\ \mathrm{Hz}.
\]

Scrierea \(10^{-7}\) înseamnă să împarți la \(10^7\). Dacă într-un calcul introduci direct 500 lângă viteza în metri pe secundă, tocmai ai dat programului o lungime de undă de 500 de metri.

### 2.2. De ce a avut Planck nevoie de trepte?

Imaginează-ți o cutie încălzită, cu o gaură mică. Lumina intrată prin gaură se reflectă de multe ori, iar pereții o absorb aproape în întregime. O asemenea gaură aproximează un **corp negru**, adică un absorbant ideal. Pereții calzi emit la rândul lor lumină. Așteaptă până când, în medie, energia dinăuntru nu se mai schimbă. Sortează lumina care iese după frecvență. Ce energie găsești în fiecare interval?

Între pereți încap anumite feluri de oscilație care se refac după reflexii, ca vibrațiile unei corzi prinse la capete. Fiecare desen independent se numește **mod**. La lungimi de undă mici încap tot mai multe desene. Dacă fiecăruia îi atribui aceeași energie medie pozitivă, adunarea peste toate frecvențele dă o energie infinită. Poți vedea problema fără să numeri exact desenele. Chiar și numai de-a lungul unei direcții poți înghesui oricâte jumătăți de undă, dacă le faci suficient de scurte.

Ideea lui Planck a fost să introducă în schimbul de energie porții proporționale cu frecvența. În descrierea modernă, o excitație a unui mod al luminii se numește **foton**. Energia pe care o adaugi cu fiecare foton este

\[
\boxed{\varepsilon=hf},\qquad
h=6{,}62607015\cdot10^{-34}\ \mathrm{J\,s}.
\]

Litera \(h\) este constanta lui Planck, iar J înseamnă joule, unitatea de energie. Proporționalitatea este o lege fizică învățată din confruntarea teoriei cu măsurătorile. Geometria sforii singură nu ți-o poate da. Pentru context vezi [OpenStax despre radiație și cuante](https://openstax.org/books/physics/pages/21-section-summary) și [constantele NIST](https://physics.nist.gov/cuu/pdf/wallet_2022.pdf).

Înmulțești valoarea lui \(h\) cu frecvența calculată. Secundele se reduc și rămân \(3{,}972892\cdot10^{-19}\ \mathrm J\). Vom folosi o unitate mai comodă. Un **electronvolt**, eV, este energia câștigată de un electron când îl accelerezi printr-o diferență de potențial de un volt. Din [NIST](https://physics.nist.gov/cuu/Constants/Table/allascii.txt), \(1\ \mathrm{eV}=1{,}602176634\cdot10^{-19}\ \mathrm J\). Împarte la acest număr și obții \(\boxed{\varepsilon\simeq2{,}479684\ \mathrm{eV}}\).

### 2.3. Cum dispar energiile infinite

Ai nevoie de o regulă din fizica temperaturii. La echilibru, pentru fiecare treaptă în plus, ponderea unei stări a modului se înmulțește cu același factor \(q=\exp[-\varepsilon/(k_BT)]\). Aici \(T\) este temperatura absolută în kelvini, iar [constanta lui Boltzmann](https://physics.nist.gov/cuu/pdf/wallet_2022.pdf) este \(k_B=1{,}380649\cdot10^{-23}\ \mathrm{J/K}\). Produsul lor este o energie. Regula vine din numărarea stărilor disponibile restului cutiei când îi iei energie. Preluăm această regulă fără demonstrația de fizică statistică.

Ce face butonul \(\exp(x)\) de pe calculator? Pornești de la unitate și înmulțești de \(N\) ori cu \(1+x/N\). Rezultatul spre care te apropii când mărești oricât \(N\) este \(\exp(x)\), scris și \(e^x\). Pentru un argument negativ obții inversul valorii pentru argumentul pozitiv. Astfel, o treaptă foarte scumpă față de \(k_BT\) primește o pondere minusculă.

Scrie ponderile pentru zero, unul, doi și tot mai mulți fotoni. Suma este \(S=1+q+q^2+\cdots\). Din \(S-qS=1\) obții \(S=1/(1-q)\). Pentru medie trebuie să numeri de câte ori apare fiecare foton. Scrie \(M=q+2q^2+3q^3+\cdots\). Scade iar copia deplasată. Rămâne \(M-qM=q+q^2+\cdots=qS\). Împarți la \(S\) ca să transformi ponderile în probabilități și înmulțești cu energia unei porții.

\[
\boxed{\overline E=hf\frac{M}{S}=\frac{hf}{\exp(hf/k_BT)-1}}.
\]

Alegem pentru cutia imaginară \(T=5\,000\ \mathrm K\). Obții \(k_BT\simeq0{,}430867\ \mathrm{eV}\), deci raportul este \(5{,}755108\), iar \(q\simeq0{,}003167\). Energia termică medie în modul ales este doar \(0{,}007877\ \mathrm{eV}\). Cum poate media să fie mai mică decât o porție? În foarte multe încercări găsești modul gol.

Ca să treci la energia dintr-o bandă de frecvențe, imaginează-ți o cutie cubică de latură \(D\). Pe fiecare axă numeri jumătăți de undă. O alegere a celor trei numere întregi pozitive dă un punct într-o rețea. Din adunarea pătratelor componentelor perpendiculare, frecvența este \(c/(2D)\) înmulțit cu distanța punctului față de origine. Astfel, până la \(f\) numeri punctele dintr-o optime de bilă cu raza \(2Df/c\). Pentru o cutie mare aproximezi numărul lor prin volum. Înmulțești cu doi pentru cele două direcții independente de oscilație transversală ale luminii.

Un strat subțire de bilă are volumul egal, la prima aproximație, cu aria sferei înmulțită cu grosimea. La raza \(R=2Df/c\), grosimea pentru banda \(\Delta f\) este \(2D\Delta f/c\). Împarte la volumul cutiei și înmulțește cu energia medie. Obții legea lui Planck în forma pentru energie pe volum și pe unitatea de frecvență,

\[
u(f)=\frac{2}{8D^3}\,4\pi R^2\,\frac{2D}{c}\,\overline E
=\frac{8\pi hf^3}{c^3[\exp(hf/k_BT)-1]}.
\]

La frecvențe mari exponențiala crește mai repede decât orice putere fixă a lui \(f\). Acum suma energiilor converge. Am numărat energia termică pe care o poți schimba cu pereții. Vom întâlni separat energia minimă a unei oscilații.

## 3. Din lumină pregătești electronul

### 3.1. Ce măsoară o frână electrică

Îndrepți lumina aleasă spre un material din care se pot desprinde electroni. Fenomenul se numește **efect fotoelectric**. Pui în fața suprafeței o placă ce colectează electronii și citești curentul, adică sarcina care trece în fiecare secundă. Apoi reglezi tensiunea astfel încât câmpul electric să frâneze electronii în drum spre placă. Când nici cei mai rapizi nu mai ajung, știi câtă energie de mișcare aveau la plecare.

În modelul explicat de Einstein, un electron absoarbe energia unui foton. Pentru a ieși din material are de plătit cel puțin o energie \(W\), numită **lucru de extracție**. Electronii care pierd cel mai puțin pe drum ies cu energia de mișcare maximă \(K_{\max}\). Conservarea energiei îți dă [ecuația fotoelectrică](https://openstax.org/books/physics/pages/21-section-summary),

\[
hf=W+K_{\max},\qquad \boxed{K_{\max}=hf-W}.
\]

Pentru carnetul nostru alegem o suprafață idealizată cu \(W=hf-1\ \mathrm{eV}\), adică aproximativ \(1{,}479684\ \mathrm{eV}\). Am ales acest parametru ca să obținem exact energia de lucru cerută. Nu îi atribuim valoarea unui material anume. Selectăm electronii de la limita superioară a distribuției. Ei au \(K=1\ \mathrm{eV}\), deci o tensiune de frânare de \(1\ \mathrm V\) le consumă întreaga energie de mișcare dacă pleacă perpendicular pe placă.

Dacă dublezi fluxul luminos la aceeași culoare, dai mai multe ocazii de absorbție și poți mări curentul. Energia maximă rămâne aceeași. Dacă dublezi lungimea de undă, energia unei porții scade la \(1{,}239842\ \mathrm{eV}\), sub prag. Un rezultat negativ pentru \(K_{\max}\) înseamnă că procesul presupus este imposibil. Am presupus lumină suficient de slabă încât să neglijăm absorbția mai multor fotoni într-un singur proces.

### 3.2. Cum îi atribui o lungime de undă

Când oprești un cărucior, contează și masa, și viteza lui. Produsul \(p=mv\) se numește **impuls** în mecanica vitezelor mici. Energia de mișcare este \(K=mv^2/2\). Ca să vezi de unde vine jumătatea, pornește din repaus cu accelerație constantă \(a\) timp de \(t\). Viteza finală este \(v=at\), cea medie \(v/2\), iar distanța \(s=vt/2\). Energia transferată de forța \(F=ma\) pe acea distanță este \(Fs=mavt/2=mv^2/2\). Înlocuiește viteza cu \(p/m\).

\[
K=\frac{p^2}{2m},\qquad p=\sqrt{2mK}.
\]

Cu [masa electronului din NIST](https://physics.nist.gov/cuu/Constants/Table/allascii.txt), \(m=9{,}1093837139\cdot10^{-31}\ \mathrm{kg}\), și energia în jouli obții

\[
p=\sqrt{2\cdot9{,}1093837139\cdot10^{-31}
\cdot1{,}602176634\cdot10^{-19}}
\simeq5{,}402748\cdot10^{-25}\ \mathrm{kg\,m/s}.
\]

Împarte la masă. Viteza este aproximativ \(593\,097\ \mathrm{m/s}\), mult sub \(c\). Putem păstra formulele de mai sus. Pentru lumină, care se propagă chiar cu \(c\), relația dintre energie și impuls este \(E=pc\), din [relativitate](relativitate.html). Combinând-o cu \(E=hf=hc/\lambda\), găsești \(p=h/\lambda\).

Pasul lui de Broglie a fost să atribuie și materiei această relație între impuls și lungimea de undă. Este o ipoteză fizică suplimentară, testabilă prin poziția benzilor. Nu am folosit \(E=pc\) pentru electron. Introducem impulsul electronului în noua relație și găsim

\[
\boxed{\lambda_e=\frac h{p}=\frac{h}{\sqrt{2mK}}
\simeq1{,}226426\ \mathrm{nm}}.
\]

Subliniază în carnet cele două lungimi. Lumina care a eliberat electronul avea \(500\ \mathrm{nm}\). Electronul pregătit are o cu totul altă lungime de undă. Dacă îi dublezi energia de mișcare, impulsul se înmulțește cu \(\sqrt2\), deci lungimea de undă se împarte la \(\sqrt2\). Avem deja jumătate din răspunsul despre mutarea benzilor. Mai trebuie să înțelegem ce anume oscilează.

## 4. Aritmetica săgeților care se pot anula

### 4.1. O rotire care se comportă ca o înmulțire

Ai un motor cu un semn pe ax și un senzor care îi citește unghiul. Dacă memorezi numai cât de sus se află semnul, pierzi ceva. La aceeași înălțime semnul poate urca sau coborî. Păstrează ambele coordonate ale semnului față de centru. Acum poți urmări o rotație întreagă.

Desenează o săgeată din origine până la punctul \((a,b)\). Scriem această pereche ca un singur **număr complex** \(z=a+ib\). Partea reală este \(a\), cea imaginară este \(b\). Litera \(i\) ține locul săgeții unitare în sus. Hotărâm ca înmulțirea cu \(i\) să rotească orice săgeată cu un sfert de tură în sens invers acelor de ceasornic. Săgeata spre dreapta ajunge în sus. Cea în sus ajunge la stânga. Prin urmare

\[
i\cdot1=i,\qquad i\cdot i=-1,\qquad i(a+ib)=-b+ia.
\]

Iată de ce \(i^2=-1\) are o interpretare geometrică atât de simplă. Aplică regula lui \(1+i\). Obții \(-1+i\). Încă o rotire îți dă \(-1-i\). Adună rezultatul la săgeata inițială, coordonată cu coordonată. Obții zero, deși fiecare săgeată are lungimea \(\sqrt{1^2+1^2}=\sqrt2\).

```svg
<svg viewBox="0 0 640 248" role="img" aria-label="Înmulțirea cu i rotește săgeata spre stânga cu un sfert de tură">
<path class="ajutor" d="M115 124H525M320 12V236"/>
<path class="linie" d="M320 124L400 44H386M400 44V58M320 124L240 204H254M240 204V190"/>
<path class="linie2" d="M320 124L240 44H254M240 44V58"/>
<text class="centru" x="453" y="45">1 + i</text>
<text class="centru" x="185" y="45">−1 + i</text>
<text class="centru" x="185" y="210">−1 − i</text>
<text class="centru" x="558" y="129">real</text>
<text class="mic centru" x="374" y="20">imaginar</text>
</svg>
```

Lungimea se numește **modul** și se scrie \(|z|\). Dacă schimbi semnul părții imaginare obții **conjugatul** \(z^*=a-ib\), imaginea în oglindă față de orizontală. Înmulțește și urmărește cum termenii opuși dispar,

\[
z^*z=(a-ib)(a+ib)=a^2-i^2b^2=a^2+b^2=|z|^2.
\]

Pentru \(1+i\), pătratul lungimii este 2. Pătratul numărului însuși este \(1+2i+i^2=2i\). Diferența dintre aceste operații va decide dacă programul tău scoate probabilități reale sau numere pe care nu ai cum să le compari cu frecvențele măsurate.

### 4.2. Cum ții socoteala turelor

Pe un cerc de rază unu, coordonatele capătului săgeții la unghiul \(\phi\) sunt, prin definiție, \(\cos\phi\) și \(\sin\phi\). Măsurăm unghiul în **radiani**, adică prin lungimea arcului împărțită la rază. Circumferința este \(2\pi\) ori raza. O tură înseamnă deci \(2\pi\), o jumătate \(\pi\), iar un sfert \(\pi/2\). Unghiul care arată unde ai ajuns într-un ciclu se numește **fază**.

Prescurtăm săgeata unitară prin \(e^{i\phi}=\cos\phi+i\sin\phi\). De ce reapare exponențiala? În construcția cu pași mici din cutia încălzită, înlocuiește \(x\) cu \(i\phi\). Fiecare înmulțire cu \(1+i\phi/N\) adaugă la săgeata curentă o copie perpendiculară, de lungime relativă \(\phi/N\) pentru un unghi pozitiv. Când pasul devine foarte mic, mergi tangent la cerc. Lungimea se înmulțește în total cu \((1+\phi^2/N^2)^{N/2}\), care tinde la unu. Unghiurile mici însumate tind la \(\phi\). Aceasta este ideea demonstrației formulei lui Euler. Am sărit justificarea limitelor.

Acum înțelegi și de ce înmulțirea a două asemenea numere adună unghiurile. Faci o rotație și apoi încă una. Pentru o undă, la fiecare drum suplimentar de lungime \(\lambda\) faci o tură completă. Un drum suplimentar \(\delta\) dă o diferență de fază

\[
\boxed{\phi=2\pi\frac{\delta}{\lambda}}.
\]

La lumina noastră, \(250\ \mathrm{nm}\) în plus dau \(\phi=\pi\), deci săgeata întoarsă. La \(500\ \mathrm{nm}\) în plus ea revine la orientarea inițială. Să vedem unde găsim pe ecran exact aceste diferențe de drum.

## 5. Cele două fante și locurile unde se face întuneric

### 5.1. Din geometrie până la riglă

Așază centrele fantelor la distanța \(d=50\ \mathrm{\mu m}\) unul de altul. Ecranul este paralel cu plăcuța la distanța \(D=1\ \mathrm m\). Măsoară pe ecran coordonata \(y\) de la mijloc, pozitivă în sus. Pregătește unda astfel încât la fante să sosească în aceeași fază. Desenul mărește mult separarea fantelor.

```svg
<svg viewBox="0 0 640 270" role="img" aria-label="Drumurile de la cele două fante până la același punct de pe ecran">
<path class="linie" d="M130 28V82M130 98V182M130 198V224M520 28V224"/>
<path class="ajutor punctat" d="M130 140H520"/>
<path class="linie2" d="M130 90L520 46"/>
<path class="linie2 punctat" d="M130 190L520 46"/>
<path class="ajutor" d="M80 90H92M86 90V190M80 190H92M548 46H560M554 46V140M548 140H560M130 232V244M130 238H520M520 232V244"/>
<text class="centru" x="65" y="145">d</text>
<text class="centru" x="575" y="98">y</text>
<text class="centru" x="325" y="260">D</text>
<text class="centru" x="130" y="19">fante</text>
<text class="centru" x="520" y="19">ecran</text>
<text class="mic centru" x="310" y="54">de sus</text>
<text class="mic centru" x="238" y="175">de jos</text>
<circle class="plin2" cx="520" cy="46" r="4"/>
</svg>
```

Din teorema lui Pitagora, drumurile de jos și de sus până la punctul ales sunt

\[
r_j=\sqrt{D^2+(y+d/2)^2},\qquad
r_s=\sqrt{D^2+(y-d/2)^2}.
\]

Ai putea scădea direct cele două radicale. Pentru valori apropiate pierzi însă cifre utile la rotunjire. Înmulțește diferența cu suma și împarte la aceeași sumă. Termenii cu \(D^2\), \(y^2\) și \(d^2/4\) se reduc. Rămâne

\[
\delta=r_j-r_s=\frac{r_j^2-r_s^2}{r_j+r_s}
=\frac{2yd}{r_j+r_s}\simeq\frac{yd}{D}.
\]

La ultimul pas am folosit \(d\) și \(|y|\) mici față de \(D\). Departe de centru trebuie să revii la radicali. Chiar la primul maxim lateral al luminii, dacă ții cont de unghi și neglijezi doar dimensiunea plăcuței față de distanță, obții \(y=D\lambda/\sqrt{d^2-\lambda^2}\simeq10{,}0005\ \mathrm{mm}\). Vei vedea imediat de ce am pus \(\delta=\lambda\) acolo.

### 5.2. Când se adună lungimile și când se scad

Numim **amplitudine** săgeata complexă asociată unei posibilități de a ajunge în zona aleasă. În mecanica cuantică amplitudinile pentru alternative care duc la aceeași stare finală se adună. Probabilitatea este pătratul modulului amplitudinii totale, după ce ai potrivit scara astfel încât probabilitățile tuturor rezultatelor să însumeze unu. Aceasta este **regula lui Born**. O luăm drept regulă de legătură cu experimentul. Nu decurge din teorema lui Pitagora.

Presupune că fiecare fantă dă o contribuție de aceeași lungime \(A\). Poți orienta prima săgeată la dreapta, fiindcă rotirea întregului desen nu îi schimbă lungimile. A doua face unghiul \(\phi\) calculat mai sus. Ponderea \(I\) a zonei pe ecran devine

\[
I=|A+Ae^{i\phi}|^2
=A^2[(1+\cos\phi)^2+\sin^2\phi]
=2A^2(1+\cos\phi).
\]

La ultima egalitate am folosit \(\cos^2\phi+\sin^2\phi=1\), chiar ecuația cercului. La fază zero obții \(4A^2\). La o jumătate de tură obții zero. Termenul \(2A^2\cos\phi\), care poate fi și negativ, se numește **termen de interferență**. El lipsea din programul cu bile.

Maximele apar când diferența de drum cuprinde un număr întreg \(j\) de lungimi de undă. Minimele sunt la încă o jumătate între ele. Fiecare bandă se numește **franjă**. Din \(yd/D=j\lambda\) deduci

\[
y_j\simeq j\frac{\lambda D}{d},\qquad
\boxed{\Delta y=y_{j+1}-y_j\simeq\frac{\lambda D}{d}}.
\]

Împarte lungimile în aceleași unități. Pentru foton ai \(500/50\,000=0{,}01\). Înmulțești cu un metru și obții **10 mm**. La \(y=5\ \mathrm{mm}\), diferența este \(250\ \mathrm{nm}\). Aici găsești tocmai anularea căutată. Pentru electron folosești \(1{,}226426/50\,000\), deci distanța dintre maxime este **24,5285 µm**. Dacă folosești rigla luminii, ratezi detaliile desenului electronic.

```svg
<svg viewBox="0 0 640 250" role="img" aria-label="Intensitatea relativă a luminii cu maxime din 10 în 10 milimetri">
<text class="centru" x="320" y="22">Intensitate raportată la maxim</text>
<path class="ajutor" d="M80 43V180H560"/>
<path class="linie2 punctat" d="M80 115H560"/>
<path class="linie" d="M80,180.00L84,179.20L88,176.82L92,172.92L96,167.59L100,160.96L104,153.21L108,144.51L112,135.09L116,125.17L120,115.00L124,104.83L128,94.91L132,85.49L136,76.79L140,69.04L144,62.41L148,57.08L152,53.18L156,50.80L160,50.00L164,50.80L168,53.18L172,57.08L176,62.41L180,69.04L184,76.79L188,85.49L192,94.91L196,104.83L200,115.00L204,125.17L208,135.09L212,144.51L216,153.21L220,160.96L224,167.59L228,172.92L232,176.82L236,179.20L240,180.00L244,179.20L248,176.82L252,172.92L256,167.59L260,160.96L264,153.21L268,144.51L272,135.09L276,125.17L280,115.00L284,104.83L288,94.91L292,85.49L296,76.79L300,69.04L304,62.41L308,57.08L312,53.18L316,50.80L320,50.00L324,50.80L328,53.18L332,57.08L336,62.41L340,69.04L344,76.79L348,85.49L352,94.91L356,104.83L360,115.00L364,125.17L368,135.09L372,144.51L376,153.21L380,160.96L384,167.59L388,172.92L392,176.82L396,179.20L400,180.00L404,179.20L408,176.82L412,172.92L416,167.59L420,160.96L424,153.21L428,144.51L432,135.09L436,125.17L440,115.00L444,104.83L448,94.91L452,85.49L456,76.79L460,69.04L464,62.41L468,57.08L472,53.18L476,50.80L480,50.00L484,50.80L488,53.18L492,57.08L496,62.41L500,69.04L504,76.79L508,85.49L512,94.91L516,104.83L520,115.00L524,125.17L528,135.09L532,144.51L536,153.21L540,160.96L544,167.59L548,172.92L552,176.82L556,179.20L560,180.00"/>
<text class="centru" x="56" y="55">1</text>
<text class="centru" x="50" y="120">0,5</text>
<text class="centru" x="56" y="184">0</text>
<text class="mic centru" x="80" y="202">-15</text>
<text class="mic centru" x="160" y="202">-10</text>
<text class="mic centru" x="240" y="202">-5</text>
<text class="mic centru" x="320" y="202">0</text>
<text class="mic centru" x="400" y="202">5</text>
<text class="mic centru" x="480" y="202">10</text>
<text class="mic centru" x="560" y="202">15</text>
<text class="centru" x="320" y="231">Poziția pe ecran (mm)</text>
</svg>
```

În grafic am împărțit fiecare valoare la maxim. Suma a două contribuții egale fără interferență trece la jumătatea înălțimii. Într-un aparat real, fiecare fantă are lățime, iar contribuțiile din diverse locuri ale aceleiași deschideri interferează și ele. Rezultă un contur larg care modulează înălțimea maximelor. Pentru curba desenată am luat o porțiune centrală unde acest contur se schimbă foarte puțin. O sursă cu multe lungimi de undă amestecă desene cu distanțe diferite între franje.

### 5.3. Ce schimbă un detector la fante

Pune lângă fante o memorie care rămâne în starea „sus” sau „jos”, după trecere. Dacă înregistrările se disting perfect, rezultatele complete „aici și sus” și „aici și jos” sunt distincte. Calculezi separat șansa fiecăruia și aduni pentru a afla cât de des vezi „aici”. Obții \(A^2+A^2=2A^2\). Poți lăsa memoria necitită. Contează că stările ei se pot distinge fizic. Vom calcula și ce se întâmplă dacă le poți distinge doar parțial.

Trimite fotoni unul câte unul, dublează întâi \(\lambda\), apoi și \(d\), verifică dacă distanța inițială dintre benzi revine și pornește detectorul de drum.

[[DEMO:fante]]

Așadar, dacă ai înregistrat calea, poți sorta evenimentele după fantă. Dacă ai păstrat interferența ideală, punctul final singur nu îți spune pe unde a trecut electronul. A-i atribui retrospectiv o alegere aleatorie între cele două distribuții obținute cu fante separate dă o predicție infirmată chiar de golurile din desen.

## 6. Din puncte la o funcție și de la ea la incertitudine

### 6.1. Ce înseamnă înălțimea unei curbe

Împarte ecranul în fâșii egale. Pentru fiecare fâșie ai o amplitudine. Ce faci când vrei să schimbi rezoluția fără să refaci teoria? Folosești o funcție, adică o regulă care primește o poziție \(x\) și un timp \(t\) și întoarce un număr complex. Pentru un electron pe o axă această regulă se numește **funcție de undă** și se notează \(\psi(x,t)\), citit „psi”. Deocamdată lăsăm deoparte proprietățile interne ale electronului.

Într-un interval foarte mic de lățime \(\Delta x\), probabilitatea este aproximativ \(|\psi(x,t)|^2\Delta x\). Pătratul modulului este deci o **densitate de probabilitate**, măsurată în inversul unei lungimi. Dacă o densitate aproape constantă este \(2\ \mathrm{nm}^{-1}\) pe o fâșie de \(0{,}01\ \mathrm{nm}\), probabilitatea este aproximativ \(0{,}02\), adică 2%. Densitatea poate depăși unu fără nicio problemă.

Pentru un interval mare aduni ariile dreptunghiurilor mici de sub curbă. Când îngustezi dreptunghiurile oricât, suma devine o **integrală**. Semnul alungit \(\int\) amintește de sumă, capetele scrise lângă el spun de unde până unde aduni, iar \(dx\) îți amintește pe ce axă iei lățimile. Ai și o introducere în [Derivate, integrale și ecuații diferențiale](calcul.html).

\[
\boxed{P(a\le x\le b)=\int_a^b|\psi(x,t)|^2\,dx},\qquad
\int_{-\infty}^{\infty}|\psi(x,t)|^2\,dx=1.
\]

Ultima condiție se numește **normalizare**. Dacă ai pornit de la o funcție pentru care aria totală este \(B>0\), împarte funcția la \(\sqrt B\). Pătratul modulului se împarte atunci la \(B\). Dacă împarți direct la \(B\), îți rămâne aria \(1/B\).

De ce ai mai păstra faza după ce ai calculat densitatea? Gândește-te la două săgeți de lungimi egale, una spre dreapta și alta spre stânga. Privite separat dau aceeași densitate. Dacă adaugi fiecăreia încă o săgeată spre dreapta, una se întărește și cealaltă poate dispărea. Pentru a prezice ce face următoarea piesă a aparatului ai nevoie de informația pe care pătratul modulului tocmai a aruncat-o.

### 6.2. Unde este o undă cu impuls precis?

Scrie \(k=2\pi/\lambda\), numărul de radiani parcurși pe unitate de lungime. Din de Broglie ai \(p=\hbar k\), unde \(\hbar=h/(2\pi)\simeq1{,}054572\cdot10^{-34}\ \mathrm{J\,s}\), citit „h barat”. Unda \(e^{ikx}\) are același modul peste tot. Nu poți normaliza o asemenea undă pe toată dreapta. Este o idealizare utilă pentru impuls perfect precizat.

Ca să faci un vârf lângă origine, adună unde care pornesc acolo în aceeași fază. Pentru două valori \(k_0-s\) și \(k_0+s\), scoți factorul comun și găsești

\[
e^{i(k_0-s)x}+e^{i(k_0+s)x}
=e^{ik_0x}(e^{-isx}+e^{isx})=2e^{ik_0x}\cos(sx).
\]

Prima anulare apare când \(sx=\pi/2\). Dacă dublezi răsfirarea \(s\), distanța până la prima anulare se înjumătățește. Două unde dau vârfuri repetate. Cu multe valori apropiate poți alcătui un grup localizat, numit **pachet de unde**. A-l face îngust cere o gamă largă de impulsuri.

Măsurăm lățimea unei distribuții prin **abaterea standard**. Calculezi media, scazi media din fiecare rezultat, ridici diferențele la pătrat, faci media pătratelor și extragi rădăcina. De exemplu, pentru poziții la fel de probabile la 0 și 2 nm, media este 1 nm. Diferențele sunt \(-1\) și \(+1\) nm, deci abaterea este 1 nm. Scriem media prin paranteze unghiulare și abaterea prin \(\Delta\).

\[
\Delta x=\sqrt{\langle(x-\langle x\rangle)^2\rangle},\qquad
\boxed{\Delta x\,\Delta p\ge\hbar/2}.
\]

A doua relație este principiul incertitudinii al lui Heisenberg pentru poziție și componenta impulsului pe aceeași axă. Dacă pregătești pachetul cu \(\Delta x=1\ \mathrm{nm}\), ai \(\Delta p\ge5{,}27286\cdot10^{-26}\ \mathrm{kg\,m/s}\), cel puțin \(9{,}76\%\) din impulsul calculat anterior, dacă alegi acea direcție de mers. Lățimea unei cutii și abaterea poziției în cutie sunt mărimi diferite.

Poți măsura poziția pe un lot și impulsul pe alt lot pregătit identic. Limita se aplică și așa. Explicația că primul aparat îl lovește pe electron înainte de a doua măsurătoare nu acoperă această situație. Pentru factorul exact de o jumătate ne mai trebuie o unealtă.

## 7. Cum miști săgețile în timp

### 7.1. O unealtă pentru a citi impulsul

Presupune că ai primit de la un coleg un tabel cu \(\psi\) la momentul inițial. Vrei să scrii un simulator care să producă tabelul de la momentul următor. Dacă știi cât de repede se schimbă fiecare săgeată, înmulțești acea rată cu un timp scurt și aduni modificarea la valoarea veche. Întrebarea devine cum afli rata din tabel.

Rata de schimbare a unei funcții \(g\) în raport cu poziția este **derivata** ei. Iei diferența dintre două valori vecine, o împarți la distanța dintre poziții și vezi spre ce tinde raportul când distanța tinde la zero. Scriem \(g'\) sau \(dg/dx\). Dacă funcția primește și poziție, și timp, scriem \(\partial_x\) pentru derivarea după poziție cu timpul fixat și \(\partial_t\) pentru operația inversă ca alegere a variabilei. Derivând încă o dată după poziție afli cât de repede se schimbă panta, adică o măsură a curburii.

Începe cu o undă simplă care se deplasează spre dreapta. Faza crește cu \(kx\) când înaintezi în spațiu și scade cu \(\omega t\) când aștepți pe loc. Litera \(\omega=2\pi f\) măsoară unghiul parcurs pe secundă. Punctele de fază fixă merg spre dreapta fiindcă, pentru a compensa creșterea timpului, trebuie să crești și poziția.

\[
\psi=Ae^{i(kx-\omega t)},\qquad
\partial_x\psi=ik\psi,\quad
\partial_x^2\psi=-k^2\psi,\quad
\partial_t\psi=-i\omega\psi.
\]

Verifică prima derivată geometric. La un pas \(dx\), vârful săgeții merge pe un arc de unghi \(k\,dx\). Deplasarea mică este perpendiculară pe săgeată și are lungimea ei înmulțită cu \(k\,dx\), pentru \(k>0\). Rotirea cu \(i\) dă perpendiculara. Împarte la \(dx\) și obții \(ik\psi\). Repetă operația și apare \(i^2=-1\). Pentru timp ai sensul opus.

O instrucțiune care ia o funcție și produce altă funcție se numește **operator**. Observă acum ce face instrucțiunea \(\hat p=-i\hbar\partial_x\). Aplicată undei simple dă \(\hbar k\psi=p\psi\). A extras impulsul ca factor. La fel, din relația cuantică \(E=hf=\hbar\omega\), operatorul \(i\hbar\partial_t\) extrage energia. Pentru electronul nostru liber alegem energia potențială zero, deci \(E=K\). Obții \(k\simeq5{,}123167\ \mathrm{nm}^{-1}\) și \(\omega\simeq1{,}519267\cdot10^{15}\ \mathrm{rad/s}\).

### 7.2. Din energie la ecuația Schrödinger

Pune în montaj un câmp electric. Energia pe care o asociezi poziției electronului în câmp se numește **energie potențială** \(V(x,t)\). O exprimi în jouli sau electronvolți. Dacă pornești de la un potențial electric exprimat în volți, îl înmulțești cu sarcina particulei, inclusiv semnul ei. Pentru un câmp fix, o creștere a energiei potențiale pe traseul unei particule clasice se plătește din mișcare.

Pornești de la bilanțul clasic \(E=p^2/(2m)+V\). Înmulțești cu unda și, pentru un potențial constant, înlocuiești factorii de energie și impuls prin operațiile verificate mai sus. Două aplicări ale operatorului de impuls dau \(-\hbar^2\partial_x^2\). Propui aceeași regulă locală și pentru un potențial care diferă de la un loc la altul.

\[
\boxed{i\hbar\partial_t\psi=
-\frac{\hbar^2}{2m}\partial_x^2\psi+V\psi}.
\]

Aceasta este ecuația Schrödinger dependentă de timp pentru modelul nostru. Am motivat-o, fără să pretindem că mecanica clasică o demonstrează. Generalizarea la funcții arbitrare și la potențiale variabile este un postulat pe care îl testezi prin consecințe. Am omis câmpurile magnetice, structura internă și corecțiile necesare la viteze apropiate de viteza luminii.

Pentru programul tău, curbura în punctul \(j\) se aproximează prin \((\psi_{j+1}-2\psi_j+\psi_{j-1})/(\Delta x)^2\). Ia panta la dreapta, scade panta la stânga și împarte iar la pas. Așa apare coeficientul din mijloc. Dacă uiți să împarți a doua oară, rezultatul depinde greșit de rezoluție. Mai există o capcană. Pentru o rotație pură, pasul simplu de la începutul secțiunii te mută pe tangentă. După mulți pași poate crește artificial norma. Verifică mereu suma probabilităților și folosește la simulare un algoritm care păstrează lungimea.

Ecuația este **liniară**. Derivata unei sume este suma derivatelor, iar \(V\) înmulțește fiecare termen la fel. Dacă ai două soluții pentru același montaj, orice combinație a lor cu coeficienți complecși constanți este iar soluție. După normalizare ai o stare posibilă. Aceasta este **suprapunerea** pe care am folosit-o la fante.

### 7.3. De unde vine jumătatea lui Heisenberg

Iată demonstrația pentru un pachet neted care se stinge suficient de repede la capete. Mută originea în poziția medie și scoate rotația \(e^{i\langle p\rangle x/\hbar}\) împărțind funcția la ea. Prima schimbare scade media poziției. A doua scade același impuls din toate componentele. Niciuna nu schimbă abaterile. Numim funcția rămasă \(g\).

În această convenție \((\Delta x)^2=\int x^2|g|^2dx\). Pentru impuls ai \((\Delta p)^2=\hbar^2\int|g'|^2dx\). Ultima identitate folosește regula cuantică pentru media pătratului impulsului, \(\int g^*\hat p^2g\,dx\). Ca să o verifici, derivează produsul \(g^*g'\). Obții \(|g'|^2+g^*g''\), iar integrala derivatei este diferența valorilor la capete, aici zero. Așa treci de la \(-g^*g''\) la \(|g'|^2\) sub integrală.

Acum construiește o cantitate care sigur nu poate fi negativă. Pentru orice număr real \(b\), integrează pătratul lungimii lui \(g'+bxg\). Termenul amestecat este \(bx(g^*g'+g'^*g)=bx(|g|^2)'\). Derivata lui \(x|g|^2\) este \(|g|^2+x(|g|^2)'\). Integrala ei dispare tot la capete, iar aria densității este unu. Termenul amestecat integrat devine deci \(-b\).

\[
0\le\int|g'+bxg|^2dx
=\frac{(\Delta p)^2}{\hbar^2}-b+b^2(\Delta x)^2.
\]

Completezi pătratul sau alegi direct \(b=1/[2(\Delta x)^2]\). Ultimii doi termeni dau împreună \(-1/[4(\Delta x)^2]\). Muți termenul în stânga și extragi rădăcina. Tocmai ai obținut \(\Delta x\Delta p\ge\hbar/2\). Egalitatea cere \(g'=-bxg\) peste tot. Reține condiția. O vom recunoaște într-o capcană cu pereți curbați.

## 8. Prinzi electronul între doi pereți

### 8.1. Ce înseamnă o stare cu energie precisă

Schimbă aparatul. Imaginează-ți o regiune între \(x=0\) și \(x=L=1\ \mathrm{nm}\) cu energie potențială zero. În exterior energia potențială este infinită. Este o **groapă infinită**. Ridicarea pereților și pregătirea unei stări înăuntru pot schimba energia. Nu cerem ca electronul rămas captiv să aibă exact energia de la fante.

Pentru un potențial fix încearcă o soluție în care toate săgețile se rotesc în timp cu aceeași viteză unghiulară. Scrie \(\psi(x,t)=u(x)e^{-iEt/\hbar}\). Factorul temporal are modul unu, deci desenul densității stă pe loc. O asemenea stare se numește **staționară**. Introdu produsul în ecuația Schrödinger. Derivata temporală scoate factorul \(-iE/\hbar\), iar cea spațială acționează numai asupra lui \(u\). Simplifică rotația comună.

\[
-\frac{\hbar^2}{2m}u''+Vu=Eu.
\]

Înăuntru ai \(u''=-k^2u\), cu \(k=\sqrt{2mE}/\hbar\). Cauți o funcție care, derivată de două ori, revine cu semn opus și cu un factor constant. Proiecțiile săgeții rotitoare fac tocmai asta. Soluția generală este \(u=A\sin(kx)+B\cos(kx)\). Cei doi coeficienți permit să alegi independent valoarea și panta la origine. Aceste două date fixează o soluție a ecuației de ordinul doi.

### 8.2. Pereții aleg frecvențele

În exterior funcția este zero. La marginile gropii ideale îi impunem \(u(0)=u(L)=0\), condițiile obținute și în limita unor pereți tot mai înalți. La origine sinusul este zero, cosinusul unu, deci \(B=0\). La celălalt capăt rămâne \(A\sin(kL)=0\). Dacă alegi \(A=0\), aria este zero și nu ai nicio particulă. Rămâne \(kL=n\pi\), adică un număr întreg de jumătăți de undă.

Pentru \(E=0\) ai direct \(u''=0\), deci o dreaptă care trebuie să fie zero la ambele capete. Rămâne numai dreapta nulă. Nici o energie negativă nu merge. Înmulțește ecuația cu \(u^*\) și integrează în groapă. La fel ca la incertitudine, termenul cu derivata a doua devine o integrală de modul la pătrat înmulțită cu un coeficient pozitiv. Așadar \(E\ge0\). Indicii negativi ar schimba doar semnul sinusului. Păstrăm \(n=1,2,\ldots\).

\[
k_n=\frac{n\pi}{L},\qquad \lambda_n=\frac{2L}{n},\qquad
\boxed{E_n=\frac{\hbar^2 k_n^2}{2m}=\frac{n^2h^2}{8mL^2}}.
\]

Mai ai de ales \(A\). Din formula unghiului dublu, \(\sin^2 z=(1-\cos 2z)/2\). Cosinusul însumează arii pozitive și negative egale pe fiecare tură. Integrala sinusului la pătrat între pereți este deci \(L/2\). Alegând \(A\) real pozitiv obții \(A^2L/2=1\), de unde

\[
\boxed{u_n(x)=\sqrt{\frac2L}\sin\frac{n\pi x}{L}}.
\]

```svg
<svg viewBox="0 0 640 327" role="img" aria-label="În starea a doua a gropii amplitudinea schimbă semnul în centru, densitatea are două maxime">
<path class="ajutor" d="M80 38V285M560 38V285M80 98H560M80 285H560"/>
<path class="ajutor punctat" d="M320 38V285"/>
<text class="centru" x="320" y="22">Funcția spațială împărțită la amplitudinea maximă</text>
<path class="linie" d="M80,98.00L84,95.23L88,92.46L92,89.71L96,86.98L100,84.28L104,81.62L108,79.01L112,76.44L116,73.94L120,71.50L124,69.13L128,66.85L132,64.65L136,62.54L140,60.52L144,58.61L148,56.81L152,55.12L156,53.55L160,52.10L164,50.78L168,49.58L172,48.52L176,47.59L180,46.81L184,46.16L188,45.65L192,45.29L196,45.07L200,45.00L204,45.07L208,45.29L212,45.65L216,46.16L220,46.81L224,47.59L228,48.52L232,49.58L236,50.78L240,52.10L244,53.55L248,55.12L252,56.81L256,58.61L260,60.52L264,62.54L268,64.65L272,66.85L276,69.13L280,71.50L284,73.94L288,76.44L292,79.01L296,81.62L300,84.28L304,86.98L308,89.71L312,92.46L316,95.23L320,98.00L324,100.77L328,103.54L332,106.29L336,109.02L340,111.72L344,114.38L348,116.99L352,119.56L356,122.06L360,124.50L364,126.87L368,129.15L372,131.35L376,133.46L380,135.48L384,137.39L388,139.19L392,140.88L396,142.45L400,143.90L404,145.22L408,146.42L412,147.48L416,148.41L420,149.19L424,149.84L428,150.35L432,150.71L436,150.93L440,151.00L444,150.93L448,150.71L452,150.35L456,149.84L460,149.19L464,148.41L468,147.48L472,146.42L476,145.22L480,143.90L484,142.45L488,140.88L492,139.19L496,137.39L500,135.48L504,133.46L508,131.35L512,129.15L516,126.87L520,124.50L524,122.06L528,119.56L532,116.99L536,114.38L540,111.72L544,109.02L548,106.29L552,103.54L556,100.77L560,98.00"/>
<text class="centru" x="45" y="50">1</text>
<text class="centru" x="45" y="156">−1</text>
<text class="centru" x="182" y="185">Densitate (1/nm)</text>
<path class="linie2" d="M80,285.00L84,284.77L88,284.07L92,282.92L96,281.33L100,279.31L104,276.88L108,274.08L112,270.94L116,267.48L120,263.75L124,259.79L128,255.63L132,251.34L136,246.94L140,242.50L144,238.06L148,233.66L152,229.37L156,225.21L160,221.25L164,217.52L168,214.06L172,210.92L176,208.12L180,205.69L184,203.67L188,202.08L192,200.93L196,200.23L200,200.00L204,200.23L208,200.93L212,202.08L216,203.67L220,205.69L224,208.12L228,210.92L232,214.06L236,217.52L240,221.25L244,225.21L248,229.37L252,233.66L256,238.06L260,242.50L264,246.94L268,251.34L272,255.63L276,259.79L280,263.75L284,267.48L288,270.94L292,274.08L296,276.88L300,279.31L304,281.33L308,282.92L312,284.07L316,284.77L320,285.00L324,284.77L328,284.07L332,282.92L336,281.33L340,279.31L344,276.88L348,274.08L352,270.94L356,267.48L360,263.75L364,259.79L368,255.63L372,251.34L376,246.94L380,242.50L384,238.06L388,233.66L392,229.37L396,225.21L400,221.25L404,217.52L408,214.06L412,210.92L416,208.12L420,205.69L424,203.67L428,202.08L432,200.93L436,200.23L440,200.00L444,200.23L448,200.93L452,202.08L456,203.67L460,205.69L464,208.12L468,210.92L472,214.06L476,217.52L480,221.25L484,225.21L488,229.37L492,233.66L496,238.06L500,242.50L504,246.94L508,251.34L512,255.63L516,259.79L520,263.75L524,267.48L528,270.94L532,274.08L536,276.88L540,279.31L544,281.33L548,282.92L552,284.07L556,284.77L560,285.00"/>
<text class="centru" x="45" y="205">2</text>
<text class="centru" x="45" y="290">0</text>
<text class="centru" x="80" y="311">0</text>
<text class="centru" x="320" y="311">0,5 nm</text>
<text class="centru" x="560" y="311">1 nm</text>
</svg>
```

În desen, curba care coboară sub axă este funcția spațială pentru \(n=2\). Curba de jos este densitatea ei. Un punct interior în care funcția se anulează se numește **nod**. La mijloc ai un nod pentru starea a doua și un maxim al densității pentru prima. O fâșie de lățime finită în jurul unui nod poate totuși primi puncte.

### 8.3. Citește energia și șansa din aceeași soluție

Înlocuiește lungimea în metri. Calculează întâi \(h^2/(8mL^2)\) în jouli, apoi împarte la valoarea în jouli a unui electronvolt.

\[
E_1=\frac{(6{,}62607015\cdot10^{-34})^2}
{8\cdot9{,}1093837139\cdot10^{-31}\cdot(10^{-9})^2}
\simeq6{,}02467\cdot10^{-20}\ \mathrm J
\simeq\boxed{0{,}376030\ \mathrm{eV}}.
\]

| \(n\) | Jumătăți de undă | Noduri interioare | \(E_n\) în eV |
|---|---|---|---|
| 1 | 1 | 0 | 0,376030 |
| 2 | 2 | 1 | 1,504121 |
| 3 | 3 | 2 | 3,384271 |
| 4 | 4 | 3 | 6,016483 |
| 5 | 5 | 4 | 9,400754 |

Dacă dublezi lățimea, fiecare energie se împarte la patru. În groapa inițială energia de 1 eV cade între primele două valori. Poți pregăti o suprapunere cu acea medie, dar o măsurare ideală a energiei în groapă va da una dintre valorile permise. Pentru a găsi ponderea \(w\) a nivelului al doilea rezolvi \(E_1(1-w)+E_2w=1\ \mathrm{eV}\). Rezultă \(w=(1\ \mathrm{eV}-E_1)/(E_2-E_1)\). Lungimile amplitudinilor trebuie să fie \(\sqrt{1-w}\) și \(\sqrt w\).

Mai poți prezice ceva ce poți număra direct. Cât de des găsești electronul din prima stare în jumătatea centrală? Integrează densitatea de la \(L/4\) la \(3L/4\). Notația cu paranteză dreaptă cere să evaluezi la limita de sus și să scazi valoarea de jos. Poți verifica expresia derivând-o.

\[
P=\left[\frac xL-\frac{\sin(2\pi x/L)}{2\pi}\right]_{L/4}^{3L/4}
=\frac12+\frac1\pi\simeq0{,}81831.
\]

O distribuție uniformă ar fi dat numai jumătate. Aici aproape 82% din rezultate cad acolo. Pentru suprapuneri, soluția completă se construiește adunând termenii \(c_nu_ne^{-iE_nt/\hbar}\). Ca să afli coeficientul \(c_n\) dintr-o stare inițială, înmulțești cu \(u_n^*\) și integrezi pe groapă. Produsele de sinusuri diferite au integrală zero, fiind diferențe de cosinusuri cu număr întreg de semiperioade. Termenul propriu are integrală unu. Am folosit fără demonstrație faptul că seria de sinusuri poate reprezenta orice stare normalizabilă din groapă în sensul convergenței în medie pătratică.

Schimbă \(n\) de la 1 la 5, numără nodurile din \(\psi\) și din \(|\psi|^2\), apoi dublează lățimea inițială de 1 nm și urmărește energia.

[[DEMO:groapa]]

## 9. Un perete prin care poți trece

### 9.1. De ce unda scade în interior

Revino la sursa care pregătește electroni cu \(E=1\ \mathrm{eV}\). În locul gropii pune o porțiune de lățime \(a=0{,}3\ \mathrm{nm}\) pe care \(V_0=2\ \mathrm{eV}\). În stânga și în dreapta ai \(V=0\). Presupunem că energia potențială sare brusc la intrare și la ieșire. Un asemenea profil se numește **barieră dreptunghiulară**.

```svg
<svg viewBox="0 0 640 240" role="img" aria-label="Energia de 1 eV se află sub bariera dreptunghiulară de 2 eV">
<path class="ajutor" d="M80 35V175H570"/>
<path class="linie" d="M80 175H230V45H410V175H570"/>
<path class="linie2 punctat" d="M80 110H570"/>
<text class="centru" x="320" y="29">Barieră de 2 eV</text>
<text class="centru" x="500" y="98">E = 1 eV</text>
<text class="centru" x="42" y="180">0</text>
<text class="centru" x="42" y="115">1</text>
<text class="centru" x="42" y="50">2</text>
<path class="ajutor" d="M230 190V202M410 190V202M230 196H410"/>
<text class="centru" x="320" y="222">0,3 nm</text>
</svg>
```

O bilă cu energia dată ar trebui să aibă înăuntru energia de mișcare \(E-V_0=-1\ \mathrm{eV}\). Cum \(mv^2/2\) nu poate fi negativ, bila se întoarce. Pentru electron uită-te la ecuația spațială. În barieră semnul curburii se schimbă,

\[
u''=\kappa^2u,\qquad
\kappa=\frac{\sqrt{2m(V_0-E)}}{\hbar}.
\]

O exponențială reală derivată de două ori își păstrează semnul. Prin urmare \(u=Ce^{\kappa x}+De^{-\kappa x}\). Pentru un perete care continuă la infinit elimini termenul crescător, altfel funcția explodează. Pentru un perete finit trebuie să păstrezi ambii termeni ca să poți potrivi funcția la ambele margini. Tocmai de aceea pătratul unei simple exponențiale descrescătoare poate da o estimare slabă.

### 9.2. Potrivește valoarea și panta

În stânga scrie \(u=e^{ikx}+re^{-ikx}\), unda care vine cu amplitudine unu și cea reflectată cu amplitudine \(r\). În dreapta scrie \(u=te^{ik(x-a)}\). Aici \(t\) este amplitudinea transmisă, iar timpul comun a fost scos din calcul. Am ales originea fazei din dreapta chiar la ieșire. Nu trimitem nimic dinspre dreapta.

La o treaptă finită, valoarea și panta sunt continue pentru masa constantă folosită aici. Integrează ecuația pe o fâșie tot mai îngustă în jurul marginii. Integrala lui \(u''\) îți dă saltul pantei, iar integrala termenilor finiți tinde la zero. Panta nu sare. Cu pantă finită nici valoarea nu poate sări.

Ca să lucrezi mai ușor definește \(\cosh z=(e^z+e^{-z})/2\) și \(\sinh z=(e^z-e^{-z})/2\). Prima funcție are valoarea unu la zero, a doua zero, iar derivata fiecăreia este cealaltă. Din valoarea \(t\) și panta \(ikt\) la ieșire reconstruiești în interior

\[
u(x)=t\left[\cosh(\kappa(x-a))+
\frac{ik}{\kappa}\sinh(\kappa(x-a))\right].
\]

Pune \(C=\cosh(\kappa a)\) și \(S=\sinh(\kappa a)\). La intrare, egalând valorile și apoi pantele împărțite la \(ik\), obții

\[
1+r=t(C-i kS/\kappa),\qquad
1-r=t(C+i\kappa S/k).
\]

Adună ca să elimini reflexia. Rămâne \(1/t=C+i(\kappa/k-k/\kappa)S/2\). De ambele părți viteza de propagare a pachetului este aceeași, așa că raportul fluxurilor transmise și incidente este \(|t|^2\). Dacă potențialele exterioare ar diferi, ar trebui să incluzi și raportul vitezelor. Folosește \(C^2=1+S^2\) și \(k^2+\kappa^2=2mV_0/\hbar^2\).

\[
\frac1{|t|^2}=1+\frac{(k^2+\kappa^2)^2}{4k^2\kappa^2}S^2,
\qquad
\boxed{T=\frac{1}{1+\frac{V_0^2}{4E(V_0-E)}\sinh^2(\kappa a)}}.
\]

Aceasta este probabilitatea de transmisie pentru \(0<E<V_0\). Fenomenul se numește **efect tunel**. Electronul transmis iese cu energia inițială. Bariera fixă nu i-a împrumutat energie.

### 9.3. Cât costă o zecime de nanometru?

Diferența \(V_0-E\) este chiar energia folosită la calculul lui \(k\). Rezultă \(\kappa=5{,}123167\ \mathrm{nm}^{-1}\), deci \(\kappa a\simeq1{,}536950\). Factorul cu energiile este \(2^2/(4\cdot1\cdot1)=1\). Rămâne \(T=1/\cosh^2(1{,}536950)\simeq\boxed{0{,}168974}\). Așadar trec în medie aproximativ 16,90% dintre electroni. Restul se reflectă, dacă nu avem pierderi.

La \(0{,}4\ \mathrm{nm}\) mai trec doar \(6{,}42\%\). Dacă dublezi lățimea inițială la \(0{,}6\ \mathrm{nm}\), obții \(T\simeq0{,}008516\). Dacă pentru lățimea inițială păstrai numai \(e^{-2\kappa a}\), obțineai \(0{,}046240\). Ai fi ratat efectul potrivirii la margini. Pentru bariere groase, din \(\sinh z\simeq e^z/2\) rezultă și factorul care trebuie să însoțească exponențiala, \(16E(V_0-E)/V_0^2\).

La prag, \(E=V_0\), formula pare să împartă la zero. Înlocuiește \(\sinh z\) cu \(z\) când \(z\) tinde la zero. Se reduce \(V_0-E\) și rămâne \(T=[1+mV_0a^2/(2\hbar^2)]^{-1}\). Deasupra barierei, curbura își schimbă iar semnul. Pui \(k'=\sqrt{2m(E-V_0)}/\hbar\) și obții \(T=[1+V_0^2\sin^2(k'a)/(4E(E-V_0))]^{-1}\). Chiar și acolo poate apărea reflexie, iar când încape un număr întreg de jumătăți de undă ai transmisie perfectă.

Pornește de la 1 eV, 2 eV și 0,3 nm, mărește lățimea cu 0,1 nm, apoi schimbă înălțimea și treci cu energia prin prag.

[[DEMO:tunel]]

## 10. De la pereți la un arc și apoi la atom

### 10.1. Ce se întâmplă dacă fundul gropii este rotunjit?

Imaginează-ți un cărucior prins de un arc. Îl tragi puțin spre dreapta și simți o forță spre stânga. Pentru un arc ideal forța de revenire este \(F=-K_s x\), unde \(K_s\) spune cât de rigid este arcul. Când îl întinzi lent de la zero până la \(x\), forța pe care o aplici crește uniform de la zero la \(K_s x\). Forța medie înmulțită cu distanța dă energia stocată, \(V=K_s x^2/2\).

Din \(mx''=-K_sx\), unde acum derivezi după timp, recunoști ecuația sinusului. Viteza unghiulară a oscilației este \(\omega=\sqrt{K_s/m}\). Un sistem care se mișcă după această regulă se numește **oscilator armonic**. Pentru electron îți imaginezi un câmp care îi dă energia potențială \(m\omega^2x^2/2\). Modelul apare des fiindcă, lângă un minim neted, panta este zero și prima schimbare importantă a energiei este deseori proporțională cu pătratul deplasării.

Cum arată starea de energie minimă? Dacă strângi pachetul spre centru, reduci energia arcului și mărești împrăștierea impulsurilor. Pentru o stare centrată cu impuls mediu zero, notează \(s=\Delta x\). Folosind limita lui Heisenberg găsești

\[
\langle E\rangle=\frac{(\Delta p)^2}{2m}+\frac{m\omega^2s^2}{2}
\ge\frac{\hbar^2}{8ms^2}+\frac{m\omega^2s^2}{2}.
\]

Mediile nenule ar adăuga termeni pozitivi. Cele două contribuții din dreapta au produs constant. Pentru numere pozitive \(A,B\), din \((\sqrt A-\sqrt B)^2\ge0\) deduci \(A+B\ge2\sqrt{AB}\), cu egalitate când \(A=B\). Aici rezultă \(s^2=\hbar/(2m\omega)\) și energia minimă posibilă \(\hbar\omega/2\).

Chiar există o stare care atinge limita? Revino la condiția \(g'=-bxg\) din demonstrația incertitudinii. Funcția \(g=Ae^{-bx^2/2}\) o satisface, fiindcă derivata exponentului este \(-bx\). Alege \(b=m\omega/\hbar\). Derivând încă o dată ai \(g''=(b^2x^2-b)g\). În ecuația staționară termenii cu \(x^2\) se anulează, iar ce rămâne este exact \(\hbar\omega g/2\). Forma de clopot obținută se numește **gaussiană**.

```svg
<svg viewBox="0 0 640 240" role="img" aria-label="Clopotul gaussian al stării fundamentale, cu înălțimea raportată la valoarea din centru">
<text class="centru" x="320" y="22">Amplitudinea împărțită la valoarea din centru</text>
<path class="ajutor punctat" d="M80 45V180H560M320 45V180"/>
<path class="linie" d="M80,178.50L84,178.26L88,177.99L92,177.67L96,177.32L100,176.92L104,176.47L108,175.97L112,175.40L116,174.77L120,174.07L124,173.29L128,172.42L132,171.47L136,170.41L140,169.26L144,168.00L148,166.62L152,165.12L156,163.49L160,161.73L164,159.83L168,157.80L172,155.61L176,153.28L180,150.80L184,148.17L188,145.39L192,142.46L196,139.39L200,136.17L204,132.82L208,129.33L212,125.73L216,122.01L220,118.19L224,114.29L228,110.31L232,106.28L236,102.21L240,98.12L244,94.03L248,89.96L252,85.93L256,81.97L260,78.10L264,74.33L268,70.71L272,67.24L276,63.95L280,60.86L284,58.00L288,55.38L292,53.02L296,50.94L300,49.15L304,47.67L308,46.51L312,45.67L316,45.17L320,45.00L324,45.17L328,45.67L332,46.51L336,47.67L340,49.15L344,50.94L348,53.02L352,55.38L356,58.00L360,60.86L364,63.95L368,67.24L372,70.71L376,74.33L380,78.10L384,81.97L388,85.93L392,89.96L396,94.03L400,98.12L404,102.21L408,106.28L412,110.31L416,114.29L420,118.19L424,122.01L428,125.73L432,129.33L436,132.82L440,136.17L444,139.39L448,142.46L452,145.39L456,148.17L460,150.80L464,153.28L468,155.61L472,157.80L476,159.83L480,161.73L484,163.49L488,165.12L492,166.62L496,168.00L500,169.26L504,170.41L508,171.47L512,172.42L516,173.29L520,174.07L524,174.77L528,175.40L532,175.97L536,176.47L540,176.92L544,177.32L548,177.67L552,177.99L556,178.26L560,178.50"/>
<text class="centru" x="52" y="50">1</text>
<text class="centru" x="52" y="184">0</text>
<text class="mic centru" x="80" y="201">-3</text>
<text class="mic centru" x="160" y="201">-2</text>
<text class="mic centru" x="240" y="201">-1</text>
<text class="mic centru" x="320" y="201">0</text>
<text class="mic centru" x="400" y="201">1</text>
<text class="mic centru" x="480" y="201">2</text>
<text class="mic centru" x="560" y="201">3</text>
<text class="centru" x="320" y="229">Poziția în unități de 1/√b</text>
</svg>
```

### 10.2. Cum urci o treaptă

Ca să vezi și celelalte energii, folosește poziția fără unități \(\xi=x\sqrt{m\omega/\hbar}\). Fiecare derivare după \(x\) scoate factorul \(\sqrt{m\omega/\hbar}\). Împarte ecuația la \(\hbar\omega\). Operatorul energiei în aceste unități devine \(H=(-\partial_\xi^2+\xi^2)/2\). Încearcă să îl desfaci în factori, ca pe o diferență de pătrate.

\[
a=\frac{\xi+\partial_\xi}{\sqrt2},\qquad
a^\dagger=\frac{\xi-\partial_\xi}{\sqrt2}.
\]

Ordinea contează. Dacă derivezi produsul \(\xi g\), obții \(g+\xi g'\). Dacă întâi derivezi și apoi înmulțești cu \(\xi\), rămâne doar \(\xi g'\). Aplică acum produsele de operatori unei funcții. Rezultă \(a^\dagger a=H-1/2\) și \(aa^\dagger=H+1/2\). Astfel \(Ha^\dagger=a^\dagger(H+1)\). Dacă \(Hg=\epsilon g\), atunci \(H(a^\dagger g)=(\epsilon+1)a^\dagger g\). Ai construit o treaptă nouă.

Operația \(a\) coboară în mod analog câte o treaptă. Nu poți coborî sub limita demonstrată. Coborârea trebuie să se oprească la o funcție pe care \(a\) o transformă în zero, tocmai clopotul găsit. Am omis justificarea că toate funcțiile utilizate rămân în domeniul operatorilor și că stările astfel construite formează o familie completă. Rezultatul este

\[
\boxed{E_n=(n+1/2)\hbar\omega},\qquad n=0,1,2,\ldots
\]

Alege rigiditatea astfel încât minimul să coincidă cu cel din groapa noastră. Atunci \(\hbar\omega=2E_1^{\rm groapă}\simeq0{,}752060\ \mathrm{eV}\), deci \(\omega\simeq1{,}142581\cdot10^{15}\ \mathrm{rad/s}\). Prima stare deasupra minimului are \(1{,}128090\ \mathrm{eV}\), față de \(1{,}504121\ \mathrm{eV}\) între pereți. Dacă măsori doar energia minimă, cele două capcane par identice. Următoarea măsurătoare le separă.

## 11. Ce se schimbă în jurul unui proton

### 11.1. Un clopot cu altă formă

În hidrogen, electronul este atras de un proton cu sarcină opusă. Consideră protonul fix în origine. Litera \(r\) măsoară acum distanța până la proton. Mărimea sarcinii fiecăruia este \(e_0=1{,}602176634\cdot10^{-19}\ \mathrm C\), iar permitivitatea vidului, constanta din legea forței electrice, este \(\varepsilon_0=8{,}8541878188\cdot10^{-12}\ \mathrm{F/m}\), conform [NIST](https://physics.nist.gov/cuu/Constants/Table/allascii.txt). Scrie \(C=e_0^2/(4\pi\varepsilon_0)\). Forța radială este \(-C/r^2\). Cu energia zero la depărtare infinită ai \(V=-C/r\), căci minus derivata acestei expresii dă forța.

Avem trei axe. În locul derivatei a doua pe o singură direcție însumezi derivatele a doua pe toate cele trei. Operația se notează \(\nabla^2\) și se numește **laplacian**. Pentru o funcție \(u(r)\) identică în toate direcțiile, formula este

\[
\nabla^2u=\frac1{r^2}\frac d{dr}(r^2u')=u''+\frac2r u'.
\]

Poți vedea originea termenului nou din \(r=\sqrt{x^2+y^2+z^2}\). După \(x\) ai \(\partial_x r=x/r\), deci \(\partial_x^2u=u''x^2/r^2+u'(1/r-x^2/r^3)\). Adună copiile pentru celelalte axe. Coeficientul lui \(u''\) devine unu, iar cel al lui \(u'\) devine \(3/r-1/r=2/r\).

Caută o funcție care scade cu distanța și care poate anula termenul în \(1/r\). Încearcă \(u=Ae^{-r/a}\). Atunci \(u'=-u/a\) și \(u''=u/a^2\). Împarte ecuația staționară la \(u\) și obții

\[
E=-\frac{\hbar^2}{2ma^2}
+\frac1r\left(\frac{\hbar^2}{ma}-C\right).
\]

Energia unei stări staționare trebuie să fie același număr la orice rază. Anulează paranteza. Lungimea găsită se numește **raza Bohr** \(a_0\). În aproximația protonului fix rezultă

\[
\boxed{a_0=\frac{\hbar^2}{mC}\simeq0{,}052918\ \mathrm{nm}},\qquad
E_1=-\frac{\hbar^2}{2ma_0^2}\simeq-13{,}605693\ \mathrm{eV}.
\]

Poți refolosi chiar energia gropii. Raportul \(|E_1^{\rm atom}|/E_1^{\rm groapă}\) este \(L^2/(\pi^2a_0^2)\). Semnul minus îți spune că trebuie să adaugi energie ca să separi electronul de proton. Într-un atom real și protonul se mișcă. Prima corecție este să înlocuiești masa cu \(mm_p/(m+m_p)\), unde \(m_p\) este masa protonului. Mai există efecte relativiste și magnetice.

Unde îl găsești cel mai des? Pentru un volum mic fix, densitatea este maximă în centru. Pentru o rază trebuie să numeri toate locurile dintr-un înveliș sferic de grosime \(dr\), cu volum \(4\pi r^2dr\). Distribuția razei este astfel proporțională cu \(r^2e^{-2r/a_0}\). Derivata ei are factorul \(2r(1-r/a_0)\), deci maximul este la \(a_0\). Deosebirea seamănă cu numărarea locurilor dintr-un stadion pe rânduri. Departe de centru un rând poate avea mult mai multe locuri.

### 11.2. De ce apar mai multe etichete

Pentru celelalte stări desparți partea care depinde de rază de cea care depinde de direcție. La o rotație completă în jurul axei verticale partea spațială trebuie să revină la aceeași valoare. De aici apar factori \(e^{im_\ell\phi}\) cu \(m_\ell\) întreg. Pe direcția de la polul nord la polul sud ceri o funcție finită la ambii poli. Rezultă un întreg \(\ell\ge|m_\ell|\), care descrie momentul cinetic orbital, mărimea asociată rotației spațiale.

În ecuația radială apare atunci un termen suplimentar \(\hbar^2\ell(\ell+1)/(2mr^2)\). Scoți comportarea \(r^\ell\) de lângă origine și o exponențială descrescătoare la depărtare. Pentru factorul rămas încerci o sumă de puteri ale razei. Seria regulată la origine trebuie să se oprească pentru a evita creșterea la infinit. Dacă ultimul grad este \(n_r\), condiția dă \(n=n_r+\ell+1\). Am schițat selecția soluțiilor, lăsând deoparte calculul coeficienților seriei și rezolvarea ecuației unghiulare.

\[
E_n=\frac{E_1}{n^2},\quad n=1,2,\ldots,\quad
\ell=0,\ldots,n-1,\quad m_\ell=-\ell,\ldots,\ell.
\]

Fiecare alegere a celor trei numere descrie un **orbital**, adică o stare spațială. La \(n=2\), ai \(\ell=0\) cu \(m_\ell=0\) și \(\ell=1\) cu \(m_\ell=-1,0,1\). Sunt patru orbitale. Energia comună este aproximativ \(-3{,}401423\ \mathrm{eV}\) în model. O tranziție permisă de pe acest nivel pe primul poate emite un foton cu \(10{,}204270\ \mathrm{eV}\). Refaci calculul de la sursă în sens invers și obții \(\lambda=hc/(E_2-E_1)\simeq121{,}502\ \mathrm{nm}\). Diferența de energie fixează culoarea. Ca să prezici și cât de des se emite lumina, trebuie să calculezi cuplarea atomului la câmpul electromagnetic.

### 11.3. Ce loc mai rămâne pentru al doilea electron?

Electronul are și un moment cinetic propriu, numit **spin**. Pentru oricare axă aleasă, o măsurare a componentei spinului dă \(+\hbar/2\) sau \(-\hbar/2\). Numărul cuantic de spin al electronului este \(s=1/2\), iar proiecția în unități de \(\hbar\) este \(m_s=\pm1/2\). Acestea sunt proprietăți ale electronului pe care ecuația spațială folosită până acum nu le conținea. Imaginea unei bile încărcate care se rotește în jurul axei proprii nu explică această regulă.

Pentru doi electroni identici, starea completă își schimbă semnul când schimbi între ele toate datele particulelor. Această **antisimetrie** este regula fizică pe care o preluăm. Legătura ei profundă cu spinul cere teoria cuantică relativistă a câmpurilor. Vezi însă imediat consecința. Dacă \(a,b\) sunt două stări complete, combinația antisimetrică este proporțională cu

\[
a(1)b(2)-b(1)a(2).
\]

Cifrele din paranteze spun în ce set de coordonate evaluezi funcția. Dacă \(a=b\), totul dispare. Nu poți normaliza funcția zero. Acesta este **principiul de excluziune al lui Pauli**. În același orbital pot încăpea doi electroni cu stări de spin opuse pe aceeași axă. Cele patru orbitale numărate la \(n=2\) oferă astfel opt locuri. Când sunt mai mulți electroni, ei se și resping, iar energiile nu mai urmează pur și simplu formula hidrogenului. Vezi [Atomul și legăturile chimice](atomi.html).

## 12. Folosești spinul ca memorie și ca aparat de interferență

### 12.1. Ce scrii în locul unui bit

Păstrează un singur orbital și privește spinul pe axa verticală, pe care o numim \(z\). Scrie \(|0\rangle\) pentru rezultatul pozitiv și \(|1\rangle\) pentru cel negativ. Paranteza ascuțită îți spune că ai numit o stare. Cele două stări sunt o **bază**, adică repere independente din care poți construi orice stare pură de spin. Prin stare pură înțelegem una descrisă complet de un singur set de amplitudini. Un asemenea sistem cu două stări de bază este un **qubit**.

\[
|\psi\rangle=\alpha|0\rangle+\beta|1\rangle
=\begin{pmatrix}\alpha\\\beta\end{pmatrix},\qquad
|\alpha|^2+|\beta|^2=1.
\]

La citire pe axa aleasă, regula lui Born dă șansele \(|\alpha|^2\) și \(|\beta|^2\). Dacă rezultatul este zero, după o măsurare ideală care păstrează particula starea devine \(|0\rangle\). O nouă citire imediată pe aceeași axă dă sigur zero. Această actualizare condiționată de rezultat se numește proiecție. Dacă măsori între timp pe altă axă, predicția se schimbă.

Reutilizează transmisia barierei ca parametru de pregătire. Reglează separat spinul astfel încât \(\alpha=\sqrt{1-T}\) și \(\beta=\sqrt T\), reale pozitive. Ai ales să vezi rezultatul unu la fel de des ca trecerile prin barieră. O barieră independentă de spin nu face singură această operație. Avantajul alegerii este că ai deja o distribuție cunoscută cu care să compari citirile.

### 12.2. Cum lucrează o poartă

O **matrice** este un tabel de coeficienți. Pentru a o aplica unei coloane, înmulțești fiecare element din primul rând cu elementul corespunzător din coloană și aduni. Ai obținut prima ieșire. Repeți pentru al doilea rând. O transformare controlată a qubitului se numește **poartă**. Iată trei porți,

\[
X=\begin{pmatrix}0&1\\1&0\end{pmatrix},\quad
Z=\begin{pmatrix}1&0\\0&-1\end{pmatrix},\quad
H=\frac1{\sqrt2}\begin{pmatrix}1&1\\1&-1\end{pmatrix}.
\]

Aici \(H\) desemnează poarta Hadamard. \(X\) schimbă locurile amplitudinilor, iar \(Z\) schimbă semnul celei de jos. Hadamard formează suma și diferența, împărțite la \(\sqrt2\). De unde împărțirea? Adună \(|\alpha+\beta|^2\) și \(|\alpha-\beta|^2\). Termenii amestecați se reduc și rămâne de două ori norma inițială la pătrat. Împărțirea fiecărei amplitudini la \(\sqrt2\) repară exact factorul doi.

Porțile ideale reversibile sunt **unitare**. Dacă transpui tabelul schimbând rândurile cu coloanele și conjugând fiecare element, obții matricea \(U^\dagger\). Condiția \(U^\dagger U=I\), unde \(I\) lasă orice coloană neschimbată, garantează păstrarea normei și îți dă operația inversă. Pentru Hadamard poți verifica direct. Suma sumei și diferenței dă \(2\alpha\), diferența lor dă \(2\beta\), iar cele două împărțiri succesive dau factorul \(1/2\). Prin urmare \(H^2=I\).

Aplică \(H\) stării pregătite din \(T\). Probabilitatea pentru zero devine

\[
P(0)=\frac{(\sqrt{1-T}+\sqrt T)^2}{2}
=\frac12+\sqrt{T(1-T)}.
\]

Dacă aplici întâi \(Z\), semnul din fața radicalului devine minus. Înainte de Hadamard nicio citire pe verticală nu distingea cele două pregătiri. Acum le poți distinge statistic. Este aceeași interferență ca la fante, cu locurile de pe ecran înlocuite prin două ieșiri.

### 12.3. Ce pierde memoria când află mediul

Pornește din zero și aplică \(H\). Obții starea \(|+\rangle=(|0\rangle+|1\rangle)/\sqrt2\). Dacă aplici imediat încă un \(H\), revii sigur la zero. Încearcă în schimb să citești între porți și să arunci rezultatul. În jumătate dintre încercări a doua poartă primește zero, în cealaltă jumătate unu. Din oricare intrare ea dă șanse egale la citire. Acum doar jumătate dintre încercări se încheie cu zero.

Poate face și mediul o asemenea înregistrare? Presupune că după prima poartă starea mediului este \(M_0\) pentru prima alternativă și \(M_1\) pentru a doua. Le tratăm ca pe coloane de lungime unu. După a doua poartă, contribuția pentru ieșirea zero este coloana \((M_0+M_1)/2\). Aduni pătratele modulelor componentelor ei, fiindcă nu citești mediul. Dacă notezi prin \(\gamma=\sum_j M_{0j}^*M_{1j}\) gradul de suprapunere al înregistrărilor, dezvoltarea pătratului dă

\[
P(0)=\frac{1+1+\gamma+\gamma^*}{4}
=\frac{1+\operatorname{Re}\gamma}{2}.
\]

Simbolul \(\operatorname{Re}\) cere partea reală. Pentru înregistrări identice ai \(\gamma=1\), iar pentru înregistrări perfect distincte, numite ortogonale, ai \(\gamma=0\). Cu \(M_0=(1,0)\) și \(M_1=(1/2,\sqrt3/2)\) găsești \(\gamma=1/2\) și \(P(0)=3/4\). Ai calculat cazul intermediar promis la fante.

Pierderea interferenței observabile local prin corelarea cu mediul se numește **decoerență**. Dacă mai multe părți independente ale mediului păstrează urme, suprapunerile lor se înmulțesc. Chiar și urme imperfecte pot reduce mult contrastul. Descrierea întregului sistem poate rămâne o suprapunere. Din calculul local nu rezultă singur de ce ai trăit tocmai un anumit rezultat individual.

## 13. Ce pot afla două laboratoare din aceleași perechi?

### 13.1. Două memorii cu o singură stare comună

La ieșirea din Hadamard, în carnetul nostru obții \(P(0)\simeq0{,}874729\) fără schimbarea de semn și \(0{,}125271\) cu ea. Să vedem dacă poți pune semnul într-un laborator și citi diferența în altul. Ai nevoie de două memorii pe care să le poți despărți după pregătire.

Numește-le A și B. Scrie \(|01\rangle\) când prima este în zero și a doua în unu. Pentru două pregătiri independente înmulțești amplitudinile, așa cum pentru evenimente independente înmulțești probabilitățile. Dacă A are coloana \((a,b)\), iar B coloana \((c,d)\), în ordinea \(00,01,10,11\) obții \((ac,ad,bc,bd)\). De pildă, ca să obții \(01\) ai nevoie de prima componentă a lui A și de a doua a lui B. Această construcție se numește **produs tensorial**.

Pornește cu ambele memorii în zero. Aplică \(H\) numai primei memorii. Apoi, cât sunt încă împreună, aplică o poartă care schimbă a doua cifră dacă prima este unu. Se numește **inversare controlată**, prescurtat CNOT. Ea schimbă între ele ultimele două componente ale coloanei. Urmărește fiecare termen separat.

\[
|00\rangle\ \longrightarrow\
\frac{|00\rangle+|10\rangle}{\sqrt2}\ \longrightarrow\
\boxed{|\Phi\rangle=\frac{|00\rangle+|11\rangle}{\sqrt2}}.
\]

Încearcă să desfaci ultima coloană în două pregătiri independente. Ai avea nevoie de \(ac=bd=1/\sqrt2\), deci niciuna dintre cele patru litere nu poate fi zero. Dar ai avea nevoie și de \(ad=bc=0\). Contradicție. O stare pură comună pe care nu o poți desface astfel se numește **stare inseparabilă**. Fenomenul poartă și numele de *entanglement*.

Trimite câte o memorie fiecărui laborator. La citire, fiecare obține zero sau unu cu șanse egale și cifrele coincid mereu. Ai putea obține exact aceste rezultate punând în două plicuri copii ale aceleiași cifre alese la întâmplare. Cum deosebești plicurile de pregătirea cu porți?

Aplică \(H\) la ambele capete înainte de citire. Din \(00\) ai patru contribuții egale cu semn plus. Din \(11\) ai semnele \(+,-,-,+\). Adunând, dispar tocmai \(01\) și \(10\). Cifrele coincid iar. În schimb, dacă sursa ar fi ales deja între \(00\) și \(11\), pentru fiecare alegere separată cele patru rezultate ar avea șanse egale după porți. Coincidențele ar apărea numai în jumătate din încercări.

### 13.2. Dacă plicul conține un program?

Un coleg îți propune o simulare mai bună. Fiecare plic conține instrucțiuni pentru fiecare reglaj posibil al cititorului. Cele două programe pot folosi aceleași date aleatoare primite de la sursă. La fiecare lansare alegi în A unul dintre două reglaje, în B tot unul dintre două. Alegerile sunt independente între ele și de datele sursei. Până la afișarea rezultatelor, niciun program nu află ce reglaj s-a ales la celălalt capăt.

Înlocuiește cifra zero cu \(+1\) și cifra unu cu \(-1\). Produsul a două răspunsuri este acum \(+1\) la acord și \(-1\) la dezacord. Media produselor, numită aici **corelație** \(C\), este fracția acordurilor minus fracția dezacordurilor. Sortezi lansările în patru loturi, după perechea de reglaje folosită. În fiecare lot calculezi o asemenea medie.

Pentru o singură pereche de plicuri scrie \(A_0,A_1,B_0,B_1\) pentru răspunsurile pe care le-ar da programele la cele două reglaje locale. Poți include în plicuri și numerele aleatoare de care vor avea nevoie pe parcurs. Formează suma

\[
s=A_0B_0+A_0B_1+A_1B_0-A_1B_1
=A_0(B_0+B_1)+A_1(B_0-B_1).
\]

Dacă răspunsurile lui B sunt egale, prima paranteză este \(+2\) sau \(-2\), a doua zero. Dacă diferă, rolurile se schimbă. De fiecare dată \(s=\pm2\). Media stă între aceste limite. Independența alegerilor îți permite să estimezi fiecare termen pe alt lot din aceeași populație de plicuri. Ai dedus o **inegalitate Bell**, în forma numită CHSH,

\[
\boxed{|S|=|C_{00}+C_{01}+C_{10}-C_{11}|\le 2}.
\]

Pe o pereche măsori doar un produs. Celelalte trei răspunsuri la perechi de reglaje sunt predicții ale modelului cu plicuri. Limita privește mediile teoretice. În date finite trebuie să ții seama de fluctuații și să eviți, de exemplu, să păstrezi preferențial perechile pentru care programele se înțeleg.

### 13.3. Ce prezic porțile pentru aceleași patru loturi

Fă reglajul cu o poartă înainte de citire. Pentru unghiul \(u\) în planul amplitudinilor reale, alege

\[
R(u)=\begin{pmatrix}\cos u&\sin u\\-\sin u&\cos u\end{pmatrix}.
\]

Primul rând proiectează săgeata pe direcția aleasă, al doilea pe perpendiculară. Rândurile au lungimea unu, iar suma produselor componentelor corespunzătoare este zero. Ai doar o schimbare de axe. Unghiul este parametrul porții. Poți defini astfel toate reglajele direct prin porți. Ca să le legi și de direcțiile din laborator, pornește cu spinul pozitiv pe verticală. După poartă media semnelor este \(\cos^2 u-\sin^2 u=\cos(2u)\). În descrierea spinului, media componentei pe o axă înclinată cu \(\theta\) este proiecția pe acea axă a vectorului mediu, deci în unitățile noastre este \(\cos\theta\). De aici apare unghiul fizic dublu, \(\theta=2u\), pentru rotații în planul ales.

Pune \(R(u)\) în A și \(R(v)\) în B. Pornești de fiecare dată de la \(|\Phi\rangle\). Pentru ieșirea \(00\), din termenul inițial \(00\) primești produsul cosinusurilor, din \(11\) produsul sinusurilor. Cu factorul comun obții

\[
\frac{\cos u\cos v+\sin u\sin v}{\sqrt2}
=\frac{\cos(u-v)}{\sqrt2}.
\]

Ultima identitate se vede rotind ambele axe cu \(-v\). Proiecția unei direcții pe cealaltă depinde numai de diferența unghiurilor. Pentru \(11\) obții aceeași amplitudine, fiindcă cele două semne minus se compensează. Adună pătratele. Acordul are probabilitatea \(\cos^2(u-v)\), dezacordul are restul, \(\sin^2(u-v)\). Scăzând obții \(C(u,v)=\cos[2(u-v)]\).

Alege în A unghiurile \(0,\pi/4\), iar în B unghiurile \(\pi/8,-\pi/8\). Pe diagonala pătratului unitar componentele egale au fiecare pătratul \(1/2\). Așa citești cosinusul la \(\pi/4\). La \(3\pi/4\) componenta orizontală își schimbă semnul.

| Lot | \(u\) | \(v\) | \(2(u-v)\) | Corelație |
|---|---|---|---|---|
| 00 | \(0\) | \(\pi/8\) | \(-\pi/4\) | \(1/\sqrt2\) |
| 01 | \(0\) | \(-\pi/8\) | \(\pi/4\) | \(1/\sqrt2\) |
| 10 | \(\pi/4\) | \(\pi/8\) | \(\pi/4\) | \(1/\sqrt2\) |
| 11 | \(\pi/4\) | \(-\pi/8\) | \(3\pi/4\) | \(-1/\sqrt2\) |

Ultimul termen intră cu minus în sumă. Prin urmare

\[
\boxed{S=\frac{1+1+1-(-1)}{\sqrt2}=2\sqrt2\simeq2{,}828427>2}.
\]

Aceasta este predicția ideală. [Academia Regală Suedeză de Științe descrie experimentele cu fotoni](https://www.nobelprize.org/uploads/2022/10/popular-physicsprize2022-2.pdf) în care au fost încălcate inegalități Bell. Concluzia privește întreaga familie de programe locale cu alegeri independente descrisă mai sus. Dacă sursa cunoaște dinainte perechea de reglaje, argumentul cu cele patru loturi nu mai ține.

### 13.4. De ce nu poți trimite o cifră instantaneu

La A, pentru zero, trebuie să aduni șansele lui \(00\) și \(01\). Din al doilea rând al porții lui B, amplitudinea pentru \(01\) este \((-\cos u\sin v+\sin u\cos v)/\sqrt2\). Ridică la pătrat și adună.

\[
P_A(0)=\frac{\cos^2(u-v)+\sin^2(u-v)}2=\frac12.
\]

Poți schimba \(v\) la fiecare lansare. În jurnalul lui A nu se schimbă nimic detectabil. Nici semnul schimbat cu \(Z\) în B nu ajută. Înainte de citirea lui B, pentru fiecare rezultat fix al lui A ai o coloană de amplitudini în B. Orice poartă unitară din B îi păstrează suma pătratelor modulelor. Chiar și o măsurare locală cu rezultat păstrat într-o memorie se poate descrie incluzând memoria în acea coloană.

Dacă B îți spune la ce lansări a obținut zero, poți selecta înregistrările corespunzătoare și vedea o distribuție diferită. Pentru asta ai nevoie de lista lui B, transmisă pe un canal obișnuit. Corelațiile nu îți dau un mijloc de a trimite mesaje mai repede decât lumina.

## 14. Ce poți calcula și ce poți spune despre drum

### 14.1. Un program pe care îl poți urmări cu creionul

Ai deja toate piesele unui calculator cuantic ideal. Pregătești qubiți, aplici o succesiune de porți, apoi măsori. Cu fiecare qubit nou, fiecare șir vechi de cifre primește două continuări. Pentru \(N\) qubiți ai \(2^N\) amplitudini în descrierea generală. La o citire în această bază primești un singur șir de \(N\) cifre. Cum scoți din el o proprietate a mai multor posibilități?

Un coleg îți dă o cutie care primește o cifră \(x\) și calculează o cifră \(f(x)\). Te interesează dacă cele două valori \(f(0)\) și \(f(1)\) sunt egale. Cu acces obișnuit la câte o valoare, după o singură întrebare cealaltă valoare poate fi oricare. Pentru certitudine ai nevoie de amândouă.

Acum cere o variantă precisă a cutiei. Ea păstrează intrarea \(x\) și inversează o a doua cifră \(y\) numai când \(f(x)=1\). Două aplicări refac intrarea, deci operația este reversibilă. Cerem să acționeze liniar și pe suprapuneri, fără să lase în mediu o copie a intrării. Aceasta este o cerință fizică importantă.

Pregătește a doua memorie aplicând \(H\) lui \(|1\rangle\). Obții \(|-\rangle=(|0\rangle-|1\rangle)/\sqrt2\). Inversează cele două componente. Obții exact aceeași coloană înmulțită cu \(-1\). Prin urmare cutia lasă în urmă un semn \((-1)^{f(x)}\) pentru fiecare alternativă. Prima memorie pornește din zero și trece prin \(H\) înainte de cutie. După o singură folosire a cutiei, poți scoate a doua memorie ca factor comun. Prima a rămas în starea

\[
\frac{(-1)^{f(0)}|0\rangle+(-1)^{f(1)}|1\rangle}{\sqrt2}.
\]

Mai aplică un \(H\) primei memorii. Amplitudinea pentru zero este suma semnelor împărțită la doi, cea pentru unu este diferența lor împărțită la doi. Dacă valorile coincid, citești sigur zero. Dacă diferă, citești sigur unu. De exemplu, pentru \(f(0)=1,f(1)=0\) obții \((-1+1)/2=0\) și \((-1-1)/2=-1\). Pătratul modulului ultimei amplitudini este unu. Ai aflat relația dintre cele două valori fără să afli care dintre ele era unu.

Am comparat numărul de folosiri ale unor cutii cu interfețe bine precizate. Nu am calculat timpul de construire a cutiei, costul pregătirii sau al corectării erorilor. Dacă mediul distinge perfect intrările, la ultima poartă ai tocmai cazul cu \(\gamma=0\). Răspunsul devine o alegere cu șanse egale. Pentru o problemă nouă trebuie să găsești porțile care fac să interfereze tocmai contribuțiile utile, să estimezi câte repetări cere citirea și să compari întregul cost cu o metodă clasică bună.

### 14.2. Refă experimentul din carnet

Acoperă coloana din dreapta a schemei și încearcă să o refaci. La fante păstrezi geometria, la groapă păstrezi masa, la barieră revii la energia electronului liber. Ramificațiile sunt probe separate.

```text
  lumină de 500 nm ───────────────► 2,479684 eV pe foton
          │
          ├── fante la 50 µm, ecran la 1 m ──► franje la 10 mm
          │
          ▼
  extracție de 1,479684 eV ───────► electron de 1 eV
          │
          ├── undă de 1,226426 nm ───────────► franje la 24,5285 µm
          │
          ├── groapă de 1 nm ────────────────► minim de 0,376030 eV
          │        └── arc cu același minim ─► pas de 0,752060 eV
          │
          ├── proton fix ────────────────────► minim de −13,605693 eV
          │
          └── barieră de 2 eV, 0,3 nm ───────► trec 16,90%
                         │
                         ▼
              pregătești spinul cu P(1) = 0,168974
                         │
                         ├── H ──────────────► P(0) = 0,874729
                         └── Z apoi H ───────► P(0) = 0,125271

  două memorii în 00 ──► H pe prima ──► CNOT ──► S = 2,828427
```

În prima ramură, mută cursorul la 5 mm de centru. La drumurile egale ca pondere ai o jumătate de tură în plus și zona este întunecată. Dacă marchezi perfect drumul, ajungi la jumătate din intensitatea maximă inițială. Ai făcut aceeași operație matematică atunci când ai intercalat o citire între două porți Hadamard.

### 14.3. Formulele din carnet

| Ce vrei să afli | Relația de folosit |
|---|---|
| Frecvența și energia fotonului în vid | \(f=c/\lambda,\quad\varepsilon=hf\) |
| Energia termică a unui mod și spectrul | \(\overline E=hf/(e^{hf/(k_BT)}-1),\quad u(f)=8\pi f^2\overline E/c^3\) |
| Extracția cu un foton peste prag | \(K_{\max}=hf-W\) |
| Impulsul lent și unda de materie | \(p=mv=\sqrt{2mK},\quad\lambda=h/p\) |
| Rotația și pătratul lungimii | \(e^{i\phi}=\cos\phi+i\sin\phi,\quad z^*z=a^2+b^2\) |
| Fante înguste, aproape de centru | \(\delta\simeq yd/D,\quad\phi=2\pi\delta/\lambda,\quad\Delta y\simeq\lambda D/d\) |
| Două contribuții egale | \(I=2A^2(1+\cos\phi)\) |
| Probabilitatea într-un interval | \(P=\int_a^b\psi^*\psi\,dx\) |
| Impuls și incertitudine | \(\hat p=-i\hbar\partial_x,\quad\Delta x\Delta p\ge\hbar/2\) |
| Evoluție și stare staționară | \(i\hbar\partial_t\psi=\hat H\psi,\quad\hat H=\hat p^2/(2m)+V,\quad\hat Hu=Eu\) |
| Groapă infinită | \(u_n=\sqrt{2/L}\sin(n\pi x/L),\quad E_n=n^2h^2/(8mL^2)\) |
| Barieră, sub prag | \(\kappa^2=2m(V_0-E)/\hbar^2,\quad T^{-1}=1+V_0^2\sinh^2(\kappa a)/[4E(V_0-E)]\) |
| Arc | \(\omega=\sqrt{K_s/m},\quad E_n=(n+1/2)\hbar\omega\) |
| Hidrogen cu proton fix | \(a_0=\hbar^2/(mC),\quad E_n=-\hbar^2/(2ma_0^2n^2)\) |
| Spin și ocupare | \(S_z=m_s\hbar,\quad m_s=\pm1/2,\quad 2\sum_{\ell=0}^{n-1}(2\ell+1)=2n^2\) |
| Poartă și citire | \(\psi'=U\psi,\quad U^\dagger U=I,\quad P(j)=\psi_j^*\psi_j\) |
| Două porți Hadamard cu urme în mediu | \(P(0)=(1+\operatorname{Re}\gamma)/2\) |
| Perechea pregătită și testul Bell | \(C(u,v)=\cos[2(u-v)],\quad S=C_{00}+C_{01}+C_{10}-C_{11}\) |

În rândul cu ocuparea, pentru fiecare \(\ell\) numeri valorile de la \(-\ell\) la \(+\ell\), apoi dublezi pentru spin. Suma primelor \(n\) numere impare este \(n^2\). Desenează un pătrat de puncte și adaugă un rând și o coloană pentru a-l mări cu o unitate. La pasul \(n\) adaugi \(2n-1\) puncte, fiindcă ai numărat colțul de două ori.

### 14.4. Pe unde a trecut?

**Ce poți verifica.** Cu o înregistrare fidelă a drumului, ai un răspuns pentru fiecare impact pe care îl poți asocia acelei înregistrări. Cu interferență deplină, ai coordonata impactului și statistica multor pregătiri. Nu ai o înregistrare a fantei. Dacă introduci în program o alegere între cele două distribuții măsurate separat, pierzi tocmai zonele de anulare.

**Ce ține de interpretare.** Poți lua actualizarea după citire drept o schimbare a descrierii condiționate de datele tale. Poți întreba dacă există și o traiectorie precisă ghidată de o undă care depinde de ambele deschideri sau dacă aparatul și electronul rămân împreună într-o suprapunere cu înregistrări diferite. Aceste imagini fac afirmații diferite despre ce există între măsurări. Cât timp dau aceleași probabilități, desenul de pe ecran nu alege între ele. Testul Bell restrânge explicațiile posibile pentru perechi, iar decoerența explică pierderea locală a contrastului. Niciunul dintre aceste calcule nu îți livrează retrospectiv filmul electronului.

Gândește-te la doi oameni care împing același cărucior din direcții opuse. Dacă citești separat cele două dinamometre și aduni numerele, ai pierdut direcțiile și nu mai poți explica de ce căruciorul stă pe loc. La fante, informația pe care riști să o pierzi prea devreme este faza. **Întâi vezi ce alternative duc la același rezultat complet. Adună săgețile lor. Abia apoi măsoară lungimea și ridic-o la pătrat.**
