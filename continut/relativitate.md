# Relativitatea și GPS-ul

## 1. Robotul stă pe loc. Cât de bine trebuie să știe ora?

Ai dus robotul pe un teren deschis. Îi marchezi poziția cu cretă, îi blochezi roțile și lași receptorul GPS să înregistreze până mâine. În fișier găsești o coloană cu distanțe până la sateliți. Imaginează-ți că poți dezactiva din întregul sistem corecțiile pentru felul în care merg ceasurile pe orbită. După o zi, chiar dacă ai calcula perfect unde se află fiecare satelit, în coloana aceea s-ar putea strecura o eroare de peste unsprezece kilometri.

**Cum poate mișcarea unui ceas să schimbe o distanță măsurată de robotul tău și unde ajung kilometrii aceia când receptorul calculează poziția?**

Ca să înțelegi miza, ia un singur mesaj. Satelitul trimite prin radio un semnal din care receptorul poate afla când a plecat. Receptorul marchează sosirea după propriul ceas. Dacă ambele ceasuri indică aceeași scară de timp, scazi ora plecării din ora sosirii și obții durata drumului. Înmulțești cu viteza semnalului. Este aceeași operație pe care o faci când știi viteza robotului și timpul cât a mers drept. [ESA descrie măsurarea duratei prin compararea codurilor](https://gssc.esa.int/navipedia/index.php/GNSS_Basic_Observables).

```text
  Semnal primit                    Date trimise de satelit
        │                                     │
        ▼                                     ▼
  Ora locală a sosirii             Ora plecării și orbita
        │                                     │
        │                          Corecția ceasului de sus
        │                                     │
        ╰──────────────────┬──────────────────╯
                           ▼
             Durata aparentă a drumului
                           │
                 Înmulțești cu viteza
                           ▼
             Câte o distanță aparentă
                           │
             Le potrivești simultan
                           ▼
             Poziție și abaterea ceasului tău
```

Undele radio și lumina vizibilă sunt oscilații ale acelorași câmpuri electric și magnetic. Diferă prin cât de repede se repetă oscilațiile. În vid se propagă cu aceeași viteză, pe care o vom nota cu \(c\). Poți urmări mecanismul în [Electricitate, magnetism și lumină](electricitate.html). În sistemul internațional de unități, [valoarea exactă dată de NIST](https://physics.nist.gov/cuu/Constants/Value/c.html) este

\[
c=299\,792\,458\ \mathrm{m/s}.
\]

Scrie \(t_e\) pentru ora emisiei și \(t_r\) pentru ora recepției. Litera grecească \(\Delta\) înseamnă „diferență”. Pentru o distanță \(d\) și o viteză constantă, definiția vitezei îți dă \(c=d/\Delta t\). Înmulțești ambele părți cu durata și obții

\[
\boxed{d=c(t_r-t_e)}.
\]

În această primă formulă lucrăm în vid, pe un drum drept, cu pozițiile capetelor luate la evenimentele potrivite. Dacă la sosire ceasul tău arată prea mult cu o microsecundă, adică o milionime de secundă, cât adaugi din greșeală?

\[
\delta d=299\,792\,458\cdot 10^{-6}\ \mathrm m
=299{,}792458\ \mathrm m.
\]

Fă acum greșeala la celălalt capăt. Un ceas de emisie care arată prea mult micșorează durata calculată. Vei avea nevoie de acest semn la sfârșit. Mai observă ceva. Chiar dacă ai reglat perfect două ceasuri înainte de plecare, e suficient ca unul să câștige puțin în fiecare secundă ca diferența să crească. Una este să potrivești limbile, alta este să potrivești ritmul.

Vom construi un ceas din oglinzi și îl vom lua într-o navă imaginară. Alegem o viteză uriașă ca diferențele să se vadă cu ochiul liber pe hârtie. Apoi păstrăm ecuațiile, schimbăm viteza cu cea a satelitului și adăugăm gravitația. La întoarcere vei putea reface chiar tu calculul receptorului, inclusiv cazul în care toate ceasurile de sus greșesc la fel.

## 2. Ce măsori dintr-un vehicul în mers

### 2.1. Două rigle pentru același drum

Desenează o axă de-a lungul unui vagon. Marchează originea pe podea și sensul pozitiv spre locomotivă. Un coleg face același lucru pe peron. Fiecare are rigle și ceasuri cu care poate atribui unui fapt localizat, de pildă aprinderea unui LED, un loc și o oră. Perechea alcătuită din loc și moment descrie un **eveniment**. Întregul aranjament folosit pentru măsurători este un **sistem de referință**.

Presupune că vagonul merge drept, cu viteză constantă, iar peronul poate fi tratat ca nemișcat pe durata experimentului. În ambele sisteme, un obiect lăsat liber își păstrează viteza dacă nimic nu îl împinge. Un astfel de sistem se numește *inerțial*. Când vagonul frânează și un cărucior liber începe să înainteze față de podea, această condiție încetează să fie îndeplinită.

```text
  peron       O──────────────────────────────● LED
              │◄──────────── x ─────────────►│
  vagon       │            O′────────────────●
              │◄─── vt ───►│◄───── x′ ─────►│
```

Alegem momentul în care originile coincid drept zero. După timpul \(t\), originea vagonului s-a deplasat cu \(vt\), unde \(v\) e viteza lui față de peron. În mecanica obișnuită presupui că toată lumea folosește același timp și aceeași lungime pentru segmentul rămas. Din desen, \(x=vt+x'\). Apostroful indică măsurarea din vagon. Ai dedus **transformările lui Galilei**,

\[
x'=x-vt,\qquad t'=t.
\]

Lasă robotul să ruleze înainte prin vagon cu \(2\ \mathrm{m/s}\), iar vagonul cu \(3\ \mathrm{m/s}\) față de peron. Într-o secundă, podeaua duce robotul înainte cu trei metri și roțile mai adaugă doi. Colegul măsoară \(5\ \mathrm{m/s}\). Întoarce robotul și obții \(3-2=1\ \mathrm{m/s}\) înainte. În general, scazi pozițiile finale și inițiale în relația de mai sus, apoi împarți la timpul comun. Pentru vitezele robotului \(u\) și \(u'\) rezultă \(u'=u-v\).

Principiul relativității lui Galilei spune că legile mecanicii au aceeași formă în toate aceste laboratoare. Dacă arunci o minge vertical în vagon, ea are deja viteza orizontală a vagonului față de peron. Revine în mână. Din traiectoria ei în cabină nu poți deduce viteza uniformă a trenului față de gară. Poți însă descoperi o frânare.

### 2.2. Dacă în locul robotului aprinzi o lanternă

Înlocuiește vagonul cu nava noastră. Alegem \(v=0{,}6c\), adică \(179\,875\,474{,}8\ \mathrm{m/s}\). Raportul \(v/c\) va apărea des. Îl numim \(\beta\), citit „beta”. Lumina merge înainte cu \(c\) în laboratorul de pe sol. Regula veche ar da în navă \(c-v=0{,}4c\). Pentru un fascicul trimis înapoi, ar da \(-c-v=-1{,}6c\). Semnul arată sensul. Modulul ar trebui să difere spectaculos între direcții.

Cum ai putea testa ideea dacă nu ai două ceasuri îndepărtate deja sincronizate? Trimiți lumina până la o oglindă și înapoi. Plecarea și întoarcerea se petrec lângă același ceas. Compari două drumuri perpendiculare, apoi rotești tot aparatul. Tocmai faptul că nu trebuie să citești ceasul de la capăt face experimentul atât de puternic.

## 3. Două drumuri de lumină și un ceas

### 3.1. Ce căutau Michelson și Morley

Imaginează-ți că lumina se propagă cu \(c\) față de un mediu invizibil, numit atunci *eter*, așa cum sunetul se propagă față de aer. Pentru a testa această ipoteză împreună cu regulile lui Galilei, presupui că aparatul traversează mediul cu viteza \(v\) și că brațele își păstrează lungimea \(L\). O placă desparte fasciculul în două. Oglinzile întorc cele două părți la placă.

```svg
<svg viewBox="0 0 640 274" role="img" aria-label="Două brațe egale, unul în direcția mișcării, celălalt perpendicular. Lumina se reunește la placa oblică.">
<path class="linie" d="M238 32 H302 M422 152 V216"/>
<path class="linie2" d="M60 184 H422 M270 32 V246"/>
<path class="linie" d="M251 203 L289 165"/>
<path class="ajutor" d="M456 61 H592 M582 54 L592 61 L582 68"/>
<text x="524" y="46" class="centru">mișcare</text>
<text x="315" y="38">oglindă</text>
<text x="439" y="190">oglindă</text>
<text x="64" y="167">sursă</text>
<text x="288" y="110">L</text>
<text x="350" y="169">L</text>
<text x="300" y="245">spre detector</text>
<text x="81" y="223" class="mic">placă separatoare</text>
</svg>
```

Pe brațul paralel mișcării, oglinda fuge de fascicul. În timpul \(t_+\), lumina parcurge \(ct_+\), iar oglinda se mută cu \(vt_+\). Din \(ct_+=L+vt_+\) ai \(t_+=L/(c-v)\). La întoarcere placa vine în întâmpinare, deci \(t_-=L/(c+v)\). Aduci fracțiile la același numitor,

\[
t_\parallel=\frac{L(c+v)+L(c-v)}{c^2-v^2}
=\frac{2L}{c}\frac{1}{1-\beta^2}.
\]

Pe celălalt braț, în timpul \(s\) al unei traversări, oglinda se mută lateral cu \(vs\). Lumina trebuie să meargă oblic ca să o prindă. Ipotenuza triunghiului dreptunghic este \(cs\), iar catetele sunt \(L\) și \(vs\). Aplici teorema lui Pitagora și scoți rădăcina pozitivă,

\[
c^2s^2=L^2+v^2s^2,\qquad
t_\perp=2s=\frac{2L}{c}\frac{1}{\sqrt{1-\beta^2}}.
\]

În laboratorul imaginar de pe navă, în unități de \(L/c\), prima durată ar fi \(2{,}5+0{,}625=3{,}125\), cealaltă \(2{,}5\). Diferența ar fi \(0{,}625\). După o rotire care schimbă între ele brațele, drumul care întârzia ar ajunge primul.

La reunire, două unde care sosesc cu vârfurile împreună se întăresc. Un vârf suprapus peste o vale le poate anula. Alternanța de benzi luminoase și întunecate se numește *figură de interferență*. Schimbarea întârzierii ar deplasa benzile. În [experimentul din 1887 al lui Michelson și Morley](https://case.edu/ech/articles/m/michelson-morley-experiment), deplasarea așteptată pentru mișcarea Pământului prin eter nu a apărut. Viteza navei a fost alegerea noastră didactică.

Rezultatul pune în dificultate combinația de ipoteze folosită. Singur, un experiment dus-întors nu stabilește cum sincronizezi ceasuri separate și nici nu demonstrează întreaga relativitate. Vom porni de la două principii. Toate legile fizicii au aceeași formă în sistemele inerțiale. În fiecare dintre ele, lumina în vid are viteza \(c\), indiferent de mișcarea sursei, folosind sincronizarea pe care o vom construi. Acum trebuie să aflăm ce mai putem păstra din desenul cu vagonul.

### 3.2. Un tic desenat în două feluri

Montează în navă două oglinzi una deasupra celeilalte, perpendicular pe mișcare. La oglinda de jos emiți un impuls. La fiecare revenire numeri un tic. Unitatea convenabilă de lungime este **secunda-lumină**, distanța parcursă de lumină în vid într-o secundă. Alegem între oglinzi patru secunde-lumină. Este un ceas imaginar enorm, ca să putem folosi numere întregi.

```svg
<svg viewBox="0 0 640 286" role="img" aria-label="În navă lumina urcă vertical patru unități. De pe sol traseul are două diagonale de cinci unități, fiecare cu avans orizontal de trei.">
<text class="centru" x="112" y="25">în navă</text>
<text class="centru" x="421" y="25">de pe sol</text>
<path class="linie" d="M78 56 H146 M78 224 H146 M268 224 H322 M394 56 H448 M520 224 H574"/>
<path class="linie2" d="M106 224 V56 M118 56 V224 M100 140 L106 130 L112 140 M112 152 L118 162 L124 152 M295 224 L421 56 L547 224"/>
<path class="ajutor punctat" d="M295 224 H547 M421 56 V224"/>
<text x="57" y="147">4</text>
<text x="329" y="129">5</text>
<text x="437" y="156">4</text>
<text x="500" y="129">5</text>
<text x="358" y="248" class="centru">3</text>
<text x="484" y="248" class="centru">3</text>
<text x="112" y="269" class="mic centru">același loc</text>
<text x="421" y="269" class="mic centru">poziții succesive ale oglinzilor</text>
</svg>
```

În navă, lumina urcă în patru secunde. De pe sol o vezi urmărind oglinda. Prin „vezi” vom înțelege de acum „reconstruiești după ce ai scăzut timpul până la ochi”. Dacă ai compara direct fotografii, ai amesteca ritmul ceasului cu schimbarea distanței până la el.

De ce folosim aceeași înălțime în ambele desene? Închipuie-ți două rigle identice orientate transversal, cu capetele de jos aliniate la trecere. Dacă mișcarea transversală față de riglă ar scurta-o, fiecare echipaj ar prezice că vârful riglei celuilalt lasă o urmă mai jos pe rigla sa. La întâlnire poți compara direct urmele. Simetria între laboratoare și lipsa unei direcții transversale privilegiate cer același rezultat. Argumentul nu merge pentru capetele aflate unul înaintea celuilalt, care trec la momente diferite.

Notează cu \(\Delta\tau\), citit „delta tau”, durata unui tic pe ceasul care călătorește între evenimentele de plecare și revenire. Se numește **timp propriu**. Pe sol, același tic durează \(\Delta t\). Pentru o jumătate de tic înălțimea este \(c\Delta\tau/2\), avansul \(v\Delta t/2\), iar diagonala \(c\Delta t/2\). Ridici la pătrat, înmulțești cu patru și împarți la \(c^2\),

\[
\left(\frac{c\Delta t}{2}\right)^2
=\left(\frac{c\Delta\tau}{2}\right)^2+
\left(\frac{v\Delta t}{2}\right)^2,
\qquad (1-\beta^2)\Delta t^2=\Delta\tau^2.
\]

Numește multiplicatorul \(\gamma\), citit „gama”. Ai dedus **dilatarea timpului**,

\[
\boxed{\Delta t=\gamma\Delta\tau,\qquad
\gamma=\frac{1}{\sqrt{1-v^2/c^2}}}.
\]

La viteza aleasă, \(1-0{,}6^2=0{,}64\), rădăcina este \(0{,}8\), iar inversul ei \(1{,}25\). Urcarea durează pe sol \(4\cdot1{,}25=5\) secunde. Oglinda înaintează cu \(0{,}6\cdot5=3\) secunde-lumină. Verificarea geometrică este \(3^2+4^2=5^2\). Un tic întreg ocupă opt secunde în navă și zece pe sol.

Pornește la \(0{,}6c\), urmărește o revenire completă și apoi micșorează viteza până când diagonala devine verticală.

[[DEMO:ceas]]

Dacă un ceas electronic pus lângă oglinzi ar rămâne sistematic în urmă față de ele numai când nava merge uniform, ai avea un detector de mișcare absolută în cabina închisă. Principiul relativității exclude această posibilitate. Predicția este despre toate procesele locale. Urmează să vedem cum pot două echipaje să fie fiecare convinse că ceasul celuilalt merge mai încet.

## 4. Cine decide ce se întâmplă în același timp?

### 4.1. Cum potrivești ceasurile de pe peron

În navă ai avut un singur ceas la oglinda de jos. Pe sol, plecarea și revenirea luminii au loc în puncte diferite. Ca să le atribui ore, ai folosit tacit o rețea de ceasuri potrivite între ele. Exact această operație te așteaptă și la GPS. Hai să precizăm cum o faci într-un laborator inerțial.

Pui câte un ceas la capetele unui coridor. Din capătul A trimiți un impuls când ceasul local indică \(t_1\). La B, un dispozitiv îl reflectă imediat și salvează ora sa. La A primești ecoul la \(t_3\). Ce oră ar trebui să găsești în memoria lui B? În sistemul coridorului, drumul dus are aceeași lungime ca drumul întors. Adoptăm convenția că lumina îl parcurge la fel de repede în ambele sensuri. Reflexia trebuie să fie la jumătatea intervalului,

\[
t_2=t_1+\frac{t_3-t_1}{2}=\frac{t_1+t_3}{2}.
\]

Folosește chiar ceasul cu oglinzi. În navă pleci la zero și primești ecoul la opt secunde. Ceasul de sus trebuie să marcheze patru la reflexie. Dacă dispozitivul ar reține impulsul înainte de a-l întoarce, ar trebui să scazi din timpul total această așteptare înainte de a împărți drumul în jumătăți.

Acum montează o lampă la mijlocul navei, între coadă și bot. Emite două impulsuri în sensuri opuse. În navă ele ating capetele simultan. Pe sol, botul se depărtează de locul emisiei, iar coada se apropie. Cum ambele impulsuri au aceeași viteză și pe sol, cel îndreptat spre coadă ajunge primul. Fiecare observator a folosit deja ceasuri sincronizate la locul întâlnirilor. Diferența rămâne după ce corectezi întârzierile până la aparatele de fotografiat.

```text
  În navă, la emisie
  coadă ●───────────────●───────────────● bot
            ◄───────────┴───────────►

  Pe sol, după emisie
        locul emisiei rămâne aici
                        │
           coadă ●──────┼───────────────────────● bot
                 ◄──────┴──────►
                 ajuns         mai are de mers
```

Aceasta este **relativitatea simultaneității**. Două observații făcute în locuri diferite la aceeași oră pe sol pot avea ore diferite în navă. Când întrebi cât măsoară o navă în mers, indici două poziții, deci ai nevoie exact de această convenție.

### 4.2. Lungimea dintre două marcaje

Fixează pe sol două borne la distanța \(L_0=5\) secunde-lumină. Aceasta este **lungimea proprie**, măsurată în sistemul în care ambele borne stau pe loc. Pilotul trece pe lângă prima și apoi pe lângă a doua. Cele două întâlniri se petrec chiar lângă el, așa că poate cronometra intervalul cu un singur ceas.

Pe sol călătoria durează \(L_0/v\). Pe ceasul pilotului trece de \(\gamma\) ori mai puțin timp. Din punctul lui de vedere bornele se deplasează spre stânga cu viteza de modul \(v\). Distanța dintre ele în navă este viteza înmulțită cu durata dintre treceri,

\[
L=v\Delta\tau=v\frac{L_0/v}{\gamma},
\qquad \boxed{L=\frac{L_0}{\gamma}}.
\]

Obții \(5/1{,}25=4\) secunde-lumină. Această **contracție a lungimilor** privește direcția mișcării. Dacă măsori nava de pe sol, trebuie să înregistrezi pozițiile botului și cozii la aceeași oră a solului. Dacă ai nota mai întâi coada și ai aștepta puțin înainte să notezi botul, ai adăuga și drumul navei între citiri. Două sisteme aleg perechi diferite de evenimente când aplică regula „în același timp”.

### 4.3. Ceasul care dispare

Un [miuon este o particulă instabilă care se poate forma în atmosferă](https://www.geneseo.edu/muons/learn/). Instabilă înseamnă că se transformă spontan în alte particule. Durata medie de viață în repaus este de aproximativ [\(2{,}2\) microsecunde](https://lss.fnal.gov/archive/1996/conf/Conf-96-010.pdf#page=4). Media îți spune ce obții dacă urmărești foarte mulți miuoni. Unul singur poate dispărea aproape imediat sau poate trăi mult peste medie.

Imaginează-ți acum un fascicul de miuoni cu viteza navei. Neglijăm pierderile de energie și alegem un drum drept. Dacă ai folosi aceeași durată în laborator, ai prezice drept distanță medie

\[
0{,}6\cdot299\,792\,458\cdot2{,}2\cdot10^{-6}
\simeq395{,}73\ \mathrm m.
\]

În laborator durata medie devine \(1{,}25\cdot2{,}2=2{,}75\) microsecunde. Distanța devine \(494{,}66\) metri. Pune detectorul acolo. În sistemul miuonului detectorul vine spre el de la \(494{,}66/1{,}25\simeq395{,}73\) metri. Călătoria încape din nou într-o durată medie proprie. Nu aplici ambele corecții aceluiași drum în același sistem. Alegi cine stă pe loc și folosești lungimea și timpul acelui laborator.

Ce ai număra efectiv? Presupune că, în fiecare interval foarte scurt, aceeași fracțiune dintre particulele rămase dispare. Împarte o viață medie în \(n\) bucăți egale. În modelul pentru intervale mici rămâne fracția \(1-1/n\) după fiecare bucată. După toate rămâne \((1-1/n)^n\). Când faci împărțirea din ce în ce mai fină, produsul se apropie de \(1/e\), unde \(e\) este baza funcției exponențiale. Pentru \(q\) durate medii ai \(e^{-q}\). Această regulă de înmulțire repetată stă și în spatele [legii dezintegrării](nucleara.html).

La detector prezici \(e^{-1}\simeq36{,}79\%\) supraviețuitori. Dacă uiți dilatarea, crezi că au trecut \(2{,}75/2{,}2=1{,}25\) durate medii și prezici \(e^{-1{,}25}\simeq28{,}65\%\). Poți deosebi predicțiile numărând particule. Viteza impusă aici păstrează legătura cu nava. Pentru un miuon atmosferic mult mai rapid, factorul de dilatare poate fi mult mai mare.

## 5. Cum traduci locul și ora unui eveniment

### 5.1. Două raze fixează forma ecuațiilor

Până acum am ales atent cazurile în care două evenimente au loc lângă un singur ceas sau două capete stau pe loc. Un mesaj de navigație pleacă de la un aparat și ajunge la altul. Avem nevoie de o regulă care primește orice pereche \((x,t)\) și dă perechea \((x',t')\) pentru același eveniment.

Originile se întâlnesc la \(x=t=0\). Axele sunt paralele. Cerem ca mutarea întregului experiment mai departe pe axă sau mai târziu să nu schimbe traducerea diferențelor. De exemplu, doi pași identici consecutivi trebuie să dea de două ori schimbarea produsă de unul singur. Pentru pași fracționari procedezi prin împărțire. Presupunând și continuitate, obții o regulă liniară, adică o sumă de coordonate înmulțite cu numere fixe. Un termen ca \(t^2\) ar face ca efectul aceleiași secunde să depindă de ora începerii.

Originea navei are mereu \(x'=0\) și se mișcă pe sol după \(x=vt\). Prin urmare expresia liniară pentru poziție trebuie să fie un multiplu al lui \(x-vt\). Pentru timp păstrăm deocamdată doi coeficienți necunoscuți. Scriem

\[
x'=A(x-vt),\qquad t'=Bt+Cx.
\]

Trimite din origine un impuls înainte. Pe sol \(x=ct\), iar în navă \(x'=ct'\). Introduci aceste valori și împarți la \(ct\) pentru un moment ulterior emisiei. Faci apoi același lucru cu impulsul spre stânga, pentru care \(x=-ct\) și \(x'=-ct'\). Obții, în ordine,

\[
A(1-\beta)=B+cC,\qquad A(1+\beta)=B-cC.
\]

Adunarea elimină \(C\) și dă \(2A=2B\). Prima ecuație minus a doua dă \(-2A\beta=2cC\), deci \(C=-Av/c^2\). Ai găsit locul exact în care poziția intră în calculul orei. Mai lipsește scara \(A\).

Urmărește ceasul din originea navei. Pe traseul lui \(x=vt\), așadar \(t'=At(1-\beta^2)\). Tocmai aici cunoști rezultatul independent, din ceasul cu oglinzi. Timpul propriu al navei este \(t'=t/\gamma\). Cum \(1-\beta^2=1/\gamma^2\), trebuie să ai \(A=\gamma\). Acestea sunt **transformările Lorentz**,

\[
\boxed{x'=\gamma(x-vt),\qquad
t'=\gamma\left(t-\frac{vx}{c^2}\right)}.
\]

Coordonatele perpendiculare rămân \(y'=y\) și \(z'=z\). Verifică unitățile termenului nou. Viteza înmulțită cu o lungime și împărțită la pătratul unei viteze lasă un timp. Inversa o obții schimbând rolurile laboratoarelor. Solul se deplasează cu \(-v\) față de navă, iar pătratul vitezei lasă \(\gamma\) neschimbat,

\[
x=\gamma(x'+vt'),\qquad t=\gamma(t'+vx'/c^2).
\]

### 5.2. O verificare care prinde confuzia dintre ceasuri

Măsurăm în continuare pozițiile în secunde-lumină și timpul în secunde. Numeric, lumina parcurge o unitate de lungime într-o unitate de timp. Poți deci înlocui \(c\) cu unu și \(v\) cu \(0{,}6\) în calculele numerice. Când revii la metri pe secundă, restaurezi toate puterile lui \(c\).

La întâlnirea pilotului cu o baliză aflată la \(x=3\), ceasurile solului indică \(t=5\). Calculezi

\[
x'=1{,}25(3-0{,}6\cdot5)=0,
\qquad t'=1{,}25(5-0{,}6\cdot3)=4.
\]

Pilotul este în originea sa și citește patru secunde, cum cere triunghiul. Aplicând inversa găsești \(1{,}25(0+0{,}6\cdot4)=3\) și \(1{,}25(4+0)=5\). Acum compară două blițuri simultane pe sol. Unul pornește din origine la zero. Celălalt pornește de la \(x=4\) tot la zero. Al doilea are în navă \(x'=5\) și \(t'=-3\). Ora negativă înseamnă că evenimentul precedă întâlnirea originilor după ceasurile navei.

Ai putea încerca să aplici mereu \(t'=t/\gamma\). Pentru al doilea bliț ai obține zero. Regula scurtă a fost dedusă pentru două evenimente de pe traseul aceluiași ceas mobil. Cele două blițuri nu respectă această condiție. Este una dintre cele mai utile verificări înainte să alegi o formulă. Întreabă-te dacă un singur ceas a fost prezent la ambele evenimente.

## 6. Harta pe care distanța și timpul se citesc împreună

### 6.1. Cum desenezi o călătorie

Pe orizontală pune poziția \(x\). Pe verticală pune \(ct\), adică timpul convertit în lungimea parcursă de lumină. Ai aceleași unități pe ambele axe. Un punct arată acum un eveniment. Șirul de evenimente prin care trece un obiect formează **linia lui de univers**. Pentru un ceas fix, poziția nu se schimbă, așa că traseul este vertical. Pentru mișcare uniformă obții o dreaptă înclinată.

```svg
<svg viewBox="0 0 640 356" role="img" aria-label="Diagramă spațiu-timp. Din origine pleacă lumina în ambele sensuri și nava care ajunge la poziția trei la timpul cinci. Linia simultaneității navei trece prin origine.">
<path class="ajutor" d="M37 298 H607 M310 336 V20 M303 30 L310 20 L317 30 M597 291 L607 298 L597 305"/>
<path class="linie punctat" d="M60 48 L310 298 L560 48"/>
<path class="linie2" d="M310 298 L460 48"/>
<path class="ajutor punctat" d="M310 48 H460 V298"/>
<path class="linie2 punctat" d="M310 298 L560 148"/>
<circle class="plin2" cx="460" cy="48" r="5"/>
<text x="275" y="24">ct</text>
<text x="610" y="322">x</text>
<text x="288" y="54">5</text>
<text x="455" y="320">3</text>
<text x="285" y="319">O</text>
<text x="428" y="30">navă</text>
<text x="55" y="32">lumină</text>
<text x="531" y="32">lumină</text>
<text x="506" y="216" class="mic">t′ = 0</text>
<text x="51" y="281" class="mic">t = 0</text>
</svg>
```

O rază de lumină are \(x=ct\) sau \(x=-ct\). De aceea urcă tot atât cât merge lateral. În spațiul cu două direcții orizontale, la fiecare moment ai un cerc de puncte pe care le-a atins lumina. Așezând cercurile unul deasupra altuia obții un con. De aici vine expresia *con de lumină*. Interiorul lui viitor cuprinde evenimentele la care poate ajunge din origine un obiect mai lent decât lumina.

Uită-te la dreapta punctată marcată \(t'=0\). Din ecuația orei, ea trebuie să satisfacă \(ct=\beta x\). La fiecare cinci unități spre dreapta urcă trei. Direcția timpului navei, \(x'=0\), merge trei spre dreapta la fiecare cinci în sus. Dacă ai roti pur și simplu hârtia, axele ar rămâne perpendiculare. Aici se înclină una spre cealaltă, lăsând între ele direcția luminii.

### 6.2. Ce număr rămâne același pe ambele hărți

Pe o hartă de teren, rotirea axelor schimbă coordonatele, dar păstrează suma pătratelor deplasărilor. Încearcă pentru evenimente diferența pătratelor. Scrie \(T=c\Delta t\) și \(X=\Delta x\). Deoarece transformările sunt liniare, ele se aplică și diferențelor. Dezvoltă parantezele,

\[
\begin{aligned}
T'^2-X'^2
&=\gamma^2[(T-\beta X)^2-(X-\beta T)^2]\\
&=\gamma^2[T^2-2\beta TX+\beta^2X^2
-X^2+2\beta XT-\beta^2T^2]\\
&=\gamma^2(1-\beta^2)(T^2-X^2)=T^2-X^2.
\end{aligned}
\]

Termenii amestecați dispar. Celelalte două coordonate spațiale nici nu s-au schimbat. Numim cantitatea păstrată **interval spațiu-timp la pătrat**, cu alegerea de semne

\[
\boxed{\Delta s^2=c^2\Delta t^2-\Delta x^2-\Delta y^2-\Delta z^2}.
\]

Numele de pătrat e convențional aici. Expresia poate fi negativă. Pentru plecare și întâlnirea cu baliza, în unitățile desenului, ai \(5^2-3^2=16\). În navă ai \(4^2-0^2=16\). În sistemul în care evenimentele se întâmplă în același loc rămâne numai \(c^2\Delta\tau^2\). Astfel poți citi timpul propriu al călătorului care merge uniform între ele.

| Eveniment față de origine, în unitățile desenului | Calcul | Ce poate face un semnal plecat din origine |
|---|---|---|
| Baliza, \(x=3,\ t=5\) | \(25-9=16\) | Poate ajunge acolo chiar și mai lent decât lumina |
| Frontul luminos, \(x=5,\ t=5\) | \(25-25=0\) | Ajunge lumina |
| Blițul îndepărtat, \(x=4,\ t=0\) | \(0-16=-16\) | Nu are timp să ajungă |

În ultimul caz ai văzut deja cum ordinea se poate schimba între sisteme. Pentru un eveniment viitor cu \(c\Delta t>|\Delta x|\), termenul \(|v\Delta x/c^2|\) este mai mic decât \(\Delta t\). Transformarea orei nu îi poate schimba semnul. Toate laboratoarele păstrează ordinea unei cauze și a unui efect pe care îl poate produce printr-un semnal fizic.

### 6.3. Ce se întâmplă dacă lansezi un robot din navă

Pilotul lansează o sondă înainte cu viteza \(u'=0{,}6c\) față de navă. Galilei ți-ar da \(1{,}2c\). Folosește două puncte de pe traseul sondei și împarte deplasarea din transformarea inversă la durata din aceeași transformare. Se simplifică \(\gamma\), apoi împarți sus și jos la \(\Delta t'\),

\[
u=\frac{\Delta x'+v\Delta t'}{\Delta t'+v\Delta x'/c^2}
=\boxed{\frac{u'+v}{1+vu'/c^2}}.
\]

Rezultă \(u/c=1{,}2/1{,}36\simeq0{,}882353\). Pentru o rază, \(u'=c\), numărătorul devine \(c(1+v/c)\) și același factor din numitor se simplifică. Recuperezi \(c\). Pentru vitezele robotului din vagon, produsul vitezelor împărțit la \(c^2\) este infim. De aceea adunarea obișnuită merge atât de bine pe teren.

## 7. Gemenii se întâlnesc din nou

### 7.1. Două trasee între aceleași evenimente

Lasă un geamăn lângă originea de pe sol și trimite-l pe celălalt cu nava până la baliza de la trei secunde-lumină. La întâlnire, pilotul întoarce și revine cu aceeași viteză în modul. Idealizăm întoarcerea ca instantanee. Putem aproxima desenul cu o manevră de durată scurtă, păstrând viteza sub cea a luminii. Neglijăm gravitația pentru întreaga poveste.

```svg
<svg viewBox="0 0 640 358" role="img" aria-label="Cele două trasee între plecare și revenire. Liniile de simultaneitate la întoarcere intersectează axa solului la 3,2 și 6,8 secunde.">
<path class="linie" d="M198 316 V36"/>
<path class="linie2" d="M198 316 L282 176 L198 36"/>
<path class="ajutor punctat" d="M198 226.4 L282 176 L198 125.6 M282 176 V316 M198 316 H334"/>
<circle class="plin" cx="198" cy="316" r="4"/>
<circle class="plin" cx="198" cy="36" r="4"/>
<circle class="plin2" cx="282" cy="176" r="5"/>
<text x="80" y="41">10 s</text>
<text x="80" y="131">6,8 s</text>
<text x="80" y="232">3,2 s</text>
<text x="80" y="321">0 s</text>
<text x="220" y="32">revenire</text>
<text x="303" y="181">întoarcere la 5 s pe sol</text>
<text x="302" y="98" class="mic">drumul înapoi</text>
<text x="302" y="262" class="mic">drumul dus</text>
<text x="282" y="340" class="centru mic">3 secunde-lumină</text>
</svg>
```

Pe sol fiecare drum durează \(3/0{,}6=5\) secunde. La revenire ceasul de acasă arată zece. Pilotul adună timpii proprii ai celor două segmente. Pe al doilea deplasarea e negativă, dar pătratul ei este tot pozitiv,

\[
\Delta\tau_{\text{navă}}=\sqrt{5^2-3^2}+\sqrt{5^2-(-3)^2}
=4+4=8\ \mathrm s.
\]

La întâlnire poți pune ceasurile unul lângă altul. Diferența este de două secunde. Dacă ai aplica o singură dată formula intervalului între plecare și revenire, ai găsi zece secunde, fiindcă deplasarea totală e zero. Acela este timpul de pe traseul drept între evenimente. Pilotul a schimbat direcția. Ai pierde din calcul tot ce a făcut între plecare și sosire.

### 7.2. Ce spune pilotul despre ceasul rămas acasă

Aici apare paradoxul. Pe fiecare segment pilotul consideră că geamănul de pe sol se mișcă și că ceasul lui merge mai lent. În cele patru secunde de la bord ar trebui să-i atribuie numai \(4/1{,}25=3{,}2\) secunde. De două ori atât dă \(6{,}4\), nicidecum zece. Unde sunt secundele lipsă?

Ia evenimentul întoarcerii și trasează toate evenimentele pe care pilotul le consideră simultane cu el chiar înainte de manevră. În unitățile desenului, condiția \(\Delta t'=0\) înseamnă \(\Delta t=\beta\Delta x\). De la baliză până la sol ai \(\Delta x=0-3=-3\). Pe axa solului ajungi la

\[
t_{\text{dus}}=5+0{,}6(-3)=3{,}2\ \mathrm s.
\]

Imediat după manevră sistemul pilotului are viteza opusă. Trasează noua dreaptă prin același eveniment,

\[
t_{\text{întors}}=5-0{,}6(-3)=6{,}8\ \mathrm s.
\]

Pilotul a schimbat ce eveniment îndepărtat numește „acum”. Diferența \(6{,}8-3{,}2=3{,}6\) completează exact socoteala, \(3{,}2+3{,}6+3{,}2=10\). Niciun ceas de acasă nu a sărit. Nici imaginea primită prin telescop nu sare. Fotoni emiși succesiv sosesc succesiv. Schimbarea privește felul în care pilotul atribuie ore evenimentelor aflate departe.

Dacă întoarcerea durează, împarți călătoria în porțiuni suficient de scurte încât viteza să fie aproape constantă pe fiecare. Aduni duratele proprii și micșorezi porțiunile. Limita unei asemenea sume se numește *integrală*. Notația \(dt\) reprezintă un interval elementar, iar \(v(t)\) viteza din acel moment. În spațiu-timp fără gravitație,

\[
\tau=\int_{\text{plecare}}^{\text{sosire}}
\sqrt{1-v(t)^2/c^2}\,dt.
\]

În [Calcul](calcul.html) poți vedea cum suma ariilor dreptunghiurilor tot mai înguste devine aria de sub o curbă. Aici înălțimea dreptunghiului este raportul dintre ritmul ceasului mobil și cel al laboratorului. Pentru o orbită circulară modulul vitezei rămâne constant chiar dacă direcția se schimbă neîncetat. Vei putea scoate factorul din integrală. Mai trebuie însă să afli cum influențează gravitația înălțimea acelor dreptunghiuri.

## 8. Câtă energie trebuie să dai navei

### 8.1. Cum găsești o mărime care se conservă

Pe teren, dacă două cărucioare se ciocnesc, te ajută să urmărești produsul dintre masă și viteză. Acesta este impulsul mecanic în aproximația vitezelor mici. Are direcție. Dacă un cărucior merge spre stânga, contribuția sa pe axa orientată spre dreapta este negativă. Pentru un sistem izolat, suma impulsurilor înainte și după interacțiune este aceeași. Spunem că impulsul se conservă.

La viteza navei ai un motiv să verifici produsul \(mv\). Viteza este o deplasare împărțită la o durată. Tocmai ai descoperit că atunci când schimbi laboratorul, durata din numitor se amestecă cu deplasarea. Dacă ai mai multe corpuri, fiecare va avea alt numitor. Cum poți obține o regulă simplă pentru suma lor?

Privește un fragment de traseu. Perechea \((c\,dt,dx)\) se transformă liniar, exact cum ai calculat pentru interval. Împarte ambele componente la aceeași durată proprie \(d\tau\), asupra căreia laboratoarele sunt de acord. Înmulțește cu masa \(m\) măsurată în repaus. Cum \(dt/d\tau=\gamma\) și \(dx/dt=v\), rezultă perechea

\[
\left(mc\frac{dt}{d\tau},m\frac{dx}{d\tau}\right)
=(\gamma mc,\gamma mv).
\]

Avantajul e concret. Dacă două sume de asemenea perechi sunt egale într-un laborator, aplicarea aceleiași transformări liniare fiecărei perechi păstrează egalitatea în orice alt laborator. Componenta spațială devine \(mv\) la viteze mici. Alegem deci pentru impulsul unei particule libere

\[
\boxed{p=\gamma mv}.
\]

Am identificat o mărime compatibilă cu simetria și cu mecanica obișnuită. Conservarea întregii perechi în interacțiuni izolate este o lege fizică suplimentară. Nu o poți demonstra doar redesenând axele. Într-un sistem cu radiație trebuie să contabilizezi și ceea ce transportă radiația.

La viteza navei, pentru fiecare kilogram de masă ai \(p/(mc)=1{,}25\cdot0{,}6=0{,}75\). Valoarea newtoniană ar fi \(0{,}6\). Când apropii viteza de \(c\), numitorul din \(\gamma\) se apropie de zero. Oricât impuls finit ai da unui corp cu masă pozitivă, nu îi ajunge pentru a atinge viteza luminii.

### 8.2. Cum recunoști energia în componenta de timp

O forță în direcția deplasării transferă energie. Pentru o deplasare mică \(dx\), lucrul mecanic este \(dK=F\,dx\), unde \(K\) înseamnă energia de mișcare. Forța \(F\) măsoară ritmul în care schimbi impulsul, \(F=dp/dt\). Înlocuind, obții o rețetă care funcționează și când viteza variază,

\[
dK=\frac{dp}{dt}\,dx=v\,dp.
\]

În loc să derivăm o rădăcină complicată, numește prima componentă a perechii înmulțită cu \(c\) prin litera \(E=\gamma mc^2\). Are unități de masă ori viteză la pătrat, adică de energie. Verifică dacă variația ei coincide cu lucrul mecanic. Din cele două expresii,

\[
E^2-p^2c^2=\gamma^2m^2c^4(1-v^2/c^2)=m^2c^4.
\]

Păstrează masa constantă și schimbă puțin impulsul. Pentru orice număr \(a\), diferența \((a+da)^2-a^2\) este \(2a\,da+(da)^2\). În raport cu primul termen, al doilea devine neglijabil când micșorezi pasul, pentru \(a\ne0\). Aceasta este ideea derivatei pătratului. Aplicată relației de mai sus, dă

\[
2E\,dE=2pc^2\,dp,\qquad
dE=\frac{pc^2}{E}\,dp=\frac{\gamma mvc^2}{\gamma mc^2}\,dp
=v\,dp.
\]

Așadar \(E\) crește exact cu energia pe care o dai corpului prin lucru mecanic. În repaus \(p=0\) și luăm rădăcina pozitivă. Scăzând valoarea inițială din cea finală obții energia de mișcare,

\[
\boxed{E_0=mc^2,\qquad E=\gamma mc^2,\qquad K=(\gamma-1)mc^2}.
\]

De ce păstrăm termenul de repaus dacă la accelerare el se scade? Pentru un corp cu masă fixă, lucrul mecanic singur ar permite să alegi arbitrar nivelul zero. Dar perechea pe care am construit-o trebuie să se transforme împreună în orice laborator. În sistemul propriu, componenta spațială e zero. Transformarea inversă a perechii \((E_0/c,0)\) dă impulsul \(\gamma vE_0/c^2\). Ca acesta să fie \(\gamma mv\) pentru orice viteză, trebuie să ai \(E_0=mc^2\). Dacă într-o reacție se schimbă masele particulelor, nu mai poți arunca termenii de repaus din bilanț.

La bord ia drept exemplu o piesă de un kilogram. În laborator are energia totală \(1{,}25mc^2\) și energia de mișcare \(0{,}25mc^2\). Cum \(c^2=89\,875\,517\,873\,681\,764\ \mathrm{m^2/s^2}\), partea de mișcare este aproximativ \(2{,}247\cdot10^{16}\) jouli. Un joule este un kilogram înmulțit cu un metru pătrat pe secundă la pătrat. Calculul privește piesa. Nu include energia consumată ca să accelerezi motorul, combustibilul și restul navei.

### 8.3. O aproximație pe care o vei folosi pe orbită

Când \(a\) este mult mai mic decât unu în modul, încearcă să aproximezi \(\sqrt{1+a}\) prin \(1+ka\). Ridicând la pătrat obții \(1+2ka+k^2a^2\). Ca termenul de gradul întâi să fie chiar \(a\), alegi \(k=1/2\). Eroarea rămasă în pătrat este \(a^2/4\). La fel, \((1-a)(1+a)=1-a^2\), deci inversul lui \(1-a\) este aproximativ \(1+a\).

Cu \(a=-v^2/c^2\), aceste două observații dau

\[
\sqrt{1-v^2/c^2}\simeq1-\frac{v^2}{2c^2},
\qquad \gamma\simeq1+\frac{v^2}{2c^2}.
\]

Înlocuiești în \(K\) și recuperezi \(mv^2/2\). Pentru navă ar ieși \(0{,}18mc^2\) în loc de \(0{,}25mc^2\). Ai un exemplu în care aproximația costă mult. Pe orbită vom calcula raportul înainte să decidem dacă merită păstrați termenii următori.

## 9. Două ceasuri la înălțimi diferite

### 9.1. Ce simte un accelerometru

Imaginează-ți o cabină fără ferestre. Prinzi o greutate între arcuri și măsori cât se deplasează față de carcasă. Ai construit, în principiu, un accelerometru. În repaus pe sol, podeaua susține carcasa, iar arcurile trebuie să susțină greutatea. Într-o cabină care cade liber, și carcasa, și greutatea cad împreună. Arcurile revin spre poziția lor fără sarcină. Același principiu este discutat în [Cum merg senzorii](senzori.html).

Mută acum cabina departe de orice planetă. Pornește un motor care o accelerează în sus. Greutatea liberă ar continua pe traiectoria inițială. Podeaua vine spre ea și arcurile trebuie din nou să o împingă. Pentru o cabină suficient de mică și un experiment suficient de scurt, poți reproduce efectele locale ale sprijinului pe sol alegând bine accelerația motorului. Aceasta este ideea [principiului echivalenței](https://www.einstein-online.info/en/spotlight/equivalence_principle/).

„Local” contează. Lasă să cadă două bile aflate la aceeași înălțime, dar depărtate lateral. Amândouă cad aproximativ către centrul Pământului. Direcțiile converg ușor. Dacă ai instrumente destul de precise, detectezi apropierea lor chiar în cabina care cade. Vom reveni la această diferență după ce folosim cabina pentru a compara ceasuri.

### 9.2. Un semnal urcă până la tavan

Fixează la podea o sursă care trimite creste de undă la intervale regulate. Numărul de creste pe secundă este **frecvența** \(f\). La tavan, la înălțimea \(H\), montează un receptor. Analizează cabina accelerată dintr-un laborator care se mișcă odată cu ea exact la momentul emisiei. În acel moment, în acest laborator, sursa este în repaus.

```text
  tavan la sosire     ─────────●─────────   ▲ viteză câștigată
                               ▲
  tavan la emisie     ─────────┼─────────
                               │
                               │ lumină
                               │
  podea la emisie     ─────────●─────────   ▲ accelerație
```

Scrie \(g\) pentru accelerația cabinei, adică viteza câștigată în fiecare secundă. Până la tavan lumina face aproximativ \(H/c\). La recepție tavanul se îndepărtează cu \(w\simeq gH/c\). Folosim un interval atât de scurt încât \(w/c\) este foarte mic. Deplasarea tavanului modifică durata, dar efectul acestei modificări asupra raportului \(w/c\) apare abia la ordinul următor.

Dacă două creste sunt separate prin lungimea \(\lambda\), peste un punct fix trec \(c/\lambda\) creste pe secundă. Un detector care se îndepărtează întâlnește în timpul laboratorului \((c-w)/\lambda\) creste pe secundă. Acesta este un calcul de întâlnire între traiectorii. În propriul sistem detectorul măsoară tot \(c\) pentru lumină. Conversia duratei la ceasul detectorului aduce un factor \(\gamma(w)\), care diferă de unu abia printr-un termen în \(w^2/c^2\). La precizia aleasă,

\[
\frac{f_{\text{sus}}}{f_{\text{emis jos}}}
\simeq\frac{c-w}{c}
\simeq1-\frac{gH}{c^2}.
\]

Semnalul de jos sosește cu frecvență mai mică. Pentru lumină vizibilă, o scădere a frecvenței deplasează spectrul spre capătul roșu. Efectul poartă numele de **deplasare gravitațională spre roșu** și când semnalul este radio. Prin echivalență, aceeași comparație se aplică local într-un turn sprijinit pe sol.

De ce înseamnă asta că ceasul de sus merge mai repede? Lasă sursa să emită câte un impuls la fiecare tic al ceasului de jos. Într-un turn nemișcat, fiecare impuls urmează același drum în aceleași condiții. Dacă ceasul de sus numără mai multe ticuri proprii între sosiri, îi atribuie ceasului de jos o frecvență mai mică. Pentru raportul timpilor proprii inversezi fracția precedentă,

\[
\frac{\Delta\tau_{\text{sus}}}{\Delta\tau_{\text{jos}}}
\simeq1+\frac{gH}{c^2}.
\]

Acest semn va decide rezultatul GPS. [Comparațiile de ceasuri atomice de la JILA și NIST](https://www.nist.gov/news-events/news/2022/02/jila-atomic-clocks-measure-einsteins-general-relativity-millimeter-scale) au măsurat chiar diferența de ritm între regiuni aflate la înălțimi diferite într-un ansamblu de atomi.

### 9.3. Cum urci până la satelit fără să presupui că gravitația e constantă

Avem nevoie de două date despre Pământ. Alegem o sferă cu raza medie \(R=6\,371\ \mathrm{km}\). Folosim produsul dintre constanta gravitației \(G\) și masa Pământului \(M\), notat \(\mu=GM\), rotunjit la \(398\,600\ \mathrm{km^3/s^2}\). Valorile sunt în [coloana pentru Pământ din tabelul comparativ NASA](https://nssdc.gsfc.nasa.gov/planetary/factsheet/marsfact.html). În metri folosim \(R=6\,371\,000\ \mathrm m\) și \(\mu=3{,}98600\cdot10^{14}\ \mathrm{m^3/s^2}\), fiindcă un kilometru cub conține \(1000^3\) metri cubi.

În modelul gravitației lui Newton, accelerația la distanța \(r\) de centrul sferei este \(g(r)=\mu/r^2\). La sol găsești \(g(R)\simeq9{,}82024\ \mathrm{m/s^2}\). Pentru un turn de un metru, semnalul urcă în aproximativ \(3{,}336\) miliardimi de secundă. Diferența relativă de ritm este \(9{,}82024/c^2\simeq1{,}093\cdot10^{-16}\). Modelul sferic ignoră rotația și forma reală a Pământului.

Ca să ajungi pe orbită, imaginează-ți un șir de turnuri scurte. În fiecare folosești gravitația locală. Rapoartele de ritm se înmulțesc. Pentru două corecții foarte mici \(a,b\), produsul \((1+a)(1+b)=1+a+b+ab\) îți arată de ce poți aduna corecțiile la prima aproximație. Suma pe înălțime devine

\[
\frac{\Delta\tau_{\text{sus}}-\Delta\tau_{\text{jos}}}
{\Delta\tau_{\text{jos}}}
\simeq\frac{1}{c^2}\int_R^r\frac{\mu}{u^2}\,du.
\]

Litera \(u\) este distanța de la centru la etajul curent. Poți calcula suma fără să știi pe dinafară vreo integrală. Pentru un pas mic \(\ell\),

\[
\frac{1}{u}-\frac{1}{u+\ell}
=\frac{\ell}{u(u+\ell)}\simeq\frac{\ell}{u^2}.
\]

Când aduni, fiecare capăt de sus apare cu semn opus în pasul următor. Rămân numai primul și ultimul. Numim \(\Phi(r)=-\mu/r\) **potențial gravitațional**. Diferența sa este lucrul pe kilogram necesar pentru a urca încet, fără câștig de viteză. Alegerea lui zero foarte departe de Pământ explică semnul negativ. Obții

\[
\boxed{\frac{\Delta\tau_{\text{sus}}-\Delta\tau_{\text{jos}}}
{\Delta\tau_{\text{jos}}}\simeq
\frac{\Phi(r)-\Phi(R)}{c^2}
=\frac{\mu}{c^2}\left(\frac1R-\frac1r\right)}.
\]

Până aici am comparat două ceasuri ținute pe loc. Satelitul tocmai prin mișcare se menține pe orbită. Înainte de a introduce viteza, merită să înțelegi de ce formula de mai sus și triunghiul cu oglinzi sunt două părți din aceeași geometrie.

## 10. Când harta însăși depinde de loc

### 10.1. Ce înseamnă curbura

Pe o foaie poți trasa două drepte paralele și distanța dintre ele rămâne constantă. Pe un glob, pornește de la ecuator cu două trasee perpendiculare pe el, amândouă spre nord. Fiecare urmează drumul cel mai drept posibil pe suprafață, fără viraj local. Totuși se întâlnesc la pol. Ai putut detecta proprietatea suprafeței urmărind distanța dintre trasee, fără să privești globul din afară.

În spațiu-timp, reperul fizic pentru mersul liber este un corp asupra căruia nu acționează un motor, un cablu sau o podea. Traseul lui se numește **geodezică**. Într-un laborator mic aflat în cădere liberă, acesta este local traseul drept din relativitatea specială. Comparând laboratoare vecine descoperi că direcțiile lor de cădere se schimbă. Diferențele dintre accelerațiile de cădere se numesc efecte de maree. Ele sunt o modalitate de a măsura curbura.

Pentru două bile aliniate vertical, bila mai apropiată de centru cade mai puternic. Pentru o separare mică \(\ell\), diferența modulelor accelerațiilor este

\[
\mu\left(\frac1{r^2}-\frac1{(r+\ell)^2}\right)
=\mu\frac{2r\ell+\ell^2}{r^2(r+\ell)^2}
\simeq\frac{2\mu\ell}{r^3}.
\]

Perechea se întinde radial, în timp ce bilele separate lateral tind să se apropie. Poți elimina local accelerația comună lăsând cabina să cadă. Nu poți elimina din întreaga cabină variația de la un capăt la celălalt. Acesta este sensul fizic al limitei din principiul echivalenței.

### 10.2. Regula de măsurare din jurul unei sfere

O **metrică** este rețeta după care transformi mici diferențe de coordonate în intervale măsurabile. În plan, cu axe perpendiculare, ai folosit \(dx^2+dy^2\). Dacă descrii același plan prin rază și unghi, o mică rotire \(d\varphi\) la raza \(r\) parcurge arcul \(r\,d\varphi\). Măsurăm unghiul în radiani, adică prin raportul dintre arc și rază. Pitagora dă acum \(dr^2+r^2d\varphi^2\). Apariția lui \(r\) într-o formulă nu demonstrează singură curbura.

În jurul unei sfere folosește unghiul \(\theta\) măsurat de la axa polară și unghiul \(\varphi\) în jurul ei. Cercul pe care te miști când schimbi numai \(\varphi\) are raza \(r\sin\theta\), din triunghiul făcut cu axa polară. Combinăm cele două deplasări unghiulare prin notația \(d\Omega^2=d\theta^2+\sin^2\theta\,d\varphi^2\). Pe ecuator, cu \(\theta\) fix, rămâne \(d\varphi^2\).

În exteriorul unui corp sferic fără rotație și fără sarcină electrică, în vid, o soluție a ecuațiilor gravitației lui Einstein este [geometria Schwarzschild](https://jila.colorado.edu/~ajsh/courses/bh/schwp.html). Scriem \(r_s=2GM/c^2\). Alegem \(r\) astfel încât circumferința unui cerc mare să fie \(2\pi r\), iar \(t\) să coincidă cu timpul unui ceas static foarte departe. Cu semnele folosite la interval,

\[
\boxed{ds^2=\left(1-\frac{r_s}{r}\right)c^2dt^2
-\frac{dr^2}{1-r_s/r}-r^2d\Omega^2}.
\]

Aici preluăm o soluție exactă. Principiul echivalenței și turnurile nu sunt suficiente ca să deducem coeficientul radial. În demonstrația completă, simetria sferică permite să scrii două funcții necunoscute ale razei, una lângă timp și alta lângă deplasarea radială. Ecuațiile lui Einstein în vid le leagă între ele. Condiția ca foarte departe să recuperezi geometria plată și gravitația lui Newton fixează constantele. Am omis calculul curburii din derivatele acestor funcții și rezolvarea ecuațiilor rezultate.

Poți însă verifica direct predicția pentru un ceas susținut. Cum toate coordonatele spațiale sunt fixe, \(ds^2=c^2d\tau^2\) îți dă

\[
\frac{d\tau}{dt}=\sqrt{1-\frac{2\mu}{rc^2}}
\simeq1-\frac{\mu}{rc^2}=1+\frac{\Phi(r)}{c^2}.
\]

Împarte ritmul de sus la cel de jos și folosește aproximația pentru invers. Recuperezi diferența de potențial din turnuri. Pentru mișcare circulară pe ecuator, \(dr=0\), dar unghiul se schimbă. Cu viteza de coordonate \(v=r\,d\varphi/dt\), împarți întreaga metrică la \(c^2dt^2\),

\[
\frac{d\tau}{dt}
=\sqrt{1-\frac{2\mu}{rc^2}-\frac{v^2}{c^2}}
\simeq1-\frac{\mu}{rc^2}-\frac{v^2}{2c^2}.
\]

Acum vezi de ce avem voie să adunăm cele două corecții la precizia urmărită. Ele apar sub aceeași rădăcină. Într-un câmp puternic nu mai poți păstra doar primii termeni.

### 10.3. Orizontul și undele gravitaționale

Pentru masa Pământului, \(r_s=2\mu/c^2\simeq8{,}870\ \mathrm{mm}\). Nu există un orizont la această distanță în interiorul Pământului. Ai folosit o soluție pentru exterior, iar materia planetei se întinde mult dincolo de acea rază. Imaginează-ți în schimb o gaură neagră sferică, pentru care soluția de vid ajunge până la \(r_s\).

Pentru lumina radială, \(ds^2=0\) și \(d\Omega=0\). În exterior deduci \(|dr/dt|=c(1-r_s/r)\). Raportul tinde spre zero lângă \(r_s\). Este o viteză în coordonatele alese. Un observator local în cădere liberă măsoară tot \(c\). Coordonatele folosite devin nepotrivite chiar la orizont. În coordonate care trec lin prin el, poți urmări razele și în interior. Acolo până și lumina orientată spre exterior înaintează în viitor spre raze mai mici. Aceasta este proprietatea fizică a [orizontului unei găuri negre](https://jila.colorado.edu/~ajsh/courses/bh/schwp.html). Formula exterioară singură nu dovedește ce se întâmplă după traversare.

Dacă distribuția materiei se schimbă, geometria poate avea și perturbații care se propagă. O **undă gravitațională** modifică ritmic separarea unor corpuri libere. Pentru o orientare potrivită, un inel de particule se alungește pe o direcție și se strânge pe cea perpendiculară, apoi rolurile se schimbă. [LIGO compară cu lumină drumurile din două brațe perpendiculare](https://ligo.org/gravitational-wave-science/). Recunoști ideea interferometrului de la început.

În modelul unei unde slabe, cu brațe scurte față de lungimea undei, scrie coeficienții spațiali de-a lungul brațelor ca \(1+h_+\) și \(1-h_+\). Litera \(h_+\) reprezintă amplitudinea fără unități a uneia dintre orientările undei. Lungimea implică rădăcina coeficientului. Rezultă \(\Delta L_x/L\simeq h_+/2\) și \(\Delta L_y/L\simeq-h_+/2\). Dacă alegi pentru exercițiu \(h_+=10^{-21}\) și câte un kilometru pe braț, schimbarea fiecăruia este de \(5\cdot10^{-19}\) metri în modul. Diferența se dublează. Acesta este un exemplu ales pentru calcul, fără a atribui valorile unui eveniment observat. Pentru GPS revenim la geometria aproape staționară a Pământului.

## 11. Cât câștigă într-o zi ceasul unui satelit GPS

### 11.1. De la altitudine la viteză

Revenim la teren. [GPS.gov indică o altitudine de aproximativ \(20\,200\ \mathrm{km}\)](https://www.gps.gov/space-segment) pentru sateliții sistemului. Alegem o orbită circulară la această altitudine \(h\) și un ceas de referință fix pe suprafața sferei fără rotație. Comparăm ce ar indica ceasurile ideale dacă ar fi lăsate să meargă liber. O zi a ceasului de referință va însemna \(D=24\cdot60\cdot60=86\,400\) secunde.

```svg
<svg viewBox="0 0 640 342" role="img" aria-label="Secțiune la scară prin Pământ și orbita circulară. Raza până la satelit include raza Pământului și altitudinea. Viteza este tangentă.">
<circle class="ajutor punctat" cx="197" cy="170" r="150"/>
<circle class="plin3" cx="197" cy="170" r="35.966"/>
<circle class="linie" cx="197" cy="170" r="35.966"/>
<path class="linie" d="M197 170 H233 M233 163 V177"/>
<path class="linie2" d="M233 170 H347 M347 170 V63 M340 74 L347 63 L354 74"/>
<circle class="plin" cx="197" cy="170" r="4"/>
<circle class="plin2" cx="347" cy="170" r="6"/>
<text x="209" y="158" class="mic">R</text>
<text x="288" y="155" class="centru">h</text>
<text x="369" y="77">viteză</text>
<text x="369" y="176">satelit</text>
<text x="197" y="231" class="centru">Pământ</text>
<text x="370" y="255">r = R + h</text>
<text x="370" y="282">r = 26 571 km</text>
</svg>
```

Prima capcană este să pui altitudinea în formula gravitației. Forța depinde de distanța până la centru. În calcul folosim

\[
r=R+h=6\,371+20\,200=26\,571\ \mathrm{km}.
\]

De ce are nevoie satelitul de o accelerație dacă viteza sa are modul constant? Desenează săgețile vitezei în două puncte apropiate de pe cerc. Fiecare este perpendiculară pe raza locală. Unghiul dintre săgeți este deci același cu unghiul dintre raze. Mută săgețile cu cozile în același punct. Triunghiul lor și triunghiul razelor au laturile proporționale, fiindcă ambele sunt isoscele cu același unghi la vârf.

Numind \(|\Delta\vec v|\) lungimea diferenței dintre săgeți și \(\Delta l\) coarda dintre poziții, ai \(|\Delta\vec v|/v=\Delta l/r\). Împarte la durata pasului. Când pasul devine foarte scurt, coarda se confundă la prima aproximație cu arcul, deci \(\Delta l/\Delta t\) tinde la \(v\). Accelerația necesară pentru mișcarea pe cerc este \(v^2/r\), orientată spre centru. Gravitația o asigură,

\[
\frac{v^2}{r}=\frac{\mu}{r^2},
\qquad \boxed{v=\sqrt{\frac{\mu}{r}}}
=\sqrt{\frac{3{,}98600\cdot10^{14}}{26\,571\,000}}
\simeq3\,873{,}15\ \mathrm{m/s}.
\]

Am folosit mecanica lui Newton pentru orbită. Corecțiile mici ale vitezei ar intra într-un termen deja împărțit la \(c^2\). Pentru precizia acestui exemplu e suficient. Raportul \(v/c\simeq1{,}292\cdot10^{-5}\) este atât de mic încât poți folosi dezvoltarea rădăcinii din secțiunea despre energie.

### 11.2. Două semne opuse

Alegem semnul pozitiv când ceasul de sus câștigă timp. Pentru mișcare, folosește ceasul cu oglinzi. Într-un interval \(D\), ceasul mobil acumulează aproximativ \(D(1-v^2/(2c^2))\). Scazi \(D\) și înlocuiești \(v^2=\mu/r\),

\[
\delta t_v=-D\frac{\mu}{2rc^2}
=86\,400\cdot(-8{,}34561\cdot10^{-11})\ \mathrm s
\simeq\boxed{-7{,}21\ \mathrm{\mu s}}.
\]

Pentru gravitație, potențialul la suprafață este \(-62\,564\,746{,}51\ \mathrm{m^2/s^2}\), iar la satelit \(-15\,001\,317{,}23\ \mathrm{m^2/s^2}\). Scăzând primul din al doilea obții o creștere de \(47\,563\,429{,}28\ \mathrm{m^2/s^2}\). Împarți la \(c^2\) și înmulțești cu durata zilei,

\[
\delta t_g=D\frac{\mu}{c^2}\left(\frac1R-\frac1r\right)
=86\,400\cdot5{,}29215\cdot10^{-10}\ \mathrm s
\simeq\boxed{+45{,}72\ \mathrm{\mu s}}.
\]

Prin adunare, o parte din avans este consumată de mișcare. Păstrăm cifrele interne până la sfârșit. Zecimalele suplimentare servesc la reproducerea calculului pentru modelul ales.

| Efect într-o zi | Timp câștigat de ceasul orbital | Timp înmulțit cu \(c\) |
|---|---:|---:|
| Mișcare | \(-7{,}2106\ \mathrm{\mu s}\) | \(-2\,161{,}69\ \mathrm m\) |
| Gravitație | \(+45{,}7241\ \mathrm{\mu s}\) | \(+13\,707{,}75\ \mathrm m\) |
| Împreună | \(+38{,}5135\ \mathrm{\mu s}\) | \(+11\,546{,}07\ \mathrm m\) |

Ultima coloană convertește abaterea ceasului în lungime. Pentru eroarea introdusă în distanța măsurată trebuie să schimbi semnul, deoarece ora de emisie se scade. Dacă folosești ora prea mare, drumul aparent iese prea scurt. Dacă ai corecta numai mișcarea, ai lăsa necompensată întreaga contribuție gravitațională.

### 11.3. La ce înălțime se anulează?

Combină fracțiile înainte de a introduce numere. Obții diferența relativă de ritm

\[
\epsilon=\frac{\delta t_g+\delta t_v}{D}
=\frac{\mu}{c^2}\left(\frac1R-\frac{3}{2r}\right).
\]

Când \(\epsilon=0\), înmulțești cu \(2rR\) și găsești \(2r=3R\). Altitudinea corespunzătoare este \(h=r-R=R/2=3\,185{,}5\ \mathrm{km}\). Mai jos, pentru orbite circulare în modelul nostru, mișcarea cântărește mai mult. Mai sus, diferența gravitațională câștigă. Dacă ai ține ceasul suspendat la aceeași înălțime cu un motor, viteza orbitală ar dispărea din calcul. Altitudinea singură determină răspunsul aici doar pentru că ai impus orbita circulară.

Pornește de la \(20\,200\ \mathrm{km}\), coboară până la anularea sumei și urmărește cum se schimbă \(c\Delta t\), ținând minte că o abatere comună se poate absorbi în ceasul receptorului și nu indică direct eroarea de poziție.

[[DEMO:gps]]

În sistemul real se folosește o scară comună de timp raportată la o suprafață de referință a Pământului în rotație. Ritmul nominal al oscilatorului de la bord este micșorat înainte de utilizarea pe orbită. [ESA explică reglajul și corecția periodică pentru orbite eliptice](https://gssc.esa.int/navipedia/index.php/Relativistic_Clock_Correction). Pe o elipsă se schimbă atât distanța de la centru, cât și viteza. O corecție constantă rezolvă doar partea medie. [Neil Ashby explică alegerea suprafeței de referință](https://link.springer.com/article/10.12942/lrr-2003-1). Ea se numește *geoid* și aproximează nivelul mediu al mării. De-a lungul ei, efectul gravitației și cel al vitezei date de rotația Pământului se combină astfel încât ceasurile fixe față de sol merg în același ritm, la precizia modelului. De aceea nu trebuie să programezi într-un receptor o a doua scădere a celor \(38{,}5\) microsecunde pe zi peste un semnal deja compensat.

## 12. Cum găsește receptorul poziția din patru semnale

### 12.1. Ce măsoară de fapt antena

Imaginează-ți o bandă lungă cu un desen neregulat de liniuțe. Ai o copie a desenului. Suprapui copia peste banda primită și o deplasezi până când liniuțele coincid. Deplasarea necesară îți spune cât a întârziat modelul. În receptor, desenul este o succesiune cunoscută de simboluri. Pentru fiecare deplasare încercată poți aduna puncte când simbolurile coincid și scădea când diferă. Acest scor de potrivire în funcție de decalaj se numește *corelație*. [ESA prezintă măsurarea după cod și sursele de întârziere](https://gssc.esa.int/navipedia/index.php/GNSS_Basic_Observables).

Dacă modelul se repetă, potrivirea îți dă inițial poziția în interiorul unei repetări. Ai nevoie și de informația de timp din mesaj ca să identifici momentul emisiei. Tot din datele de navigație calculezi unde se afla satelitul atunci. Lista parametrilor care descriu traiectoria sa se numește *efemeridă*.

De ce contează cuvântul „atunci”? Pentru un satelit exact deasupra robotului la emisie, în aproximația noastră drumul semnalului are \(20\,200\,000\) metri. Lumina face

\[
\Delta t=\frac{20\,200\,000}{299\,792\,458}
\simeq0{,}067380\ \mathrm s.
\]

În acest interval satelitul parcurge pe orbită \(3\,873{,}15\cdot0{,}067380\simeq261\) metri. Acești metri sunt deplasarea satelitului de-a lungul orbitei. Cât se schimbă distanța până la tine depinde de direcția mișcării față de linia de vizare. Dacă lucrezi cu axe fixate de Pământ, ele se rotesc și în timpul propagării. Trebuie să exprimi ambele poziții în aceleași axe. [Algoritmul ESA pentru coordonatele satelitului](https://gssc.esa.int/navipedia/index.php/Satellite_Coordinates) arată unde intră această rotație.

Pune acum toate ceasurile în ecuație. Ora corectă de recepție este \(t_r\), dar receptorul afișează \(t_r+\delta t_R\). Satelitul cu indicele \(i\) a emis la \(t_i\), dar mesajul îi atribuie ora \(t_i+\delta t_i\). Înmulțește diferența citită cu \(c\),

\[
P_i=c[(t_r+\delta t_R)-(t_i+\delta t_i)]
=d_i+c\delta t_R-c\delta t_i.
\]

Am scris \(d_i=c(t_r-t_i)\) în aproximația propagării directe în vid. Valoarea \(P_i\) se numește **pseudodistanță** fiindcă include abaterile ceasurilor. În realitate se mai adaugă întârzieri în atmosfera neutră și în regiunea cu particule încărcate, numită ionosferă. Semnalele reflectate de clădiri pot încurca și ele potrivirea codului. Vom presupune că am corectat sau eliminat aceste efecte și am aplicat corecțiile disponibile pentru sateliți.

### 12.2. De ce ai nevoie de încă o ecuație

Scrie \(b=c\delta t_R\). Acum abaterea ceasului receptorului este exprimată în metri, la fel ca poziția. Pentru a ușura notația folosim în continuare \(P_i\) pentru valorile corectate. Dacă receptorul este în \((x,y,z)\) și satelitul la emisie în \((X_i,Y_i,Z_i)\), aplici Pitagora întâi în plan și apoi între diagonala planului și diferența de înălțime. Rezultă sistemul

\[
\boxed{P_i=\sqrt{(x-X_i)^2+(y-Y_i)^2+(z-Z_i)^2}+b,
\qquad i=1,2,3,4.}
\]

Dacă ai cunoaște \(b\), fiecare emițător ți-ar cere să stai pe o sferă de rază \(P_i-b\). Două sfere care se taie obișnuit dau un cerc. O a treia poate lăsa două puncte. Când nu știi ora, toate razele se pot modifica împreună. A patra măsurătoare aduce o condiție pentru a determina local și această modificare.

Numărul ecuațiilor este doar începutul. Dacă primești de două ori aceeași informație, nu ai câștigat o direcție nouă. Chiar și cu patru ecuații independente local pot exista soluții îndepărtate pe care le deosebești prin poziția aproximativă și condițiile fizice. Dacă emițătorii sunt strânși într-o mică zonă a cerului, o deplasare a receptorului în direcția lor seamănă cu o schimbare comună a tuturor distanțelor. Atunci o eroare mică poate muta mult soluția.

### 12.3. Cum scoți necunoscutele de sub radical pentru un pas

Alege o poziție provizorie \((x_0,y_0,z_0)\) și un decalaj \(b_0\). Calculează distanța geometrică \(d_{i0}\) până la fiecare satelit din acel punct. Diferența dintre măsurătoare și predicție se numește *reziduu*,

\[
e_i=P_i-(d_{i0}+b_0).
\]

Cauți mici corecții \(\delta x,\delta y,\delta z,\delta b\). Pentru a vedea cum se schimbă distanța, scrie \(a=x_0-X_i\), \(q=y_0-Y_i\), \(s=z_0-Z_i\). După mutare ai

\[
(d_{i0}+\delta d_i)^2=(a+\delta x)^2+(q+\delta y)^2+(s+\delta z)^2.
\]

Dezvoltă pătratele. Se anulează \(d_{i0}^2=a^2+q^2+s^2\). Lasă deoparte deocamdată pătratele corecțiilor, împarte la \(2d_{i0}\) și adaugă schimbarea ceasului. Rezultă

\[
\boxed{\frac{a}{d_{i0}}\delta x+\frac{q}{d_{i0}}\delta y+
\frac{s}{d_{i0}}\delta z+\delta b\simeq e_i}.
\]

Ai făcut o **liniarizare**. Ai înlocuit pentru un pas o relație curbată cu una în care necunoscutele apar numai la puterea întâi. Fracțiile sunt componentele unei săgeți de lungime unu, de la satelit spre poziția încercată. Dacă te muți direct pe această direcție, distanța crește cu tot pasul. Dacă te miști perpendicular, schimbarea de ordinul întâi este zero. Pe un cerc, tangenta se desparte de cerc lent, la început printr-un termen pătratic.

Rezolvi ecuațiile, actualizezi poziția, refaci săgețile și repeți. Dacă pornești prea departe, aproximația poate fi slabă. Dacă pornești chiar în poziția unui emițător, împarți la zero și trebuie să schimbi punctul inițial. Cu mai multe observații decât necunoscute, zgomotul face de obicei imposibilă anularea tuturor diferențelor. [Metoda de poziționare descrisă de ESA](https://gssc.esa.int/navipedia/index.php/Code_Based_Positioning_%28SPS%29) caută atunci corecțiile care fac cât mai mică suma pătratelor reziduurilor.

## 13. Un receptor pe care îl poți calcula cu creionul

### 13.1. Ascundem poziția și păstrăm numai măsurătorile

Coborâm problema într-un plan, ca să poți duce eliminările până la capăt pe hârtie. A treia coordonată e cunoscută și toate punctele exercițiului sunt în același plan. Folosim trei emițătoare ideale. Ele joacă rolul sateliților la momentele emisiei. Distanțele de aici sunt în kilometri și sunt alese pentru geometrie simplă. Păstrăm viteza luminii și abaterea zilnică tocmai calculată pentru testul final.

```svg
<svg viewBox="0 0 640 342" role="img" aria-label="Trei emițătoare A, B și C în plan, poziția de pornire O și poziția calculată P. Segmentele arată distanțele geometrice până la P.">
<path class="ajutor" d="M75 202 H565 M294 318 V18"/>
<path class="linie2" d="M216 306 L320 150 L372 306 M320 150 L294 46"/>
<path class="ajutor punctat" d="M294 202 L320 150"/>
<circle class="plin" cx="216" cy="306" r="5"/>
<circle class="plin" cx="372" cy="306" r="5"/>
<circle class="plin" cx="294" cy="46" r="5"/>
<circle class="plin2" cx="320" cy="150" r="5"/>
<circle class="plin" cx="294" cy="202" r="4"/>
<text x="105" y="311">A (−3, −4)</text>
<text x="390" y="311">B (3, −4)</text>
<text x="314" y="49">C (0, 6)</text>
<text x="338" y="148">P (1, 2)</text>
<text x="266" y="194">O</text>
<text x="575" y="207">x</text>
<text x="271" y="25">y</text>
</svg>
```

Ca să știi ce rezultat ar trebui să primești, construiește datele pentru robotul aflat în \(P=(1,2)\). Presupune că ceasul lui este înainte cu echivalentul unui kilometru, adică \(1000/c\simeq3{,}335641\) microsecunde. Pentru A, diferențele de coordonate sunt \(1-(-3)=4\) și \(2-(-4)=6\). Distanța este \(\sqrt{4^2+6^2}=\sqrt{52}\). Adaugi kilometrul ceasului. Completează în același fel celelalte rânduri.

| Emițător | Poziție în km | Distanță geometrică în km | Ce primește algoritmul, în km |
|---|---|---:|---:|
| A | \((-3,-4)\) | \(\sqrt{52}\) | \(8{,}211103\) |
| B | \((3,-4)\) | \(\sqrt{40}\) | \(7{,}324555\) |
| C | \((0,6)\) | \(\sqrt{17}\) | \(5{,}123106\) |

Acoperă coloana distanțelor și poziția robotului. Algoritmul vede doar coordonatele emițătoarelor și ultima coloană. În calcule păstrăm radicalii fără rotunjirea din tabel. Începe cu \(x_0=y_0=b_0=0\). Până la A și B ai câte \(\sqrt{3^2+4^2}=5\) kilometri. Până la C ai șase. Reziduurile sunt deci \(3{,}211103\), \(2{,}324555\) și \(-0{,}876894\) kilometri.

### 13.2. Prima corecție, fără vreo funcție ascunsă

Săgeata din A spre origine are componentele \(3/5\) și \(4/5\). Cea din B are prima componentă negativă. Din C cobori vertical. Înlocuiești în ecuația liniarizată, fără coloana pentru înălțime,

\[
\begin{aligned}
 0{,}6\delta x+0{,}8\delta y+\delta b&=3{,}211103,\\
-0{,}6\delta x+0{,}8\delta y+\delta b&=2{,}324555,\\
-\delta y+\delta b&=-0{,}876894.
\end{aligned}
\]

Scade a doua ecuație din prima. Dispar deodată corecția verticală și ceasul. Lucrând cu valorile nerotunjite,

\[
1{,}2\delta x\simeq0{,}886547,\qquad
\delta x\simeq0{,}738789.
\]

Fă apoi media primelor două ecuații. Dispare \(\delta x\) și rămâne \(0{,}8\delta y+\delta b\simeq2{,}767829\). Scade ultima ecuație din această medie,

\[
1{,}8\delta y\simeq3{,}644723,\qquad
\delta y\simeq2{,}024846,\qquad
\delta b\simeq2{,}024846-0{,}876894=1{,}147952.
\]

Adună corecțiile la estimarea veche. Ai făcut un pas mare, așa că termenii pătratici lăsați deoparte contează. De exemplu, pentru B, recalculezi acum

\[
e_B=7{,}324555-
\left(\sqrt{(0{,}738789-3)^2+(2{,}024846+4)^2}
+1{,}147952\right)\simeq-0{,}258600\ \mathrm{km}.
\]

Ai prezis prea mult. Refaci și direcția. În loc de \((-0{,}6,0{,}8)\), primești aproximativ \((-0{,}351381,\,0{,}936232)\). Repetă pentru toate rândurile și rezolvă noul sistem. Nu mai poți conta pe simetria inițială. Poți însă împărți un rând la primul său coeficient nenul, apoi scădea multipli ai lui din celelalte rânduri pentru a elimina acea necunoscută. Repeți pe coloana următoare. Aceasta este eliminarea folosită de scriptul de verificare.

| După câte actualizări | \(x\) în km | \(y\) în km | \(b\) în km |
|---:|---:|---:|---:|
| 0 | 0 | 0 | 0 |
| 1 | 0,738789 | 2,024846 | 1,147952 |
| 2 | 0,999162 | 1,998033 | 1,005945 |
| 3 | 1,000000 | 2,000000 | 1,000000 |

La precizia afișată ai recuperat și poziția, și ceasul. Oprești calculul când corecțiile sunt suficient de mici pentru scopul tău și verifici reziduurile. Într-o măsurătoare reală, încă o zecimală stabilă în algoritm nu garantează încă o zecimală corectă pe teren.

### 13.3. Unde au dispărut cei unsprezece kilometri?

Reia acum semnalele și lasă toate ceasurile emițătoarelor să câștige aceeași durată ca satelitul ideal după o zi. Scrie \(k=c\delta t_{\text{sat}}\simeq11{,}546066\ \mathrm{km}\). Pentru fiecare observație nouă ai

\[
P_i^{\text{nou}}=P_i-k=d_i+(b-k).
\]

Ai rezolvat deja noul sistem. Poți păstra fiecare distanță geometrică și schimba numai necunoscuta comună. Scriptul reia și eliminările de la zero și găsește

\[
\boxed{x=1\ \mathrm{km},\quad y=2\ \mathrm{km},\quad
b_{\text{nou}}\simeq-10{,}546066\ \mathrm{km}}.
\]

În micul nostru desen, chiar și pseudodistanțele devin negative. Este posibil pentru diferențe între etichete de timp nesincronizate. Lungimile geometrice rămân pozitive. Pe orbita GPS drumul de propagare este mult mai lung decât echivalentul acestei abateri.

Poți vedea anularea chiar înainte să rezolvi sistemul. Scade citirea lui B din cea a lui A. Atât kilometrul ceasului tău, cât și avansul comun al emițătoarelor dispar,

\[
(P_A-k)-(P_B-k)=P_A-P_B=\sqrt{52}-\sqrt{40}
\simeq0{,}886547\ \mathrm{km}.
\]

Aceasta este chiar diferența care ți-a dat prima corecție pe orizontală. În plan, ea îți spune că ești mai aproape de B decât de A. Cum A și B sunt simetrice față de axa verticală, poți deduce deja că te afli în dreapta ei.

Acum lasă ceasurile emițătoarelor corectate și adaugă doar la A un metru, adică \(0{,}001\ \mathrm{km}\). Repetând calculul, obții \((1{,}001195,\ 2{,}000348)\ \mathrm{km}\). Față de marcajul de cretă ai mers aparent cu aproximativ \(1{,}195\) metri spre dreapta și \(0{,}348\) metri în sus pe hartă. Pitagora dă o eroare de aproximativ \(1{,}245\) metri. Nicio alegere a ceasului nu poate repara doar primul rând fără să le schimbe și pe celelalte.

Acum poți răspunde exact întrebării de la început. Ceasurile necorectate introduc într-o zi o eroare de ordinul kilometrilor în măsurătorile de distanță. În modelul cu abatere perfect comună și poziții ale emițătoarelor cunoscute exact, eroarea de poziție datorată acelui termen este zero. În sistemul real contează și diferențele între ceasuri, calculul pozițiilor la orele emisiei și geometria sateliților. O eroare în ora folosită pentru a evalua orbita poate schimba chiar centrul sferei. În plus, un receptor care raportează ora ar livra o oră greșită. Din \(c\Delta t\) singur nu poți prezice câți metri va greși robotul.

## 14. Tot drumul, de la oglindă la marcajul de cretă

Refă experimentul fără să deschizi formulele. Pe navă, lumina urcă patru unități. Pentru colegul de pe sol ea înaintează și trei, așa că are de parcurs cinci. Raportul dintre durate este cinci supra patru. Îl generalizezi prin Pitagora și afli cât pierde orice ceas în mișcare. Apoi urci un semnal prin cabina accelerată. Tavanul se îndepărtează cât timp semnalul e pe drum. Folosești echivalența și aduni diferențele mici de ritm până la orbită. De aici vine câștigul ceasului aflat mai sus.

Pe orbită, aceeași masă a Pământului hotărăște cât de repede trebuie să zboare satelitul și cât se schimbă potențialul. Folosești aceeași rază în ambele calcule. Abia la sfârșit transformi diferența de timp într-o lungime și o introduci, cu semnul potrivit, în măsurătoare.

```text
  Navă la 0,6c                       Turnuri succesive
  3² + 4² = 5²                       de la R până la r
        │                                    │
        ▼                                    ▼
  Ritm din mișcare                   Ritm din gravitație
        │                                    │
        │        R = 6 371 km                │
        │        h = 20 200 km               │
        │        r = 26 571 km               │
        ▼                                    ▼
  v = 3 873,15 m/s                   ΔΦ = 47 563 429,28 m²/s²
        │                                    │
        ▼                                    ▼
  −7,2106 µs/zi                       +45,7241 µs/zi
        │                                    │
        ╰─────────────────┬──────────────────╯
                          ▼
                +38,5135 µs într-o zi
                          │
                 Scazi ora emisiei
                          ▼
             −11,546066 km pe fiecare rând
                          │
              Exemplul în plan, b = 1 km
                          ▼
          x = 1 km, y = 2 km, b nou = −10,546066 km
```

### 14.1. Formulele pe care le-ai construit

În tabel, vitezele sunt orientate când lucrezi pe o singură axă. Pentru calculele pe cerc folosești modulul vitezei. Simbolul \(\simeq\) îți amintește unde ai lăsat deoparte termeni mici.

| Ce vrei să afli | Relația | Când o folosești |
|---|---|---|
| Drumul semnalului | \(d=c(t_r-t_e)\) | Propagare directă, timp comun |
| Coordonate clasice | \(x'=x-vt,\ t'=t,\ u'=u-v\) | Limita vitezelor mici |
| Predicția vechiului model de eter | \(t_\parallel=2L/[c(1-\beta^2)],\ t_\perp=2L/[c\sqrt{1-\beta^2}]\) | Ipotezele testate cu interferometrul |
| Sincronizarea | \(t_2=(t_1+t_3)/2\) | Reflexie imediată, traseu simetric |
| Factorul Lorentz | \(\beta=v/c,\ \gamma=(1-\beta^2)^{-1/2}\) | Mișcare sub viteza luminii |
| Timp și lungime | \(\Delta t=\gamma\Delta\tau,\ L=L_0/\gamma\) | Ceas unic, respectiv capete citite simultan |
| Supraviețuire | \(N/N_0=e^{-q}\) | \(q\) vieți medii, din \(N_0\) particule rămân \(N\) |
| Schimbarea laboratorului | \(x'=\gamma(x-vt),\ t'=\gamma(t-vx/c^2)\) | Pentru inversă schimbi semnul vitezei |
| Interval | \(\Delta s^2=c^2\Delta t^2-\Delta x^2-\Delta y^2-\Delta z^2\) | Geometrie plată |
| Viteze pe aceeași axă | \(u=(u'+v)/(1+vu'/c^2)\) | Sondă lansată din navă |
| Timp pe un traseu | \(\tau=\int\sqrt{1-v(t)^2/c^2}\,dt\) | Fără gravitație |
| Impuls și lucru | \(p=\gamma mv,\ dK=v\,dp\) | Mișcare pe o axă |
| Energie | \(E^2=p^2c^2+m^2c^4,\ E_0=mc^2,\ K=E-E_0\) | Particulă liberă |
| Aproximația rădăcinii | \(\sqrt{1+a}\simeq1+a/2\) | \(a\) mic în modul |
| Semnal urcat puțin | \(f_{\rm sus}/f_{\rm jos}\simeq1-gH/c^2\) | Gravitație aproape uniformă |
| Câmp și potențial | \(g=\mu/r^2,\ \Phi=-\mu/r,\ \mu=GM\) | Exteriorul sferei |
| Metrica Schwarzschild | \(ds^2=A c^2dt^2-dr^2/A-r^2d\Omega^2,\ A=1-2\mu/(rc^2)\) | Exterior static sferic |
| Raza Schwarzschild | \(r_s=2\mu/c^2\) | Scara orizontului pentru gaura neagră fără rotație |
| Undă slabă | \(\Delta L/L\simeq\pm h_+/2\) | Brațe orientate pe axele undei |
| Orbită circulară | \(r=R+h,\ v^2/r=\mu/r^2\) | Satelit în cădere liberă |
| Abatere din mișcare | \(\delta t_v\simeq-Dv^2/(2c^2)\) | Referință fără rotație |
| Abatere din gravitație | \(\delta t_g\simeq D[\Phi(r)-\Phi(R)]/c^2\) | Câmp slab |
| Abatere netă pe cerc | \(\epsilon=\mu(1/R-3/(2r))/c^2\) | Înmulțești cu durata \(D\) |
| Pseudodistanță | \(P_i=d_i+b-c\delta t_i,\ b=c\delta t_R\) | Înaintea corecției ceasului de emisie |
| Distanță geometrică | \(d_i^2=(x-X_i)^2+(y-Y_i)^2+(z-Z_i)^2\) | Poziții în aceleași axe |
| Pas de poziționare | \(e_i\simeq(a\delta x+q\delta y+s\delta z)/d_{i0}+\delta b\) | Diferențe de coordonate la poziția încercată |

### 14.2. Ce să-i explici colegului care vede kilometrii în jurnal

Imaginează-ți că la o cursă fiecare alergător pleacă din alt loc și poartă un bilet cu ora plecării. Tu îi aștepți la sosire. Toți aleargă cu aceeași viteză cunoscută. Dacă toate ceasurile de la start sunt înainte cu aceeași durată, pentru fiecare alergător vei calcula un drum prea scurt cu aceeași lungime. Uitându-te la diferențele dintre drumuri poți încă recunoaște unde se află sosirea. Însă dacă un singur arbitru scrie altă oră, chiar diferențele dintre drumuri se schimbă.

În GPS, alergătorii sunt semnalele radio. Relativitatea îți spune cum să faci ca arbitrii de pe orbită și cei de la sol să țină aceeași oră, deși ceasurile lor urmează trasee diferite. Iar când robotul tău stă pe marcajul de cretă, ultima necunoscută din calcul îți amintește că și tu ai venit la cursă cu un ceas.
