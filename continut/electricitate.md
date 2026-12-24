# Electricitate, magnetism și lumină

## 1. Ce ajunge la bec când apeși pe întrerupător?

E seară. Ai lăsat pe masă robotul cu roțile în aer. Aprinzi veioza și vezi umbra unei roți pe perete. Apoi pornești robotul. Umbra spițelor se amestecă într-o pată. Ai făcut aproape același gest de fiecare dată, ai închis câte un contact metalic. Într-un loc ai obținut lumină, în celălalt mișcare.

Acum urmărește cu degetul, de la distanță, cablul veiozei. Are un drum până la bec și unul înapoi. Dacă prin al doilea drum se întoarce tot ce a trecut prin primul, **ce a rămas în bec ca să-l facă să lumineze? Și cum ajunge acel ceva de la priză la bec, apoi de la bec până la perete?**

Închipuie-ți că poți opri timpul și mări orice bucată din scenă. Iată pe unde o să te uiți.

```text
  sursa menține o diferență între două capete
                       │
                       ▼
      se schimbă condițiile în jurul firelor
                       │
                       ▼
       particule deja în metal se deplasează
                       │
           ╭───────────┴────────────╮
           ▼                        ▼
    energia ajunge             apar forțe
    în firul din bec           asupra unei roți
           │                        │
           ▼                        ▼
     firul se încinge          roata se învârte
           │                        │
           ▼                        ▼
    lumină spre perete         umbra se mișcă
```

Prima distincție pe care merită s-o faci este între **ce circulă** și **ce se transferă**. Poți ridica apă cu o pompă și o poți lăsa să coboare printr-o turbină. La fiecare tură recuperezi aceeași apă. Între timp, turbina a putut ridica o greutate. Capacitatea unui sistem de a produce o asemenea schimbare se măsoară printr-o mărime numită energie. Pompa a cedat energie apei, apa a cedat energie turbinei.

În metal există particule mobile numite electroni. Au o proprietate măsurabilă, sarcina electrică. Vom ține separat contabilitatea sarcinii și pe cea a energiei. O să vezi până unde merge comparația cu apa când vom întrerupe firul cu un strat pe care electronii nu îl pot traversa. Vom putea totuși urmări cum ajunge energie de partea cealaltă.

Pentru veioză alegem un bec cu un fir subțire înăuntru, numit filament. Când se încinge, filamentul emite lumină. Într-un bec cu diode emițătoare de lumină, numite LED-uri, procesul prin care apare lumina e diferit. Revenim la el după ce putem calcula energia luminii. [Departamentul Energiei din SUA explică ambele tipuri de bec](https://www.energy.gov/articles/how-do-holiday-lights-work).

### 1.1. Ce rămâne pe hârtie și ce punem pe masă

În România, la o priză obișnuită vei întâlni inscripțiile [230 V și 50 Hz](https://www.worldstandards.eu/electricity/plug-voltage-by-country/). Prima spune cât de puternic poate fi împinsă sarcina, într-un sens precis pe care îl vom deduce. A doua spune de câte ori într-o secundă se repetă o schimbare. **Contactul cu rețeaua poate fi mortal.** Nu desfaci priza, veioza sau alimentatorul, nu introduci sonde în priză și nu legi firele robotului la rețea. Dacă observi un cablu rupt, stai departe și anunță un adult. [HSE descrie pericolul](https://www.hse.gov.uk/pubns/guidance/pm38.pdf) și [ce faci cu echipamentele deteriorate](https://www.hse.gov.uk/electricity/electricequip.htm).

Toate modificările de circuit care urmează sunt pe hârtie sau în simulare. La intrare avem o sursă ideală de \(5\,\mathrm V\), adică menține aceeași diferență între borne indiferent de ce îi cerem. În drum punem o piesă care îngreunează trecerea, marcată \(10\,\mathrm{k\Omega}\). Mai avem o piesă care poate păstra sarcini separate, marcată \(100\,\mathrm{\mu F}\). Vei putea citi ambele inscripții fără ajutor înainte să le folosim împreună.

De fiecare dată când schimbăm o piesă spunem ce am scos și ce păstrăm. Altfel ai putea ajunge la concluzia că prin același fir trece simultan un curent constant și unul care dispare. Începem chiar mai simplu. Ne uităm la ce se întâmplă înainte ca vreo particulă să aibă pe unde să facă un tur.

## 2. Cum poate o particulă să împingă alta de la distanță?

### 2.1. O proprietate cu semn

Ia o bucățică de metal și mărește-o până distingi atomii, unitățile din care e alcătuită. În mijlocul unui atom găsești un nucleu cu protoni încărcați pozitiv. În jur se află electroni încărcați negativ. Într-un metal, o parte dintre electroni se pot mișca prin întregul material. Vezi și [Atomul și legăturile chimice](atomi.html).

Semnele codifică o observație. Două corpuri cu sarcini de același semn se resping, iar cu semne opuse se atrag. Dacă aduni contribuții egale și opuse, obții zero. Un fir neutru poate conține enorm de multe particule încărcate. Numără diferența dintre cantitățile celor două semne ca să afli sarcina netă.

Unitatea de sarcină este coulombul, scris \(\mathrm C\). Un proton poartă \(+e\), un electron \(-e\), unde [valoarea exactă stabilită în sistemul internațional de unități](https://www.nist.gov/si-redefinition/meet-constants) este

\[
e=1{,}602176634\cdot10^{-19}\,\mathrm C.
\]

Exponentul negativ îți spune să împarți la o putere a lui zece. Prefixul „nano” înseamnă o miliardime. Dacă muți între două corpuri neutre electroni cu sarcina totală în modul de aproximativ un nanocoulomb, câți ai mutat?

\[
N=\frac{|q|}{e}
=\frac{10^{-9}}{1{,}602176634\cdot10^{-19}}
\simeq6{,}24\cdot10^9.
\]

Barele înseamnă că iei mărimea fără semn. Numărul de electroni e întreg, iar nanocoulombul este aici o valoare rotunjită. Corpul din care au plecat are acum \(+q\), cel care i-a primit are \(-q\), dacă numim \(q\) cantitatea pozitivă. Împreună au păstrat exact sarcina inițială. Vom face aceeași operație la bornele piesei care depozitează energie.

### 2.2. Legea lui Coulomb

Cât de tare se atrag? O împingere sau o tragere se numește forță. Un newton, \(\mathrm N\), este forța care schimbă în fiecare secundă viteza unui kilogram cu un metru pe secundă, dacă acționează singură. Pentru corpuri foarte mici față de distanța dintre ele, în repaus în vid, măsurătorile duc la legea lui Coulomb.

\[
\boxed{F=k\frac{|q_1q_2|}{r^2}},\qquad
k=\frac{1}{4\pi\varepsilon_0}.
\]

Aici \(r\) e distanța în metri, iar \(q_1,q_2\) sunt sarcinile. Litera grecească \(\varepsilon_0\) se citește „epsilon zero”. Se numește permitivitatea vidului și fixează scara efectelor electrice în unitățile noastre. Din [tabelul de constante NIST](https://physics.nist.gov/cuu/pdf/all.pdf) luăm \(\varepsilon_0\simeq8{,}8541878188\cdot10^{-12}\,\mathrm{F/m}\). Vom descifra faradul, \(\mathrm F\), la condensator. Rezultă \(k\simeq8{,}988\cdot10^9\,\mathrm{N\,m^2/C^2}\).

Pentru a vedea efectul unei singure sarcini, lasă una la locul ei și pune-o pe cealaltă la \(r=0{,}10\,\mathrm m\). Folosește modulele de mai sus.

\[
F\simeq8{,}988\cdot10^9
\frac{10^{-9}\cdot10^{-9}}{(0{,}10)^2}
\simeq8{,}99\cdot10^{-7}\,\mathrm N.
\]

Dacă dublezi distanța, numitorul crește de patru ori. Poți intui pătratul desenând o sferă în jurul unei surse punctiforme. Aria ei este \(4\pi r^2\). Dacă aceeași influență totală se distribuie uniform peste fiecare sferă, influența pe unitatea de arie scade exact așa. Geometria explică legătura. Afirmația că totalul se păstrează e o lege a naturii verificată experimental. O vom formula precis la Maxwell.

### 2.3. Lasă o săgeată acolo unde ai făcut măsurarea

Înlocuiește corpul de probă cu unul de două ori mai slab încărcat. Forța scade la jumătate. Câtul dintre forță și sarcina de probă rămâne la fel. Așa separi proprietatea locului de proprietatea sondei. Numești **câmp electric** săgeata pe care o obții împărțind forța la sarcina cu semn. O săgeată cu lungime și direcție se numește vector.

\[
\vec E=\frac{\vec F}{q_{\rm probă}},\qquad
E=\frac{k|q_{\rm sursă}|}{r^2}
\simeq\frac{8{,}99\cdot10^{-7}}{10^{-9}}
\simeq899\,\mathrm{N/C}.
\]

O probă pozitivă e împinsă în sensul săgeții, una negativă invers. Ideal faci proba atât de mică încât să nu miște sursele. Dacă sunt mai multe surse, aduni săgețile, punând coada fiecăreia la vârful precedentei. Desenează acum sarcinile la distanță dublă una de alta și pune sonda la mijloc.

```svg
<svg viewBox="0 0 640 178" role="img" aria-label="La mijloc ambele câmpuri sunt orientate spre sarcina negativă">
<text class="centru" x="190" y="24">0,10 m</text>
<text class="centru" x="450" y="24">0,10 m</text>
<path class="ajutor punctat" d="M60 34H580 M320 31V148"/>
<circle class="linie" cx="60" cy="85" r="22"/>
<circle class="linie2" cx="580" cy="85" r="22"/>
<path class="linie" d="M50 85H70 M60 75V95"/>
<path class="linie2" d="M570 85H590"/>
<text class="centru" x="210" y="65">de la plus</text>
<text class="centru" x="210" y="111">de la minus</text>
<path class="linie" d="M320 60H418 M408 53L418 60L408 67"/>
<path class="linie2" d="M320 106H418 M408 99L418 106L408 113"/>
<text class="centru" x="320" y="167">mijloc</text>
<text class="centru" x="60" y="135">+1 nC</text>
<text class="centru" x="580" y="135">−1 nC</text>
</svg>
```

Ambele contribuții arată spre dreapta. Obții \(2\cdot898{,}755\simeq1\,798\,\mathrm{N/C}\). Dacă schimbi minusul în plus, cele două săgeți se anulează la mijloc, deși fiecare are în continuare aceeași lungime.

Pornește de la valorile relative \(+1\) și \(-1\), urmărește săgeata de la mijloc și schimbă semnul celei din dreapta înainte să-i modifici mărimea.

[[DEMO:camp]]

## 3. De ce scrie pe sursă „volți” și nu „newtoni”?

### 3.1. Cât câștigi pe tot drumul

Dacă împingi un cărucior, contează și cât de departe îl împingi. Pentru o forță constantă în sensul deplasării, energia transferată mecanic, numită lucru mecanic, este \(W=Fs\), unde \(s\) e drumul. Un newton pe un metru dă un joule, \(\mathrm J\). Dacă împingi oblic, contează numai proiecția forței pe drum. O afli coborând o perpendiculară din vârful săgeții pe direcția drumului.

Câtul dintre proiecție și lungimea săgeții este cosinusul unghiului \(\theta\) dintre ele. Pentru săgeți în același sens e unu, pentru săgeți perpendiculare e zero, pentru sensuri opuse e minus unu. Scrierea compactă \(\vec F\cdot\vec s=Fs\cos\theta\) se numește produs scalar. Rezultatul e un număr cu semn. O forță care doar schimbă direcția mișcării poate face lucru mecanic nul.

Într-un câmp electric constant pe direcția drumului, ai \(F=qE\) cu semn, deci \(W=qEs\). Împarte din nou la sarcina de probă. Obții energia pe care câmpul o poate da pentru fiecare coulomb între locurile A și B. Aceasta este **tensiunea** \(U_{AB}\). Un volt înseamnă un joule pe coulomb.

\[
\boxed{U_{AB}=\frac{W_{A\to B}}q=V_A-V_B}.
\]

Litera \(V\) cu indice înseamnă potențialul unui loc, un fel de cotă măsurată în volți față de un loc ales drept zero. Poți alege borna de întoarcere a sursei. Dacă îi dai cota zero, cealaltă are \(5\,\mathrm V\). Dacă muți toate cotele cu aceeași cantitate, diferențele rămân identice. În desen, înălțimea arată energie pe coulomb, chiar dacă piesele stau pe o masă perfect orizontală.

```text
  5 V    ●──────────────╮
         ▲              │  câmpul cedează energie
   sursa │              ▼
  0 V    ●──────────────●
```

Pentru sarcina de probă pozitivă dinainte, drumul în jos înseamnă \(W=qU=10^{-9}\cdot5=5\cdot10^{-9}\,\mathrm J\). Electronul se mișcă în medie în sensul celălalt. Și sarcina lui, și diferența de potențial pe drumul lui sunt negative. Produsul e pozitiv. Sursa face la rândul ei muncă pentru a menține separarea. Într-o baterie, reacții chimice furnizează energia. Reactanții se transformă și scade energia disponibilă pentru următorul tur. Vezi [Reacții chimice, energie și baterii](reactii.html).

### 3.2. Când săgețile nu au aceeași lungime

În jurul sarcinii punctiforme ai vrea să înmulțești primul câmp măsurat cu drumul întreg. Dar după ce înaintezi câmpul e mai slab. Taie traseul în bucățele, înmulțește pe fiecare și adună. Limita sumei când lungimea celei mai mari bucăți tinde la zero se numește integrală. Semnul alungit \(\int\) amintește de o sumă, iar \(d\vec l\) e pasul mic orientat. Găsești mai multe exemple în [Derivate, integrale și ecuații diferențiale](calcul.html).

\[
U_{AB}=\int_A^B\vec E\cdot d\vec l.
\]

Pentru o sursă pozitivă \(q\), mergi radial de la distanța \(a\) la \(b\). Există un truc care face suma fără să numeri toți pașii. Pentru un pas de lungime \(\Delta r\),

\[
\frac1r-\frac1{r+\Delta r}
=\frac{\Delta r}{r(r+\Delta r)}
\simeq\frac{\Delta r}{r^2}.
\]

Cu cât pasul e mai mic față de \(r\), cu atât aproximația e mai bună. Înmulțește cu \(kq\) și adună. Termenul cu minus de la capătul unei bucăți se anulează cu cel cu plus de la începutul următoarei. Rămân doar capetele.

\[
U_{ab}=kq\left(\frac1a-\frac1b\right),\qquad
V(r)=\frac{kq}{r}
\quad\text{dacă alegi }V(\infty)=0.
\]

La \(0{,}10\,\mathrm m\) găsești \(89{,}88\,\mathrm V\), iar la \(0{,}20\,\mathrm m\) ai \(44{,}94\,\mathrm V\). Diferența este \(44{,}94\,\mathrm V\). Înmulțirea cu câmpul de la plecare ar fi dat aproape dublu.

De ce poți vorbi de cota unui punct dacă te poți apropia pe multe drumuri? În jurul acestei surse, un pas lateral pe sferă nu costă nimic, fiind perpendicular pe câmp. Din fiecare pas oblic rămâne doar schimbarea razei. Suma de mai sus funcționează și atunci. Adunând contribuțiile surselor fixe, proprietatea se păstrează. Ține minte condiția. Când vom roti o buclă sau vom schimba magnetismul prin ea, va trebui să reexaminăm ce înseamnă un tur complet.

## 4. Cât de repede merg electronii și ce îi încetinește?

### 4.1. Numără trecerile printr-o secțiune

Leagă acum numai piesa de \(10\,\mathrm{k\Omega}\), numită rezistor, între bornele sursei. Închipuie-ți o poartă care taie perpendicular firul de legătură. Într-un interval \(\Delta t\) numeri sarcina netă \(\Delta q\) trecută prin poartă. Trecerea înapoi se scade. Debitul mediu se numește intensitatea curentului electric.

\[
I_{\rm med}=\frac{\Delta q}{\Delta t},\qquad
I=\frac{dq}{dt}.
\]

A doua scriere cere să scurtezi intervalul până obții ritmul dintr-un moment. Acest ritm este derivata sarcinii trecute în raport cu timpul. Pe un grafic al sarcinii în funcție de timp, unește două puncte apropiate. Raportul urcării la deplasarea orizontală e panta dreptei lor. Când punctele se apropie, obții panta în punctul căutat. Vom folosi aceeași operație pentru orice mărime care se schimbă.

Un amper, \(\mathrm A\), înseamnă un coulomb pe secundă. Sensul convențional al curentului este sensul în care s-ar deplasa sarcinile pozitive. Un electron care trece invers contribuie pozitiv, căci schimbi simultan semnul sarcinii și sensul trecerii.

Alegem pentru toate firele de legătură împreună lungimea \(\ell=1\,\mathrm m\), secțiunea \(A=0{,}50\,\mathrm{mm^2}=5\cdot10^{-7}\,\mathrm{m^2}\) și cupru uniform. Presupunem \(n=8{,}5\cdot10^{28}\) electroni mobili pe metru cub, în [modelul cu un electron de conducție pe atom descris de OpenStax](https://openstax.org/books/university-physics-volume-2/pages/9-2-model-of-conduction-in-metals). Litera \(A\) înclinată desemnează aici aria, pe când \(\mathrm A\) după un număr este unitatea de curent.

```svg
<svg viewBox="0 0 640 205" role="img" aria-label="Volumul de cupru corespunzător deplasării medii a electronilor">
<path class="linie" d="M75 50H550 M75 150H550"/>
<ellipse class="linie" cx="75" cy="100" rx="18" ry="50"/>
<ellipse class="linie" cx="550" cy="100" rx="18" ry="50"/>
<ellipse class="linie2" cx="270" cy="100" rx="18" ry="50"/>
<ellipse class="ajutor punctat" cx="405" cy="100" rx="18" ry="50"/>
<path class="ajutor" d="M270 29H405 M270 23V35 M405 23V35"/>
<text class="centru" x="338" y="17">derivă × timp</text>
<text class="centru" x="186" y="106">aria A</text>
<path class="linie2" d="M383 100H300 M310 93L300 100L310 107"/>
<text class="centru" x="338" y="188">deriva electronilor spre stânga</text>
</svg>
```

Electronii au o mișcare dezordonată chiar când curentul e zero. Imaginează-ți două mulțimi care trec prin poartă în sensuri opuse și se compensează. Sub acțiunea câmpului rămâne o mică deplasare medie, numită derivă. Dacă îi notezi viteza în modul cu \(v_d\), deplasarea netă într-un timp scurt este \(v_d\Delta t\). Volumul corespunzător este aria ori lungimea. Înmulțești cu densitatea numerică și apoi cu sarcina elementară.

\[
|\Delta q|=neAv_d\Delta t
\quad\Longrightarrow\quad
\boxed{|I|=neAv_d}.
\]

### 4.2. De ce dublezi curentul când dublezi tensiunea

Dacă forța trage mereu de electroni, de ce nu crește deriva fără oprire? Ar crește în modelul în care n-ar pierde deloc din mișcarea ordonată. În metal, interacțiunile cu vibrațiile structurii atomice și cu imperfecțiunile materialului schimbă direcțiile de mișcare. Folosim un model simplu al mediei. În fiecare interval foarte scurt se pierde o fracție din deriva existentă, proporțională cu durata intervalului.

Notăm prin \(\tau_m\) timpul caracteristic acestei pierderi. Pentru masa \(m\), forța \(F\) produce o schimbare a vitezei pe secundă \(F/m\). Câmpul adaugă în modul \(eE/m\) pe secundă, împrăștierea ia \(v_d/\tau_m\). În regim stabil cele două ritmuri sunt egale. Împarte apoi curentul la arie ca să afli densitatea de curent \(J\).

\[
v_d=\frac{eE\tau_m}{m},\qquad
J=\frac IA=ne v_d=\frac{ne^2\tau_m}{m}E.
\]

Lucrăm cu module. Factorul care leagă \(J\) de \(E\) este conductivitatea. Inversul său, rezistivitatea \(\rho\), îți spune cât câmp trebuie pentru o anumită densitate de curent. Dacă firul e uniform, \(E=U/\ell\). Înlocuiești și izolezi tensiunea.

\[
\frac IA=\frac{U}{\rho\ell}
\quad\Longrightarrow\quad
\boxed{U=RI},\qquad
\boxed{R=\rho\frac{\ell}{A}},\qquad
\rho=\frac{m}{ne^2\tau_m}.
\]

Ai dedus legea lui Ohm în condițiile în care proprietățile materialului rămân constante. Rezistența \(R\) se măsoară în ohmi, \(\Omega=\mathrm{V/A}\). Un fir de două ori mai lung cere de două ori mai multă tensiune pentru același curent. O secțiune dublă oferă de două ori mai mult loc pentru trecere. Modelul explică proporționalitatea. Calculul precis al împrăștierii cere [fizică cuantică](cuantica.html), așa că luăm rezistivitatea din măsurători.

### 4.3. Verifică dacă putem neglija firul

Pentru cupru la \(20\,^\circ\mathrm C\) folosim [valoarea din cursul Universității Illinois](https://hep.physics.illinois.edu/home/serrede/P436/Lecture_Notes/P436_Lect_01_EM_Power_Xport_Down_Wire.pdf), \(\rho=1{,}68\cdot10^{-8}\,\Omega\,\mathrm m\). Rezultă \(R_{\rm fir}=1{,}68\cdot10^{-8}/(5\cdot10^{-7})=0{,}0336\,\Omega\). Prefixul „kilo” înseamnă o mie. Compară cu \(10\,000\,\Omega\) ai piesei. În prima aproximație atribuim rezistorului toți cei cinci volți.

\[
I=\frac5{10\,000}=0{,}0005\,\mathrm A=0{,}5\,\mathrm{mA},
\qquad
\frac Ie\simeq3{,}12\cdot10^{15}\,\mathrm{s^{-1}}.
\]

„Mili” înseamnă o miime. Acum întoarce formula porții.

\[
v_d=\frac{0{,}0005}
{8{,}5\cdot10^{28}\cdot1{,}602176634\cdot10^{-19}\cdot5\cdot10^{-7}}
\simeq\boxed{7{,}34\cdot10^{-8}\,\mathrm{m/s}}.
\]

Adică aproximativ \(73{,}4\,\mathrm{nm/s}\). La acest ritm, deplasarea medie de un metru ar cere \(\ell/v_d\simeq158\) zile de curent continuu. Nu urmărim itinerarul unui anumit electron. La închiderea contactului se modifică repartiția de sarcină de pe suprafața conductoarelor și câmpul din jur. Pe măsură ce schimbarea ajunge într-o zonă, electronii aflați deja acolo răspund. Viteza cu care se propagă schimbarea e problema pe care o vom rezolva pentru vid.

În fir găsești \(J=0{,}0005/(5\cdot10^{-7})=1\,000\,\mathrm{A/m^2}\), deci \(E=\rho J=1{,}68\cdot10^{-5}\,\mathrm{V/m}\). Căderea pe metru este doar \(16{,}8\,\mathrm{\mu V}\), unde „micro” înseamnă o milionime. Cu [masa electronului din tabelul NIST](https://physics.nist.gov/cuu/pdf/all.pdf), \(m\simeq9{,}10938\cdot10^{-31}\,\mathrm{kg}\), poți chiar întoarce modelul și estima \(\tau_m=m/(ne^2\rho)\simeq2{,}49\cdot10^{-14}\,\mathrm s\). Este timpul de relaxare dedus din măsurătoare, nu durata identică a fiecărui drum microscopic.

## 5. Ce se conservă la o răscruce și ce se pierde pe drum?

### 5.1. Două bilanțuri care rezolvă o rețea

Desenează un punct unde se întâlnesc mai multe fire. Îl numim nod. Dacă ar intra permanent mai multă sarcină decât iese, nodul s-ar încărca. Câmpul s-ar modifica și ar schimba tocmai curenții pe care îi presupuneai constanți. Pentru un nod ideal care nu depozitează sarcină, din conservarea ei rezultă prima regulă a lui Kirchhoff.

\[
\boxed{\sum I_{\rm intră}=\sum I_{\rm ies}}.
\]

Semnul \(\sum\) îți cere să aduni toate contribuțiile indicate. Acum fă un tur și revino în același nod. Dacă fiecare nod are un potențial bine definit, însumezi diferențe succesive de cote. Fiecare cotă intră o dată cu plus și o dată cu minus. A doua regulă a lui Kirchhoff este

\[
\boxed{\sum_{\rm tur}\Delta V=0}.
\]

La trecerea prin sursă de la minus la plus urci cu \(U\). Prin rezistor în sensul curentului cobori cu \(RI\). Condiția va fi să putem atribui efectele magnetice fiecărei piese sau să includem separat tensiunea indusă în buclă. Deocamdată firele sunt scurte și regimul e stabil.

Pune la socoteală și firul. Același curent trece prin ambele elemente succesive deoarece între ele nu există ramificație. Aceasta este legarea în serie. Din \(U-IR-IR_{\rm fir}=0\) rezultă \(I=5/(10\,000+0{,}0336)\simeq0{,}4999983\,\mathrm{mA}\). Știm astfel cât am greșit neglijând firul. Îl neglijăm în continuare.

```text
  serie                        paralel
  + ●──[ R ]──●──[ R ]──● −    + ●──╮           ╭──● −
              M                     ├──[ R ]────┤
                                    ╰──[ R ]────╯
```

Adaugă temporar o copie a rezistorului. În serie, \(U=I(R_1+R_2)\). În paralel, ambele capete din stânga sunt la aceeași cotă, la fel cele din dreapta. Curentul total e \(I=U/R_1+U/R_2\). Numești rezistență echivalentă acea piesă unică pentru care sursa ar furniza același curent la aceeași tensiune.

\[
R_s=R_1+R_2,\qquad
\frac1{R_p}=\frac1{R_1}+\frac1{R_2}.
\]

| Legătură la aceeași sursă | Rezistență echivalentă | Curent din sursă | Tensiune pe fiecare piesă |
|---|---:|---:|---:|
| O piesă | \(10\,\mathrm{k\Omega}\) | \(0{,}5\,\mathrm{mA}\) | \(5\,\mathrm V\) |
| Două în serie | \(20\,\mathrm{k\Omega}\) | \(0{,}25\,\mathrm{mA}\) | \(2{,}5\,\mathrm V\) |
| Două în paralel | \(5\,\mathrm{k\Omega}\) | \(1\,\mathrm{mA}\) | \(5\,\mathrm V\) |

Un detaliu important pentru robot apare la mijlocul M al legăturii în serie. Față de minus ai \(U_M=IR_2=UR_2/(R_1+R_2)\). Acesta e un divizor de tensiune. Dacă legi între M și minus încă o piesă identică, partea de jos devine \(5\,\mathrm{k\Omega}\). Totalul devine \(15\,\mathrm{k\Omega}\), iar \(U_M=5\cdot5/15\simeq1{,}67\,\mathrm V\). Ai schimbat chiar tensiunea pe care voiai s-o citești. De aceea contează cât curent cere intrarea unui [senzor sau aparat de măsură](senzori.html).

### 5.2. Urmărește energia pe secundă

Revenim la o singură piesă. În intervalul \(\Delta t\), trece \(\Delta q=I\Delta t\). Câmpul cedează \(U\Delta q\). Împărțind energia la durată obții puterea \(P\), măsurată în wați, \(\mathrm W=\mathrm{J/s}\). Înlocuiește pe rând tensiunea și curentul din legea lui Ohm.

\[
\boxed{P=UI=I^2R=\frac{U^2}{R}}.
\]

Ultimele două forme sunt pentru un rezistor. Piesa primește \(5\cdot0{,}0005=0{,}0025\,\mathrm W=2{,}5\,\mathrm{mW}\). Firul primește aproximativ \((0{,}0005)^2\cdot0{,}0336=8{,}4\,\mathrm{nW}\). În fiecare secundă intră și ies la fel de mulți electroni din rezistor. Energia mișcării ordonate se transferă prin interacțiuni structurii materialului, sporind agitația microscopică. Temperatura crește până când energia cedată mediului pe secundă egalează aportul, dacă piesa rezistă.

Care formulă spune ce se întâmplă dacă dublezi rezistența? La tensiune impusă, puterea se înjumătățește. La curent impus, se dublează. Afirmațiile descriu experimente diferite. La un filament care se încălzește, însăși rezistența se modifică. Calculul cu o valoare constantă descrie cel mult o stare aleasă a filamentului.

## 6. Cum poate un gol să păstreze energie?

### 6.1. Două plăci care nu se ating

Scoate copiile rezistorului. După piesa originală întrerupe firul și lărgește fiecare capăt într-o placă. Lasă între plăci un spațiu izolator. Ansamblul este un condensator. Sursa scoate electroni din placa legată prin rezistor la plus și aduce electroni pe cealaltă. Plăcile capătă sarcini \(+Q\) și \(-Q\). Când spunem „sarcina condensatorului” dăm modulul de pe o placă. Totalul celor două rămâne zero.

```svg
<svg viewBox="0 0 640 184" role="img" aria-label="Între plăci câmpul electric merge de la plus spre minus">
<path class="linie" d="M100 40H540 M100 140H540"/>
<text class="centru" x="120" y="26">+</text><text class="centru" x="120" y="167">−</text>
<text class="centru" x="200" y="26">+</text><text class="centru" x="200" y="167">−</text>
<text class="centru" x="280" y="26">+</text><text class="centru" x="280" y="167">−</text>
<text class="centru" x="360" y="26">+</text><text class="centru" x="360" y="167">−</text>
<text class="centru" x="440" y="26">+</text><text class="centru" x="440" y="167">−</text>
<text class="centru" x="520" y="26">+</text><text class="centru" x="520" y="167">−</text>
<path class="linie2" d="M120 52v76 m-6 -9l6 9 6 -9"/>
<path class="linie2" d="M200 52v76 m-6 -9l6 9 6 -9"/>
<path class="linie2" d="M280 52v76 m-6 -9l6 9 6 -9"/>
<path class="linie2" d="M360 52v76 m-6 -9l6 9 6 -9"/>
<path class="linie2" d="M440 52v76 m-6 -9l6 9 6 -9"/>
<path class="linie2" d="M520 52v76 m-6 -9l6 9 6 -9"/>
<path class="ajutor" d="M560 40H580 M570 40V140 M560 140H580"/>
<text class="centru" x="600" y="96">d</text>
<text class="centru" x="62" y="46">+Q</text>
<text class="centru" x="62" y="146">−Q</text>
</svg>
```

De ce se oprește transferul? Fiecare electron adăugat pe partea negativă face mai greu de adus următorul. Crește câmpul din spațiul dintre plăci și crește tensiunea \(U_C\). Din cei cinci volți rămân pe rezistor numai \(U-U_C\). Când diferența dispare, dispare și curentul prin rezistor.

Pentru aceeași geometrie în vid, dublarea tuturor sarcinilor dublează fiecare săgeată de câmp, deci și integrala dintre plăci. Raportul \(Q/U_C\) rămâne constant. Îl numim capacitate \(C\). Un farad înseamnă un coulomb pe volt. Citești acum ultima inscripție.

\[
C=\frac Q{U_C}=100\,\mathrm{\mu F}=10^{-4}\,\mathrm F,
\qquad
Q_{\rm final}=CU=10^{-4}\cdot5
=\boxed{500\,\mathrm{\mu C}}.
\]

Împarte la \(e\) și obții aproximativ \(3{,}12\cdot10^{15}\) electroni transferați prin sursă. Ai mai văzut numărul acesta la o secundă de curent prin rezistorul singur. Ar fi tentant să spui că într-o secundă s-a terminat încărcarea. Dar acum curentul scade chiar în timp ce numeri.

### 6.2. De unde vine capacitatea

Ca să vezi ce face geometria, presupune plăci cu aria \(S\) mult mai mare decât pătratul distanței \(d\) dintre ele. Departe de margini, simetria lasă câmpul perpendicular pe plăci. Pentru o singură foaie uniformă, imaginează o cutie plată care o străpunge. Prin cele două capace de arie \(a\) ies contribuții egale \(Ea\). Prin pereții laterali săgețile trec paralel cu suprafața.

Folosim proprietatea sferelor de mai devreme, pe care o justificăm pentru cutii la secțiunea despre Maxwell. Suma ieșirilor este sarcina cuprinsă împărțită la \(\varepsilon_0\). În cutie ai fracția \(a/S\) din sarcină. Rezultă \(2Ea=Qa/(S\varepsilon_0)\). Între două plăci opuse câmpurile se adună, în exterior se anulează în această aproximație.

\[
E_{\rm între}=\frac Q{\varepsilon_0 S},\qquad
U_C=E_{\rm între}d,\qquad
\boxed{C=\frac{\varepsilon_0 S}{d}}.
\]

Presupune un gol de \(1\,\mathrm{\mu m}\). Pentru capacitatea noastră ai avea nevoie de \(S=10^{-4}\cdot10^{-6}/\varepsilon_0\simeq11{,}29\,\mathrm{m^2}\). Câmpul la încărcare completă ar fi \(5/10^{-6}=5\cdot10^6\,\mathrm{V/m}\). E un calcul geometric ideal. Într-un izolator material, sarcinile legate se pot deplasa puțin în sensuri opuse. Efectul, numit polarizare, reduce câmpul pentru aceeași sarcină liberă. În modelul liniar înlocuiești \(\varepsilon_0\) cu permitivitatea materialului. Dacă izolatorul cedează la câmp mare, începe să conducă și modelul se strică.

### 6.3. Prețul ultimului coulomb

La început muți sarcină aproape gratis, la sfârșit împotriva întregii tensiuni. Pentru o cantitate mică \(dq\), costul este \(U_C\,dq\). Pe un grafic al tensiunii în funcție de sarcină, suma acestor dreptunghiuri înguste este aria triunghiului de sub dreapta \(U_C=q/C\). Baza e \(Q\), înălțimea \(U_C\).

\[
\boxed{W_C=\frac{QU_C}{2}=\frac{CU_C^2}{2}}
=\frac{10^{-4}\cdot5^2}{2}=1{,}25\,\mathrm{mJ}.
\]

Sursa a lucrat la tensiune constantă. Ea a dat \(UQ=2{,}5\,\mathrm{mJ}\). Diferența de \(1{,}25\,\mathrm{mJ}\) s-a dus în rezistor. Vom verifica bilanțul și înainte de final, când nicio tensiune din circuit în afară de cea a sursei nu mai e constantă.

## 7. De ce încărcarea rapidă la început nu se termină brusc?

### 7.1. Din desen într-o ecuație care prezice viitorul

Iată montajul RC, numit după rezistență și capacitate. Înainte de momentul \(t=0\) condensatorul e descărcat și contactul e deschis. Închide contactul la zero. Săgeata arată sensul convențional pe care îl considerăm pozitiv.

```text
                I ──►
       ╭──●──●────[ R ]────╮
       │                   │
     + ●                 ──┴──  +Q
       U                        C
     − ●                 ──┬──  −Q
       │                   │
       ╰───────────────────╯
```

Citește turul pornind de jos. Urcăm cu \(U\), coborâm cu \(RI\), coborâm cu \(U_C\). În același timp, fiecare coulomb adus prin rezistor mărește cu un coulomb sarcina pozitivă de pe placa de sus. Din \(Q=CU_C\), pentru capacitate constantă, ai \(\Delta Q=C\Delta U_C\). Împarte la timp și fă intervalul tot mai scurt.

\[
U=RI+U_C,\qquad I=C\frac{dU_C}{dt},
\qquad \boxed{RC\frac{dU_C}{dt}=U-U_C}.
\]

Este o ecuație diferențială. Ea leagă valoarea necunoscută de ritmul ei de schimbare. Dacă acum ai \(U_C=0\), panta este \(5/(10\,000\cdot10^{-4})=5\,\mathrm{V/s}\). Dacă ai deja \(2{,}5\,\mathrm V\), panta scade la \(2{,}5\,\mathrm{V/s}\). Dreapta trasată la plecare ar ajunge la țintă după o secundă. Curba adevărată se desprinde imediat de ea.

### 7.2. Urmărește ce lipsește

Notează diferența rămasă cu \(D=U-U_C\). Când \(U_C\) urcă, \(D\) coboară exact atât. Timpul caracteristic \(\tau=RC\) chiar se măsoară în secunde, fiindcă \((\mathrm{V/A})(\mathrm{C/V})=\mathrm{C/A}=\mathrm s\). Ecuația devine \(dD/dt=-D/\tau\). Pe un pas scurt \(\Delta t\) presupui provizoriu că panta rămâne aceea de la începutul pasului.

\[
D_{\rm nou}\simeq D_{\rm vechi}
-\frac{D_{\rm vechi}}\tau\Delta t
=D_{\rm vechi}\left(1-\frac{\Delta t}{\tau}\right).
\]

Împarte durata \(t\) în \(n\) pași egali. De fiecare dată înmulțești cu același factor. După toți pașii ai \(U(1-t/(n\tau))^n\). Când \(n\) crește fără limită, pașii devin infinit de fini. Funcția definită prin limita \((1+x/n)^n\) se numește exponențială și se scrie \(\exp(x)\) sau \(\mathrm e^x\). Aici \(\mathrm e\) este baza exponențialei, distinctă de sarcina elementară.

De ce rezolvă limita chiar ecuația? Pe o durată suplimentară mică, factorul este \(\exp(-\Delta t/\tau)\). Desfă produsul din definiție. Termenul constant e unu, termenii cu o singură alegere a fracției dau împreună \(-\Delta t/\tau\), iar restul conțin cel puțin pătratul duratei. După împărțirea schimbării la \(\Delta t\), aceștia tind la zero. Am omis demonstrația riguroasă a convergenței. Rămâne exact panta cerută.

\[
\boxed{U_C(t)=U(1-\mathrm e^{-t/\tau})},\qquad
\boxed{I(t)=\frac UR\mathrm e^{-t/\tau}},\qquad
\tau=10\,000\cdot0{,}0001=1\,\mathrm s.
\]

```svg
<svg viewBox="0 0 640 292" role="img" aria-label="Tensiunile pe condensator și rezistor în primele cinci secunde">
<text class="centru" x="180" y="22">pe condensator</text>
<text class="centru" x="460" y="22">pe rezistor</text>
<path class="linie" d="M76 17H104"/>
<path class="linie2" d="M366 17H394"/>
<path class="ajutor punctat" d="M70 50V250H590 M70 50H590 M174 50V250"/>
<text class="centru" x="35" y="56">5 V</text>
<text class="centru" x="35" y="255">0 V</text>
<text class="centru" x="70" y="278">0 s</text>
<text class="centru" x="174" y="278">1 s</text>
<text class="centru" x="278" y="278">2 s</text>
<text class="centru" x="382" y="278">3 s</text>
<text class="centru" x="486" y="278">4 s</text>
<text class="centru" x="590" y="278">5 s</text>
<path class="linie" d="M70 250.00 L75 240.61 L80 231.66 L85 223.14 L90 215.01 L95 207.27 L100 199.88 L105 192.85 L110 186.14 L115 179.75 L120 173.66 L125 167.86 L130 162.32 L135 157.05 L140 152.03 L145 147.24 L150 142.67 L155 138.32 L160 134.18 L165 130.23 L170 126.46 L175 122.87 L180 119.45 L185 116.19 L190 113.08 L195 110.12 L200 107.30 L205 104.61 L210 102.05 L215 99.60 L220 97.28 L225 95.06 L230 92.94 L235 90.93 L240 89.01 L245 87.17 L250 85.43 L255 83.77 L260 82.18 L265 80.67 L270 79.23 L275 77.86 L280 76.55 L285 75.31 L290 74.12 L295 72.99 L300 71.91 L305 70.88 L310 69.90 L315 68.96 L320 68.07 L325 67.23 L330 66.42 L335 65.65 L340 64.91 L345 64.21 L350 63.54 L355 62.91 L360 62.30 L365 61.73 L370 61.18 L375 60.65 L380 60.15 L385 59.67 L390 59.22 L395 58.79 L400 58.37 L405 57.98 L410 57.61 L415 57.25 L420 56.91 L425 56.59 L430 56.28 L435 55.98 L440 55.70 L445 55.43 L450 55.18 L455 54.94 L460 54.70 L465 54.48 L470 54.27 L475 54.07 L480 53.88 L485 53.70 L490 53.52 L495 53.36 L500 53.20 L505 53.05 L510 52.91 L515 52.77 L520 52.64 L525 52.52 L530 52.40 L535 52.29 L540 52.18 L545 52.08 L550 51.98 L555 51.89 L560 51.80 L565 51.71 L570 51.63 L575 51.56 L580 51.48 L585 51.41 L590 51.35"/>
<path class="linie2" d="M70 50.00 L75 59.39 L80 68.34 L85 76.86 L90 84.99 L95 92.73 L100 100.12 L105 107.15 L110 113.86 L115 120.25 L120 126.34 L125 132.14 L130 137.68 L135 142.95 L140 147.97 L145 152.76 L150 157.33 L155 161.68 L160 165.82 L165 169.77 L170 173.54 L175 177.13 L180 180.55 L185 183.81 L190 186.92 L195 189.88 L200 192.70 L205 195.39 L210 197.95 L215 200.40 L220 202.72 L225 204.94 L230 207.06 L235 209.07 L240 210.99 L245 212.83 L250 214.57 L255 216.23 L260 217.82 L265 219.33 L270 220.77 L275 222.14 L280 223.45 L285 224.69 L290 225.88 L295 227.01 L300 228.09 L305 229.12 L310 230.10 L315 231.04 L320 231.93 L325 232.77 L330 233.58 L335 234.35 L340 235.09 L345 235.79 L350 236.46 L355 237.09 L360 237.70 L365 238.27 L370 238.82 L375 239.35 L380 239.85 L385 240.33 L390 240.78 L395 241.21 L400 241.63 L405 242.02 L410 242.39 L415 242.75 L420 243.09 L425 243.41 L430 243.72 L435 244.02 L440 244.30 L445 244.57 L450 244.82 L455 245.06 L460 245.30 L465 245.52 L470 245.73 L475 245.93 L480 246.12 L485 246.30 L490 246.48 L495 246.64 L500 246.80 L505 246.95 L510 247.09 L515 247.23 L520 247.36 L525 247.48 L530 247.60 L535 247.71 L540 247.82 L545 247.92 L550 248.02 L555 248.11 L560 248.20 L565 248.29 L570 248.37 L575 248.44 L580 248.52 L585 248.59 L590 248.65"/>
</svg>
```

| Timp de la închidere | Pe condensator | Pe rezistor | Curent |
|---:|---:|---:|---:|
| \(0\,\mathrm s\) | \(0\,\mathrm V\) | \(5\,\mathrm V\) | \(500\,\mathrm{\mu A}\) |
| \(0{,}5\,\mathrm s\) | \(1{,}967\,\mathrm V\) | \(3{,}033\,\mathrm V\) | \(303{,}3\,\mathrm{\mu A}\) |
| \(1\,\mathrm s\) | \(3{,}161\,\mathrm V\) | \(1{,}839\,\mathrm V\) | \(183{,}9\,\mathrm{\mu A}\) |
| \(2\,\mathrm s\) | \(4{,}323\,\mathrm V\) | \(0{,}677\,\mathrm V\) | \(67{,}7\,\mathrm{\mu A}\) |
| \(3\,\mathrm s\) | \(4{,}751\,\mathrm V\) | \(0{,}249\,\mathrm V\) | \(24{,}9\,\mathrm{\mu A}\) |
| \(5\,\mathrm s\) | \(4{,}966\,\mathrm V\) | \(0{,}034\,\mathrm V\) | \(3{,}37\,\mathrm{\mu A}\) |

Pornește cu \(5\,\mathrm V\), \(10\,\mathrm{k\Omega}\) și \(100\,\mathrm{\mu F}\), citește tensiunea după o secundă, apoi dublează doar rezistența și caută momentul când regăsești aceeași tensiune.

[[DEMO:rc]]

### 7.3. Ce moment ar vedea robotul?

Presupune că o intrare ideală își schimbă răspunsul când tensiunea atinge \(4\,\mathrm V\). Rezolvi \(4=5(1-\mathrm e^{-t/\tau})\), deci \(\mathrm e^{-t/\tau}=1/5\). Operația inversă exponențialei se numește logaritm natural. \(\ln 5\) este exponentul care pus la baza \(\mathrm e\) produce cinci. Prin urmare \(t=\tau\ln5\simeq1{,}609\,\mathrm s\). Pentru jumătate din tensiune obții \(\tau\ln2\simeq0{,}693\,\mathrm s\). Dublarea rezistenței dublează ambii timpi și înjumătățește curentul inițial.

Verifică energia la o secundă cu valorile nerotunjite. Sursa a mutat \(CU_C\simeq316{,}06\,\mathrm{\mu C}\), deci a dat \(UCU_C\simeq1{,}5803\,\mathrm{mJ}\). În condensator sunt \(CU_C^2/2\simeq0{,}4995\,\mathrm{mJ}\). Prin diferență, rezistorul a primit \(1{,}0808\,\mathrm{mJ}\). Poți controla independent adunând în timp \(RI^2\). Pătratul dublează exponentul, iar derivata lui \(\exp(-2t/\tau)\) aduce factorul \(-2/\tau\). Rezultă

\[
W_R(t)=\int_0^t RI(s)^2\,ds
=\frac{CU^2}{2}(1-\mathrm e^{-2t/\tau}).
\]

Litera \(s\) ține locul timpului care parcurge intervalul. La durată foarte mare rămâne jumătatea promisă. Dacă scoți sursa și unești capetele rămase prin rezistor, ecuația are acum \(U=0\) și pornește de la tensiunea existentă \(U_i\). Obții \(U_C=U_i\mathrm e^{-t/\tau}\). Curentul și-a schimbat semnul. O tensiune care ar sări instantaneu ar cere transferul unei sarcini finite în timp zero. Rezistorul limitează curentul și exclude saltul.

## 8. Cum transformi curentul într-o rotație?

### 8.1. O împingere laterală

Revenim la rezistorul singur, ca să avem continuu \(0{,}5\,\mathrm{mA}\). În jurul firului apare un efect pe care îl poți distinge de câmpul electric prin felul în care răspunde o sarcină de probă. Ține proba în repaus, apoi imagineaz-o trecând prin același loc cu viteze opuse. Partea din forță care își inversează sensul odată cu viteza ne permite să definim câmpul magnetic \(\vec B\).

Pentru a descrie direcția ai nevoie de o operație între săgeți. Pune degetele mâinii drepte pe direcția primei săgeți și curbează-le spre a doua pe drumul unghiular mai scurt. Degetul mare indică perpendiculara aleasă. Lungimea rezultatului este produsul lungimilor înmulțit cu sinusul unghiului dintre ele. Sinusul este raportul dintre cateta opusă unghiului și ipotenuză într-un triunghi dreptunghic. Aici selectează partea perpendiculară. Operația se numește produs vectorial, scris \(\times\).

\[
\boxed{\vec F=q(\vec E+\vec v\times\vec B)},\qquad
F_{\rm mag}=|q|vB\sin\theta.
\]

Legea forței Lorentz este o regulă experimentală. Pentru sarcină negativă întorci săgeata rezultată. Unitatea lui \(B\) este tesla, \(\mathrm T=\mathrm{N/(A\,m)}\). Dacă viteza este paralelă cu câmpul magnetic, efectul lateral dispare. Dacă e perpendiculară, efectul e maxim. În ambele cazuri partea magnetică face lucru mecanic nul asupra particulei, fiind perpendiculară pe viteză.

În jurul unui fir lung, drept, cu întoarcerea departe, săgețile magnetice sunt tangente la cercuri. Pune degetul mare în sensul curentului și celelalte degete îți dau sensul cercurilor. Vom deduce din legea lui Ampère că la distanța \(r\),

\[
B=\frac{\mu_0 I}{2\pi r}.
\]

Permeabilitatea vidului \(\mu_0\simeq1{,}25663706127\cdot10^{-6}\,\mathrm{N/A^2}\) fixează scara magnetică în [aceleași tabele NIST](https://physics.nist.gov/cuu/pdf/all.pdf). La \(r=0{,}01\,\mathrm m\), curentul nostru produce aproximativ \(10^{-8}\,\mathrm T\). Pentru a studia separat forța asupra firului presupunem de acum un câmp exterior uniform mult mai puternic, \(B=0{,}20\,\mathrm T\).

### 8.2. De la un electron la o latură de cadru

Un electron cu viteza de derivă calculată, perpendiculară pe acest câmp, contribuie în medie cu \(ev_dB\simeq2{,}35\cdot10^{-27}\,\mathrm N\). Într-o lungime \(a\) ai însă \(nAa\) electroni mobili. Adună contribuțiile. Mișcările dezordonate se compensează în medie, iar interacțiunile din conductor transmit forța către corpul solid.

\[
F=(nAa)ev_dB=(neAv_d)aB=\boxed{IaB}.
\]

În general \(\vec F=I\vec a\times\vec B\), cu \(\vec a\) orientat în sensul curentului. Imaginează o ramă pătrată cu latura \(a=0{,}04\,\mathrm m\). În desen te uiți de-a lungul axului ei. Punctul arată un curent care vine spre tine, ca vârful unei săgeți. Crucea arată un curent care se depărtează, ca penele din coadă.

```svg
<svg viewBox="0 0 640 232" role="img" aria-label="În câmp spre dreapta cele două forțe rotesc rama în sens orar">
<path class="ajutor" d="M180 110H460"/>
<circle class="linie" cx="165" cy="110" r="15"/>
<circle class="linie" cx="475" cy="110" r="15"/>
<circle class="plin" cx="165" cy="110" r="4"/>
<path class="linie" d="M467 102L483 118 M483 102L467 118"/>
<path class="linie2" d="M165 92V25 M158 35L165 25L172 35 M475 128V195 M468 185L475 195L482 185"/>
<text class="centru" x="132" y="42">F</text>
<text class="centru" x="507" y="187">F</text>
<path class="linie" d="M242 60H398 M388 53L398 60L388 67"/>
<text class="centru" x="320" y="41">câmp B</text>
<text class="centru" x="320" y="139">ax</text>
<circle class="plin" cx="320" cy="110" r="4"/>
<text class="centru" x="165" y="165">spre tine</text>
<text class="centru" x="475" y="75">în pagină</text>
</svg>
```

Pe fiecare latură activă ai \(F=0{,}0005\cdot0{,}04\cdot0{,}20=4\cdot10^{-6}\,\mathrm N\). Forțele se anulează ca translație. Însă ambele vor să rotească rama în același sens. Efectul de rotire, numit moment al forței, este forța înmulțită cu distanța perpendiculară de la ax la dreapta ei de acțiune. Poți vedea motivul urmărind o rotire mică. Un punct de două ori mai departe de ax parcurge un arc dublu, deci aceeași forță tangențială face lucru mecanic dublu.

Fiecare latură are acum brațul \(a/2\). Adunând obții \(2F(a/2)=IBa^2\). Pentru \(N=100\) ture de fir, numite spire, cu același curent și aceeași arie \(S=a^2\), rezultă

\[
\boxed{M=NIBS\sin\theta},\qquad
M_{\max}=100\cdot0{,}0005\cdot0{,}20\cdot0{,}04^2
=1{,}6\cdot10^{-5}\,\mathrm{N\,m}.
\]

Aici \(\theta\) este unghiul dintre perpendiculara pe ramă și câmp. Sinusul apare fiindcă brațul util se scurtează la rotire. Am adăugat o înfășurare ideală cu rezistență neglijabilă față de rezistor. Momentul calculat e pentru curentul dat, la pornire în poziția favorabilă. Pentru a continua rotația în același sens trebuie să inversezi curentul la trecerea prin pozițiile unde momentul ar schimba semnul. Această schimbare se numește comutație.

Dar cine plătește energia roții, dacă forța magnetică nu face lucru asupra unui electron? Până aici am calculat doar împingerea la pornire. Când conductorul însuși începe să se miște, apare încă o contribuție electrică în bilanțul circuitului.

## 9. Ce întoarce motorul spre sursă și ce păstrează o bobină?

### 9.1. Numără cât câmp străbate cadrul

Ține un carton în ploaie verticală. Orizontal interceptează toate picăturile care ar trece prin conturul lui văzut de sus. Înclinat, prezintă o arie proiectată mai mică. Pentru câmp magnetic uniform, produsul dintre câmp și aria proiectată perpendicular pe el este fluxul magnetic \(\Phi_B=BS\cos\theta\). Alegi o față drept pozitivă, cu o săgeată perpendiculară numită normală. Unghiul se măsoară față de aceasta. Unitatea este weberul, \(\mathrm{Wb}=\mathrm{T\,m^2}\).

Pentru a lega fluxul de tensiune, imaginează o latură mobilă de lungime \(a\) care alunecă pe două șine cu viteza \(v\), perpendicular pe ea însăși și pe câmp. În conductor, sarcinile sunt purtate cu bara. Forța magnetică pe coulomb de-a lungul barei are modulul \(vB\). Pe distanța \(a\), lucrul disponibil pe coulomb este \(Bav\). Dar în \(\Delta t\), bara mătură aria \(av\Delta t\). Fluxul se schimbă cu \(Bav\Delta t\). Același rezultat este deci ritmul de schimbare a fluxului.

```text
     șină          bară mobilă
    ────────────────┬────────────
        ×     ×     │    ×
                    │ ──► v
        ×     ×     │    ×
    ────────────────┴────────────
       câmpul intră în pagină
```

Legea lui Faraday extinde observația la spire în mișcare și la câmpuri care se schimbă chiar dacă firul stă pe loc. În al doilea caz apare un câmp electric cu circulație în jurul buclei. Numim tensiune electromotoare \(\mathcal E\) lucrul pe coulomb de-a lungul turului datorat inducției. Pentru spire identice, contribuțiile se adună.

\[
\boxed{\mathcal E=-N\frac{d\Phi_B}{dt}}.
\]

Alegi sensul turului cu degetele mâinii drepte când degetul mare arată normala pozitivă. Minusul exprimă regula lui Lenz. Curentul indus într-o buclă rezistivă închisă produce un câmp care se opune **schimbării** fluxului. Dacă fluxul scade, încearcă să-l susțină. Semnul invers ar face ca bara împinsă să accelereze singură, în timp ce rezistorul ar mai primi și căldură fără aport de energie.

În cadrul nostru fluxul maxim pe spiră este \(0{,}20\cdot0{,}04^2=0{,}00032\,\mathrm{Wb}\). Dacă scade de la maxim la zero în \(0{,}020\,\mathrm s\), tensiunea medie în sensul ales este \(100\cdot0{,}00032/0{,}020=1{,}6\,\mathrm V\). Am calculat o medie, fără să presupunem mișcare uniformă.

### 9.2. Factura mecanică a motorului

Măsurăm de acum unghiul în radiani, adică lungimea arcului împărțită la rază. Un tur are \(2\pi\) radiani. Dacă unghiul crește uniform, \(\theta=\omega t\), unde \(\omega\) este viteza unghiulară. Pe cercul de rază unu, coordonatele punctului sunt \((\cos\theta,\sin\theta)\). La o rotire mică, deplasarea este aproape tangentă, deci perpendiculară pe rază, cu componente proporționale cu \((-\sin\theta,\cos\theta)\). De aici vin derivatele cosinusului și sinusului. Înmulțești cu \(\omega\) fiindcă într-o secundă unghiul avansează cu acest ritm.

Din \(\Phi_B=BS\cos(\omega t)\) obții \(|\mathcal E|=NBS\omega|\sin\theta|\). În faza de motor, această tensiune se opune sursei. Presupune momentan \(\omega=100\,\mathrm{rad/s}\) și poziția de moment maxim pentru un curent dat. Neglijăm schimbarea energiei magnetice proprii în acel moment.

\[
|\mathcal E|=100\cdot0{,}20\cdot0{,}04^2\cdot100=3{,}2\,\mathrm V,
\qquad I=\frac{5-3{,}2}{10\,000}=0{,}18\,\mathrm{mA}.
\]

Înmulțește ecuația \(U=RI+|\mathcal E|\) cu \(I\). Ultimul termen este \(NIBS\omega|\sin\theta|=|M|\omega\), exact lucrul de rotație pe secundă. Sursa dă \(0{,}9\,\mathrm{mW}\), rezistorul primește \(0{,}324\,\mathrm{mW}\), rămân \(0{,}576\,\mathrm{mW}\) mecanici. Câmpul magnetic leagă mișcarea de-a lungul firului de mișcarea ramei. Sursa furnizează energia. Dacă forțezi mecanic rotația suficient de repede, sensul transferului se poate inversa. Ai un generator.

### 9.3. Când se schimbă propriul curent

Blochează mișcarea și îndepărtează câmpul exterior. Spirele, împreună numite bobină, își creează propriul câmp. Dacă geometria e fixă și răspunsul magnetic liniar, fluxul însumat prin spire e proporțional cu curentul. Factorul \(L=N\Phi_B/I\) se numește inductanță. Un henry înseamnă un volt înmulțit cu o secundă și împărțit la un amper. Legea lui Faraday dă tensiunea indusă \(-L\,dI/dt\). Căderea pe care sursa trebuie să o acopere are semn opus.

Pentru experimentul următor înlocuim cadrul cu o bobină ideală aleasă cu \(L=1\,\mathrm H\). N-am dedus această valoare din dimensiunile ramei. Păstrăm sursa și rezistorul, fără condensator. La conectare, curentul inițial e zero.

\[
U=RI+L\frac{dI}{dt},\qquad
\frac{dI}{dt}=\frac{U/R-I}{L/R}.
\]

Recunoști diferența față de țintă din circuitul RC. Înlocuiești tensiunea urmărită cu intensitatea, ținta cu \(U/R\), iar timpul caracteristic cu \(L/R\).

\[
\boxed{I(t)=\frac UR(1-\mathrm e^{-tR/L})},\qquad
\tau_L=\frac1{10\,000}\,\mathrm s=100\,\mathrm{\mu s}.
\]

Inițial curentul crește cu \(U/L=5\,\mathrm{A/s}\). După un timp caracteristic ajunge la \(0{,}316\,\mathrm{mA}\). În final, căderea pe bobina ideală dispare. Dacă încerci să oprești brusc curentul, raportul dintre schimbarea lui și durată devine mare. Poate apărea o tensiune mult peste cea a sursei. De aceea modelul unui contact care anulează instantaneu curentul fără alt efect este incomplet.

Unde a mers energia în timpul pornirii? Puterea primită de bobină e \(I L\,dI/dt\). Pe o creștere mică \(dI\), ea primește \(LI\,dI\). Adunarea desenează din nou un triunghi, cu baza \(I\) și înălțimea \(LI\).

\[
\boxed{W_L=\frac{LI^2}{2}}=\frac{1\cdot0{,}0005^2}{2}
=1{,}25\cdot10^{-7}\,\mathrm J.
\]

Ai acum două feluri de a stoca energie. Unul împiedică saltul tensiunii, celălalt împiedică saltul curentului. Ce se întâmplă dacă le lași să se alimenteze reciproc?

## 10. Când energia se întoarce și când primești rezonanță

### 10.1. Un pendul făcut din câmpuri

Încarcă din nou condensatorul la \(5\,\mathrm V\) prin rezistor. Separă-l apoi de sursă și de rezistor și închide circuitul numai prin bobina ideală de \(1\,\mathrm H\), inițial fără curent. Energia inițială este aceeași pe care am calculat-o, \(1{,}25\,\mathrm{mJ}\). De data aceasta nu am lăsat în model niciun loc unde să se transforme în căldură.

```text
   plăci încărcate ───────────► curent maxim
          ▲                          │
          │                          ▼
   curent maxim invers ◄────── plăci încărcate invers
```

Când condensatorul începe să împingă sarcină prin bobină, curentul crește și odată cu el energia magnetică. La descărcarea completă, tensiunea dintre plăci e zero. Asta înseamnă că ritmul de schimbare a curentului a ajuns la zero. Curentul însuși e atunci maxim. El continuă să transporte sarcină și încarcă plăcile cu semne inversate. Noua tensiune îl încetinește până se oprește. Apoi procesul se repetă invers.

Alege \(q\) sarcina cu semn de pe placa inițial pozitivă și \(i\) pozitiv când intră în acea placă. Prima descărcare are deci \(i<0\). Scrie turul fără sursă. Cum \(i=dq/dt\), derivata curentului este derivata derivatei sarcinii, scrisă \(d^2q/dt^2\).

\[
L\frac{di}{dt}+\frac qC=0
\quad\Longrightarrow\quad
\frac{d^2q}{dt^2}=-\frac q{LC}.
\]

Cauți o funcție care, derivată de două ori, se întoarce cu semn schimbat. Încearcă \(q=Q\cos(\omega_0t)\). Prima derivare dă \(-Q\omega_0\sin(\omega_0t)\), a doua dă \(-\omega_0^2q\). La început cosinusul este unu, sinusul zero, exact ce cer sarcina inițială și curentul inițial. Compară coeficienții.

\[
\boxed{\omega_0=\frac1{\sqrt{LC}}}
=\frac1{\sqrt{1\cdot10^{-4}}}=100\,\mathrm{rad/s}.
\]

Ai regăsit numeric viteza unghiulară aleasă pentru motor, dar aici unghiul spune unde te afli în ciclul de încărcare. Durata unui tur se numește perioadă \(T\). Numărul de tururi pe secundă este frecvența \(f\), în hertzi, \(\mathrm{Hz}\).

\[
T=\frac{2\pi}{\omega_0}\simeq0{,}06283\,\mathrm s,\qquad
f_0=\frac1T=\frac{\omega_0}{2\pi}\simeq15{,}92\,\mathrm{Hz}.
\]

Vârful curentului este \(Q\omega_0=0{,}0005\cdot100=0{,}05\,\mathrm A\). Verifică prin energie. \(\tfrac12\cdot1\cdot0{,}05^2=0{,}00125\,\mathrm J\). Cum s-a putut depăși curentul inițial de încărcare? La descărcare ai scos tocmai piesa care îl limita la \(0{,}5\,\mathrm{mA}\).

### 10.2. Dacă uiți rezistorul în buclă

Cu rezistor în serie apare termenul \(R\,dq/dt\). Energia scade în fiecare clipă cu puterea \(Ri^2\). Ca să afli dacă mai există oscilații, încearcă o soluție de forma \(q=q_0\exp(st)\). Fiecare derivare aduce factorul \(s\). După simplificare obții o ecuație de gradul al doilea.

\[
Ls^2+Rs+\frac1C=0,\qquad
s=\frac{-R\pm\sqrt{R^2-4L/C}}{2L}.
\]

Dacă expresia de sub radical e pozitivă, ambele rădăcini sunt reale și negative. Soluția se construiește adunând două exponențiale descrescătoare, cu coeficienți aleși pentru condițiile inițiale. Nu obții o succesiune de schimbări de semn. Pragul este \(R_{\rm critic}=2\sqrt{L/C}=200\,\Omega\). Rezistorul de \(10\,000\,\Omega\) e mult peste prag.

Sub prag poți evita radicalul unui număr negativ. Scrie \(q=\exp[-Rt/(2L)]y(t)\). La derivarea unui produs, fiecare factor contribuie cu propria schimbare înmulțită cu celălalt factor. Termenul cu produsul ambelor schimbări dispare la împărțirea prin pasul de timp. Aplică regula de două ori. Termenii cu prima derivată a lui \(y\) se anulează și rămâne

\[
y''+\left(\frac1{LC}-\frac{R^2}{4L^2}\right)y=0.
\]

Paranteza este acum pozitivă. Recunoști ecuația cosinusului, iar factorul exponențial micșorează treptat înălțimea oscilațiilor. Acest efect se numește amortizare.

### 10.3. Ce se întâmplă dacă împingi periodic

Înlocuiește sursa constantă cu una care își schimbă periodic semnul. După dispariția efectelor de pornire, presupune \(i=I_p\cos(\omega t)\), unde \(I_p\) este valoarea de vârf. Pe rezistor ai \(RI_p\cos(\omega t)\). Pe bobină ai \(-\omega LI_p\sin(\omega t)\). Pe condensator cauți tensiunea a cărei derivată înmulțită cu \(C\) reproduce curentul. Este \(I_p\sin(\omega t)/(\omega C)\), fără componentă constantă.

Termenii cu sinus sunt opuși. La \(\omega L=1/(\omega C)\) se anulează în orice moment. Obții iar \(\omega=\omega_0\). Aceasta e rezonanța de curent a circuitului serie. Ca să vezi de ce e maxim, adună contribuțiile. O combinație \(a\cos x+b\sin x\) este proiecția unei săgeți de componente \(a,b\) pe direcția \((\cos x,\sin x)\). Cea mai mare proiecție este lungimea săgeții, dată de Pitagora.

\[
\boxed{\frac{U_p}{I_p}=
\sqrt{R^2+\left(\omega L-\frac1{\omega C}\right)^2}}.
\]

Raportul amplitudinilor este modulul impedanței, opoziția totală la curent sinusoidal. La rezonanță rămâne \(R\). Cu rezistența noastră mare, maximul e foarte puțin pronunțat. E posibil să ai acest maxim la alimentare periodică, deși circuitul lăsat liber nu oscilează. Sunt două întrebări diferite puse aceluiași montaj.

## 11. Ce înseamnă de fapt cei 230 de volți de la priză?

### 11.1. O medie care nu anulează încălzirea

Întoarce-te la cadrul care se rotește uniform. Fără comutarea sensului la borne, tensiunea indusă urmează sinusul. Aceasta este imaginea simplificată a unei surse de tensiune alternativă. Pentru rețea folosim modelul \(u(t)=U_p\sin(2\pi ft)\), cu \(f=50\,\mathrm{Hz}\). Un ciclu durează \(1/50=0{,}020\,\mathrm s\). Într-o jumătate de ciclu sarcinile sunt împinse într-un sens, în următoarea invers. Media tensiunii pe un ciclu e zero.

Pune în model doar un rezistor. Curentul \(i=u/R\) își inversează sensul odată cu tensiunea. Produsul lor \(p=u^2/R\) rămâne pozitiv în ambele jumătăți. Caută tensiunea continuă care ar da aceeași încălzire medie. O numim valoare efectivă, uneori scrisă RMS.

\[
\frac{U_{\rm ef}^2}{R}=\frac1T\int_0^T\frac{u(t)^2}{R}\,dt,
\qquad
U_{\rm ef}=\sqrt{\frac1T\int_0^T u(t)^2\,dt}.
\]

Pentru sinus ai un calcul scurt. Sinusul și cosinusul reprezintă aceeași curbă deplasată cu un sfert de tură. Pătratele lor au medii egale pe un tur. Din Pitagora, \(\sin^2x+\cos^2x=1\). Fiecare pătrat are deci media \(1/2\).

\[
\boxed{U_{\rm ef}=\frac{U_p}{\sqrt2}},\qquad
U_p=230\sqrt2\simeq325{,}27\,\mathrm V.
\]

```svg
<svg viewBox="0 0 640 296" role="img" aria-label="O perioadă de tensiune alternativă și nivelul efectiv pozitiv">
<path class="ajutor" d="M70 30V250 M70 140H590"/>
<path class="linie2 punctat" d="M70 69.29H590"/>
<text class="mic centru" x="34" y="45">325</text>
<text class="mic centru" x="34" y="75">230</text>
<text class="mic centru" x="34" y="145">0</text>
<text class="mic centru" x="34" y="245">−325</text>
<text class="centru" x="101" y="19">volți</text>
<text class="centru" x="493" y="55">nivel efectiv</text>
<path class="linie" d="M70 140.00 L75 133.96 L80 127.95 L85 121.97 L90 116.07 L95 110.25 L100 104.54 L105 98.96 L110 93.53 L115 88.27 L120 83.19 L125 78.33 L130 73.69 L135 69.29 L140 65.15 L145 61.28 L150 57.70 L155 54.42 L160 51.45 L165 48.81 L170 46.50 L175 44.53 L180 42.91 L185 41.64 L190 40.73 L195 40.18 L200 40.00 L205 40.18 L210 40.73 L215 41.64 L220 42.91 L225 44.53 L230 46.50 L235 48.81 L240 51.45 L245 54.42 L250 57.70 L255 61.28 L260 65.15 L265 69.29 L270 73.69 L275 78.33 L280 83.19 L285 88.27 L290 93.53 L295 98.96 L300 104.54 L305 110.25 L310 116.07 L315 121.97 L320 127.95 L325 133.96 L330 140.00 L335 146.04 L340 152.05 L345 158.03 L350 163.93 L355 169.75 L360 175.46 L365 181.04 L370 186.47 L375 191.73 L380 196.81 L385 201.67 L390 206.31 L395 210.71 L400 214.85 L405 218.72 L410 222.30 L415 225.58 L420 228.55 L425 231.19 L430 233.50 L435 235.47 L440 237.09 L445 238.36 L450 239.27 L455 239.82 L460 240.00 L465 239.82 L470 239.27 L475 238.36 L480 237.09 L485 235.47 L490 233.50 L495 231.19 L500 228.55 L505 225.58 L510 222.30 L515 218.72 L520 214.85 L525 210.71 L530 206.31 L535 201.67 L540 196.81 L545 191.73 L550 186.47 L555 181.04 L560 175.46 L565 169.75 L570 163.93 L575 158.03 L580 152.05 L585 146.04 L590 140.00"/>
<text class="centru" x="70" y="277">0 ms</text>
<text class="centru" x="200" y="277">5 ms</text>
<text class="centru" x="330" y="277">10 ms</text>
<text class="centru" x="460" y="277">15 ms</text>
<text class="centru" x="590" y="277">20 ms</text>
</svg>
```

Cifra de pe priză indică valoarea efectivă. Vârful poate fi mai mare chiar pentru o sinusoidă perfectă. Pentru altă formă de undă revii la definiția cu pătratul. De exemplu, o tensiune care sare între \(+5\) și \(-5\,\mathrm V\) are pătratul constant și valoarea efectivă de \(5\,\mathrm V\).

La rezonanța din capitolul anterior, o sursă sinusoidală de \(5\,\mathrm V\) efectivi dă \(0{,}5\,\mathrm{mA}\) efectivi și aceeași putere medie de \(2{,}5\,\mathrm{mW}\) în rezistor. În general, dacă intensitatea întârzie față de tensiune cu un unghi \(\varphi\), numit defazaj, scrii \(i=I_p\sin(\omega t-\varphi)\). Desfaci sinusul diferenței. Termenul cu \(\sin x\cos x\) are medie zero fiindcă se compensează între sferturi succesive. Rămâne

\[
P_{\rm med}=U_{\rm ef}I_{\rm ef}\cos\varphi.
\]

Într-o bobină ideală, între curent și tensiune este un sfert de tură. Puterea medie e zero. Energia pe care o ia într-o parte a ciclului o restituie în alta.

### 11.2. Cum schimbă un transformator tensiunea

Imaginează două bobine separate în jurul aceluiași miez care ghidează câmpul magnetic. Prima, primarul, primește tensiunea alternativă. A doua, secundarul, alimentează sarcina. În [modelul transformatorului ideal descris de OpenStax](https://openstax.org/books/university-physics-volume-2/pages/15-6-transformers), fiecare spiră e străbătută de același flux variabil.

```text
    primar         flux comun          secundar
      ╭─╮        ╭───────────╮           ╭─╮
    ──┤ │        │           │           │ ├──
      │ │        │   miez    │           │ │
    ──┤ │        │           │           │ ├──
      ╰─╯        ╰───────────╯           ╰─╯
      Np                                  Ns
```

Aplică legea lui Faraday pe fiecare parte. Împarte modulele tensiunilor induse. Factorul comun \(|d\Phi_B/dt|\) dispare. Fără pierderi și cu o sarcină rezistivă, puterile medii sunt egale, deci curenții se schimbă în raport invers.

\[
\boxed{\frac{U_s}{U_p}=\frac{N_s}{N_p}},\qquad
\frac{I_s}{I_p}=\frac{N_p}{N_s}.
\]

Aici indicii \(p,s\) înseamnă primar și secundar, toate valorile sunt efective. Pentru \(230\,\mathrm V\) la intrare și \(5\,\mathrm V\) la ieșire, raportul primar la secundar ar fi \(230/5=46\). Pentru rezistorul nostru singur, curentul ideal din primar ar fi \(0{,}5\,\mathrm{mA}/46\simeq10{,}87\,\mathrm{\mu A}\). În realitate există pierderi, flux care nu leagă ambele bobine și curent necesar magnetizării miezului.

Observă capcana. Cei cinci volți de la secundar sunt alternativi, cu vârf \(5\sqrt2\simeq7{,}07\,\mathrm V\). Sursa inițială menținea permanent aceeași polaritate. Pentru a obține acest comportament mai trebuie să orientezi alternanțele în același sens, să reduci variațiile și să stabilizezi tensiunea. Aceste operații se numesc redresare, filtrare și reglare. Condensatorul poate da temporar sarcină între două vârfuri, exact ca la descărcarea RC. Dacă prin primar trece un curent constant, fluxul rămâne constant și tensiunea indusă în secundar este zero. Acesta e un model de calcul, nu o schemă de construit la priză.

## 12. Cum încap toate acestea în legile lui Maxwell?

### 12.1. Două moduri de a însuma săgeți

Până acum ai folosit când forțe în puncte, când tensiuni pe trasee, când fluxuri prin suprafețe. Ca să formulezi legile generale ai nevoie de două măsurători. Pentru **circulație**, mergi pe un contur, proiectezi câmpul pe fiecare pas și aduni. Pentru **flux**, împarți o suprafață în petice, proiectezi câmpul pe normala fiecărui petic și înmulțești cu aria lui. Aduni rezultatele cu semn. Vectorul \(d\vec A\) are lungimea egală cu aria mică și orientarea normalei.

Un cerc pe semnul integralei înseamnă că ai închis drumul sau suprafața. La o suprafață închisă, normala arată în afară. La o suprafață cu margine, alegi sensul conturului și normala împreună, după regula mâinii drepte. Scriem legile în vid, cu toate sarcinile și toți curenții contabilizați explicit. Contururile de integrare stau pe loc.

**Legea electrică a lui Gauss** spune cât câmp electric iese în total dintr-o suprafață închisă.

\[
\boxed{\oiint_S\vec E\cdot d\vec A=\frac{Q_{\rm interior}}{\varepsilon_0}}.
\]

Pentru o sarcină în centrul unei sfere, înmulțește \(kq/r^2\) cu \(4\pi r^2\). Rezultă exact \(q/\varepsilon_0\). Deformează acum sfera. Un con foarte îngust pornit din sarcină decupează pe suprafață un petic. Proiecția peticului perpendicular pe rază crește ca pătratul distanței, anulând scăderea câmpului. Dacă raza intră din nou în suprafață, contribuția la intrare anulează o ieșire. Pentru o sarcină exterioară toate intrările și ieșirile se împerechează. Aduni apoi pentru toate sarcinile. Așa ajungi de la sferă la cutia folosită pentru condensator.

Închide numai placa pozitivă încărcată complet. Fluxul electric net este \(0{,}0005/\varepsilon_0\simeq5{,}647\cdot10^7\,\mathrm{V\,m}\). Închide ambele plăci și obții zero, deși între plăci câmpul este intens.

**Legea magnetică a lui Gauss** spune că fluxul magnetic net prin orice suprafață închisă este zero.

\[
\boxed{\oiint_S\vec B\cdot d\vec A=0}.
\]

În această descriere nu există sarcină magnetică izolată care să joace rolul lui \(q\). Cât flux magnetic intră tot atâta iese. Asta permite să calculezi fluxul printr-un contur întinzând peste el fie un disc, fie o suprafață bombată. Cele două suprafețe lipite formează o incintă, iar diferența fluxurilor e zero.

**Legea lui Faraday** spune ce măsori făcând un tur cu o probă electrică atunci când se schimbă fluxul magnetic prin suprafața \(S\) mărginită de conturul \(\partial S\).

\[
\boxed{\oint_{\partial S}\vec E\cdot d\vec l
=-\frac d{dt}\int_S\vec B\cdot d\vec A}.
\]

Acum vezi limita imaginii cu diferențele de nivel. La un flux magnetic variabil poți reveni la punctul de plecare cu lucru electric pe coulomb diferit de zero. În calculele cu bobine am ținut seama de acest lucru prin tensiunea indusă. Dacă modifici și drumul de măsură, poți cuprinde alt flux variabil.

**Legea lui Ampère completată de Maxwell** leagă circulația câmpului magnetic atât de curentul care traversează suprafața, cât și de variația fluxului electric.

\[
\boxed{\oint_{\partial S}\vec B\cdot d\vec l
=\mu_0\left(I_S+\varepsilon_0\frac d{dt}
\int_S\vec E\cdot d\vec A\right)}.
\]

Pentru firul lung în regim constant dispare derivata. Pe cercul de rază \(r\), simetria dă același \(B\) tangent peste tot. Ai \(B\,2\pi r=\mu_0 I\), formula promisă. Cu \(0{,}5\,\mathrm{mA}\) circulația este \(6{,}283\cdot10^{-10}\,\mathrm{T\,m}\).

### 12.2. De ce lipsea un termen între plăci

Trasează un cerc în jurul firului care încarcă placa. Printr-un disc sprijinit pe cerc trece curentul din fir. Bombează acum suprafața până trece printre plăci și ocolește placa, păstrând cercul. Prin gol nu trece niciun electron de la o placă la alta. Cum ar putea același contur să dea două circulații diferite?

Între plăci, în aproximația uniformă, fluxul electric este \(ES=Q/\varepsilon_0\). Derivează și înmulțește cu \(\varepsilon_0\).

\[
I_{\rm deplasare}=\varepsilon_0\frac{d(ES)}{dt}
=\frac{dQ}{dt}=I.
\]

Acest termen se numește curent de deplasare. După o secundă are \(183{,}9\,\mathrm{\mu A}\), la fel ca în fir. Denumirea nu implică transport de electroni prin vid. Este contribuția câmpului electric variabil la circulația magnetică. După încărcarea completă, câmpul electric rămâne, derivata dispare. Tocmai termenul care a reparat bilanțul ne va permite să descriem lumina departe de fire.

### 12.3. Micșorează cutia și conturul

Dacă vrei să afli ce se întâmplă într-un singur punct, micșorează cutia în jurul lui. Împarte fluxul net la volumul cutiei înainte să iei limita. Rezultatul se numește **divergență**. Pe fețele opuse perpendiculare pe axa \(x\), diferența contribuțiilor este schimbarea componentei \(E_x\) înmulțită cu aria feței. Împărțind la volum rămâne schimbarea componentei împărțită la grosimea pe \(x\). Repetă pe celelalte axe.

\[
\nabla\cdot\vec E=
\frac{\partial E_x}{\partial x}+
\frac{\partial E_y}{\partial y}+
\frac{\partial E_z}{\partial z}.
\]

Semnul \(\partial\) înseamnă că variezi doar mărimea de jos și le ții fixe pe celelalte, inclusiv timpul când derivezi după poziție. Numim asta derivată parțială. Simbolul \(\nabla\), citit „nabla”, grupează cele trei operații de derivare după coordonate.

Micșorează acum un dreptunghi în planul \(xy\). Împarte circulația la aria lui. Pe laturile paralele cu \(y\) rămâne schimbarea lui \(E_y\) după \(x\). Pe cele paralele cu \(x\) parcurgi sensurile invers și scazi schimbarea lui \(E_x\) după \(y\). Obții componenta după \(z\) a unei săgeți numite **rotor**.

\[
(\nabla\times\vec E)_z=
\frac{\partial E_y}{\partial x}-\frac{\partial E_x}{\partial y}.
\]

Celelalte componente se obțin rotind literele \(x\to y\to z\to x\). Rotorul măsoară circulația locală pe unitatea de arie. Liniile curbe pe un desen nu sunt suficiente pentru a decide dacă e nenul. În afara firului lung, cercurile magnetice se văd clar, dar un mic contur care nu cuprinde firul are circulație zero în regim constant.

Cu \(\rho_q\) sarcina pe volum și \(\vec J\) curentul pe arie orientat în sensul curentului convențional, cele patru legi locale sunt

\[
\begin{aligned}
\nabla\cdot\vec E&=\rho_q/\varepsilon_0,&
\nabla\cdot\vec B&=0,\\
\nabla\times\vec E&=-\partial_t\vec B,&
\nabla\times\vec B&=\mu_0\vec J+\mu_0\varepsilon_0\partial_t\vec E.
\end{aligned}
\]

Am prescurtat derivarea după timp prin \(\partial_t\). Dacă aduni cutiuțele la loc, fluxurile prin fețele comune se anulează. Dacă alături dreptunghiurile, drumurile interioare se parcurg în ambele sensuri și se anulează. Aceasta e ideea teoremelor care fac trecerea între forma locală și cea integrală. Am omis condițiile tehnice pentru suprafețe și câmpuri cu discontinuități.

## 13. Cum pleacă lumina de la bec?

### 13.1. Urmărește o creastă

Imaginează două sonde în vid, una lângă bec și una mai departe. Prima înregistrează o variație a câmpului electric. A doua vede aceeași formă puțin mai târziu. Din distanță și întârziere ai putea măsura viteza. Putem oare s-o prezicem doar din ce am aflat despre atracția sarcinilor și despre câmpul din jurul firului?

Alege axa \(x\) de la o sondă la alta. În porțiunea studiată nu sunt sarcini sau curenți. Simplificăm geometria și presupunem că pe orice plan perpendicular pe \(x\) toate sondele ar citi la fel în același moment. Aceasta este o undă plană. Alegem câmpul electric orientat după \(y\) și pe cel magnetic după \(z\). Literele \(E,B\) desemnează aici componente cu semn.

```text
                 y
                 ▲ E
                 │
       B spre noi ⊙──────────────► x
                         propagare
```

În rotorul electric calculat mai sus rămâne numai derivata lui \(E_y\) după \(x\). În componenta după \(y\) a rotorului magnetic rămâne minus derivata lui \(B_z\) după \(x\). Legile lui Faraday și Ampère–Maxwell devin

\[
\partial_x E=-\partial_t B,\qquad
-\partial_x B=\mu_0\varepsilon_0\partial_t E.
\]

Prima egalitate îți spune cum se schimbă în timp câmpul magnetic dacă două sonde vecine citesc câmpuri electrice diferite. A doua îți dă schimbarea electrică din diferența magnetică. Poți elimina una dintre necunoscute. Derivează prima relație după poziție și folosește a doua. Pentru câmpuri suficient de netede poți inversa ordinea celor două derivări.

\[
\partial_x^2 E=-\partial_t(\partial_x B)
=\mu_0\varepsilon_0\partial_t^2 E.
\]

În stânga măsori cum se schimbă panta desenului de la un loc la altul. În dreapta măsori cum se schimbă ritmul citirii la o sondă fixă. Ca să vezi legătura cu viteza, desenează un profil oarecare \(g\) pe o foaie transparentă. Glisează foaia spre dreapta cu viteza \(v\). Ce vezi acum în dreptul lui \(x\) se afla la început la \(x-vt\). Așadar \(E(x,t)=g(x-vt)\).

Când înaintezi cu un pas pe axă, argumentul lui \(g\) crește cu acel pas. Când aștepți un pas de timp, argumentul scade cu pasul înmulțit cu \(v\). Fiecare derivare după timp aduce deci un factor \(-v\). După două derivări obții \(g''=\mu_0\varepsilon_0v^2g''\). Oriunde profilul are curbură nenulă poți simplifica. Pentru viteza pozitivă găsești

\[
\boxed{c=\frac1{\sqrt{\mu_0\varepsilon_0}}}
\simeq\frac1{\sqrt{1{,}25663706127\cdot10^{-6}
\cdot8{,}8541878188\cdot10^{-12}}}
\simeq299\,792\,458\,\mathrm{m/s}.
\]

Este viteza luminii în vid. În [sistemul actual de unități](https://physics.nist.gov/cuu/pdf/all.pdf) valoarea lui \(c\) este exactă, iar cele două constante din tabel sunt legate prin această relație. Am dedus viteza permisă de ecuații. Înlocuirea cu datele de azi verifică aritmetica, fără să constituie o măsurătoare independentă.

Mai poți verifica ceva cu prima ecuație. Pentru unda spre dreapta, \(B=E/c\) dă \(-\partial_t B=g'\), exact cât \(\partial_x E\). Am exclus un câmp constant suprapus. La un vârf electric ales de \(1\,\mathrm{V/m}\) ai simultan un vârf magnetic de \(3{,}336\cdot10^{-9}\,\mathrm T\). În circuitul LC, când energia electrică era maximă, cea magnetică era zero. Aici ambele câmpuri ating maximul împreună și profilul se deplasează.

### 13.2. Pe unde intră energia în fir?

Întoarce-te la firul drept. În metal ai un câmp electric de-a lungul lui, iar în jur ai cercurile magnetice. Există o regulă care îți spune pe unde trece energia. În vid, energia care traversează în fiecare secundă o suprafață unitară perpendiculară pe direcția transportului este modulul vectorului lui Poynting,

\[
\vec S=\frac{\vec E\times\vec B}{\mu_0}.
\]

Poți vedea originea regulii chiar în unda noastră. Înmulțește prima ecuație cu \(B/\mu_0\), a doua cu \(E/\mu_0\) și grupează termenii folosind derivarea produsului. Obții

\[
\partial_t\left(\frac{\varepsilon_0 E^2}{2}
+\frac{B^2}{2\mu_0}\right)=-\partial_x\left(\frac{EB}{\mu_0}\right).
\]

Prima paranteză e energia pe volum. Recunoști partea electrică dacă împarți \(CU_C^2/2\) la volumul \(Sd\) dintre plăci și înlocuiești \(C=\varepsilon_0 S/d\), \(U_C=Ed\). Dacă prin dreapta unei felii iese mai multă energie decât intră prin stânga, rezerva feliei scade. Acesta e sensul minusului. Am demonstrat cazul cu o singură direcție. [Forma generală a bilanțului](https://openstax.org/books/university-physics-volume-2/pages/16-3-energy-carried-by-electromagnetic-waves) ține seama și de energia dată sarcinilor.

Aplică regula chiar la exteriorul firului cilindric, în regim stabil. Componenta electrică de-a lungul suprafeței e aceeași ca imediat înăuntru. Înmulțită vectorial cu câmpul circular, dă o săgeată orientată **spre interior**. Pentru raza firului \(b\), aria laterală este \(2\pi b\ell\). Puterea care intră prin ea este

\[
\frac{E B}{\mu_0}2\pi b\ell
=\frac{U_{\rm fir}}{\ell}\frac{I}{2\pi b}2\pi b\ell
=U_{\rm fir}I\simeq8{,}4\,\mathrm{nW}.
\]

Ai regăsit căldura din fir pornind de data aceasta din spațiul înconjurător. În cablul veiozei, ambele conductoare contribuie la câmpuri. Ele ghidează energia spre bec. Geometria exactă și materialul izolator contează pentru viteza semnalului din cablu, deci nu îi atribuim automat viteza din vid.

### 13.3. Ce schimbă frecvența

Distanța dintre două creste succesive este lungimea de undă \(\lambda\), citită „lambda”. În timpul unei perioade, prima creastă înaintează exact cu această distanță. În vid,

\[
\boxed{\lambda=cT=\frac cf}.
\]

Imaginează că desfaci cele două capete ale unui circuit și le prelungești în direcții opuse. O sursă alternativă mută electronii când spre un capăt, când spre celălalt. Sarcinile accelerate produc o perturbație care se poate propaga până departe. Ai o [antenă dipol](https://openstax.org/books/university-physics-volume-2/pages/16-2-plane-electromagnetic-waves). La recepție, câmpul electric al undei împinge electronii din alt conductor. Un circuit cu rezonanță pronunțată poate selecta din semnal o bandă îngustă de frecvențe.

La frecvența noastră LC, \(\lambda=c\,2\pi/100\simeq18\,837\,\mathrm{km}\). Firul de un metru e minuscul în comparație. Sarcinile de la capetele lui produc contribuții care se compensează în mare parte la distanță. O oscilație electrică locală poate fi ușor de măsurat chiar când radiază foarte slab.

Șirul undelor ordonate după frecvență se numește [spectru electromagnetic](https://science.nasa.gov/ems/). Mergând către frecvențe mai mari întâlnești undele radio, microundele, infraroșul, lumina vizibilă, ultravioletul, razele X și razele gamma. Numele benzilor sunt convenții, iar unele se suprapun. Ochiul vede doar o fâșie. În ea, roșul are lungime de undă mai mare decât violetul.

Alege din lumina veiozei o componentă cu \(f=6\cdot10^{14}\,\mathrm{Hz}\). În vid obții

\[
\lambda=\frac{299\,792\,458}{6\cdot10^{14}}\,\mathrm m
\simeq499{,}65\,\mathrm{nm}.
\]

Cum aflăm câtă energie lasă lumina într-un detector? Ecuațiile clasice îți dau fluxul de energie. La absorbție observi transferuri în porții numite fotoni. Pentru o frecvență dată, energia unei porții este proporțională cu frecvența. Aceasta este o lege din [fizica cuantică](cuantica.html). Factorul de proporționalitate este [constanta lui Planck](https://physics.nist.gov/cuu/pdf/all.pdf).

\[
\boxed{E_\gamma=hf}=
6{,}62607015\cdot10^{-34}\,\mathrm{J\,s}
\cdot6\cdot10^{14}\,\mathrm{s^{-1}}
\simeq3{,}976\cdot10^{-19}\,\mathrm J.
\]

Un electronvolt este energia câștigată de un electron accelerat printr-o diferență de un volt. Împarte rezultatul în jouli la \(1{,}602176634\cdot10^{-19}\) și obții \(2{,}481\,\mathrm{eV}\). La aceeași frecvență, dacă dublezi energia totală primită, dublezi numărul de fotoni absorbiți.

Pornește în vizibil, dublează frecvența și urmărește cum se schimbă lungimea de undă, energia unui foton și numele benzii.

[[DEMO:spectru]]

## 14. Ce a rămas în bec?

### 14.1. Urmărește energia până la perete

Acum poți răspunde la întrebarea de la început. Închizi contactul veiozei. Schimbarea câmpului se propagă de-a lungul cablului. Electronii din filament capătă o derivă care își schimbă periodic sensul. În ambele sensuri câmpul le dă energie, iar ei o transferă structurii filamentului. În primele clipe o parte din energie rămâne acolo și temperatura urcă. După stabilizare, pe durata unui ciclu, filamentul cedează în medie cât primește.

Un corp cald emite unde cu multe frecvențe. Pe măsură ce temperatura crește, o parte tot mai mare din radiație ajunge în [domeniul vizibil](https://science.nasa.gov/ems/09_visiblelight/) în cazul filamentului. Undele întâlnesc roata. Spițele opace absorb sau împrăștie lumina care altfel ar fi ajuns pe perete. Acolo vezi umbra. Din porțiunile luminate, o parte din lumină se întoarce spre ochiul tău.

Într-un LED, materialul are grupuri de stări cu energii permise, despărțite de un interval fără stări. Locul rămas liber când un electron părăsește grupul inferior se numește gol. Un alt electron poate coborî din grupul superior și ocupa locul liber. La această [recombinare](https://www1.eere.energy.gov/buildings/publications/pdfs/ssl/ee_lighting_vol2.pdf#page=148), diferența de energie poate pleca sub forma unui foton. Pentru fotonul nostru, trecerea trebuie să elibereze aproximativ \(2{,}481\,\mathrm{eV}\) dacă toată diferența merge în lumină. Vezi și [De la nisip la procesor](semiconductori.html).

Câți astfel de fotoni ar putea da o singură încărcare a condensatorului? Imaginează un dispozitiv ideal care transformă întreaga energie stocată în lumină de frecvența aleasă. Împarte rezerva la prețul unei porții.

\[
N_\gamma=\frac{W_C}{hf}
=\frac{1{,}25\cdot10^{-3}}{3{,}97564209\cdot10^{-19}}
\simeq3{,}14\cdot10^{15}.
\]

Este o limită energetică pentru ipoteza aleasă. Într-un dispozitiv real o parte din energie încălzește piesele și poate rămâne energie în condensator. Asemănarea cu numărul de electroni mutați e întâmplătoare. Dublează frecvența și vei înjumătăți numărul de fotoni disponibili fără să fi schimbat sarcina de pe plăci.

### 14.2. Unde se oprește experimentul

**La 230 V rămâi la desen.** Dacă o persoană ajunge să închidă o cale de curent, curentul prin corp poate fi mortal. Pielea umedă și contactele diferite schimbă mult rezultatul. Ar fi periculos să înlocuiești corpul cu rezistorul nostru și să tragi concluzii despre siguranță. [HSE explică riscurile șocului electric](https://www.hse.gov.uk/electricity/injuries.htm).

O protecție diferențială compară curentul care pleacă și pe cel care se întoarce. O diferență poate însemna că o parte a găsit alt drum. Dispozitivul poate întrerupe alimentarea, însă [nu detectează toate situațiile periculoase](https://www.hse.gov.uk/electricity/electricequip.htm). Dacă vezi izolație ruptă sau o priză deteriorată, nu atingi nimic și anunți un adult. Lasă verificarea și reparația unui electrician calificat.

### 14.3. Circuitul de pe masă, cap la cap

Reia acum simularea de la zero. În prima clipă, pe plăci nu există diferență de potențial. Tot ce oferă sursa cade pe rezistor. Curentul acela îți fixează deriva în cupru. Pe măsură ce se adună sarcina, tensiunea rămasă pe rezistor scade. După o secundă, pe condensator ai puțin peste trei din cei cinci volți. După un timp foarte lung, desfaci circuitul și alegi ce faci cu rezerva.

```text
                5 V continuu
                     │
                     ▼
        10 kΩ în serie cu 100 µF
                     │
       la pornire    │  0,5 mA → derivă de 73,4 nm/s
                     ▼
          după 1 s   │  3,161 V pe plăci
                     │  1,839 V pe rezistor
                     │  183,9 µA prin fir
                     ▼
         la limită   │  5 V și 500 µC
                     │  2,5 mJ de la sursă
          ╭──────────┴──────────────╮
          ▼                         ▼
  1,25 mJ în rezistor       1,25 mJ pe plăci
                                    │
                         alegi o descărcare
                        ╭───────────┴───────────╮
                        ▼                       ▼
                 bobină de 1 H          lumină ideală
                 15,92 Hz               499,65 nm
                 vârf de 50 mA          3,14 × 10¹⁵ fotoni
```

Cele două ramuri de jos sunt experimente alternative. Dacă ai transformat toată energia în lumină, ai terminat rezerva. Pentru un nou ciclu trebuie să încarci iar condensatorul.

### 14.4. Formulele pe care le poți reconstrui din desen

| Ce urmărești | Relația | Când o folosești |
|---|---|---|
| Sarcină și forță | \(N=\lvert q\rvert/e,\quad F=k\lvert q_1q_2\rvert/r^2,\quad k=1/(4\pi\varepsilon_0)\) | Sarcini punctiforme fixe în vid |
| Câmp electric | \(\vec E=\vec F_{\rm el}/q,\quad E=k\lvert q_{\rm sursă}\rvert/r^2\) | Forța pe o probă, apoi cazul unei surse punctiforme |
| Lucru și tensiune | \(W=\vec F\cdot\vec s,\quad U_{AB}=W_{AB}/q=V_A-V_B=\int_A^B\vec E\cdot d\vec l\) | Forță constantă în prima formulă, câmp electrostatic în ultima |
| Potențial | \(V=kq/r\) | Sursă punctuală, zero la infinit |
| Curent și derivă | \(I=dq/dt,\quad \lvert I\rvert=neAv_d,\quad J=I/A\) | Flux uniform prin secțiune |
| Conducție | \(v_d=eE\tau_m/m,\quad \rho=m/(ne^2\tau_m),\quad E=\rho J\) | Model microscopic staționar, în modul |
| Rezistor | \(R=\rho\ell/A,\quad U=RI,\quad P=UI=I^2R=U^2/R\) | Fir uniform, rezistență constantă |
| Nod și tur | \(\sum I_{\rm intră}=\sum I_{\rm ies},\quad\sum\Delta V=0\) | Fără acumulare în nod, inducția contabilizată |
| Rețea | \(R_s=\sum R_i,\quad 1/R_p=\sum 1/R_i,\quad U_M=UR_2/(R_1+R_2)\) | Serie, paralel, divizor fără sarcină suplimentară |
| Plăci | \(Q=CU_C,\quad C=\varepsilon_0 S/d,\quad E=U_C/d\) | Ultimele două pentru plăci plane în vid, fără margini |
| Stocare electrică | \(I=C\,dU_C/dt,\quad W_C=CU_C^2/2\) | Curent orientat spre placa de referință |
| RC | \(\tau=RC,\quad U_C=U+(U_i-U)\mathrm e^{-t/\tau},\quad I=(U-U_C)/R\) | Sursă constantă, inclusiv \(U=0\) la descărcare |
| Prag și căldură | \(t=-\tau\ln(1-U_C/U),\quad W_R=CU^2(1-\mathrm e^{-2t/\tau})/2\) | Încărcare de la zero |
| Magnetism | \(\vec F=q(\vec E+\vec v\times\vec B),\quad B=\mu_0 I/(2\pi r)\) | Forța Lorentz, apoi fir lung cu curent constant |
| Motor | \(\vec F=I\vec a\times\vec B,\quad M=NIBS\sin\theta,\quad P_{\rm mec}=M\omega\) | Câmp uniform, moment în sensul rotației |
| Inducție | \(\Phi_B=BS\cos\theta,\quad\mathcal E=-N\,d\Phi_B/dt\) | Suprafață plană în câmp uniform, spire identice |
| Bobină | \(N\Phi_B=LI,\quad U_L=L\,dI/dt,\quad W_L=LI^2/2\) | Inductanță constantă |
| RL | \(\tau_L=L/R,\quad I=(U/R)(1-\mathrm e^{-t/\tau_L})\) | Pornire de la zero |
| LC și RLC | \(\omega_0=1/\sqrt{LC},\quad R_{\rm critic}=2\sqrt{L/C}\) | Oscilație liberă ideală, apoi pragul amortizării în serie |
| Răspuns sinusoidal | \(U_p/I_p=\sqrt{R^2+(\omega L-1/(\omega C))^2}\) | RLC serie după stabilizare |
| Alternativ | \(f=1/T=\omega/(2\pi),\quad U_{\rm ef}=U_p/\sqrt2,\quad P_{\rm med}=U_{\rm ef}I_{\rm ef}\cos\varphi\) | Tensiune și curent sinusoidale |
| Transformator | \(U_s/U_p=N_s/N_p=I_p/I_s\) | Model ideal, indicele \(p\) indică primarul |
| Gauss | \(\nabla\cdot\vec E=\rho_q/\varepsilon_0,\quad\nabla\cdot\vec B=0\) | Flux net pe volum |
| Faraday și Ampère–Maxwell | \(\nabla\times\vec E=-\partial_t\vec B,\quad\nabla\times\vec B=\mu_0(\vec J+\varepsilon_0\partial_t\vec E)\) | Circulație pe arie |
| Undă | \(c=1/\sqrt{\mu_0\varepsilon_0},\quad B=E/c,\quad\lambda=c/f\) | Undă plană în vid |
| Energie transportată | \(\vec S=\vec E\times\vec B/\mu_0,\quad E_\gamma=hf,\quad N_\gamma=W/(hf)\) | Flux de energie în vid, apoi fotoni de aceeași frecvență |

Gândește-te la lanțul unei biciclete. Prin dreptul foii din față trec tot atâtea zale câte se întorc. La roata din spate poți totuși ridica bicicleta pe un deal. Când te uiți din nou la veioză, pune două întrebări separate. Câtă sarcină se întoarce prin cablu? Toată, în bilanțul unui ciclu. Unde s-a dus energia primită de filament? O parte din ea îți arată chiar acum umbra roții pe perete.
