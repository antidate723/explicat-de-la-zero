# Rețeaua Bitcoin de la telefonul Anei la telefonul lui Bogdan

## 1. De ce scrie „primit” pe un telefon și „în așteptare” pe altul?

Ana îi trimite lui Bogdan partea ei din costul unei excursii. Telefonul vibrează. Bogdan vede suma. Deschizi și tu registrul în care se trec plățile și cauți operația. Lipsește.

Pui telefonul Anei în modul avion. După o vreme, plata apare și în registrul tău. Cine a dus-o până acolo? Și ce anume a văzut Bogdan prima oară?

**Cum ajunge o instrucțiune scrisă pe un singur telefon să schimbe atâtea copii ale aceluiași registru, fără ca vreun calculator să le comande celorlalte ce să scrie?**

```text
 Ana citește unde și cât are de plătit
                │
                ▼
 Telefonul pregătește și semnează instrucțiunea
                │
                ▼
 Un calculator o verifică și păstrează o copie
                │
                ├──► Alți vecini o verifică ──► Bogdan o vede
                ▼
 Cineva o include într-o pagină nouă
                │
                ▼
 Fiecare verifică pagina și o leagă de cea veche
                │
                ▼
 Bogdan vede plata în registru
```

Un calculator care vorbește cu altele după reguli comune se numește **nod**. Regulile conversației alcătuiesc un **protocol**. Instrucțiunea de plată e o **tranzacție**, iar pagina care poate cuprinde multe tranzacții e un **bloc**. Paginile sunt legate în ordine, de unde numele de **lanț de blocuri**.

Vom opri filmul la fiecare săgeată. La sfârșit îl derulăm înapoi și încercăm alt drum pentru aceeași plată. Ana plătește o singură dată în fiecare versiune a poveștii.

## 2. Ce are Ana de cheltuit?

### 2.1. Găsește rândul vechi

Lucrăm în **satoshi**, prescurtat sat. Un bitcoin se împarte în \(100\,000\,000\) sat, conform [unității folosite în tranzacții](https://developer.bitcoin.org/reference/transactions.html). Alegem pentru excursie \(20\,000\) sat. Ca să treci la bitcoin, împarți la numărul de bucăți dintr-un întreg.

\[
B=\frac{20\,000}{100\,000\,000}=0{,}0002\ \text{BTC}.
\]

În restul poveștii, \(B\) va desemna suma lui Bogdan în sat. Sumele, tarifele, dimensiunile tranzacțiilor și înălțimile de bloc sunt ipoteze de exercițiu. N-am folosit un curs de schimb.

Caută în registru o plată veche. Pe rândul care ne interesează scrie „50 000 sat pentru cine îndeplinește condiția Anei”. Un astfel de rând se numește **ieșire**. Cât timp nimeni nu l-a folosit, e o ieșire necheltuită, în engleză *unspent transaction output*, prescurtat **UTXO**.

O plată veche poate avea mai multe ieșiri. De aceea scrii atât identificatorul plății, cât și poziția rândului, începând de la zero. Scurtăm identificatorul la litera U. Alegem primul rând, deci perechea \((U,0)\). Trimiterea la el din noua tranzacție este o **intrare**. [Cum sunt codificate intrările și ieșirile](https://developer.bitcoin.org/devguide/transactions.html).

```text
 Plata veche             Tranzacția T             Rânduri noi

 (U,0) ● 50 000 ───────► consumă tot ───┬──────► (T,0) Bogdan
                                        └──────► (T,1) Ana
```

Imaginează-ți că decupezi rândul întreg. Dacă Ana i-ar scrie doar lui Bogdan o ieșire, unde ar ajunge diferența? Minerul, adică participantul care încearcă să adauge o pagină, ar putea încasa toată diferența drept **comision**. Ar fi \(50\,000-20\,000=30\,000\) sat.

### 2.2. De ce trebuie să scrii și restul

Rezervăm provizoriu \(F=420\) sat pentru comision. Vom verifica tariful după ce măsurăm tranzacția. Notează cu \(I\) valoarea intrării și cu \(R\) restul. Împarte cei \(I\) sat în grămezi până nu mai rămâne nimic pe masă.

\[
I=B+R+F,\qquad
R=I-B-F=50\,000-20\,000-420=\boxed{29\,580\ \text{sat}}.
\]

Acum acoperă comisionul. În mesaj apar ieșirile, iar valoarea intrării o citești din registru. Poți recupera singur cifra acoperită.

\[
F=50\,000-(20\,000+29\,580)=50\,000-49\,580=420.
\]

Dacă Ana ar scrie \(30\,001\) sat la rest, ieșirile ar însuma \(50\,001\) sat. Lipsește un sat. Nici semnătura Anei, nici un miner dispus să o ajute nu pot face tranzacția validă.

## 3. Ce se află în telefon?

### 3.1. Cum găsește portofelul rândul Anei

Un **portofel** ține minte ce condiții de plată să caute și cum să autorizeze cheltuirea. Poate păstra și etichete, istoricul local și adresele cunoscute. Un portofel numai pentru observare poate recunoaște încasările fără să poată semna.

În cazul simplu, un număr secret, **cheia privată**, îi permite Anei să producă o semnătură pentru un mesaj. Din el se calculează o **cheie publică** cu care oricine verifică semnătura. O **adresă** îi dă expeditorului informația necesară pentru a construi condiția de plată. Pentru calculele pe puncte și codificarea unei adrese, întoarce-te la [matematica Bitcoin](crypto.html).

```text
 Secretul Anei ──► chei ──► condiții pe care le recunoaște
                                       │
 Registrul ───────┬────────────────────┘
                  │
                  ▼
       Rânduri găsite și încă nefolosite
                  │
                  ▼
         Soldul pe care îl vezi
```

Dacă valorile rândurilor disponibile sunt \(u_1,\ldots,u_k\), soldul lor e \(S=u_1+\cdots+u_k\). Înainte de plată găsești doar \(50\,000\). După ce T intră în registru, găsești doar \(29\,580\). Scăderea e \(50\,000-29\,580=20\,420\) sat. Cei \(420\) sat explică de ce ea pierde mai mult decât primește Bogdan. Am presupus că nu există alte încasări, blocări sau cheltuieli.

### 3.2. Cum încap atâtea chei în câteva cuvinte?

Ar fi incomod să faci o copie de siguranță după fiecare rest primit. În multe portofele salvezi o singură sursă din care se pot reface cheile. Începem cu o alegere aleatoare. Un **bit** poate fi 0 sau 1. Dacă ambele variante sunt la fel de probabile și independente de alegerile anterioare, fiecare bit dublează numărul de șiruri posibile. Pentru \(E\) biți ai \(2^E\) șiruri. Măsura incertitudinii inițiale se numește **entropie**.

Un șir de 8 biți formează un **octet**. O **amprentă** e un rezumat calculat după o rețetă fixă. Aceiași octeți dau aceeași amprentă. O propunere tehnică de îmbunătățire a Bitcoin se numește pe scurt **BIP**. Rețeta [BIP39](https://bips.dev/39/) ia din amprenta SHA-256 a datelor inițiale câțiva biți de control și îi lipește la sfârșit.

```text
 Biți inițiali ────────────────┬───────────────╮
                               ▼               │
                            SHA-256            │
                               │               │
                               ▼               ▼
                          începutul        biții vechi
                               │               │
                               ╰──► adaugi la final
                                          │
                                          ▼
                               grupe egale de biți
                                          │
                                          ▼
                               poziții în dicționar
```

[Dicționarul englezesc](https://github.com/bitcoin/bips/blob/master/bip-0039/english.txt) are \(2\,048=2^{11}\) cuvinte. De aceea o grupă de 11 biți alege exact un cuvânt, cu poziții de la 0 la \(2\,047\). Specificația cere un bit de control la fiecare 32 de biți inițiali. Dacă \(C\) este lungimea controlului și \(N\) numărul de cuvinte, împarți lungimea totală la lungimea unei grupe.

\[
C=E/32,\qquad N=(E+C)/11.
\]

Folosim intenționat numai zerouri, ca să poți urmări ultima grupă cu ochiul liber. **Aceste exemple sunt publice și complet previzibile. Nu le folosi pentru bani.** Lungimea șirului nu îi dă singură entropie.

| Date inițiale | Începutul amprentei în biți | Control | Împărțire |
|---|---|---|---|
| \(128/8=16\) octeți zero | `00110111` | \(128/32=4\) biți, `0011` | \(132/11=12\) cuvinte |
| \(256/8=32\) octeți zero | `01100110` | \(256/32=8\) biți, `01100110` | \(264/11=24\) cuvinte |

În primul caz, \(11\cdot11=121\) biți formează grupe de zerouri. Rămân \(128-121=7\) zerouri. Lipești `0011` și obții `00000000011`, adică \(2+1=3\). Citești de 11 ori `abandon`, apoi `about`.

În al doilea caz, \(23\cdot11=253\). Rămân \(256-253=3\) zerouri. Ultima grupă e `00001100110`, adică \(64+32+4+2=102\). Citești de 23 de ori `abandon`, apoi `art`.

Înlocuiește ultimul `about` cu `abandon`. Datele rămân zero, dar controlul citit e `0000`. Recalcularea cere `0011`. Ai prins greșeala. Alte greșeli pot trece testul. Controlul nu dovedește cine a scris cuvintele.

### 3.3. Cum ajungi de la cuvinte la adresa de rest

Din cuvinte și o frază suplimentară opțională, BIP39 produce un șir numit *seed*, sămânța portofelului. Rețeta combină repetat datele printr-o funcție numită PBKDF2, cu HMAC-SHA512 și \(2\,048\) de iterații. HMAC este un mod standard de a calcula un rezumat folosind și o cheie. O altă frază suplimentară produce în mod normal un portofel diferit, chiar dacă toate cuvintele trec controlul.

[BIP32](https://bips.dev/32/) organizează cheile ca ramurile unui arbore. Fiecare nod al arborelui are și un șir auxiliar numit *cod de lanț*. Alegi numărul ramurii și calculezi din datele părintelui o pereche de valori. Prima modifică cheia, a doua devine codul de lanț al copilului. Aceeași cale dă mereu același rezultat.

```text
 m  rădăcina
 └── 84'  tipul de adresă ales
     └── 0'  Bitcoin pe rețeaua principală
         └── 0'  primul cont
             ├── 0  încasări ──► 0  prima adresă
             └── 1  resturi  ──► 0  prima adresă de rest
```

Citește calea `m/84'/0'/0'/1/0` de sus în jos. Este convenția [BIP84](https://bips.dev/84/) cu ramurile din [BIP44](https://bips.dev/44/). Apostroful indică o derivare întărită, care cere cheia privată a părintelui. Pentru o ramură obișnuită poți calcula chei publice copii și din cheia publică extinsă a părintelui, care include codul de lanț. Așa poate un telefon să găsească restul chiar dacă semnezi pe alt aparat.

Verifică primul pas pe exemplul public scurt, cu fraza suplimentară goală. Numerotarea întărită începe după cele \(2^{31}\) poziții obișnuite. Pentru `84'` trimiți deci în calcul \(2^{31}+84=2\,147\,483\,732\). Dacă \(k\) e cheia părintelui, \(t\) modificarea și \(n\) ordinul grupului din [capitolul de matematică](crypto.html), cheia copil pentru un pas valid e restul împărțirii lui \(k+t\) la \(n\).

\[
k'=(k+t)\bmod n.
\]

Scriptul calculează cu toate cifrele. Aici citești numai începuturile în baza șaisprezece, ca să poți compara rezultatele.

| Etapă | Primii 8 octeți |
|---|---|
| Sămânță | `5eb00bbddcf06908` |
| Cheie la rădăcină | `1837c1be8e2995ec` |
| Modificare | `db3254aa9427b842` |
| Cheie la `84'` | `f36a166922514e2e` |

Nu aduna doar fragmentele din tabel. Din cifrele ascunse poate veni un transport. Scriptul se oprește la prima ramură întărită. În poveste, Ana folosește propriile date secrete și o adresă de rest nouă.

### 3.4. Cine poate semna?

| Situație | Cine poate autoriza cheltuiala? | Ce merită să observi |
|---|---|---|
| Custodie proprie | Ana controlează cheile necesare | Refacerea depinde de datele de recuperare și de regulile portofelului. |
| Custodie la o platformă | Platforma controlează cheile în modelul acesta | Soldul afișat poate fi doar o înregistrare internă. |
| Portofel fizic, *hardware wallet* | Aparatul semnează în interior | Ana compară suma și destinația de pe ecranul aparatului cu cererea lui Bogdan. |
| Semnături multiple, *multisig* | Un prag stabilit de semnatari | Contează și copia configurației, inclusiv cheile publice ale celorlalți. |

Aceste proprietăți se pot combina. De exemplu, la [un prag de 2 din 3](https://bips.dev/11/), numește cheile A, B și C. Perechile sunt AB, AC și BC. Ai \(3\cdot2\) alegeri ordonate și împarți la 2 fiindcă AB și BA desemnează aceeași pereche. Rezultă \(3\) perechi. Dacă lipsește C, rămâne AB. Dacă lipsește și B, A singură nu ajunge.

[Formatul PSBT](https://bips.dev/174/) permite să transporți între aparate o tranzacție încă incomplet semnată. Pentru T alegem cazul simplu cu o singură semnătură. Pentru riscurile unor cereri false de recuperare vezi [partea despre înșelătorii](scam.html).

## 4. Ce verifică primul calculator?

### 4.1. Cum știe dacă Ana are voie să cheltuiască?

Înainte să dai mai departe T, citește condiția din \((U,0)\). Bitcoin are un mic limbaj de instrucțiuni, **Script**, pentru asemenea condiții. Lucrează cu o **stivă**. Așezi farfurii una peste alta și ridici întâi farfuria de deasupra. În tabel, vârful e în dreapta.

Alegem o ieșire în care apare amprenta cheii publice. Ana aduce semnătura \(s\) și cheia publică \(P\). Notează cu \(H\) aplicarea SHA-256 urmată de RIPEMD-160, iar cu \(h\) amprenta cerută de ieșirea veche.

```text
 Date de la Ana       s   P
                          │
                          ▼
 Regula veche         copiază P, calculează H, compară cu h
                          │
                          ▼
                      verifică semnătura pentru T
```

Pentru tipul de ieșire ales, numit P2WPKH, datele aduse de Ana se numesc **martor**. Nodul execută echivalentul următorului program, conform [BIP141](https://bips.dev/141/#p2wpkh) și [descrierii instrucțiunilor](https://developer.bitcoin.org/devguide/transactions.html#p2pkh-script-validation).

| Ce execuți | Stiva după pas | Ce s-a întâmplat |
|---|---|---|
| Încarci martorul | \(s,P\) | Ai 2 obiecte. |
| `OP_DUP` | \(s,P,P\) | Ai copiat vârful, deci \(2+1=3\). |
| `OP_HASH160` | \(s,P,H(P)\) | Înlocuiești copia cu amprenta ei. |
| Pui \(h\) | \(s,P,H(P),h\) | Ai \(3+1=4\) obiecte. |
| `OP_EQUALVERIFY` | \(s,P\) | Scoți cele 2 amprente. Dacă diferă, te oprești cu eșec. |
| `OP_CHECKSIG` | adevărat | Consumi cheia și semnătura. Rămâne un singur rezultat. |

Ai cerut simultan \(H(P)=h\) și o semnătură validă pentru datele acoperite de semnătură. În exemplu, Ana [semnează toate ieșirile](https://bips.dev/143/). Dacă schimbi suma lui Bogdan după semnare, comparația amprentelor cheii încă trece. Ultima instrucțiune e cea care respinge modificarea. Dacă ai omite copierea, ai consuma cheia când îi calculezi amprenta.

### 4.2. Ce alte condiții poți pune?

Poți cere să treacă un termen. O asemenea restricție se numește *timelock*. [BIP65](https://bips.dev/65/) permite o limită absolută, de pildă o anumită înălțime, adică poziția unui bloc în lanț. [BIP112](https://bips.dev/112/) permite și o întârziere relativă față de confirmarea ieșirii cheltuite.

Poți cere și un secret \(x\) pentru care amprenta SHA-256 este \(y\). Combină două căi de cheltuire într-un **HTLC**, un contract condiționat de amprentă și timp.

```text
 Suma rezervată
     ├──► destinatarul semnează și arată x cu SHA-256(x) = y
     └──► după termen, expeditorul poate semna recuperarea
```

Termenul deschide calea de recuperare. Nu pornește singur o rambursare și nu șterge automat cealaltă cale. Contează ce cheltuire validă intră prima în lanț. Vom calcula sumele și termenele când Ana va plăti printr-un intermediar. [Model de contract](https://bips.dev/199/).

## 5. Cum se pregătește un nod înainte să vină Ana?

### 5.1. Cine îi dă primul număr de telefon?

Pornești un nod pe un calculator nou. Nu cunoști încă niciun vecin. Programul poate întreba servicii de nume de pe internet, numite DNS, care îi întorc adrese de noduri cunoscute. Are și alte puncte de pornire, precum adrese incluse în program. La repornire poate folosi adrese salvate. După conectare, vecinii îi pot comunica alte adrese.

O adresă de rețea îți spune unde poți contacta un calculator. Adresa de plată a lui Bogdan îți spune ce condiție să scrii într-o ieșire. Dacă le confunzi, pare că trebuie să găsești telefonul lui Bogdan pe internet înainte să-i poți plăti. Telefonul lui poate fi închis.

```text
 Adrese salvate ──╮
 Răspuns DNS ─────┼──► încerci conexiuni ──► vecini
 Adrese incluse ──╯                            │
                       alte adrese ◄───────────╯
```

La deschiderea unei conexiuni, ambele părți trimit `version`, unde anunță versiunea protocolului și servicii disponibile. Prin `verack` confirmă primirea mesajului de prezentare. `getaddr` cere adrese, iar `addr` poate aduce răspunsul. Un vecin îți oferă informații pe care le poți verifica. Nu primește dreptul să decidă soldul Anei. [Descoperirea vecinilor și conversația inițială](https://developer.bitcoin.org/devguide/p2p_network.html#peer-discovery).

### 5.2. Cum verifici un registru primit de la străini?

Fiecare bloc are un rezumat de început, **antetul**. În el găsești, între altele, amprenta antetului precedent și o amprentă care depinde de tranzacții. Ca să producă un antet acceptabil, minerii încearcă variante până când amprenta, citită ca număr, nu depășește un prag. Aceasta este **dovada muncii**.

Prima aducere la zi se numește **sincronizare inițială**. În metoda *headers-first*, ceri întâi antetele. Așa poți compara istorii candidate înainte de a descărca toate paginile.

```text
 getheaders ──► headers ──► verifici legăturile și munca
                                      │
                                      ▼
                         ceri blocurile care lipsesc
                                      │
                                      ▼
                         verifici plățile în ordine
                                      │
                                      ▼
                         refaci lista ieșirilor libere
```

Munca atribuită unui bloc depinde de cât de exigent era pragul. Pentru o porțiune comună poți omite aceeași sumă din ambele comparații. Presupune că după despărțire fiecare bloc valorează 4 unități de muncă în machetă. O ramură adaugă \(4+4=8\), cealaltă \(4+4+4=12\). Alegi a doua dacă blocurile ei sunt valide. În general aduni contribuțiile \(w_i\) ale blocurilor, \(W=\sum_i w_i\). Numărarea paginilor dă același clasament când contribuțiile sunt egale. [Sincronizarea după antete](https://developer.bitcoin.org/devguide/p2p_network.html#headers-first) și [regula lanțului](https://developer.bitcoin.org/devguide/block_chain.html#block-chain-overview).

Un antet convingător nu îți arată dacă Ana a cheltuit o ieșire inexistentă. Pentru asta descarci blocurile și aplici regulile. Descriem verificarea de la început. În practică există optimizări precum `assumevalid`, care în anumite condiții permite omiterea unor verificări istorice de semnături. [Explicația Bitcoin Core](https://bitcoincore.org/en/releases/0.14.0/#assumed-valid-blocks).

### 5.3. Ce rămâne după ce citești o pagină?

Ține pe masă doar fișele care mai pot fi folosite. Această colecție este **setul UTXO**. La fiecare tranzacție obișnuită scoți fișele folosite și introduci ieșirile noi care pot fi cheltuite. Mai întâi verifici că fișele cerute există și că nu ceri aceeași fișă de mai multe ori.

Dacă \(a\) e numărul de fișe înainte, \(c\) câte consumi și \(p\) câte adaugi, obții \(a'=a-c+p\). Urmărește doar bucata de registru din desen, atunci când T va fi confirmată.

```text
 Înainte                       După
 (U,0)  50 000                 (T,0)  20 000
                               (T,1)  29 580
```

\[
a'=1-1+2=\boxed{2},\qquad 20\,000+29\,580=49\,580.
\]

Ai mai multe rânduri și mai puțini sat pe ele. Comisionul se contabilizează separat în bloc. Până când T ajunge într-un bloc acceptat, în setul confirmat încă figurează \((U,0)\).

### 5.4. Câte feluri de noduri sunt?

Întreabă separat ce verifică un calculator, ce păstrează și dacă încearcă să producă blocuri. Același calculator poate apărea pe mai multe rânduri.

| Rol | Ce verifică | Ce păstrează sau ce îi lipsește |
|---|---|---|
| Nod complet | Aplică regulile de validitate ale blocurilor și tranzacțiilor | Menține starea necesară verificării, inclusiv setul UTXO. |
| Nod complet cu istoric tăiat, *pruned* | Verifică și blocurile pe care le va șterge | Păstrează starea și blocuri recente. Pentru o recitire veche poate avea nevoie de descărcare. |
| Nod de arhivă | În exemplul nostru, aceleași verificări complete | Păstrează și blocurile vechi. Căutarea rapidă după orice identificator poate cere un index separat. |
| Client ușor | În varianta clasică, verifică antete și dovada că plata apare într-un bloc | Nu reface toate cheltuirile. Depinde de informațiile primite pentru a descoperi plăți. |
| Nod de minerit | În configurația cu nod complet, verifică lanțul și construiește pagini candidate | Poate delega încercările unor aparate specializate. Un aparat care calculează amprente nu face singur toate verificările. |

La clientul ușor, dovada de includere este o listă de amprente cu care refaci rezumatul tranzacțiilor din antet. Vezi [arborele de amprente](crypto.html), [filtrele pentru clienți ușori](https://bips.dev/157/) și [cum funcționează tăierea istoricului](https://bitcoincore.org/en/releases/0.11.0/#block-file-pruning). Unele aplicații de telefon doar întreabă un server ce sold să afișeze. Simplul fapt că vezi soldul nu îți spune ce a verificat aplicația.

## 6. Câte drumuri are mesajul Anei?

### 6.1. Ascultă o singură conversație

Telefonul trimite T nodului A al Anei. Acesta verifică tranzacția și o acceptă în **mempool**, colecția lui locală de tranzacții neconfirmate pe care le păstrează pentru moment. Fiecare nod își alege și reguli locale de acceptare, cum ar fi ce tarif minim admite când rămâne fără spațiu. Aceste reguli se numesc **politici**.

De ce să trimiți vecinului întreaga tranzacție dacă o are deja? Într-o conversație tipică anunți întâi identificatorul.

```text
 Nodul A                                    Nodul C
    │──── inv  „Am T” ─────────────────────────►│
    │◄─── getdata  „Trimite-mi T” ──────────────│
    │──── tx  „Iată tranzacția” ───────────────►│
    │                                           ▼
    │                                verifică și decide
```

`inv` anunță obiecte, `getdata` cere datele, `tx` transportă o tranzacție. Pentru un bloc întreg, răspunsul poate fi `block`. Un nod poate anunța și direct antetul. Prin [blocuri compacte](https://bips.dev/152/) vecinul încearcă să refacă pagina folosind tranzacții pe care le are deja și cere ce îi lipsește. [Catalogul mesajelor](https://developer.bitcoin.org/reference/p2p_networking.html).

Dacă vecinul știe deja de T, poate să nu mai ceară nimic. Dacă o respinge din motive de politică, poate totuși accepta mai târziu un bloc valid care o conține.

### 6.2. Urmărește primul exemplar care ajunge

Numim **gossip** răspândirea din vecin în vecin. În desen, literele sunt calculatoare. M pregătește blocuri, iar telefonul lui Bogdan urmărește nodul G. Fiecare linie permite conversații în ambele sensuri.

```text
           C ───── E ───── M
         ╱         │       │
       A           │       │
         ╲         │       │
           D ───── F ───── G
```

Presupunem că toți acceptă T, iar o rundă ajunge pentru un schimb complet între vecini. Cei care tocmai au primit mesajul îl pot transmite din runda următoare. În realitate, conexiunile au întârzieri diferite, iar anunțurile pot fi amânate sau grupate.

| Runda | Cine află acum | Câte noduri știu deja la sfârșit |
|---|---|---|
| 0 | A | \(1\) |
| 1 | C, D | \(1+2=3\) |
| 2 | E, F | \(3+2=5\) |
| 3 | M, G | \(5+2=7\) |

Cum găsești timpul primei sosiri? Pentru fiecare vecin \(u\) al lui \(v\), iei runda \(d(u)\) în care a aflat și adaugi o traversare. Alegi cea mai mică valoare, fiindcă prima copie e suficientă. Pornind cu \(d(A)=0\), pentru celelalte noduri accesibile ai

\[
d(v)=1+\min_{u\ \text{vecin cu}\ v}d(u).
\]

Până la M, drumul A–C–E–M are 3 muchii. Ultimul nod accesibil află în runda \(\max_v d(v)=\boxed{3}\). Dacă oprești E, rămâne A–D–F–G–M. Acum M așteaptă 4 runde. Dacă oprești și F, mesajul rămâne la A, C și D. Nicio așteptare nu înlocuiește o legătură lipsă.

Oprește întâi un nod din mijlocul desenului interactiv, apoi încearcă să izolezi o parte a rețelei și urmărește unde se oprește plata.

[[DEMO:retea]]

Acum poți explica modul avion. Dacă A și vecinii au primit T, ei o pot transmite mai departe. Dacă telefonul se închide înainte să trimită ceva, nimeni nu poate ghici instrucțiunea semnată.

## 7. De ce două plăți egale pot avea comisioane diferite?

### 7.1. Măsoară locul ocupat

Presupunem că M are mai multe tranzacții decât încap în pagina pe care o pregătește. Vrea să compare comisionul cu locul ocupat. O plată mică ce adună multe rânduri vechi poate necesita mai multe semnături decât o plată mare cu o singură intrare.

[SegWit, descris în BIP141](https://bips.dev/141/#block-size), separă datele martorului și le acordă o pondere diferită. Notează cu \(b\) numărul de octeți în forma fără martor și cu \(t\) numărul lor în forma completă. Regula acordă 4 unități de greutate fiecărui octet de bază și una fiecărui octet suplimentar. Sunt \(t-b\) octeți suplimentari. De aici rezultă

\[
g=4b+(t-b)=3b+t.
\]

Un **octet virtual**, scris vB sau *vbyte*, reprezintă 4 unități de greutate. Dacă ultima grupă nu e plină, o numeri întreagă. Semnele \(\lceil\ \rceil\) spun să rotunjești în sus.

\[
v=\left\lceil g/4\right\rceil.
\]

Construiește o măsurătoare posibilă pentru T. Presupunem o intrare și două ieșiri de tipul ales, numărători scurte și o semnătură de 70 de octeți cu tot cu indicatorul modului de semnare. Lungimea acestei semnături poate varia. [Câmpurile tranzacției](https://developer.bitcoin.org/reference/transactions.html) și [formatul cu martor](https://bips.dev/141/).

| Bucată | Octeți în exemplu |
|---|---|
| Versiune, număr de intrări, număr de ieșiri, termen | \(4+1+1+4=10\) |
| Intrare cu zona de script goală | \(32+4+1+4=41\) |
| Două ieșiri | \(2(8+1+22)=62\) |
| Marcaj și indicator, număr de elemente, lungimi și date | \(2+1+1+70+1+33=108\) |

```text
 Bază       10 + 41 + 62 = 113 octeți  ──► 452 unități
 Supliment                 108 octeți  ──► 108 unități
                                           ───
                                           560 unități
```

Forma completă are \(t=113+108=221\) octeți. Verifică prin cealaltă formulă. \(3\cdot113+221=560\), deci \(v=560/4=140\) vB. Împarte comisionul \(F\) în părți egale pentru fiecare vB și obții tariful \(r\).

\[
r=F/v=420/140=\boxed{3\ \text{sat/vB}}.
\]

Iată de unde venea rezerva Anei. Pentru un tarif ales de 3 sat/vB și o mărime anticipată de 140 vB, portofelul a pus deoparte \(3\cdot140=420\) sat. Dacă semnătura ar ocupa încă un octet, ai \(\lceil561/4\rceil=141\) vB. La același tarif ar trebui \(423\) sat. De aceea contează și măsurarea după semnare.

### 7.2. Dacă Ana schimbă tranzacția

Să presupunem că T așteaptă. Pentru exercițiu, Ana urmărește acum 5 sat/vB. Poate semna o altă tranzacție, T′, care consumă același \((U,0)\). Acest mecanism de înlocuire prin comision se numește **RBF**, de la *replace by fee*.

```text
             ╭──► T    Bogdan 20 000    rest 29 580
 (U,0) ──────┤
             ╰──► T′   Bogdan 20 000    rest 29 300
```

La aceeași mărime presupusă, \(F'=5\cdot140=700\) sat. Diferența \(700-420=280\) sat se ia din rest. Obții \(29\,580-280=29\,300\) sat. Verifică suma prin \(20\,000+29\,300+700=50\,000\).

Un nod poate înlocui T în propria memorie dacă T′ satisface politica lui, inclusiv condițiile pentru costul suplimentar al retransmiterii. [BIP125](https://bips.dev/125/) descrie semnalarea opțională inițială. Există și politici care permit înlocuirea fără acea semnalare, documentate de exemplu în [Bitcoin Core 28.0](https://bitcoincore.org/en/releases/28.0/) și în [sinteza despre RBF](https://bitcoinops.org/en/topics/replace-by-fee/).

Am păstrat plata lui Bogdan prin alegere. O tranzacție concurentă ar putea avea alt destinatar. Odată ce una consumă rândul în lanț, cealaltă nu mai poate intra în același istoric.

### 7.3. Dacă Bogdan cheltuiește încasarea neconfirmată

Revino la T, fără înlocuire. Bogdan poate construi o tranzacție copil care cheltuiește \((T,0)\). Ca să includă copilul, minerul trebuie să pună întâi părintele. De aici numele **CPFP**, *child pays for parent*. [Cum e evaluat pachetul](https://bitcoinops.org/en/topics/cpfp/).

```text
 T  140 vB, 420 sat ──► (T,0) ──► copil 110 vB, ? sat
 └────────────────── împreună 250 vB ────────────────┘
```

Presupunem un copil de \(v_c=110\) vB și un tarif dorit \(r_p=5\) sat/vB pentru pereche. Fie \(F_c\) comisionul copilului. Aduni spațiile și comisioanele înainte să împarți.

\[
r_p=\frac{F+F_c}{v+v_c}
\quad\Longrightarrow\quad
F_c=r_p(v+v_c)-F.
\]

\[
F_c=5(140+110)-420=1\,250-420=\boxed{830\ \text{sat}}.
\]

Dacă Bogdan mută restul către el, îi rămân \(20\,000-830=19\,170\) sat. Verifică \( (420+830)/250=5\). Dacă ar plăti doar \(5\cdot110=550\) sat, media ar fi \(970/250=3{,}88\) sat/vB. Tocmai ai văzut de ce copilul trebuie să acopere și diferența părintelui.

Niciuna dintre metode nu promite un loc în următorul bloc. În firul principal, M include T așa cum a primit-o. Nu s-au produs nici T′, nici copilul.

## 8. Cine produce pagina?

### 8.1. De la nod la aparatul de calcul

Nodul lui M alege tranzacții compatibile, respectă ordinea dependențelor și pregătește o tranzacție specială, numită **coinbase**. Prin ea poate cere cel mult suma de monede noi permisă pentru acel bloc, numită subvenție, plus comisioanele. Dacă celelalte comisioane însumează \(L\) și subvenția este \(S\), includerea lui T ridică plafonul de la \(S+L\) la \(S+L+420\) sat.

Un **ASIC** este un circuit construit pentru un calcul specializat. Aici încearcă multe variante de antet. Aparatul poate face enorm de multe încercări fără să găsească o pagină bună. De aceea mai mulți participanți își pot reuni munca într-un **pool**, un grup care distribuie sarcini și împarte veniturile după o regulă convenită.

```text
 Nod complet ──► pagină candidată ──► coordonatorul grupului
                                             │
                              sarcini        ▼
                                     aparate specializate
                                             │
                           rezultate         ▼
                     verificare la coordonator
                           │
                           └──► dacă trece pragul rețelei,
                                blocul pleacă spre vecini
```

[Stratum](https://stratumprotocol.org/specification/05-mining-protocol/) este o familie de protocoale pentru schimbul de sarcini și rezultate. Un grup poate stabili un prag mai ușor de atins decât cel al rețelei. O dovadă care satisface pragul grupului se numește *share*. Ea permite măsurarea statistică a muncii între două blocuri reușite. [Mineritul în grup](https://developer.bitcoin.org/devguide/mining.html#pool-mining).

### 8.2. Ce măsoară un share?

Pe tablă înlocuiește amprentele reale cu numere de la 0 la 999, toate la fel de probabile. Grupul acceptă valori cel mult 99, iar rețeaua cel mult 1. Numără și zero.

| Rezultat | Grupul îl acceptă? | Trece pragul rețelei? |
|---|---|---|
| 317 | Nu | Nu |
| 42 | Da | Nu |
| 1 | Da | Da |

Ai \(99-0+1=100\) valori pentru grup și \(1-0+1=2\) pentru rețea. Dintre rezultatele deja acceptate de grup, fracția care trece și al doilea prag este \(2/100=2\%\). Este o proporție în model. Nu înseamnă că după 50 de share-uri apare obligatoriu un bloc.

Într-un contract cu [plată fixă pe share](https://en.bitcoin.it/wiki/Mining_pool_reward_FAQ), presupune un tarif fictiv \(p=6\) sat pe rezultat acceptat de dificultate egală. Dacă aparatul a trimis 125 de rezultate și 5 au fost respinse, rămân \(q=125-5=120\). Aduni tariful de \(q\) ori.

\[
P=q p=120\cdot6=\boxed{720\ \text{sat}}.
\]

Suma ține de contractul grupului. Nu poți identifica cei 420 sat ai Anei cu plata unui anumit aparat.

### 8.3. Cât costă o zi de funcționare?

Presupune că în aceeași zi aparatul consumă constant \(3\,000\) wați la priză. O mie de wați înseamnă un kilowatt, deci puterea este \(p_e=3\) kW. În fiecare oră adaugi 3 kilowați-oră la contor. Pentru \(t=24\) ore și un preț ipotetic \(c=0{,}80\) lei pe kilowatt-oră obții

\[
E=p_e t=3\cdot24=72\ \text{kWh},\qquad
C=Ec=72\cdot0{,}80=\boxed{57{,}60\ \text{lei}}.
\]

Nu am inclus răcirea externă, achiziția aparatului sau întreruperile. Nu poți scădea lei din satoshi. Acest calcul măsoară doar factura ipotetică a aparatului. Ar fi greșit s-o atribui integral tranzacției T. Încercările vizează antetul întregii pagini.

## 9. Când vede Bogdan o confirmare?

### 9.1. Cine are ultimul cuvânt asupra blocului?

M găsește un antet bun și anunță blocul. Nodul G verifică legătura cu trecutul, pragul, rezumatul tranzacțiilor și regulile fiecărei cheltuieli. Verifică și limitele blocului și recompensa cerută. Poate face asta chiar dacă nu avea T în memorie.

Dacă pagina intră în lanțul activ al lui G, acesta actualizează setul UTXO și scoate T din mempool. Elimină și cheltuielile devenite incompatibile. Acum vede Bogdan prima **confirmare**. Numărăm blocul care conține plata și toate blocurile construite peste el.

```text
 Înălțime         899        900        901        902
                   ● ───────► ● ───────► ● ───────► ●
                              T
 Confirmări        0          1          2          3
```

Alegem înălțimi fictive pentru o rețea de exercițiu. Dacă T e în blocul de la înălțimea \(h\) și vârful e la \(H\), ai \(H-h\) treceri între pagini. Mai numeri pagina de pornire.

\[
K=H-h+1=902-900+1=\boxed{3}.
\]

Formula cere ca blocul să fie în lanțul activ. Fără includere, ai zero confirmări chiar dacă foarte mulți vecini au T.

### 9.2. Ce se întâmplă dacă apar două pagini deodată?

```text
                ╭──► 900 cu T ───► 901
 899 ───────────┤
                ╰──► 900 fără T ─► 901 ─► 902
```

Revino la comparația cu 4 unități de muncă pe bloc. Sus ai 8, jos 12. Dacă toate blocurile sunt valide, nodul trece pe ramura de jos. Această schimbare se numește **reorganizare**. Nodul desface efectele paginilor abandonate și aplică paginile noi. Dacă T lipsește din toată ramura câștigătoare, Bogdan pierde confirmările respective. T poate reveni în memorie dacă rămâne admisibilă. Dacă altă tranzacție a consumat \((U,0)\), nu mai poate fi inclusă acolo.

De aceea contează paginile de deasupra. Ca să schimbi trecutul, trebuie să recuperezi și munca acumulată între timp. [Articolul Bitcoin, secțiunile despre rețea și calcule](https://bitcoin.org/bitcoin.pdf).

### 9.3. Ce înseamnă „atacul de 51%”?

Măsori încercările pe secundă, nu calculatoarele care declară că votează cu tine. Presupune că un grup face 51 din fiecare 100 de încercări în medie, la aceeași dificultate. Ceilalți fac \(100-51=49\). La 100 de blocuri găsite în total, modelul dă în medie \(100\cdot0{,}51=51\) pentru grup și \(100\cdot0{,}49=49\) pentru rest. Diferența medie e 2 blocuri, cu fluctuații de la o serie la alta.

Numele descrie o majoritate a puterii de calcul. O asemenea majoritate susținută poate favoriza o istorie concurentă, exclude plăți sau încerca să anuleze o plată proprie printr-o cheltuire incompatibilă. Nu poate semna în locul Anei, impune o recompensă peste plafon ori obliga un nod complet să accepte o pagină invalidă. Nici o minoritate nu are probabilitate zero de a recupera o distanță mică. Vezi [calculul pentru ramuri concurente](crypto.html).

## 10. Cum se schimbă regulile dacă fiecare verifică singur?

Un [BIP](https://bips.dev/3/) oferă un text comun pe care oamenii îl pot discuta, implementa și testa. Publicarea unei propuneri nu schimbă programele de pe calculatoarele vecinilor. Întreabă ce se întâmplă când același bloc ajunge la programe cu reguli diferite.

```text
 Bloc candidat ──┬──► regulile vechi ──► acceptat sau respins
                 └──► regulile noi ────► acceptat sau respins
```

Fă un joc cu pagini care poartă o literă. Înainte sunt permise A, B și C. Schimbă regula și numără ce rămâne.

| Regulă nouă în joc | Ce observi | Denumire |
|---|---|---|
| Sunt permise A și B | \(3-1=2\) variante. Orice pagină nouă permisă trece și vechiul test. | *Soft fork*, restrângere compatibilă în acest sens |
| Sunt permise A, B, C și D | \(3+1=4\) variante. D trece doar testul nou. | *Hard fork*, schimbare incompatibilă cu testul vechi |

Un *hard fork* poate și elimina variante. Criteriul este că există blocuri admise de regulile noi pe care cele vechi le resping. O despărțire durabilă cere ca participanți să continue ambele istorii. O bifurcație temporară produsă de blocuri simultane poate apărea și când regulile sunt identice.

[SegWit](https://bips.dev/141/) a introdus regulile martorului folosite la T printr-un *soft fork*. Un nod vechi putea accepta blocul fără să aplice toate verificările noi. Compatibilitatea are deci un preț pentru cel rămas în urmă.

[Taproot](https://bips.dev/341/) este tot un *soft fork*. O ieșire poate fi cheltuită printr-o semnătură pentru cheia de ieșire sau prin dezvăluirea unei condiții alese și a dovezii că făcea parte din angajamentul inițial. Celelalte condiții pot rămâne ascunse. Vezi și [regulile Tapscript](https://bips.dev/342/).

Bitcoin Cash este exemplul unei despărțiri prin reguli incompatibile. La [1 august 2017](https://www.coinbase.com/en-gb/blog/buy-sell-send-and-receive-bitcoin-cash-on-coinbase) s-a separat de Bitcoin. Un trecut comun nu înseamnă că o plată făcută ulterior pe un lanț apare automat pe celălalt. Alte modele de reguli apar în [partea despre altcoinuri și contracte](altcoin.html).

## 11. Aceeași excursie, de data aceasta prin Lightning

### 11.1. Cum schimbi soldul fără să publici fiecare plată?

Întoarce-te la început. Bogdan așteaptă tot \(20\,000\) sat. În versiunea aceasta Ana are deja bani într-un **canal de plată**. Nu am cheltuit și rândul \((U,0)\) prin T. Comparăm două situații inițiale diferite care permit plata aceleiași sume.

Imaginează-ți că Ana și Dana au pus bani într-o ieșire comună, printr-o tranzacție de deschidere înregistrată în Bitcoin. Fiecare are o tranzacție semnată care îi permite să închidă canalul potrivit unei împărțiri convenite. Aceasta se numește **tranzacție de angajament**. Între deschidere și închidere pot schimba împărțirea semnând o stare nouă. O rețea de astfel de canale se numește **Lightning**.

```text
 Registrul Bitcoin       ieșire comună de finanțare
                                      │
 În canal                împărțire convenită acum
                                      │
                         împărțire actualizată
                                      │
 Registrul Bitcoin       închidere când e necesar
```

Ce o împiedică pe Ana să publice o împărțire veche în care avea mai mult? În [protocolul de actualizare](https://github.com/lightning/bolts/blob/master/02-peer-protocol.md), după ce primesc angajamentele necesare pentru starea nouă, participanții dezvăluie date care revocă starea precedentă. În [forma cu penalizare](https://github.com/lightning/bolts/blob/master/03-transactions.md), cel care publică o stare veche trebuie să aștepte pentru anumite fonduri. Celălalt poate folosi dovada de revocare în acel interval. De aceea contează supravegherea lanțului, direct sau printr-un serviciu de monitorizare.

Dacă Ana are \(a\) sat și Dana \(d\), capacitatea contabilă a canalului e \(K=a+d\). O mutare de \(z\) sat scade o parte și o crește pe cealaltă.

\[
(a-z)+(d+z)=a+d=K.
\]

Se anulează exact suma mutată. Pentru claritate folosim solduri înainte de costurile închiderii și presupunem că rezervele, limitele și marjele necesare sunt respectate. Într-un canal real nu poți trimite neapărat tot soldul afișat.

### 11.2. Cum îi plătești cuiva cu care nu ai canal?

Ana are canal cu Dana. Dana are alt canal cu Bogdan. Fiecare număr din desen aparține persoanei de lângă el.

```text
 Ana         canalul din stânga         Dana
 50 000 ●─────────────────────────────● 10 000

 Dana        canalul din dreapta        Bogdan
 35 000 ●─────────────────────────────●  5 000
```

Capacitățile sunt \(50\,000+10\,000=60\,000\) și \(35\,000+5\,000=40\,000\) sat. Uită-te mai ales la partea Danei din dreapta. De acolo trebuie să poată pleca banii spre Bogdan. Disponibilul într-un anumit sens se numește **lichiditate direcțională**.

Bogdan alege în privat un șir aleatoriu \(x\), calculează \(y=\operatorname{SHA256}(x)\) și include amprenta în [cererea de plată](https://github.com/lightning/bolts/blob/master/11-payment-encoding.md). Ca să poți verifica un exemplu fără un secret real, scriptul folosește 32 de octeți egali cu 7. Amprenta începe cu `4bb06f8e4e3a7715`. În conversația reală se transmite amprenta completă, iar Bogdan păstrează \(x\) până primește oferta potrivită.

Portofelul Anei caută o rută. Poate afla legăturile publice și tarifele anunțate, dar soldurile exacte din direcția dorită nu sunt toate publice. El pregătește instrucțiuni în straturi, astfel încât fiecare intermediar să poată citi partea de care are nevoie pentru pasul său. [Rutarea în straturi](https://github.com/lightning/bolts/blob/master/04-onion-routing.md).

### 11.3. De ce calculezi de la Bogdan înapoi?

Bogdan trebuie să primească exact \(B=20\,000\) sat. Dana cere, prin ipoteză, o parte fixă de 1 sat și 100 de părți la un milion din ce trimite mai departe. [Regula de tarifare a rutei](https://github.com/lightning/bolts/blob/master/07-routing-gossip.md) lucrează în miimi de satoshi, numite msat. Înmulțești cu \(1\,000\) pentru a trece din sat în msat.

Notează cu \(m\) suma de livrat în msat, cu \(b\) partea fixă și cu \(p\) numărul de părți la milion. O parte e \(m/1\,000\,000\). Iei \(p\) asemenea părți, păstrezi partea întreagă în msat și adaugi baza.

\[
m=20\,000\cdot1\,000=20\,000\,000,\qquad b=1\,000.
\]

\[
f=b+\left\lfloor\frac{mp}{1\,000\,000}\right\rfloor
=1\,000+\frac{20\,000\,000\cdot100}{1\,000\,000}
=3\,000\ \text{msat}=3\ \text{sat}.
\]

Dana trebuie să primească \(20\,000+3=\boxed{20\,003}\) sat. Dacă Ana ar trimite doar \(20\,000\), n-ar mai încăpea și tariful Danei și suma cerută de Bogdan.

### 11.4. De ce expiră mai târziu promisiunea Anei?

Reia contractul cu secret și termen. Folosim aceeași amprentă pe ambele legături. Presupunem că suntem la înălțimea 902, că Bogdan cere o marjă finală de 18 blocuri și că Dana cere încă 40 de blocuri. Sunt ipoteze de exercițiu, nu valori universale. Ignorăm marjele suplimentare pe care le poate adăuga expeditorul.

\[
L_B=902+18=920,\qquad L_D=L_B+40=960.
\]

```text
           20 003 sat, y, 960          20 000 sat, y, 920
 Ana ●────────────────────────► Dana ●────────────────────► Bogdan
     ◄─────────────────────────      ◄─────────────────────
                x                              x
```

Ana oferă Danei un HTLC de \(20\,003\) sat. După ce îl are asigurat, Dana oferă lui Bogdan un HTLC de \(20\,000\) sat. Aceste sume sunt acum rezervate condiționat. Bogdan verifică oferta și dezvăluie \(x\) ca să încaseze. Dana verifică amprenta și poate folosi același \(x\) ca să încaseze de la Ana. Canalele trec la soldurile finale prin noi angajamente.

Dacă Bogdan își cere banii foarte târziu, Dana are o diferență de \(960-920=40\) blocuri pentru a reacționa pe legătura din stânga. Cu termene egale, diferența ar fi zero. Într-o dispută contează și timpul necesar publicării și confirmării tranzacțiilor. Aceste înălțimi sunt praguri ale contractelor, nu promisiuni că o rambursare va fi confirmată exact atunci.

Dacă Bogdan nu arată secretul, participanții pot anula condițiile de comun acord. În lipsa cooperării, există căile de recuperare după termen pe lanț. Sumele pot rămâne indisponibile între timp. [Regulile transferului condiționat](https://github.com/lightning/bolts/blob/master/02-peer-protocol.md#forwarding-htlcs).

### 11.5. Verifică fiecare buzunar

| Parte din canal | Înainte, sat | Operație | După, sat |
|---|---:|---:|---:|
| Ana în stânga | 50 000 | \(-20\,003\) | 29 997 |
| Dana în stânga | 10 000 | \(+20\,003\) | 30 003 |
| Dana în dreapta | 35 000 | \(-20\,000\) | 15 000 |
| Bogdan în dreapta | 5 000 | \(+20\,000\) | 25 000 |

Verifică întâi fiecare canal. \(29\,997+30\,003=60\,000\), iar \(15\,000+25\,000=40\,000\). Acum verifică persoana din mijloc. Dana avea \(10\,000+35\,000=45\,000\) sat și are \(30\,003+15\,000=45\,003\) sat. Diferența e exact tariful. La nivelul celor trei persoane,

\[
-20\,003+3+20\,000=\boxed{0}.
\]

Mută imaginar soldurile din dreapta între ele înainte de plată. Dana ar avea \(5\,000\) sat în direcția în care îi trebuie \(20\,000\). I-ar lipsi \(15\,000\) sat, deși canalul ar avea tot \(40\,000\). Portofelul ar trebui să găsească altă soluție sau plata ar eșua.

În varianta reușită, Bogdan a primit o stare nouă pe care o poate apăra în Bitcoin. Nu așteaptă un bloc separat pentru acest transfer. Deschiderea, închiderea și eventualele dispute folosesc în continuare lanțul.

## 12. Ce afli dacă rulezi propriul nod?

### 12.1. Fă verificarea fără să ai bani în portofel

Îți trebuie un calculator care poate sta conectat, spațiu de stocare, memorie, timp de procesare și o conexiune care permite descărcarea istoricului. Poți face exercițiul fără chei private. Cerințele de disc și durata depind de momentul sincronizării și de aparat. Pentru pașii de instalare consultă [ghidul nodului complet](https://bitcoin.org/en/full-node). Pentru dimensiuni verifică documentația versiunii instalate, fiindcă exemplele din ghid pot fi vechi.

- Descarcă programul din [pagina proiectului Bitcoin Core](https://bitcoincore.org/en/download/) și verifică fișierul conform instrucțiunilor pentru sistemul tău.
- Alege directorul de date. Dacă ai spațiu limitat, poți activa tăierea istoricului înainte de sincronizare. Tot va trebui să descarci și să verifici paginile vechi în modelul descris.
- Pornește aplicația și urmărește conexiunile, antetele și blocurile verificate. Lasă sincronizarea să se încheie înainte să interpretezi soldul.
- Dacă portofelul permite, conectează-l la nodul tău prin interfața compatibilă. Faptul că ambele sunt pornite nu înseamnă că portofelul îl și consultă. Păstrează interfața de administrare inaccesibilă din internet.

```text
 Vecini ──► nodul tău ──► răspuns verificat local ──► portofel
                │
                └──► poate funcționa și fără portofel
```

În [consola Bitcoin Core](https://developer.bitcoin.org/reference/rpc/getblockchaininfo.html), comanda `getblockchaininfo` arată, între altele, `headers`, `blocks` și `initialblockdownload`. Dacă pe tabla noastră ai ajuns cu antetele la 902 și cu blocurile la 900, distanța e \(902-900=2\) blocuri. Egalitatea celor două numere nu dovedește singură că ai vecini bine conectați sau că vezi vârful întregii rețele.

Câștigi posibilitatea de a respinge local datele invalide și de a căuta încasările fără să-i trimiți unui serviciu străin lista de adrese. Simpla validare nu produce o recompensă de minerit, nu îți recuperează cheile pierdute și nu îți garantează anonimatul.

### 12.2. Ce vede un străin?

Deschide T fără etichetele din portofele. Vezi referința la \(50\,000\) sat și ieșirile de \(20\,000\) și \(29\,580\) sat. Poți deduce \(420\) sat comision. Numele Anei, numele lui Bogdan și excursia nu sunt câmpuri obligatorii ale tranzacției.

| Observator | Ce află | Ce rămâne o presupunere |
|---|---|---|
| Cine citește lanțul | Sumele, condițiile publicate și legăturile dintre ieșiri și cheltuieli | Care ieșire este restul și cui îi aparține |
| Vecinul care primește T | Conexiunea pe care a văzut mesajul și momentul local | Dacă acel vecin este autorul inițial |
| Dana pe ruta aleasă | Vecinii ei, sumele și termenele locale | Într-o rută mai lungă, identitatea capetelor nu rezultă automat din vecinii direcți |

Dacă Bogdan publică adresa alături de numele său și o refolosește, cititorii pot grupa încasările la acea adresă. Dacă mai târziu Ana combină restul cu o altă ieșire, un observator poate bănui că același portofel le controlează. O tranzacție construită împreună de mai multe persoane poate contrazice această presupunere. Adresele noi reduc unele legături evidente. Istoricul vechi rămâne vizibil. [Intimitatea în Bitcoin](https://bitcoin.org/en/protect-your-privacy).

### 12.3. Cum poți fi izolat chiar dacă ai conexiuni?

Într-un atac **Sybil**, același operator se prezintă prin multe identități. Într-un atac **eclipse**, adversarul ajunge să controleze toate sursele relevante prin care victima vede rețeaua. Primul poate ajuta la realizarea celui de-al doilea. [Studiul despre izolarea nodurilor Bitcoin](https://www.usenix.org/conference/usenixsecurity15/technical-sessions/presentation/heilman).

```text
 Ce vezi tu                 Cine se află în spate

 vecin C ──╮                C ──╮
           ├── nodul tău        ├── același operator
 vecin D ──╯                D ──╯
```

La A ai desenat 2 conexiuni. Dacă C și D sunt controlate împreună, ai un singur operator în spatele lor, iar dacă el ascunde T, ai zero căi sincere pentru ea prin acești vecini. Poți primi pagini vechi perfect valide și să nu afli de cele mai noi.

Ajută diversitatea conexiunilor și a rețelelor din care provin, păstrarea mecanismelor automate de alegere a vecinilor și compararea vârfului cu surse independente când suspectezi o întârziere. Evită să depinzi exclusiv de o listă dată de un singur necunoscut. Validarea locală îți spune dacă o pagină primită respectă regulile. Nu îți poate arăta o pagină pe care nimeni nu ți-a transmis-o.

## 13. Refă excursia cap la cap

### 13.1. Pune numerele pe săgeți

```text
                         Bogdan cere 20 000 sat
                                   │
             ╭─────────────────────┴────────────────────╮
             ▼                                          ▼
       Prin registru                              Prin canale
       (U,0) 50 000                               Ana are 50 000
             │                                          │
       T semnată, 140 vB                          rezervă 20 003
       comision 420                                     │
       rest 29 580                                      ▼
             │                                    Dana ia 3 net
             ▼                                          │
       A ──► C ──► E ──► M                              ▼
       A ──► D ──► F ──► G                        Bogdan ia 20 000
             │                                          │
       T în blocul 900                            secretul revine
             │                                          │
             ▼                                          ▼
       vârf la 902                                solduri actualizate
       3 confirmări                               Ana are 29 997
```

În stânga, A verifică semnătura și ieșirea disponibilă, apoi ține T în mempool. După 3 runde ajunge și la G și la M. G o poate arăta lui Bogdan înainte ca M să termine pagina. Când G acceptă blocul 900, înlocuiește rândul vechi cu cele două rânduri noi. Pagina 902 aduce numărul de confirmări la 3.

În dreapta, Dana rezervă suma spre Bogdan până la pragul 920 și poate cere suma de la Ana pe legătura cu pragul 960. Secretul se întoarce, iar soldul lui Bogdan trece de la \(5\,000\) la \(25\,000\) sat.

| Ce compari | Prin bloc | Prin canale deja deschise |
|---|---:|---:|
| Cât pierde Ana în exemplu | 20 420 sat | 20 003 sat |
| Cât câștigă Bogdan | 20 000 sat | 20 000 sat |
| Diferența | 420 sat | 3 sat |
| Ce verifică Bogdan la sfârșit | Includerea în lanțul activ | Actualizarea încheiată a canalului |

În aceste ipoteze, diferența dintre costurile Anei e \(420-3=417\) sat. Nu ai inclus deschiderea și închiderea canalelor. Din acest exemplu nu poți deduce un tarif general pentru niciuna dintre metode.

### 13.2. Foaia de formule

| Ce vrei să afli | Calculul |
|---|---|
| Bitcoin din satoshi | \(B_{\rm BTC}=B_{\rm sat}/10^8\) |
| Sold din ieșiri disponibile | \(S=\sum_i u_i\) |
| Rest și comision | \(R=I-B-F,\quad F=I-B-R\) |
| Șiruri posibile, control și cuvinte | \(2^E,\quad C=E/32,\quad N=(E+C)/11\) |
| Indice întărit și cheie derivată validă | \(i'=2^{31}+i,\quad k'=(k+t)\bmod n\) |
| Perechi de chei distincte din \(j\) | \(j(j-1)/2\) |
| Testul amprentei cheii și testul secretului | \(H(P)=h,\quad \operatorname{SHA256}(x)=y\) |
| Muncă adunată și număr de ieșiri | \(W=\sum_i w_i,\quad a'=a-c+p\) |
| Runda primei copii și a ultimei sosiri | \(d(A)=0,\quad d(v)=1+\min_{u\sim v}d(u),\quad \max_v d(v)\) |
| Greutate, mărime și tarif | \(g=3b+t,\quad v=\lceil g/4\rceil,\quad r=F/v\) |
| Înlocuire la tarif nou | \(F'=r'v',\quad R'=I-B-F'\) |
| Comisionul copilului | \(F_c=r_p(v+v_c)-F\) |
| Plafonul recompensei | \(S+\sum_i F_i\) |
| Fracția de share-uri sub pragul rețelei | \((T_{\rm rețea}+1)/(T_{\rm grup}+1)\) pentru praguri incluzive |
| Plată pe share, energie și cost | \(P=qp,\quad E=p_e t,\quad C=Ec\) |
| Confirmări și distanță între înălțimi | \(K=H-h+1,\quad \Delta=H-h\) |
| Blocuri așteptate din \(j\) la fracția \(q\) | \(jq\) |
| Capacitate și mutare | \(K=a+d=(a-z)+(d+z)\) |
| Tarif de rutare în msat | \(f=b+\lfloor mp/10^6\rfloor\) |
| Praguri pe rută | \(L_B=H+\Delta_B,\quad L_D=L_B+\Delta_D\) |

Literele au sensul din fiecare exercițiu. În rândul despre praguri, \(T\) desemnează cea mai mare valoare admisă. În rândul despre vecini, \(u\sim v\) spune că există o legătură directă. Maximul se ia pe nodurile accesibile.

### 13.3. Repetă calculele

Rulează `python3 verifica_retea.py` din directorul cu scriptul. Nu are nevoie de internet. Compară întâi rundele, apoi modifică pe hârtie un singur tarif și verifică ce sold ar trebui să se schimbe. Scriptul verifică aritmetica și exemplele de codificare. Semnătura din stivă este reprezentată prin rezultatul testului ei, iar rețeaua printr-un desen cu pași egali.

[[SCRIPT:verifica_retea.py]]

## 14. Ce să-ți amintești când închizi caietul

Imaginează-ți că organizezi excursia. Primești pe telefon fotografia unei chitanțe. O trimiți colegilor. Acum mai mulți oameni au văzut-o, dar în caietul de cheltuieli încă nu ai trecut nimic.

Deschizi caietul, verifici chitanța și cauți dacă ai mai decontat-o. Abia apoi o treci pe pagină. Dacă același coleg îți trimite fotografia din nou, găsești deja rândul folosit.

Cu un coleg cu care împarți des cheltuieli poți ține și o foaie semnată de amândoi. După fiecare cumpărătură actualizați cât îi revine fiecăruia. La final folosiți ultima împărțire. În Lightning, contractele și termenele îți dau și o cale de a cere respectarea împărțirii când colegul nu mai cooperează.

Întoarce-te la vibrația de la început. **„Am văzut mesajul”, „am verificat pagina” și „am actualizat împărțirea” sunt trei răspunsuri la întrebări diferite.** Acum știi ce să întrebi când pe ecran scrie „primit”.

