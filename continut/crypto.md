# Bitcoin de la un bit la blocul minat

## 1. Ana apasă „Trimite”

Ești lângă Bogdan. Pe telefonul lui apare o plată de 2 monede de la Ana. Pe masă ai un al doilea telefon. Copiezi pe el fișierul care descrie plata. Acum ai două fișiere identice. Are Bogdan 4 monede?

Încearcă ceva mai subtil. Ana avea 5 monede. În timp ce telefonul lui Bogdan primește mesajul, altcineva primește o instrucțiune diferită, scrisă tot de Ana, care folosește aceleași 5 monede. Ambele instrucțiuni sunt autentice.

**Cum pot două calculatoare care au primit mesajele în ordine diferită să cadă de acord care bani mai pot fi cheltuiți, fără să întrebe o bancă?**

Ca să răspunzi, desparte întrebarea în două. Cine a autorizat plata? Și mai erau banii disponibili când a venit rândul ei?

```text
       O plată mai veche îi lasă Anei 5 monede
                         │
                         ▼
           Ana scrie ce vrea să facă
                         │
          ┌──────────────┴──────────────┐
          ▼                             ▼
   Cum ai scris mesajul?         Cine îl autorizează?
   Calculezi o amprentă         Ana folosește un secret
          │                             │
          └──────────────┬──────────────┘
                         ▼
           Verifici semnătura și banii
                         │
                         ▼
           Grupezi plățile într-o pagină
                         │
                         ▼
           Legi pagina de cea precedentă
                         │
                         ▼
           Cauți o amprentă suficient de mică
                         │
                         ▼
           Fiecare verifică pagina primită
                         │
                         ▼
           Actualizezi lista banilor disponibili
```

O pagină se numește **bloc**. Colecția ordonată de pagini este registrul. Un calculator care verifică el însuși regulile este un **nod complet**. Poți avea oricâte copii ale registrului. În fiecare copie corectă, dreptul de a cheltui aceleași 5 monede dispare o singură dată.

O să construiești o pagină pe care o poți verifica integral. Vom folosi funcția reală de calcul al amprentelor din Bitcoin, dar numere mici pentru semnătură și texte scurte pentru plăți. Tot ce ține de această machetă rămâne pe hârtie sau în script. Nu trimite bani la șirurile din exemplu.

## 2. Unde sunt cele 5 monede?

### 2.1. Ce găsești când deschizi registrul

Caută plata veche. Are o linie care spune, în esență, „5 monede pot fi cheltuite de cine îndeplinește condiția Anei”. O astfel de linie se numește **ieșire**. Cât timp nimeni n-a consumat-o, este o ieșire necheltuită. În engleză, *unspent transaction output*, prescurtat UTXO.

Dă-i liniei numele scurt U0. În Bitcoin o identifici prin identificatorul tranzacției care a creat-o și poziția în lista de ieșiri, numărată de la zero. Ai nevoie de ambele. O singură plată poate lăsa bani mai multor destinatari, chiar și sume identice.

O **tranzacție** e instrucțiunea care consumă ieșiri vechi și creează altele. Trimiterea la o ieșire veche se numește **intrare**.

```text
 Înainte                  Plata Anei                După

 U0 ● 5,00 ──────────────► consumată ─────┬──────► ● 2,00 Bogdan
                                         │
                                         └──────► ● 2,99 Ana

                          Diferența de 0,01 este comisionul.
```

Imaginează-ți că plătești cu o bancnotă. Dai bancnota întreagă. Dacă trebuie să primești rest, ai nevoie de ceva care să se întoarcă la tine. La fel aici, U0 dispare cu totul. Restul este o ieșire nouă.

### 2.2. Unde treci comisionul?

Notează cu \(I\) suma intrărilor, cu \(B\) plata lui Bogdan, cu \(R\) restul și cu \(F\) comisionul. Împarte suma disponibilă între cele trei destinații.

\[
I=B+R+F.
\]

Scade din ambele părți întâi plata, apoi comisionul.

\[
I-B=R+F,\qquad \boxed{R=I-B-F=5-2-0{,}01=2{,}99}.
\]

Acum ia locul celui care verifică. Vezi doar intrarea și ieșirile. Poți afla singur cât a lăsat Ana drept comision.

\[
\boxed{F=I-(B+R)=5-(2+2{,}99)=0{,}01}.
\]

| Ce scrie Ana la rest | Totalul ieșirilor | Ce deduci |
|---|---|---|
| 2,99 | 4,99 | Comision de 0,01 |
| Omite ieșirea de rest | 2,00 | Comision de 3,00 |
| 3,01 | 5,01 | Plata creează bani și e invalidă |

Înțelegi acum de ce un program care uită restul poate face o greșeală costisitoare chiar și cu o semnătură impecabilă.

### 2.3. Ce scriem efectiv în calculator

În machetă împarți o monedă în 100 de unități. Lucrezi numai cu numere întregi. În Bitcoin unitatea mică se numește *satoshi*. Un bitcoin are \(10^8\) satoshi.

| Destinație | Monede | Unități în machetă | Satoshi dacă moneda este BTC |
|---|---:|---:|---:|
| U0 | 5 | 500 | 500 000 000 |
| Bogdan | 2 | 200 | 200 000 000 |
| Ana | 2,99 | 299 | 299 000 000 |
| Comision | 0,01 | 1 | 1 000 000 |

Presupunem că registrul cunoaște deja valoarea și condiția lui U0. B și A sunt nume scurte pentru condițiile de plată ale lui Bogdan și ale Anei. Separăm câmpurile cu o bară verticală. Mesajul exact, fără spațiu sau rând nou la sfârșit, este `U0|B=200|A=299`.

În Bitcoin există reguli precise pentru transformarea câmpurilor în octeți. Această operație se numește **serializare**. De ce să fim atât de stricți? Tu poți citi „2” și „2,00” ca aceeași sumă. Calculatorul vede șiruri diferite. Hai să vezi ce vede el.

## 3. Mărește prima literă până vezi biții

### 3.1. Ce valoare are un întrerupător?

Un întrerupător are două stări. Le scriem 0 și 1. O astfel de alegere este un **bit**. Dacă mai pui un întrerupător, fiecare configurație veche poate continua în două feluri.

```text
                     început
                    ╱       ╲
                   0         1
                  ╱ ╲       ╱ ╲
                 00 01     10 11
```

Fiecare poziție dublează numărul de posibilități. Cu \(b\) biți ai \(2^b\) șiruri. Un **octet** înseamnă 8 biți. Ai \(2^8=256\) posibilități, de la 0 la 255 inclusiv.

În scrierea obișnuită, când treci o poziție la stânga, valoarea cifrei se multiplică cu zece. În baza doi se dublează. Convenția numită ASCII atribuie fiecărui caracter de aici un număr. Pentru U îți dă 85.

```text
 Valoare     128   64   32   16    8    4    2    1
 Bit           0    1    0    1    0    1    0    1
                    │         │         │         │
 Contribuție       64        16         4         1
```

\[
\boxed{01010101_2=64+16+4+1=85}.
\]

Cifra scrisă „0” din U0 are codul 48. Un octet cu toți biții stinși ar reprezenta valoarea numerică zero. Dacă le confunzi, schimbi mesajul.

### 3.2. Cum încape un octet în două semne

Împarte cei 8 biți în două grupe egale. O grupă poate lua \(2^4=16\) valori. Folosești cifrele de la 0 la 9, apoi literele a, b, c, d, e, f pentru valorile de la 10 la 15. Ai inventat scrierea **hexazecimală**.

\[
0101\;0101_2=55_{16}=5\cdot16+5=85.
\]

| Caracter | Biți | Hexazecimal |
|---|---|---|
| U | 01010101 | 55 |
| 0 | 00110000 | 30 |
| Bara verticală | 01111100 | 7c |
| B | 01000010 | 42 |
| = | 00111101 | 3d |
| 2 | 00110010 | 32 |
| A | 01000001 | 41 |
| 9 | 00111001 | 39 |

Pune octeții unul după altul. Citește pe verticală dacă vrei să verifici corespondența.

```text
 U  0  │  B  =  2  0  0  │  A  =  2  9  9
 55 30 7c 42 3d 32 30 30 7c 41 3d 32 39 39
```

Ai \(14\) octeți, deci \(14\cdot8=112\) biți. Acesta e materialul pe care îl vei semna.

### 3.3. Cum compari două șiruri fără să le transformi în numere

Pentru fiecare coloană întrebi „diferă?”. Scrii 1 dacă da și 0 dacă nu. Operația se numește **XOR** și se notează \(\oplus\). Vom mai folosi ȘI, care cere ca ambii biți să fie 1, și NU, care inversează un bit.

| \(x\) | \(y\) | \(x\oplus y\) | \(x\land y\) | \(\neg x\) |
|---:|---:|---:|---:|---:|
| 0 | 0 | 0 | 0 | 1 |
| 0 | 1 | 1 | 0 | 1 |
| 1 | 0 | 1 | 0 | 0 |
| 1 | 1 | 0 | 1 | 0 |

Ia primii doi octeți ai plății.

```text
 U       01010101
 0       00110000
         ────────
 XOR     01100101    64 + 32 + 4 + 1 = 101
```

Numără cifrele 1 din rezultat. Ai găsit patru poziții diferite. O să folosim exact testul acesta pe amprente.

### 3.4. Ce se întâmplă cu biții care ies pe margine

Ia cifra „2”. Mută toți biții cu o poziție spre dreapta. Ca să vezi bine diferența dintre două reguli, încearcă apoi cu „3”.

```text
                        inițial      după mutare
 2   deplasare          00110010  ──► 00011001
 2   rotație            00110010  ──► 00011001

 3   deplasare          00110011  ──► 00011001
 3   rotație            00110011  ──► 10011001
                                      ▲
                                      └── ultimul bit s-a întors
```

La deplasare pierzi bitul din dreapta și introduci zero din stânga. La rotație îl aduci înapoi. Pentru un șir de \(b\) biți, ultimii \(j\) biți reprezintă restul împărțirii la \(2^j\). Ca să-i muți în față îi înmulțești cu \(2^{b-j}\). Ceilalți biți formează câtul întreg, scris cu simbolul \(\lfloor\ \rfloor\).

\[
\boxed{R_j(x)=\left\lfloor\frac{x}{2^j}\right\rfloor+
(x\bmod 2^j)2^{b-j}}.
\]

Pentru „3”, \(51=2\cdot25+1\). Obții \(25+1\cdot128=153\). De aici vine primul 1 din ultimul rând.

### 3.5. Adunarea pe un ecran cu lățime fixă

Imaginează-ți un contor de mașină care revine la zero după ultima valoare afișabilă. Un grup de 32 de biți, numit aici **cuvânt**, are \(2^{32}=4\,294\,967\,296\) stări. Scriem \(x\bmod m\) pentru restul nenegativ la împărțirea lui \(x\) la \(m\).

```text
   fffffffe ──► ffffffff ──► 00000000 ──► 00000001
                   └────────── + 2 ───────────┘
```

\[
(4\,294\,967\,295+2)\bmod 2^{32}
=(2^{32}+1)\bmod 2^{32}=\boxed{1}.
\]

Observă diferența față de XOR. La adunare, doi biți 1 produc un transport spre coloana următoare. La XOR scrii zero și te oprești. Acum ai toate operațiile de care ai nevoie ca să urmărești calculul unei amprente.

## 4. Cum îți dai seama că s-a schimbat o cifră?

### 4.1. Două plăți aproape identice

Vrei să poți compara mesaje de orice lungime folosind mereu aceeași cantitate de date. O **funcție hash** primește octeți și produce o amprentă de lungime fixă. Funcția pe care o folosim se numește SHA-256. Noteaz-o cu \(H\). Rezultatul are 256 de biți, adică 32 de octeți sau 64 de cifre hexazecimale.

Repetă calculul pe exact aceiași octeți și vei primi același rezultat. Acum schimbă doar cifra „2” a lui Bogdan în „3”. Păstrează restul Anei neschimbat, ca să izolezi o singură modificare.

```text
 U0|B=200|A=299       2   00110010
      │                   ───────┬
 U0|B=300|A=299       3   00110011
                                 ▲
                            un singur bit
```

Acestea sunt rezultatele complete, în ordinea de mai sus.

```text
4e783b1c8ab38c2ea03299e6be05659eb069fc126bf589583083875379ace6f4
18ccc324aca2bf656a95502fde19663d52d5d5933ab566d624a8256a09e57159
```

Fă XOR între rânduri și numără biții 1. Primul octet dă \(\mathtt{4e}\oplus\mathtt{18}=\mathtt{56}\), adică \(01010110_2\). Sunt deja patru diferențe. După toți octeții ai \(\boxed{115}\) biți schimbați din 256.

Această răspândire se numește **efect de avalanșă**. Pentru două rezultate independente și uniforme te-ai aștepta în medie la \(256/2=128\) diferențe. Media lasă loc pentru variații. Rezultatul nostru e o observație, nu o demonstrație a siguranței funcției.

Scrie mesajul Anei, schimbă cifra de la 200 la 300 și urmărește câți biți își schimbă culoarea.

[[DEMO:avalansa]]

### 4.2. Cum pregătești cei 112 biți

SHA-256 prelucrează bucăți de 512 biți. La sfârșit trebuie să se poată distinge mesajul de completare, chiar dacă mesajul însuși se termină cu zerouri. De aceea adaugi un bit 1, apoi zerouri, iar în ultimele 64 de poziții scrii lungimea inițială în biți. Această completare poartă numele de *padding*.

```text
 ◄────────────────────── 512 biți ───────────────────────►
 ┌──────────────┬───┬─────────────────────┬──────────────┐
 │ mesajul Anei │ 1 │ zerouri             │ lungime      │
 │ 112 biți     │   │ 335 biți            │ 64 de biți   │
 └──────────────┴───┴─────────────────────┴──────────────┘
```

Dacă \(l\) e lungimea inițială și \(t\) numărul de zerouri, alegi cel mai mic \(t\geq0\) pentru care \(l+1+t+64\) este multiplu de 512.

\[
t=512-112-1-64=\boxed{335}.
\]

Primul octet de completare este \(10000000_2=\mathtt{80}\). A consumat deja șapte zerouri. Mai rămân \((335-7)/8=41\) octeți zero înainte de câmpul lungimii. Iar \(112=7\cdot16\), deci ultimul octet este \(\mathtt{70}\).

Citește acum fiecare grupă de patru octeți ca număr, cu octetul cel mai important primul. Ordinea aceasta se numește *big-endian*. Iată toate cele 16 cuvinte, citite pe rânduri.

```text
 55307c42   3d323030   7c413d32   39398000
 00000000   00000000   00000000   00000000
 00000000   00000000   00000000   00000000
 00000000   00000000   00000000   00000070
```

Dacă un mesaj umple deja bucata, adaugi spațiu într-o bucată nouă. Nu ștergi nimic din mesaj ca să încapă lungimea.

### 4.3. De unde vin datele pentru fiecare rundă

O **rundă** este o repetare a aceleiași rețete de amestecare. Avem 64 de runde și deocamdată doar 16 cuvinte. Le numim \(W_0,\ldots,W_{15}\). Pe următoarele le construim din cele anterioare.

Notează cu \(S_j\) deplasarea la dreapta și cu \(R_j\) rotația la dreapta, acum pe 32 de biți. Folosește \(\boxplus\) pentru adunarea cu revenire la zero după \(2^{32}-1\).

\[
\sigma_0(x)=R_7(x)\oplus R_{18}(x)\oplus S_3(x),
\]
\[
\sigma_1(x)=R_{17}(x)\oplus R_{19}(x)\oplus S_{10}(x).
\]
\[
W_i=W_{i-16}\boxplus\sigma_0(W_{i-15})
\boxplus W_{i-7}\boxplus\sigma_1(W_{i-2}).
\]

Pentru \(i=16\) iei pozițiile 0, 1, 9 și 14. Ultimele două conțin zero. Rămâne \(\mathtt{55307c42}\boxplus\sigma_0(\mathtt{3d323030})=\mathtt{4100a96c}\).

Numerele de rotație și pozițiile fac parte din [definiția SHA-256](https://doi.org/10.6028/NIST.FIPS.180-4). Poți deduce rezultatul fiecărei operații. Alegerea exactă a rețetei aparține proiectanților.

### 4.4. Prima rundă, până la ultima coloană de biți

Desenează opt căsuțe, fiecare capabilă să păstreze un cuvânt. Împreună formează **starea**. La începutul primului bloc, rețeta le umple astfel.

```text
    a          b          c          d
 6a09e667   bb67ae85   3c6ef372   a54ff53a

    e          f          g          h
 510e527f   9b05688c   1f83d9ab   5be0cd19
```

De unde apar aceste numere? Iei primele opt numere prime, adică numere mai mari decât 1 divizibile numai cu 1 și cu ele însele. Din rădăcina pătrată a fiecăruia păstrezi partea de după virgulă. Înmulțești cu \(2^{32}\) și păstrezi partea întreagă. Astfel \(a=\lfloor(\sqrt2-1)2^{32}\rfloor\). Pentru constanta \(K_i\) a fiecărei runde faci același lucru cu rădăcini cubice. Prima e \(K_0=\mathtt{428a2f98}\).

Acum pune degetul pe câte o coloană din \(e,f,g\). Dacă bitul lui \(e\) e 1, copiază bitul lui \(f\). Dacă e 0, copiază bitul lui \(g\). Funcția se numește *Choose*, adică „alege”.

\[
\operatorname{Ch}(e,f,g)=(e\land f)\oplus((\neg e)\land g).
\]

De ce merge? Când \(e=1\), prima parte lasă să treacă \(f\), a doua dă zero. Când \(e=0\), rolurile se schimbă.

```text
 e    01010001000011100101001001111111
 f    10011011000001010110100010001100
 g    00011111100000111101100110101011
      ────────────────────────────────
 Ch   00011111100001011100100110001100
```

La dreapta de tot, \(e\) are 1, deci copiezi ultimul 0 al lui \(f\). La stânga de tot, \(e\) are 0, deci copiezi primul 0 al lui \(g\).

Pentru \(a,b,c\) faci un vot. Rezultatul e 1 când cel puțin două intrări sunt 1. Dacă sunt exact două, o singură pereche trece testul ȘI. Dacă sunt trei, trec toate cele trei perechi și \(1\oplus1\oplus1=1\).

\[
\operatorname{Maj}(a,b,c)=(a\land b)\oplus(a\land c)\oplus(b\land c).
\]

Mai trebuie să amesteci coloanele între ele. Rotește același \(e\) în trei feluri și aplică XOR.

```text
 R6    11111101010001000011100101001001
 R11   01001111111010100010000111001010
 R25   10000111001010010011111110101000
       ────────────────────────────────
 XOR   00110101100001110010011100101011
```

\[
\Sigma_1(e)=R_6(e)\oplus R_{11}(e)\oplus R_{25}(e)=\mathtt{3587272b},
\]
\[
\Sigma_0(a)=R_2(a)\oplus R_{13}(a)\oplus R_{22}(a)=\mathtt{ce20b47e}.
\]

Reunește rezultatele în două sume temporare. În prima intră și primele patru caractere din mesajul Anei, prin \(W_0\).

\[
T_1=h\boxplus\Sigma_1(e)\boxplus\operatorname{Ch}(e,f,g)
\boxplus K_0\boxplus W_0,
\]
\[
T_2=\Sigma_0(a)\boxplus\operatorname{Maj}(a,b,c).
\]

```text
   5be0cd19   h                       ce20b47e   amestecul lui a
   3587272b   amestecul lui e       + 3a6fe667   vot
   1f85c98c   alegere                 ────────
   428a2f98   constanta               08909ae5   T2
 + 55307c42   U0|B
   ────────
   48a869aa   T1
```

Păstrezi numai ultimele opt cifre hexazecimale din fiecare sumă. Cele două căsuțe care primesc valori calculate sunt

\[
a'=T_1\boxplus T_2=\mathtt{5139048f},\qquad
e'=d\boxplus T_1=\mathtt{edf85ee4}.
\]

Celelalte copiază valori vechi. Citește toate săgețile ca și cum s-ar mișca simultan.

```text
 T1 + T2 ──► a'     a ──► b'     b ──► c'     c ──► d'
 d  + T1 ──► e'     e ──► f'     f ──► g'     g ──► h'
```

Repetă cu următorul cuvânt și următoarea constantă. După ultima rundă, adună fiecare căsuță cu valoarea ei de la intrarea în bloc, tot pe 32 de biți. Dacă mai ai blocuri, pornești cu această stare. La final alipești cele opt cuvinte. Obții exact amprenta care începe cu `4e783b1c` și se termină cu `79ace6f4`. Scriptul calculează separat rundele și compară toți octeții cu funcția standard din Python.

### 4.5. De ce nu poți citi mesajul din amprentă?

Gândește-te la o bibliotecă în care fiecare carte are un număr de catalog de lungime fixă. Există mai multe texte posibile decât numere de catalog. Două texte distincte cu aceeași amprentă formează o **coliziune**. Existența unor asemenea perechi rezultă din numărare.

Asta explică de ce amprenta singură nu identifică matematic un original unic. Dificultatea practică de a găsi un mesaj care să dea o amprentă impusă este o proprietate distinctă, cerută unei funcții criptografice. Pentru SHA-256 nu se cunoaște o metodă practică generală de inversare. Un mesaj ușor de ghicit rămâne ușor de recunoscut prin comparație. Hash-ul nu ține loc de criptare.

Cât de mare este mulțimea rezultatelor? Fiecare bit dublează numărul de șiruri. Pentru \(2^{256}\), citește cele două rânduri ca un singur număr.

```text
115792089237316195423570985008687907853
269984665640564039457584007913129639936
```

### 4.6. De ce două aniversări comune te surprind

Presupune 365 de zile egal probabile și aniversări independente. Întrebi dacă **oricare două** persoane au aceeași aniversare. E mai simplu să calculezi întâi cazul în care toate sunt diferite.

Prima persoană are voie să aleagă orice zi. Pentru a doua mai sunt 364 de zile bune. Dacă primele două sunt diferite, pentru a treia rămân 363.

\[
P(\text{toate diferite})=1\cdot\frac{364}{365}\cdot
\frac{363}{365}\cdots\frac{365-m+1}{365},
\]

unde \(m\) e numărul persoanelor. Înmulțești fiindcă la fiecare pas păstrezi numai o fracțiune dintre cazurile rămase. Scazi rezultatul din 1.

| Persoane | Șansa să existe o pereche |
|---:|---:|
| 22 | 47,57% |
| 23 | 50,73% |

Cum de treci de jumătate atât de repede? Fiecare dintre cele \(m\) persoane poate forma o pereche cu alte \(m-1\), dar ai numărat fiecare pereche de două ori. Cu 23 de persoane ai deja \(23\cdot22/2=253\) de perechi. Asta e intuiția paradoxului zilei de naștere. La amprente, deosebește aceeași întrebare despre orice pereche de întrebarea dacă un mesaj corespunde unei amprente deja fixate.

Mai rămâne o problemă. Oricine poate calcula o amprentă nouă pentru o plată modificată. Cum legi plata de Ana?

## 5. Cum împarți pe un ceas?

### 5.1. Numere diferite, aceeași poziție

Pe un ceas pornești de la ora 10 și avansezi 5 ore. Acul ajunge la 3. Ai trecut o dată prin capătul cadranului.

```text
                     12
                11    │    1
            10 ●      │       2
          9 ──────────┼───────── ● 3
             8        │       4
                 7    │    5
                      6
```

\[
10+5=15=1\cdot12+3,\qquad 15\equiv3\pmod{12}.
\]

Semnul \(\equiv\) spune că numerele lasă același rest la împărțirea prin modulul indicat. Scade din ele aceeași cantitate și rămân pe aceeași poziție. De pildă, \(-2\equiv10\pmod{12}\). Poți merge două ore înapoi sau zece înainte.

Poți și înmulți. Dacă \(a=b+jm\), atunci \(ac=bc+jmc\). Diferența conține în continuare un număr întreg de ture de lungime \(m\). De aceea poți reduce numerele după fiecare pas al unui calcul lung.

### 5.2. Ce înseamnă împărțirea la 44 pe un ceas cu 67 de poziții?

În curând vei avea de calculat o pantă cu numitorul 44. Vrei să găsești \(u\) astfel încât \(44u\equiv1\pmod{67}\). Îi spui **invers modular**. Dacă îl ai, rezolvi \(44x\equiv12\) înmulțind ambele părți cu \(u\). În stânga rămâne \(x\).

Cum găsești inversul fără să-l ghicești? Aplică algoritmul lui Euclid. Împarte de fiecare dată împărțitorul anterior la restul obținut.

\[
\begin{aligned}
67&=1\cdot44+23,\\
44&=1\cdot23+21,\\
23&=1\cdot21+2,\\
21&=10\cdot2+1.
\end{aligned}
\]

De ce te interesează ultimul 1? Orice divizor comun al lui 67 și 44 divide și diferența lor, 23. Continuând, ar trebui să dividă și 1. Așadar cele două numere nu au alt divizor pozitiv comun. Acum parcurge rândurile invers. Aceasta este partea „extinsă” a algoritmului.

\[
\begin{aligned}
1&=21-10\cdot2\\
 &=21-10(23-21)\\
 &=11\cdot21-10\cdot23\\
 &=11(44-23)-10\cdot23\\
 &=11\cdot44-21(67-44)\\
 &=32\cdot44-21\cdot67.
\end{aligned}
\]

Ultimul termen înseamnă ture complete. Îl poți elimina pe cadran.

\[
\boxed{44^{-1}\equiv32\pmod{67}},\qquad
44\cdot32=1408=21\cdot67+1.
\]

Prin urmare \(12/44\) pe acest ceas înseamnă \(12\cdot32=384=5\cdot67+49\). Păstrează rezultatul **49**.

Pe ceasul obișnuit, \(4x\equiv1\pmod{12}\) nu are soluție. Orice multiplu de 4 rămâne multiplu de 4 după ce scazi ture de 12. De aceea alegem pentru coordonate un modul prim. Fiecare rest nenul va avea invers. O mulțime finită unde poți aduna, scădea, înmulți și împărți la orice element nenul respectând regulile obișnuite se numește **corp finit**.

## 6. Cum poți aduna două puncte?

### 6.1. Începe pe o foaie cu pătrățele

Vrei o operație pe care Ana să o poată repeta de un număr secret de ori și care să dea un rezultat public. Înainte de a lucra cu resturi, desenează în plan curba

\[
\boxed{y^2=x^3+7}.
\]

Alege o valoare pentru \(x\), distanța pe orizontală. Calculează \(x^3+7\). Dacă rezultatul este pozitiv, ai două înălțimi posibile, una pozitivă și alta negativă. Dacă este zero, ai o singură înălțime. Dacă e negativ, nu găsești nicio înălțime reală.

| \(x\) | \(x^3+7\) | \(y\) în plan |
|---:|---:|---|
| −2 | −1 | Niciun punct |
| −1 | 6 | \(\pm\sqrt6\) |
| 0 | 7 | \(\pm\sqrt7\) |
| 1 | 8 | \(\pm\sqrt8\) |
| 2 | 15 | \(\pm\sqrt{15}\) |

[[FIG:curba]]

Desenul este la scară. Forma aceasta se numește **curbă eliptică**. Observă simetria. Dacă \((x,y)\) este pe curbă, și \((x,-y)\) este pe curbă, deoarece pătratul rămâne același.

### 6.2. Ce regulă alegem pentru sumă

Alege două puncte distincte \(P=(x_1,y_1)\) și \(Q=(x_2,y_2)\), cu abscise diferite. Trasează dreapta prin ele. Găsește a treia intersecție \(S\), apoi oglindește-o față de axa orizontală. Prin definiție, punctul obținut este \(P+Q\).

[[FIG:adunare]]

Am păstrat doar dreapta și oglindirea. De ce introduci oglindirea? Vrei ca punctul de pe ramura opusă să joace rolul lui „minus”. Completezi curba cu un punct special \(\mathcal O\), numit punctul de la infinit. Este zero pentru adunarea punctelor.

\[
P+\mathcal O=P,\qquad P+(-P)=\mathcal O.
\]

Dreapta verticală prin două puncte opuse ajunge la acest punct special. Astfel tratezi și situația în care ai fi împărțit la zero. \(\mathcal O\) este un simbol separat de coordonatele obișnuite.

### 6.3. Cum obții coordonatele fără riglă

Panta \(m\) măsoară cu cât urci la o unitate de mers pe orizontală.

```text
                         ● Q
                       ╱ │
                     ╱   │ y₂ − y₁
                   ╱     │
              P ●────────┘
                  x₂ − x₁
```

Dacă mergi \(x_2-x_1\) unități și urci \(m\) pentru fiecare, ai urcat \(m(x_2-x_1)=y_2-y_1\). Împarte la distanța orizontală.

\[
\boxed{m=\frac{y_2-y_1}{x_2-x_1}}.
\]

Dreapta are ecuația \(y=mx+b\), unde \(b=y_1-mx_1\) este înălțimea la care taie axa verticală. La intersecție trebuie să fie adevărate simultan ecuația dreptei și ecuația curbei. Înlocuiește \(y\).

\[
(mx+b)^2=x^3+7,
\]
\[
x^3-m^2x^2-2mbx+7-b^2=0.
\]

Cunoști deja două soluții, \(x_1\) și \(x_2\). Numește-o pe a treia \(x_3\). Poți scrie aceeași expresie ca produsul \((x-x_1)(x-x_2)(x-x_3)\). Ca să produci un termen cu \(x^2\), alegi \(x\) din două paranteze și numărul din a treia. Adunând cele trei variante obții coeficientul \(-(x_1+x_2+x_3)\).

Compară cu \(-m^2\) de mai sus. Rezultă \(x_1+x_2+x_3=m^2\). Înălțimea pe dreaptă este \(y_1+m(x_3-x_1)\). Schimbă-i semnul pentru oglindire.

\[
\boxed{x_3=m^2-x_1-x_2,\qquad y_3=m(x_1-x_3)-y_1}.
\]

Tocmai ai dedus formulele de calcul din regula geometrică. Faptul mai profund că poți grupa adunările în orice ordine se numește asociativitate. Îl folosim ca proprietate a legii de grup a curbei.

### 6.4. Ce faci când cele două puncte coincid?

Vrei \(P+P\), scris \(2P\). Dacă introduci de două ori aceleași coordonate în formulă, obții \(0/0\). În plan, apropie punctul \(Q\) de \(P\). Dreapta lor devine tangenta, adică direcția curbei chiar în \(P\).

Poți găsi panta fără să știi derivate. Scrie ecuația curbei în ambele puncte și scade.

\[
y_2^2-y_1^2=x_2^3-x_1^3.
\]

Desfă diferența de pătrate și diferența de cuburi. Poți verifica ambele identități înmulțind parantezele.

\[
(y_2-y_1)(y_2+y_1)=(x_2-x_1)(x_2^2+x_2x_1+x_1^2).
\]

Izolează panta cât timp punctele sunt încă separate.

\[
\frac{y_2-y_1}{x_2-x_1}=\frac{x_2^2+x_2x_1+x_1^2}{y_2+y_1}.
\]

Acum lasă coordonatele celui de-al doilea punct să se apropie de ale primului. În dreapta apar trei copii ale lui \(x_1^2\) și două ale lui \(y_1\).

\[
\boxed{m=\frac{3x_1^2}{2y_1}},\qquad
\boxed{x_3=m^2-2x_1}.
\]

Pentru \(y_3\) păstrezi formula anterioară. Dacă \(y_1=0\), tangenta e verticală și dublul este \(\mathcal O\).

### 6.5. De pe foaie pe cadranul cu 67 de poziții

Treci acum la coordonate întregi între 0 și 66. Testul devine \(y^2\equiv x^3+7\pmod{67}\). Desenul continuu dispare. Rămân puncte separate. Formulele algebrice se păstrează, cu împărțirea înlocuită de înmulțirea cu inversul modular.

Ia punctul de pornire \(G=(2,22)\). Pe foaia obișnuită, la \(x=2\) aveai \(y^2=15\). Cum poate funcționa 22?

\[
22^2=484=7\cdot67+15,\qquad 2^3+7=15.
\]

Ambele părți ajung la aceeași poziție. Și opusul său are aceeași abscisă, fiindcă \(-22\equiv45\pmod{67}\).

```text
 y
 ▲
45│    ●  −G
  │    │
  │    │   aceleași pătrate modulo 67
22│    ●   G
  │
  └────┬──────────────────────────► x
       2
```

Pe curba folosită de Bitcoin, numită **secp256k1**, ecuația are tot termenul 7. Modulul este \(p=2^{256}-2^{32}-977\). Punctul de pornire este fixat de [specificația SEC 2](https://www.secg.org/sec2-v2.pdf). Înlocuim aici acești parametri ca să poți face operațiile de mână.

### 6.6. Primul punct calculat de tine

Pentru \(2G\) folosești dublarea. Recunoști împărțirea pe care ai pregătit-o?

\[
m=\frac{3\cdot2^2}{2\cdot22}=\frac{12}{44}
\equiv12\cdot32\equiv49\pmod{67}.
\]

\[
x_3=49^2-2\cdot2=2397=35\cdot67+52,
\]
\[
y_3=49(2-52)-22=-2472=-37\cdot67+7.
\]

\[
\boxed{2G=(52,7)}.
\]

Verifică independent dacă ai rămas pe curbă. În stânga ai \(7^2=49\). În dreapta \(52^3+7\equiv49\pmod{67}\). Dacă uitai oglindirea, obțineai coordonata \(-7\equiv60\). Și acel punct este pe curbă, dar este opusul celui căutat.

### 6.7. Adună acum două puncte diferite

Pentru \(3G=2G+G\) mergi de la \((52,7)\) la \((2,22)\). Diferența pe orizontală este \(-50\equiv17\). Cum \(17\cdot4=68=67+1\), inversul este 4.

\[
m=(22-7)\cdot17^{-1}\equiv15\cdot4=60,
\]
\[
x_3=60^2-52-2=3546=52\cdot67+62,
\]
\[
y_3=60(52-62)-7=-607=-10\cdot67+63.
\]
\[
\boxed{3G=(62,63)}.
\]

Pe secp256k1 folosești aceleași formule de pantă, inclusiv cazurile verticale, cu operațiile pe coordonate reduse modulo \(p\) real. N-ai nevoie să desenezi o dreaptă printr-un nor de puncte.

## 7. Dintr-un număr secret apare o cheie publică

### 7.1. Ce anume se repetă

Continuă să adaugi \(G\). Mulțimea de puncte este finită. La un moment dat revii la zero. Primul număr pozitiv \(n\) pentru care \(nG=\mathcal O\) se numește **ordinul** lui \(G\).

```text
  O ──► G ──► 2G ──► 3G ──► ··· ──► 78G ──► O
  ▲                                   │      │
  │                                   −G     │
  └──────────────────────────────────────────┘
```

Scriptul verifică toate perechile de coordonate, găsește 78 de puncte obișnuite și adaugă punctul special. Separat, adună repetat \(G\) și verifică fiecare pas. Prima revenire este la \(\boxed{n=79}\).

Ai acum două cadrane. Dacă le încurci, semnătura nu mai urmează calculele.

| Ce calculezi | Modulul machetei | De ce |
|---|---:|---|
| Coordonate, pante, opusul unui punct | 67 | Acolo este definită ecuația |
| De câte ori aduni punctul de pornire | 79 | După 79 de adunări revii la zero |

De exemplu, \(80G=79G+G=\mathcal O+G=G\). La secp256k1 există aceeași distincție între modulul coordonatelor și ordinul punctului standard. Ordinul real are 256 de biți.

### 7.2. De ce scriem 13 în baza doi

Ana alege drept cheie privată numărul \(d=13\). Cheia publică este punctul \(Q=dG\). Aici \(13G\) înseamnă suma a treisprezece copii ale punctului. Înmulțirea separată a coordonatelor cu 13 ar însemna o altă operație.

\[
13=8+4+1=1101_2.
\]

Citește cifrele de la stânga. Când mai scrii un bit la dreapta unui număr binar, toate pozițiile vechi își dublează valoarea. Bitul nou adaugă 0 sau 1. Pentru puncte, aceeași regulă devine „dublează și, dacă bitul este 1, mai adună \(G\)”.

```text
 Biți citiți       1          11          110          1101
                   │           │            │             │
 Multiplu          1 ──×2+1──► 3 ───×2────► 6 ───×2+1──► 13
                   │           │            │             │
 Punct             G          3G           6G            13G
```

Iată toate operațiile. În coloana „fracție” am redus deja numărătorul și numitorul modulo 67. Înmulțește numărătorul cu inversul din coloana vecină ca să refaci panta.

| Operație | Fracție | Invers | Pantă | Punct rezultat |
|---|---:|---:|---:|---|
| \(G+G\) | 12/44 | 32 | 49 | (52, 7) |
| \(2G+G\) | 15/17 | 4 | 60 | (62, 63) |
| \(3G+3G\) | 8/59 | 25 | 66 | (11, 20) |
| \(6G+6G\) | 28/40 | 62 | 61 | (14, 65) |
| \(12G+G\) | 24/55 | 39 | 65 | (55, 17) |

Refă ultima linie. Pleci de la \((14,65)\) și \((2,22)\). Diferențele sunt \(-43\equiv24\) și \(-12\equiv55\). Obții \(m\equiv24\cdot39\equiv65\). Apoi \(65^2-14-2\equiv55\) și \(65(14-55)-65\equiv17\).

\[
\boxed{Q=13G=(55,17)}.
\]

Alege pe rând 3, 6, 12 și 13 pentru multiplicator și urmărește ce pas adaugă punctul de pornire după dublare.

[[DEMO:curba]]

### 7.3. Ce se vede din exterior

Să calculezi \(Q\) din \(d\) și \(G\) este înmulțirea unui punct cu un număr. Problema inversă, determinarea multiplicatorului din puncte, poartă numele de **logaritm discret pe curbă eliptică**. Criptografia de aici se bazează pe dificultatea practică a acestei probleme pentru parametrii reali.

În machetă am ales un secret public, mic, pentru verificări la tablă. Într-un portofel real, o implementare specializată generează în siguranță un întreg din intervalul \(1\le d<n\). Numărul \(2^{256}\) pe care l-ai văzut mai devreme îți dă scara numerelor. Nu fiecare șir de 256 de biți este o cheie privată validă.

## 8. Cum ajunge punctul să arate ca o adresă?

### 8.1. Cum transmiți un punct într-un spațiu mai mic

Ana vrea să poată primi restul. Pentru exemplificare folosim rețeta clasică numită P2PKH, adică plata către amprenta unei chei publice. Există și alte tipuri de adrese Bitcoin.

Cunoști \(x=55\). Cele două înălțimi posibile sunt \(17\) și \(67-17=50\). Una e impară, cealaltă pară. E suficient să indici paritatea. Convenția pentru cheia comprimată pune în față octetul `02` pentru par și `03` pentru impar.

\[
55=3\cdot16+7,\qquad \boxed{Q_{\rm scurt}=\mathtt{03\;37}}.
\]

Folosim un octet pentru abscisă. Pe secp256k1 ai 32 de octeți pentru abscisă și unul pentru prefix, în total 33. În calculul imediat următor introduci cei doi octeți binari din machetă. Textul „0337” ar însemna patru caractere și ar produce alt rezultat.

### 8.2. Cum obții amprenta și suma de control

O a doua funcție hash, RIPEMD-160, produce 160 de biți, adică 20 de octeți. Aplic-o rezultatului SHA-256. Notează cu \(D(x)=H(H(x))\) aplicarea de două ori a SHA-256, întotdeauna pe octeții rezultatului anterior.

```text
 03 37
   │ SHA-256
   ▼
 4ccd398e…a4f33c26
   │ RIPEMD-160
   ▼
 1817f9b78a0625fd094926c27f6b38be473f8838
   │ adaugi 00 în față
   ▼
 00 1817f9b78a0625fd094926c27f6b38be473f8838
   │ calculezi D și păstrezi primii patru octeți
   ▼
 72 1b 49 37
```

Octetul `00` indică varianta clasică P2PKH a rețelei principale. Lipește la sfârșitul datelor cu prefix cei patru octeți de control. Obții \(1+20+4=25\) de octeți. La citire, separi ultimii patru, refaci calculul pe rest și compari. Astfel poți detecta multe greșeli de copiere. O altă adresă corect formată are însă propria sumă validă.

### 8.3. Cum apar literele

Consideră șirul rezultat un număr întreg, cu octetul important primul. Împarte la 58. Restul îți dă poziția ultimului caracter în alfabetul de mai jos, cu prima poziție numerotată de la zero. Repetă cu câtul întreg, până ajungi la zero. Citește caracterele în ordine inversă.

```text
123456789ABCDEFGHJKLMNPQRSTUVWXYZabcdefghijkmnopqrstuvwxyz
```

De ce citești invers? Dacă \(N=58q+r\), toate cifrele lui \(q\) vor sta cu o poziție mai la stânga, iar \(r\) rămâne în dreapta. E același mecanism prin care \(85=16\cdot5+5\) a devenit `55` în hexazecimal.

Un număr întreg uită zerourile de la început. Pentru fiecare octet zero inițial adaugi în față primul caracter din alfabet, adică `1`. Rețeta cu sumă de control se numește Base58Check.

Rezultatul didactic al Anei este `13CPwSyeppVKjGEBJ1mGx1zmdY9TNjZPDg`. **Nu îl folosi pentru plăți.** Poate trece testul de format, însă cei doi octeți de la care am pornit nu constituie o cheie publică Bitcoin validă.

La o plată P2PKH reală, programul extrage din adresă amprenta de 20 de octeți și o pune într-o condiție de cheltuire. Când Ana va folosi acea ieșire, va prezenta cheia publică și semnătura. Nodul verifică atât potrivirea amprentei, cât și semnătura. În mesajul nostru scurt, litera A ține locul acestei condiții.

## 9. Cum dovedește Ana că a autorizat tocmai această plată?

### 9.1. Ce date are fiecare

Vom folosi ECDSA, o regulă de semnare și verificare cu puncte pe o curbă eliptică. Înainte de a face aritmetica, pune pe masă cele două foi.

```text
 Ana                               Cel care verifică
 ──────────────────                ───────────────────
 mesajul M                         mesajul M
 cheia secretă d                   cheia publică Q
 numărul secret k                  semnătura (r, s)
         │                                │
         ▼                                ▼
 produce (r, s)                    acceptă sau respinge
```

Amândoi cunosc curba, punctul \(G\) și ordinul \(n\). Presupunem că ieșirea veche U0 cere cheia Anei. Dacă ai accepta orice cheie adusă de expeditor fără a verifica acea condiție, oricine ar putea semna cu propria lui cheie.

În machetă citești amprenta mesajului ca întreg în ordine big-endian și păstrezi restul la împărțirea cu 79. Îl numim \(z\).

\[
\boxed{z=\operatorname{int}(H(M))\bmod79=24}.
\]

Poți afla restul fără să scrii un număr uriaș în baza zece. Începi cu zero. Pentru fiecare cifră hexazecimală \(c\) înlocuiești restul \(v\) cu \((16v+c)\bmod79\). Primele cifre sunt `4e7`. Obții succesiv \(4\), \(4\cdot16+14=78\), apoi \((78\cdot16+7)\bmod79=70\). Continui până la ultima cifră.

Această reducere a întregului hash este convenția machetei. ECDSA standard ia biții din stânga până la lungimea în biți a ordinului, dacă amprenta e mai lungă. La secp256k1 încape întregul rezultat de 256 de biți. Bitcoin construiește datele de semnat după tipul ieșirii și opțiunile semnăturii. În cazul clasic cu opțiunea SIGHASH_ALL, semnătura acoperă toate ieșirile, iar amprenta de semnat folosește SHA-256 dublu.

### 9.2. Ce legătură vrem să poată verifica Bogdan

Ana alege pentru lecție \(k=5\) și calculează un punct temporar \(K=kG\). **În utilizare reală, \(k\) trebuie să fie secret și nou pentru fiecare semnătură. Folosește generarea sigură oferită de biblioteca de semnare.** Aici toate valorile sunt publice exclusiv pentru a reproduce exercițiul.

Ai deja \(2G=(52,7)\). Dublează-l și adună \(G\).

| Pas | Pantă modulo 67 | Rezultat |
|---|---|---|
| \(4G=2G+2G\) | \(5\cdot14^{-1}\equiv5\cdot24\equiv53\) | (25, 17) |
| \(5G=4G+G\) | \(5\cdot44^{-1}\equiv5\cdot32\equiv26\) | (46, 40) |

Verifică ultimul pas. \(26^2-25-2=649\equiv46\), iar \(26(25-46)-17=-563\equiv40\). Prima parte a semnăturii este coordonata orizontală a lui \(K\) redusă modulo ordin.

\[
\boxed{r=x_K\bmod n=46\bmod79=46}.
\]

Acum vrem ca Bogdan să poată combina amprenta și cheia publică într-o expresie pe care Ana o poate calcula și cu numerele sale. Folosește faptul că \(Q=dG\).

\[
zG+rQ=zG+r(dG)=(z+rd)G.
\]

Ana caută un multiplicator \(s\) pentru care \(sK=zG+rQ\). Cum \(K=kG\), e suficient să ceară \(sk\equiv z+rd\pmod n\). Înmulțește ambele părți cu inversul lui \(k\). Aceasta este regula ECDSA pentru a doua componentă.

\[
\boxed{s=k^{-1}(z+rd)\bmod n}.
\]

### 9.3. Semnează cu numerele Anei

Ai trecut de la coordonate la multiplicatori. Lucrezi acum modulo 79. Cum \(5\cdot16=80=79+1\), inversul lui 5 este 16.

\[
z+rd=24+46\cdot13=24+598=622,
\]
\[
s=16\cdot622\bmod79=9952\bmod79=77,
\]
\[
9952=125\cdot79+77,\qquad \boxed{(r,s)=(46,77)}.
\]

Dacă rezultă \(r=0\) sau \(s=0\), algoritmul de semnare trebuie să reia calculul cu un nou număr temporar. În machetă păstrăm direct perechea obținută. Portofelele Bitcoin folosesc de regulă forma cu \(s\) mic pentru ECDSA și codifică numerele într-un format binar structurat numit DER, urmat de opțiunea de semnare.

### 9.4. Acoperă cu mâna coloana Anei

Bogdan verifică dacă punctul public este valid, dacă aparține grupului cerut și dacă \(1\le r,s<n\). Recalculează \(z\) din mesaj. Cunoaște \(s\), deci poate înmulți relația \(sK=zG+rQ\) cu inversul lui \(s\).

\[
w=s^{-1}\bmod n,\qquad u=zw\bmod n,\qquad v=rw\bmod n.
\]

Cum \(77\equiv-2\), avem \(77\cdot39\equiv-78\equiv1\pmod{79}\). Așadar \(w=39\).

\[
u=24\cdot39=936=11\cdot79+67,
\]
\[
v=46\cdot39=1794=22\cdot79+56.
\]

Rezultatul 67 de la \(u\) este un multiplicator valid. Dacă l-ai reduce din greșeală modulo 67, ți-ar dispărea un termen întreg.

Prin aceeași metodă de dublare și adunare obții

\[
67G=(14,2),\qquad56Q=(54,50).
\]

Adună cele două puncte. Revii la coordonate, deci la modulul 67.

\[
m=(50-2)(54-14)^{-1}\equiv48\cdot62\equiv28,
\]
\[
x=28^2-14-54\equiv46,\qquad y=28(14-46)-2\equiv40.
\]

\[
\boxed{X=uG+vQ=(46,40)},\qquad \boxed{x_X\bmod79=46=r}.
\]

Dacă \(X=\mathcal O\), respingi semnătura înainte să încerci să citești coordonata. În rest compari abscisa redusă cu \(r\). Verificarea a trecut.

### 9.5. De ce se întâlnesc cele două calcule

Pune deoparte numerele și păstrează doar literele. Prima egalitate de mai jos este calculul lui Bogdan. Ultima este punctul temporar al Anei.

\[
\begin{aligned}
X&=uG+vQ\\
 &=s^{-1}zG+s^{-1}r(dG)\\
 &=s^{-1}(z+rd)G\\
 &=s^{-1}(sk)G\\
 &=kG=K.
\end{aligned}
\]

Trecerea esențială este de la al treilea la al patrulea rând. Acolo intră chiar condiția pe care Ana a impus-o când a calculat \(s\). Calculul demonstrează de ce o semnătură produsă corect trece verificarea.

### 9.6. Schimbă acum numai suma

Păstrează \((46,77)\) și înlocuiește mesajul cu `U0|B=300|A=299`. Am calculat deja hash-ul lui. Restul său la împărțirea prin 79 este 25. Noul \(u\) devine \(25\cdot39\bmod79=27\). Valoarea \(v\) rămâne 56.

\[
27G=(17,37),\qquad X'=(17,37)+(54,50)=(18,55).
\]

Acum \(18\ne46\). Semnătura pică. Mai există o problemă independentă, \(300+299=599>500\). Chiar dacă Ana ar autoriza noua sumă, registrul ar respinge cheltuiala.

Semnează mesajul inițial, păstrează semnătura și schimbă apoi o singură cifră înainte să verifici din nou.

[[DEMO:semnatura]]

Pe curba mică, mesaje distincte pot ajunge ușor la același rest. Exemplul arată efectul acestei schimbări precise. Macheta nu oferă securitatea unei semnături Bitcoin.

### 9.7. De ce \(k\) nu are voie să se repete
<!-- Subsecțiunea 9.7 este scrisă de Claude Opus 5.6; restul textului este scris de GPT 6.3 Astra. -->

Presupune că Ana greșește și semnează și mesajul cu 300 folosind tot \(k=5\). Punctul temporar rămâne același, deci și \(r=46\). A doua semnătură are \(z_2=25\).

\[
s_2=16(25+46\cdot13)\bmod79=9968\bmod79=14.
\]

Cine vede ambele semnături observă imediat același \(r\). Are două ecuații cu două necunoscute, \(k\) și \(d\).

\[
s_1k\equiv z_1+rd,\qquad s_2k\equiv z_2+rd\pmod n.
\]

Scade-le. Termenul \(rd\), singurul care conține cheia, dispare.

\[
\boxed{k\equiv\frac{z_1-z_2}{s_1-s_2}\pmod n}
\]

Pune numerele. Sus ai \(24-25=-1\equiv78\), jos \(77-14=63\), iar inversul lui 63 modulo 79 este 74.

\[
k\equiv78\cdot74=5772=73\cdot79+5\equiv5.
\]

Odată aflat \(k\), prima ecuație are o singură necunoscută.

\[
\boxed{d\equiv\frac{s_1k-z_1}{r}\pmod n},\qquad
d\equiv(77\cdot5-24)\cdot46^{-1}\equiv45\cdot67\equiv\boxed{13}.
\]

A ieșit chiar cheia privată a Anei. Curba nu a fost spartă. O singură repetare a dat de gol secretul prin algebră de gimnaziu, iar mărimea numerelor nu ajută cu nimic. De aceea bibliotecile serioase calculează \(k\) din cheie și din mesaj, după o regulă precum [RFC 6979](https://www.rfc-editor.org/rfc/rfc6979), ca mesaje diferite să primească valori diferite.

## 10. Când dispar banii vechi din registru?

### 10.1. Plata pe care o trimiți vecinilor

În exercițiu, după mesaj adaugi cheia comprimată în hexazecimal și cele două valori ale semnăturii în cifre zecimale. De data aceasta chiar trimiți caracterele textului de mai jos, fără rând nou.

```text
U0|B=200|A=299|Q=0337|r=46|s=77
```

Observă că nu ai introdus semnătura în propriul ei mesaj. Mai întâi fixezi ce autorizezi, apoi atașezi dovada. Pentru identificarea întregii înregistrări didactice \(T\), aplici \(D(T)\). Obții

```text
4ff70c5a7fcba08d806de69c17f449fa55c53e6397c76550113a544a08f8c389
```

Compară începutul `4ff70c5a` cu `4e783b1c`. Primul identifică înregistrarea semnată în machetă. Al doilea vine din mesajul pe care l-a semnat Ana. Diferă atât octeții introduși, cât și numărul aplicărilor SHA-256.

În [formatul Bitcoin](https://developer.bitcoin.org/devguide/transactions.html), identificatorul numit *txid* se calculează prin SHA-256 dublu pe serializarea fără datele separate de autentificare, numite *witness*. Pentru tranzacțiile care folosesc această separare, numită SegWit, există și un identificator care include acele date, *wtxid*. În tabelul de mai jos ținem locul identificatorului lung prin litera T.

| Moment | Ieșire | Cine o poate folosi | Unități |
|---|---|---|---:|
| Înainte | U0 | Ana | 500 |
| După | T, poziția 0 | Bogdan | 200 |
| După | T, poziția 1 | Ana | 299 |

### 10.2. Ce se întâmplă dacă plata sosește de două ori?

Imaginează-ți că ești nodul care verifică o pagină. Pornești cu lista de la sfârșitul paginii precedente. Pentru fiecare plată obișnuită cauți toate ieșirile indicate de intrări. Verifici să nu apară aceeași intrare de două ori, verifici condițiile de cheltuire, limitele sumelor și comisionul. Apoi actualizezi copia de lucru a listei.

```text
 Lista înainte        U0 există?
      │                   │
      ▼                   ▼
 Prima apariție          DA ──► ștergi U0, adaugi T[0] și T[1]
                                          │
                                          ▼
 A doua apariție         NU ◄── cauți din nou U0
                          │
                          ▼
                  pagina este invalidă
```

Dacă pagina e invalidă, arunci modificările provizorii ale acelei pagini. Nici măcar o muncă uriașă depusă pentru ea nu o face validă.

Înainte de includerea într-un bloc, un nod poate ține plata într-o listă locală de tranzacții candidate, numită *mempool*. Alt nod s-ar putea să fi primit întâi o plată concurentă. Cum faci ca ambele să poată verifica eficient ce s-a inclus în pagină?

## 11. Cum încape o listă de plăți într-o singură amprentă?

### 11.1. Construiește un arbore de jos în sus

Cel care încearcă să producă blocul se numește **miner**. Prima tranzacție a unui bloc Bitcoin este specială. Se numește *coinbase* și poate atribui minerului monedele nou emise pentru acel bloc și comisioanele. Vom calcula emisia puțin mai târziu.

Pentru pagină alegem patru înregistrări. Prima, textul `miner=1`, reprezintă doar comisionul din exemplu. A doua este tranzacția Anei. Celelalte două sunt textele de umplutură `C` și `D`. Toate sunt ASCII fără rând nou. Ele ne permit să desenăm două niveluri de ramuri. Nu reprezintă tranzacții Bitcoin reale.

Calculează \(D\) pentru fiecare înregistrare. Numește rezultatele \(A,B,C,D_0\) în ordinea listei. Acestea sunt **frunzele**. Aici literele indică amprente, nu persoane. Notează prin \(x\Vert y\) alipirea octeților lui \(y\) după cei ai lui \(x\).

```text
                         Rădăcină R
                         6dc18ea0…
                         ╱       ╲
                        ╱         ╲
                 L                   F
             274a5989…           5ac1b903…
              ╱    ╲               ╱    ╲
             ╱      ╲             ╱      ╲
            A        B           C        D₀
        8ad68e9c… 4ff70c5a…  ca4f8968… 78e1c67f…
         miner      Ana          C        D
```

Părintele fiecărei perechi este amprenta dublă a copiilor săi. Fiecare copil are 32 de octeți. Fiecare calcul de părinte primește deci exact 64 de octeți, chiar și la ultimul nivel.

\[
L=D(A\Vert B),\qquad F=D(C\Vert D_0),\qquad
\boxed{R=D(L\Vert F)}.
\]

| Simbol | Octeții rezultatului, prescurtați |
|---|---|
| \(A\) | `8ad68e9c…ba59d155` |
| \(B\) | `4ff70c5a…08f8c389` |
| \(C\) | `ca4f8968…55643fea` |
| \(D_0\) | `78e1c67f…c7ef522e` |
| \(L\) | `274a5989…0947a50a` |
| \(F\) | `5ac1b903…eeb49eee` |

Această structură se numește **arbore Merkle**. Rezultatul final, rădăcina, este

```text
6dc18ea0a4066b89113bb8bf4284a364fce70cee4902d75133f07a414abeef8d
```

Folosim octeții întregi. Punctele de suspensie doar scurtează afișarea. În Bitcoin, dacă pe un nivel ai un număr impar de elemente mai mare decât unu, dublezi ultimul pentru a forma perechea lipsă. Dacă ai o singură frunză în tot arborele, ea este deja rădăcina.

### 11.2. Ce trebuie să primească Bogdan pentru a verifica includerea?

Acoperă cu o foaie jumătatea dreaptă a desenului. Bogdan are tranzacția sa, deci își calculează singur \(B\). Ca să urce la \(L\) îi trebuie vecinul din stânga, \(A\). Ca să urce la \(R\) îi ajunge \(F\), fără să știe ce conțin C și D.

```text
 A primit ─────┐
               ├──► D(A alipit cu B) ──► L ───┐
 B calculat ───┘                               ├──► R calculată
 F primit ─────────────────────────────────────┘
```

Dovada conține două amprente, adică \(2\cdot32=64\) de octeți, plus informația de poziție. Dacă inversezi prima pereche, ajungi la \(D(D(B\Vert A)\Vert F)\). Scriptul verifică faptul că rezultatul diferă de rădăcina publicată.

Pentru \(2^j\) frunze, fiecare nivel înjumătățește numărul de elemente. După \(j\) înjumătățiri rămâne unul. Primești câte un vecin pe nivel, deci \(j\) amprente. La \(1024=2^{10}\) frunze ai nevoie de 10 vecini, adică 320 de octeți de amprente.

Dovada leagă tranzacția de o rădăcină anume. Ca să ai încredere în rădăcină trebuie să verifici de unde vine. Și încă nu ai stabilit dacă intrările erau disponibile. Acea verificare îi revine nodului care validează blocul.

## 12. Ce scrie pe prima linie a blocului?

### 12.1. Cei 80 de octeți

Partea scurtă care identifică blocul se numește **antet**. În el pui rădăcina calculată, amprenta blocului precedent și câteva date necesare verificării muncii. Restul blocului conține tranzacțiile.

Într-un număr pe mai mulți octeți poți transmite întâi octetul care cântărește cel mai puțin. Această ordine se numește *little-endian*. De exemplu, întregul 1 pe patru octeți apare ca `01 00 00 00`. Inversezi ordinea octeților, păstrând ordinea biților în fiecare octet.

| Poziții de la zero | Octeți | Câmp | Alegerea noastră |
|---|---:|---|---|
| 0–3 | 4 | Versiunea regulilor semnalate | 1 |
| 4–35 | 32 | Amprenta precedentă | Toți octeții zero |
| 36–67 | 32 | Rădăcina Merkle | \(R\) în ordinea brută |
| 68–71 | 4 | Timpul în secunde de la începutul epocii Unix | 1 700 000 000 |
| 72–75 | 4 | Ținta în formă scurtă, nBits | `0x1f100000` |
| 76–79 | 4 | Contor de încercări, numit nonce | De găsit |

\[
\boxed{4+32+32+4+4+4=80\text{ octeți}}.
\]

Am ales o primă pagină fictivă, de aceea amprenta precedentă e zero. Timpul este fixat pentru reproducere. Într-un bloc obișnuit, nodul verifică legătura cu părintele, regulile de timp și ținta impusă de istoric. Minerul nu poate declara orice țintă convenabilă.

### 12.2. Ce număr trebuie să fie mic?

Calculezi \(D\) asupra celor 80 de octeți. Citești rezultatul ca întreg little-endian. Îl numim \(V\). Pentru a-l afișa în ordinea obișnuită, cu cifrele importante în stânga, inversezi cei 32 de octeți ai rezultatului brut.

Ținta \(T\) este cea mai mare valoare acceptată. Un bloc trece testul de **dovadă a muncii**, numit *Proof of Work*, dacă

\[
\boxed{V\le T}.
\]

În câmpul compact ales de noi, primul octet scris în hexazecimal convențional, `1f`, dă exponentul \(E=31\). Restul `100000` dă coeficientul pozitiv \(C=16^5=2^{20}\). Pentru acest format cu \(E\ge3\), mutarea coeficientului cu \(E-3\) octeți la stânga înseamnă înmulțirea cu \(256^{E-3}\).

\[
\boxed{T=C\cdot256^{E-3}=2^{20}\cdot2^{8\cdot28}=2^{244}}.
\]

În antet vezi octeții `00 00 10 1f`, fiindcă acel câmp este un întreg little-endian. Avem o țintă didactică mult mai ușoară decât permite rețeaua principală Bitcoin. Structura antetului urmează [formatul Bitcoin](https://developer.bitcoin.org/reference/block_chain.html).

## 13. Minează pagina Anei

### 13.1. Ce modifici la fiecare încercare

Lasă primele 76 de poziții ale antetului neschimbate și modifică ultimii patru octeți. Acest nonce este public. Are un rol complet diferit de numărul secret temporar folosit la semnare.

```text
 76 de octeți fixați ───┐
                        ├──► SHA-256 ──► SHA-256 ──► V ≤ T?
 nonce ─────────────────┘                              │
   ▲                                      nu ─────────┤
   └──────────── adaugi 1 ◄───────────────┘            │ da
                                                      ▼
                                               păstrezi blocul
```

Începe cu zero. Iată câteva rezultate în ordinea de afișare, după inversarea octeților.

| Nonce | Amprentă afișată | Verdict |
|---:|---|---|
| 0 | `270c0577…cdb0d7b8` | Prea mare |
| 1 | `66514bf3…91659b7f` | Prea mare |
| 2 | `8a11b0e7…e5a23469` | Prea mare |
| 3318 | `000d2a2b…e2648038` | Acceptată |

Scriptul a încercat în ordine toate valorile intermediare. Prima reușită e la \(\boxed{3318}\), deci ai făcut \(3318-0+1=3319\) încercări. Verifică ultimii octeți. \(3318=12\cdot256+246\), adică `0cf6`, deci în antet scrii `f6 0c 00 00`.

Iată antetul complet pe câte un rând pentru fiecare câmp. Unește rândurile fără spații și transformă fiecare pereche de cifre hexazecimale într-un octet.

```text
01000000
0000000000000000000000000000000000000000000000000000000000000000
6dc18ea0a4066b89113bb8bf4284a364fce70cee4902d75133f07a414abeef8d
00f15365
0000101f
f60c0000
```

Compară ținta de pe primul rând cu amprenta găsită pe al doilea. Ambele au aceeași lungime.

```text
0010000000000000000000000000000000000000000000000000000000000000
000d2a2bc1072a172437f3f7acd73cdc66e519971025bb27ee0ed6f1e2648038
```

Primele două cifre coincid. La a treia, rezultatul are 0, iar ținta are 1. Ai terminat comparația. Pentru a confirma munca îți ajunge calculul pe antetul câștigător.

Ce faci dacă epuizezi toate cele \(2^{32}\) valori ale contorului? În Bitcoin poți modifica date suplimentare din tranzacția coinbase. Aceasta schimbă prima frunză, rădăcina și antetul. Ai din nou o familie de antete diferite de încercat.

### 13.2. De ce media e aproape 4096 de încercări?

Presupune că fiecare antet distinct dă un rezultat independent, uniform între 0 și \(2^{256}-1\). Este un model probabilistic. Funcția însăși răspunde identic la același antet.

```text
 0              T                                2²⁵⁶ − 1
 ●══════════════●─────────────────────────────────────●
   T + 1 valori          rezultate prea mari
```

Segmentul acceptat îl include și pe zero. Dacă ai accepta numai zero, ai avea o valoare bună. De aici vine acel plus unu.

\[
\boxed{p_s=\frac{T+1}{2^{256}}=2^{-12}+2^{-256}
\approx0{,}000244140625}.
\]

Fie \(E\) numărul mediu de încercări până la primul succes. Faci sigur una. Cu probabilitatea \(1-p_s\) ea eșuează și ai din nou de așteptat, în medie, \(E\) încercări. Asta presupune că poți genera în continuare antete noi.

\[
E=1+(1-p_s)E,\qquad E-E+p_sE=1,
\]
\[
\boxed{E=\frac1{p_s}=\frac{2^{256}}{2^{244}+1}\approx4096}.
\]

Este puțin sub 4096. Dacă faci exact 4096 de încercări, care e șansa să fi găsit măcar una bună? Întoarce întrebarea. Ca să ratezi de fiecare dată, ai nevoie de 4096 de eșecuri consecutive.

\[
P(\text{cel puțin o reușită})=1-(1-p_s)^{4096}
\approx\boxed{63{,}22\%}.
\]

Nu există o promisiune că la încercarea medie vei fi terminat. În experimentul nostru ai terminat mai devreme.

### 13.3. Ce se întâmplă dacă apar de două ori mai multe calculatoare?

Dacă numărul total de încercări pe secundă este \(h\), durata medie până la succes este \(E/h\) secunde. La aceeași țintă, dublarea lui \(h\) înjumătățește timpul mediu. Pentru a readuce timpul la valoarea veche trebuie să reduci aproximativ la jumătate șansa unei încercări.

**Dificultatea** exprimă cât de mică este ținta față de o țintă de referință \(T_1\). Convențional \(D_{\rm dif}=T_1/T\). Când ținta scade la jumătate, dificultatea se dublează.

Bitcoin urmărește o medie de 10 minute, adică 600 de secunde pe bloc. Pe rețeaua principală, recalcularea periodică are loc la 2016 blocuri.

\[
t_0=2016\cdot600=1\,209\,600\text{ s}=14\text{ zile}.
\]

Pe baza timpului măsurat \(t\), urmărești să schimbi șansa de succes în aceeași proporție în care timpul observat diferă de cel dorit.

\[
\boxed{T_{\rm nou}\approx T_{\rm vechi}\frac{t}{t_0}}.
\]

| Timp măsurat ipotetic | Factor pentru țintă | Factor pentru dificultate |
|---|---:|---:|
| 7 zile | 0,5 | 2 |
| 14 zile | 1 | 1 |
| 28 de zile | 2 | 0,5 |

În [calculul Bitcoin Core](https://github.com/bitcoin/bitcoin/blob/master/src/pow.cpp), se scad marcajele de timp ale primului și ultimului bloc din perioada anterioară. Între ele sunt 2015 intervale, deși durata de referință folosește 2016. Timpul folosit este limitat între un sfert și de patru ori durata de referință. Mai intervin împărțirea întreagă, limita maximă a țintei și precizia formatului compact. Tabelul presupune că aceste limite nu schimbă rezultatul.

## 14. De ce trebuie să aștepte Bogdan?

### 14.1. Ce se rupe dacă modifici o pagină veche

Pune amprenta antetului pe pagina următoare, chiar în câmpul pentru blocul precedent. Repetă la fiecare pagină. Ai construit un lanț de blocuri.

```text
 Plata Anei
     │
     ▼
 Rădăcina R
     │
     ▼
 Antet A ──► hash A ──► antet B ──► hash B ──► antet C
                         conține A              conține B
```

Înlocuiește în blocul nostru 200 cu 300. Lasă semnătura și nonce-ul neschimbate. Refă frunza Anei, ramura stângă și rădăcina. Ramura dreaptă rămâne exact cum era. La final obții pentru antetul modificat

```text
429903f1b939be8e7d4aa68a2a4fa298faf4d9e3c3a94f5b9c0f7bdd8f0fbddb
```

Acest număr depășește ținta. În plus, pagina următoare ar conține încă amprenta veche. Chiar dacă refaci dovada muncii primei pagini, orice schimbare a legăturii din a doua îi schimbă și ei antetul. Trebuie refăcută munca pentru toate paginile afectate. În exemplul concret mai rămân invalide semnătura și bilanțul. Minarea nu repară aceste erori.

Schimbă o valoare din primul bloc, urmărește legăturile care se rup și minează din nou blocurile în ordine.

[[DEMO:lant]]

### 14.2. Dacă două pagini sunt corecte în același timp?

Doi mineri pot găsi aproape simultan câte un bloc valid cu același părinte. Unul a inclus plata către Bogdan. Celălalt a inclus o plată concurentă, autorizată tot de Ana. Fiecare e posibilă separat începând de la același părinte.

```text
                        ● A ─────► ● B ─────► ● C
                       ╱  plata către Bogdan
                      ╱
 Părinte comun ──────●
                      ╲
                       ╲
                        ● X ─────► ● Y
                          cealaltă plată
```

Nodurile verifică întâi regulile fiecărei ramuri. Dintre ramurile valide preferă pe cea cu cea mai multă muncă acumulată. La egalitate pot rămâne temporar pe ramuri diferite.

Cum măsori munca dacă vezi doar încercarea reușită? Folosești ținta. Pentru un bloc valid, contribuția este partea întreagă a numărului mediu de încercări dat de acea țintă.

\[
W(T)=\left\lfloor\frac{2^{256}}{T+1}\right\rfloor,\qquad
\boxed{W_{\rm lanț}=\sum_i W(T_i)}.
\]

Simbolul \(\sum\) înseamnă că aduni contribuțiile, câte una pentru fiecare bloc. Cu ținta noastră, media e foarte puțin sub 4096, deci partea întreagă e 4095. Poți verifica exact, înmulțind fără rotunjire.

\[
4095(2^{244}+1)<2^{256}<4096(2^{244}+1).
\]

Pentru ramurile din desen, presupunând aceeași țintă didactică peste tot, ai \(3\cdot4095=12\,285\) față de \(2\cdot4095=8190\). Partea comună se anulează în comparație. La ținte diferite, simpla numărare a blocurilor poate da un verdict greșit.

Dacă nodul tău trece de pe X–Y pe A–B–C, anulează actualizările ramurii vechi până la părintele comun și aplică noua ramură. Operația se numește **reorganizare**. Pe noua ramură U0 a fost consumată în favoarea lui Bogdan.

### 14.3. Ce înseamnă trei confirmări

Când plata intră în A ai prima confirmare. B o ridică la două. C o ridică la trei. În desen, cealaltă ramură are deja două blocuri. Prin urmare avansul este de un singur bloc, deși Bogdan vede trei confirmări. Această distincție contează în calculul următor.

### 14.4. Care e șansa de a recupera un avans cunoscut?

Presupune că fiecare bloc are aceeași muncă. Un grup care încearcă să ajungă din urmă are probabilitatea \(q\) de a găsi următorul bloc. Restul rețelei are probabilitatea \(p=1-q\). Presupune că aceste șanse rămân constante, rezultatele sunt independente și grupul încearcă oricât timp. Considerăm reușită simpla egalare.

Notează cu \(j\) avansul ramurii din față și cu \(f_j\) probabilitatea de egalare când pornești de acolo.

```text
          grupul recuperează       ceilalți avansează
                  q                         p
         j − 1 ◄──────────── j ─────────────► j + 1
```

Dacă ai ajuns la zero, ai egalat deja, deci \(f_0=1\). Separă cele două rezultate posibile ale următorului bloc.

\[
f_j=qf_{j-1}+pf_{j+1}.
\]

Înlocuiește în stânga \(f_j\) cu \((p+q)f_j\) și grupează termenii.

\[
p(f_{j+1}-f_j)=q(f_j-f_{j-1}).
\]

Așadar diferențele dintre probabilități consecutive se obțin înmulțind mereu cu \(a=q/p\). Ca să vezi exact ce limite folosești, oprește provizoriu experimentul și la un avans mare \(N\), situație în care declari eșec. Atunci \(f_N=0\). Dacă prima diferență este \(c\), suma primelor \(j\) diferențe îți dă

\[
f_j=1+c(1+a+\cdots+a^{j-1}).
\]

Înmulțește paranteza cu \(1-a\). Termenii intermediari se anulează, rămâne \(1-a^j\). Folosind \(f_N=0\) obții \(c=-(1-a)/(1-a^N)\) și deci \(f_j=(a^j-a^N)/(1-a^N)\).

Pentru \(q<p\), raportul e sub 1. Pe măsură ce îndepărtezi limita \(N\), puterea \(a^N\) se apropie de zero. Pentru \(q>p\), împarte sus și jos prin \(a^N\). Limita devine 1. La egalitate diferențele sunt constante, deci \(f_j=1-j/N\), tot cu limita 1. Dacă grupul găsește toate blocurile, egalarea este sigură direct.

\[
\boxed{f_j=\begin{cases}(q/p)^j,&q<p,\\1,&q\ge p.\end{cases}}
\]

Pentru exemplu, presupune \(q=0{,}2\) și \(p=0{,}8\). Raportul devine \(1/4\).

| Avans cunoscut | Calcul | Probabilitate de egalare |
|---:|---|---:|
| 1 | \(1/4\) | 25% |
| 2 | \(1/16\) | 6,25% |
| 3 | \(1/64\) | 1,5625% |
| 6 | \(1/4096\) | 0,0244140625% |

În desen folosești primul rând. Dacă n-ai vedea ramura concurentă, n-ai ști câte blocuri s-au produs între timp în privat. Tabelul presupune un deficit cunoscut și măsoară atingerea egalității. Nu îți dă direct probabilitatea anulării unei plăți după un număr observat de confirmări. Confirmările adaugă muncă deasupra plății, iar siguranța rezultată este probabilistică.

## 15. De unde vin monedele noi?

### 15.1. Separă comisionul de emisie

Întoarce-te la bilanțul Anei. Din 500 de unități, 499 merg la Bogdan și Ana. Unitatea rămasă exista deja. Minerul o poate revendica. Dacă numești \(S\) suma nou permisă de protocol și \(F_i\) comisioanele tuturor tranzacțiilor obișnuite, atunci

\[
\boxed{\text{valoarea coinbase}\le S+\sum_i F_i}.
\]

```text
 Monede deja existente ──► comisioane ────┐
                                         ├──► limita pentru miner
 Monede nou permise ─────► subvenție ─────┘
```

În pagina didactică am păstrat doar unitatea de comision. În Bitcoin, subvenția inițială a fost de 50 BTC pe bloc. La fiecare 210 000 de blocuri partea nouă se înjumătățește. Comisioanele depind de tranzacțiile incluse.

### 15.2. De ce suma ideală dă 21 de milioane

Un interval cu aceeași subvenție se numește aici perioadă. Numerotează perioadele pornind de la zero.

| Perioada | BTC pe bloc | BTC în întreaga perioadă |
|---:|---:|---:|
| 0 | 50 | 10 500 000 |
| 1 | 25 | 5 250 000 |
| 2 | 12,5 | 2 625 000 |
| 3 | 6,25 | 1 312 500 |

Desenează o bandă. Prima perioadă umple jumătate din ea. A doua ocupă jumătate din ce rămâne. Repetă.

```text
 ┌───────────────────────┬───────────┬─────┬──┬──┐
 │          1/2          │    1/4    │ 1/8 │  │… │
 └───────────────────────┴───────────┴─────┴──┴──┘
```

Pune \(S_m=1+1/2+\cdots+1/2^{m-1}\). Scrie sub el jumătatea sa și scade.

\[
\begin{aligned}
S_m&=1+1/2+1/4+\cdots+1/2^{m-1},\\
S_m/2&=\phantom{1+{}}1/2+1/4+\cdots+1/2^{m-1}+1/2^m,\\
S_m/2&=1-1/2^m.
\end{aligned}
\]

Rezultă \(S_m=2(1-2^{-m})\). Când \(m\) crește, bucata lipsă devine oricât de mică. Suma ideală tinde la 2.

\[
\boxed{210\,000\cdot50\cdot2=21\,000\,000\text{ BTC}}.
\]

### 15.3. De ce valoarea permisă efectiv este mai mică

Bitcoin calculează subvenția în satoshi întregi. Pornești cu \(50\cdot10^8=5\,000\,000\,000\) satoshi. Dacă ai un număr impar și îl împarți la doi, partea fracționară dispare.

\[
S_j=\left\lfloor\frac{5\,000\,000\,000}{2^j}\right\rfloor
\quad\text{satoshi pe bloc}.
\]

La perioada 31 mai ai 2 satoshi pe bloc. La 32 mai ai 1. La 33 ajungi la zero. De acolo încolo, oricâte înjumătățiri faci, rămâne zero.

\[
210\,000\sum_{j=0}^{32} S_j
=2\,099\,999\,997\,690\,000\text{ satoshi}.
\]

Împarte prin \(10^8\) și compară cu seria ideală.

\[
\boxed{20\,999\,999{,}9769\text{ BTC}},\qquad
\boxed{\text{diferența}=0{,}0231\text{ BTC}}.
\]

Aceasta este suma maximelor programate, presupunând că se revendică integral fiecare subvenție. Cantitatea efectiv disponibilă poate fi mai mică. De exemplu, ieșirea din primul bloc Bitcoin, blocul de geneză, nu poate fi cheltuită. Un miner poate revendica mai puțin, iar cheile se pot pierde.

## 16. Ce s-ar schimba dacă ai folosi alte reguli?

### 16.1. Proof of Stake

În experimentul nostru întrebarea la alegerea unei pagini a fost câtă muncă dovedește antetul. Într-un sistem numit *Proof of Stake*, participanții care validează pot bloca monede drept garanție. Protocolul folosește miza și reguli de selecție pentru propunerea blocurilor și ponderarea voturilor. În unele sisteme, anumite voturi incompatibile dovedite duc la pierderea unei părți din garanție.

Separă cele două sarcini. Chiar dacă schimbi felul în care alegi istoricul, tot trebuie să verifici dacă Ana avea dreptul să cheltuiască U0. Regulile exacte de vot și de definitivare diferă între protocoale. Bitcoin folosește dovada muncii.

### 16.2. Semnăturile Schnorr

Poți păstra aceeași curbă și schimba regula de semnare. În varianta Schnorr folosită de Bitcoin pentru Taproot, semnatarul construiește un punct temporar \(R=kG\). Din datele lui \(R\), cheia publică \(Q\) și mesaj se calculează prin hash un număr \(e\), numit provocare. Scrisă cu punctele alese după convențiile standardului, relația este

\[
s=k+ed\pmod n.
\]

Înmulțește cu \(G\) și distribuie ca într-o paranteză obișnuită.

\[
sG=(k+ed)G=kG+e(dG)=\boxed{R+eQ}.
\]

De aceea verificatorul poate testa relația cu punctele publice. În ECDSA ai calculat inversul lui \(s\) și ai comparat o abscisă redusă. Aici relația dintre puncte este directă. [BIP 340](https://github.com/bitcoin/bips/blob/master/bip-0340.mediawiki) precizează și alegerea parității, codificarea coordonatelor și separarea diferitelor utilizări ale funcției hash. Ecuația explică ideea, iar implementarea completă trebuie să respecte și aceste condiții.

## 17. Ce nu poate verifica matematica?

**Ana își pierde cheia.** Ieșirea rămâne în registru. Dacă regula cere numai acea cheie și nu mai există nicio copie sau cale de recuperare, Ana nu mai poate produce dovada cerută. Nodurile nu au un buton de resetare a secretului.

**Ana primește un mesaj fals.** Prin *phishing*, cineva o poate convinge să autorizeze plata către altă destinație. Semnătura dovedește care date au fost autorizate. Din acei octeți, un nod nu poate afla ce persoană credea Ana că vede pe ecran.

**Prețul se schimbă.** Poți verifica suma de 2 monede și limita emisiunii. Niciuna dintre aceste verificări nu stabilește câte bunuri va putea cumpăra Bogdan cu ele.

## 18. Refă plata de la început până la sfârșit

### 18.1. Urmărește ce primește fiecare participant

1. **Ana citește registrul.** U0 valorează 500 de unități. Pentru plata de 200 și comisionul de 1, pregătește restul de 299.
2. **Portofelul scrie mesajul.** Cei 14 octeți ai lui `U0|B=200|A=299` dau 112 biți. Prima grupă de patru octeți este `55307c42`.
3. **Ana calculează amprenta.** Din `4e783b1c…79ace6f4` obține \(z=24\). Din \(13G\) obține cheia publică \((55,17)\), scrisă comprimat `0337`.
4. **Ana semnează.** Cu \(k=5\) ajunge la \((46,40)\). Abscisa dă \(r=46\). Din \(16(24+46\cdot13)\bmod79\) obține \(s=77\).
5. **Nodul verifică.** Confirmă legătura cheii cu U0, apoi calculează \(67G+56Q=(46,40)\). Compară 46 cu 46 și verifică bilanțul \(500=200+299+1\).
6. **Minerul construiește pagina.** Amprenta înregistrării semnate este `4ff70c5a…08f8c389`. Împreună cu celelalte frunze produce rădăcina `6dc18ea0…4abeef8d`.
7. **Minerul găsește antetul.** La încercarea 3319, contorul este 3318. Rezultatul `000d2a2b…e2648038` se află sub ținta \(2^{244}\).
8. **Bogdan verifică includerea.** Folosește vecinul din stânga și ramura din dreapta. Nodurile validează blocul întreg. Când acesta intră în istoricul ales, U0 dispare din lista disponibilă, iar Bogdan are ieșirea de 200.

### 18.2. Toate valorile pe aceeași schemă

```text
                   U0 = 500 unități
                          │
                          ▼
                 200 + 299 + 1 = 500
                          │
                          ▼
                  U0|B=200|A=299
                          │
        ┌─────────────────┴────────────────┐
        ▼                                  ▼
   H = 4e783b1c…                     G = (2, 22)
   z = 24                            d = 13
        │                            Q = (55, 17)
        │                                  │
        └─────────────────┬────────────────┘
                          ▼
               k = 5, K = (46, 40)
               semnătură (46, 77)
                          │
                          ▼
             67G + 56Q = (46, 40)
                          │
                          ▼
  8ad68e9c…          4ff70c5a…      ca4f8968…    78e1c67f…
      │                  │              │            │
      └────────┬─────────┘              └──────┬─────┘
               ▼                               ▼
           274a5989…                       5ac1b903…
               │                               │
               └───────────────┬───────────────┘
                               ▼
                       R = 6dc18ea0…
                               │
                               ▼
                    antet de 80 de octeți
                    T = 2²⁴⁴, nonce = 3318
                               │
                               ▼
                  000d2a2b…e2648038 ≤ T
                               │
                               ▼
                Bogdan 200      Ana 299
                comisionul minerului 1
```

### 18.3. Formulele la care poți reveni

| Întrebarea | Formula |
|---|---|
| Cât rămâne? | \(R=I-B-F\) |
| Cât este comisionul? | \(F=\sum I_i-\sum O_i\) |
| Câte șiruri au \(b\) biți? | \(2^b\) |
| Cum citești cifrele binare \(b_i\)? | \(x=\sum_i b_i2^i\) |
| Cum rotești la dreapta? | \(R_j(x)=\lfloor x/2^j\rfloor+(x\bmod2^j)2^{b-j}\) |
| Cum aduni cuvinte? | \(a\boxplus b=(a+b)\bmod2^{32}\) |
| Cum numeri biții diferiți? | Numărul de biți 1 din \(x\oplus y\) |
| Câte zerouri adaugi? | \(t=(-l-1-64)\bmod512\) |
| Cum extinzi mesajul? | \(W_i=W_{i-16}\boxplus\sigma_0(W_{i-15})\boxplus W_{i-7}\boxplus\sigma_1(W_{i-2})\) |
| Ce alege un bit? | \(\operatorname{Ch}=(e\land f)\oplus(\neg e\land g)\) |
| Cum votează trei biți? | \(\operatorname{Maj}=(a\land b)\oplus(a\land c)\oplus(b\land c)\) |
| Ce intră în prima sumă? | \(T_1=h\boxplus\Sigma_1(e)\boxplus\operatorname{Ch}\boxplus K_i\boxplus W_i\) |
| Ce intră în a doua? | \(T_2=\Sigma_0(a)\boxplus\operatorname{Maj}\) |
| Ce cuvinte se recalculează? | \(a'=T_1\boxplus T_2,\ e'=d\boxplus T_1\) |
| Câte perechi poți forma? | \(m(m-1)/2\) |
| Există aniversări comune? | \(1-\prod_{i=0}^{m-1}\frac{365-i}{365}\), unde simbolul produsului cere să înmulțești fracțiile |
| Cum verifici inversul? | \(uu^{-1}\equiv1\pmod p\) |
| Ce puncte accepți? | \(y^2\equiv x^3+7\pmod p\) |
| Cum afli panta? | \(m=(y_2-y_1)/(x_2-x_1)\) |
| Cum dublezi? | \(m=3x_1^2/(2y_1)\) |
| Unde ajungi? | \(x_3=m^2-x_1-x_2,\ y_3=m(x_1-x_3)-y_1\) |
| Care e ordinul? | Cel mai mic \(n>0\) cu \(nG=\mathcal O\) |
| Care e cheia publică? | \(Q=dG\) |
| Cum prelucrezi un bit \(b\) al cheii? | \(P\leftarrow2P+bG\) |
| Cum calculezi hash-ul dublu? | \(D(x)=H(H(x))\) |
| Ce amprentă folosește P2PKH? | \(\operatorname{RIPEMD160}(H(Q_{\rm comprimat}))\) |
| Ce verifică suma de control? | Primii patru octeți din \(D(\text{prefix}\Vert\text{amprentă})\) |
| Cum semnează Ana? | \(r=x_{kG}\bmod n,\ s=k^{-1}(z+rd)\bmod n\) |
| Cum verifică Bogdan? | \(X=(zs^{-1})G+(rs^{-1})Q,\ x_X\bmod n=r\) |
| Cum urci în arbore? | \(D(\text{stânga}\Vert\text{dreapta})\) |
| Cum citești ținta din exemplu? | \(T=C\cdot256^{E-3}\) |
| Ce antet trece? | \(\operatorname{int}_{LE}(D(\text{antet}))\le T\) |
| Ce șansă are o încercare? | \(p_s=(T+1)/2^{256}\) |
| Câte încercări aștepți? | \(E=1/p_s\) |
| Ce șansă ai după \(m\) încercări? | \(1-(1-p_s)^m\) |
| Ce dificultate ai? | \(D_{\rm dif}=T_1/T\) |
| Cum se ajustează ținta? | \(T'\approx Tt/t_0\), în limitele protocolului |
| Cum însumezi munca? | \(\sum_i\lfloor2^{256}/(T_i+1)\rfloor\) |
| Ce șansă ai să egalezi de la \(j\)? | \((q/p)^j\) dacă \(q<p\), altfel 1 |
| Care e subvenția în satoshi? | \(\lfloor 50\cdot10^8/2^j\rfloor\) |
| Cum aduni o serie geometrică finită? | \(1+a+\cdots+a^{m-1}=(1-a^m)/(1-a)\) pentru \(a\ne1\) |
| Ce verifici la Schnorr? | \(sG=R+eQ\), cu convențiile BIP 340 |

### 18.4. Cum refaci experimentul pe calculator

Salvează codul de mai jos ca `verifica_crypto.py` și rulează `python3 verifica_crypto.py`. Folosește Python 3.10 sau mai nou, cu RIPEMD-160 disponibil în `hashlib`. Lasă verificările Python activate. Scriptul nu are nevoie de rețea. Afișează pe rând octeții, starea primei runde, punctele, semnătura, ramurile arborelui și antetul.

În liniile de adunare a punctelor vei vedea întâi cele două puncte, apoi numărătorul și numitorul pantei, inversul numitorului, panta și punctul rezultat. Poți astfel să acoperi ultima coloană, să calculezi singur și abia apoi să compari.

[[SCRIPT:verifica_crypto.py]]

## 19. Ce să-ți amintești când închizi caietul

Imaginează-ți că la intrarea într-o sală de spectacol ai un bilet pe telefon. Faci o captură de ecran și o trimiți pe alt telefon. Ambele ecrane arată un bilet autentic. Câte locuri ai rezervat?

Unul singur. Ca să afli dacă mai poți intra, omul de la ușă trebuie să știe și dacă biletul a fost folosit. Acum imaginează-ți că sala are mai multe intrări și fiecare are propria copie a listei.

Semnătura îl ajută pe cel de la ușă să verifice autorizația. Lista ieșirilor necheltuite îi spune ce mai este disponibil. Paginile legate prin amprente le permit tuturor să compare ordinea înregistrărilor. Munca acumulată le dă o regulă comună pentru alegerea între istorii valide concurente.

Întoarce-te la cele două telefoane ale lui Bogdan. Pe amândouă poți citi aceeași plată. Deschide însă registrul și caută ieșirea T de la poziția zero. Vei găsi o singură linie de 200 de unități. **Poți copia dovada de câte ori vrei. De fiecare dată, ea arată spre aceeași linie.**
