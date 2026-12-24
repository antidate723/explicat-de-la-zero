# Cum merg senzorii

## 1. De unde știe robotul când să frâneze?

Ai lipit o bucată de bandă pe podea la un metru de perete. Așezi robotul cu fața aparatului de măsură deasupra benzii. Pe ecran apare un metru. Ridici puțin botul robotului, îl lași jos și pornești motoarele. Cifra tremură. Când roțile patinează, programul care numără rotațiile spune că ai trecut deja prin perete.

**Ce a simțit, de fapt, robotul și cum ajungi de acolo la o decizie în care poți avea încredere?**

Hai să păstrăm banda pe podea. Tu știi unde e. Programul nu o vede. O vei folosi ca reper independent, ca să poți deosebi un calcul care arată frumos de unul care descrie lumea.

```text
  Distanță până la perete            Înclinarea șasiului
             │                                │
             ▼                                ▼
       Întârzierea unui ecou          Deplasarea unei mase
             │                                │
             ╰───────────────┬────────────────╯
                             ▼
                    Semnal electric
                             │
                   Îl mărești și alegi
                   ce variații păstrezi
                             │
                             ▼
                  Citești la momente fixe
                  și alegi un cod numeric
                             │
                             ▼
                  Compari cu repere cunoscute
                  și combini măsurătorile
                             │
                             ▼
                    Continui sau frânezi?
```

Un **senzor** lasă o mărime pe care vrei s-o cunoști să schimbe ceva ce poți citi. Într-un termometru cu lichid, temperatura schimbă volumul lichidului. Tubul îngust transformă o schimbare mică de volum într-o schimbare vizibilă de înălțime. Gradațiile îți permit să citești temperatura. Robotul are nevoie de un echivalent electric al coloanei și de un echivalent numeric al gradațiilor.

### 1.1. Citești efectul și cauți cauza

Imaginează-ți o riglă care a pierdut capătul din stânga. Când așezi un obiect, citești poziția ambelor capete și scazi. Tocmai ai eliminat o eroare fixă de origine. Acum imaginează-ți că rigla e din cauciuc și a fost întinsă. Scăderea nu mai ajunge. Trebuie să afli și cât reprezintă o diviziune.

Scriem ideea cu litere. Dacă mărimea căutată e \(x\), iar indicația este \(y\), presupunem pentru început că fiecare unitate în plus adaugă aceeași cantitate \(a\) la indicație. La zero ai deja indicația \(b\). După \(x\) unități ai acumulat \(ax\) peste ea. Scazi ce era acolo de la început și împarți la cât aduce o unitate.

\[
y=ax+b,\qquad y-b=ax,\qquad \boxed{x=\frac{y-b}{a}}.
\]

Numim \(a\) **sensibilitate**, iar \(b\) **decalaj de zero**. Dacă \(a=0\), toate pozițiile dau aceeași indicație. Niciun calcul nu poate recupera poziția. Dacă răspunsul se curbează, poți folosi o dreaptă pe un interval mic sau poți păstra o întreagă hartă a răspunsului. Vei construi efectiv o asemenea dreaptă pentru ceasul robotului.

### 1.2. Ce măsurăm în cursa noastră

Alegem o probă simplă. Robotul înaintează drept pe o porțiune înclinată. Capul care trimite sunetul stă pe un suport reglat ca fasciculul să cadă perpendicular pe peretele vertical la momentul probei. Distanța de referință dintre cap și perete este \(1\,\mathrm m\). Unghiul pe care îl urmărim este cel cu care șasiul ridică botul față de orizontală. Îl vom verifica separat cu un suport de unghi cunoscut.

De ce am precizat montajul? Dacă rotești capul odată cu șasiul, măsori de-a lungul unei alte direcții. Dacă ai prins capul în spatele barei de protecție, bara ajunge la perete înaintea lui. Iar dacă peretele se termină, același aparat poate începe să vadă alt obiect. Înainte de orice ecuație, arată cu degetul **între ce puncte** și **pe ce direcție** măsori.

Toate valorile de atelier de mai jos, de la dimensiunile pieselor până la erorile citirilor, sunt ipoteze alese pentru aceeași probă. Le poți schimba în script. Vom deosebi valoarea impusă de tine, cea măsurată de aparat și cea estimată de program.

## 2. Cum transformi un drum într-o durată

### 2.1. Cine face drumul de întoarcere?

Când împingi brusc aerul cu o membrană, comprimi stratul de lângă ea. Acesta îl împinge pe următorul. Particulele se mișcă puțin înainte și înapoi, dar regiunea comprimată înaintează. La perete, aerul nu poate continua prin suprafața rigidă ca prin aer liber. O parte din undă revine. Membrana receptorului începe să vibreze.

Folosim sunet prea înalt ca să-l auzi, numit **ultrasunet**. Într-un cap piezoelectric, un material își schimbă puțin forma când îi aplici o tensiune electrică. În sens invers, deformarea lui separă sarcini electrice și poți citi o tensiune. Aceeași piesă poate astfel emite, apoi asculta. Vibrația rămasă după emisie poate acoperi un ecou foarte timpuriu. [Texas Instruments descrie emisia, ecoul și această zonă de lângă senzor](https://www.ti.com/lit/an/slaa907d/slaa907d.pdf).

```svg
<svg viewBox="0 0 640 215" role="img" aria-label="Drumul spre perete și drumul de întoarcere au fiecare un metru">
<rect class="plin3" x="540" y="24" width="36" height="164"/>
<rect class="linie" x="44" y="57" width="80" height="108" rx="8"/>
<text class="centru" x="84" y="116">cap</text>
<path class="linie" d="M124 75 H540 M524 67 L540 75 L524 83"/>
<path class="linie2" d="M540 148 H124 M140 140 L124 148 L140 156"/>
<text class="centru" x="332" y="57">dus · 1 m</text>
<text class="centru" x="332" y="177">întors · 1 m</text>
<text class="mic centru" x="558" y="207">perete</text>
</svg>
```

Viteza \(v\) îți spune câți metri străbate frontul undei într-o secundă. În timpul \(t\) străbate \(vt\). Din desen, drumul e \(d+d\), unde \(d\) este distanța căutată. Presupunem că sursa și receptorul sunt în același punct, aerul este liniștit și robotul se mișcă neglijabil în timpul zborului.

\[
vt=2d\quad\Longrightarrow\quad
\boxed{t=\frac{2d}{v}},\qquad \boxed{d=\frac{vt}{2}}.
\]

Luăm pentru aerul probei valoarea de lucru \(v=343\,\mathrm{m/s}\), apropiată de cea la temperatura camerei din [ghidul TI](https://www.ti.com/lit/an/slaa907d/slaa907d.pdf). O milisecundă este a mia parte dintr-o secundă. Înmulțești numărul de secunde cu o mie ca să numeri milisecundele.

\[
t_s=\frac{2\cdot1}{343}\,\mathrm s
=0{,}005830904\ldots\,\mathrm s
\approx\boxed{5{,}83\,\mathrm{ms}}.
\]

La întoarcere, dacă uiți împărțirea la doi, obții \(2\,\mathrm m\). Ceasul poate merge perfect și totuși tu să măsori altceva. Mai subtil, dacă aerul se încălzește și sunetul merge mai repede, durata scade. Cu vechea viteză în program vei crede că peretele s-a apropiat. De aici interesul pentru un termometru pe robot.

### 2.2. Același metru cu lumină

Poți trimite un impuls luminos și să cauți lumina întoarsă. Lumina se propagă și în vid. Folosim pentru calcul viteza exactă în vid \(c=299\,792\,458\,\mathrm{m/s}\), [valoarea care intră în definiția metrului la NIST](https://www.nist.gov/pml/owm/si-units-length). Aproximăm aerul prin vid pentru acest calcul. În aer, timpul e puțin mai lung. O nanosecundă este a miliarda parte dintr-o secundă.

\[
t_l=\frac{2}{299\,792\,458}\,\mathrm s
=\frac{2\cdot10^9}{299\,792\,458}\,\mathrm{ns}
\approx\boxed{6{,}67\,\mathrm{ns}}.
\]

Scade rezultatul corect din cel obținut cu o durată mai mare cu \(\delta t\). Termenii cu timpul adevărat se reduc. Rămâne eroarea \(\delta d=v(t+\delta t)/2-vt/2=v\delta t/2\). O microsecundă înseamnă o milionime de secundă. Iată cât adaugă ceasul dacă întârzie detectarea întoarcerii.

| Întârziere în plus | Eroare cu sunet | Eroare cu lumină |
|---|---:|---:|
| \(1\,\mathrm{ns}\) | \(0{,}1715\,\mathrm{µm}\) | \(0{,}149896\,\mathrm m\) |
| \(1\,\mathrm{µs}\) | \(0{,}1715\,\mathrm{mm}\) | \(149{,}896229\,\mathrm m\) |

De pildă, cu sunet și o microsecundă ai \(343\cdot10^{-6}/2=0{,}0001715\,\mathrm m\). La lumină, chiar prima linie din tabel te obligă să te întrebi cât de precis recunoști sosirea impulsului. O întârziere identică la pornirea și oprirea ceasului s-ar anula. Tabelul privește eroarea **diferenței** dintre momente.

Pornește de la \(1\,\mathrm m\), schimbă sunetul cu lumina și încearcă pe rând erori de \(1\,\mathrm{ns}\) și \(1\,\mathrm{µs}\).

[[DEMO:ecou]]

### 2.3. Cum ajungi de la un punct la o hartă

Un aparat care măsoară durata propagării folosește **timpul de zbor**. Un LiDAR poate repeta măsurarea cu lumină laser în multe direcții cunoscute. Unele aparate trimit impulsuri, altele urmăresc cât a rămas în urmă o variație periodică a luminii. În a doua variantă, întârzieri care diferă printr-o perioadă întreagă arată la fel la o singură frecvență. [Analog Devices explică variantele măsurării optice](https://www.analog.com/en/resources/glossary/time-of-flight.html) și [principiul LiDAR](https://www.analog.com/en/resources/glossary/lidar.html).

Privește de sus. Trasează raza măsurată și coboară din vârful ei o perpendiculară pe direcția înainte. Ai un triunghi dreptunghic. Pentru unghiul \(\phi\) dintre rază și înainte, numim **cosinus** raportul dintre latura alăturată și ipotenuză, iar **sinus** raportul dintre latura opusă și ipotenuză. Triunghiurile cu același unghi sunt asemenea, deci rapoartele depind numai de unghi. Înmulțind cu ipotenuza \(d\), obții coordonatele punctului.

\[
x=d\cos\phi,\qquad y=d\sin\phi.
\]

Pe direcția înainte ai \(\phi=0^\circ\), deci \(x=1\cdot1=1\,\mathrm m\) și \(y=1\cdot0=0\). Dacă rotești raza cu \(10^\circ\) spre același perete, adâncimea rămâne un metru. Acum lungimea necesară e \(1/\cos10^\circ\approx1{,}01543\,\mathrm m\), dacă primești reflexia. Pe o suprafață foarte netedă, ea poate pleca în altă direcție. Lipsa unui ecou trebuie păstrată ca informație separată. Un zero introdus în locul lui ar inventa un obstacol chiar pe senzor.


## 3. Cum faci o tensiune din temperatură, întindere sau presiune

### 3.1. Două rezistențe împart aceeași tensiune

Pe robot ai un fir spre placa de calcul. Cum îi comunici cât de cald este aerul? Ai putea construi o piesă prin care electricitatea trece mai ușor când se încălzește. Mai ai de găsit un mod de a citi această schimbare.

Sarcina electrică este proprietatea particulelor datorită căreia se atrag sau se resping electric. Cantitatea de sarcină care trece printr-o secțiune de fir într-o secundă dă **curentul** \(I\), măsurat în amperi. **Tensiunea** \(U\) dintre două puncte arată energia transferată pentru fiecare unitate de sarcină care trece între ele. O măsori în volți, față de un punct ales drept zero. Pe placă numim acel reper masă. [Electricitate, magnetism și lumină](electricitate.html) urmărește ce se întâmplă în fir.

La temperatură fixă presupunem o piesă la care dublarea tensiunii dublează curentul. Raportul constant \(U/I\) se numește **rezistență** \(R\), în ohmi, cu simbolul \(\Omega\). De aici \(U=RI\), legea lui Ohm pentru asemenea piese. O mie de ohmi fac un kiloohm.

```svg
<svg viewBox="0 0 640 290" role="img" aria-label="Divizor în stânga și două divizoare comparate într-o punte în dreapta">
<text class="centru" x="110" y="23">Divizor</text>
<text class="centru" x="439" y="23">Punte Wheatstone</text>
<path class="linie" d="M75 48 V72 M75 114 V176 M75 218 V246 M75 145 H153 M335 72 V48 H545 V72 M335 114 V176 M545 114 V176 M335 218 V246 H545 V218 M335 145 H390 M545 145 H490"/>
<rect class="linie" x="61" y="72" width="28" height="42"/>
<rect class="linie2" x="61" y="176" width="28" height="42"/>
<rect class="linie" x="321" y="72" width="28" height="42"/>
<rect class="linie" x="321" y="176" width="28" height="42"/>
<rect class="linie" x="531" y="72" width="28" height="42"/>
<rect class="linie2" x="531" y="176" width="28" height="42"/>
<text x="100" y="99">R₁</text><text x="100" y="203">R₂</text>
<text x="91" y="55">3,2 V</text><text x="164" y="151">U</text>
<text x="58" y="270">0 V</text><text x="422" y="270">0 V</text>
<text x="416" y="73">3,2 V</text>
<text x="363" y="99">R</text><text x="363" y="203">R</text>
<text x="574" y="99">R</text><text x="574" y="203">R + ΔR</text>
<text class="centru" x="404" y="151">A</text><text class="centru" x="476" y="151">B</text>
</svg>
```

Urmărește ramura din stânga de sus în jos. Presupunem că aparatul legat la mijloc ia un curent neglijabil. Sarcina nu se acumulează acolo, deci prin ambele piese trece același curent. Energia pe care o pierde o sarcină pe tot drumul e suma pierderilor pe fiecare bucată. Dacă alimentarea este \(U_s\), ai \(U_s=IR_1+IR_2\). Scoți \(I\) în fața parantezei și afli curentul. Ieșirea măsurată față de masă cuprinde doar piesa de jos.

\[
I=\frac{U_s}{R_1+R_2},\qquad
\boxed{U=IR_2=U_s\frac{R_2}{R_1+R_2}}.
\]

Cu \(U_s=3{,}2\,\mathrm V\) și două piese de \(10\,\mathrm{k\Omega}\), curentul este \(3{,}2/20\,000=0{,}00016\,\mathrm A\). La mijloc citești \(0{,}00016\cdot10\,000=1{,}6\,\mathrm V\). Dacă instrumentul mai oferă un drum spre masă, o parte din curent trece pe acolo. Piesa de sus poartă acum suma curenților. Tocmai ai pierdut ipoteza folosită în demonstrație.

### 3.2. Un termometru cu două fire

Înlocuiește piesa de jos cu un **termistor**, o rezistență sensibilă la temperatură. Alegem tipul NTC, la care rezistența scade la încălzire. În materialul semiconductor, încălzirea poate pune la dispoziție mai mulți purtători mobili de sarcină. Pentru proba de la perete presupunem că termistorul are \(10\,\mathrm{k\Omega}\) la \(20^\circ\mathrm C\). Prin urmare, indicația de \(1{,}6\,\mathrm V\) se potrivește cu aerul presupus în calculul ecoului. [Analog Devices prezintă curba și citirea termistoarelor](https://www.analog.com/en/resources/analog-dialogue/articles/thermistor-temperature-sensing-system-part-1.html).

Dar dacă citești altă tensiune? Înmulțești formula divizorului cu numitorul, muți termenii cu \(R_2\) în dreapta și obții \(UR_1=(U_s-U)R_2\). Așadar \(R_2=R_1U/(U_s-U)\). Verificarea la mijloc dă \(10\cdot1{,}6/(3{,}2-1{,}6)=10\,\mathrm{k\Omega}\). Aproape de tensiunea de alimentare împarți la o diferență foarte mică. O eroare mică de tensiune poate deveni o eroare uriașă de rezistență.

Ca să treci de la rezistență la temperatură ai nevoie de proprietățile materialului. Folosim un model experimental în care logaritmul rezistenței relative se schimbă aproape liniar cu inversul temperaturii absolute. Logaritmul natural \(\ln u\) răspunde la întrebarea „la ce putere ridic baza \(e\) pentru a obține \(u\)?”. Îți ajung aici două proprietăți. Ai \(\ln 1=0\), iar logaritmul unui produs adună exponenții. Temperatura absolută \(T\), în kelvini, se obține adăugând \(273{,}15\) la valoarea în grade Celsius, conform [definiției scării Celsius](https://www.nist.gov/pml/owm/si-units-temperature).

Dacă panta dreptei este \(B\), iar reperul este perechea \(T_0,R_0\), diferența indicațiilor este panta înmulțită cu diferența absciselor. Rezolvă întâi pentru \(1/T\), apoi răstoarnă fracția.

\[
\ln(R_2/R_0)=B(1/T-1/T_0),\qquad
T=\frac{1}{1/T_0+\ln(R_2/R_0)/B}.
\]

La reper ai \(T_0=293{,}15\,\mathrm K\). Pentru o probă de încălzire alegem \(B=3950\,\mathrm K\) și \(R_2=8\,\mathrm{k\Omega}\). Ieșirea coboară la \(3{,}2\cdot8/18\approx1{,}4222\,\mathrm V\). Cu \(\ln(8/10)\approx-0{,}22314\), obții \(T\approx298{,}09\,\mathrm K\), adică aproape \(24{,}94^\circ\mathrm C\). Într-un aparat real iei coeficienții din măsurători sau din [modelul furnizat pentru piesă](https://www.analog.com/en/resources/reference-designs/circuits-from-the-lab/cn0545.html). Dacă trece prea mult curent, încălzești chiar termometrul.

Poți măsura temperatura și fără să trimiți curent printr-o rezistență. Într-un conductor cu capetele la temperaturi diferite, purtătorii de sarcină se redistribuie și apare o diferență de potențial. Două materiale diferite dau contribuții diferite. Legându-le la capătul cercetat și citind între capetele libere păstrate la aceeași temperatură de referință, construiești un **termocuplu**. Pe un interval mic, fiecare grad adaugă aproximativ aceeași tensiune \(S\). Atunci \(U\approx S(T_{\rm vârf}-T_{\rm ref})\). Cu o sensibilitate ipotetică de \(40\,\mathrm{µV}/^\circ\mathrm C\) și o diferență de \(5^\circ\mathrm C\), citești \(200\,\mathrm{µV}\). Ca să afli temperatura vârfului, adaugi diferența la temperatura măsurată la borne. [Compensarea joncțiunii reci](https://www.analog.com/en/resources/app-notes/an-28f.html) face această corecție ținând seama și de curbura răspunsului.

### 3.3. Cum vezi o schimbare ascunsă în mijlocul scalei

Când robotul împinge un obstacol, o lamelă din suport se îndoaie. Lipești pe ea o pistă subțire de metal pliată ca să încapă mult fir pe o suprafață mică. Când se întinde, drumul sarcinilor se lungește și secțiunea se îngustează. Ambele schimbări cresc rezistența. Se poate modifica și proprietatea materialului de a se opune curentului. Piesa se numește **marcă tensometrică**. [NI arată cum se montează și se citește](https://www.ni.com/en/shop/data-acquisition/sensor-fundamentals/measuring-strain-with-strain-gages.html).

Dacă lungimea \(L\) crește cu \(\Delta L\), întinderea relativă este \(\epsilon=\Delta L/L\). Compari fracții ca să nu conteze cât de lungă era pista. Definești factorul mărcii \(G\) împărțind variația relativă a rezistenței la întindere. Rezultă \(\Delta R=RG\epsilon\). Pentru \(L=10\,\mathrm{mm}\), \(\Delta L=0{,}01\,\mathrm{mm}\), \(G=2\) și \(R=10\,000\,\Omega\), ai \(\epsilon=0{,}001\) și \(\Delta R=20\,\Omega\).

Revino la dreapta desenului. Compari mijloacele a două divizoare alimentate împreună. Acesta e montajul numit **punte Wheatstone**. Când toate piesele sunt egale, ambele puncte au \(1{,}6\,\mathrm V\). Diferența este zero. Schimbi doar rezistența din dreapta jos și aduci fracțiile la același numitor.

\[
U_B-U_A=U_s\left(\frac{R+\Delta R}{2R+\Delta R}-\frac12\right)
=\boxed{\frac{U_s\Delta R}{4R+2\Delta R}}.
\]

Înlocuiești și găsești \(3{,}2\cdot20/40\,040\approx0{,}0015984\,\mathrm V\). Acum poți mări doar diferența de \(1{,}5984\,\mathrm{mV}\). Dacă ai mări întreaga tensiune de la mijloc, cea mai mare parte a domeniului ar fi ocupată de valoarea de repaus.

Aceeași idee îți dă un senzor de **presiune**. Presiunea uniformă \(p\) spune câtă forță perpendiculară \(F\) revine unei unități de arie \(A\). Adunând contribuțiile pe suprafață, \(F=pA\). Pe o membrană de \(0{,}0001\,\mathrm{m^2}\), o diferență de presiune de \(1000\,\mathrm{Pa}\) produce \(0{,}1\,\mathrm N\), fiindcă un pascal este un newton pe metru pătrat. Membrana se curbează și întinde marca. Ca să legi acea forță de întinderea calculată mai sus, trebuie să cunoști rigiditatea membranei sau să o încerci cu presiuni cunoscute. [NI descrie membranele și punțile pentru presiune](https://www.ni.com/en/shop/data-acquisition/sensor-fundamentals/measuring-pressure-with-bridge-based-and-other-pressure-sensors.html).


## 4. Ce se schimbă când apropii două plăci sau aprinzi o lumină

### 4.1. O riglă pentru deplasări minuscule

Cum citești vibrația unei membrane dacă nu vrei să lipești un fir pe ea? Așază o placă metalică fixă foarte aproape de membrana conductoare. Între ele lasă un izolator, de exemplu aer. Când legi plăcile la o sursă, pe una se adună electroni, pe cealaltă rămâne un deficit egal. Ai făcut un **condensator**. Dacă pe fiecare placă se află o sarcină de mărime \(Q\) la tensiunea \(U\), capacitatea lui este \(C=Q/U\), măsurată în farazi.

```svg
<svg viewBox="0 0 640 220" role="img" aria-label="O placă mobilă se apropie de cea din dreapta și se îndepărtează de cea din stânga">
<rect class="plin3" x="86" y="46" width="18" height="132"/>
<rect class="plin3" x="536" y="46" width="18" height="132"/>
<path class="ajutor punctat" d="M320 38 V190"/>
<rect class="plin2" x="365" y="46" width="18" height="132"/>
<path class="linie" d="M104 116 H365 M116 109 L104 116 L116 123 M353 109 L365 116 L353 123 M383 116 H536 M395 109 L383 116 L395 123 M524 109 L536 116 L524 123"/>
<text class="centru" x="95" y="28">fixă</text><text class="centru" x="374" y="28">mobilă</text><text class="centru" x="545" y="28">fixă</text>
<text class="centru" x="225" y="97">h + x</text><text class="centru" x="460" y="97">h − x</text>
<text class="mic centru" x="256" y="208">poziția de repaus</text>
</svg>
```

De ce apropierea plăcilor mărește capacitatea? Câmpul electric \(E\) spune ce forță ar simți o unitate de sarcină pozitivă. Între plăci mari, departe de margini, el este aproape uniform. Pentru aceeași sarcină, dacă dublezi aria \(A\), împrăștii sarcina de două ori mai rar. Câmpul se înjumătățește. Relația precisă este \(E=Q/(\varepsilon A)\), unde \(\varepsilon\) descrie mediul dintre plăci. Luăm aici din [legea lui Gauss aplicată plăcilor](https://openstax.org/books/university-physics-volume-2/pages/8-1-capacitors-and-capacitance) rezultatul despre câmp. Am omis calculul câmpului produs de fiecare porțiune a plăcii.

Energia transferată de o forță constantă de-a lungul deplasării este forța înmulțită cu drumul. Pentru o unitate de sarcină și un spațiu \(h\) între plăci, obții \(U=Eh\). Înlocuiești și se simplifică sarcina.

\[
C=\frac Q{Eh}=\frac{Q}{Qh/(\varepsilon A)}
=\boxed{\frac{\varepsilon A}{h}}.
\]

În desen ai pus încă o placă fixă. La centru, ambele capacități sunt \(C_0=\varepsilon A/h\). La o deplasare \(x\) spre dreapta, una crește, cealaltă scade. Dacă scazi cele două fracții obții la numărător \(2x\), iar dacă le aduni obții \(2h\), cu același numitor și același factor. Împărțind rezultatele, scapi de ambele.

\[
C_D=\frac{\varepsilon A}{h-x},\quad C_S=\frac{\varepsilon A}{h+x},
\qquad \boxed{\frac{C_D-C_S}{C_D+C_S}=\frac{x}{h}}.
\]

Dacă spațiul inițial este \(2\,\mathrm{µm}\) și placa se mută cu \(0{,}02\,\mathrm{µm}\), raportul e \(0{,}02/2=0{,}01\). Un micrometru este o milionime de metru. Ai transformat o deplasare greu de văzut într-o diferență relativă de un procent. Pe robot vom folosi această riglă ca să aflăm înclinarea.

### 4.2. Ce are în comun un microfon cu ecranul tactil

La un [microfon capacitiv miniatural](https://www.analog.com/en/resources/analog-dialogue/articles/toward-more-compact-digital-microphones.html), presiunea aerului mișcă membrana lângă o placă fixă. Dacă în timpul unei vibrații sarcina rămâne aproape constantă, \(U=Q/C=Qh/(\varepsilon A)\). Când spațiul scade cu un procent, tensiunea scade cu același procent. Dacă în schimb circuitul ține tensiunea fixă, trebuie să aducă sau să retragă sarcină. Poți măsura curentul necesar. Acestea sunt două moduri diferite de a citi aceeași mișcare.

Într-un ecran tactil poți așeza benzi conductoare pe rânduri și coloane. Excitând un rând, schimbi sarcina de pe coloanele apropiate. Câmpul se întinde și deasupra sticlei. Degetul conduce și schimbă traseul câmpului, deci și câtă sarcină ajunge pe coloană. Într-un montaj de [măsurare a capacității mutuale](https://www.microchip.com/content/dam/mchp/documents/TXFG/ProductDocuments/UserGuides/QTouch-Modular-Library-PTC-UG-DS40001986E.pdf), cauți unde a scăzut cuplajul față de harta fără deget. Formula plăcilor infinite nu mai descrie geometria, dar \(Q=CU\) rămâne utilă. La aceeași schimbare de tensiune, o scădere de un procent a capacității dă cu un procent mai puțină sarcină transferată în modelul ideal.

### 4.3. Cum numeri lumină

Revino la ecoul optic. Lumina schimbă energie cu materia în porții numite **fotoni**. Într-un semiconductor, un foton absorbit cu energie suficientă poate elibera un electron mobil, lăsând în urmă un loc liber, numit gol. Într-o **fotodiodă**, câmpul din zona de întâlnire a două regiuni pregătite diferit separă electronii și golurile. În circuitul închis apare curent. Vezi [structura fotodiodei la Hamamatsu](https://www.hamamatsu.com/content/dam/hamamatsu-photonics/sites/documents/99_SALES_LIBRARY/ssd/si_pd_kspd9001e.pdf) și [cum se formează regiunile în siliciu](semiconductori.html).

Dacă într-un interval \(\Delta t\) colectezi \(N\) perechi, fiecare contribuind în circuitul exterior cu o sarcină de mărime \(q\), curentul mediu este \(I=Nq/\Delta t\). Dublarea luminii dublează aproximativ curentul cât timp colectezi aceeași fracție și circuitul poate răspunde. Acoperă detectorul și citește din nou. Poate rămâne o indicație de întuneric. Pentru a izola lumina trimisă de robot poți face două citiri apropiate, cu sursa aprinsă și stinsă, apoi le scazi. Metoda cere ca iluminarea din jur să rămână aproape aceeași între citiri.

Pentru culoare, pui filtre care lasă să treacă preferențial roșu, verde și albastru spre detectoare separate. [Un exemplu de asemenea canale este TCS34725 de la ams OSRAM](https://ams-osram.com/products/sensor-solutions/ambient-light-color-spectral-proximity-sensors/ams-tcs34725-color-sensor). Dacă pe banda noastră obții după scădere \(60,30,10\) unități, suma este \(100\). Părțile relative sunt \(0{,}6\), \(0{,}3\) și \(0{,}1\). La jumătate din lumină obții \(30,15,5\), cu suma \(50\), deci aceleași părți. Dacă lampa își schimbă culoarea, canalele nu mai scad toate în aceeași proporție. Iar la întuneric complet ai împărți la zero. Verifică întâi dacă ai suficientă lumină.

### 4.4. Unde mai întâlnești aceeași scădere

Imaginează-ți că așezi peste fotodiodă straturi identice, fiecare lăsând să treacă fracția \(r\) din lumina primită. Din intensitatea \(I_0\) rămâne \(I_0r\), apoi \(I_0r^2\), apoi \(I_0r^n\) după \(n\) straturi. Aici \(I\) desemnează intensitatea luminii. Dacă un strat are grosimea \(a\), drumul total este \(L=na\). Aplici logaritmul și folosești faptul că el transformă înmulțirile în adunări.

\[
\ln(I_0/I)=-n\ln r=\frac{-\ln r}{a}L=\mu L.
\]

Coeficientul \(\mu\) măsoară atenuarea pe unitatea de lungime. Când fiecare particulă absorbantă contribuie independent, dublarea concentrației \(c_a\) dublează coeficientul. Scrii \(\mu=k c_a\) și obții legea **Beer–Lambert**, \(I=I_0e^{-k c_a L}\). Cu \(r=0{,}8\) și două straturi, din \(100\) unități rămân \(80\), apoi \(64\). Al doilea strat a oprit doar \(16\) unități fiindcă a primit mai puține.

Un [pulsoximetru](https://www.analog.com/en/resources/technical-articles/how-to-design-a-better-pulse-oximeter.html) folosește faptul că hemoglobina cu oxigen și cea fără oxigen absorb diferit lumina roșie și infraroșie. La fiecare culoare separi variația ritmică legată de puls de nivelul de fond. Împarți amplitudinea variației la fond, apoi împarți rezultatul pentru roșu la cel pentru infraroșu. Cu variații ipotetice de \(2\) și \(1\) la fonduri de \(100\) ai \((2/100)/(1/100)=2\). Acesta e un raport optic. Conversia în saturație cere calibrare experimentală, fiindcă țesutul împrăștie lumina, iar drumurile celor două culori pot diferi. Modelul straturilor explică de ce compari fracții, fără să prezică singur o citire medicală.

## 5. Cum scoți ecoul din semnalul electric

### 5.1. De ce legi ieșirea înapoi la intrare

Pe firul receptorului apare o oscilație mică. Pentru proba de pe banc presupunem că circuitul de recepție a redresat oscilația, adică a întors alternanțele negative în sus, și a netezit vârfurile apropiate. Urmărești astfel conturul pachetului de unde, numit **anvelopă**. Alegem un nivel al anvelopei de \(0{,}105\,\mathrm V\) peste zero în momentul de interes. Vrei să folosești o parte mai mare din domeniul disponibil de \(3{,}2\,\mathrm V\).

Un **amplificator operațional** compară două tensiuni. În modelul simplu produce \(U_o=A(U_+-U_-)\), cu un factor \(A\) foarte mare, cât timp alimentarea îi permite. Dacă ieșirea crește prea mult, trimite o parte din ea spre intrarea cu minus. Diferența scade și astfel reduci cauza creșterii. Ai realizat o **reacție negativă**.

```text
  anvelopă ─────► (+)╲
                      ╲
                       ►──────●────► ieșire
                      ╱       │
              ╭─► (−)╱        │
              │               │
              ●───── Rf ──────╯
              │
              Rg
              │
             masă
```

Divizorul pe care îl cunoști dă \(U_-=U_oR_g/(R_f+R_g)\). Notează fracția cu \(\beta\). Înlocuiește în ecuația amplificatorului și adună termenii care conțin ieșirea.

\[
U_o=AU_+-A\beta U_o,\qquad
\frac{U_o}{U_+}=\frac{A}{1+A\beta}
=\frac{1}{1/A+\beta}\approx\boxed{1+\frac{R_f}{R_g}}.
\]

Ultimul pas cere ca \(1/A\) să fie mult mai mic decât \(\beta\). Acum înțelegi de ce intrările ajung aproape la aceeași tensiune. Diferența necesară pentru o ieșire finită e \(U_o/A\). Conexiunea de întoarcere o menține mică. Nu ai legat intrările între ele. [Analog Devices prezintă acest montaj neinversor](https://www.analog.com/en/resources/glossary/non-inverting-op-amp.html).

Alege \(R_f=19\,\mathrm{k\Omega}\), \(R_g=1\,\mathrm{k\Omega}\). Câștigul este \(1+19/1=20\). Vei avea \(20\cdot0{,}105=2{,}1\,\mathrm V\). Dacă semnalul se dublează, ai cere \(4{,}2\,\mathrm V\). Presupunem că ieșirea poate urca cel mult până la \(3{,}2\,\mathrm V\). Vârful va fi tăiat, fenomen numit **saturație**. Două ecouri puternice diferite pot da aceeași citire. Pentru puntea de mai devreme ai folosi o intrare care preia diferența dintre cele două mijloace, fără să le încarce apreciabil.

### 5.2. De ce netezirea costă timp

Pune o rezistență între amplificator și ieșirea pe care o citești, iar de la acea ieșire un condensator spre masă. Pentru a schimba tensiunea condensatorului trebuie să muți sarcină prin rezistență. O tresărire foarte scurtă nu are timp să mute multă. Un nivel menținut ajunge până la urmă aproape integral la ieșire. Tocmai ai construit un **filtru trece-jos**, care favorizează variațiile lente.

Notează intrarea cu \(u\) și tensiunea condensatorului cu \(y\). Într-un interval foarte scurt \(\Delta t\), curentul este aproape constant, \(I=(u-y)/R\). Sarcina adăugată este \(I\Delta t\), dar din \(Q=Cy\) ea este și \(C\Delta y\). Egalând, obții

\[
\Delta y\approx\frac{\Delta t}{RC}(u-y).
\]

Produsul \(\tau=RC\) are unități de timp. Cu \(R=1000\,\Omega\) și \(C=10\,\mathrm{nF}=10^{-8}\,\mathrm F\) obții \(10^{-5}\,\mathrm s=10\,\mathrm{µs}\). La început, cu \(y=0\) și \(u=2{,}1\,\mathrm V\), într-o microsecundă aproximația dă \(0{,}21\,\mathrm V\). În pasul următor diferența este deja mai mică. Dacă ai continua să adaugi aceeași valoare ai depăși intrarea.

Poți calcula și fără aproximația pasului. În fiecare bucățică se păstrează aceeași fracție din diferența rămasă, exact ca la straturile care absorb lumină. Împarte timpul \(t\) în \(n\) bucăți. Diferența inițială se înmulțește cu \((1-t/(n\tau))^n\). Când bucățile devin oricât de mici, această expresie tinde la \(e^{-t/\tau}\). Aceasta este definiția prin limită a exponențialei, a cărei demonstrație o lăsăm la [calcul](calcul.html). Pentru o intrare constantă și un condensator inițial descărcat,

\[
y(t)=u(1-e^{-t/\tau}).
\]

După \(10\,\mathrm{µs}\) ai \(2{,}1(1-e^{-1})\approx1{,}3275\,\mathrm V\). După \(50\,\mathrm{µs}\) ai aproximativ \(2{,}0859\,\mathrm V\). Vom citi acest ultim nivel. Filtrul a întârziat trecerea prin orice prag dintre zero și valoarea finală. Dacă alegi un filtru foarte lent, două ecouri pot deveni o singură umflătură. Dacă măsori oscilația brută, ai nevoie de o bandă care să includă oscilația însăși. Aici filtrăm anvelopa deja extrasă.


## 6. Cum încape o undă într-o listă de numere

### 6.1. Două alegeri independente

Pe o foaie milimetrică, trasează tensiunea în funcție de timp. Acum îți permit să pui puncte numai pe anumite verticale. Ai ales **eșantionarea**, adică momentele la care privești semnalul. Mai impun să scrii pentru fiecare punct numai numărul benzii orizontale în care cade. Ai ales **cuantizarea**, adică precizia cu care descrii înălțimea. Poți avea multe verticale și puține benzi sau invers.

Un **bit** este o alegere între două simboluri, \(0\) și \(1\). Adăugând un bit, fiecare șir vechi are două continuări, deci dublezi numărul de șiruri. Cu \(b\) biți ai \(2^b\) posibilități. Un convertor din tensiune continuu variabilă în cod digital, prescurtat **ADC**, împarte în modelul nostru intervalul de la zero până la referința \(U_{\rm ref}\) în tot atâtea benzi egale. Dacă lățimea unei benzi este \(q\), toate la un loc dau \(2^bq=U_{\rm ref}\).

\[
\boxed{q=\frac{U_{\rm ref}}{2^b}},\qquad
k=\left\lfloor\frac{y}{q}\right\rfloor
\quad(0\le y<U_{\rm ref}).
\]

Parantezele cu talpă păstrează cel mai mare întreg care nu depășește raportul. La capete limităm codul la domeniul disponibil. Pentru \(3\) biți și \(3{,}2\,\mathrm V\) ai \(8\) benzi de \(0{,}4\,\mathrm V\), numerotate de la \(0\) la \(7\). Există opt benzi, chiar dacă ultimul număr scris este șapte.

### 6.2. Cum găsești banda fără să le încerci pe toate

Închide pentru scurt timp un contact ca să încarci un condensator la tensiunea de intrare. Deschide contactul. Ai o copie aproape nemișcată cât timp iei deciziile. Un circuit care spune care dintre două tensiuni e mai mare se numește **comparator**. Îi dai copia și o tensiune de probă produsă dintr-un cod. Schimbând codul, poți întreba succesiv în care jumătate a intervalului rămas se află copia. Aceasta este [conversia prin aproximări succesive, SAR](https://www.analog.com/en/resources/glossary/sar.html).

Pentru copia de \(2{,}0859\,\mathrm V\), începi cu bitul care valorează patru benzi. Păstrezi un bit încercat dacă tensiunea probei nu depășește copia.

| Cod încercat | Calculul pragului | Decizie |
|---|---:|---|
| `100` | \(4\cdot0{,}4=1{,}6\,\mathrm V\) | păstrezi primul bit |
| `110` | \(6\cdot0{,}4=2{,}4\,\mathrm V\) | ștergi bitul din mijloc |
| `101` | \(5\cdot0{,}4=2{,}0\,\mathrm V\) | păstrezi ultimul bit |

Ai \(1\cdot4+0\cdot2+1\cdot1=5\). Știi că tensiunea se afla în intervalul \([2{,}0,2{,}4)\,\mathrm V\). Dacă trebuie să dai o singură valoare, mijlocul \(2{,}2\,\mathrm V\) minimizează cea mai mare greșeală posibilă în bandă. Ai greșit aici cu aproximativ \(0{,}1141\,\mathrm V\). Până la oricare margine sunt \(q/2=0{,}2\,\mathrm V\). Această limită presupune că nu ai depășit domeniul.

Pentru ecou ne ajunge să detectăm primul cod cel puțin egal cu \(5\). Presupunem că citim anvelopa la fiecare \(50\,\mathrm{µs}\), că la \(5{,}95\,\mathrm{ms}\) nivelul pornește de la zero și că până atunci nu s-a trecut pragul. Următoarea citire este la \(5{,}95+0{,}05=6{,}00\,\mathrm{ms}\). Tocmai am calculat codul ei. Acesta e timpul brut pe care îl va trimite placa. Am impus începutul treptei ca să reprezentăm și întârzierile receptorului dinaintea filtrului. Timpul fizic rămâne \(5{,}830904\,\mathrm{ms}\). Dacă ai folosi direct citirea brută, ai afișa \(343\cdot0{,}006/2=1{,}029\,\mathrm m\).

### 6.3. Cum inventezi o mișcare lentă dintr-una rapidă

Pentru a vedea ce fac verticalele din desen, urmărește acum o vibrație lentă a suportului. O mișcare care se repetă de \(f\) ori pe secundă are frecvența \(f\) în hertzi și perioada \(1/f\). Desenează un punct care se învârte uniform pe un cerc de rază unu. Înălțimea lui este sinusul unghiului. O tură înseamnă \(2\pi\) radiani, fiindcă în radiani împarți lungimea arcului la rază. După \(t\) secunde ai făcut \(ft\) ture, deci înălțimea este \(\sin(2\pi ft)\).

La \(f=5\,\mathrm{Hz}\), o tură durează \(0{,}2\,\mathrm s\). Dacă iei \(f_s=40\) citiri pe secundă, intervalul este \(1/40=0{,}025\,\mathrm s\), iar într-o tură prinzi \(40/5=8\) puncte. Scade la \(8\,\mathrm{Hz}\). Desenul arată două explicații ale acelorași citiri.

```svg
<svg viewBox="0 0 640 244" role="img" aria-label="Sinusul de 5 Hz și sinusul inversat de 3 Hz coincid la toate cele cinci citiri">
<path class="linie" d="M56 24 H98"/>
<text x="110" y="30">5 Hz</text>
<path class="linie2 punctat" d="M244 24 H286"/>
<text x="298" y="30">3 Hz cu semn opus</text>
<path class="ajutor" d="M45 125 H597"/>
<path class="linie" d="M56.00 125.00 L61.28 114.52 L66.56 104.30 L71.84 94.58 L77.12 85.62 L82.40 77.62 L87.68 70.80 L92.96 65.30 L98.24 61.28 L103.52 58.82 L108.80 58.00 L114.08 58.82 L119.36 61.28 L124.64 65.30 L129.92 70.80 L135.20 77.62 L140.48 85.62 L145.76 94.58 L151.04 104.30 L156.32 114.52 L161.60 125.00 L166.88 135.48 L172.16 145.70 L177.44 155.42 L182.72 164.38 L188.00 172.38 L193.28 179.20 L198.56 184.70 L203.84 188.72 L209.12 191.18 L214.40 192.00 L219.68 191.18 L224.96 188.72 L230.24 184.70 L235.52 179.20 L240.80 172.38 L246.08 164.38 L251.36 155.42 L256.64 145.70 L261.92 135.48 L267.20 125.00 L272.48 114.52 L277.76 104.30 L283.04 94.58 L288.32 85.62 L293.60 77.62 L298.88 70.80 L304.16 65.30 L309.44 61.28 L314.72 58.82 L320.00 58.00 L325.28 58.82 L330.56 61.28 L335.84 65.30 L341.12 70.80 L346.40 77.62 L351.68 85.62 L356.96 94.58 L362.24 104.30 L367.52 114.52 L372.80 125.00 L378.08 135.48 L383.36 145.70 L388.64 155.42 L393.92 164.38 L399.20 172.38 L404.48 179.20 L409.76 184.70 L415.04 188.72 L420.32 191.18 L425.60 192.00 L430.88 191.18 L436.16 188.72 L441.44 184.70 L446.72 179.20 L452.00 172.38 L457.28 164.38 L462.56 155.42 L467.84 145.70 L473.12 135.48 L478.40 125.00 L483.68 114.52 L488.96 104.30 L494.24 94.58 L499.52 85.62 L504.80 77.62 L510.08 70.80 L515.36 65.30 L520.64 61.28 L525.92 58.82 L531.20 58.00 L536.48 58.82 L541.76 61.28 L547.04 65.30 L552.32 70.80 L557.60 77.62 L562.88 85.62 L568.16 94.58 L573.44 104.30 L578.72 114.52 L584.00 125.00"/>
<path class="linie2 punctat" d="M56.00 125.00 L61.28 131.31 L66.56 137.55 L71.84 143.69 L77.12 149.66 L82.40 155.42 L87.68 160.90 L92.96 166.06 L98.24 170.86 L103.52 175.26 L108.80 179.20 L114.08 182.67 L119.36 185.62 L124.64 188.04 L129.92 189.90 L135.20 191.18 L140.48 191.87 L145.76 191.97 L151.04 191.47 L156.32 190.39 L161.60 188.72 L166.88 186.49 L172.16 183.71 L177.44 180.41 L182.72 176.62 L188.00 172.38 L193.28 167.71 L198.56 162.66 L203.84 157.28 L209.12 151.61 L214.40 145.70 L219.68 139.62 L224.96 133.40 L230.24 127.10 L235.52 120.79 L240.80 114.52 L246.08 108.34 L251.36 102.30 L256.64 96.47 L261.92 90.89 L267.20 85.62 L272.48 80.69 L277.76 76.16 L283.04 72.06 L288.32 68.43 L293.60 65.30 L298.88 62.70 L304.16 60.66 L309.44 59.19 L314.72 58.30 L320.00 58.00 L325.28 58.30 L330.56 59.19 L335.84 60.66 L341.12 62.70 L346.40 65.30 L351.68 68.43 L356.96 72.06 L362.24 76.16 L367.52 80.69 L372.80 85.62 L378.08 90.89 L383.36 96.47 L388.64 102.30 L393.92 108.34 L399.20 114.52 L404.48 120.79 L409.76 127.10 L415.04 133.40 L420.32 139.62 L425.60 145.70 L430.88 151.61 L436.16 157.28 L441.44 162.66 L446.72 167.71 L452.00 172.38 L457.28 176.62 L462.56 180.41 L467.84 183.71 L473.12 186.49 L478.40 188.72 L483.68 190.39 L488.96 191.47 L494.24 191.97 L499.52 191.87 L504.80 191.18 L510.08 189.90 L515.36 188.04 L520.64 185.62 L525.92 182.67 L531.20 179.20 L536.48 175.26 L541.76 170.86 L547.04 166.06 L552.32 160.90 L557.60 155.42 L562.88 149.66 L568.16 143.69 L573.44 137.55 L578.72 131.31 L584.00 125.00"/>
<circle class="plin" cx="56.00" cy="125.00" r="5"/>
<text class="mic centru" x="56.00" y="226">0 s</text>
<circle class="plin" cx="188.00" cy="172.38" r="5"/>
<text class="mic centru" x="188.00" y="226">0,125 s</text>
<circle class="plin" cx="320.00" cy="58.00" r="5"/>
<text class="mic centru" x="320.00" y="226">0,25 s</text>
<circle class="plin" cx="452.00" cy="172.38" r="5"/>
<text class="mic centru" x="452.00" y="226">0,375 s</text>
<circle class="plin" cx="584.00" cy="125.00" r="5"/>
<text class="mic centru" x="584.00" y="226">0,5 s</text>
</svg>
```

Pentru citirea cu numărul întreg \(n\), timpul este \(n/8\). Înlocuiește \(5\) cu \(8-3\) în argumentul sinusului. Elimini \(n\) ture complete fără să schimbi punctul și observi că inversarea sensului schimbă semnul înălțimii.

\[
\sin(2\pi\,5n/8)=\sin(2\pi n-2\pi\,3n/8)=-\sin(2\pi\,3n/8).
\]

Programul poate vedea o oscilație de \(3\,\mathrm{Hz}\) cu semn opus. Confuzia se numește **aliasing**. Nici măcar un convertor cu benzi extrem de înguste nu ar putea deosebi cele două curbe după aceste puncte.

De aici vine factorul doi din **teorema eșantionării**. Să presupunem că semnalul se poate descompune în oscilații cu frecvențe până la \(B\). Pentru a ține seama și de sensul rotațiilor, le reprezinți pe o axă de la \(-B\) la \(B\). La citiri regulate, frecvențe separate prin \(f_s\) dau aceleași poziții pe cerc, fiindcă între citiri se adaugă o tură. Apar astfel copii ale intervalului, prima din dreapta începând la \(f_s-B\). Ca ea să înceapă după capătul \(B\), ceri \(f_s-B>B\), deci

\[
\boxed{f_s>2B}.
\]

La egalitate poți nimeri numai trecerile prin zero ale unei sinusoide. Am explicat separarea copiilor. Demonstrația că poți reconstrui orice semnal limitat în frecvență din șirul ideal infinit cere descompunerea Fourier, pe care o omitem. În practică lași spațiu pentru trecerea treptată a filtrului de la frecvențele păstrate la cele atenuate. [Filtrul împotriva aliasingului](https://www.analog.com/en/resources/technical-articles/basics-of-bandlimited-sampling-and-aliasing.html) trebuie să acționeze înainte să pierzi informația despre frecvență.

Pornește cu sinusoida de \(5\,\mathrm{Hz}\), \(40\,\mathrm{Hz}\) la citire și \(3\) biți, apoi coboară la \(8\,\mathrm{Hz}\) și încearcă să repari forma doar mărind numărul de biți.

[[DEMO:adc]]

## 7. Cum știe robotul în ce sens se învârte roata

### 7.1. Două priviri asupra aceluiași disc

Pe axul unei roți ai fixat un disc cu ferestre echidistante. O sursă luminează prin disc spre o fotodiodă. Compari curentul cu un prag și obții o alternanță de lumină și întuneric. Aparatul care transformă poziția sau schimbarea poziției într-un cod se numește **encoder**. În [varianta optică incrementală](https://www.usdigital.com/products/encoders/incremental/shaft/s16/) numeri schimbările față de o origine aleasă.

Acoperă cu mâna jumătatea de jos a desenului următor. Din succesiunea de sus poți afla cât de des trec ferestrele, dar aceeași succesiune poate apărea când dai înapoi. Pune al doilea detector la un sfert din distanța dintre începuturile a două ferestre vecine. Acum unul vede marginea înaintea celuilalt. Defazajul de un sfert de tură a semnalului se numește **cuadratură**.

```svg
<svg viewBox="0 0 640 204" role="img" aria-label="Canalele A și B în cuadratură trec prin stările 00, 10, 11, 01 și 00">
<path class="ajutor punctat" d="M180 20 V155 M280 20 V155 M380 20 V155 M480 20 V155"/>
<path class="linie" d="M80 68 H180 V28 H380 V68 H580"/>
<path class="linie2" d="M80 146 H280 V106 H480 V146 H580"/>
<text x="35" y="54">A</text><text x="35" y="132">B</text>
<text class="centru" x="130" y="183">00</text><text class="centru" x="230" y="183">10</text><text class="centru" x="330" y="183">11</text><text class="centru" x="430" y="183">01</text><text class="centru" x="530" y="183">00</text>
</svg>
```

Citește perechile în ordinea \(A,B\). Alegem sensul din desen drept pozitiv. La fiecare trecere spre următorul vecin aduni unu, la trecerea inversă scazi unu. Dacă vezi direct `00` urmat de `11`, ai sărit peste o schimbare sau ai o citire perturbată. Ambele sensuri sunt posibile. Marchează eroarea. Nici măcar verificarea vecinilor nu prinde o perioadă întreagă ratată, deoarece te întorci la aceeași stare.

Alegem o roată de măsură cu circumferința de \(0{,}20\,\mathrm m\) și un disc cu \(100\) perioade pe rotație, fără angrenaj între ele. Numeri toate cele patru schimbări din fiecare perioadă. La o tură ai \(M=4\cdot100=400\) pași. Pentru \(\Delta n=20\) pași în intervalul \(\Delta t=0{,}02\,\mathrm s\), fracția de tură este \(20/400\). Înmulțești cu circumferința \(L\) ca să obții drumul și împarți la timpul în care l-ai făcut.

\[
\boxed{\Delta s=L\frac{\Delta n}{M}=0{,}20\frac{20}{400}=0{,}010\,\mathrm m},
\qquad v_{\rm roată}=\frac{0{,}010}{0{,}02}=0{,}50\,\mathrm{m/s}.
\]

Aceasta este o viteză medie pe interval. Un pas valorează \(0{,}20/400=0{,}0005\,\mathrm m\). La același interval, schimbarea numărului cu unu mută viteza cu \(0{,}025\,\mathrm{m/s}\). Dacă mărești intervalul, treapta de viteză se micșorează, dar o frânare bruscă rămâne mai mult timp amestecată cu mersul de dinainte.

### 7.2. Cum înlocuiești lumina cu un magnet

Pune o lamelă prin care curge curent lângă un magnet. Câmpul magnetic \(B\), măsurat în tesla, împinge lateral sarcinile aflate în mișcare. Pentru un purtător de sarcină de modul \(q\) care înaintează în medie cu viteza \(u\) perpendicular pe câmp, mărimea forței este \(quB\). Luăm această lege a forței ca punct de plecare, la fel ca în [deducerea efectului Hall](https://openstax.org/books/college-physics/pages/22-6-the-hall-effect).

Sarcinile deviate se adună pe o margine. Cealaltă rămâne cu sarcină opusă. Câmpul electric transversal \(E\) creat astfel se opune devierii până când \(qE=quB\). Rezultă \(E=uB\). Între marginile separate prin lățimea \(w\), tensiunea Hall are modulul \(U_H=Ew=uBw\).

Cum afli viteza purtătorilor? În timpul \(\Delta t\) trec prin secțiune purtătorii dintr-o felie lungă de \(u\Delta t\). Dacă grosimea lamelei este \(h\), felia are volumul \(whu\Delta t\). Înmulțești cu numărul \(n\) de purtători pe metru cub și cu sarcina fiecăruia, apoi împarți la timp. Obții \(I=nqwhu\). Eliminând viteza, rămâne

\[
\boxed{|U_H|=\frac{IB}{nqh}}.
\]

În modelul cu un singur fel de purtător, presupune \(nq=10^6\,\mathrm{C/m^3}\), \(h=0{,}0001\,\mathrm m\), \(I=0{,}01\,\mathrm A\) și \(B=0{,}02\,\mathrm T\). Ai \(0{,}0002/100=0{,}000002\,\mathrm V\), adică \(2\,\mathrm{µV}\). Dacă inversezi câmpul, sarcinile se adună pe cealaltă margine. Semnul tensiunii îți spune ce pol trece.

Pe un inel cu poli alternanți, două detectoare decalate pot produce aceleași perechi ca discul cu ferestre. [TI arată cum se obține cuadratura magnetică](https://www.ti.com/tool/TIDA-00480). Dacă păstrezi numărul de perioade și convenția de numărare, programul de distanță rămâne același. Când schimbi encoderul, verifică dacă documentația numără perioade sau toate tranzițiile. Confundându-le, poți calcula un drum de patru ori prea mare.


## 8. Cum simți înclinarea într-o cutie închisă

### 8.1. O masă suspendată între arcuri

Închipuie-ți că așezi o bilă într-o cutie, legată cu arcuri de pereții ei. Împingi cutia înainte. Bila tinde să-și păstreze viteza, așa că față de cutie rămâne în urmă. Arcurile se deformează și o trag după cutie. Într-un **accelerometru** miniatural, masa, arcurile și electrozii care îi citesc mișcarea pot fi construite pe același cip. Numele MEMS desemnează astfel de sisteme cu părți mecanice și electrice microscopice. [Analog Devices descrie masa suspendată și citirea capacitivă](https://www.analog.com/media/en/technical-documentation/data-sheets/ADXL330.pdf).

```svg
<svg viewBox="0 0 640 218" role="img" aria-label="Carcasa accelerează la dreapta și masa rămâne în urmă față de centrul carcasei">
<rect class="linie" x="48" y="58" width="544" height="120" rx="8"/>
<path class="ajutor punctat" d="M320 65 V171"/>
<path class="linie" d="M48 118 H68 l10 -16 20 32 20 -32 20 32 20 -32 10 16 H190 M300 118 H352 l10 -16 20 32 20 -32 20 32 20 -32 20 32 20 -32 20 32 20 -32 10 16 H592"/>
<rect class="plin3" x="190" y="81" width="110" height="74" rx="5"/>
<text class="centru" x="245" y="124">masă</text>
<path class="linie2" d="M368 30 H579 L565 22 M579 30 L565 38"/>
<text x="60" y="35">accelerația carcasei</text>
<text class="mic centru" x="320" y="204">centrul carcasei</text>
</svg>
```

Accelerația \(a\) este schimbarea vitezei împărțită la timpul schimbării. Ca să schimbi viteza unei mase \(m\) în acest ritm trebuie o forță \(ma\). La deformări mici, arcul exercită o forță proporțională cu întinderea \(x\). Numim \(k\) rigiditatea totală, adică forța necesară pe unitatea de deplasare. Alegem \(x\) pozitiv spre spatele cutiei. După ce vibrațiile s-au stins, masa accelerează împreună cu ea, așa că \(kx=ma\). Combină cu rigla dintre plăci din secțiunea 4.

\[
x=\frac{ma}{k},\qquad
\boxed{a=\frac{kh}{m}\frac{C_D-C_S}{C_D+C_S}}.
\]

În desenul de aici masa se deplasează spre stânga. Ca să păstrăm semnul pozitiv al lui \(x\), numim acum \(C_D\) capacitatea de pe partea spre care se mișcă masa și \(C_S\) pe cea opusă. Alegem \(m=10^{-9}\,\mathrm{kg}\), \(k=0{,}5\,\mathrm{N/m}\), \(h=2\cdot10^{-6}\,\mathrm m\). Factorul este \(0{,}5\cdot2\cdot10^{-6}/10^{-9}=1000\,\mathrm{m/s^2}\). Raportul de \(0{,}01\) găsit pe banc corespunde unei accelerații de \(10\,\mathrm{m/s^2}\).

Ce ai omis? Dacă bila încă se mișcă față de cutie, poziția ei față de sol este poziția cutiei minus \(x\). Accelerația ei este deci \(a-\ddot x\), unde punctele înseamnă că urmărești întâi viteza relativă și apoi schimbarea ei pe secundă. Dacă aerul se opune mișcării cu o forță proporțională cu viteza relativă \(\dot x\), cu factor \(b\), ai \(m(a-\ddot x)=kx+b\dot x\). Reașezând,

\[
m\ddot x+b\dot x+kx=ma.
\]

Acum vezi exact ce termeni dispar în repaus relativ. În apropierea ritmului natural de oscilație, o împingere repetată poate mări mult deplasarea, ca la un leagăn. Raportul static nu mai ajunge. Rezolvarea în timp a acestei ecuații cu necunoscuta \(x(t)\) ține de [ecuațiile diferențiale](calcul.html).

### 8.2. De ce pe masă citești ceva și în cădere liberă citești zero

Lasă cutia pe masă, cu axa sensibilă verticală. Masa dinăuntru este trasă în jos de gravitație. Arcul trebuie să o susțină. În cădere liberă ideală, carcasa și masa cad împreună, iar după eliminarea oscilațiilor nu mai ai nevoie de forță în arc. Accelerometrul citește forța de susținere și de împingere pe unitatea de masă, numită **accelerație specifică**. Din \(ma=F_{\rm sprijin}+mg_{\rm axă}\) obții \(F_{\rm sprijin}/m=a-g_{\rm axă}\), cu semne pe axa aleasă.

La viteză constantă, fără vibrații, vectorul citit este orientat în sus. Luăm drept modul valoarea convențională [a accelerației standard](https://www.bipm.org/en/committees/cg/cgpm/3-1901/resolution-2), \(g=9{,}80665\,\mathrm{m/s^2}\). Valoarea locală poate diferi. Alege axa \(X\) înainte și axa \(Z\) spre plafonul robotului. Ridicând botul cu \(\theta\), rotești riglele față de verticală. Proiecțiile aceleiași săgeți de lungime \(g\) sunt

\[
f_X=g\sin\theta,\qquad f_Z=g\cos\theta.
\]

Raportul lor este sinusul împărțit la cosinus, numit tangentă. Funcția inversă îți dă unghiul. Folosim forma \(\operatorname{atan2}(f_X,f_Z)\), care privește separat semnele componentelor ca să deosebească direcții opuse. Primul argument corespunde sinusului. [Ghidul despre înclinare](https://www.analog.com/en/resources/app-notes/an-1057.html) explică și efectul accelerațiilor suplimentare.

În proba noastră alegem citiri \(f_X\approx1{,}7029\,\mathrm{m/s^2}\) și \(f_Z\approx9{,}6577\,\mathrm{m/s^2}\), generate pentru o înclinare de referință de \(10^\circ\). Împărțirea dă aproximativ \(0{,}17633\). Calculezi în modul grade al calculatorului și obții

\[
\boxed{z=\operatorname{atan2}(f_X,f_Z)\approx10^\circ}.
\]

Pe teren orizontal, dacă accelerezi înainte, apare tot o componentă pozitivă pe \(X\). Ai putea interpreta pornirea drept înclinare. Verificarea lungimii \(\sqrt{f_X^2+f_Z^2}\) față de \(g\) te ajută să respingi unele momente, dar există și accelerații care schimbă direcția fără să schimbe lungimea. Iar dacă te întorci pe loc în jurul verticalei, proiecțiile verticalei rămân aceleași. Pentru direcția pe teren îți trebuie alt reper.

### 8.3. Cum măsori rotația printr-o vibrație

Un **giroscop** MEMS pune intenționat o masă minusculă să oscileze. Când rotești suportul, masa tinde să se abată transversal. Pentru a înțelege de unde apare factorul doi, imaginează-ți o bilă care se deplasează de-a lungul unei rigle rotitoare, la distanța \(r\) de pivot. Rigla se rotește cu viteza unghiulară \(\omega\) în radiani pe secundă. Într-un timp mic \(\Delta t\) descrie un unghi \(\omega\Delta t\). Arcul de la distanța \(r\) este \(r\omega\Delta t\), deci viteza transversală este \(r\omega\).

Sunt două contribuții la schimbarea vitezei transversale. Mai întâi, dacă bila înaintează pe riglă cu viteza \(u\), raza crește cu \(u\Delta t\). Numai din creșterea razei, viteza transversală cerută crește cu \(\omega u\Delta t\). Apoi, chiar săgeata vitezei de înaintare \(u\) se rotește cu rigla. Vârful săgeții descrie un arc de lungime \(u\omega\Delta t\). La un unghi foarte mic, arcul și deplasarea transversală coincid la prima aproximație. Adună contribuțiile și împarte la timp.

\[
a_{\rm transversal}=\frac{\omega u\Delta t+u\omega\Delta t}{\Delta t}
=2\omega u,\qquad |F_C|=2m|\omega u|.
\]

Am presupus rotație uniformă și direcții perpendiculare. În sistemul care se rotește, abaterea aparentă numită **efect Coriolis** are sens opus accelerației necesare ca bila să urmeze rigla. La întoarcerea vibrației, \(u\) își schimbă semnul. Circuitul caută tocmai partea de semnal care își schimbă semnul în același ritm. [Analog Devices arată masa vibrantă și electrozii de citire](https://www.analog.com/en/resources/analog-dialogue/articles/imems-angular-rate-sensing-gyroscope.html).

Presupunem că la \(u=0{,}1\,\mathrm{m/s}\) măsori o amplitudine transversală a accelerației de \(0{,}0349066\,\mathrm{m/s^2}\). Împarți la \(2\cdot0{,}1\) și obții \(0{,}174533\,\mathrm{rad/s}\). Cum \(\pi\) radiani fac \(180^\circ\), înmulțești cu \(180/\pi\) și ai aproximativ \(10^\circ/\mathrm s\). Alegem semnul pozitiv pentru ridicarea botului. Aceasta este viteza unghiulară pe care o vom combina cu citirea accelerometrului.

### 8.4. Unde e nordul când robotul stă pe loc?

Un **magnetometru** măsoară componente ale câmpului magnetic. Poți înțelege o axă prin lamela Hall de mai devreme, deși există și alte moduri de detecție. Dacă două axe orizontale au componentele \(B_x,B_y\), direcția câmpului în coordonatele senzorului este \(\operatorname{atan2}(B_y,B_x)\). Pentru componente egale și pozitive ai un triunghi dreptunghic isoscel, deci \(45^\circ\). Dacă vrei direcția robotului față de acel câmp, inversezi sensul unghiului și ții cont de montaj.

Când înclini șasiul, o parte din câmpul vertical intră pe axele lui. Trebuie să proiectezi câmpul pe planul orizontal, folosind verticala estimată. [ST descrie această busolă compensată la înclinare](https://www.st.com/resource/en/design_tip/dt0058-computing-tilt-measurement-and-tiltcompensated-ecompass-stmicroelectronics.pdf). Motoarele și piesele magnetizate pot face ca nordul citit să se mute odată cu comanda de mers. Compară aceeași orientare cu motoarele oprite și pornite înainte să accepți busola drept reper.

## 9. Cum deosebești o eroare fixă de zgomot

### 9.1. Ce înveți repetând proba la bandă

Blochează robotul. Păstrează unghiul de referință și repetă citirea accelerometrului. Alegem un mic set de verificare, în grade, \(9,11,9,11\). O citire individuală sare în jurul reperului. Aceste variații nedorite sunt **zgomot**. Un decalaj persistent al tuturor citirilor este o eroare sistematică. Poți avea și una, și alta.

Cum alegi centrul? Cere ca diferențele cu semn față de el să se echilibreze. Semnul \(\sum\) te îndeamnă să aduni termenul indicat pentru toate citirile, iar indicele \(i\) spune la care te afli. Pentru \(N\) citiri \(x_i\), scazi aceeași valoare centrală \(\bar x\) de \(N\) ori. Din \(\sum(x_i-\bar x)=0\) rezultă media

\[
\bar x=\frac{\sum x_i}{N}=\frac{9+11+9+11}{4}=10^\circ.
\]

Diferențele sunt \(-1,+1,-1,+1\) grade. Suma lor este zero chiar prin construcție, deci nu măsoară împrăștierea. Ridică fiecare diferență la pătrat. Media pătratelor abaterilor este **varianța** setului. Rădăcina ei, **deviația standard**, readuce rezultatul în grade.

\[
\sigma^2=\frac{\sum(x_i-\bar x)^2}{N}
=\frac{1+1+1+1}{4}=1\,\mathrm{grad}^2,\qquad \sigma=1^\circ.
\]

Aici descriem exact lista. Dacă încerci să estimezi varianța unei surse necunoscute din citiri independente cu aceeași distribuție, calcularea mediei chiar din ele consumă o libertate. După ce cunoști toate abaterile în afară de ultima, suma zero o fixează. Corecția uzuală pentru o estimare fără deplasare sistematică împarte suma pătratelor la \(N-1\). În exemplu ar da \(4/3\,\mathrm{grad}^2\). Pentru calculele care urmează presupunem separat că sursa are cu adevărat varianța \(1\,\mathrm{grad}^2\). Lista scurtă singură nu dovedește asta.

### 9.2. De unde vine rădăcina numărului de citiri

Imaginează-ți că repeți proba de multe ori. Scriem \(\mathbb E[X]\) pentru media teoretică a rezultatelor posibile ale lui \(X\), fiecare ponderat după cât de probabil este. Dacă o eroare \(e_i\) este la fel de des \(+1\) și \(-1\), media ei teoretică este zero, dar media pătratului este unu. Presupune că fiecare eroare are media zero, varianța \(\sigma^2\) și că erorile sunt independente. Asta înseamnă că aflarea uneia nu schimbă probabilitățile celorlalte.

Eroarea mediei este suma erorilor împărțită la \(N\). Când o ridici la pătrat, înmulțești fiecare termen din prima paranteză cu fiecare din a doua. Apar pătrate și produse între erori diferite. Fiecare pereche diferită apare în ambele ordini.

\[
\mathbb E[\bar e^2]=\frac{1}{N^2}
\left(\sum_i\mathbb E[e_i^2]+2\sum_{i<j}\mathbb E[e_i e_j]\right).
\]

Pentru o pereche independentă, fixează prima eroare și fă media după a doua. Obții prima eroare înmulțită cu zero. Repetă pentru orice valoare a primeia și rezultatul tot zero rămâne. Au dispărut în medie toate produsele încrucișate. Au rămas \(N\) pătrate, fiecare cu media \(\sigma^2\). Prin urmare,

\[
\operatorname{Var}(\bar e)=\frac{N\sigma^2}{N^2}
=\frac{\sigma^2}{N},\qquad
\boxed{\sigma_{\bar e}=\frac{\sigma}{\sqrt N}}.
\]

Cu patru citiri independente de câte un grad deviație standard, media are \(1/\sqrt4=0{,}5^\circ\) deviație standard. În lista aleasă ai nimerit exact centrul. La următoarea grupă nu ai această garanție. Dacă ai copiat aceeași citire de patru ori, toate produsele dintre copii sunt pătrate ale aceleiași erori. Nu câștigi nimic. Dacă fiecare citire are în plus un decalaj \(b\), media conține \(Nb/N=b\). Pentru el ai nevoie de bandă și de alte repere.

### 9.3. Cum construiești o riglă pentru timpul brut

Așază peretele succesiv la distanțe măsurate independent. Pentru exercițiu alegem următoarele perechi de calibrare. Înregistrăm timpii în milisecunde și distanțele în metri. Linia centrală din tabel este o încercare de calibrare separată de proba finală de la un metru.

| Timp brut \(t_i\) | Distanță de referință \(d_i\) | Distanță pe dreapta găsită | Referință minus dreaptă |
|---:|---:|---:|---:|
| 3 | 0,4865 | 0,4855 | +0,001 |
| 6 | 0,9980 | 1,0000 | −0,002 |
| 9 | 1,5155 | 1,5145 | +0,001 |

Cauți o dreaptă \(\hat d=at+b\). Pălăria arată o estimare. Pentru fiecare punct rămâne o diferență \(d_i-at_i-b\), numită reziduu. Metoda **celor mai mici pătrate** alege dreapta care face minimă suma pătratelor reziduurilor. De ce pătrate? Erorile opuse nu se anulează, iar una de două ori mai mare costă de patru ori mai mult. Un ecou fals foarte îndepărtat poate astfel trage serios de dreaptă. Verifică întâi dacă ai măsurat același perete.

Putem găsi minimul numai cu algebra de gimnaziu. Centrează timpii și distanțele, adică scrie \(u_i=t_i-\bar t\), \(v_i=d_i-\bar d\). Acum fiecare reziduu este \(v_i-au_i+(\bar d-a\bar t-b)\). La ridicare la pătrat și adunare, termenul încrucișat cu paranteza constantă dispare, fiindcă suma lui \(v_i-au_i\) este zero. Rămân

\[
S=\sum(v_i-au_i)^2+N(\bar d-a\bar t-b)^2.
\]

Pentru orice pantă, poți face al doilea pătrat zero alegând \(b=\bar d-a\bar t\). Primul termen nu depinde de \(b\). Dreapta optimă trece deci prin centrul norului de puncte. Desfă primul pătrat. Notează \(D=\sum u_i^2\) și \(H=\sum u_i v_i\). Partea care depinde de \(a\) este \(Da^2-2Ha\). Adaugi și scazi \(H^2/D\) ca să formezi un pătrat perfect.

\[
Da^2-2Ha=D(a-H/D)^2-H^2/D.
\]

Când \(D>0\), minimul se atinge la anularea pătratului. Dacă ai stat într-un singur loc și toți timpii sunt identici, \(D=0\) și nu poți determina panta. Pentru tabelul nostru, mediile sunt \(\bar t=6\) și \(\bar d=1\). Timpii centrați sunt \(-3,0,3\), distanțele centrate sunt \(-0{,}5135,-0{,}002,0{,}5155\). Calculezi

\[
D=9+0+9=18,\qquad H=(-3)(-0{,}5135)+3(0{,}5155)=3{,}087,
\]
\[
a=3{,}087/18=0{,}1715,\quad b=1-0{,}1715\cdot6=-0{,}029.
\]

Prin urmare, pentru timpul brut din convertor obții

\[
\boxed{\hat d=0{,}1715\cdot6-0{,}029=1{,}000\,\mathrm m}.
\]

Panta corespunde chiar celor \(343\,\mathrm{m/s}\) împărțiți la doi și la o mie pentru milisecunde. Decalajul elimină în acest model o întârziere de \(0{,}029/0{,}1715\approx0{,}1691\,\mathrm{ms}\). Am ales datele ca să poți verifica rezultatul fizic. În teren, ecourile mai slabe pot trece pragul mai târziu, chiar la același drum. Repetă proba cu suprafețe diferite. Metoda minimizează erorile verticale în distanță, tratând timpii ca valori date. Dacă ambele axe au incertitudini importante, alegerea criteriului trebuie revăzută.


## 10. Cât păstrezi din ce ți-a spus giroscopul?

### 10.1. Cum se adună o greșeală mică

Ține un creion deasupra unei foi. Îți spun că în ultima secundă l-am rotit cu zece grade. Poți să-l așezi cum e al meu? Îți lipsește poziția de la început. Exact asta îi lipsește și giroscopului. Pornești cu o estimare a unghiului, de pildă din accelerometru când șasiul stă liniștit. La fiecare pas adaugi rotația din acel interval.

Luăm ultima estimare \(\hat\theta=9{,}6^\circ\). Viteza unghiulară medie este prin definiție rotația împărțită la durata ei. Înmulțești înapoi cu durata și obții o predicție, pe care o notăm cu un minus sus ca să știm că încă așteaptă verificarea.

\[
\hat\theta^-=\hat\theta+\omega\Delta t
=9{,}6^\circ+10^\circ/\mathrm s\cdot0{,}02\,\mathrm s
=9{,}8^\circ.
\]

Dacă ai doar viteza la începutul pasului, o folosești în locul mediei presupunând că se schimbă puțin. Pe un grafic al vitezei în timp ai luat aria unui dreptunghi. Adunând dreptunghiuri tot mai înguste ajungi la [integrala vitezei unghiulare](calcul.html).

Acum blochează șasiul. Presupune că, deși stă, giroscopul indică mereu \(0{,}1^\circ/\mathrm s\). La fiecare pas adaugi din greșeală \(0{,}002^\circ\). Într-un minut ai \(60/0{,}02=3000\) pași și ai inventat o rotație de \(6^\circ\). Această îndepărtare treptată se numește **derivă**. Poți scădea indicația de repaus măsurată înainte de plecare. Dacă se schimbă pe parcurs, restul se adună în continuare. [Analog Devices explică de ce se combină cele două măsurători](https://www.analog.com/en/resources/analog-dialogue/articles/analyzing-frequency-response-of-inertial-mems.html).

### 10.2. O corecție mică, repetată

Revino la rampă. Accelerometrul tocmai ți-a dat \(z=10^\circ\). Diferența față de predicție e \(10-9{,}8=0{,}2\) grade. Dacă ai corecta întreaga diferență, fiecare zdruncinătură ar muta unghiul afișat. Ia acum numai o fracție din ea. Alegem să păstrăm fracția \(\alpha=0{,}98\) din predicție. Ca două indicații egale să dea înapoi aceeași valoare, ponderile trebuie să aibă suma unu.

\[
\hat\theta_{\rm nou}
=\hat\theta^-+(1-\alpha)(z-\hat\theta^-)
=\boxed{\alpha(\hat\theta+\omega\Delta t)+(1-\alpha)z}.
\]

Adaugi \(0{,}02\cdot0{,}2=0{,}004\) grade. Obții \(\boxed{9{,}804^\circ}\). La pasul următor pleci de aici. Ponderea mică a accelerometrului poate părea inutilă, până urmărești ce se întâmplă cu o greșeală veche.

Presupune că de acum stai nemișcat, giroscopul dă zero și accelerometrul indică mereu unghiul adevărat. Scade din formulă acest unghi. La fiecare pas rămâne \(\alpha\) din eroarea precedentă, deci după \(n\) pași rămâne fracția \(\alpha^n\). Într-o secundă ai \(50\) pași și \(0{,}98^{50}\approx0{,}3642\). Între timp, o singură tresărire de un grad a accelerometrului a intrat cu doar \(0{,}02^\circ\) și se stinge după aceea în același fel.

Acesta e **filtrul complementar**. Giroscopul urmărește schimbările rapide, iar reperul de la accelerometru îndreaptă treptat erorile lente. Cu \(\alpha=1\) lași deriva să crească. Cu \(\alpha=0\) preiei fiecare vibrație. Dacă dublezi ritmul citirilor păstrând coeficientul, aplici corecția de două ori mai des. Ca să păstrezi aceeași uitare într-un pas vechi, alegi pentru fiecare jumătate de pas coeficientul \(\sqrt\alpha\), fiindcă îl aplici de două ori.

Începe cu \(\alpha=0{,}98\) și pasul de \(0{,}02\,\mathrm s\), apoi du coeficientul la ambele capete și urmărește pe rând deriva și tremurul față de unghiul real.

[[DEMO:filtru]]

## 11. Cum își alege filtrul Kalman ponderea

### 11.1. O a doua predicție, despre cât poți greși

Acoperă accelerometrul imaginar pentru câteva secunde, lăsând giroscopul să lucreze. Când primești iar o măsurătoare bună, ai motive să o asculți mai mult decât înainte. Cum faci ca programul să țină socoteala timpului în care a mers pe încredere?

Alături de unghi păstrezi un număr \(P\), varianța erorii lui. Presupunem erori cu media zero. Pe durata unui pas se adaugă eroarea rotației calculate, de varianță \(Q\). Dacă aceasta este independentă de eroarea veche, pătratul sumei are iar produsul încrucișat de medie zero. Exact ca la media citirilor, se adună varianțele. De data aceasta nu împărțim suma la nimic.

\[
\boxed{P^-=P+Q}.
\]

Pentru aceeași plecare de la \(9{,}6^\circ\), presupunem \(P=0{,}24\,\mathrm{grad}^2\). Alegem o deviație standard de \(5^\circ/\mathrm s\) a erorii vitezei medii pe pas. Înmulțind cu durata, eroarea rotației are deviația standard \(5\cdot0{,}02=0{,}1^\circ\). Așadar \(Q=0{,}1^2=0{,}01\,\mathrm{grad}^2\), iar predicția de \(9{,}8^\circ\) vine cu \(P^-=0{,}25\,\mathrm{grad}^2\). Pentru unghiul dedus din accelerometru păstrăm varianța \(R=1\,\mathrm{grad}^2\) presupusă la proba de zgomot. Aici litera \(R\) ține locul unei varianțe.

### 11.2. Ce fracție din diferență merită adăugată?

Notează cu \(K\) fracția încă necunoscută. Dacă predicția greșește cu \(e\), iar măsurătoarea cu \(r\), scăzând unghiul adevărat din combinație obții eroarea \((1-K)e+Kr\). Presupunem că erorile sunt independente între ele. Ridică la pătrat și fă media teoretică. Din nou termenul mixt dispare.

\[
P_{\rm nou}(K)=(1-K)^2P^-+K^2R
=(P^-+R)K^2-2P^-K+P^-.
\]

Recunoști calculul dreptei de calibrare? Strânge termenii într-un pătrat, apoi scade ce ai adăugat în plus.

\[
P_{\rm nou}(K)=(P^-+R)
\left(K-\frac{P^-}{P^-+R}\right)^2+\frac{P^-R}{P^-+R}.
\]

Pentru o sumă pozitivă a varianțelor, cea mai mică eroare pătratică medie dintre aceste combinații se obține anulând pătratul. Fracția aleasă se numește **câștig Kalman**. Înlocuiește în termenul rămas și observă că \(R/(P^-+R)=1-K\).

\[
\boxed{K=\frac{P^-}{P^-+R}},\qquad
\boxed{\hat\theta_{\rm nou}=\hat\theta^-+K(z-\hat\theta^-)},\qquad
\boxed{P_{\rm nou}=(1-K)P^-}.
\]

Cu datele noastre, \(K=0{,}25/1{,}25=0{,}2\). Adaugi \(0{,}2\cdot(10-9{,}8)=0{,}04\) grade. Pleci în pasul următor cu **ambele** rezultate.

\[
\boxed{\hat\theta_{\rm nou}=9{,}84^\circ},\qquad
P_{\rm nou}=0{,}8\cdot0{,}25=0{,}20\,\mathrm{grad}^2.
\]

Deviația standard a coborât de la \(\sqrt{0{,}25}=0{,}5^\circ\) la \(\sqrt{0{,}20}\approx0{,}4472^\circ\). Aceasta descrie împrăștierea așteptată în multe probe. În proba de acum poți verifica separat eroarea cu suportul de \(10^\circ\). Ea este \(9{,}84-10=-0{,}16\) grade. Suportul nu a intrat în calculul ponderii.

Cele două filtre au pornit din același loc și au primit aceleași date. Primul a luat o fracție fixă din diferență, al doilea a calculat-o din varianțe. Dacă introduci acum și rezultatul primului drept o măsurătoare independentă, numeri aceleași informații de două ori.

### 11.3. Ce faci când lipsește o citire

Fără o măsurătoare nouă păstrezi predicția și varianța ei. La următorul pas adaugi din nou \(Q\). Cu cât crește \(P^-\) față de \(R\), cu atât câștigul se apropie de unu. Dacă în schimb observi vibrații și mărești \(R\), câștigul scade. O valoare mică a lui \(P\) poate fi înșelătoare dacă ai subestimat zgomotul sau ai citit de mai multe ori aceeași mostră.

Am dedus filtrul Kalman **într-o dimensiune**, adică urmărim o singură necunoscută, unghiul. O eroare persistentă a giroscopului nu se comportă ca o eroare nouă independentă la fiecare pas. Pentru a o învăța din mers ai putea păstra și decalajul ca necunoscută. Ar trebui să urmărești inclusiv cât de mult tind cele două erori să varieze împreună. Am lăsat deoparte acel calcul. Pentru distanță putem însă folosi din nou exact demonstrația de aici, cu toate lungimile în aceeași unitate.

## 12. Cum aduci citirile la același moment

### 12.1. Cine vorbește pe fir?

Placa receptorului a numărat intervale de \(50\,\mathrm{µs}\) până la ecou. Pentru \(6\,\mathrm{ms}\) are de trimis \(6000/50=120\). Îl poți scrie cu opt biți, adică un **octet**. De la dreapta la stânga fiecare loc valorează dublul celui precedent. Din \(120=64+32+16+8\) obții `01111000`.

Cum știe placa principală că la mijloc sunt patru biți de unu, dacă tensiunea nici măcar nu se schimbă între ei? Trebuie să știe când să citească. Un șir de impulsuri care marchează momentele se numește semnal de ceas. Regulile după care partenerii schimbă date alcătuiesc un protocol. Firele comune pe care le pot folosi mai multe dispozitive alcătuiesc o magistrală.

| Legătură | Cum găsești ritmul | Ce verifici la montaj |
|---|---|---|
| [I²C](https://www.ti.com/lit/an/sbaa565/sbaa565.pdf) | Pe firul SDA circulă datele, pe SCL ceasul. Trimiți adresa și sensul transferului. Un impuls suplimentar permite confirmarea primirii unui octet. | Dispozitivele pot trage liniile în jos, iar rezistențe le ridică atunci când sunt eliberate. Două piese cu aceeași adresă pot răspunde simultan. |
| [SPI](https://www.analog.com/en/resources/analog-dialogue/articles/introduction-to-spi-interface.html) | În varianta uzuală selectezi piesa printr-un fir al ei și dai ceasul. Pe două fire de date poți trimite și primi biți simultan. | Verifică dacă piesa citește la urcarea sau la coborârea impulsului și în ce stare stă ceasul între transferuri. |
| [UART](https://www.analog.com/en/resources/analog-dialogue/articles/uart-a-hardware-communication-protocol.html) | Emițătorul anunță începutul printr-un bit de start. Receptorul numără apoi intervale cu propriul ceas, la ritmul convenit. | Leagă ieșirea de transmisie la intrarea de recepție a celuilalt. Stabilește același format la ambele capete. |

În aceste exemple cu tensiuni față de masă ai nevoie de un reper electric comun și de niveluri compatibile. UART este numele circuitului care transmite și primește astfel de șiruri. Legătura directă descrisă aici nu are un mecanism de adresare ca I²C.

Alegem la UART \(10\,000\) biți pe secundă, un bit de start, opt de date și unul de stop. Un octet ocupă pe fir \((1+8+1)/10\,000=0{,}001\,\mathrm s\). La viteza de \(0{,}50\,\mathrm{m/s}\), roata parcurge între timp \(0{,}0005\,\mathrm m\), exact un pas de encoder. Adaugă și timpul cât mesajul a așteptat să-i vină rândul. De aceea păstrezi lângă fiecare valoare momentul **măsurării**. Dacă ceasurile plăcilor pornesc separat, trebuie să afli și cum traduci momentele de pe unul pe celălalt.

### 12.2. Unde a ajuns robotul FTC?

Pune o rotiță liberă sub șasiu și numără-i rotațiile pe măsură ce o trage robotul. Poate continua să măsoare drumul chiar când roata motoare patinează. Poate însă pierde contactul la o denivelare. [Glosarul oficial FIRST Tech Challenge](https://ftc-docs.firstinspires.org/en/latest/glossary/glossary.html) numește acest ansamblu *dead wheel*. Estimarea poziției prin acumularea deplasărilor se numește **odometrie**.

Ce lipsește din cei \(0{,}010\,\mathrm m\) măsurați de rotiță? Direcția. Desenează pe podea o axă spre perete și alta de-a lungul lui. Pe teren plan, dacă înaintezi cu unghiul \(\psi\) față de prima axă, descompui drumul exact ca raza LiDAR. Pentru un pas drept fără alunecare laterală ai

\[
\Delta X=\Delta s\cos\psi,\qquad \Delta Y=\Delta s\sin\psi.
\]

Adaugi aceste bucăți la coordonatele vechi. Când virezi, poți împărți curba în pași mici și folosi orientarea de la mijlocul fiecăruia. Cum o afli? Două roți paralele aflate la distanța \(W\) parcurg în viraj arce de raze diferite. Dacă mijlocul axei descrie un arc de rază \(\rho\) spre stânga, roata dreaptă are raza \(\rho+W/2\), iar cea stângă \(\rho-W/2\). Înmulțește ambele raze cu același unghi în radiani și scade drumurile. Dispare raza necunoscută.

\[
s_D-s_S=W\Delta\psi,\qquad
\boxed{\Delta\psi=(s_D-s_S)/W}.
\]

La drumuri egale obții zero rotație. Pe un robot care poate merge și lateral, încearcă o deplasare de-a latul. Roțile paralele pot aluneca fără să se învârtă. Pentru acea componentă ai nevoie de încă o măsurătoare, de pildă o roată transversală. Dacă o pui departe de centrul robotului, la o întoarcere pe loc descrie și ea un arc. Scazi contribuția rotației folosind distanța cu semn a roții față de centru și unghiul dedus mai sus.

Pe rampa noastră mergi drept spre perete, deci \(\psi=0\). Unghiul de \(9{,}84^\circ\) descrie ridicarea botului. Din drumul pe pantă numai proiecția orizontală te apropie de perete. Aproximăm înclinarea pe pas prin cea estimată la final și neglijăm mișcarea capului față de centrul robotului.

\[
\Delta X=0{,}010\cos(9{,}84^\circ)\approx0{,}00985289\,\mathrm m.
\]

### 12.3. Ce faci când roata și peretele nu sunt de acord?

Presupune că la începutul pasului estimai \(1{,}012\,\mathrm m\) până la perete. Scazi apropierea și prezici \(d^-\approx1{,}00214711\,\mathrm m\). Ecoul calibrat pentru același moment dă \(z_d=1{,}000\,\mathrm m\). Dar în timpul zborului, la viteza roții din exemplu ai parcurs deja \(0{,}50\cdot2/343\approx0{,}00292\,\mathrm m\) pe rampă. Cărui moment îi aparține acel metru?

La plecare ai distanța orizontală \(d_0\), iar la primire \(d_1\). Pentru un fascicul perpendicular pe peretele fix, neglijând mica deplasare verticală, sunetul parcurge \(d_0+d_1\). Împărțind la doi afli media distanțelor, care la viteză constantă este distanța de la mijlocul zborului. Acolo potrivim în timp citirile noastre, după eliminarea întârzierii electronice.

Aplică acum filtrul scalar distanței. Presupunem pentru predicție, incluzând incertitudinea deplasării, o deviație standard de \(0{,}020\,\mathrm m\), iar pentru ecou una de \(0{,}010\,\mathrm m\). Considerăm erorile independente și centrate. Aceste valori sunt ipoteze de atelier, separate de reziduurile ajustării dreptei.

\[
K_d=\frac{0{,}020^2}{0{,}020^2+0{,}010^2}
=\frac{0{,}0004}{0{,}0005}=0{,}8.
\]
\[
\boxed{\hat d=d^-+0{,}8(1-d^-)\approx1{,}00043\,\mathrm m},
\qquad P_d=0{,}2\cdot0{,}0004=0{,}00008\,\mathrm{m^2}.
\]

Pe ecran, la centimetru, citești tot un metru. Ultimele zecimale din calcul te ajută să verifici operațiile. Deviația standard este \(\sqrt{0{,}00008}\approx0{,}00894\,\mathrm m\), mult mai mare decât diferența dintre estimare și bandă. Iar dacă roata patinează continuu, ipoteza erorilor centrate cade. Uită-te dacă diferențele dintre ecou și predicție au același semn la multe citiri consecutive.

## 13. Înapoi la banda de pe podea

### 13.1. Când dai comanda?

Alegem o regulă pentru încercarea pe banc. Vrem să rămână un spațiu orizontal de \(0{,}90\,\mathrm m\) de la cap la perete. Presupunem că de la momentul reprezentat de estimare până la începutul frânării trec \(0{,}04\,\mathrm s\), iar viteza pe rampă scade apoi uniform de la \(0{,}50\,\mathrm{m/s}\) la zero în \(0{,}40\,\mathrm s\).

Pe graficul vitezei, în timpul întârzierii ai un dreptunghi. La frânare ai un triunghi cu jumătate din aria dreptunghiului de aceeași bază și înălțime. Împreună dau drumul pe pantă. Îl proiectezi spre perete.

\[
s_{\rm oprire}=v t_{\rm întârziere}+\frac{v t_{\rm frânare}}2
=0{,}50\cdot0{,}04+0{,}50\cdot0{,}40/2=0{,}12\,\mathrm m.
\]
\[
d_{\rm prag}=0{,}90+0{,}12\cos(9{,}84^\circ)
\approx1{,}01823\,\mathrm m.
\]

Cum \(1{,}00043<1{,}01823\), **dai comanda de frânare acum**. Scăzând drumul orizontal de oprire din distanța estimată, obții aproximativ \(0{,}8822\,\mathrm m\). Ai trecut deja de locul unde ar fi trebuit să dai comanda ca să păstrezi spațiul dorit. La proba următoare începe să urmărești pragul mai devreme. În teren măsori distanțele de oprire în condiții diferite și lași loc pentru incertitudini, inclusiv pentru intervalul până la următoarea decizie.

### 13.2. Urmărește un pas întreg

Citește schema de sus în jos. Pe ramura unghiului am ales rezultatul Kalman. Pe ramura ecoului urmărești sunetul. Lumina a fost verificarea aceluiași drum cu alt ceas.

```text
  Perete la 1 m ──► 2 m de zbor ──► 5,83 ms sau 6,67 ns
       │
       ▼
  Receptor ──► 0,105 V ──► amplificare × 20 ──► 2,1 V
       │
       ▼
  Filtru de 10 µs ──► după 50 µs citești 2,0859 V
       │
       ▼
  ADC pe 3 biți ──► 101 ──► prag atins la 6,00 ms
       │
       ▼
  Calibrare ──► 1,000 m ────────────────────────────╮
                                                    │
  9,6° + 10°/s × 0,02 s ──► 9,8°                    │
                              │                     │
  Accelerometru ──► 10° ──────┴─► Kalman ──► 9,84°  │
                                              │     │
  20 pași ──► 0,010 m pe rampă ───────────────╯     │
       │                                            │
       ▼                                            ▼
  1,012 m − 0,00985289 m ──► 1,00214711 m ──────► Kalman
                                                    │
  Viteză 0,50 m/s ──► prag 1,01823 m                ▼
                             │                  1,00043 m
                             ╰─────────┬────────────╯
                                       ▼
                                    Frânezi
```

### 13.3. Ce formule iei cu tine

Literele își păstrează sensul din secțiunea fiecărui montaj. În tabel, \(p\) este predicția în rândurile despre filtre, iar \(z\) este măsurătoarea nouă.

| Ce cauți | Relația folosită |
|---|---|
| Inversarea unei indicații | \(y=ax+b,\quad x=(y-b)/a\) |
| Durata, drumul și eroarea ceasului | \(t=2d/v,\quad d=vt/2,\quad \delta d=v\delta t/2\) |
| Proiecțiile razei | \(x=d\cos\phi,\quad y=d\sin\phi\) |
| Curent și divizor | \(I=U_s/(R_1+R_2),\quad U=IR_2,\quad R_2=R_1U/(U_s-U)\) |
| Termistor și termocuplu | \(1/T=1/T_0+\ln(R_2/R_0)/B,\quad U\approx S\Delta T\) |
| Marcă, punte și membrană | \(\epsilon=\Delta L/L,\quad \Delta R=RG\epsilon,\quad \Delta U=U_s\Delta R/(4R+2\Delta R),\quad F=pA\) |
| Plăci și deplasare | \(C=Q/U=\varepsilon A/h,\quad x/h=(C_D-C_S)/(C_D+C_S)\) |
| Fotodiodă și culoare | \(I=Nq/\Delta t,\quad c_i=I_i/\sum_j I_j\) |
| Absorbție și raport optic | \(I/I_0=r^n=e^{-k c_a L},\quad (\Delta I/I)_{\rm roșu}/(\Delta I/I)_{\rm infraroșu}\) |
| Amplificator și filtru | \(U_o/U_+\approx1+R_f/R_g,\quad \tau=RC,\quad y=u(1-e^{-t/\tau})\) |
| Convertor și eșantionare | \(q=U_{\rm ref}/2^b,\quad k=\lfloor y/q\rfloor,\quad t_n=n/f_s,\quad f_s>2B\) |
| Encoder și efect Hall | \(\Delta s=L\Delta n/M,\quad v=\Delta s/\Delta t,\quad \lvert U_H\rvert=IB/(nqh)\) |
| Masă suspendată | \(m\ddot x+b\dot x+kx=ma,\quad a=kx/m\) în regim static relativ, fără gravitație pe axă |
| Înclinare și rotație | \(f=a-g_{\rm axă},\quad z=\operatorname{atan2}(f_X,f_Z),\quad a_C=2\omega u\) în geometria aleasă, în modul pentru viteze pozitive |
| Direcția câmpului orizontal | \(\phi_B=\operatorname{atan2}(B_y,B_x)\) |
| Media și împrăștierea listei | \(\bar x=\sum x_i/N,\quad \sigma^2=\sum(x_i-\bar x)^2/N,\quad \sigma_{\bar x}=\sigma/\sqrt N\) pentru citiri independente de aceeași varianță |
| Calibrare | \(a=\sum u_i v_i/\sum u_i^2,\quad b=\bar d-a\bar t\) pentru date centrate \(u_i,v_i\) |
| Filtru complementar | \(p=\hat\theta+\omega\Delta t,\quad \hat\theta_{\rm nou}=\alpha p+(1-\alpha)z\) |
| Kalman scalar | \(P^-=P+Q,\quad K=P^-/(P^-+R),\quad \hat x_{\rm nou}=p+K(z-p),\quad P_{\rm nou}=(1-K)P^-\) |
| Transmisie | \(t=\text{număr de biți}/\text{biți pe secundă}\) |
| Viraj și apropiere pe rampă | \(\Delta\psi=(s_D-s_S)/W,\quad d^-=d_{\rm vechi}-\Delta s\cos\theta\) |
| Oprire uniform încetinită | \(d_{\rm prag}=d_{\rm dorit}+v(t_{\rm întârziere}+t_{\rm frânare}/2)\cos\theta\) |

Imaginează-ți că mergi pe un coridor pe întuneric. Numeri pașii de la ușă, iar din când în când mâna întâlnește un toc pe care îl recunoști. Între două tocuri te bazezi pe pași. La fiecare toc poți verifica dacă ai mers cât credeai. Dacă mereu ajungi cu un pas prea devreme, îți măsori din nou pasul. Dacă o singură dată mâna a atins un scaun, ar fi păcat să muți în minte toate ușile. Asta învață și robotul de la banda de pe podea. Ca să știe unde este, trebuie să știe și **cum ar putea greși fiecare reper**.
