# Piața crypto și DeFi de la prețul afișat la garanția rămasă

## 1. Unde a dispărut aproape o monedă?

Bogdan acoperă cu degetul ultimul rând de pe ecran. Vezi doar ce dă Ana și prețul de pornire. Dă 20 000 de unități. O monedă costă 2 000 de unități. Câte monede primește?

Împarți și scrii 10. Bogdan ridică degetul. Pe ecran scrie **9,066109**. Te uiți la comision. E de numai 0,3%.

**Cine schimbă prețul în timp ce Ana cumpără și cum ajunge acel preț să hotărască dacă își mai primește înapoi garanția pentru un împrumut?**

Urmărește ce se mută și cine ține socoteala.

```text
               Bani într-un cont bancar
                          │
                          ▼
                Sold la o platformă
                          │
                          ▼
              Unități în registrul public
                          │
            ┌─────────────┴─────────────┐
            ▼                           ▼
   Ofertele altor oameni       Rezervele unui program
            │                           │
            └─────────────┬─────────────┘
                          ▼
                   Monede primite
                          │
                          ▼
                  Garanție blocată ◄── preț din alte piețe
                          │
                          ▼
                   Bani împrumutați
                          │
            ┌─────────────┴─────────────┐
            ▼                           ▼
     Ana restituie banii       Altcineva achită o parte
     și ia garanția înapoi     și ia din garanție
```

Unitatea în care numărăm costul se cheamă **USDC**. Este un *token*, adică o unitate pe care un program o înscrie în dreptul unui deținător într-un registru digital. [Emitentul, Circle](https://www.circle.com/usdc), urmărește ca un USDC să valoreze un dolar american. Un token care urmărește o valoare de referință se numește **stablecoin**. Prețul de piață se poate abate de la țintă.

Moneda pe care o primește Ana se numește ether, prescurtat **ETH**. Este moneda rețelei Ethereum. Prin preț înțelegem de aici înainte câți USDC corespund unui ETH. Dacă inversezi împărțirea, afli câți ETH corespund unui USDC. Scrie unitățile lângă numere și vei prinde imediat greșeala.

Tot ce calculezi este o machetă. Am ales suma Anei, ofertele, prețurile și regulile împrumutului pentru lecție. Nu sunt cotații sau condiții comerciale. Păstrăm precizia în calcule și rotunjim la afișare. Lăsăm deoparte costul procesării în rețea.

## 2. Cine ține fiecare registru?

### 2.1. De la bancă până la o adresă

În extrasul bancar al Anei scrie o sumă în lei. În registrul Ethereum nu există o coloană în care banca să poată copia acea sumă. Unde se întâlnesc cele două evidențe?

O firmă care pune în legătură cumpărători și vânzători se numește **platformă de schimb**, în engleză *exchange*. Când firma administrează conturile și potrivește ofertele, ai un exchange centralizat, prescurtat **CEX**. Serviciul care face trecerea din bani bancari în criptoactive se numește *on-ramp*. Trecerea inversă se numește *off-ramp*.

```text
 Banca Anei          Platforma               Registrul public
 transfer în lei ──► sold în lei
                     schimb intern
                     sold în USDC ─────────► adresa Anei
 încasare în lei ◄── vânzare în lei ◄────── transfer înapoi
```

Înainte să atribuie un cont unei persoane, un furnizor reglementat îi verifică identitatea. Vei întâlni prescurtarea **KYC**, de la *know your customer*. Verificarea face parte din [măsurile împotriva spălării banilor descrise de GAFI](https://www.fatf-gafi.org/content/dam/fatf-gafi/guidance/Updated-Guidance-VA-VASP.pdf). Ea răspunde la întrebarea „cine este clientul?”. Nu spune dacă firma își poate plăti datoriile.

Presupunem că după conversie Ana are 20 000 USDC. Pornim de aici fiindcă altfel ne-ar trebui și un curs valutar. La ieșire contează cursul de atunci, costurile și posibilitatea efectivă de retragere. O vânzare în evidența firmei și încasarea la bancă sunt evenimente separate.

### 2.2. Harta oamenilor din spatele săgeților

O **cheie privată** este secretul cu care autorizezi o operațiune. Un **custode** păstrează cheile pentru altcineva. Un **contract inteligent** este un program ale cărui reguli se execută în rețea. Când programele gestionează schimburi, împrumuturi și alte operațiuni financiare direct în registrul comun, vorbim despre finanțe descentralizate, prescurtat **DeFi**.

```text
                     Utilizatori și fonduri
                              │
              ┌───────────────┴───────────────┐
              ▼                               ▼
 Bănci ──► Platforme centrale        Programe de schimb și credit
              ▲       │                       ▲           ▲
              │       ▼                       │           │
 Ofertanți ───┘    Custozi        Furnizori de fonduri   Dezvoltatori
                      │                       │
                      ▼                       ▼
 Emitent ───────► Registrul comun al tranzacțiilor
                              ▲
                              │
                  Mineri sau validatori
```

| Cine | Ce face și ce risc rămâne |
|---|---|
| Ana și Bogdan, utilizatori | Autorizează operațiuni. Pot accepta o sumă diferită de cea pe care o aveau în minte. |
| Fonduri | Administrează la comun capitalul investitorilor. Când mulți cer banii înapoi, fondul poate fi nevoit să vândă. |
| Formatori de piață, în engleză *market makers* | Oferă simultan să cumpere și să vândă. Între operațiuni, valoarea stocului lor se poate schimba. |
| Platforme și custozi | Țin evidențe și păstrează active. Uneori aceeași firmă face ambele lucruri. |
| Emitenți de stablecoin | Creează și retrag unități din circulație. Pentru o monedă acoperită cu rezerve contează ce deține emitentul și cine poate cere răscumpărarea. |
| Dezvoltatori | Scriu programele. O eroare se poate repeta la fiecare utilizare. |
| Mineri sau validatori | În funcție de rețea, contribuie la stabilirea ordinii operațiunilor prin muncă de calcul sau prin capital pus în joc. Celelalte noduri verifică regulile. |

Pentru semnături vezi [matematica Bitcoin](crypto.html), pentru chei și confirmări vezi [partea despre rețea](retea.html), iar pentru programe vezi [partea despre contracte](altcoin.html).

## 3. Ce înseamnă „am 20 000 în cont”?

### 3.1. Două rânduri în baza de date

Cât timp fondurile sunt la custode, firma poate păstra într-o adresă comună monedele mai multor clienți. Să presupunem că Bogdan are 5 000 USDC. Ce sumă trebuie să poată restitui firma celor doi?

\[
\boxed{20\,000+5\,000=25\,000\ \text{USDC}}.
\]

Dacă Ana îi vinde ceva lui Bogdan, platforma poate scădea dintr-un sold și adăuga în celălalt. În registrul public s-ar putea să nu vezi nicio mișcare. La retragere contează cine poate semna transferul din adresa comună.

De aici vine expresia *not your keys, not your coins*. Dacă doar custodele poate semna, Ana depinde de el pentru retragere. Drepturile ei legale depind și de contract și de lege. După transferul într-o adresă controlată de Ana, riscul pierderii cheii îi revine ei.

### 3.2. Poți verifica dacă firma te-a numărat?

Firma ar putea publica lista tuturor soldurilor. Bogdan ar afla însă cât are Ana. Încearcă altceva. Transformă fiecare rând într-o amprentă scurtă cu o funcție \(H\). În rând intră un identificator anonim, soldul și un secret aleator distinct, ca să fie greu de ghicit rândul după amprentă.

```text
 Ana, 20 000, secret A          Bogdan, 5 000, secret B
           │                               │
           ▼                               ▼
      amprenta A                      amprenta B
           │                               │
           └───────────────┬───────────────┘
                           ▼
                  amprenta perechii
```

Notează cu \(A\) și \(B\) amprentele. Semnul \(\Vert\) lipește șirurile în ordine. Firma publică rădăcina \(R\).

\[
R=H(A\Vert B).
\]

Ana își reface propria amprentă și primește de la firmă doar \(B\). Dacă obține aceeași rădăcină, rândul ei apare în lista la care s-a angajat firma. Pentru o listă lungă repeți gruparea pe perechi. Acesta e un **arbore Merkle**, explicat în [partea despre Bitcoin](crypto.html).

Acoperă acum rândul lui Bogdan înainte să construiești arborele. Ana poate primi o dovadă corectă pentru o listă incompletă. În plus, din amprente simple nu poți aduna soldurile. Totalul de 25 000 îl știm fiindcă noi vedem ambele rânduri.

O **dovadă a rezervelor** încearcă să arate și ce active controlează firma la un moment dat. Chiar dacă demonstrează controlul asupra a 25 000 USDC, firma i-ar fi putut împrumuta pentru acea zi. Mai trebuie cunoscute datoriile, sarcinile asupra activelor și drepturile clienților. [PCAOB explică limitele acestor rapoarte](https://pcaobus.org/news-events/news-releases/news-release-detail/investor-advisory-exercise-caution-with-third-party-verification-proof-of-reserve-reports).

## 4. Cine a scris prețul de 2 000?

### 4.1. O scară de oferte

Pune pe tablă toate instrucțiunile de cumpărare și de vânzare încă neexecutate. O asemenea instrucțiune se numește **ordin**. Lista ordonată după preț este **registrul de ordine**, în engleză *order book*. Fiecare rând adună cantitățile disponibile la același preț.

```text
          USDC pentru un ETH       Cantitate disponibilă
 vând           2 020              ●●●●●●
 vând           2 000              ●●●●
                ─────
 cumpăr         1 990              ●●●
 cumpăr         1 950              ●●●●●●●
```

Cel mai nerăbdător cumpărător oferă 1 990. Vânzătorul cel mai ieftin cere 2 000. Distanța dintre ei, numită **spread**, este diferența dintre prețul minim cerut \(a\) și prețul maxim oferit \(b\).

\[
\boxed{s=a-b=2\,000-1\,990=10\ \text{USDC/ETH}}.
\]

Deocamdată nimeni din tabel nu acceptă prețul celeilalte părți. Ultimul schimb încheiat poate avea încă alt preț. Un grafic al ultimelor tranzacții se mișcă atunci când cineva acceptă o ofertă. Lista se poate mișca și când cineva retrage una.

### 4.2. Ce ar costa cele 10 monede aici?

Faci o comparație pe hârtie. Ana își păstrează cei 20 000 USDC pentru schimbul din rezervor. Un **ordin la piață** cere executare imediată la cele mai bune prețuri disponibile. Pentru 10 ETH ai lua întâi cele 4 unități mai ieftine. Mai lipsesc 6.

\[
4\cdot2\,000=8\,000,\qquad 6\cdot2\,020=12\,120.
\]

Aduni sumele plătite și împarți la cantitatea totală. Dacă \(q_i\) este cantitatea luată la prețul \(p_i\) pe treapta \(i\), fiecare bucată contribuie cu propriul ei cost.

\[
\boxed{\bar p=\frac{\sum_i q_i p_i}{\sum_i q_i}
=\frac{8\,000+12\,120}{10}=2\,012}.
\]

Semnul \(\sum\) îți cere să aduni toate treptele folosite. Costul este 20 120 USDC. Bugetul Anei nu acoperă întreaga cantitate. Ignorăm aici taxele platformei.

Prin *slippage* se înțelege abaterea execuției de la un reper anticipat. Alege explicit reperul. Față de prima ofertă, fiecare monedă a costat în medie cu 12 mai mult. Împarte diferența la reper ca să compari în procente.

\[
\boxed{\frac{\bar p-a}{a}\cdot100\%=
\frac{2\,012-2\,000}{2\,000}\cdot100\%=0{,}6\%}.
\]

Aici abaterea vine din consumarea ofertelor. Dacă reperul era o estimare care includea deja toate treptele, aceeași execuție ar fi avut abatere zero față de estimare.

Un **ordin limită** de cumpărare fixează cât accepți cel mult pe unitate. La limita de 2 000 s-ar executa 4 ETH, iar pentru \(10-4=6\) ETH lipsesc vânzători la preț acceptabil. Un ordin care rămâne deschis poate aștepta fără să se execute vreodată.

### 4.3. Ce sumă poți scoate din piață?

Presupune, numai pentru acest calcul, că există în circulație un milion de unități și ultimul schimb s-a făcut la 2 000. Dacă evaluezi fiecare unitate la ultimul preț \(p\), înmulțești numărul de unități \(N\) cu acel preț. Obții **capitalizarea** \(C\).

\[
C=Np=1\,000\,000\cdot2\,000=2\,000\,000\,000\ \text{USDC}.
\]

Acum citește jumătatea de jos a registrului. Dacă Bogdan vinde 10 ETH, clienții din desen îi pot plăti în total

\[
\boxed{3\cdot1\,990+7\cdot1\,950=19\,620\ \text{USDC}}.
\]

După aceea desenul nu mai conține niciun cumpărător. Unde sunt miliardele? Ai înmulțit un preț observat cu toate unitățile existente. Niciun cumpărător nu s-a angajat să preia tot stocul la acel preț.

**Lichiditatea** descrie cât de ușor se poate schimba o cantitate fără să miști mult prețul. Ca să o judeci, ai nevoie de cantitățile de pe trepte, de distanțele dintre ele și de cât de repede reapar ofertele.

## 5. Cum poate un program să dea un preț fără lista de oferte?

### 5.1. Construiește regula dintr-un dreptunghi

Ana ajunge la un schimb descentralizat, prescurtat **DEX**. Aici un contract execută schimbul. În varianta noastră, Bogdan și alți participanți au depus împreună câte puțin din ambele monede. Au format un **rezervor de lichiditate**. Fiecare are dreptul la o fracțiune din rezervele care vor exista la retragere.

Programul care stabilește automat câte monede dă în schimb se numește **formator automat de piață**, prescurtat **AMM**. Folosim [modelul cu produs constant din Uniswap v2](https://blog.uniswap.org/whitepaper.pdf). Există și alte reguli. Scriem ETH pentru simplitate. Într-un asemenea contract, etherul poate fi reprezentat printr-un token convertibil în ether, numit WETH.

Notează cu \(x\) rezerva de ETH și cu \(y\) rezerva de USDC. Desenează un dreptunghi cu aceste laturi. Dacă Ana adaugă USDC, latura verticală crește. Cât trebuie scurtată cealaltă?

```text
 USDC                         USDC
   ▲                            ▲
   │                            │  ╭───────────╮
   │  ╭────────────────╮        │  │           │
   │  │                │        │  │           │
 y │  │      aria k    │    y+a │  │   aria k  │
   │  │                │        │  │           │
   └──┴────────────────┴─► ETH  └──┴───────────┴─► ETH
              x                         x−q
```

Vrei ca pe măsură ce dispar ETH fiecare unitate rămasă să fie mai scumpă și orice plată finită să lase ceva în rezervor. O alegere simplă este să micșorezi o rezervă de exact atâtea ori de câte ori o mărești pe cealaltă. Dacă factorul este \(t>0\), noile laturi sunt \(x/t\) și \(ty\). Înmulțește-le.

\[
\frac{x}{t}\cdot ty=xy.
\]

Iată de unde vine aria constantă. O notezi cu \(k\). Regula de proporționalitate inversă e o decizie de proiectare. Din ea decurge formula.

\[
\boxed{xy=k=100\cdot200\,000=20\,000\,000}.
\]

Ce s-ar strica la preț fix? După schimbul imaginat de Bogdan ar rămâne \(100-10=90\) ETH și \(200\,000+20\,000=220\,000\) USDC. Produsul ar fi \(90\cdot220\,000=19\,800\,000\). Dacă ai repeta schimbul la același preț, ai goli complet latura ETH.

### 5.2. Scoate necunoscuta din desen

Deocamdată ignoră comisionul. Intră \(a\) USDC și ies \(q\) ETH. Scrie aria după schimb, împarte la noua înălțime și apoi scade noua lățime din cea veche.

\[
(x-q)(y+a)=xy,\qquad x-q=\frac{xy}{y+a}.
\]

\[
q=x-\frac{xy}{y+a}
=\frac{x(y+a)-xy}{y+a}
=\boxed{\frac{xa}{y+a}}.
\]

Cum \(y\) e pozitiv, fracția \(a/(y+a)\) rămâne sub unu. Ana nu poate lua tot \(x\) cu o sumă finită. Cu suma întreagă și fără taxă ar obține

\[
q=\frac{100\cdot20\,000}{200\,000+20\,000}
\approx9{,}090909\ \text{ETH}.
\]

Dar de unde venea prețul inițial? Împarte plata la cantitatea primită și simplifică \(a\).

\[
\frac{a}{q}=\frac{a(y+a)}{xa}=\frac yx+\frac ax.
\]

Pentru o plată din ce în ce mai mică, ultimul termen se apropie de zero. Prețul pentru o cantitate infimă, înainte de comision, se numește **preț marginal**.

\[
\boxed{p=\frac yx=\frac{200\,000}{100}=2\,000\ \text{USDC/ETH}}.
\]

Acum vezi greșeala lui Bogdan. A folosit prețul primei fărâme de ETH pentru toate monedele.

### 5.3. Pune comisionul la loc

Din plata brută \(S\), fracția \(f=0{,}3/100=0{,}003\) rămâne în rezervor drept comision. Pentru calculul ieșirii se folosește doar diferența \(a\).

\[
Sf=20\,000\cdot0{,}003=60,\qquad
a=S-Sf=20\,000-60=19\,940.
\]

\[
\boxed{q=\frac{100\cdot19\,940}{200\,000+19\,940}
\approx9{,}066109\ \text{ETH}}.
\]

```text
 Ana dă 20 000 USDC
          │
          ├── 19 940 intră în calcul ──► Ana ia 9,066109 ETH
          │
          └──     60 rămân drept comision
```

În calcul ai folosit 219 940 USDC. În contul rezervorului au intrat toți cei 20 000. Pune alături cele două evidențe.

| Moment | ETH | USDC | Produs |
|---|---:|---:|---:|
| Înainte | 100 | 200 000 | 20 000 000 |
| Calculul ieșirii | 90,933891 | 219 940 | 20 000 000 |
| Sold efectiv după schimb | 90,933891 | 220 000 | 20 005 456,03 |

Poți demonstra diferența fără rotunjiri. La produsul folosit în calcul se adaugă un dreptunghi îngust cu lățimea \(x-q\) și înălțimea \(Sf\).

\[
(x-q)(y+S)=(x-q)(y+a)+(x-q)Sf=k+(x-q)Sf.
\]

De aceea produsul efectiv crește. Următorul schimb pornește de la soldurile efective. Un contract real mai rotunjește cantitățile la unități indivizibile.

### 5.4. Câte prețuri a văzut Ana?

| Întrebare | Calcul | USDC pentru un ETH |
|---|---|---:|
| De unde a pornit curba? | \(y/x\) | 2 000 |
| Cât a plătit Ana în medie, cu taxă? | \(S/q\) | 2 206,02 |
| De unde pornește curba următoare, înainte de taxă? | \((y+S)/(x-q)\) | 2 419,34 |

Raportează diferența dintre medie și pornire la prețul de pornire. Folosește valoarea nerotunjită a lui \(q\).

\[
\left(\frac{S/q}{2\,000}-1\right)\cdot100\%
\approx10{,}3009\%.
\]

Acum poți răspunde la întrebarea din titlu. Din cele \(10-9{,}066109=0{,}933891\) ETH care par să lipsească, efectul curbei este \(10-9{,}090909=0{,}909091\) ETH. Efectul suplimentar al comisionului este \(9{,}090909-9{,}066109=0{,}024800\) ETH.

Schimbarea provocată chiar de ordinul Anei se numește **impact asupra prețului**. Poți calcula acest impact înainte. Dacă între afișare și execuție se schimbă rezervele, apare și o abatere față de cantitatea calculată. Aceasta este accepțiunea mai îngustă a termenului *slippage* în multe interfețe.

Încearcă suma Anei, apoi micșoreaz-o și urmărește cum se apropie prețul mediu de cel inițial și ce diferență rămâne din comision.

[[DEMO:amm]]

## 6. Cine readuce prețurile aproape unul de altul?

### 6.1. Același ETH, prețuri diferite

Imaginează-ți o piață externă mult mai mare, unde prețul a rămas la 2 000. În rezervor, diferența marginală este acum \(2\,419{,}34-2\,000=419{,}34\) USDC pentru un ETH, înaintea costurilor.

```text
 Piața externă             Participant             Rezervor
      ETH ────────────────────► ETH ───────────────────►
     USDC ◄─────────────────── USDC ◄───────────────────
                                              x crește, y scade
```

Cine cumpără mai ieftin și vinde mai scump același activ face **arbitraj** dacă poate fixa diferența între cele două schimburi. În rezervor intră ETH și ies USDC. În raportul \(y/x\) scade numărătorul și crește numitorul. Ambele mișcări coboară prețul.

Diferența de 419,34 nu e un câștig sigur pentru o monedă întreagă. Fiecare schimb modifică rezervele. Mai există taxe, întârzieri și riscul să se execute doar o parte. Apropierea se poate opri când diferența rămasă nu mai acoperă costurile.

### 6.2. Ce pierde Bogdan dacă a pus monede în rezervor?

Rebobinează până la rezervele inițiale. Pentru această comparație izolăm efectul schimbării prețului. Scoatem toate comisioanele, presupunem că arbitrajul a egalat prețurile și comparăm întregul rezervor cu păstrarea exact acelorași monede. Pentru partea lui Bogdan ambele valori se înmulțesc cu aceeași fracțiune.

Presupune că prețul extern ajunge la \(p'=1\,280\). Cunoști și aria, și raportul dintre laturi. Cum afli laturile noi \(x'\) și \(y'\)?

\[
x'y'=k,\qquad \frac{y'}{x'}=p',\qquad y'=p'x'.
\]

Înlocuiește în prima ecuație. Obții \(p'(x')^2=k\). Cauți numărul pozitiv care, înmulțit cu el însuși, dă \(k/p'\). Acesta e sensul radicalului.

\[
x'=\sqrt{\frac{20\,000\,000}{1\,280}}=125,\qquad
y'=1\,280\cdot125=160\,000.
\]

| Unde au stat monedele? | ETH evaluați la noul preț | USDC | Total în USDC |
|---|---:|---:|---:|
| La deținători | \(100\cdot1\,280\) | 200 000 | 328 000 |
| În rezervor | \(125\cdot1\,280\) | 160 000 | 320 000 |

Rezervorul a acumulat tocmai moneda care s-a ieftinit. Diferența față de păstrare este de \(-8\,000\) USDC. Poartă numele de **pierdere impermanentă**. Măsoară diferența dintre două rezultate la același preț final. Ambele pot fi sub valoarea de pornire.

Poți demonstra că semnul diferenței nu depinde de direcția mișcării. Scrie \(r=p'/p\). Cum \(k=xy\) și \(p=y/x\), obții \(x'=x/\sqrt r\) și \(y'=y\sqrt r\). În rezervor cele două laturi valorează la fel, fiindcă \(p'x'=y'\). La păstrare, ETH valorează \(p'x=ry\).

\[
V_{\rm rezervor}=2y\sqrt r,\qquad V_{\rm păstrare}=y(1+r).
\]

Împarte prima valoare la a doua și scade unu ca să măsori abaterea relativă.

\[
\boxed{\frac{2\sqrt r}{1+r}-1
=\frac{2\sqrt r-1-r}{1+r}
=-\frac{(\sqrt r-1)^2}{1+r}}.
\]

Un pătrat este mereu pozitiv sau zero. Cu \(r=1\,280/2\,000=0{,}64\) și \(\sqrt r=0{,}8\), obții \(320\,000/328\,000-1\approx-2{,}4390\%\). Dacă prețul revine la cel inițial înainte de retragere, pătratul devine zero în model. Dacă Bogdan retrage acum, păstrează noul amestec de monede. În realitate, comisioanele pot acoperi o parte, tot sau chiar mai mult decât diferența.

## 7. Ce schimbă ordinea operațiunilor?

Revenim la schimbul Anei. Între trimitere și includerea într-un bloc, instrucțiunea ei poate fi vizibilă altora. Cine stabilește ordinea poate influența rezultatul. Valoarea suplimentară care se poate extrage prin includerea, excluderea sau reordonarea operațiunilor se numește **MEV**. [Documentația Ethereum](https://ethereum.org/developers/docs/mev/) descrie atât arbitrajul, cât și situația de mai jos.

```text
 Înainte      O cumpărare ridică prețul din rezervor.
     │
     ▼
 La mijloc    Ana primește mai puțini ETH decât arăta calculul.
     │
     ▼
 După         Autorul primei cumpărări revinde după schimbul Anei.
```

Această încadrare a schimbului se numește *sandwich*. Ana suportă o execuție mai proastă. Celălalt participant poate păstra o diferență după costuri.

Cum se poate limita paguba? Contractul poate verifica o cantitate minimă acceptată. Dacă abaterea maximă ipotetică este \(u=1\%\) din oferta \(q\), scazi din ofertă partea \(uq\).

\[
q_{\min}=q-uq=q(1-u)\approx9{,}066109\cdot0{,}99
\approx8{,}975448\ \text{ETH}.
\]

Sub prag, schimbul e anulat. Procesarea poate costa în continuare. O limită foarte largă permite un rezultat mult mai rău, iar una foarte strânsă poate respinge și o schimbare obișnuită. Un termen de expirare limitează folosirea unei cotații vechi. Trimiterea printr-un canal privat poate reduce expunerea publică, dar introduce dependența de operator. Niciuna dintre măsuri nu repară un preț inițial deja greșit.

## 8. Cum împrumuți fără ca programul să știe cine ești?

### 8.1. De unde vine prețul garanției?

Ana a primit aproximativ 9,066109 ETH. Din ei, 8 ETH vor rămâne blocați într-un contract ca **garanție**. Îi rămân liberi \(9{,}066109-8=1{,}066109\) ETH. Ceilalți participanți au depus USDC într-un fond din care contractul poate împrumuta.

Dacă Ana ar putea folosi chiar cotația de 2 419,34 pe care tocmai a mișcat-o, schimbul ei ar umfla pe loc valoarea recunoscută a garanției. Programul are nevoie de o măsurătoare independentă.

```text
 Piețe observate ──► colectare și verificare ──► preț publicat
                                                       │
                                                       ▼
 Depozite în USDC ──► contract de credit ◄────── ETH blocați
                             │
                             ▼
                       USDC la Ana
```

Un **oracol** aduce în contract o informație pe care programul nu o poate observa singur. Poate combina prețuri din mai multe piețe, elimina valori extreme și marca ora actualizării. O măsurătoare veche sau mai multe surse dependente de aceeași piață pot da un rezultat greșit. Vezi [cum funcționează oracolele](https://ethereum.org/developers/docs/oracles/).

Pentru exemplu, oracolul indică 2 000 USDC/ETH. Nu presupunem că rezervorul s-a întors exact la acel preț. Notăm cu \(g\) cantitatea blocată, cu \(P\) prețul oracolului și cu \(V\) valoarea garanției.

\[
V=gP=8\cdot2\,000=16\,000\ \text{USDC}.
\]

### 8.2. De ce există două praguri?

Un program nu poate merge după Ana dacă aceasta dispare. Prin urmare, îi împrumută mai puțin decât valoarea bunurilor blocate. Acesta e un **împrumut supragarantat**. Diferența lasă timp pentru recuperarea banilor dacă prețul scade.

Alegem o limită inițială de 70% din garanție și un prag de lichidare de 80%. Primul decide dacă se acordă creditul. Al doilea decide când poate fi luată garanția pentru a achita datoria. Sunt ipoteze didactice. [Exemplul tehnic Aave](https://insights.aave.com/faq) explică mecanismul factorului de sănătate.

\[
D_{\max}=0{,}70\cdot16\,000=11\,200,\qquad
\frac{D}{V}=\frac{9\,600}{16\,000}=60\%.
\]

Ana primește \(D=9\,600\) USDC. În același moment apare o datorie de exact aceeași mărime. Dacă numeri doar banii încasați, ai inventat un câștig.

### 8.3. Când ajunge garanția la limită?

La pragul ales, partea recunoscută din garanție este \(hV\), unde \(h=0{,}80\). Vrei să știi de câte ori acoperă ea datoria. Împarte la datorie. Obții **factorul de sănătate** \(H\).

\[
\boxed{H=\frac{hgP}{D}=\frac{0{,}80\cdot8\cdot2\,000}{9\,600}
=\frac{12\,800}{9\,600}\approx1{,}3333}.
\]

La \(H=1\) ai egalitate. Sub unu contractul permite lichidarea în modelul nostru. Pentru a afla prețul critic, înmulțește egalitatea cu \(D\) și împarte la \(hg\).

\[
hgP_*=D,\qquad \boxed{P_*=\frac{D}{hg}
=\frac{9\,600}{0{,}80\cdot8}=1\,500}.
\]

| Preț din oracol | Valoare garanție | Factor | Ce permite regula |
|---:|---:|---:|---|
| 2 000 | 16 000 | 1,3333 | Creditul rămâne deschis |
| 1 500 | 12 000 | 1 | Exact la limită |
| 1 440 | 11 520 | 0,96 | Lichidare |

Observă că și la 1 440 garanția încă valorează mai mult decât datoria. Tocmai această diferență face posibilă recuperarea înainte să apară un deficit.

### 8.4. Cine dă banii la lichidare?

Presupune că oracolul a coborât la 1 440 înainte să se acumuleze dobândă. **Lichidarea** permite unui participant să achite din datoria Anei și să primească în schimb din garanția ei. Îl numim lichidator. În machetă el achită jumătate din datorie și primește un bonus de 5% din plata sa.

```text
 Lichidator ───── 4 800 USDC ─────► fondul creditorilor
      ▲
      │
      └────────── 3,5 ETH ───────── garanția Anei
```

Plata \(B=9\,600/2=4\,800\) USDC dă dreptul la o valoare de \(4\,800\cdot1{,}05=5\,040\) USDC. Împarte la preț ca să treci din USDC în ETH.

\[
\boxed{g_{\rm cedat}=\frac{B(1+0{,}05)}P
=\frac{5\,040}{1\,440}=3{,}5\ \text{ETH}}.
\]

Din garanție rămân \(8-3{,}5=4{,}5\) ETH. Datoria scade la \(9\,600-4\,800=4\,800\) USDC. Repetă testul pe soldurile rămase.

\[
\boxed{H'=\frac{0{,}80\cdot4{,}5\cdot1\,440}{4\,800}=1{,}08}.
\]

Deși a pierdut garanție, Ana a ieșit deocamdată din zona de lichidare. Datoria a scăzut proporțional mai mult. Diferența de \(5\,040-4\,800=240\) USDC este costul bonusului pentru Ana. Dacă prețul cade prea repede sau nimeni nu preia garanția, fondul poate rămâne cu datorie nerecuperată.

### 8.5. Ce se schimbă dacă timpul trece?

Întoarce-te la creditul inițial, înainte de scădere. Presupune că trece un an cu dobândă simplă de 5%, fără rambursări. Dobânda este fracția \(i\) din suma inițială. O adaugi datoriei.

\[
I=Di=9\,600\cdot0{,}05=480,\qquad D'=D+I=10\,080.
\]

\[
P_*'=\frac{10\,080}{0{,}80\cdot8}=1\,575.
\]

Chiar dacă prețul stă pe loc, datoria care crește micșorează factorul de sănătate. În practică rata poate varia cu cererea de împrumuturi, iar dobânda se poate adăuga periodic la suma care produce dobândă.

### 8.6. Cum poate exista un împrumut fără garanție?

Imaginează-ți un calcul făcut în ciornă. Programul scrie împrumutul, execută operațiunile cerute și verifică restituirea sumei plus taxa înainte să accepte rezultatul final.

```text
 Împrumut ──► operațiuni ──► suma și taxa au revenit?
                                      │
                         ┌────────────┴────────────┐
                         ▼                         ▼
                        Da                         Nu
                 păstrezi efectele          anulezi efectele
```

Acesta e un **împrumut instantaneu**, în engleză *flash loan*. Toate operațiunile fac parte din aceeași tranzacție. Proprietatea „totul sau nimic” se numește **atomicitate**. Ea permite, de pildă, mutarea unei datorii între contracte fără un interval în care creditul instantaneu să rămână deschis. Costul procesării poate rămâne chiar dacă tranzacția eșuează. Vezi [specificația ERC-3156](https://eips.ethereum.org/EIPS/eip-3156).

## 9. Cum poate o scădere de 5% să consume jumătate dintr-o garanție?

### 9.1. Un contract care urmărește prețul

Bogdan se întoarce la prețul inițial de 2 000. Pe o foaie separată desenează un contract în care participanții își plătesc diferența dintre prețul de acum și cel de la început. Cel care câștigă la creștere are o poziție *long*. Cel care câștigă la scădere are o poziție *short*. Un **contract futures perpetuu** urmărește prețul unui activ fără o dată fixă de expirare.

```text
 Preț la intrare      2 000 ───────────────────●
                                               │
                                               │ scădere de 100
 Preț ulterior        1 900 ───────────────────●

 Long pierde 100 USDC ─────────────► Short câștigă 100 USDC
```

Pentru o cantitate de referință \(Q\), variația valorii e diferența dintre \(QP\) acum și \(QP_0\) la intrare. Pentru long rezultă \(Q(P-P_0)\), iar pentru short semnul se inversează. Contractul poate produce această diferență chiar dacă nimeni nu livrează moneda.

Ca să poată acoperi pierderi, participantul depune o garanție numită **marjă** \(M\). Raportul dintre valoarea urmărită și marjă se numește **levier** \(L\). Din \(L=QP_0/M\) rezultă \(M=QP_0/L\).

Pentru echivalentul unui ETH și \(L=10\), marja este \(2\,000/10=200\) USDC. Când prețul scade la 1 900, diferența este de \(-100\) USDC. Împarte aceeași pierdere la cele două baze.

\[
\frac{-100}{2\,000}=-5\%,\qquad
\boxed{\frac{-100}{200}=-50\%}.
\]

Levierul multiplică efectul procentual asupra marjei. În acest exemplu, scăderea de 5% a consumat jumătate din suma depusă.

### 9.2. De ce se închide contractul înainte să dispară toată marja?

Ca să rămână o rezervă pentru închidere, modelul cere permanent o fracțiune \(mm\) din valoarea curentă. Alegem \(mm=0{,}5\%=0{,}005\). Aceasta este **rata marjei de menținere**.

La limită, marja inițială plus rezultatul contractului egalează minimul cerut. Pentru long, cu \(Q>0\), scrie egalitatea și împarte fiecare termen la \(Q\).

\[
\frac{QP_0}{L}+Q(P-P_0)=mm\cdot QP,
\qquad \frac{P_0}{L}+P-P_0=mm\cdot P.
\]

Mută termenii care conțin \(P\) în stânga. Scoate factorii comuni.

\[
P(1-mm)=P_0(1-1/L),\qquad
\boxed{P=\frac{P_0(1-1/L)}{1-mm}}.
\]

La levier 10, limita este \(2\,000\cdot(1-1/10)/(1-0{,}005)\approx1\,809{,}05\) USDC/ETH.

| Levier | Preț la limita de lichidare în model |
|---:|---:|
| 2 | 1 005,03 |
| 5 | 1 608,04 |
| 10 | 1 809,05 |
| 20 | 1 909,55 |

**Formula e simplificată.** Marja aparține numai acestei poziții. Excludem taxele, plățile periodice și alte garanții. În practică, evaluarea riscului poate folosi un preț de referință calculat separat, iar prețul efectiv de închidere poate fi diferit. La creditul Anei verificai acoperirea unei datorii. Aici verifici cât din marjă a supraviețuit variației contractului.

Păstrează intrarea la 2 000 și marja de menținere la 0,5%, apoi urmărește cum se apropie linia lichidării de intrare când crește levierul.

[[DEMO:levier]]

### 9.3. Ce ține contractul aproape de piața cu livrare?

Fără scadență, participanții nu au o zi în care contractul trebuie încheiat la prețul activului. Un mecanism numit *funding* introduce plăți periodice între cele două părți. În [convenția descrisă de dYdX](https://help.dydx.trade/en/articles/166992-default-funding-rates-on-dydx), când rata e pozitivă, partea long plătește părții short. La rată negativă sensul se inversează.

Dacă prețul contractului e prea sus, o plată suportată de long face mai costisitoare menținerea acelei poziții. Schimbarea cererii poate reduce diferența. Nu există o egalitate garantată la fiecare moment.

Pentru o singură perioadă ipotetică, fie \(F=0{,}01\%\) rata și \(QP=2\,000\) USDC valoarea de referință. Aplici procentul întregii valori urmărite.

\[
\text{plată}=QP\cdot F=2\,000\cdot0{,}0001=0{,}20\ \text{USDC}.
\]

Chiar la preț constant, plățile repetate schimbă marja disponibilă. De aceea le-am exclus explicit din tabel.

## 10. Când cineva primește un randament, cine plătește?

### 10.1. Urmărește cei 480 USDC

Revino la anul în care Ana a plătit dobândă. Presupune că Bogdan este singurul deponent, cu 20 000 USDC. Fondul a împrumutat Anei numai 9 600 din ei. Pentru simplitate, acesta e tot creditul acordat în acel an. Din dobânda încasată contractul păstrează 48 USDC într-o rezervă.

```text
 Dobânda Anei, 480 USDC ──┬──►  48 USDC la rezervă
                          └──► 432 USDC la Bogdan
```

**Randamentul**, în engleză *yield*, raportează venitul la capitalul care l-a produs, pe o perioadă precizată. Bogdan a pus la dispoziție întreaga sumă, inclusiv partea rămasă nefolosită.

\[
\boxed{Y=\frac{480-48}{20\,000}=\frac{432}{20\,000}=2{,}16\%}.
\]

De aceea 5% plătit de debitor poate coexista cu 2,16% primit de deponent. Dacă Ana nu plătește și garanția nu ajunge, dobânda trecută în cont poate să nu devină o încasare.

### 10.2. Ce primești pentru participarea la rețea?

Pe o rețea care cere validatorilor să pună capital în joc, blocarea lui pentru a participa la confirmarea operațiunilor se numește **staking**. Protocolul poate emite monede pentru activitatea corectă, iar utilizatorii pot plăti taxe. Absența poate aduce penalizări. Pentru încălcări grave, protocolul poate confisca o parte din garanție, proces numit *slashing*.

În **liquid staking**, un program grupează depuneri și emite o dovadă transferabilă a dreptului asupra activelor puse în joc. Recompensele pot mări soldul dovezii sau cantitatea de ETH care îi corespunde. Dacă ai număra și dovada și întreaga depunere ca averi independente, ai număra aceeași valoare de două ori. Prețul dovezii poate scădea când răscumpărarea întârzie. Vezi [explicația Ethereum despre staking în comun](https://ethereum.org/staking/pools/).

În **restaking**, aceeași miză economică susține și angajamente pentru alte servicii. Fiecare serviciu poate oferi venituri și poate impune condiții suplimentare de penalizare. O singură pierdere poate afecta mai multe promisiuni. [Documentul EigenLayer](https://docs.eigencloud.xyz/assets/files/EigenLayer_WhitePaper-88c47923ca0319870c611decd6e562ad.pdf) analizează riscul reutilizării aceleiași garanții.

```text
 ETH blocați ──► validarea rețelei ──► recompense sau penalizări
      │
      ├────────► dovadă transferabilă a depunerii
      │
      └────────► alte servicii ──────► alte condiții de pierdere
```

### 10.3. Ce se întâmplă dacă plata vine din emisiune?

Presupune că Bogdan are 100 din 1 000 de unități. Programul mărește toate soldurile în aceeași proporție. Bogdan ajunge la 110 din 1 100.

\[
\frac{100}{1\,000}=10\%,\qquad \frac{110}{1\,100}=10\%.
\]

Are mai multe unități și aceeași parte din total. Din aceste date nu poți deduce câți lei va primi. Dacă numai unii primesc unitățile noi, partea celorlalți scade. Fenomenul se numește **diluare**.

| Venit afișat | Cine îl finanțează? | Ce îl poate reduce? |
|---|---|---|
| Comision din rezervor | Cei care schimbă, inclusiv Ana | Volum mic sau pierdere față de păstrare |
| Dobândă | Debitorii | Capital nefolosit și datorii nerecuperate |
| Recompensă de validare | Emisiunea rețelei și unele taxe | Diluare, penalizări și costuri |
| Subvenție temporară | Bugetul proiectului | Epuizarea bugetului |

Acoperă procentul dintr-o promisiune și încearcă să desenezi săgeata banilor. Ce activitate produce încasarea? Dacă mâine nu mai intră niciun participant, ce venit rămâne? Când singura sursă identificabilă pentru plățile vechi sunt depunerile noi, promisiunea depinde de continuarea intrărilor. Vezi și [partea despre înșelătorii și protecție](scam.html).

## 11. Cine poate schimba regulile?

### 11.1. De la o propunere la o modificare

Alegerea pragului de 80% a decis când Ana putea pierde din garanție. Cine poate schimba acel număr? Ansamblul regulilor prin care se iau și se aplică deciziile se numește **guvernanță**.

O **organizație autonomă descentralizată**, prescurtat **DAO**, folosește programe pentru o parte din deciziile comune și administrarea resurselor. Drepturile de vot pot depinde de tokenuri și pot fi delegate altcuiva. Unele decizii cer un minim de participare, numit *cvorum*. [Exemple de organizare și vot](https://ethereum.org/dao/).

```text
 Propunere ──► vot ──► cvorum și majoritate?
                              │
                              ▼
                 perioadă de așteptare
                              │
                              ▼
                  aplicarea regulii noi
```

Desenul arată o variantă posibilă. Uneori rezultatul votului trebuie aplicat de un grup de semnatari. Dacă un grup mic controlează suficiente voturi sau o cheie de urgență, el poate avea ultimul cuvânt. La datorie și preț constante, o scădere a lui \(h\) micșorează imediat \(H=hgP/D\), dacă regula se aplică și creditelor existente.

### 11.2. Ce deții când se schimbă ambalajul?

Imaginează-ți că Bogdan vede același preț pe ecranul unei burse și într-un registru public. Ca să afli ce poate cere înapoi, trebuie să identifici dreptul pe care îl are.

| Instrument | Ce reprezintă | De cine depinde dreptul |
|---|---|---|
| Fond tranzacționat la bursă, prescurtat ETF | O unitate dintr-un fond al cărui portofoliu poate urmări un preț | Administrator, custode și regulile fondului |
| Activ din lumea reală reprezentat prin token, prescurtat RWA | De exemplu, un drept la o plată dintr-o obligațiune, adică dintr-un împrumut acordat unui emitent | Emitent, acte juridice și legătura dintre registru și bun |
| Monedă digitală a băncii centrale, prescurtat CBDC | O formă digitală de bani emisă de banca centrală | Banca centrală emitentă |

O unitate de fond se poate tranzacționa la bursă fără ca deținătorul să primească o cheie pentru monedele păstrate de custode. Există și alte produse tranzacționate la bursă, numite generic ETP. Unele urmăresc direct activul, altele folosesc contracte. Forma juridică diferă. Vezi [definiția ETF](https://www.investor.gov/introduction-investing/investing-basics/glossary/exchange-traded-fund-etf) și [explicația SEC despre produsele pe bitcoin și ether](https://www.investor.gov/introduction-investing/general-resources/news-alerts/alerts-bulletins/investor-bulletins/ETPBulletinSeptember2024).

Pentru un bun din afara rețelei, programul poate muta tokenul, dar un tribunal sau un registru oficial poate fi necesar pentru a face dreptul efectiv. [Banca Reglementelor Internaționale descrie această legătură](https://www.bis.org/publications/bulletin-72-tokenisation-continuum). Pentru o CBDC, întrebarea decisivă e cine datorează banii. [BCE explică această deosebire prin proiectul euro digital](https://www.ecb.europa.eu/euro/digital_euro/faqs/html/ecb.faq_digital_euro.en.html). Exemplul descrie conceptul, fără a presupune o dată de lansare.

## 12. Cum trece o pierdere de la o firmă la alta?

### 12.1. FTX în 2022

Pe o foaie, scrie la Ana „am de primit”. Pe foaia firmei scrie aceeași sumă la „am de dat”. Dacă firma nu plătește, Ana trebuie să corecteze valoarea pe care o credea disponibilă. Înlocuiește acum numele Anei cu numele altei firme care are propriii clienți. Ai obținut **contagiunea**.

```text
 Clienți ──► FTX ──► Alameda
              ▲          │
              │          ▼
              │     active greu de vândut
              │
          BlockFi ◄── cereri de retragere de la propriii clienți
```

Săgețile spre FTX arată fonduri încredințate platformei. Urmărește în sens invers ce se întâmplă când banii sunt ceruți înapoi.

1. **Banii au plecat din locul în care clienții îi credeau disponibili.** FTX era o platformă centralizată. Fonduri ale clienților au fost direcționate către firma de tranzacționare afiliată Alameda Research. [Departamentul de Justiție al SUA descrie frauda stabilită în proces](https://www.justice.gov/usao-sdny/pr/samuel-bankman-fried-sentenced-25-years-prison).
2. **O parte din garanții depindea de încrederea în același grup.** FTT era tokenul emis de FTX. Potrivit [acuzațiilor formulate de SEC](https://www.sec.gov/newsroom/press-releases/2022-234), susținerea artificială a prețului FTT umfla valoarea garanțiilor Alameda. Amintește-ți registrul de ordine. Evaluarea întregului stoc la ultima tranzacție nu îți spune cât vei încasa la vânzare.
3. **Clienții au cerut retrageri în același timp.** În noiembrie 2022 nu au existat suficiente fonduri disponibile pentru toate cererile. [Documentele dosarului penal](https://www.justice.gov/criminal-fraud/file/1593626/dl#page=24) descriu criza retragerilor. [Analiza publicată de BRI](https://www.bis.org/speeches/20221207-crypto-dominos-bursting-crypto-bubbles-and-destiny-digital-finance) consemnează falimentul grupului.
4. **Problema a trecut la creditori.** BlockFi avea active la FTX și depindea și de finanțarea promisă de aceasta. Propriii clienți cereau retrageri. [O raportare publicată la SEC descrie expunerea](https://www.sec.gov/Archives/edgar/data/1819989/000095017024025442/cifr-20231231.htm). La 28 noiembrie 2022, [BlockFi a cerut protecția instanței în procedura de faliment](https://restructuring.ra.kroll.com/BlockFi/).

### 12.2. Două întrebări diferite despre aceeași firmă

**Lichiditatea firmei** răspunde la „poate plăti astăzi?”. **Solvabilitatea** răspunde la „dacă evaluăm realist toate activele, acoperă toate datoriile?”. O firmă poate avea o creanță bună care se încasează târziu. Poate avea și o creanță din care nu va mai recupera suficient.

Când mai multe firme vând aceleași active ca să facă rost de numerar, ofertele bune se consumă. Scăderea prețului micșorează garanțiile altora, iar lichidările pot aduce și mai multe vânzări. Acesta e un al doilea canal de contagiune, posibil chiar între firme care nu și-au împrumutat direct bani.

## 13. Ce reguli se aplică în Uniunea Europeană și în România?

Repere pentru **23 decembrie 2026**, la nivelul principiilor din actele oficiale citate. Situația unui contribuabil depinde de natura operațiunii și de legea aplicabilă la data ei.

În Uniunea Europeană, regulamentul privind piețele criptoactivelor, prescurtat **MiCA**, stabilește pentru activitățile din domeniul său cerințe privind informarea, emiterea, autorizarea furnizorilor de servicii și protecția clienților. Normele pentru tokenurile raportate la active și tokenurile de monedă electronică se aplică din 30 iunie 2024. Aplicarea generală a început la 30 decembrie 2024. Vezi [sinteza oficială EUR-Lex](https://eur-lex.europa.eu/legal-content/RO/LSU/?uri=oj%3AJOL_2023_150_R_0002) și [regulamentul, inclusiv domeniul de aplicare și articolul 149](https://eur-lex.europa.eu/eli/reg/2023/1114/oj/ron).

O autorizație nu garantează prețul sau recuperarea banilor. Unele instrumente financiare intră sub alte acte europene. Pentru servicii contează existența unui intermediar și activitatea efectivă, chiar dacă interfața poartă eticheta DeFi.

În România, pentru persoanele fizice, regula generală privind transferul de monedă virtuală pornește de la **câștigul pozitiv**. Din prețul de vânzare scazi prețul de achiziție și costurile directe aferente. Suma care intră în contul bancar, luată singură, nu îți spune câștigul. Legea prevede declararea prin Declarația unică și condiții pentru câștigurile mici. Vezi [Legea nr. 239/2025, articolul XII, punctele 13 și 14](https://static.anaf.ro/static/10/Anaf/legislatie/L_239_2025.pdf#page=21) și [aplicarea pentru câștigurile obținute de la 1 ianuarie 2026](https://static.anaf.ro/static/10/Anaf/legislatie/L_239_2025.pdf#page=35).

Din calculele în USDC nu rezultă automat o obligație fiscală în lei. Pentru dobânzi, recompense sau lichidări trebuie stabilită separat încadrarea operațiunii. Nu presupunem că toate au tratamentul unei vânzări obișnuite.

## 14. Refă drumul Anei fără să schimbi foaia

### 14.1. Exemplul cap la cap

După conversia bancară, Ana are 20 000 USDC și îi transferă într-o adresă pe care o controlează. Alege schimbul în rezervor. Ofertele din registrul central au servit doar la comparație. Programul păstrează 60 USDC drept comision și calculează ieșirea cu 19 940. Ana primește aproximativ 9,066109 ETH.

Blochează 8 ETH. Oracolul îi evaluează la 16 000 USDC. Fondul îi transferă 9 600 USDC și înscrie simultan datoria. Urmărim ramura în care prețul scade înainte de acumularea dobânzii. La 1 440 USDC/ETH, lichidatorul achită 4 800 USDC și ia 3,5 ETH.

```text
 Bancă ──► platformă ──► Ana are 20 000 USDC
                                  │
                                  ▼
                Rezervor cu 100 ETH și 200 000 USDC
                  19 940 pentru calcul + 60 comision
                                  │
              ┌───────────────────┴────────────────────┐
              ▼                                        ▼
 Rezervor după schimb                         Ana primește
 90,933891 ETH și 220 000 USDC                9,066109 ETH
                                                       │
                                    ┌──────────────────┴──────┐
                                    ▼                         ▼
                            8 ETH garanție           1,066109 ETH liberi
                                    │
 Oracol 2 000 ──► valoare 16 000 ──► datorie 9 600 USDC
                                    │
 Oracol 1 440 ──► factor 0,96 ─────► lichidare parțială
                                    │
                                    ▼
                      4,5 ETH blocați și 4 800 USDC datorie
                             factor nou 1,08
```

Verifică ultimul rând cu degetul pe desen. Unde sunt monedele primite la schimb?

\[
\boxed{1{,}066109+4{,}5+3{,}5=9{,}066109\ \text{ETH}}.
\]

Unde e datoria inițială? Jumătate a fost stinsă de lichidator și jumătate rămâne de plată. Cei 9 600 USDC încasați inițial sunt încă la Ana dacă nu i-a cheltuit. Lichidatorul a plătit din banii lui, primind în schimb o parte din garanția Anei. Ca să elibereze restul garanției, Ana mai are de stins datoria rămasă și orice dobândă acumulată ulterior.

### 14.2. Formulele pe aceeași pagină

| Întrebare | Relație |
|---|---|
| Cum verifici perechea de solduri? | \(R=H(A\Vert B)\) |
| Ce distanță separă ofertele? | \(s=a-b\) |
| Care e prețul mediu? | \(\bar p=\sum_i q_i p_i/\sum_i q_i\) |
| Care e abaterea relativă față de reperul \(p\)? | \((\bar p-p)/p\) |
| Cum evaluezi cantitatea în circulație? | \(C=Np\) |
| Ce conservă schimbul fără taxă? | \(k=xy=(x-q)(y+a)\) |
| Care e prețul marginal? | \(p=y/x\) |
| Ce intră în calcul și ce iese? | \(a=S(1-f),\quad q=xa/(y+a)\) |
| Ce rămâne în rezervor? | \(x'=x-q,\quad y'=y+S,\quad k'=k+(x-q)Sf\) |
| Ce cantitate minimă acceptă contractul? | \(q_{\min}=q(1-u)\) |
| Cum refaci rezervele fără taxe? | \(x'=\sqrt{k/p'},\quad y'=p'x'\) |
| Care e diferența relativă față de păstrare? | \(r=p'/p,\quad 2\sqrt r/(1+r)-1\) |
| Cât valorează garanția și cât se poate împrumuta inițial? | \(V=gP,\quad D_{\max}=0{,}70V\) în exemplu |
| Ce fracțiune e împrumutată? | \(D/V\) |
| Când ajunge creditul la limită? | \(H=hgP/D,\quad P_*=D/(hg)\) |
| Câtă garanție ia lichidatorul la bonusul \(b\)? | \(g_{\rm cedat}=B(1+b)/P\) |
| Ce rămâne după lichidare? | \(D'=D-B,\quad g'=g-g_{\rm cedat}\) |
| Cum crește datoria cu dobândă simplă pe o perioadă? | \(I=Di,\quad D'=D+I\) |
| Ce rezultat are contractul long? | \(Q(P-P_0)\) |
| Cum se leagă levierul și marja? | \(L=QP_0/M,\quad M=QP_0/L\) |
| Unde e limita simplificată pentru long? | \(P=P_0(1-1/L)/(1-mm)\) |
| Cât se transferă periodic, cu semn? | \(QP F\) |
| Ce randament a primit deponentul? | \(Y=\text{venit net}/\text{capital depus}\) |

### 14.3. Verifică socotelile

Rulează `python3 verifica_piata.py` din directorul materialului. Scriptul folosește doar biblioteca standard Python. Reface separat comparațiile, ca să nu adauge dobânda din scenariul anual la lichidarea imediată.

[[SCRIPT:verifica_piata.py]]

## 15. Ce să-ți amintești când închizi caietul

Imaginează-ți că Bogdan vede la piață o etichetă cu prețul merelor. Îi cere vânzătorului toate lăzile la prețul de pe etichetă. Vânzătorul arată spre lada din față. Doar aceea avea prețul citit de Bogdan. Pentru restul trebuie să se uite și la celelalte etichete.

În registrul de ordine poți vedea lăzile pe rând. În rezervor, programul rescrie eticheta pe măsură ce iei mere. Iar dacă lași merele garanție pentru un împrumut, creditorul se întreabă cât ar putea încasa pe ele înainte să se strice.

Acum acoperă din nou ultimul rând de pe ecranul Anei. Înainte să împarți 20 000 la 2 000, pune întrebarea care i-a lipsit lui Bogdan. **Pentru ce cantitate e valabil prețul pe care îl văd?**
