# Altcoinuri și contracte inteligente, de la mesajul Anei la soldul lui Bogdan

## 1. Cui i-a scris Ana?

Pe ecranul Anei scrie „Trimite 2 jetoane lui Bogdan”. Bogdan avea deja un jeton. Acum vede 3. Deschizi mesajul semnat de Ana. La destinatar găsești o adresă străină. La suma de bani trimisă scrie **zero**.

Ai greșit mesajul?

Imaginează-ți o bibliotecă. Ana îi scrie bibliotecarei „Trece două dintre împrumuturile mele pe fișa lui Bogdan”. Cui i-a trimis cererea? Pe fișa cui apar cărțile?

Pe rețeaua numită Ethereum, bibliotecara din exemplu e un program. Îl numim **contract inteligent**. Are o adresă la care îi poți scrie și un loc în care păstrează datele între două cereri. Jetoanele din tabelul lui se numesc **tokenuri**. Moneda în care plătești calculul se numește ether, prescurtat ETH.

**Cum poate Bogdan să verifice că programul i-a adăugat exact 2 jetoane, că Ana a plătit calculul și că rezultatul va rămâne în registru?**

```text
               Ana semnează cererea
                        │
                        ▼
             Este rândul acestei cereri?
                        │
                        ▼
              Programul citește tabelul
                        │
              ┌─────────┴─────────┐
              ▼                   ▼
        Scade de la Ana     Adună la Bogdan
              │                   │
              └─────────┬─────────┘
                        ▼
             Se plătește calculul în ETH
                        │
                        ▼
           Alte calculatoare refac operațiile
                        │
                        ▼
            Rețeaua confirmă istoria comună
```

Vom folosi un registru inventat. Alegem soldurile, prețurile, consumul și greutatea voturilor ca să poți calcula cu creionul. Când schimbăm rețeaua sau o regulă, facem o copie a foii. La întoarcere, pe foaia originală ai tot o singură plată.

## 2. Când ai nevoie de o rețea nouă?

### 2.1. Cine ține tabelul?

Un **registru** este un istoric ordonat al operațiilor. O pagină se numește **bloc**. Un calculator care verifică regulile registrului se numește **nod**. Mai multe noduri care schimbă între ele pagini formează o rețea. Vezi [partea despre rețea](retea.html) pentru drumul mesajului.

În sens larg, **altcoin** înseamnă o criptomonedă alternativă la Bitcoin. Uneori lumea include aici și tokenurile. Ca să înțelegi mecanismul, întreabă cine ține evidența unităților.

| Întrebare | Monedă nativă | Token pe o rețea existentă |
|---|---|---|
| Unde sunt scrise regulile soldului? | În regulile de bază ale rețelei | În exemplul nostru, în programul din registru |
| Ce exemple ai? | LTC pe Litecoin, ETH pe Ethereum, SOL pe Solana | Jetoanele Anei pe Ethereum |
| Cine stabilește ordinea? | Participanții rețelei proprii | Participanții rețelei gazdă |
| Ce plătește Ana pe Ethereum? | Comision în ETH | Tot ETH, chiar dacă mută jetoane |

Dacă două programe își numesc jetonul „BILET”, ai două tabele. Caută rețeaua și adresa programului. Numele de pe ecran nu identifică tabelul.

### 2.2. Ce obții când copiezi codul?

Deschizi codul public al unui registru, păstrezi regulile care îți convin și schimbi, de pildă, ritmul paginilor, recompensa pentru o pagină și semnul după care calculatoarele recunosc mesajele propriei rețele. Pentru un lanț nou, independent, alegi și o primă pagină comună, **blocul de geneză**. În program fixezi amprenta ei, adică un rezumat calculat din conținut. Așa poți verifica de unde începe istoria.

```text
       Aceeași bază de cod
                │
       ┌────────┴────────┐
       ▼                 ▼
    Geneza A          Geneza B
       │                 │
       ▼                 ▼
    Pagina A          Pagina B
```

Într-un sistem cu **dovadă a muncii**, calculatoarele numite mineri încearcă repetat să obțină o amprentă suficient de mică. Dificultatea se ajustează pentru a urmări un interval mediu. Găsești calculul în [matematica Bitcoin](crypto.html).

| Parametru din codul rețelei principale | Minute urmărite | Secunde, înmulțind cu 60 |
|---|---:|---:|
| [Litecoin, `nPowTargetSpacing`](https://github.com/litecoin-project/litecoin/blob/master/src/chainparams.cpp) | 2,5 | \(2{,}5\cdot60=150\) |
| [Dogecoin, același câmp](https://github.com/dogecoin/dogecoin/blob/master/src/chainparams.cpp) | 1 | \(1\cdot60=60\) |

Un bloc poate veni mai devreme sau mai târziu. Mai mult, lanțuri distincte pot folosi aceeași muncă. Litecoin și Dogecoin folosesc același algoritm de muncă, numit Scrypt. În [minarea combinată descrisă de Dogecoin](https://dogecoin.com/dogepedia/articles/what-is-a-miner/), o dovadă de muncă poate contribui și la securitatea altui lanț. Paginile și soldurile rămân separate.

### 2.3. Ce nu se copiază?

Puterea de calcul a minerilor. Măsoar-o în încercări pe secundă, în aceleași unități pentru toți. Dacă un participant aduce \(a\), iar ceilalți împreună \(h\), totalul e \(a+h\). Partea lui din încercări e propria contribuție împărțită la total.

\[
q=\frac{a}{a+h},\qquad
\frac{6}{6+4}=\frac6{10}=60\%,\qquad
\frac{6}{6+94}=\frac6{100}=6\%.
\]

Pe prima foaie, același participant produce în medie mai multă muncă decât restul la un loc. Într-un lanț care alege istoria validă cu cea mai multă muncă, poate ajunge să înlocuiască pagini recente și să anuleze o plată proprie. Tot are nevoie de semnătura Anei pentru a cheltui în numele ei. Contează munca disponibilă pentru acel algoritm, inclusiv cea partajată, nu câte persoane au descărcat programul.

## 3. Ce vede calculatorul înainte de plată?

### 3.1. De la chitanțe la conturi

În Bitcoin cauți o plată veche rămasă întreagă la dispoziția ta. Acea linie se numește **ieșire necheltuită**, prescurtat UTXO în engleză. O consumi întreagă și primești restul într-o ieșire nouă.

Pe Ethereum poți întreba direct „Câți ETH are această adresă?”. Ai un **cont**. Totalitatea datelor la un anumit pas se numește **stare**. Imaginează-ți că oprești filmul imediat înainte de cererea Anei.

```text
 Registrul Ethereum
 │
 ├── Contul Anei       0,01 ETH     următorul număr 7
 │
 ├── Contul lui Bogdan
 │
 └── Contul programului BILET
     ├── instrucțiuni
     └── tabel păstrat între apeluri
         ├── Ana       5
         └── Bogdan    1
```

Pentru acest exercițiu luăm un cont obișnuit al Anei, fără cod delegat. Numărul de ordine al următoarei operații, **nonce-ul contului**, este 7. Programul are propriul spațiu de stocare. Dacă întrebi numai contul Anei câți ETH are, nu găsești acolo cele 5 bilete. [Structura conturilor Ethereum](https://ethereum.org/en/developers/docs/accounts/)

### 3.2. Ce autorizează semnătura?

O cerere semnată care poate schimba registrul se numește **tranzacție**. Semnătura le permite celorlalți să verifice autorul și conținutul. Pentru mecanism vezi [partea despre Bitcoin](crypto.html). Tradu câmpurile [tranzacției Ethereum](https://ethereum.org/en/developers/docs/transactions/) în întrebări.

| Întrebare | Ce semnează Ana |
|---|---|
| Pe care rețea? | Identificatorul rețelei Ethereum alese |
| Când îi vine rândul? | `nonce = 7` |
| La ce adresă rulează codul? | `to = BILET`, prescurtare pentru adresa contractului |
| Câți ETH trimite direct acolo? | `value = 0` |
| Ce îi cere programului? | `data = transfer(Bogdan, 2)`, aici în formă citibilă |
| Cât calcul și la ce preț acceptă? | Limitele pe care le vom calcula la comision |

În mesajul real, datele sunt octeți. Începutul identifică funcția, adică operația cerută, iar restul îi dă argumentele, aici adresa lui Bogdan și cantitatea. Schimbă adresa din date și semnătura veche nu mai corespunde.

Când tranzacția intră valid în bloc, contorul avansează cu un loc. Dacă \(n\) era numărul cerut înainte, după includere ai \(n'=n+1=7+1=8\). O copie cu 7 nu mai poate ocupa locul următor. Două cereri diferite cu 7 pot circula simultan, dar numai una poate ocupa acel loc în aceeași istorie.

## 4. Cum muți exact două bilete?

### 4.1. Începe cu o verificare pe care o poți face singur

Pune degetul pe cele 5 bilete ale Anei. Acoperă 2. Rămân 3. Mută cele acoperite lângă biletul lui Bogdan. Ai acum tot 3.

```text
 Ana        ● ● ●  ○ ○ ─────────┐
                                │
 Bogdan     ● ◄─────────────────┘

 După       ● ● ●           ● ○ ○
            Ana             Bogdan
```

Scrie \(A\) și \(B\) pentru soldurile de dinainte, \(x\) pentru cantitatea mutată și un semn prim pentru soldurile noi. Ce a rămas la Ana împreună cu ce a dat trebuie să refacă soldul inițial. Deci \(A'+x=A\). Scazi \(x\) din ambele părți. La Bogdan adaugi aceeași cantitate.

\[
\boxed{A'=A-x=5-2=3},\qquad \boxed{B'=B+x=1+2=3}.
\]

Adună coloanele. Termenii cu \(x\) se anulează.

\[
A'+B'=A-x+B+x=A+B=5+1=3+3=6.
\]

Ai găsit o proprietate care trebuie să rămână adevărată la orice transfer simplu. Se numește **invariant**. Dacă scrii numai în dreptul lui Bogdan, creezi bilete. Dacă ceri 6 de la Ana, condiția \(x\le A\) cade înainte de prima modificare.

### 4.2. Citește contractul ca pe o rețetă

Iată un program didactic în Solidity, un limbaj pentru contracte Ethereum. Presupunem că la creare primește adrese distincte, valide. Un bilet este indivizibil. Programul ilustrează transferul, fără toate funcțiile unui standard public.

```solidity
contract Bilet {
    mapping(address => uint256) public sold;
    constructor(address ana, address bogdan) {
        sold[ana] = 5;
        sold[bogdan] = 1;
    }
    function transfer(address catre, uint256 x) external returns (bool) {
        require(catre != address(0));
        require(sold[msg.sender] >= x);
        sold[msg.sender] -= x;
        sold[catre] += x;
        return true;
    }
}
```

| Linie | Ce faci cu ea |
|---|---|
| `contract Bilet` | Dai un nume programului. Acoladele delimitează fiecare grup de instrucțiuni. |
| `mapping… sold` | Asociezi fiecărei adrese un întreg fără semn, deci nenegativ. `uint256` indică lățimea în biți. O adresă nescrisă are implicit zero. `public` permite citirea printr-o funcție generată automat. |
| `constructor…` | Rulezi grupul următor o singură dată, la creare. |
| `sold[ana] = 5` | Deschizi fișa Anei cu 5. |
| `sold[bogdan] = 1` | Deschizi fișa lui Bogdan cu 1. |
| `function transfer…` | Expui o operație apelabilă din exterior. Primește destinația și cantitatea, răspunde cu adevărat sau fals. |
| `require(catre…` | Oprești apelul dacă destinația e adresa nulă, rezervată prin convenție. |
| `require(sold…` | Verifici soldul apelantului imediat, `msg.sender`. Aici Ana a apelat direct. |
| `-= x` | Citești 5, scazi 2, scrii 3. |
| `+= x` | Citești 1, aduni 2, scrii 3. |
| `return true` | Anunți apelantul că ai terminat cu succes. |

Încearcă mental să trimiți Anei propriile bilete. A doua citire găsește fișa deja micșorată. Adăugarea reface soldul. Formulele cu două coloane separate presupuneau adrese diferite.

### 4.3. Cine execută programul?

Un traducător numit **compilator** transformă programul în instrucțiuni elementare. Regulile calculatorului imaginar care le execută formează **mașina virtuală Ethereum**, sau EVM. Fiecare nod care verifică execuția pornește din aceeași stare și trebuie să obțină același rezultat.

O **stivă** seamănă cu un teanc de farfurii. Pui și iei de deasupra. În tabel, vârful e în dreapta. Izolăm aritmetica, înlocuind citirile cu valorile lor. `PUSH1` pune pe stivă un număr mic, `SUB` scade din primul număr scos pe următorul, `ADD` le adună. [Instrucțiunile EVM](https://ethereum.org/en/developers/docs/evm/opcodes/)

| Pas | Stivă după pas | Ce ai făcut |
|---|---|---|
| `PUSH1 2` | [2] | Pune cantitatea. |
| `PUSH1 5` | [2, 5] | Pune soldul Anei deasupra. |
| `SUB` | [3] | Scoate 5, apoi 2. Pune diferența. |
| `PUSH1 1` | [3, 1] | Pune soldul lui Bogdan. |
| `PUSH1 2` | [3, 1, 2] | Pune cantitatea. |
| `ADD` | [3, 3] | Scoate 2 și 1. Pune suma. |

În programul compilat mai trebuie găsite pozițiile din tabel, citite cu `SLOAD`, verificate condițiile și scrise valorile cu `SSTORE`. Stiva dispare la sfârșitul apelului. Numai scrierile în stocarea contractului rămân. Dacă apelul principal se anulează, inclusiv scrierile făcute deja în el se desfac.

## 5. Cine plătește creionul și hârtia?

### 5.1. Două limite și un preț efectiv

Dacă o instrucțiune cere să o repeți la nesfârșit, cine oprește calculatorul? Fiecare operație consumă dintr-un buget de lucru, măsurat în **gaz**. Când bugetul se termină, execuția nu mai poate continua. Gazul măsoară muncă. Prețul spune câți bani costă o unitate de muncă.

Folosim subdiviziunile [etherului](https://ethereum.org/developers/docs/intro-to-ether/). Un gwei înseamnă \(10^9\) wei, iar un ETH înseamnă \(10^9\) gwei, deci \(10^9\cdot10^9=10^{18}\) wei. Ca să treci din gwei în ETH, împarți la \(10^9\).

| Mărime | Simbol | Ipoteza noastră |
|---|---|---:|
| Limită de gaz semnată | \(L\) | 60 000 |
| Gaz facturat la sfârșit | \(G\) | 50 000 |
| Taxă de bază a blocului | \(b\) | 20 gwei pe gaz |
| Supliment maxim oferit pentru prioritate | \(p\) | 2 gwei pe gaz |
| Preț total maxim acceptat | \(m\) | 30 gwei pe gaz |

Consumul este presupus pentru întreaga tranzacție, inclusiv datele ei. Nu l-am dedus din stiva de mai sus. Într-o execuție reală îl citești în confirmarea tranzacției, câmpul `gasUsed`.

Din plafonul \(m\) trebuie să încapă mai întâi baza \(b\). Rămân \(m-b=30-20=10\). Ana a permis cel mult 2 pentru prioritate. Ca să respecți ambele limite, iei valoarea mai mică. Aceasta este regula din [EIP-1559](https://eips.ethereum.org/EIPS/eip-1559), propunerea care definește acest tip de tranzacție.

\[
s=\min(p,m-b)=\min(2,10)=2,\qquad P=b+s=20+2=22.
\]

Dacă plafonul era 21, mai încăpea \(21-20=1\), deci prețul era 21. Dacă plafonul cade sub bază, tranzacția nu poate intra în acel bloc.

### 5.2. Cât dispare din cont?

Verifică întâi dacă Ana poate acoperi cazul maxim. Fiecare dintre cele \(L\) unități ar putea costa \(m\). Pentru că trimite direct zero ETH, ajunge să aibă \(Lm=60\,000\cdot30=1\,800\,000\) gwei, adică \(0{,}0018\) ETH. Are \(0{,}01\).

La sfârșit rămân \(60\,000-50\,000=10\,000\) unități nefolosite. Înmulțește prețul efectiv numai cu gazul facturat. Desfă paranteza ca să vezi destinația fiecărei părți.

\[
F=GP=G(b+s)=Gb+Gs.
\]

```text
                50 000 × 22 gwei
                       │
           ┌───────────┴───────────┐
           ▼                       ▼
      50 000 × 20              50 000 × 2
     1 000 000 gwei           100 000 gwei
          arși             destinatarul taxelor
```

**Ardere** înseamnă că suma iese din oferta de ETH. Cealaltă parte merge la adresa indicată pentru încasarea taxelor blocului. În ETH ai \(0{,}001+0{,}0001=0{,}0011\).

\[
\boxed{F=\frac{1\,100\,000}{10^9}=0{,}0011\ \mathrm{ETH}},
\qquad \boxed{0{,}01-F=0{,}0089\ \mathrm{ETH}}.
\]

Revino la cererea imposibilă de 6 bilete. Dacă intră în bloc și verificarea din contract o respinge, tabelul rămâne la 5 și 1. Contorul trece la 8 și Ana plătește lucrul consumat până la oprire. Nu știm acel consum din exemplul reușit. Dacă întreaga tranzacție își epuizează gazul, consumă limita. O cerere respinsă înainte de includere pentru nonce greșit nu produce aceste efecte.

### 5.3. Cum se calculează baza blocului următor?

Trage o linie la nivelul de gaz dorit pe bloc. Numește-l \(T\). În modelul [EIP-1559](https://eips.ethereum.org/EIPS/eip-1559#specification) cu elasticitate 2, capacitatea este \(2T\). Alegem \(T=10\,000\,000\), deci o capacitate de \(20\,000\,000\). Toate tranzacțiile împreună, inclusiv a Anei, folosesc \(U=15\,000\,000\).

```text
 0                 țintă      utilizat      capacitate
 ├───────────────────┼──────────┼──────────┤
                     └── exces ─┘
```

Excesul e \(U-T=5\,000\,000\). Împarte la țintă ca să afli cu ce fracție ai depășit-o. Obții \(5\,000\,000/10\,000\,000=0{,}5\). Protocolul ia o optime din această abatere relativă și o aplică bazei. Factorul 8 este o alegere de proiectare.

\[
\Delta=b\cdot\frac{U-T}{T}\cdot\frac18
=20\cdot0{,}5/8=1{,}25,\qquad
\boxed{b'=20+1{,}25=21{,}25}.
\]

Pentru regula exactă lucrezi în wei. Calculezi mărimea modificării \(d=\lfloor b\cdot\lvert U-T\rvert/(8T)\rfloor\). Barele iau distanța fără semn, iar semnele de rotunjire în jos cer să păstrezi doar partea întreagă. Peste țintă aduni cel puțin un wei. Sub țintă scazi \(d\). La egalitate păstrezi baza.

| Gaz folosit, pornind de fiecare dată de la 20 | Baza următoare, în gwei pe gaz |
|---:|---:|
| 5 000 000 | 18,75 |
| 10 000 000 | 20 |
| 15 000 000 | 21,25 |

Modifică umplerea mai multor blocuri la rând și urmărește cum baza calculată la un pas devine punctul de plecare al pasului următor.

[[DEMO:gaz]]

Noua bază nu schimbă chitanța Anei. Ea privește pagina următoare.

## 6. Cine mai poate muta biletele Anei?

### 6.1. De ce seamănă între ele atât de multe contracte?

Imaginează-ți că fiecare bibliotecă răspunde la alt verb. La una spui „arată soldul”, la alta „numără biletele”. Ca să citești orice tabel cu același program, ai nevoie de un vocabular comun. O asemenea convenție se numește **standard**.

[ERC-20](https://eips.ethereum.org/EIPS/eip-20) descrie operațiile comune pentru unități **fungibile**. Poți înlocui un bilet cu altul din aceeași categorie fără să schimbi dreptul deținătorului.

| Ce vrei să afli sau să faci | Numele convenit |
|---|---|
| Câte unități există în total? | `totalSupply()` |
| Câte are Bogdan? | `balanceOf(Bogdan)` |
| Mută din soldul meu. | `transfer` |
| Permite cuiva să mute în limita indicată. | `approve` |
| Cât mai poate muta în numele meu? | `allowance` |
| Folosește permisiunea. | `transferFrom` |

Standardul cere și înregistrări ale operațiilor, numite **evenimente**, între care `Transfer` și `Approval`. Programul nostru are `sold` în loc de `balanceOf`, nu emite evenimente și nu oferă delegare. Prin urmare, nu este un ERC-20 complet.

Deschide o copie a foii după plată și presupune că ai varianta standard. Ana are 3. Îi dă programului P o permisiune de 3. Verifică separat cele două coloane.

| Moment | Bilete la Ana | Cât mai poate muta P |
|---|---:|---:|
| Înainte de aprobare | 3 | 0 |
| După `approve(P, 3)` | 3 | 3 |
| După ce P folosește toate cele 3 | \(3-3=0\) | \(3-3=0\) |

Aprobarea nu rezervă bilete. Pentru o permisiune finită obișnuită \(D\) și sold \(A\), limita disponibilă acum este \(\min(A,D)\). Dacă aprobarea depășește soldul, partea rămasă poate afecta și bilete primite ulterior. Un program autorizat poate acționa fără altă semnătură a Anei. Vezi și [partea despre înșelătorii și protecție](scam.html).

### 6.2. Dacă biletul este pentru un loc anume?

Pentru un concert cu locuri numerotate, întrebarea „câte?” lasă ceva esențial pe dinafară. Vrei să afli **care** loc îi aparține lui Bogdan. Un token nefungibil, prescurtat **NFT**, are un identificator distinct în cadrul contractului. [ERC-721](https://eips.ethereum.org/EIPS/eip-721) definește, între altele, funcția `ownerOf`.

```text
 Unități identice            Locuri individuale
 Bogdan ───► 3               balcon, stânga ───► Bogdan
                             balcon, centru ───► Bogdan
                             balcon, dreapta ──► Bogdan
```

În dreapta poți schimba proprietarul locului din centru fără să atingi celelalte linii. Pentru dreptul efectiv de intrare trebuie ca organizatorul să recunoască registrul.

### 6.3. Ce se întâmplă dacă alt program răspunde înainte să termini?

Imaginează-ți o casierie care îți înapoiază garanția și abia după conversația cu tine marchează fișa „achitat”. În timpul conversației, casierul poate primi o nouă cerere pentru aceeași fișă. O asemenea reintrare într-o operație încă neterminată se numește **reentrancy**.

```text
 Ordine fragilă                 Ordine defensivă
 verifică dreptul               verifică dreptul
        │                              │
        ▼                              ▼
 apelează alt program           marchează dreptul consumat
        │                              │
        ▼                              ▼
 actualizează fișa              apelează alt program
```

În coloana din dreapta, o nouă citire găsește fișa actualizată. Dacă plata obligatorie eșuează, programul trebuie să anuleze operația întreagă. Verifică toate funcțiile care folosesc aceeași evidență. Uneori se adaugă și un blocaj temporar împotriva reintrării. Acesta e principiul [verificări, efecte, interacțiuni din ghidul Solidity](https://docs.soliditylang.org/en/latest/security-considerations.html#reentrancy).

În 2016, fondul administrat prin contracte numit **The DAO** a suferit o asemenea problemă, descrisă în [anunțul Fundației Ethereum](https://blog.ethereum.org/2016/06/17/critical-update-re-dao-vulnerability). O parte a rețelei a adoptat o schimbare excepțională a stării care a mutat soldurile vizate într-un contract de recuperare. [EIP-779](https://eips.ethereum.org/EIPS/eip-779) precizează schimbarea. Participanții care au continuat cu regulile vechi au păstrat lanțul cunoscut drept [Ethereum Classic](https://ethereum.org/en/history/#dao-fork).

Poți executa perfect aceleași instrucțiuni pe toate calculatoarele și obține un rezultat pe care autorul programului nu l-a dorit. Acordul asupra calculului și corectitudinea intenției sunt întrebări diferite.

## 7. Când poate Bogdan să închidă registrul?

### 7.1. Cine alege pagina?

Două calculatoare pot vedea întâi pagini concurente. Regula prin care ajung la o istorie comună se numește **consens**. În [dovada mizei de pe Ethereum](https://ethereum.org/en/developers/docs/consensus-mechanisms/pos/), în engleză *Proof of Stake* sau PoS, participanții numiți **validatori** pun ETH drept garanție. Greutatea unui vot depinde de miza efectivă recunoscută de protocol.

Timpul e împărțit în intervale numite *sloturi*. Pentru fiecare interval se desemnează un propunător de bloc. Un grup de intervale formează o **epocă**. La începutul epocii ai un punct de control, adică reperul prin care identifici istoria până acolo.

```text
                 ┌── pagina cu plata ──► reper Y ──► reper Z
 reper X ────────┤
                 └── altă pagină
```

Validatorii verifică blocurile. Printr-un mesaj semnat, numit **atestare**, indică atât ramura pe care o văd în frunte, cât și legătura dintre reperele pentru care votează. Primul răspuns ajută la alegerea paginii curente. Al doilea permite fixarea unor porțiuni din trecut.

### 7.2. De ce contează două treimi?

Folosim ponderi inventate de 4, 3, 2 și 1. Suma lor este \(W=4+3+2+1=10\). Protocolul cere pentru o legătură cel puțin două treimi din greutatea activă. Dacă \(V\) este greutatea voturilor favorabile, înmulțește inegalitatea cu 3 ca să eviți zecimalele.

\[
V\ge\frac{2W}{3}\quad\Longleftrightarrow\quad 3V\ge2W=20.
\]

Cel mai mic întreg care ajunge este \(Q=\lceil20/3\rceil=7\). Semnele de plafon cer rotunjire în sus. Primii doi dau \(4+3=7\). Dacă lipsește cel cu 4, ceilalți dau numai \(3+2+1=6\). Blocurile pot continua fără ca finalitatea să avanseze imediat.

De ce e greu să confirmi istorii incompatibile? Desenează două grupuri de câte 7 unități într-o mulțime de 10. Chiar dacă le împingi spre capete opuse, se suprapun.

```text
 Greutate totală     ● ● ● ● ● ● ● ● ● ●
 Primul grup         ● ● ● ● ● ● ●
 Al doilea grup            ● ● ● ● ● ● ●
 În ambele                 ● ● ● ●
```

Ai numărat \(7+7=14\) participări în numai 10 locuri. Cel puțin \(14-10=4\) apar în ambele. În general suprapunerea este cel puțin \(2Q-W\). La pragul teoretic obții \(2\cdot 2W/3-W=W/3\). Asta explică rolul treimii pentru două voturi incompatibile cu același set de ponderi.

### 7.3. Inclus, justificat, finalizat

Presupune că X e deja acceptat ca reper justificat. În cazul simplu al epocilor consecutive, legătura X spre Y strânge 7. Y devine **justificat**. O nouă legătură de la Y la Z obține iar 7. Acum Y este **finalizat**. Odată cu el se fixează și pagina Anei aflată înaintea lui pe acea ramură.

```text
 X justificat ─── 7 din 10 ──► Y justificat
                               │
                               └── 7 din 10 ──► Z justificat
                               ▲
                          Y finalizat
```

**Finalitatea** înseamnă că, în condițiile de securitate ale protocolului, o istorie incompatibilă nu mai poate fi finalizată fără încălcări grave demonstrabile. [Gasper](https://ethereum.org/developers/docs/consensus-mechanisms/pos/gasper/) combină alegerea ramurii cu regulile de finalizare. Există și reguli pentru epoci ratate. O chitanță de execuție reușită singură nu dovedește finalitatea.

### 7.4. Ce câștigă și ce riscă validatorii?

Pe o foaie separată, împarte 14 puncte fictive proporțional între votanții cu 4 și 3. Fiecărei unități îi revine \(14/7=2\). Pentru o pondere \(w\) și un fond \(R\) împărțit între voturile de greutate \(V\), obții \(R\cdot w/V\). Aici rezultă \(14\cdot4/7=8\) și \(14\cdot3/7=6\). Adunate, refac fondul.

O absență poate costa recompense și poate aduce penalizări. Pentru încălcări demonstrabile, cum ar fi semnarea unor voturi incompatibile pentru aceeași epocă țintă, există **slashing**, pierderea unei părți din garanție și eliminarea validatorului. Dacă pe foaie retragi 1 din 4, rămân 3.

Aceste puncte nu sunt tarife Ethereum. În [calculul real al recompenselor și penalizărilor](https://ethereum.org/en/developers/docs/consensus-mechanisms/pos/rewards-and-penalties/) contează miza efectivă, miza activă totală, sarcina și promptitudinea. Penalizarea poate crește când mulți încalcă regulile împreună. Recompensele protocolului sunt distincte de suplimentul de \(0{,}0001\) ETH din plata Anei.

## 8. Ce schimbă celelalte familii?

Separă trei întrebări. Cine votează? Cum rămân voturile utile dacă unii trimit mesaje contradictorii? Cum arăți ordinea evenimentelor?

- **DPoS**, dovada mizei delegată, le permite deținătorilor să susțină prin vot reprezentanți care produc sau validează blocuri. Regulile de selecție diferă între rețele.
- **BFT** înseamnă toleranță la defecte bizantine. „Bizantin” înseamnă aici că un participant poate spune lucruri diferite unor vecini diferiți. Suprapunerea grupurilor de votanți de mai sus arată cum poți limita efectul minciunii. Progresul cere și ipoteze despre livrarea mesajelor.
- **Proof of History**, dovada istoriei, folosește o succesiune de amprente. Dacă \(H\) calculează amprenta, iar \(h_i\) este rezultatul curent, atunci \(h_{i+1}=H(h_i)\). Pasul următor depinde de cel dinainte. Înregistrarea unui mesaj în șir îi dă un loc verificabil în acea succesiune. Mai trebuie un acord asupra istoriei acceptate.

La 23 decembrie 2026 comparăm mecanismele din documentațiile citate, fără a presupune că vitezele, costurile ori componența grupurilor de validatori rămân fixe.

| Familie | Ce schimbă tehnic | Ce întrebi despre plata Anei |
|---|---|---|
| [Solana](https://solana.com/news/8-innovations-that-make-solana-the-first-web-scale-blockchain) | Combină ceasul Proof of History cu voturi ponderate prin miză. [Tranzacția declară conturile](https://solana.com/docs/core/transactions) folosite, permițând execuții paralele când accesul nu intră în conflict. | Mai scrie cineva simultan în aceeași fișă? |
| [Cardano](https://docs.cardano.org/about-cardano/learn/eutxo-explainer) | Extinde ieșirile necheltuite cu date și condiții de cheltuire verificate de programe. | Ce ieșire consumi și ce date lași în cea nouă? |
| [Avalanche](https://build.avax.network/docs/primary-network/avalanche-consensus) | În Snowman, nodurile întreabă repetat eșantioane de participanți și își consolidează preferința pentru o ramură. | Au susținut răspunsurile repetate aceeași pagină? |
| [Cosmos și IBC](https://ibcprotocol.dev/blog/the-interop-series-ibc-and-layerzero) | Lanțurile pot verifica mesaje între ele cu programe care urmăresc rezumate ale celuilalt lanț și verifică dovezi. | Cine verifică pe destinație ce a consemnat sursa? |
| [Polkadot](https://wiki.polkadot.network/learn/learn-parachains/) | Lanțuri specializate, numite parachains, folosesc securitatea comună a unui lanț central de coordonare. | Cine verifică blocul lanțului specializat? |
| [BNB Chain, componenta BNB Smart Chain](https://docs.bnbchain.org/docs/learn/consensus/) | Combină delegarea mizei cu producerea blocurilor de către un grup selectat de validatori autorizați. | Cum se schimbă grupul care produce pagini? |
| [XRP Ledger](https://xrpl.org/docs/concepts/consensus-protocol) | Fiecare server se bazează pe o listă de validatori de încredere. Suprapunerea listelor contează pentru acord. | Ascultă serverele suficiente voci comune? |

## 9. Dacă toată lumea vrea un bilet în același timp?

### 9.1. Ce încape într-o pagină?

Ai vrea să procesezi mai multe cereri, să poată verifica mulți oameni cu echipamente obișnuite și să rămână greu de impus o istorie falsă. Tensiunea dintre capacitate, descentralizare și securitate se numește [trilema scalabilității](https://ethereum.org/roadmap/fusaka/peerdas/). Este o problemă de proiectare. Dacă mărești pagina, fiecare verificator trebuie să o primească și să o prelucreze la timp.

O soluție este să aduni cererile într-un lot. Pe o copie a foii, plata Anei e una dintre 6 cereri. Să zicem că publicarea separată costă 10 puncte de fiecare dată. În lot plătești 12 puncte comune și încă 2 pentru fiecare cerere.

\[
6\cdot10=60,\qquad 12+6\cdot2=24,\qquad 24/6=4.
\]

Cu \(N\) cereri, cost comun \(K\) și cost individual \(c\), fiecare suportă în medie \((K+Nc)/N=K/N+c\). Doar partea comună se împarte. Aceste puncte nu modifică factura calculată pe Ethereum.

### 9.2. De unde știi că lotul e corect?

Numim rețeaua de bază **stratul întâi**. Un sistem construit deasupra ei, care se sprijină pe securitatea ei, este un **strat secundar**, în engleză *layer 2*. Un **rollup** execută operațiile separat și publică pe baza comună date și un rezumat al noii stări.

```text
 Ana și ceilalți ──► ordonare ──► execuția lotului
                                         │
                                         ▼
                            date + rezumat al stării
                                         │
                     ┌───────────────────┴───────────────┐
                     ▼                                   ▼
             timp de contestare                 dovadă verificată
```

| Tip | Dacă operatorul scrie că Bogdan are 5 în loc de 3 |
|---|---|
| [Rollup optimist](https://ethereum.org/en/developers/docs/scaling/optimistic-rollups/) | Rezultatul e acceptat provizoriu. În intervalul de contestare, un observator poate prezenta o dovadă a calculului greșit. Contează ca cineva să poată verifica și contesta la timp. |
| [ZK-rollup](https://ethereum.org/en/developers/docs/scaling/zk-rollups/) | Operatorul trebuie să furnizeze o dovadă matematică a respectării regulilor. Dacă regulile sunt codificate corect, trecerea falsă nu poate trece verificarea în condițiile de securitate ale dovezii. |

Acoperă acum toate cererile și lasă doar amprenta tabelului final. Poți compara două amprente, dar cum afli ce scrie la Bogdan? **Disponibilitatea datelor** înseamnă că informația necesară refacerii stării poate fi obținută de verificatori. Chiar și cu o dovadă validă trebuie să poți reconstrui soldurile. Publicarea temporară și păstrarea unei arhive pentru totdeauna sunt cerințe diferite. [Explicația Ethereum despre disponibilitatea datelor](https://ethereum.org/en/developers/docs/data-availability/)

## 10. Poți verifica adunarea fără să vezi suma?

### 10.1. Trei lucruri pe care le poți ascunde

În tabelul nostru public poți urmări cine a plătit, cine a primit și cât. Pe o copie a foii, imaginează-ți că Ana vrea să dovedească faptul că din cele 5 unități a trimis 2 și a păstrat 3, fără să publice aceste numere. Pentru moment lăsăm comisionul deoparte.

În modelul Monero descris în [Zero to Monero](https://www.getmonero.org/library/Zero-to-Monero-2-0-0.pdf) ai instrumente diferite pentru fiecare întrebare.

| Ce vrei să ascunzi? | Ce vede verificatorul? |
|---|---|
| Care ieșire e cheltuită? | O [semnătură în inel](https://www.getmonero.org/resources/moneropedia/ringsignatures.html) arată că unul dintre membrii grupului poate autoriza cheltuiala. Un marcaj legat de secretul ieșirii, numit imagine de cheie, permite detectarea reutilizării ei. |
| Cui îi scrii? | O [adresă ascunsă](https://www.getmonero.org/resources/moneropedia/stealthaddress.html), generată pentru plată. Bogdan poate recunoaște destinația cu ajutorul datelor sale secrete. |
| Cât trimiți? | În mecanismul RingCT, valori mascate pe care le poți combina și dovezi că sumele respectă limitele permise. |

### 10.2. Un angajament Pedersen pe un ceas mic

Un **angajament** seamănă cu un număr pus într-un plic sigilat. Îl poți arăta azi și deschide mai târziu. Pentru calcul ne trebuie o proprietate suplimentară. Vrem să putem combina două plicuri, astfel încât rezultatul să corespundă sumei conținuturilor.

Lucrăm pe un ceas cu 23 de poziții. Scrierea „modulo 23” înseamnă că păstrezi restul împărțirii la 23. Alegem bazele 2 și 3. Ambele revin la 1 după 11 înmulțiri, \(2^{11}\bmod23=3^{11}\bmod23=1\). În această machetă, \(v\) este valoarea, iar \(r\) un număr de mascare.

De ce puteri? Fiindcă \(2^a\) conține \(a\) factori egali cu 2. Dacă mai alipești \(b\) factori, ai \(2^{a+b}\). Folosește o bază pentru valoare și cealaltă pentru mască.

\[
C(v,r)=(2^v\cdot3^r)\bmod23.
\]

Pentru cele 2 unități ale lui Bogdan alegem masca 3. Ridică la putere, înmulțește și scoate turele complete de ceas.

\[
2^2=4,\qquad 3^3=27,\qquad 4\cdot27=108=4\cdot23+16.
\]

\[
\boxed{C(2,3)=16}.
\]

Pentru restul de 3 al Anei alegem masca 1. Avem \(C(3,1)=8\cdot3\bmod23=24\bmod23=1\). Împreună măștile dau \(3+1=4\). Pentru intrarea de 5, calculăm \(C(5,4)=32\cdot81\bmod23=16\).

```text
 Intrare                         Ieșiri
 5 cu masca 4                    2 cu masca 3   3 cu masca 1
      │                               │              │
      ▼                               ▼              ▼
     16              =               16      ×       1   mod 23
```

De ce s-a potrivit? Grupează factorii după bază.

\[
C(v,r)C(w,s)\equiv
2^v2^w3^r3^s=2^{v+w}3^{r+s}\equiv C(v+w,r+s)\pmod{23}.
\]

Aici \(w\) și \(s\) sunt valoarea și masca celui de-al doilea plic. Semnul \(\equiv\) spune că obții același rest. Coincidența dintre angajamentul intrării și cel al plății apare fiindcă în exemplu angajamentul restului este 1.

Ceasul mic ilustrează numai calculul. Nu oferă secret sau siguranță. În [construcția reală](https://www.getmonero.org/library/Zero-to-Monero-2-0-0.pdf#page=52) se adună puncte pe o curbă, cu baze alese astfel încât relația dintre ele să nu fie cunoscută, iar măștile sunt secrete. Pentru adunarea punctelor vezi [matematica Bitcoin](crypto.html). Verificarea include și comisionul. Ai nevoie și de **dovezi de interval** care arată că fiecare valoare ascunsă este nenegativă și suficient de mică. Altfel, o egalitate pe ceas nu îți garantează o egalitate obișnuită de sume.

### 10.3. Ce dovedește Zcash?

Într-un transfer protejat din Zcash, autorul poate demonstra că știe date private care satisfac regulile publice. O [zk-SNARK](https://z.cash/learn/what-are-zk-snarks/) este o dovadă scurtă, verificabilă fără o conversație între autor și verificator, care nu dezvăluie datele secrete folosite pentru demonstrație.

```text
 Date private ──► construiești dovada ──┐
                                        ▼
 Reguli și date publice ──────────► verificare ──► da sau nu
```

Printre condiții se află dreptul de a cheltui și echilibrul valorilor. Un marcaj public de cheltuire permite respingerea unei reutilizări. Cât anume rămâne privat depinde de tipul transferului. Un sistem poate folosi dovezi scurte pentru a verifica un lot și totuși să publice datele plăților.

## 11. Cine promite că un jeton valorează un dolar?

### 11.1. Ce susține promisiunea?

Pe altă foaie, păstrează cantitatea 2 și schimbă natura jetoanelor. Un **stablecoin** este o unitate proiectată să urmărească o valoare de referință. Alegem un dolar pe unitate. Programul poate număra perfect cele 2 unități chiar dacă nimeni nu mai dă doi dolari pe ele.

| Model | Ce ar trebui să susțină valoarea | Ce poate ceda |
|---|---|---|
| Cu rezerve | Un emitent păstrează active și oferă răscumpărare în anumite condiții. | Activele pot lipsi, pot fi greu de vândut sau accesul la ele poate fi blocat. |
| Cu garanții în criptomonede | Un program blochează active evaluate peste valoarea datoriei. | Prețul poate cădea înainte ca garanția să fie vândută. |
| Algoritmic | Reguli de emitere și retragere încearcă să corecteze abaterea de la țintă. | Cererea pentru activul care absoarbe pierderile poate dispărea. |

Acestea sunt modele de bază. Un sistem poate combina mecanisme. [Comparația Băncii Reglementelor Internaționale](https://www.bis.org/publications/aer-2022/future-monetary-system)

Pentru o datorie de \(D\) dolari și garanții de \(K\) dolari, fiecare dolar datorat are în spate \(K/D\) dolari. Înmulțești cu 100 pentru procent. Dacă cele 2 unități sunt acoperite inițial de 3 dolari, iar garanția scade la un dolar, obții

\[
100\cdot3/2=150\%,\qquad 100\cdot1/2=50\%.
\]

Cantitatea înscrisă în tabel a rămas aceeași. Acoperirea ei s-a schimbat.

### 11.2. De ce nu a fost suficientă regula Terra?

În mai 2022, UST a pierdut paritatea cu dolarul. Mecanismul Terra permitea, în condițiile protocolului, schimbarea unui UST pentru echivalentul unui dolar în moneda LUNA. [Analiza BIS despre TerraUSD și LUNA](https://www.bis.org/publications/aer-2022/future-monetary-system) descrie cum pierderea încrederii în ambele a subminat mecanismul.

Ia 2 UST și ignoră limitele de conversie, comisioanele și diferența dintre prețul de referință și cel obținut efectiv. Dacă \(p\) este numărul de dolari pentru o LUNA, câte unități \(n\) însumează cei 2 dolari promiși? Din \(np=2\) împarți ambele părți la \(p\), pentru \(p>0\).

| Preț ipotetic în dolari pentru o LUNA | LUNA emise pentru 2 UST |
|---:|---:|
| 2 | \(2/2=1\) |
| 0,5 | \(2/0{,}5=4\) |
| 0,1 | \(2/0{,}1=20\) |

```text
 Mai multe cereri de conversie ───► mai multe LUNA emise
              ▲                              │
              │                              ▼
   încrederea poate scădea ◄──── presiune la vânzare
```

Dacă prețul scade, următoarea conversie emite și mai multe unități. Formula poate calcula un număr de monede, dar nu poate obliga pe cineva să le preia la prețul folosit în calcul. Tabelul arată această dependență, fără a reconstitui cotațiile istorice.

## 12. Câte jetoane există de fapt?

Revino la cele \(3+3=6\) bilete. Pe o copie a tabelului, adaugă reguli pe care contractul minimal nu le are. **Emisia** creează unități. **Arderea** le scoate definitiv din total. Dacă \(S\) este oferta inițială, \(E\) emisia și \(A\) arderea, întâi aduni ce a apărut, apoi scazi ce a dispărut.

\[
S'=S+E-A=6+3-1=\boxed{8}.
\]

Presupune că din cele 3 noi, una este arsă și celelalte 2 sunt blocate. Dreptul de a le folosi se dobândește treptat, după un calendar numit **vesting**. În exemplu socotim în circulație toate unitățile deblocate.

```text
 Total 8        ● ● ● ● ● ●   ○ ○
                în circulație   blocate

 După deblocare ● ● ● ● ● ● ●   ○
```

Ai \(8-2=6\) în circulație. Când se eliberează una, ai \(6+1=7\), dar totalul rămâne 8. Transferul inițial al Anei nu a schimbat niciunul dintre aceste totaluri.

Pentru aceeași fotografie de **dinaintea deblocării**, presupune un preț observat de 2 lei pe bilet și un maxim prevăzut de 10 bilete. Atribuie fiecărui bilet același preț și adună. Adunarea repetată dă înmulțirea.

| Indicator | Ce numeri | Rezultat |
|---|---|---:|
| Capitalizare | Unitățile în circulație la prețul observat | \(6\cdot2=12\) lei |
| Evaluare complet diluată, FDV | În convenția aleasă, toate unitățile de la maxim la același preț | \(10\cdot2=20\) lei |

Niciunul dintre rezultate nu măsoară banii depuși într-un seif. Dacă lipsește un maxim fix, verifică ce ofertă folosește autorul pentru FDV. Pentru formarea prețului vezi [partea despre piață](piata.html).

Un **memecoin** își ia identitatea dintr-o glumă sau dintr-un simbol răspândit într-o comunitate. Eticheta nu spune dacă programul permite emisie suplimentară, cine controlează oferta sau dacă există o rețea proprie.

## 13. Cum ajunge o informație din afara registrului înăuntru?

### 13.1. O punte între două registre

Bogdan are 3 bilete pe rețeaua A. Pe o foaie separată, vrea să reprezinte 2 pe rețeaua B. O **punte**, în engleză *bridge*, transmite între rețele o informație verificabilă. Într-un [model cu blocare și emitere](https://ethereum.org/en/developers/docs/bridges/), cele originale stau blocate cât timp există copiile reprezentative.

```text
 Rețeaua A                                  Rețeaua B
 Bogdan are 3
      │
      ├── 1 liber
      └── 2 blocate ─── dovadă verificată ──► 2 reprezentări
```

Pe A rămân libere \(3-2=1\). Pe B apar 2. Numără doar ce se poate folosi, \(1+2=3\). La întoarcere, reprezentările sunt distruse și dovada permite eliberarea originalelor.

De ce sunt punțile ținte importante? Păstrează laolaltă garanțiile multor utilizatori. Dacă aceeași confirmare ar fi acceptată de două ori, ar apărea \(2+2=4\) reprezentări pentru numai 2 originale. Lipsesc \(4-2=2\). Verificatorul trebuie să recunoască sursa, finalitatea, suma, destinația și faptul că mesajul nu a mai fost consumat. Unele punți se bazează pe semnăturile unui grup, altele verifică dovezi despre celălalt registru.

### 13.2. Cine a spus că garanția mai valorează un dolar?

Calculatorul Anei poate obține alt răspuns de la un site decât calculatorul lui Bogdan câteva clipe mai târziu. Dacă fiecare ar folosi ce a primit, aceeași tranzacție ar putea da două stări. Un **oracol** aduce observația externă în registru, unde toate nodurile citesc aceeași valoare în același punct al istoriei.

```text
 Observații externe ──► raport datat ──► registru ──► contract
```

Dacă raportul a rămas la 3 dolari, programul calculează în continuare 150% acoperire, chiar dacă garanția valorează acum un dolar și acoperirea reală e 50%. Verifică sursele, cum se combină observațiile și ce face contractul când raportul e prea vechi. [Documentația Ethereum despre oracole](https://ethereum.org/en/developers/docs/oracles/)

## 14. Cum citești documentația unei monede?

Deschide descrierea tehnică și încearcă să completezi fișa de mai jos. Pentru fiecare răspuns caută regula în specificație, în cod sau în datele registrului. Dacă găsești numai o promisiune, lasă întrebarea deschisă.

| Întrebare | Ce cauți concret |
|---|---|
| Ce identifică unitatea? | Rețeaua, adresa programului, eventual identificatorul obiectului |
| Unde e soldul? | Cont, ieșire necheltuită sau tabelul unui contract |
| Cine poate schimba regulile? | Chei administrative, drept de actualizare, voturi, întârzieri |
| Ce autorizează semnătura? | Destinație, cantitate, permisiuni viitoare și protecție la repetare |
| Cine plătește calculul? | Moneda taxei, limita, consumul, destinația comisionului |
| Când e definitiv rezultatul? | Regula de alegere a istoriei, pragul de vot sau munca acumulată |
| Ce se întâmplă dacă operatorul dispare? | Date disponibile, cale de retragere, posibilitatea de a contesta |
| Ce rămâne public? | Expeditor, destinatar, sumă și informații observabile din afara registrului |
| Cine poate crea unități? | Emisie, ardere, calendar de deblocare, plafon și excepții |
| Ce vine din exterior? | Rezerve, reguli de răscumpărare, oracole, punți și verificatorii lor |

## 15. Refă plata fără să schimbi foaia

### 15.1. Urmărește fiecare număr

Lasă deoparte copiile pe care ai testat alte reguli. Pe original, Ana trimite o singură tranzacție direct contractului de pe Ethereum. Nu folosește aprobare, punte sau lot.

```text
 Ana 5 BILET, 0,01 ETH, nonce 7          Bogdan 1 BILET
                     │
                     ▼
        către contract, valoare 0 ETH
        date pentru transferul a 2 către Bogdan
                     │
                     ▼
           5 ≥ 2, deci plata poate continua
                     │
          ┌──────────┴───────────┐
          ▼                      ▼
       Ana 5 − 2              Bogdan 1 + 2
          3                      3
          └──────────┬───────────┘
                     ▼
          50 000 × (20 + 2) gwei
                     │
          ┌──────────┴───────────┐
          ▼                      ▼
     0,001 ETH arși        0,0001 ETH prioritate
          └──────────┬───────────┘
                     ▼
        Ana 0,0089 ETH, nonce 8, total 6 BILET
                     │
                     ▼
        X ── 7 din 10 ──► Y ── 7 din 10 ──► Z
                     │
                     ▼
        Y și plata dinaintea lui sunt finalizate
```

| Ce compari | Înainte | După |
|---|---:|---:|
| Biletele Anei | 5 | 3 |
| Biletele lui Bogdan | 1 | 3 |
| Total bilete | 6 | 6 |
| ETH la Ana | 0,01 | 0,0089 |
| ETH trimiși direct contractului prin această cerere | 0 | 0 |
| Numărul următoarei tranzacții a Anei | 7 | 8 |

### 15.2. Formulele pe o singură foaie

| Întrebare | Calcul |
|---|---|
| Ce parte din muncă ai? | \(q=a/(a+h)\) |
| Ce număr urmează? | \(n'=n+1\) |
| Cum muți fără să creezi? | \(A'=A-x,\ B'=B+x,\ A'+B'=A+B\) |
| Cât se poate muta prin aprobare? | \(\min(A,D)\) |
| Cât trebuie să poți acoperi pentru gaz? | \(Lm\) |
| Ce supliment încape când \(m\ge b\)? | \(s=\min(p,m-b)\) |
| Cât plătești? | \(P=b+s,\ F=GP=Gb+Gs\) |
| Cum treci din gwei în ETH? | \(\mathrm{ETH}=\mathrm{gwei}/10^9\) |
| Cum modifici baza în wei? | \(d=\lfloor b\lvert U-T\rvert/(8T)\rfloor\). Peste țintă \(b+\max(1,d)\), sub țintă \(b-d\), la țintă \(b\). |
| Câte voturi ajung? | \(3V\ge2W,\ Q=\lceil2W/3\rceil\) pentru ponderi întregi |
| Cât se suprapun două grupuri de prag? | Cel puțin \(2Q-W\) |
| Cum împarți fondul fictiv? | \(Rw/V\) |
| Cum continui șirul de amprente? | \(h_{i+1}=H(h_i)\) |
| Cât revine unei cereri din lot? | \((K+Nc)/N=K/N+c\) |
| Cum maschezi pe ceasul mic? | \(C(v,r)=2^v3^r\bmod23\) |
| Cum combini plicurile? | \(C(v,r)C(w,s)\equiv C(v+w,r+s)\pmod{23}\) |
| Ce procent e acoperit? | \(100K/D\) |
| Câte unități noi cere conversia din exemplu? | \(n=2/p\) |
| Ce ofertă rămâne? | \(S'=S+E-A\) |
| Ce circulă în model? | \(\text{total}-\text{blocate}\) |
| Cum obții capitalizarea și FDV? | \(\text{preț}\cdot\text{circulație}\), respectiv \(\text{preț}\cdot\text{maxim}\) |
| Ce compari la puntea din exemplu? | \(\text{reprezentări emise și încă valabile}=\text{originale blocate}\) după încheierea transferurilor |

### 15.3. Verifică pe calculator

Rulează `python3 verifica_altcoin.py` din dosarul materialului. Scriptul folosește numai biblioteca standard. Reface machetele, inclusiv pașii stivei și rotunjirea în wei. Nu compilează contractul și nu transmite o plată.

[[SCRIPT:verifica_altcoin.py]]

## 16. Ce îi spui lui Bogdan?

Întoarce-te la bibliotecă. Pe plic scrie adresa bibliotecii. Înăuntru scrie numele lui Bogdan. N-ai pus bani în plic, dar ai plătit timbrul.

Deschide fișele. La Ana lipsesc două împrumuturi. La Bogdan apar exact aceleași două. Verifică apoi numărul cererii și pagina pe care celelalte biblioteci au acceptat-o în registrul comun.

Acum îi poți explica lui Bogdan de ce pe ecran scria zero ETH. **Adresa de pe plic îți spune cine execută cererea. Rândul din tabel îți spune cine a primit biletele.**
