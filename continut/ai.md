# Inteligența artificială din interior

## 1. Ce urmează după „Robotul vede un”?

Ești la masa de probe. În fața robotului ai pus un cub. Pe laptop ai deschis jurnalul echipei și ai început să scrii „Robotul vede un”. Degetele îți stau deasupra tastaturii. Pe ecran apare, cu gri, „cub”. Întorci laptopul să cauți camera. E acoperită. Ștergi propunerea, pui o minge în locul cubului și tastezi din nou aceleași cuvinte. Tot „cub”.

**Cum ajunge o grămadă de înmulțiri să completeze o propoziție și cum îți dai seama ce informație a folosit?**

Ca să poți răspunde, vei construi chiar tu un mic autor de jurnale. Îi dai o libertate modestă. După începutul de mai sus îi permiți să scrie „cub”, „cilindru” sau „obstacol”. Fiecare candidat primește un număr, numit *scor*. Un scor mai mare îl favorizează. Vei transforma scorurile în șanse și vei vedea cum se alege un cuvânt. Ca să poți continua după primul substantiv, vom vedea ce mai trebuie să adaugi aparatului.

Urmărește separat drumurile de pe tablă. În stânga pregătești aparatul. În dreapta îl folosești.

```text
  Jurnale cu final cunoscut          „Robotul vede un”
             │                               │
             ▼                               ▼
  Ascunzi cuvântul următor          Scrii cuvintele în numere
             │                               │
             ▼                               ▼
  Calculezi o propunere             Combini informația din ele
             │                               │
             ▼                               ▼
  Măsori greșeala                   Dai un scor fiecărui final
             │                               │
             ▼                               ▼
  Corectezi numerele interne ───►   Calculezi șansele
             │                               │
             ▼                               ▼
  Repeți cu alte exemple            Alegi și adaugi „cub”
```

O regulă de calcul cu numere interne pe care le poți regla se numește aici *model*. Numerele reglabile se numesc *parametri*. Alegerea lor cu ajutorul exemplelor este *antrenarea*. Aplicarea regulii deja reglate unei intrări se numește *inferență*. În dreapta poți produce o pagină întreagă fără să schimbi vreun parametru. Se schimbă însă ce ai scris până acum, deci și intrarea de la pasul următor.

### 1.1. Ce anume vei măsura

Pentru a putea urmări și interiorul, pregătești aceeași probă în două feluri. Pe robot vrei să recunoști dacă în imagine apare semnalul pe care l-ai asociat cubului. În jurnal vrei să prezici ce cuvânt a scris colegul care a asistat la probă. Fotografia și propoziția aparțin aceleiași înregistrări. Vei folosi decizia de pe robot ca să alegi începutul frazei, apoi vei da autorului automat numai cuvintele.

Așa poți localiza o greșeală. Dacă imaginea a fost interpretată rău, începutul însuși poate fi nepotrivit. Chiar cu un început impecabil rămân mai multe finaluri posibile. Un coleg care a scris „obstacol” putea să fi privit exact același cub. Păstrează diferența dintre ce era pe masă și ce scrie în caiet.

Toate măsurătorile și reglajele numerice din atelierul nostru sunt inventate pentru calcul. Vom alege inclusiv câteva numere care dau rezultate rotunde. Când vei citi o probabilitate, întreabă-te mereu pentru care dintre probe a fost calculată și de unde provin parametrii. O valoare calculată exact din ponderi alese de noi poate fi o estimare foarte slabă a lumii.

## 2. Cum transformi o probă într-o lecție pentru mașină

### 2.1. O coloană pe care o ascunzi

Pe imagine trasezi două ferestre, una în stânga și una în dreapta. În fiecare cauți o trecere de la întuneric la lumină. Vom calcula contrastul din fotografie ceva mai târziu. Deocamdată ai pe ecran câte un bec. Scrii \(1\) pentru aprins și \(0\) pentru stins. Numești citirile \(x_1\) și \(x_2\). Indicele mic îți spune la care bec te uiți.

Pentru calibrare construiești o regulă simplă. Consideri proba pozitivă când ambele becuri sunt aprinse. Aceasta este poarta logică ȘI. Completezi coloana \(y\) cu răspunsul pe care vrei să îl obții. Mai adaugi o coloană \(x\), numărul de becuri aprinse, deci \(x=x_1+x_2\).

| Stânga \(x_1\) | Dreapta \(x_2\) | Total \(x\) | Răspuns \(y\) |
|---:|---:|---:|---:|
| 0 | 0 | 0 | 0 |
| 1 | 0 | 1 | 0 |
| 0 | 1 | 1 | 0 |
| 1 | 1 | 2 | 1 |

Un rând e un *exemplu*. Citirile disponibile la momentul deciziei sunt *caracteristicile* lui. Răspunsul de referință este *eticheta*. Toate rândurile formează datele noastre. Acoperi ultima coloană, lași modelul să răspundă, apoi o descoperi ca să corectezi. Pentru că ai pregătit răspunsuri de referință, metoda se numește *învățare supravegheată*.

În atelier cunoști deja regula ȘI. Ai putea să o scrii direct. Avantajul exercițiului e că poți urmări fără dubiu ce a învățat aparatul. Pentru recunoașterea cuburilor ai avea nevoie de imagini etichetate după obiectul prezent. O bucată de carton cu dungi poate aprinde aceleași becuri. Un aparat perfect la testul ȘI ar greși atunci întrebarea despre cub.

### 2.2. Prima încercare cu o dreaptă

Începi cu totalul \(x\). Îți imaginezi că fiecare bec aprins adaugă aceeași cantitate \(w\) la răspuns. Cu toate becurile stinse pornești de la o valoare \(b\). După o aprindere ai \(b+w\), după încă una ai \(b+w+w\). De aici vine regula

\[
\boxed{\hat y=wx+b}.
\]

Pălăria de pe \(y\) marchează predicția. Numărul \(w\), numit *pondere*, este panta dreptei. Dacă înaintezi cu o unitate pe orizontală, urci cu \(w\) pe verticală. Numărul \(b\) este înălțimea la care tai axa verticală, numită și termen liber sau *bias*. Căutarea unei drepte care estimează o valoare numerică se numește *regresie liniară*. Strict matematic, cu termen liber funcția este afină.

Ia mai întâi \(w=0{,}5\) și \(b=0\). Pentru proba de pe masă obții \(0{,}5\cdot2+0=1\). Pare că ai terminat. Încearcă însă rândurile din mijloc. Ambele primesc \(0{,}5\) în loc de \(0\). Dacă fixezi dreapta prin primele două puncte distincte, ambele de înălțime zero, obții o dreaptă orizontală. La capătul din dreapta ratezi cu o unitate.

```svg
<svg viewBox="0 0 640 260" role="img" aria-label="Dreapta ratează cu o jumătate ambele probe cu un bec aprins">
<path class="ajutor" d="M90 35V220H550"/>
<path class="linie" d="M90 220L490 60"/>
<path class="linie2 punctat" d="M290 220V140"/>
<circle class="plin2" cx="90" cy="220" r="6"/>
<text class="centru" x="90" y="246">0</text>
<circle class="plin2" cx="290" cy="220" r="6"/>
<text class="centru" x="290" y="246">1</text>
<circle class="plin2" cx="490" cy="60" r="6"/>
<text class="centru" x="490" y="246">2</text>
<text class="centru" x="54" y="65">1</text>
<text class="centru" x="53" y="145">0,5</text>
<text class="centru" x="210" y="54">predicție = 0,5 × total</text>
<text class="centru" x="409" y="184">două probe la zero</text>
<text class="centru" x="565" y="246">total</text>
</svg>
```

### 2.3. Cât costă o greșeală

Scazi din predicție răspunsul cunoscut. Diferența \(r=\hat y-y\) îți arată inclusiv în ce parte ai greșit. Pentru a da o notă întregii drepte ai vrea ca greșelile în sensuri opuse să conteze amândouă. Dacă le aduni direct, \(0{,}25\) și \(-0{,}25\) se anulează. Dacă le ridici la pătrat, fiecare contribuie cu \(0{,}0625\).

O regulă care pune un cost pe predicție se numește *funcție de pierdere*. Alegem pătratul, fiindcă vrem și ca o abatere dublă să coste de patru ori mai mult. Ai putea alege valoarea absolută dacă ai vrea un cost dublu. Împarți suma la numărul \(n\) de rânduri pentru a putea compara loturi de mărimi diferite. Litera mare grecească \(\sum\) te invită să aduni, iar \(i\) parcurge rândurile.

\[
L=\frac1n\sum_{i=1}^{n}(\hat y_i-y_i)^2
=\frac{0^2+0{,}5^2+0{,}5^2+0^2}{4}=0{,}125.
\]

Poți găsi cea mai bună dreaptă chiar cu algebra de gimnaziu. Centrează orizontala în \(x=1\). Notează cu \(a=w+b\) înălțimea acolo. Cele trei înălțimi sunt acum \(a-w,a,a+w\). Scrie suma pătratelor ținând seama că la mijloc ai două probe.

\[
4L=(a-w)^2+2a^2+(a+w-1)^2
=4a^2-2a+2w^2-2w+1.
\]

Cum găsești fundul acestei expresii? În dezvoltarea lui \((a-c)^2\) termenul din mijloc este \(-2ca\). După înmulțirea cu \(4\) vrei \(-2a\), deci \(c=1/4\). La fel procedezi pentru \(w\). Scazi constantele pe care tocmai le-ai introdus.

\[
4L=4(a-0{,}25)^2+2(w-0{,}5)^2+0{,}25.
\]

Pătratele pot fi simultan zero. Mai jos de atât nu poți coborî. Ai \(a=0{,}25\), \(w=0{,}5\), deci \(b=a-w=-0{,}25\). Predicțiile sunt \(-0{,}25;0{,}25;0{,}25;0{,}75\), iar pierderea medie e \(0{,}0625\). Tocmai ai antrenat primul model. Ai înjumătățit costul acceptând să greșești puțin chiar și la proba de pe masă.

Mai observi ceva. Valoarea negativă e permisă pentru o dreaptă, dar imposibilă pentru o probabilitate. Iar dacă vei dori să conteze mai mult fereastra din dreapta, ai pierdut informația necesară când ai făcut totalul. Reparăm întâi a doua problemă.

## 3. Cum ții mai multe măsurători în aceeași formulă

### 3.1. O săgeată cu două coordonate

Păstrezi citirile în ordine, stânga înaintea dreptei. O listă ordonată de numere se numește *vector*. O poți desena pornind din origine, mergând cu prima coordonată spre dreapta și cu a doua în sus. Proba ta ajunge în colțul \((1;1)\). Dacă inversezi firele, colțul acesta rămâne pe loc. Pentru a detecta inversarea trebuie să încerci și un rând cu un singur bec aprins.

Vrei ca prima citire să contribuie cu \(w_1x_1\), iar cealaltă cu \(w_2x_2\). Aduni contribuțiile fiindcă vrei să afli scorul total. Operația dintre cele două liste, înmulțire pe perechi urmată de adunare, se numește *produs scalar*. Rezultatul este un singur număr, adică un scalar.

\[
\boxed{w\cdot x=w_1x_1+w_2x_2}.
\]

De acum \(x\) fără indice va desemna vectorul întreg, dacă nu precizăm altfel. Alege \(w=(1;0{,}5)\). Pentru \(x=(1;1)\) ai \(1\cdot1+0{,}5\cdot1=1{,}5\). Pentru \((1;0)\) ai \(1\), iar pentru \((0;1)\) ai \(0{,}5\). Poți în sfârșit să distingi cele două probe care aveau același total.

### 3.2. Ce măsoară produsul pe desen

Lungimea unei săgeți \(x\) se scrie \(\|x\|\). Din triunghiul dreptunghic format de coordonate, teorema lui Pitagora dă \(\|x\|^2=x_1^2+x_2^2=x\cdot x\). Ca să măsori distanța dintre vârfurile lui \(x\) și \(w\), scazi coordonatele. Dezvoltă pătratele și grupează termenii.

\[
\|x-w\|^2=(x_1-w_1)^2+(x_2-w_2)^2
=\|x\|^2+\|w\|^2-2x\cdot w.
\]

La săgețile noastre, lungimile la pătrat sunt \(2\) și \(1{,}25\). Distanța la pătrat devine \(2+1{,}25-2\cdot1{,}5=0{,}25\). Verifici direct pe desen. Vârfurile au aceeași coordonată orizontală și diferă pe verticală cu \(0{,}5\).

```svg
<svg viewBox="0 0 640 295" role="img" aria-label="Doi vectori din aceeași origine și distanța verticală dintre vârfuri">
<path class="ajutor punctat" d="M125 22V260H435M345 40V150"/>
<path class="linie" d="M125 260L345 40"/>
<circle class="plin" cx="345" cy="40" r="6"/>
<text class="centru" x="457" y="45">x = (1; 1)</text>
<path class="linie2" d="M125 260L345 150"/>
<circle class="plin2" cx="345" cy="150" r="6"/>
<text class="centru" x="457" y="155">w = (1; 0,5)</text>
<text class="centru" x="401" y="101">0,5</text>
<text class="centru" x="110" y="280">0</text>
<text class="centru" x="345" y="280">1</text>
</svg>
```

Dacă păstrezi lungimile fixe, un produs mai mare aduce vârfurile mai aproape. Dacă dublezi o săgeată, produsul se dublează chiar dacă direcția rămâne aceeași. Ține minte avertismentul pentru momentul când vei măsura potrivirea dintre cuvinte. Dacă te interesează numai direcția, împarți fiecare săgeată nenulă la propria lungime înainte să faci produsul.

### 3.3. Două răspunsuri dintr-un singur tabel

Colegul tău vrea și scorul în care dreapta cântărește mai mult. Așezi ponderile lui sub ale tale. Tabelul dreptunghiular de numere obținut se numește *matrice*. Îi spunem \(W\). Ca să se vadă cu ce coloană se potrivește fiecare intrare, scrii acum vectorul vertical.

\[
Wx=
\begin{pmatrix}1&0{,}5\\0{,}5&1\end{pmatrix}
\begin{pmatrix}1\\1\end{pmatrix}
=\begin{pmatrix}1\cdot1+0{,}5\cdot1\\0{,}5\cdot1+1\cdot1\end{pmatrix}
=\begin{pmatrix}1{,}5\\1{,}5\end{pmatrix}.
\]

De aici vine regula „rând ori coloană”. Fiecare rând este o întrebare completă despre aceleași intrări. Numărul de coloane ale lui \(W\) trebuie să fie egal cu numărul de coordonate pe care le primește. Numărul de rânduri îți spune câte rezultate vei primi. Elementul \(W_{ij}\) leagă intrarea \(j\) de rezultatul \(i\). Dacă le încurci, aici matricea rămâne identică prin schimbarea rândurilor cu coloanele. Mai târziu vom întâlni un caz în care chiar se vede diferența.

Poți pune mai multe probe una lângă alta. Prima coloană de mai jos este proba noastră, a doua are aprins numai becul din stânga. Aplici exact aceeași operație fiecărei coloane. Așa ajungi la înmulțirea a două matrice.

\[
\begin{pmatrix}1&0{,}5\\0{,}5&1\end{pmatrix}
\begin{pmatrix}1&1\\1&0\end{pmatrix}
=\begin{pmatrix}1{,}5&1\\1{,}5&0{,}5\end{pmatrix}.
\]

Citește rezultatul pe verticală. Poți recupera răspunsul fiecărei probe fără să o amesteci cu vecina. Mai târziu vom dori exact opusul, anume ca un cuvânt să primească informație de la vecini. Atunci va trebui să stabilim explicit care numere controlează amestecul.

## 4. Din ce e făcut un neuron

### 4.1. Unde trasezi granița

Vrei să alegi între două categorii, de exemplu „semnal absent” și „semnal prezent”. Aceasta este o problemă de *clasificare*. Pentru început iei suma becurilor și scazi \(1{,}5\), valoarea aflată la jumătate între cel mai mare total negativ ca etichetă și singurul total pozitiv ca etichetă. Numești rezultatul \(z\). Alegi categoria pozitivă când \(z\geq0\).

\[
z=w\cdot x+b=x_1+x_2-1{,}5.
\]

În colțul nostru ai \(z=0{,}5\). Cu un singur bec aprins ai \(-0{,}5\), iar cu ambele stinse ai \(-1{,}5\). Ca să desenezi granița, întreabă unde se anulează scorul. Izolezi \(x_2\) și obții dreapta \(x_2=1{,}5-x_1\). Deasupra ei e suficientă lumină pentru decizia pozitivă.

```svg
<svg viewBox="0 0 640 285" role="img" aria-label="Granița porții ȘI taie laturile de sus și din dreapta la jumătate">
<path class="ajutor" d="M130 42V242H330V42Z"/>
<path class="linie2" d="M230 42L330 142"/>
<circle class="plin" cx="130" cy="242" r="6"/>
<circle class="plin" cx="130" cy="42" r="6"/>
<circle class="plin" cx="330" cy="242" r="6"/>
<circle class="plin2" cx="330" cy="42" r="6"/>
<text class="centru" x="130" y="270">0</text>
<text class="centru" x="95" y="247">0</text>
<text class="centru" x="230.0" y="270">0,5</text>
<text class="centru" x="95" y="147.0">0,5</text>
<text class="centru" x="330" y="270">1</text>
<text class="centru" x="95" y="47">1</text>
<text class="centru" x="130" y="23">x₂</text>
<text class="centru" x="372" y="248">x₁</text>
<text class="centru" x="484" y="50">Doar (1; 1) trece.</text>
<text class="centru" x="484" y="148">x₁ + x₂ = 1,5</text>
</svg>
```

Dacă mărești \(b\) la \(-1\), punctele cu un singur bec ajung exact pe linie. Convenția aleasă le declară pozitive. Observi acum de ce merită să scrii ce faci la egalitate. În schimb, dacă înmulțești toate ponderile și termenul liber cu același număr pozitiv, semnul rămâne același. Poți păstra toate deciziile și schimba mult mărimea scorurilor.

### 4.2. O trecere lină între răspunsuri

Dacă ieșirea sare direct de la zero la unu, o mică ajustare a unui șurub poate lăsa răspunsul complet neschimbat. Ai vrea să vezi dacă te apropii măcar de graniță. Caută o funcție care să transforme scorul în probabilitate \(p\) între zero și unu, cu mijlocul la scor zero.

Începe cu raportul dintre șansa unui „da” și cea a unui „nu”, adică \(p/(1-p)\). La șanse egale raportul este \(1\). Vrei ca fiecare unitate adăugată la scor să înmulțească raportul cu același factor. După două unități ai factorul la pătrat. După o jumătate de unitate ai rădăcina lui, fiindcă două asemenea deplasări trebuie să dea o unitate întreagă. Tocmai ai descris o putere cu exponent variabil.

Alegem drept factor numărul \(e\). Îl poți construi împărțind o creștere în \(m\) pași, la fiecare pas adăugând a \(m\)-a parte din valoarea curentă. Pornind din \(1\) ajungi la \((1+1/m)^m\). Când mărești fără limită numărul de pași, rezultatul se apropie de \(e\approx2{,}718282\). Acceptăm aici existența acestei limite. Avantajul alegerii se va vedea când calculăm pante.

Pui raportul egal cu \(e^z\). Înmulțești cu \(1-p\), aduci termenii cu \(p\) împreună și împarți.

\[
p=e^z(1-p),\qquad p(1+e^z)=e^z,\qquad
\boxed{p=\sigma(z)=\frac{1}{1+e^{-z}}}.
\]

Funcția se numește *sigmoidă logistică*. Litera grecească \(\sigma\) este numele ei scurt. Pentru proba de pe masă ai \(e^{-0{,}5}\approx0{,}606531\), deci \(p\approx1/1{,}606531\approx0{,}622459\). Decizia la pragul \(0{,}5\) rămâne aceeași. Cum am ales noi coeficienții, ar fi prematur să susținem că dintre toate probele cu acest scor chiar acea fracție e pozitivă. Ai verifica asta numărând reușitele pe probe noi cu predicții asemănătoare.

Schimbă întâi numai termenul liber din \(-1{,}5\) în \(-1\), apoi readu-l și dublează toate cele trei reglaje ca să urmărești separat granița și probabilitatea.

[[DEMO:neuron]]

### 4.3. Ce câștigi când legi mai multe asemenea piese

O piesă care calculează o sumă ponderată, adaugă un termen liber și aplică o funcție rezultatului se numește *neuron artificial*. Ultima funcție se numește *activare*. Pentru piesele din interior alegem o funcție mai simplă, numită ReLU. Dacă scorul este negativ îl oprește la zero. Dacă e pozitiv îl lasă să treacă întreg.

\[
R(z)=\max(0,z).
\]

```svg
<svg viewBox="0 0 640 244" role="img" aria-label="Aceleași axe pentru sigmoida netedă și rampa cu un colț în origine">
<text class="centru" x="160" y="23">Sigmoidă</text>
<path class="ajutor" d="M30 198h260M160 40V206"/>
<text class="centru" x="40" y="228">-2</text>
<text class="centru" x="160" y="228">0</text>
<text class="centru" x="280" y="228">2</text>
<path class="ajutor punctat" d="M40 128h240"/>
<text class="centru" x="19" y="133">1</text>
<path class="linie" d="M40,189.66L43,189.28L46,188.89L49,188.49L52,188.07L55,187.64L58,187.19L61,186.72L64,186.24L67,185.74L70,185.23L73,184.70L76,184.15L79,183.59L82,183.01L85,182.41L88,181.80L91,181.17L94,180.52L97,179.85L100,179.17L103,178.48L106,177.77L109,177.04L112,176.30L115,175.54L118,174.77L121,173.99L124,173.20L127,172.39L130,171.57L133,170.74L136,169.91L139,169.06L142,168.21L145,167.35L148,166.49L151,165.62L154,164.75L157,163.87L160,163.00L163,162.13L166,161.25L169,160.38L172,159.51L175,158.65L178,157.79L181,156.94L184,156.09L187,155.26L190,154.43L193,153.61L196,152.80L199,152.01L202,151.23L205,150.46L208,149.70L211,148.96L214,148.23L217,147.52L220,146.83L223,146.15L226,145.48L229,144.83L232,144.20L235,143.59L238,142.99L241,142.41L244,141.85L247,141.30L250,140.77L253,140.26L256,139.76L259,139.28L262,138.81L265,138.36L268,137.93L271,137.51L274,137.11L277,136.72L280,136.34"/>
<text class="centru" x="480" y="23">ReLU</text>
<path class="ajutor" d="M350 198h260M480 40V206"/>
<text class="centru" x="360" y="228">-2</text>
<text class="centru" x="480" y="228">0</text>
<text class="centru" x="600" y="228">2</text>
<path class="ajutor punctat" d="M360 128h240"/>
<text class="centru" x="339" y="133">1</text>
<path class="linie2" d="M360,198.00L363,198.00L366,198.00L369,198.00L372,198.00L375,198.00L378,198.00L381,198.00L384,198.00L387,198.00L390,198.00L393,198.00L396,198.00L399,198.00L402,198.00L405,198.00L408,198.00L411,198.00L414,198.00L417,198.00L420,198.00L423,198.00L426,198.00L429,198.00L432,198.00L435,198.00L438,198.00L441,198.00L444,198.00L447,198.00L450,198.00L453,198.00L456,198.00L459,198.00L462,198.00L465,198.00L468,198.00L471,198.00L474,198.00L477,198.00L480,198.00L483,194.50L486,191.00L489,187.50L492,184.00L495,180.50L498,177.00L501,173.50L504,170.00L507,166.50L510,163.00L513,159.50L516,156.00L519,152.50L522,149.00L525,145.50L528,142.00L531,138.50L534,135.00L537,131.50L540,128.00L543,124.50L546,121.00L549,117.50L552,114.00L555,110.50L558,107.00L561,103.50L564,100.00L567,96.50L570,93.00L573,89.50L576,86.00L579,82.50L582,79.00L585,75.50L588,72.00L591,68.50L594,65.00L597,61.50L600,58.00"/>
</svg>
```

De ce să introduci această frângere? Imaginează-ți două piese succesive care fac doar calcule de forma dreptei. Prima dă \(u=ax+b\), a doua dă \(v=cu+d\). Înlocuiești și găsești \(v=(ca)x+(cb+d)\). Ai tot o dreaptă, indiferent cum reglezi piesele. Același argument merge cu matrice, fiindcă înmulțirea se distribuie peste adunare.

Cu ReLU poți deja desena o rampă cu un plafon. Scrie \(R(s)-R(s-1)\) pentru un semnal \(s\). Sub zero ambele sunt stinse. Între zero și unu trece numai primul termen. De la unu în sus scazi \(s-1\) din \(s\) și rămâne \(1\). Ai construit din două coturi o comportare pe care nicio dreaptă unică nu o poate avea. Acesta e motivul pentru care merită să păstrezi și etape intermediare.

## 5. Cum dai șanse mai multor cuvinte

### 5.1. De la rapoarte la softmax

Întoarce-te pentru un moment la jurnal. Poți folosi câte o ieșire pentru fiecare cuvânt permis. Presupune că ai ajuns la scorurile \(s=(2;1;0{,}1)\), în ordinea „cub”, „cilindru”, „obstacol”. Le vom fabrica mai târziu din cuvintele de la intrare. Deocamdată vrem să construim piesa în care vor intra.

Finalurile se exclud la aceeași poziție. Dacă ai aplica sigmoida separat, toate cele trei scoruri pozitive ar primi fiecare mai mult de jumătate. Suma ar depăși întregul. Ai putea împărți scorurile la suma lor, dar ce faci când un scor e negativ? Și de ce s-ar schimba șansele dacă toți candidații ar primi același bonus?

Cere ca raportul șanselor pentru candidații \(i\) și \(j\) să depindă doar de diferența scorurilor. Păstrezi regula multiplicativă de la sigmoidă. Rezultă

\[
\frac{p_i}{p_j}=e^{s_i-s_j}=\frac{e^{s_i}}{e^{s_j}}.
\]

Prin înmulțire în cruce vezi că toate fracțiile \(p_i/e^{s_i}\) au aceeași valoare, să-i spunem \(C\). Atunci \(p_i=C e^{s_i}\). Adunate, probabilitățile trebuie să dea \(1\), deci \(C\sum_j e^{s_j}=1\). Ai dedus funcția numită *softmax* din condițiile pe care le-ai ales.

\[
\boxed{p_i=\frac{e^{s_i}}{\sum_j e^{s_j}}}.
\]

| Candidat | Scor | După ridicarea la putere | După împărțire |
|---|---:|---:|---:|
| cub | 2 | 7,389056 | 0,659001 |
| cilindru | 1 | 2,718282 | 0,242433 |
| obstacol | 0,1 | 1,105171 | 0,098566 |

Numitorul e aproximativ \(11{,}212509\). Pentru „cub” ai \(7{,}389056/11{,}212509\approx0{,}659001\). Păstrăm în calcule cifrele complete și rotunjim la afișare. Dacă scazi scorul maxim din toate scorurile, fiecare putere se împarte la același factor, care se simplifică. Obții aceleași șanse, iar cel mai mare număr ridicat astfel la putere dă \(1\). Este util într-un calculator cu spațiu limitat pentru scrierea numerelor mari.

Încearcă întâi scorurile date la temperatura \(1\), apoi adaugă aceeași cantitate tuturor scorurilor și compară probabilitățile.

[[DEMO:softmax]]

Pentru numai două categorii poți scădea din ambele scorul categoriei negative. Rămân \(z\) și \(0\). Prima șansă devine \(e^z/(e^z+1)\), exact sigmoida. Astfel vei putea antrena cu aceeași idee și detectorul, și autorul de jurnale.

### 5.2. Cum notezi un răspuns dat cu prea multă încredere

În caiet colegul a scris „cub”. Dacă ai păstra numai cuvântul câștigător, ai pierde diferența dintre o victorie la limită și una aproape sigură. Vrei să premiezi probabilitatea acordată răspunsului observat. Mai mult, când calculezi șansa unei succesiuni de răspunsuri, ai nevoie de un produs.

De ce produs? Din toate jurnalele, o fracție începe cu primul fragment. Din grupul rămas, o altă fracție continuă cu următorul. Ca să afli ce parte din total le are pe amândouă, înmulțești fracțiile. A doua se referă deja la grupul restrâns. De aceea argumentul merge și atunci când cuvintele depind unele de altele.

Ai vrea însă să aduni costurile pe poziții. Cauți o funcție care transformă produsele în sume. Întreabă „la ce putere trebuie să ridic \(e\) pentru a obține \(u\)?”. Răspunsul se notează \(\ln u\) și se numește *logaritm natural*. Dacă \(u=e^a\) și \(v=e^b\), atunci \(uv=e^{a+b}\), deci \(\ln(uv)=\ln u+\ln v\). Tocmai asta căutai.

Pentru o probabilitate sub unu exponentul e negativ. Schimbi semnul pentru a obține un cost pozitiv care scade când șansa răspunsului bun crește. La probabilitate unu costul e zero. Pe măsură ce te apropii de zero, costul crește fără limită. Pentru „cub” primești \(-\ln(0{,}659001\ldots)\approx0{,}417030\). Dacă în caiet scria „obstacol”, aceleași predicții te costau \(2{,}317030\) după rotunjire.

Numește \(q_i\) fracția de răspunsuri de referință din categoria \(i\) pentru același început. Din fiecare grup primești de atâtea ori costul lui. Împărțind suma la numărul de exemple obții media ponderată numită *entropie încrucișată*.

\[
\boxed{L=-\sum_i q_i\ln p_i}.
\]

La singurul nostru rând, \(q=(1;0;0)\), deci rămâne doar termenul pentru „cub”. La detector, dacă \(y\) indică prezența, absența are indicatorul \(1-y\). Înlocuind cele două șanse obții

\[
L=-y\ln p-(1-y)\ln(1-p).
\]

Nu ai nevoie să presupui că exemplul observat era singurul final posibil. Dacă pentru același început întâlnești și alte finaluri, fiecare își va cere partea prin propriul termen. Vom vedea din pantă de ce predicția care se potrivește frecvențelor echilibrează aceste cereri.

## 6. Cum afli încotro să rotești un reglaj

### 6.1. O pantă pe care o poți măsura

Pentru a face vizibilă mișcarea unui singur parametru, imaginează-ți că pe banc ai izolat un reglaj \(w\). La proba de calibrare i se cere să reproducă valoarea \(3\) pentru o intrare unitară, fără termen liber. Cu pătratul greșelii din prima noastră încercare ai \(L(w)=(w-3)^2\). Este un exercițiu de calibrare separat. Vom transfera metoda la toate șuruburile detectorului.

Pornești din \(w=0\), unde costul e \(9\). Miști butonul cu o cantitate nenulă \(h\) și împarți schimbarea costului la deplasare. E panta drumului drept dintre cele două puncte de pe curbă.

\[
\frac{L(w+h)-L(w)}{h}
=\frac{(w-3)^2+2(w-3)h+h^2-(w-3)^2}{h}
=2(w-3)+h.
\]

Pe măsură ce micșorezi deplasarea spre zero, rezultatul se apropie de \(2(w-3)\). Această pantă locală se numește *derivată*, scrisă \(L'(w)\). Ai simplificat mai întâi cu \(h\) cât încă era nenul. Abia apoi ai luat limita. În [Derivate, integrale și ecuații diferențiale](calcul.html) poți urmări aceeași idee pornind de la mișcare.

```svg
<svg viewBox="0 0 640 280" role="img" aria-label="Parabola pierderii, tangenta la zero și prima deplasare spre minim">
<path class="ajutor" d="M80 28V240H580"/>
<path class="linie" d="M80,60.00L86,68.89L92,77.55L98,85.99L104,94.20L110,102.19L116,109.95L122,117.49L128,124.80L134,131.89L140,138.75L146,145.39L152,151.80L158,157.99L164,163.95L170,169.69L176,175.20L182,180.49L188,185.55L194,190.39L200,195.00L206,199.39L212,203.55L218,207.49L224,211.20L230,214.69L236,217.95L242,220.99L248,223.80L254,226.39L260,228.75L266,230.89L272,232.80L278,234.49L284,235.95L290,237.19L296,238.20L302,238.99L308,239.55L314,239.89L320,240.00L326,239.89L332,239.55L338,238.99L344,238.20L350,237.19L356,235.95L362,234.49L368,232.80L374,230.89L380,228.75L386,226.39L392,223.80L398,220.99L404,217.95L410,214.69L416,211.20L422,207.49L428,203.55L434,199.39L440,195.00L446,190.39L452,185.55L458,180.49L464,175.20L470,169.69L476,163.95L482,157.99L488,151.80L494,145.39L500,138.75L506,131.89L512,124.80L518,117.49L524,109.95L530,102.19L536,94.20L542,85.99L548,77.55L554,68.89L560,60.00"/>
<path class="linie2 punctat" d="M80 60L200 240"/>
<circle class="plin" cx="80" cy="60" r="6"/>
<text class="centru" x="80" y="266">0</text>
<circle class="plin" cx="128.0" cy="124.8" r="6"/>
<text class="centru" x="128.0" y="266">0,6</text>
<circle class="plin" cx="320" cy="240" r="6"/>
<text class="centru" x="320" y="266">3</text>
<circle class="plin" cx="560" cy="60" r="6"/>
<text class="centru" x="560" y="266">6</text>
<text class="centru" x="55" y="66">9</text>
<text class="centru" x="80" y="20">cost</text>
<text class="centru" x="320" y="66">Panta la plecare este −6.</text>
<text class="centru" x="602" y="245">w</text>
</svg>
```

În punctul de plecare panta e \(-6\). Când crești puțin \(w\), pierderea scade. Dacă ai fi dincolo de \(3\), semnul s-ar inversa. O regulă care ține cont de ambele situații este să scazi din poziția actuală o fracție pozitivă din pantă. Numești fracția \(\eta\), litera grecească eta, sau *rata de învățare*.

\[
\boxed{w_{\text{nou}}=w-\eta L'(w)}.
\]

Cu \(\eta=0{,}1\) faci \(0-0{,}1\cdot(-6)=0{,}6\). Panta devine \(2(0{,}6-3)=-4{,}8\). Următoarea poziție este \(0{,}6+0{,}48=1{,}08\).

| Pas | Reglaj | Pierdere | Pantă |
|---:|---:|---:|---:|
| 0 | 0 | 9 | −6 |
| 1 | 0,6 | 5,76 | −4,8 |
| 2 | 1,08 | 3,6864 | −3,84 |
| 3 | 1,464 | 2,359296 | −3,072 |

Poți prevedea exact ce se va întâmpla. Scazi \(3\) din ambele părți ale regulii și scoți factor comun.

\[
w_{\text{nou}}-3=(1-2\eta)(w-3).
\]

Distanța până la țintă se micșorează când \(-1<1-2\eta<1\), adică \(0<\eta<1\). Cu \(0{,}5\) ajungi direct la țintă. Între \(0{,}5\) și \(1\) sari peste ea, dar te apropii. La \(1\) alternezi între \(0\) și \(6\). Peste \(1\) te îndepărtezi dacă ai pornit în afara minimului. Pragurile acestea aparțin parabolei noastre. Schimbă scara pierderii și vei schimba și pragurile.

Pornește din zero cu pasul \(0{,}1\), apoi încearcă \(0{,}5\), \(1\) și o valoare peste \(1\), urmărind distanța până la fundul curbei.

[[DEMO:gradient]]

### 6.2. Toate reglajele deodată

Când costul depinde de mai multe numere, poți mișca unul ținându-le pe celelalte fixe. Panta astfel găsită este o *derivată parțială*. Scrii \(\partial L/\partial w_j\) pentru panta față de reglajul \(j\). Lista acestor pante în ordinea reglajelor este *gradientul*, notat \(\nabla L\).

De ce merge să scazi întreaga listă? Pentru mișcări mici, schimbarea costului este aproximativ suma contribuțiilor „pantă ori deplasare”. Poți să te gândești că miști reglajele pe rând. La fiecare mișcare înlocuiești panta actuală cu cea de la plecare. Dacă pantele se schimbă lin, eroarea devine mică în comparație cu deplasarea totală. Omitem demonstrația generală a acestei aproximări.

Notează pantele cu \(g_j\) și mișcările cu \(\Delta w_j\). Dacă alegi \(\Delta w_j=-\eta g_j\), obții

\[
\Delta L\approx\sum_j g_j\Delta w_j=-\eta\sum_j g_j^2.
\]

Ai o valoare negativă câtă vreme măcar o pantă este nenulă și rata este pozitivă. Aceasta este explicația locală a *coborârii pe gradient*. Aproximarea îți spune și de ce o deplasare prea mare poate strica totul. La un colț al lui ReLU panta obișnuită nici nu există. Pentru calculele noastre alegem acolo valoarea zero și precizăm convenția.

### 6.3. Cum trece panta printr-un lanț

Dacă miști \(x\) puțin și rezultatul intermediar \(u\) se schimbă de câteva ori mai mult, iar următoarea piesă amplifică iar schimbarea, factorii se înmulțesc. Pentru diferențe nenule poți simplifica direct

\[
\frac{\Delta L}{\Delta x}
=\frac{\Delta L}{\Delta u}\frac{\Delta u}{\Delta x}.
\]

La limită obții regula lanțului, \(dL/dx=(dL/du)(du/dx)\). Când aceeași valoare merge pe două drumuri, modificarea finală primește câte o contribuție de pe fiecare. Le aduni, așa cum ai adunat contribuțiile reglajelor. Vom folosi ambele reguli chiar în următorul calcul.

Mai ai nevoie de panta exponențialei. Din definiția prin creșteri mici rezultă \(e^h=1+h+\) termeni care, împărțiți la \(h\), tind la zero. Poți vedea începutul dezvoltând \((1+h/m)^m\). Alegi termenul \(h/m\) dintr-un singur factor în \(m\) moduri, deci obții exact \(h\). Ceilalți termeni neconstanți conțin cel puțin \(h^2\). Omitem justificarea trecerii la limită pentru întreaga sumă. Astfel

\[
\frac{e^{z+h}-e^z}{h}=e^z\frac{e^h-1}{h}\longrightarrow e^z.
\]

Din \(u=e^{\ln u}\) și regula lanțului ai \(1=u(\ln u)'\), deci panta logaritmului este \(1/u\). Pentru a le pune la lucru, notează suma puterilor din softmax cu \(S\). Cum \(\ln p_i=s_i-\ln S\) și ponderile \(q_i\) însumează unu, costul devine

\[
L=\ln S-\sum_i q_i s_i.
\]

Miști numai scorul \(s_j\). Din sumă se schimbă numai puterea lui, cu panta \(e^{s_j}\). Din ultimul termen rămâne panta \(-q_j\). Obții

\[
\boxed{\frac{\partial L}{\partial s_j}=\frac{e^{s_j}}S-q_j=p_j-q_j}.
\]

Pentru jurnal ai \((-0{,}340999;0{,}242433;0{,}098566)\) după rotunjire. Scăzând pantele, ridici scorul lui „cub” și le cobori pe celelalte. Dacă predicțiile coincid cu fracțiile observate, toate pantele față de scoruri se anulează. Pentru detector variezi numai scorul pozitiv, iar celălalt rămâne zero. Îți ajunge deci un singur număr, \(p-y\).

## 7. Desfaci întreaga rețea, șurub cu șurub

### 7.1. Drumul înainte

Pune pe tablă citirile \(x=(1;1)\) și eticheta \(y=1\). Adună piesele de până acum. Două intrări alimentează doi neuroni intermediari, iar ieșirile lor alimentează un neuron final. Un grup de piese aflate la aceeași etapă formează un *strat*. Stratul intermediar se mai numește ascuns, fiindcă nu ai în tabel răspunsuri de referință pentru el. Întreaga construcție este o rețea neuronală cu structura \(2\!-\!2\!-\!1\).

```svg
<svg viewBox="0 0 640 255" role="img" aria-label="Patru legături spre cei doi neuroni ascunși și două spre ieșire">
<text class="centru" x="90" y="26">Intrări</text>
<text class="centru" x="300" y="26">Strat ascuns</text>
<text class="centru" x="535" y="26">Ieșire</text>
<path class="linie" d="M90 90L300 90"/>
<path class="linie" d="M90 90L300 210"/>
<path class="linie2" d="M300 90L535 150"/>
<path class="linie" d="M90 210L300 90"/>
<path class="linie" d="M90 210L300 210"/>
<path class="linie2" d="M300 210L535 150"/>
<circle class="fond" cx="90" cy="90" r="29"/>
<circle class="linie" cx="90" cy="90" r="29"/>
<text class="centru" x="90" y="95">x₁</text>
<circle class="fond" cx="90" cy="210" r="29"/>
<circle class="linie" cx="90" cy="210" r="29"/>
<text class="centru" x="90" y="215">x₂</text>
<circle class="fond" cx="300" cy="90" r="29"/>
<circle class="linie" cx="300" cy="90" r="29"/>
<text class="centru" x="300" y="95">h₁</text>
<circle class="fond" cx="300" cy="210" r="29"/>
<circle class="linie" cx="300" cy="210" r="29"/>
<text class="centru" x="300" y="215">h₂</text>
<circle class="fond" cx="535" cy="150" r="29"/>
<circle class="linie" cx="535" cy="150" r="29"/>
<text class="centru" x="535" y="155">p</text>
<text class="centru" x="416" y="100">× 1</text>
<text class="centru" x="416" y="210">× (−1)</text>
</svg>
```

Reiei matricea \(W\) din atelier. Fiecare neuron intermediar primește propriul termen liber \(b_i=-0{,}5\). Numești sumele înainte de activare \(a_i\), iar valorile după ReLU \(h_i\). Neuronul final folosește ponderile \(v_1=1\), \(v_2=-1\) și termenul liber \(c=0\). Am ales intenționat două voturi opuse la ieșire, ca să vezi cum același răspuns corect poate cere schimbări diferite în interior.

\[
\begin{aligned}
a_1&=1\cdot1+0{,}5\cdot1-0{,}5=1, & h_1&=R(1)=1,\\
a_2&=0{,}5\cdot1+1\cdot1-0{,}5=1, & h_2&=R(1)=1,\\
z&=v_1h_1+v_2h_2+c=1-1+0=0, & p&=\sigma(0)=0{,}5.
\end{aligned}
\]

La ieșire ai egalitate. Eticheta e pozitivă, deci costul este \(L=-\ln(0{,}5)=\ln2\approx0{,}693147\). Scrie lângă fiecare piesă ce valoare a trecut pe acolo. La întoarcere vei avea nevoie de numerele de la această trecere. Dacă între timp le înlocuiești cu altele, riști să calculezi pante pentru alt aparat.

### 7.2. Drumul înapoi

Începi cu întrebarea „cât mă costă să cresc puțin scorul final?”. Tocmai am dedus răspunsul. Folosești litera \(\delta\) pentru panta costului față de scor.

\[
\delta=\frac{\partial L}{\partial z}=p-y=0{,}5-1=-0{,}5.
\]

Poți verifica și prin sigmoidă. Din \(\ln p-\ln(1-p)=z\), derivând față de \(z\), obții \(p'/p+p'/(1-p)=1\). Aduni fracțiile și găsești \(p'=p(1-p)\). Aici panta este \(0{,}25\). Panta lui \(-\ln p\) față de \(p\) este \(-1/p=-2\). Produsul \(-2\cdot0{,}25=-0{,}5\) confirmă rezultatul.

Acum te uiți la linia \(z=v_1h_1+v_2h_2+c\). Dacă miști numai \(v_1\) cu o cantitate mică, scorul se mișcă de \(h_1\) ori acea cantitate. Dacă miști \(c\), întreaga modificare trece direct. Regula lanțului dă toate pantele ultimului strat.

\[
\frac{\partial L}{\partial v_1}=\delta h_1=-0{,}5,\quad
\frac{\partial L}{\partial v_2}=\delta h_2=-0{,}5,\quad
\frac{\partial L}{\partial c}=\delta=-0{,}5.
\]

Schimbă întrebarea. Ce s-ar întâmpla dacă ai crește puțin valoarea primită pe fiecare fir, păstrând ponderile fixe? Prima valoare este înmulțită cu \(1\), cealaltă cu \(-1\). De aici apare diferența de semn.

\[
\frac{\partial L}{\partial h_1}=\delta v_1=-0{,}5,\qquad
\frac{\partial L}{\partial h_2}=\delta v_2=+0{,}5.
\]

Ambele sume \(a_i\) sunt pozitive. Pe această parte a rampei, o creștere a intrării trece neschimbată, deci \(R'(a_i)=1\). Pantele față de \(a_i\), pe care le numim \(\delta_i\), sunt \(\delta_1=-0{,}5\) și \(\delta_2=0{,}5\). Dacă una dintre sume ar fi fost strict negativă, o mișcare suficient de mică ar fi lăsat ieșirea la zero. Toate ponderile care duc în acea piesă ar fi primit pantă zero de la acest exemplu.

Pentru primul strat refaci argumentul cu firul. În \(a_i\), ponderea \(W_{ij}\) înmulțește tocmai \(x_j\). Termenul liber intră singur. Rezultă

\[
\frac{\partial L}{\partial W_{ij}}=\delta_i x_j,\qquad
\frac{\partial L}{\partial b_i}=\delta_i.
\]

Iată toate înmulțirile rămase, în aceeași ordine ca pe tablă.

\[
\nabla_W L=
\begin{pmatrix}
-0{,}5\cdot1&-0{,}5\cdot1\\
0{,}5\cdot1&0{,}5\cdot1
\end{pmatrix},\qquad
\nabla_b L=\begin{pmatrix}-0{,}5\\0{,}5\end{pmatrix}.
\]

Poți merge chiar până la becuri. Fiecare intrare influențează ambele sume. Tratând citirile ca numere continue pentru acest calcul, aduni cele două drumuri ale fiecărei intrări.

\[
\begin{aligned}
\partial L/\partial x_1&=(-0{,}5)\cdot1+0{,}5\cdot0{,}5=-0{,}25,\\
\partial L/\partial x_2&=(-0{,}5)\cdot0{,}5+0{,}5\cdot1=0{,}25.
\end{aligned}
\]

Nu ai voie să schimbi imaginea din caiet ca să iei o notă mai bună. Aceste pante îți spun însă ce ai transmite unei etape reglabile aflate înaintea rețelei. Pragul brusc care a produs becurile ar opri acest drum aproape peste tot. Dacă vrei să antrenezi și acea etapă împreună cu detectorul, poți păstra valorile continue ale contrastului.

Parcurgerea în sens invers, cu refolosirea pantelor deja calculate, se numește *retropropagare*. Ai calculat o singură dată \(\delta\) și ai folosit-o pe toate ramurile care se întâlnesc la ieșire. Tocmai această economie îți permite să eviți câte o nouă trecere înainte pentru fiecare reglaj.

### 7.3. Schimbi totul simultan și măsori din nou

Ai patru ponderi în matrice, două constante intermediare, două ponderi finale și o constantă la ieșire. În total \(4+2+2+1=9\) parametri. Aplici fiecăruia regula „vechi minus \(0{,}1\) ori pantă”. De exemplu, \(W_{12}\) devine \(0{,}5-0{,}1(-0{,}5)=0{,}55\). Pentru \(W_{21}\) scazi în loc să aduni.

| Parametru | Vechi | Pantă | Nou |
|---|---:|---:|---:|
| \(W_{11}\) | 1 | −0,5 | 1,05 |
| \(W_{12}\) | 0,5 | −0,5 | 0,55 |
| \(W_{21}\) | 0,5 | 0,5 | 0,45 |
| \(W_{22}\) | 1 | 0,5 | 0,95 |
| \(b_1\) | −0,5 | −0,5 | −0,45 |
| \(b_2\) | −0,5 | 0,5 | −0,55 |
| \(v_1\) | 1 | −0,5 | 1,05 |
| \(v_2\) | −1 | −0,5 | −0,95 |
| \(c\) | 0 | −0,5 | 0,05 |

Acum ai voie să refaci predicția. Verifică mai ales a doua sumă. Ponderea negativă de la ieșire a devenit mai puțin negativă și semnalul pe care îl scade s-a micșorat.

\[
\begin{aligned}
h_1&=R(1{,}05+0{,}55-0{,}45)=1{,}15,\\
h_2&=R(0{,}45+0{,}95-0{,}55)=0{,}85,\\
z&=1{,}05\cdot1{,}15-0{,}95\cdot0{,}85+0{,}05\\
 &=1{,}2075-0{,}8075+0{,}05=0{,}45.
\end{aligned}
\]

\[
\boxed{p_{\text{nou}}\approx0{,}610639,\qquad L_{\text{nou}}\approx0{,}493249}.
\]

Ai redus costul pe acest rând. Ca să vezi cât de restrânsă e concluzia, pune ambele becuri pe zero. Ambele rampe se sting, însă constanta finală este acum \(0{,}05\). Probabilitatea devine aproximativ \(0{,}512497\). Ai trecut de prag chiar pentru proba care ar trebui respinsă fără ezitare. Acesta e un motiv bun să deschizi caietul și la celelalte pagini.

## 8. Cum înveți din mai multe probe fără să memorezi decorul

### 8.1. Cine mai are dreptul la vot

Întoarce-te la parametrii de dinaintea actualizării. Ia împreună proba noastră și proba cu ambele becuri stinse. La prima, panta față de \(c\) era \(-0{,}5\). La cealaltă, ambele rampe sunt zero și \(p=0{,}5\), dar \(y=0\). Panta e \(+0{,}5\). Dacă acorzi aceeași greutate ambelor probe, media pantelor este zero. Constanta nu se mișcă. În schimb, pentru \(v_1\) a doua probă contribuie cu \(0{,}5\cdot0=0\). Media devine \((-0{,}5+0)/2=-0{,}25\). Poți crește ponderea de pe firul util fără să ridici toate scorurile.

Un asemenea grup folosit la o singură corecție poartă numele de *mini-batch*, adică lot mic. Notează cu \(B\) numărul de rânduri din grup și cu \(\theta\) lista tuturor parametrilor. Panta mediei este media pantelor, fiindcă poți repartiza diferența dintre două sume termen cu termen și apoi împărți la aceeași deplasare.

\[
g=\nabla_\theta\left(\frac1B\sum_{i=1}^{B}L_i\right)
=\frac1B\sum_{i=1}^{B}\nabla_\theta L_i.
\]

Dacă alegi uniform la întâmplare exemplele, fiecare are aceeași șansă să contribuie. În medie, la parametri fixați, estimezi gradientul întregului caiet. O alegere particulară poate devia mult. Coborârea care folosește asemenea estimări aleatoare se numește *coborâre stocastică pe gradient*, prescurtat SGD. Poți folosi un singur rând sau un lot. O parcurgere completă a datelor de antrenare se numește *epocă*.

Încearcă să îți imaginezi că toate imaginile cu cub au fost făcute dimineața, iar toate celelalte seara. Dacă prezinți caietul în ordine, ai serii lungi de corecții cu același sens. Amestecarea rândurilor reduce această problemă. Totuși, chiar și bine amestecate, fotografiile conțin un indiciu periculos. Lumina dimineții prezice eticheta în caietul tău. Ce se va întâmpla când aduci un cub seara?

### 8.2. Păstrezi o parte din mișcarea trecută

Să urmărim numai parametrul \(c\). Pentru a compara regulile în aceleași condiții, le dăm ca semnale de probă cele două pante deja măsurate, \(-0{,}5\) și \(+0{,}5\). În antrenarea obișnuită ai recalcula a doua pantă după prima schimbare. Aici redăm o înregistrare fixă.

În metoda numită *momentum* păstrezi o parte \(\beta\) din direcția precedentă și adaugi contribuția curentă. Alegem convenția cu medie ponderată, astfel încât două semnale identice cu valoarea deja memorată să păstreze acea valoare. De aici vin coeficienții a căror sumă este unu. Cu \(m_0=0\) și \(t\) numărul pasului,

\[
m_t=\beta m_{t-1}+(1-\beta)g_t,\qquad
\theta_t=\theta_{t-1}-\eta m_t.
\]

Alegem \(\beta=0{,}8\). Prima medie este \(0{,}8\cdot0+0{,}2(-0{,}5)=-0{,}1\). A doua este \(0{,}8(-0{,}1)+0{,}2\cdot0{,}5=0{,}02\). La rata noastră, \(c\) pleacă din zero, ajunge la \(0{,}01\), apoi la \(0{,}008\). Inversarea semnalului a fost atenuată. Dacă direcția bună chiar s-a schimbat, aceeași memorie te poate întârzia.

### 8.3. Ce împarte Adam la ce

Un reglaj poate primi repetat pante mult mai mari decât altul. Ai putea raporta fiecare semnal la propria lui scară recentă. Ca să nu se anuleze semnele la estimarea scării, faci media pătratelor, apoi extragi rădăcina ca să revii la unitățile inițiale. Aceasta este ideea celei de-a doua memorii din [algoritmul Adam descris de Kingma și Ba](https://arxiv.org/abs/1412.6980).

Notează prima memorie cu \(m\), a doua cu \(u\). Ambele pleacă din zero. Pentru fiecare parametru separat scrii

\[
m_t=\beta_1m_{t-1}+(1-\beta_1)g_t,\qquad
u_t=\beta_2u_{t-1}+(1-\beta_2)g_t^2.
\]

La început valorile sunt trase spre zero. Desfă prima medie. Greutățile gradientelor sunt \(1-\beta,\ \beta(1-\beta),\ \beta^2(1-\beta)\) și așa mai departe. Dacă deschizi parantezele în sumă, termenii vecini se anulează și rămâne \(1-\beta^t\). Împărțind la această sumă refaci o medie cu greutăți totale egale cu unu.

\[
\hat m_t=\frac{m_t}{1-\beta_1^t},\qquad
\hat u_t=\frac{u_t}{1-\beta_2^t},\qquad
\theta_t=\theta_{t-1}-\eta\frac{\hat m_t}{\sqrt{\hat u_t}+\varepsilon}.
\]

Constanta pozitivă \(\varepsilon\) previne împărțirea la zero. Alegem pentru tablă \(\beta_1=0{,}8\), \(\beta_2=0{,}9\) și \(\varepsilon=0{,}01\). Sunt reglaje didactice. La primul pas ai \(m_1=-0{,}1\), \(u_1=0{,}1\cdot0{,}25=0{,}025\). După corecție obții \(-0{,}5\) și \(0{,}25\). Mișcarea este \(+0{,}05/0{,}51\approx0{,}098039\).

La pasul următor \(m_2=0{,}02\), iar \(u_2=0{,}9\cdot0{,}025+0{,}025=0{,}0475\). Împarți la \(0{,}36\), respectiv \(0{,}19\), și obții aproximativ \(0{,}055556\), respectiv exact \(0{,}25\). Acum \(c\) ajunge la aproximativ \(0{,}087146\). Aceeași rată scrisă în program a produs mișcări foarte diferite. Alegerea metodei și a ratei trebuie verificată împreună.

### 8.4. Examenul în altă sală

Vrei ca rețeaua să meargă pe o probă nouă. Capacitatea aceasta se numește *generalizare*. Când costul pe rândurile repetate scade, însă pe probe independente începe să crească, ai un semn de *supraadaptare*. Aparatul a prins inclusiv particularități care îl încurcă în afara caietului.

Împarte dinainte înregistrările pe sesiuni. Din grupul de antrenare calculezi corecțiile. Pe grupul de *validare* compari variantele, de pildă alegi când să te oprești. Păstrezi un ultim grup, cel de *test*, pentru evaluarea de după alegeri. Dacă te uiți la test după fiecare încercare și alegi în funcție de el, ai transformat și testul în validare.

De ce pe sesiuni? Două cadre vecine din aceeași filmare pot arăta aceeași zgârietură, același cablu și aceeași umbră. Separându-le la întâmplare poți măsura cât de bine recunoști acea filmare. Ca să afli dacă detectorul se descurcă pe alt teren, trebuie să îi dai și un teren pe care nu l-a văzut. Cele patru rânduri ale porții ȘI epuizează cazurile binare posibile. Ele nu pot ține loc de asemenea examen.

Poți influența și preferința pentru o soluție dintre mai multe care se potrivesc datelor. O asemenea constrângere se numește *regularizare*. De exemplu, adaugi la cost pătratele ponderilor alese pentru penalizare. Cu \(\lambda\) care stabilește puterea penalizării, scrii

\[
L_{\text{total}}=L_{\text{date}}+\frac{\lambda}{2}\sum_j w_j^2,\qquad
\frac{\partial L_{\text{total}}}{\partial w_j}=g_j+\lambda w_j.
\]

Factorul de la pătrat se simplifică cu jumătatea. Dacă \(\lambda=0{,}1\), pentru vechiul \(W_{11}=1\) ai \(-0{,}5+0{,}1=-0{,}4\). Cu pasul simplu de gradient ajungi la \(1{,}04\) în loc de \(1{,}05\). Prea multă penalizare te poate împiedica să înveți chiar semnalul util. Pentru problema cu lumina, o intervenție mai directă este să fotografiezi fiecare obiect și dimineața, și seara.

## 9. De unde au venit cele două becuri

### 9.1. Același detector plimbat prin fotografie

Deschide imaginea probei. Un pixel este o poziție din grila imaginii la care păstrezi o măsură a luminii sau mai multe componente de culoare. Pentru calcul alegem o singură măsură de luminozitate între zero și unu. În [Cum se face un pixel](pixeli.html) poți urmări etapele dinaintea acestei grile.

Decupezi o fâșie cu două rânduri identice. Coloanele întunecate și luminoase se succed astfel încât să vezi două urcări separate printr-o coborâre. Cauți un răspuns pozitiv acolo unde coloana dreaptă este mai luminoasă decât cea stângă. Scazi media stângă din media dreaptă. Pentru două rânduri asta îți dă automat coeficienții din micul tabel \(F\), numit *filtru*.

\[
I=\begin{pmatrix}0&1&0&1\\0&1&0&1\end{pmatrix},
\qquad F=\begin{pmatrix}-0{,}5&0{,}5\\-0{,}5&0{,}5\end{pmatrix}.
\]

```text
  coloane          prima fereastră     a doua      a treia
  0  1  0  1           0  1             1  0         0  1
  0  1  0  1           0  1             1  0         0  1
                        │                │            │
                        ▼                ▼            ▼
  contrast              1               −1            1
```

În prima fereastră ai \(-0{,}5\cdot0+0{,}5\cdot1-0{,}5\cdot0+0{,}5\cdot1=1\). În a doua se schimbă locurile și obții \(-1\). În a treia repeți primul calcul. Lași filtrul să înainteze cu o coloană și îl aplici numai acolo unde încape întreg. Pentru lățimea \(4\) și filtrul de lățime \(2\) ai \(4-2+1=3\) porniri, fiindcă o numeri și pe prima.

Dacă \(r\) și \(c\) sunt poziția de pornire, iar \(i,j\) sunt deplasările în fereastră, formula care repetă produsul scalar se scrie, cu indicii pornind din zero,

\[
A_{r,c}=\sum_{i=0}^{1}\sum_{j=0}^{1}F_{ij}I_{r+i,c+j}.
\]

În limbajul rețelelor, stratul se numește de *convoluție*. Strict matematic, operația de aici este corelație încrucișată. Convoluția propriu-zisă întoarce filtrul pe ambele axe înainte de aplicare. [Documentația Conv2d din PyTorch](https://docs.pytorch.org/docs/stable/generated/torch.nn.Conv2d.html) precizează convenția folosită de acel strat. Dacă întorci filtrul nostru, toate semnele contrastului se inversează.

### 9.2. De ce să refolosești aceleași ponderi

Aplici ReLU pe șirul \((1;-1;1)\) și obții \((1;0;1)\). În montajul nostru citești numai ferestrele de la capete și aprinzi un bec dacă valoarea trece de \(0{,}5\). Iată de unde vine \((1;1)\). Dacă adaugi aceeași luminozitate tuturor pixelilor fără să îi limitezi la un plafon, contrastul rămâne identic. Coeficienții filtrului însumează zero. Dacă deplasezi însă dungile cu o coloană, alegerea ferestrelor fixe te poate încurca.

În loc să decizi tu coeficienții, îi poți include între parametrii de antrenat. Folosești patru ponderi indiferent în câte poziții aplici filtrul. Cu filtre independente pentru cele trei poziții ai avea \(3\cdot4=12\) ponderi. Pentru filtrul comun, la întoarcere aduni contribuțiile tuturor ferestrelor în care a fost folosit un coeficient. Este aceeași regulă pe care ai folosit-o pentru becul legat la ambii neuroni.

Cu detectorul actualizat ai obținut \(0{,}610639\) după rotunjire. Alegem pentru jurnal o regulă simplă de legătură. Peste pragul \(0{,}5\) introducem „Robotul vede un”, iar altfel lăsăm rubrica pentru verificare. Din acest punct, programul de completare primește numai șirul de litere. Dacă alt obiect trece același prag, drumul până la programul de limbaj îi șterge identitatea.

## 10. Cum scrii o propoziție în numere

### 10.1. Foarfeca și dicționarul

Ai primit „Robotul vede un”. Trebuie să stabilești întâi care sunt piesele pe care le vei recunoaște și produce. O asemenea piesă se numește *token*, iar tăierea textului în piese și identificarea lor se numește *tokenizare*. Alegem un dicționar în care fiecare cuvânt al exercițiului este o piesă. Prin convenție, aici separăm cuvintele printr-un singur spațiu și refacem spațiile când unim piesele.

| Număr de ordine | Piesă | Pereche de numere aleasă |
|---:|---|---|
| 0 | Robotul | \((1;0)\) |
| 1 | vede | \((0;0)\) |
| 2 | un | \((0;1)\) |
| 3 | cub | \((1;1)\) |
| 4 | cilindru | \((-1;0)\) |
| 5 | obstacol | \((0;-1)\) |

Textul nostru devine lista \((0;1;2)\). Ce s-ar întâmpla dacă ai folosi direct aceste numere într-o sumă ponderată? Primul cuvânt ar contribui mereu cu zero, iar „un” ar avea de două ori valoarea lui „vede”. Ai introdus o relație venită doar din ordinea în care ai completat dicționarul. Ai putea renumerota totul mâine fără să schimbi sensul vreunei fraze.

Folosești deci numărul numai ca adresă. La adresă găsești perechea din ultima coloană. Tabelul de asemenea vectori reglabili se numește tabel de *embeddings*, adică reprezentări numerice învățabile. Pentru „Robotul” citești \((1;0)\). Dacă ai înmulți pe rând fiecare rând al tabelului cu un indicator egal cu unu doar la adresa cerută și ai aduna rezultatele, ai obține exact aceeași pereche. Citirea directă te scutește de toate produsele cu zero.

De ce ar ajunge două cuvinte cu utilizări apropiate să aibă reprezentări folositoare în contexte similare? La fiecare apariție a piesei, panta de la ieșire ajunge prin operațiile intermediare la același rând din tabel. Dacă înlocuirea unui cuvânt cu altul în multe contexte cere continuări asemănătoare, rețeaua poate reduce costul folosind proprietăți comune ale reprezentărilor. Nu rezultă că fiecare coordonată va avea o traducere simplă în română. O schimbare de axe compensată în matricea următoare poate păstra toate răspunsurile.

Dicționarul nostru nu are nicio adresă pentru „cubul”. Ai putea păstra separat „cub” și „ul”. Într-o metodă numită BPE pornești de la piese mici, numeri perechile vecine și unești repetat perechi frecvente, păstrând ordinea unirilor. La citire folosești regulile deja învățate. [Sennrich, Haddow și Birch](https://arxiv.org/abs/1508.07909) descriu folosirea acestor fragmente pentru cuvinte rare în traducere. Exemplul cu terminația românească este ipotetic. Frecvența unei perechi nu garantează că ai găsit o unitate gramaticală.

### 10.2. Unde pui ordinea

Dacă ai aduna pur și simplu perechile, „Robotul vede un” și „un vede Robotul” ar avea același rezultat. Trebuie să introduci informație despre loc. Pentru fiecare poziție alegi încă o pereche și o aduni la cea a cuvântului. Notează cu \(E_t\) rândul piesei cu adresa \(t\), cu \(P_i\) perechea poziției \(i\) și cu \(X_i\) rezultatul.

\[
X_i=E_{t_i}+P_i.
\]

| Loc | Cuvânt | Din dicționar | Din poziție | Rezultat |
|---:|---|---|---|---|
| 1 | Robotul | \((1;0)\) | \((0;0)\) | \((1;0)\) |
| 2 | vede | \((0;0)\) | \((0;1)\) | \((0;1)\) |
| 3 | un | \((0;1)\) | \((1;0)\) | \((1;1)\) |

Astfel, „un” ajunge la ultima poziție cu ambele coordonate active. Dacă l-ai pune la început, ar porni cu \((0;1)\). E o metodă de a face ordinea disponibilă etapelor următoare. Ele trebuie să și folosească informația. De exemplu, o simplă sumă peste toate pozițiile ar pierde iar asocierea între cuvânt și loc, fiindcă suma tuturor termenilor de poziție ar rămâne aceeași.

Aici vom pune fiecare cuvânt pe câte un rând al matricei \(X\). În atelier aveai exemple pe coloane. Ca să schimbi convenția, întorci tabelul schimbând rândurile cu coloanele, operație numită *transpunere* și scrisă cu un \(T\) sus. Un tabel cu trei rânduri și două coloane devine unul cu două rânduri și trei coloane. Numerele rămân aceleași, însă trebuie să fii atent de care parte înmulțești.

## 11. Cum ia ultimul cuvânt informație de la celelalte

### 11.1. Trei roluri pentru același rând

Ai ajuns la „un” și vrei să pregătești continuarea. Dacă ai folosi numai perechea acestui cuvânt, ai răspunde la fel indiferent ce s-a petrecut înaintea lui la aceleași poziții. Cauți o medie a informațiilor din text în care fiecare poziție să poată cere alt amestec. Acest mecanism se numește *atenție*. Când cuvintele care cer și cele care dau informații aparțin aceluiași șir, ai *autoatenție*.

Din fiecare rând produci o întrebare numerică, o cheie cu care se poate potrivi o întrebare și o valoare care va fi transmisă. Literele \(Q,K,V\) vin din engleză, de la *query*, *key*, *value*. Întrebarea și cheia controlează cât primești. Valoarea controlează ce primești. Pentru a le separa, poți înmulți același rând cu trei matrice diferite.

Alegem întrebări și chei cu o singură coordonată și valori cu două coordonate. Mai precis, pentru un rând \((a;b)\) luăm întrebarea \(b\ln2\), cheia \(a\) și valoarea \((a;b)\). Am ales \(\ln2\) fiindcă avem deja pe tablă inversa lui, \(e^{\ln2}=2\). Matricea cu unu pe diagonală și zero în rest copiază coordonatele și se numește matrice identitate.

\[
W_Q=\begin{pmatrix}0\\\ln2\end{pmatrix},\qquad
W_K=\begin{pmatrix}1\\0\end{pmatrix},\qquad
W_V=\begin{pmatrix}1&0\\0&1\end{pmatrix}.
\]

Înmulțești \(Q=XW_Q,\ K=XW_K,\ V=XW_V\). De exemplu, pentru „vede” obții \(0\cdot0+1\cdot\ln2=\ln2\) și \(0\cdot1+1\cdot0=0\). Coloanele tabelului sunt chiar cele trei rezultate.

| Cuvânt | Intrare | Întrebare | Cheie | Valoare |
|---|---|---:|---:|---|
| Robotul | \((1;0)\) | \(0\) | \(1\) | \((1;0)\) |
| vede | \((0;1)\) | \(\ln2\) | \(0\) | \((0;1)\) |
| un | \((1;1)\) | \(\ln2\) | \(1\) | \((1;1)\) |

### 11.2. Trei comparații și două sume

Fixează degetul pe întrebarea ultimului rând. Înmulțește-o scalar, pe rând, cu fiecare cheie. Într-o singură dimensiune ai pur și simplu o înmulțire. Scorurile de potrivire sunt \((\ln2\cdot1;\ln2\cdot0;\ln2\cdot1)=(\ln2;0;\ln2)\). Aplici softmax. Puterile sunt \((2;1;2)\), suma este \(5\), iar fracțiile devin \((0{,}4;0{,}2;0{,}4)\).

```text
  Robotul              vede                 un
  (1; 0)              (0; 1)              (1; 1)
     │                   │                   │
   × 0,4               × 0,2               × 0,4
     │                   │                   │
     ╰───────────────────┼───────────────────╯
                         ▼
                     (0,8; 0,6)
```

Acum lași cheile deoparte. Înmulțești fiecare valoare cu fracția primită și aduni pe coordonate.

\[
\begin{aligned}
o_{3,1}&=0{,}4\cdot1+0{,}2\cdot0+0{,}4\cdot1=0{,}8,\\
o_{3,2}&=0{,}4\cdot0+0{,}2\cdot1+0{,}4\cdot1=0{,}6.
\end{aligned}
\]

Dacă ai păstra toate cheile, dar ai înlocui valoarea lui „Robotul” cu perechea nulă, fracțiile ar rămâne identice. Prima coordonată ar scădea însă de la \(0{,}8\) la \(0{,}4\). Acesta e un test bun când auzi că o hartă de atenție ar explica singură decizia. Mai trebuie să știi ce a trecut pe fire și ce face restul rețelei cu acel conținut.

### 11.3. Cum împiedici copiatul din viitor

La antrenare ai pe același rând de caiet propoziția completă. Când folosești „vede” pentru a prezice „un”, ar fi foarte ușor să citești chiar răspunsul din dreapta. Interzici deci fiecărei poziții să primească informații de la poziții ulterioare. Regula se numește *mască de cauzalitate*. Elimini candidații interziși înaintea împărțirii, ca să nu contribuie nici la numitor.

Prima poziție rămâne singură, deci primește greutatea \(1\). La a doua, scorurile permise sunt \(\ln2\) și \(0\), de unde rezultă \(2/3\) și \(1/3\). La ultima ai calculat deja tot. Adună rândurile într-un tabel \(A\) și înmulțește-l cu valorile.

\[
A=\begin{pmatrix}1&0&0\\2/3&1/3&0\\2/5&1/5&2/5\end{pmatrix},
\qquad
AV=\begin{pmatrix}1&0\\2/3&1/3\\0{,}8&0{,}6\end{pmatrix}.
\]

Spre exemplu, dacă ai fi pus zero la scorul unei poziții interzise, ai fi lăsat \(e^0=1\) în sumă. Pentru a-i da greutate nulă poți gândi scorul ca tinzând către minus infinit. Exponențiala lui tinde atunci la zero.

Pentru chei cu \(d_k\) coordonate, produsul scalar adună \(d_k\) contribuții. În formula din [Attention Is All You Need](https://arxiv.org/abs/1706.03762) îl împarți la \(\sqrt{d_k}\). Iată argumentul pentru scară. Presupune că produsele pe coordonate sunt independente, cu medie zero și cu media pătratelor egală cu unu. Dacă ridici suma la pătrat, fiecare pătrat contribuie în medie cu unu. Produsele dintre termeni diferiți au medie zero prin independență. Media pătratului sumei e atunci \(d_k\), iar rădăcina ei este \(\sqrt{d_k}\). Împărțirea ține această măsură a mărimii la unu. Ipotezele sunt o idealizare. Fără controlul scării, scorurile foarte depărtate pot da aproape toată greutatea unei singure poziții.

Ai astfel formula compactă. \(M\) este tabelul cu zero pe locurile permise și minus infinit pe cele oprite. Aplici softmax separat pe fiecare rând. Transpunerea lui \(K\) îți pune fiecare cheie pe o coloană, tocmai bine pentru a forma toate produsele.

\[
\boxed{O=\operatorname{softmax}\left(\frac{QK^T}{\sqrt{d_k}}+M\right)V}.
\]

În calculul nostru \(\sqrt{1}=1\). Pentru un text cu \(n\) poziții, tabelul complet de scoruri are \(n^2\) locuri. Masca lasă \(1+2+\cdots+n=n(n+1)/2\) comparații permise. Scrie suma și în ordine inversă și adună cele două rânduri. Fiecare pereche dă \(n+1\), iar tu ai numărat suma de două ori. Pentru șirul nostru rămân \(6\) comparații din \(9\).

## 12. Cum construiești un bloc Transformer

### 12.1. Mai multe lecturi ale aceleiași fraze

Calculul de mai sus, cu propriile matrice de întrebare, cheie și valoare, formează un *cap de atenție*. Poți repeta calculul cu alte matrice. Pentru a vedea ce aduce un al doilea cap, schimbă numai semnul întrebării. La ultima poziție obții puterile \((1/2;1;1/2)\). Împarți la \(2\) și primești \((0{,}25;0{,}5;0{,}25)\). Media valorilor devine \((0{,}5;0{,}75)\). Acest cap aduce mai mult din mijlocul propoziției.

Lipești rezultatele unul după altul, obținând \((0{,}8;0{,}6;0{,}5;0{,}75)\). O altă matrice poate combina cele patru numere în două. De exemplu, dacă faci media coordonatelor corespunzătoare ai \((0{,}65;0{,}675)\). Într-un strat antrenabil poți învăța chiar ponderile acestei combinări. Nimic din operație nu obligă două capete să învețe roluri diferite.

Revenim la primul cap pentru a păstra traseul numeric principal. Vom alcătui un *bloc Transformer*, un grup de operații în care pozițiile schimbă informații prin atenție și apoi fiecare își prelucrează separat rezultatul. [Lucrarea care descrie arhitectura Transformer](https://arxiv.org/abs/1706.03762) folosește mai multe capete și include și un mecanism prin care textul produs consultă textul sursă într-o traducere. Noi avem numai începutul frazei și construim o variantă micșorată, cu o ordine a operațiilor declarată mai jos.

### 12.2. Ce păstrezi din intrare

Dacă înlocuiești complet rândul lui „un” cu media, pierzi accesul direct la ce se afla pe rând înainte. Tragi o legătură pe lângă calcul și aduni rezultatul cu intrarea. Aceasta se numește *conexiune reziduală*. Dacă piesa ocolită produce zero, rândul trece neschimbat. La întoarcere există și o cale pe care panta este înmulțită direct cu unu.

\[
r=X_3+o_3=(1;1)+(0{,}8;0{,}6)=(1{,}8;1{,}6).
\]

Vrei acum să prelucrezi diferențele dintre coordonate la o scară controlată. Calculezi media lor \(\mu=(1{,}8+1{,}6)/2=1{,}7\). O scazi și rămân \(0{,}1\) și \(-0{,}1\). Media pătratelor acestor abateri se numește *varianță*, aici \(\nu=(0{,}01+0{,}01)/2=0{,}01\). Ca să măsori distanțele în unități comparabile cu cele inițiale, extragi rădăcina.

Dacă toate componentele sunt egale, ai împărți la zero. Adaugi o constantă pozitivă înainte de rădăcină. O alegem deliberat mare, \(0{,}03\), pentru un calcul transparent. Mai permiți fiecărei coordonate un factor reglabil \(\gamma_j\) și un adaos \(\beta_j\), inițial unu și zero. Această operație pe coordonatele aceluiași rând este [normalizarea pe strat](https://arxiv.org/abs/1607.06450).

\[
u_j=\gamma_j\frac{r_j-\mu}{\sqrt{\nu+\varepsilon}}+\beta_j,\qquad
u=\left(\frac{0{,}1}{0{,}2};\frac{-0{,}1}{0{,}2}\right)=(0{,}5;-0{,}5).
\]

Dacă ai adăuga tuturor coordonatelor aceeași constantă, ar crește și media cu ea, iar diferențele ar rămâne identice. Observă și prețul. Cu două coordonate, după centrare a doua este obligatoriu opusul primei. Modelul nostru pierde multă informație la această operație. Este potrivit ca să verifici aritmetica unui bloc.

### 12.3. O mică rețea la fiecare poziție

Urmează o rețea aplicată fiecărui rând cu aceiași parametri. Alegem prima matrice identitate, apoi ReLU, apoi o matrice care copiază prima coordonată în ambele ieșiri. Ambele perechi de termeni liberi sunt inițial zero. Pentru vectori scriși ca rânduri ai

\[
f(u)=R(uB_1+b_1)B_2+b_2,\qquad
B_1=\begin{pmatrix}1&0\\0&1\end{pmatrix},\quad
B_2=\begin{pmatrix}1&1\\0&0\end{pmatrix}.
\]

ReLU aplicată pe fiecare coordonată dă \((0{,}5;0)\). Înmulțești pe rând cu ambele coloane ale lui \(B_2\) și obții \((0{,}5;0{,}5)\). Aduni din nou pe drumul scurt. Rezultatul blocului nostru este

\[
H=u+f(u)=(0{,}5;-0{,}5)+(0{,}5;0{,}5)=(1;0).
\]

În sfârșit, ai nevoie de câte o coloană pentru fiecare final permis. Alegem matricea de ieșire \(D\) de mai jos, fără termen liber. Al doilea rând are rol la alte intrări. Aici se înmulțește cu zero.

\[
\boxed{s=HD=(1\quad0)
\begin{pmatrix}2&1&0{,}1\\0&1&-1\end{pmatrix}
=(2\quad1\quad0{,}1)}.
\]

Acestea sunt scorurile cu care ai învățat softmax. Le-am construit intenționat ca să închidem traseul. Dacă am fi schimbat prima coloană a lui \(D\), am fi putut face același mecanism să prefere alt final. Învățarea trebuie să stabilească ce coloane merită păstrate.

### 12.4. Câte numere trebuie să înveți

Numără locurile reglabile, inclusiv pe cele care conțin acum zero. Matricea identitate de la valori este aici un punct de pornire reglabil. Nu folosim o matrice suplimentară de combinare după unicul cap. Păstrăm o singură normalizare și trei poziții în tabelul nostru.

| Parte | Calcul | Parametri |
|---|---:|---:|
| Dicționar | \(6\cdot2\) | 12 |
| Poziții | \(3\cdot2\) | 6 |
| Întrebări și chei | \(2\cdot1+2\cdot1\) | 4 |
| Valori | \(2\cdot2\) | 4 |
| Factori și adaosuri de normalizare | \(2+2\) | 4 |
| Rețea pe rând | \(2\cdot2+2+2\cdot2+2\) | 12 |
| Ieșire | \(2\cdot3\) | 6 |
| Total | \(12+6+4+4+4+12+6\) | **48** |

Folosirea aceleiași rețele pe trei poziții cere mai multe operații, dar nu triplează numărul de parametri. Nici cele nouă locuri din tabelul atenției nu sunt nouă reglaje. Le recalculezi din intrare. Detectorul imaginii are separat cei nouă parametri ai săi, iar filtrul ales de noi rămâne fix. Pentru ambele modele ai deci \(48+9=57\) numere reglabile. Între modele am pus o decizie discretă și o frază fixă. Costul cuvântului nu ajunge automat prin acea decizie la detector.

## 13. Cum învață să scrie și cum alege ce scrie

### 13.1. Faci două copii ale aceleiași pagini

Scrie „Robotul vede un cub” pe două benzi de hârtie. Pe prima acoperă ultimul cuvânt. Pe a doua acoperă primul cuvânt și trage banda spre stânga cu un loc. Citește acum pe verticală.

```text
  poziția           1             2              3
  intrare        Robotul         vede           un
                    │             │              │
                    ▼             ▼              ▼
  țintă            vede           un            cub
```

Ai făcut dintr-o singură însemnare trei întrebări cu răspuns cunoscut. Pentru cea din mijloc ai voie să citești „Robotul vede”. Masca îți permite să calculezi toate rândurile odată, chiar dacă „un” stă deja pe prima bandă. Răspunsurile vin chiar din materialul pe care îl studiezi. De aici denumirea de *învățare autosupravegheată*.

Încearcă acum să dai prima lecție aparatului nostru. Te oprești imediat. Unde e coloana de ieșire pentru „vede”? Dicționarul de intrare are șase rânduri, dar la ieșire ai permis numai trei substantive. Cu piesele de pe tablă poți antrena doar ultima completare. Ca să înveți din toate pozițiile, păstrezi cele trei coloane și mai adaugi câte una pentru „Robotul”, „vede” și „un”. Ai încă \(2\cdot3=6\) ponderi, deci \(54\) în modelul de text. Chiar dacă le pui pe toate la zero, șansa lui „cub” se schimbă. La numitor apar încă trei termeni \(e^0\).

\[
p_{\text{cub}}=\frac{e^2}{e^2+e^1+e^{0{,}1}+3}\approx0{,}519898.
\]

În varianta lărgită, notează cu \(p_i(t)\) probabilitatea dată piesei \(t\) la locul \(i\), după citirea începutului până acolo inclusiv. Notează piesele de pe banda completă cu \(t_1,\ldots,t_4\). Înmulțești șansele continuărilor succesive, iei logaritmul cu semn schimbat și împarți la numărul de predicții. Regula produsului din jurnal îți dă

\[
L=-\frac{\ln p_1(t_2)+\ln p_2(t_3)+\ln p_3(t_4)}{3}.
\]

La fiecare poziție pornești înapoi cu diferența dintre predicție și indicatorul răspunsului, împărțită aici la trei. Când ajungi la o pondere folosită pe toate rândurile, aduni cele trei contribuții. Repeți cu alte fragmente, urmărești pierderea pe jurnale separate și păstrezi reglajele alese prin validare. Dacă pui în date multe copii ale aceleiași pagini, ai mărit votul unui singur autor fără să fi făcut vreo probă nouă.

### 13.2. O corecție chiar pe cuvântul nostru

Pune deoparte extinderea și întoarce-te la cele trei finaluri. Ține fix totul în afară de \(D\). Ce trebuie să schimbi ca să dai mai multă șansă cuvântului scris de coleg? Pentru coloana \(j\) ai \(s_j=H_1D_{1j}+H_2D_{2j}\). Dacă miști \(D_{ij}\), numai scorul \(j\) se schimbă, cu un factor \(H_i\). Înmulțești cu panta costului față de acel scor.

\[
\frac{\partial L}{\partial D_{ij}}=H_i(p_j-q_j).
\]

Cum \(H=(1;0)\), primul rând primește chiar pantele din secțiunea despre gradient. Al doilea primește numai zerouri. Cu pasul \(0{,}1\), prima pondere ajunge la \(2-0{,}1(0{,}659001-1)\approx2{,}034100\). Fă același lucru pentru celelalte două coloane.

| După corecție | cub | cilindru | obstacol |
|---|---:|---:|---:|
| Primul rând din \(D\) | 2,034100 | 0,975757 | 0,090143 |
| Al doilea rând | 0 | 1 | −1 |

Înmulțești din nou cu \(H\), deci citești drept scoruri primul rând. După softmax, șansa lui „cub” a urcat la \(0{,}671066\). Poți prezice și ce s-ar întâmpla la o intrare care ar da \(H=(0;1)\). Acolo ai citi exclusiv rândul rămas neatins. Lecția aceasta nu ar schimba deloc răspunsul.

### 13.3. Ce înseamnă să alegi la întâmplare

Compară două programe cu aceleași ponderi de dinaintea lecției. Primul ia întotdeauna scorul maxim. Al doilea desenează o riglă de lungime unu și taie pentru fiecare candidat o bucată cât probabilitatea lui. Trage un număr \(U\) uniform între zero inclusiv și unu exclusiv. Asta înseamnă că șansa de a cădea într-un interval este chiar lungimea lui. Iată de ce metoda respectă probabilitățile calculate.

```text
  0                              0,659001    0,901434   1
  ├──────────────────────────────────┼───────────┼──────┤
                  cub                  cilindru   obstacol
```

Desenul e schematic. A doua tăietură vine din \(0{,}659001+0{,}242433=0{,}901434\), cu rotunjire. Dacă presupui că ai tras \(U=0{,}8\), scrii „cilindru”. La \(U=0{,}4\) scrii „cub”. Prin convenție, punctul de tăiere aparține bucății din dreapta.

Poți schimba cât de des ies alternativele păstrând ordinea scorurilor. Dacă vrei să înjumătățești diferențele dintre scoruri, împarți fiecare scor la doi. Generalizezi folosind un divizor pozitiv \(T\), numit *temperatură*. Din regula rapoartelor obții imediat

\[
\frac{p_i(T)}{p_j(T)}=e^{(s_i-s_j)/T},\qquad
\boxed{p_i(T)=\frac{e^{s_i/T}}{\sum_j e^{s_j/T}}}.
\]

| \(T\) | cub | cilindru | obstacol |
|---:|---:|---:|---:|
| 0,5 | 0,863777 | 0,116900 | 0,019323 |
| 1 | 0,659001 | 0,242433 | 0,098566 |
| 2 | 0,501688 | 0,304289 | 0,194023 |

La aceeași tragere \(0{,}8\), prima linie îți dă acum „cub”. Când \(T\) crește fără limită, toți exponenții tind spre zero, deci fiecare candidat primește o treime. Când \(T\) se apropie de zero din dreapta, scade întâi maximul din toate scorurile. Pentru maxim rămâne \(e^0=1\), iar pentru scorurile mai mici puterile tind spre zero. Dacă sunt mai multe maxime, ele împart egal șansa rămasă. Împărțirea directă la zero nu este definită.

Într-un model care poate continua, adaugi piesa aleasă, refaci predicția și repeți până la un semn de sfârșit învățat sau până la o limită stabilită. Această folosire a propriilor ieșiri pentru predicțiile următoare se numește generare *autoregresivă*. [Brown și colegii săi](https://arxiv.org/abs/2005.14165) descriu un model de limbaj de acest tip. Pentru a continua în atelier trebuie să extinzi și tabelul pozițiilor sau să păstrezi numai ultimele trei piese. În al doilea caz, imediat ce ai adăugat „cub”, cuvântul „Robotul” a ieșit din fereastră.

## 14. Ce poți afla despre obiectul de pe masă

### 14.1. Două probe care cer răspunsuri diferite

Pune un cub în prima probă și un cilindru în a doua. Să presupunem că ambele au trecut de detector. Scrie pe două bilețele exact ce primește programul de limbaj. Ambele spun „Robotul vede un”. Amestecă bilețelele. Cum ai putea să le pui la loc cu siguranță?

Oricât de bine ai regla matricele, la aceeași intrare și aceleași reglaje obții aceleași probabilități. Dacă alegi mereu „cub”, nimerești o probă din două. Dacă tragi la sorți, șansa medie de a numi exact obiectul, pentru probe la fel de frecvente, este

\[
\frac{p_{\text{cub}}+p_{\text{cilindru}}}{2}
\approx\frac{0{,}659001+0{,}242433}{2}=0{,}450717.
\]

Restul de șansă acordat lui „obstacol” te costă aici fiindcă ai cerut numele exact. Chiar dacă redistribui toată acea șansă între primele două variante, suma lor ajunge cel mult la unu. Media nu poate trece de jumătate. Ai demonstrat o limită fără să știi nimic despre numărul straturilor.

Când programul produce o afirmație plauzibilă, dar falsă sau fără sprijin în informația disponibilă, întâlnești ceea ce se numește *halucinație*. Tocmai ai construit un mecanism care poate produce una. Mai apare o dificultate dacă scrii în continuare. După „cub”, o propoziție despre muchii se poate potrivi foarte bine cu textul deja produs. Ai acum două afirmații care se susțin în povestire și o singură presupunere neverificată la origine.

Pentru jurnal ai putea transmite măsurători ale conturului, împreună cu identificatorul cadrului, și permite răspunsul „obiect neidentificat”. Verifică apoi pe imagini noi câte obiecte au fost numite corect și câte au rămas fără nume. Dacă numeri doar greșelile, programul care tace de fiecare dată pare impecabil. Dacă scazi temperatura, faci mai repetabilă alegerea favorită. Bilețelele rămân identice.

### 14.2. Cum îi arăți ce răspuns preferi

Dă acum unui coleg două continuări mai lungi pentru aceeași cerere de a redacta jurnalul. Prima spune „Am detectat un obiect. Verifică forma în cadru.” A doua spune „Cubul are latura egală cu lungimea cleștelui.” Nu ai măsurat latura. Colegul o alege pe prima. Ca să lucrezi cu asemenea fraze întregi presupui de aici încolo un vocabular și o fereastră suficient de mari.

Poți antrena un evaluator care primește cererea și un răspuns și produce un scor \(r\). Cum folosești faptul că omul a preferat răspunsul A lui B? Aplică softmax numai celor două scoruri și împarte sus și jos la \(e^{r_A}\). Recunoști detectorul de la început.

\[
P(A\text{ preferat})=\frac{1}{1+e^{r_B-r_A}}=\sigma(r_A-r_B).
\]

Alege pentru exercițiu \(r_A=1\) și \(r_B=0\). Ai \(1/(1+e^{-1})\approx0{,}731059\). Costul alegerii observate este \(-\ln(0{,}731059\ldots)\approx0{,}313262\). Dacă schimbi scorurile între ele, costul crește la \(1{,}313262\). Minimizându-l pe multe comparații, înveți ce diferențe de scor prezic alegerile oamenilor.

În [experimentul InstructGPT](https://arxiv.org/abs/2203.02155), autorii ajustează întâi modelul pe exemple de răspunsuri scrise de oameni. Din comparații antrenează un evaluator de acest fel. Apoi generează răspunsuri și folosesc scorul evaluatorului drept recompensă pentru a ajusta modelul care le scrie, penalizând și îndepărtarea de modelul de referință. Am sărit calculul acestei ultime optimizări. Sunt două învățări distincte. Un program învață să dea note, celălalt învață să obțină note bune. Dacă evaluatorii favorizează formulările foarte precise chiar când lipsesc dovezile, poți ajunge să premiezi tocmai latura inventată.

### 14.3. Dacă îi ceri să deseneze cubul

În loc să ghicești următoarea piesă de text, poți da rețelei o imagine stricată intenționat și să îi ceri să estimeze perturbația adăugată. Ai din nou răspunsul în caiet, fiindcă tu ai produs stricăciunea. Într-un model de *difuzie* repeți lecția la multe grade de deteriorare.

Ia un pixel luminos din fâșia noastră, cu valoarea curată \(x_0=1\). La etapa \(t\), amestecă imaginea cu un zgomot aleator \(\xi\), ales independent, cu medie zero și varianță unu. Pentru a înțelege alegerea coeficienților, imaginează-ți că și semnalul inițial are varianță unu pe colecția de imagini. Atunci varianța sumei \(ax_0+b\xi\) este \(a^2+b^2\), prin același calcul al termenilor încrucișați ca la atenție. Alegi \(b=\sqrt{1-a^2}\) ca să păstrezi scara în acest caz ideal. Formula se poate aplica și fâșiei noastre, care nu îndeplinește ipoteza despre varianță.

\[
x_t=ax_0+\sqrt{1-a^2}\,\xi.
\]

Alege \(a=0{,}8\), deci \(b=\sqrt{1-0{,}64}=0{,}6\). Pentru o valoare de probă \(\xi=-0{,}5\) primești \(x_t=0{,}8-0{,}3=0{,}5\). Rețeaua vede imaginea perturbată și etapa. Dacă estimează zgomotul la \(-0{,}4\), pătratul greșelii este \(0{,}01\). Ce pixel curat sugerează estimarea? Scazi zgomotul estimat și împarți la coeficientul semnalului.

\[
\hat x_0=\frac{0{,}5-0{,}6(-0{,}4)}{0{,}8}=0{,}925.
\]

Pentru \(a\) foarte mic, împărțirea amplifică orice eroare. În [metoda lui Ho, Jain și Abbeel](https://arxiv.org/abs/2006.11239), generarea pornește din zgomot și folosește estimările rețelei pentru a trece treptat la imagini mai puțin zgomotoase. Am calculat o estimare a imaginii curate la o etapă, lăsând deoparte regula aleatoare de trecere între etape. Pentru a cere anume un cub, poți furniza și reprezentarea cererii la fiecare lecție și la generare. Desenul obținut nu constituie o fotografie a probei.

### 14.4. Închizi caietul și refaci traseul

Păstrează detectorul după actualizare și modelul de text înainte de lecția suplimentară pe \(D\). Fixează temperatura la unu și tragerea la \(0{,}4\). Acoperă pe rând fiecare linie și încearcă să o refaci din cea de deasupra.

```text
  Două rânduri 0 1 0 1 ──► contraste (1; −1; 1) ──► becuri (1; 1)
                                                        │
  scor 0,45 ◄── voturi 1,2075 și −0,8075 plus 0,05 ◄────╯
      │
      ▼
  0,610639 > 0,5 ──► „Robotul vede un” ──► adrese (0; 1; 2)
                                                │
      ╭─────────────────────────────────────────╯
      ▼
  (1; 0), (0; 1), (1; 1) ──► potriviri (ln 2; 0; ln 2)
                                              │
      ╭───────────────────────────────────────╯
      ▼
  (0,4; 0,2; 0,4) ──► (0,8; 0,6) ──► (1,8; 1,6)
                                          │
      ╭───────────────────────────────────╯
      ▼
  (0,5; −0,5) ──► (1; 0) ──► scoruri (2; 1; 0,1)
                                          │
      ╭───────────────────────────────────╯
      ▼
  (0,659001; 0,242433; 0,098566) ──► 0,4 < 0,659001 ──► cub
```

### 14.5. Formulele de pe tablă

| Ce cauți | Cu ce calculezi |
|---|---|
| Dreapta și eroarea medie | \(\hat y=wx+b,\quad L=\sum_i(\hat y_i-y_i)^2/n\) |
| Produs scalar și matrice | \(w\cdot x=\sum_j w_jx_j,\quad (AB)_{ik}=\sum_j A_{ij}B_{jk}\) |
| Neuron și activări | \(z=w\cdot x+b,\quad \sigma(z)=1/(1+e^{-z}),\quad R(z)=\max(0,z)\) |
| Șanse și cost | \(p_i=e^{s_i/T}/\sum_j e^{s_j/T},\quad L=-\sum_i q_i\ln p_i\) |
| Pante la \(T=1\) | \(\partial L/\partial s_i=p_i-q_i,\quad \sigma'=\sigma(1-\sigma)\) |
| Lanț și ramuri | \(\partial L/\partial x=\sum_i(\partial L/\partial a_i)(\partial a_i/\partial x)\) |
| Pondere și termen liber | \(\partial L/\partial W_{ij}=\delta_i x_j,\quad\partial L/\partial b_i=\delta_i\) |
| Lot și pas de gradient | \(g=\sum_i\nabla L_i/B,\quad\theta\gets\theta-\eta g\) |
| Penalizare | \(L_{\rm total}=L+\lambda\sum_j w_j^2/2\) |
| Momentum | \(m_t=\beta_1m_{t-1}+(1-\beta_1)g_t,\quad\theta\gets\theta-\eta m_t\) |
| A doua medie Adam | \(u_t=\beta_2u_{t-1}+(1-\beta_2)g_t^2\) |
| Corecții și pas Adam | \(\hat m=m_t/(1-\beta_1^t),\quad\hat u=u_t/(1-\beta_2^t),\quad\theta\gets\theta-\eta\hat m/(\sqrt{\hat u}+\varepsilon)\) |
| Filtru | \(A_{r,c}=\sum_{i,j}F_{ij}I_{r+i,c+j}\) |
| Cuvânt și loc | \(X_i=E_{t_i}+P_i\) |
| Atenție | \(Q=XW_Q,\ K=XW_K,\ V=XW_V,\quad O=\operatorname{softmax}(QK^T/\sqrt{d_k}+M)V\) |
| Normalizare după adunare | \(r=X+O,\quad u_j=\gamma_j(r_j-\mu)/\sqrt{\nu+\varepsilon}+\beta_j\) pe fiecare rând |
| Bloc și ieșire | \(H=u+R(uB_1+b_1)B_2+b_2,\quad s=HD\) |
| Cost pe \(n\) predicții | \(L=-\sum_{i=1}^n\ln p_i(t_{i+1})/n\) |
| Preferință și imagine perturbată | \(P(A)=\sigma(r_A-r_B),\quad x_t=ax_0+\sqrt{1-a^2}\,\xi\) |

Gândește-te la colegul care ține jurnalul din camera alăturată. La fiecare probă îi trimiți un bilețel pe sub ușă. După multe antrenamente știe atât de bine cum scrie echipa, încât poate termina fraza din câteva cuvinte. Când vrei să afli dacă a văzut schimbarea cubului cu mingea, fă întâi gestul cel mai simplu. Ridică bilețelul și citește ce i-ai trimis.
