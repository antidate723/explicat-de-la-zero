# De la fâșia de piele la plata pe care o poate verifica oricine

## 1. Ce scrie pe bilet?

Ana îți pune în palmă un bilet pentru Bogdan. Pe el scrie „DOUA MONEDE”. Îl împăturești. Acum imaginează-ți că trebuie să-l dai din mână în mână printr-o piață plină de oameni.

Bogdan îl deschide și citește „DOUA MONEDE”. De unde știe că asta a scris Ana? Mai ales, ce face dacă, peste un ceas, un alt curier îi aduce o copie perfectă? Îi datorează Ana încă două monede?

**Cum trimiți un mesaj prin mâini străine, cum îi dovedești originea și cum faci ca o singură plată să conteze o singură dată?**

```text
                  Ana scrie DOUA MONEDE
                            │
                            ▼
               Cum ascunzi ce scrie?
                            │
                            ▼
            Cum vă puneți de acord asupra unui secret?
                            │
                            ▼
             Cum recunoști mesajul exact?
                            │
                            ▼
              Cine a autorizat plata?
                            │
                            ▼
             A mai fost folosit același ban?
                            │
                            ▼
            Bogdan verifică ce a primit
```

Aceste întrebări au vârste diferite. O să desfaci biletul la sfârșitul fiecărei experiențe și o să folosești ce ai recuperat în experiența următoare. Dacă ai aplica toate metodele vechi una peste alta, ai construi un aparat pe care nimeni nu l-a folosit.

## 2. Schimbi locurile sau schimbi literele?

### 2.1. Bățul pe care încape mesajul

În relatarea despre **scitala** spartană, înfășori o fâșie în jurul unui băț, scrii de-a lungul lui și desfaci fâșia. Bogdan o înfășoară la fel. Așa poți vizualiza procedeul descris în [istoria CrypTool](https://www.cryptool.org/en/education/history/).

Scoate spațiul. Ana și Bogdan au convenit că primul cuvânt are patru litere. Desfă pe hârtie suprafața bățului nostru imaginar. Ai câte două litere pe o spiră.

```text
           spira    1   2   3   4   5
                    D   O   U   A   M   ◀ scrii pe rând
                    O   N   E   D   E
                    │   │   │   │   │
                    ▼   ▼   ▼   ▼   ▼
                   DO  ON  UE  AD  ME   ◀ citești pe coloane
```

Lungimea fiecărui rând e numărul de litere împărțit la numărul de rânduri, adică \(10/2=5\). Pe fâșie apare \(\boxed{\text{DOONUEADME}}\). Bogdan pune prima literă din fiecare pereche sus și a doua jos. Citește DOUAM, apoi ONEDE. Împreună dau DOUAMONEDE.

Ai făcut o **transpunere**, adică ai mutat literele. Numără D-urile înainte și după. Sunt tot două. Iar dacă n-ați convenit unde vine spațiul, procedeul nu-l poate pune singur la loc.

### 2.2. Ceasul lui Cezar

Acum lasă literele la locul lor și înlocuiește fiecare literă cu alta. Asta înseamnă **substituție**. În [exemplul atribuit lui Cezar](https://www.cryptool.org/en/education/history/) înaintezi cu trei poziții. Numărul de pași este **cheia**, informația care alege o transformare dintre mai multe posibile.

```text
  înainte    A B C D E F G H I J K L M N O P Q R S T U V W X Y Z
  după       D E F G H I J K L M N O P Q R S T U V W X Y Z A B C
```

Numerotează de la \(A=0\) la \(Z=25\). După o tură completă ai revenit la aceeași literă. Dintr-un număr de pași păstrezi deci restul împărțirii la \(26\). Îl scrii „mod \(26\)”. De exemplu, pentru Z obții \(25+3=28=26+2\), deci C.

Dacă \(m\) e poziția inițială, \(k\) cheia și \(c\) poziția trimisă, mergi înainte la scriere și înapoi la citire.

\[
c=(m+k)\bmod 26,\qquad m=(c-k)\bmod 26.
\]

| Ce urmărești | Literele în ordinea de pe bilet |
|---|---|
| Mesaj | D O U A M O N E D E |
| Poziții | 3 14 20 0 12 14 13 4 3 4 |
| Aduni trei | 6 17 23 3 15 17 16 7 6 7 |
| Trimiți | G R X D P R Q H G H |

Bogdan primește GRXDPRQHGH. Din G scade trei, obține \(6-3=3\), adică D. Dacă scade numai doi, începe cu E.

### 2.3. Ce rămâne vizibil

Poți amesteca alfabetul în orice ordine, cu condiția ca litere diferite să primească înlocuitori diferiți. Altfel, când citește G, Bogdan n-ar ști ce să pună în loc.

În secolul al IX-lea, [Al-Kindi a descris analiza frecvențelor](https://www.cryptool.org/en/education/history/). **Frecvența relativă** spune ce parte din text ocupă o literă. Împarți numărul aparițiilor ei la numărul total de litere.

\[
f(D)=\frac{2}{10}=0{,}2=20\%=f(G\text{ în mesajul cifrat}).
\]

Și O și E apar la fel de des ca D. Pe un bilet atât de scurt ai o egalitate între trei litere. Ar fi pripit să spui ce literă românească reprezintă G. Observația istorică importantă e că o înlocuire fixă păstrează distribuția aparițiilor, chiar când schimbă etichetele.

Schimbă deplasarea și urmărește ce se întâmplă cu înălțimea barei pentru D atunci când bara își schimbă numele.

[[DEMO:cezar]]

## 3. Dacă alfabetul se schimbă în timp ce scrii?

### 3.1. O cheie pe care o cânți în ritm

Pune degetul pe cele două litere O. Ai vrea ca ele să poată da rezultate diferite. În metoda numită azi **Vigenère**, alegi deplasarea dintr-un cuvânt repetat. [Tratatul lui Vigenère din 1586](https://www.cryptool.org/en/education/history/) descria și o idee diferită, în care mesajul însuși continuă cheia.

```text
  mesaj        D  O  U  A  M  O  N  E  D  E
  cheie        A  N  A  A  N  A  A  N  A  A
  pași         0 13  0  0 13  0  0 13  0  0
  rezultat     D  B  U  A  Z  O  N  R  D  E
```

Primul O devine \((14+13)\bmod26=1\), deci B. Al doilea rămâne O. Dacă numeri locurile de la zero, la locul \(i\) ai terminat câteva cuvinte întregi și ai mai parcurs \(i\bmod 3\) litere. Asta îți spune ce poziție din cheia ANA folosești.

\[
c_i=(m_i+k_{i\bmod 3})\bmod26.
\]

De pildă, pe locul \(7\) ai \(7=2\cdot3+1\). Iei N, aduni \(4+13=17\) și scrii R. Bogdan scade \(13\) și recuperează E.

### 3.2. Ce ai vrea să poți publica

Cuvântul ANA te readuce periodic la același alfabet. În 1863, [Friedrich Kasiski a publicat o analiză statistică](https://www.cryptool.org/en/education/history/) a acestei regularități. Aici știi ritmul fiindcă l-ai ales. Biletul singur nu demonstrează care a fost cheia.

În 1883, [Auguste Kerckhoffs](https://www.cryptool.org/en/education/history/) a formulat o cerință practică. Imaginează-ți că un curier pierde manualul. Ar trebui să poți continua corespondența schimbând doar cheia. De aceea poți citi astăzi descrierea completă a unui algoritm, adică a rețetei de calcul, fără să primești și secretele utilizatorilor.

## 4. Două răspunsuri la problema repetiției

### 4.1. Un carnet pe care îl consumi

În epoca telegrafului apar sistemele asociate cu [Gilbert Vernam](https://www.cryptool.org/en/education/history/). Imaginează-ți că înainte să plece Bogdan ați făcut două copii ale unui carnet. Pentru fiecare literă tragi la sorți, independent, una dintre cele \(26\) de deplasări, cu aceeași probabilitate. Păstrați carnetele secrete și tăiați fiecare rând imediat după folosire. Acesta e principiul cheii de unică folosință, *one-time pad*.

Presupunem că extragerea a dat rândul de mai jos. E un exemplu fix pentru calcul. Nu poți certifica felul în care a fost ales doar privindu-l.

```text
  bilet        D O U A M O N E D E
  carnet       X Q J L B U R K C F
  trimis       A E D L N I E O F J
```

Pentru D aduni \(3+23=26\), deci A. Pentru O aduni \(14+16=30\), deci E. La întoarcere, \((0-23)\bmod26=3\). Ai recuperat D. Păstrează în minte acel A trimis. Ce putea să scrie în locul lui D?

### 4.2. O mașină care schimbă legăturile

Un carnet cât toate mesajele unei armate e greu de distribuit. La **Enigma**, o apăsare mișca roți cu fire electrice numite rotoare. Curentul trecea prin ele, era întors de un reflector și parcurgea roțile în sens invers. Pe panoul din față, cabluri schimbau între ele perechi de litere.

```text
  tastă ──▶ panou ──▶ roți ──╮
                             │ reflector
  lampă ◀── panou ◀── roți ◀─╯
```

La aceeași poziție, drumul electric se poate parcurge invers. Dacă D aprinde G, atunci G ar aprinde D la acea poziție. Pentru a citi tot biletul, Bogdan pornește de la același reglaj și face aceiași pași. Dacă omite o apăsare, roțile nu mai sunt sincronizate.

Numără într-un [model militar cu trei rotoare](https://drops.dagstuhl.de/storage/00lipics/lipics-vol210-cp2021/LIPIcs.CP.2021.13/LIPIcs.CP.2021.13.pdf). Fixăm reflectorul și inelele, alegem trei roți diferite din cinci și punem exact zece cabluri. Numărăm reglaje fizice în acest model.

- Pentru roți ai \(5\cdot4\cdot3=60\) ordini. Fiecare alegere scoate o roată din cutie.
- Pentru ferestre ai \(26^3=17\,576\) poziții inițiale.
- Pentru cabluri alegi, în ordine, câte un capăt dintre literele rămase. Folosești douăzeci de litere și lași șase libere.

Scriem \(n!\) pentru produsul numerelor de la \(1\) la \(n\). Lista capetelor are \(26!/6!\) variante. Poți întoarce fiecare cablu în două feluri și poți reordona cele zece cabluri în \(10!\) feluri fără să schimbi panoul. Împarți tocmai pentru a șterge aceste numărări repetate.

\[
P=\frac{26!}{6!\,2^{10}\,10!}=150\,738\,274\,937\,250.
\]

\[
60\cdot17\,576\cdot P=\boxed{158\,962\,555\,217\,826\,360\,000}.
\]

Cum a fost totuși citită corespondența? [Marian Rejewski și echipa poloneză](https://wmi.amu.edu.pl/wydzial/historia/biogramy/marian-rejewski) au studiat matematic permutările și regularitățile procedurii de transmitere. Mai târziu, [Alan Turing și Gordon Welchman](https://drops.dagstuhl.de/storage/00lipics/lipics-vol210-cp2021/LIPIcs.CP.2021.13/LIPIcs.CP.2021.13.pdf) au folosit, între altele, fragmente probabile din mesaje și constrângeri ale mașinii. Numărul reglajelor singur nu descrie ce dezvăluie felul în care folosești aparatul.

### 4.3. Răspunsul lui Shannon

Întoarce-te la A din carnet. Ar fi putut proveni din D cu cheia X, din A cu cheia A sau din B cu cheia Z. Pentru orice literă inițială \(m\) și rezultat \(c\) există exact o alegere, \(k=(c-m)\bmod26\). Fiecare alegere are aceeași șansă.

Pe tot biletul, fiecare dintre cele zece locuri înmulțește numărul de chei cu \(26\). Una singură duce un mesaj dat în șirul observat. Dacă \(M\) denumește mesajul și \(C\) rezultatul, bara verticală înseamnă „știind că”.

\[
\Pr(C=c\mid M=m)=\frac{1}{26^{10}}=\frac{1}{141\,167\,095\,653\,376}.
\]

Aceeași fracție pentru orice mesaj de aceeași lungime! Dacă înainte credeai că o cerere de bani e mai probabilă decât o poezie, vederea șirului nu schimbă raportul. Acesta e **secretul perfect** formulat matematic de [Claude Shannon în 1949](https://www.cs.virginia.edu/~evans/greatworks/shannon1949.pdf).

Dacă refolosești rândul, cele două rezultate depind de aceeași alegere. Argumentul cu extrageri independente nu mai merge. Mai mult, dacă pe drum primul A devine B, Bogdan citește E în loc de D. Secretul perfect nu garantează că textul a rămas întreg.

## 5. Cum vă înțelegeți fără să vă fi întâlnit?

### 5.1. Secretul din două jumătăți

În anii în care calculatoarele încep să comunice la distanță, apare o problemă de organizare. Dacă Ana trebuie să-i ducă personal carnetul lui Bogdan, ce a câștigat trimițând biletul electronic?

Ralph Merkle a imaginat un teanc de mici enigme din care destinatarul alege una. Alegerea lui contribuie la stabilirea unui secret. [Whitfield Diffie și Martin Hellman discută ideea lui Merkle în articolul din 1976](https://www.cs.columbia.edu/~tal/4261/F14/diffie_1976_new_directions.pdf) și prezintă un schimb pe care îl poți calcula aici.

Ai voie să anunți o valoare, **cheia publică**, și păstrezi pentru tine alta, **cheia privată**. Pentru schimbul nostru toată lumea cunoaște și ceasul cu \(p=23\) poziții și numărul de pornire \(g=5\). Ana alege în secret \(a=6\), Bogdan alege \(b=15\). O putere ca \(5^6\) înseamnă că înmulțești șase factori egali cu cinci.

```text
       Ana                               Bogdan
       a = 6                             b = 15
       A = 5⁶ mod 23 ─────── 8 ─────────▶
                     ◀───── 19 ───────── B = 5¹⁵ mod 23
       19⁶ mod 23                        8¹⁵ mod 23
            │                                 │
            ▼                                 ▼
            2                                 2
```

Poți lua restul după fiecare înmulțire. Dacă un număr e \(23q+r\), înmulțirea cu \(t\) îți dă \(23qt+rt\). Prima parte e un număr întreg de ture. Tot ce contează e \(rt\).

Ridică la pătrat rezultatul precedent. Așa dublezi exponentul, fiindcă pui alături două copii ale aceluiași produs.

| Baza | Puterea întâi | Pătratul | Puterea a patra | Puterea a opta |
|---|---:|---:|---:|---:|
| \(5\) | 5 | \(25\to2\) | \(4\) | \(16\) |
| \(19\) | 19 | \(361\to16\) | \(256\to3\) | \(9\) |
| \(8\) | 8 | \(64\to18\) | \(324\to2\) | \(4\) |

Săgeata arată restul la împărțirea cu \(23\). Descompui \(6=4+2\) și \(15=8+4+2+1\). Înmulțești coloanele corespunzătoare.

\[
A=5^6\bmod23=4\cdot2=8,\qquad
B=5^{15}\bmod23=640\bmod23=19.
\]

Pentru B ai folosit \(16\cdot4\cdot2\cdot5=640\).

\[
K_A=19^6\bmod23=3\cdot16\bmod23=48\bmod23=2.
\]

\[
K_B=8^{15}\bmod23=4\cdot2\cdot18\cdot8\bmod23
=1152\bmod23=\boxed{2}.
\]

De ce se întâlnesc? Ana face șase copii ale unui produs cu cincisprezece factori. Bogdan face cincisprezece copii ale unui produs cu șase factori. Amândoi au \(6\cdot15=90\) factori.

\[
B^a\equiv(g^b)^a=g^{ba}=g^{ab}=(g^a)^b\equiv A^b\pmod p.
\]

Semnul \(\equiv\) spune că resturile coincid. Nu ai trimis valoarea comună. Încă nu ai verificat însă cine ți-a trimis valorile publice. Dacă la celălalt capăt e un necunoscut, calculul va funcționa și cu el.

Păstrează întâi secretele 6 și 15, apoi schimbă unul și urmărește cum se modifică ambele rezultate finale.

[[DEMO:schimb]]

### 5.2. Ce face calculatorul cu biletul

Când folosești aceeași cheie secretă la ambele capete, ai **criptare simetrică**. Dintr-un secret comun real, un program produce chei pentru scopuri diferite printr-o funcție de derivare. Numărul nostru \(2\) e doar o etichetă de laborator.

Calculatorul scrie fiecare caracter din biletul nostru într-un grup de opt cifre binare, numite **biți**. Grupul se numește **octet**. În codificarea UTF-8, D este \(68=64+4\), adică \(01000100\). Spațiul are și el un octet. Ai \(11\cdot8=88\) biți.

Un cifru pe blocuri amestecă reversibil pachete de lungime fixă. [DES, standardizat în 1977](https://csrc.nist.gov/nist-cyber-history/cryptography/chapter), prelucra blocuri de \(64\) de biți cu o cheie efectivă de \(56\) de biți. Biletul depășește un bloc cu \(88-64=24\) de biți. Spațiul de chei a devenit insuficient. Triplu DES a prelungit viața echipamentelor aplicând succesiv criptare, decriptare și criptare cu chei care puteau diferi. [NIST a retras specificația în 2024](https://www.nist.gov/news-events/news/2023/06/nist-withdraw-special-publication-800-67-revision-2).

Facem aici un salt până la [AES, publicat în 2001](https://csrc.nist.gov/pubs/fips/197/final). Blocul are \(128\) de biți. Cheile pot avea \(128\), \(192\) sau \(256\) de biți. Imaginează-ți blocul ca pe un pătrat de \(4\cdot4=16\) octeți. Într-o rundă obișnuită, AES înlocuiește octeții după un tabel, deplasează rânduri, combină octeții pe coloane și aplică o cheie calculată pentru acea rundă. Ultima rundă omite combinarea coloanelor.

**Modul de operare** spune cum folosești blocurile pentru un mesaj întreg. În modul ECB, două blocuri identice sub aceeași cheie dau rezultate identice. În modul cu contor, cifrezi valori succesive ale unui contor și combini rezultatul cu mesajul. Poți folosi doar cât îți trebuie din ultimul bloc.

```text
  valoare unică + contor ──▶ AES cu cheia comună
                                      │
                                      ▼
  bilet ───────────────────▶ combinare bit cu bit ──▶ text cifrat
```

Combinația se numește **XOR**. Biți egali dau zero, biți diferiți dau unu. Un bit de mască egal cu unu întoarce bitul mesajului. Aplică aceeași mască de două ori și îl întorci la loc.

```text
  D                  01000100
  mască aleasă       00000010
  după XOR           01000110
  încă un XOR        01000100
```

Am ales masca după secretul nostru mic, fără să simulăm AES. [GCM](https://csrc.nist.gov/pubs/sp/800/38/d/final) combină modul cu contor cu o etichetă care verifică integritatea. Valoarea de pornire, numită *nonce*, trebuie să fie unică pentru cheia folosită. Dacă o repeți, poți repeta masca și compromite inclusiv verificarea.

## 6. Cum poate oricine să verifice sigiliul Anei?

### 6.1. Două operații care se desfac una pe alta

Revenim la [articolul RSA din 1978](https://people.csail.mit.edu/rivest/pubs/RSA78.pdf), semnat de Ronald Rivest, Adi Shamir și Leonard Adleman. Alege două numere prime diferite, adică numere mai mari decât unu divizibile doar prin unu și prin ele însele. Folosim \(p=5\) și \(q=11\). Ceasul mare are \(n=pq=55\) poziții. Litera D, cu numărul \(m=3\), încape pe el.

Vrei ca două ridicări succesive la putere să readucă orice mesaj la loc. Dacă exponenții sunt \(e\) și \(d\), exponentul total va fi \(ed\). De unde știi ce să alegi?

Pe ceasul prim cu cinci poziții, înmulțește toate resturile nenule cu trei.

```text
  înainte        1   2   3   4
  ori trei       3   6   9  12
  rest           3   1   4   2
```

Ai aceeași listă în altă ordine. În general, dacă \(p\) e prim și nu divide pe \(m\), două locuri diferite nu se suprapun. Pentru asta \(p\) ar trebui să dividă \(m\) sau diferența locurilor, ambele imposibile. Înmulțește întreaga listă înainte și după. Fiecare loc a primit un factor \(m\).

\[
m^{p-1}(p-1)!\equiv(p-1)!\pmod p.
\]

Poți simplifica produsul fiindcă nu conține niciun factor divizibil cu \(p\). Rămâne \(m^{p-1}\equiv1\pmod p\). Pe ceasurile noastre perioade suficiente sunt \(4\) și \(10\). Produsul \(4\cdot10=40\) e multiplu de ambele. Alegem \(e=3\) și căutăm un multiplu de patruzeci care, mărit cu unu, se împarte la trei.

\[
1+40=41,\qquad 1+2\cdot40=81=3\cdot27,\qquad \boxed{d=27}.
\]

Astfel \(m^{81}=m(m^4)^{20}\) pe primul ceas și \(m^{81}=m(m^{10})^8\) pe celălalt. În fiecare caz obții restul lui \(m\). Dacă \(m\) e deja zero pe unul dintre ceasuri, toate puterile lui pozitive rămân zero acolo. Diferența \(m^{81}-m\) se împarte deci și la cinci și la unsprezece. Fiind prime diferite, se împarte la produsul lor. Asta dovedește revenirea pentru toate mesajele.

### 6.2. Trimite D și recuperează-l

Dacă publici \((n,e)=(55,3)\), oricine poate calcula pentru tine \(c=3^3\bmod55=27\). Cu exponentul privat \(d=27\) recuperezi litera. Faptul că rezultatul și exponentul au aceeași valoare e o coincidență.

| Exponent | Calculul restului pentru baza 27 |
|---:|---|
| 2 | \(729\bmod55=14\) |
| 4 | \(14^2\bmod55=31\) |
| 8 | \(31^2\bmod55=26\) |
| 16 | \(26^2\bmod55=16\) |

Cum \(27=16+8+2+1\), înmulțești succesiv și păstrezi resturile.

\[
16\cdot26\to31,\quad31\cdot14\to49,\quad49\cdot27\to\boxed{3}.
\]

Acum inversează rolurile. Ana aplică exponentul privat, iar Bogdan folosește doar informația publică. Așa vezi ideea unei **semnături digitale**, o dovadă legată de mesaj pe care o poate verifica și altcineva.

\[
s=3^{27}\bmod55=42,\qquad 42^3\bmod55=3.
\]

Dacă Bogdan primește E, adică \(4\), egalitatea cu rezultatul \(3\) e falsă. Deocamdată semnătura acoperă numai D. Schimbă ultimul E și verificarea literei D nu observă nimic. Vom lega semnătura de tot biletul. În practică se folosesc [codificări RSA distincte pentru criptare și semnare](https://www.rfc-editor.org/rfc/rfc8017), precum OAEP și PSS. Operațiile brute de aici sunt exerciții de aritmetică.

## 7. Două întrebări din 1982

### 7.1. Poate banca semna fără să citească?

Ana vrea un cupon în valoare de două monede. Banca folosește o cheie rezervată acestei valori. Ana vrea ca banca să poată verifica ulterior cuponul fără să recunoască seria pe care a semnat-o la retragere. [David Chaum a propus semnăturile oarbe](https://farside.co.uk/wp-content/uploads/2018/02/Chaum.BlindSigForPayment.1982.pdf) pentru această problemă.

Ia valoarea recuperată \(m=3\) drept serie de laborator. Banca are, pentru exercițiu, aceleași numere RSA. Ana alege un factor de ascundere \(r=2\). Trebuie să-l poată anula. Pe ceasul nostru, \(2\cdot28=56\equiv1\pmod{55}\), deci înmulțirea cu \(28\) îl anulează.

```text
  Ana ascunde seria 3 ──── 24 ────▶ banca semnează
  Ana scoate masca    ◀─── 29 ───── banca trimite rezultatul
           │
           ▼
  Bogdan vede seria 3 și semnătura 42
```

De ce înmulțești seria cu \(r^e\)? Pentru că banca va ridica totul la puterea \(d\). Din demonstrația precedentă, \(r^{ed}\) revine la \(r\). Pe ceasul cu \(n\) poziții obții astfel

\[
(mr^e)^d=m^d r^{ed}\equiv m^d r\pmod n.
\]

| Pas | Calcul |
|---|---|
| Ana ascunde | \(3\cdot2^3\bmod55=24\) |
| Banca semnează | \(24^{27}\bmod55=29\) |
| Ana scoate masca | \(29\cdot28\bmod55=42\) |
| Bogdan verifică | \(42^3\bmod55=3\) |

Ai obținut chiar semnătura de la capitolul precedent. Într-un sistem real seria și masca sunt alese aleatoriu din spații mari. În exemplu ai văzut toate alegerile, deci nu există intimitate față de cititor.

Ce se întâmplă dacă Ana fotocopiază cuponul? Ambele copii trec verificarea. La încasare, banca poate verifica dacă seria figurează deja în lista celor folosite. [DigiCash a testat ecash cu bănci](https://chaum.com/ecash/) în anii ’90. Ai confidențialitate la plată, dar depinzi în continuare de emitent.

### 7.2. Cine ține lista dacă dispar băncile?

În [problema generalilor bizantini](https://lamport.azurewebsites.net/pubs/byz.pdf), Leslie Lamport, Robert Shostak și Marshall Pease întreabă cum pot participanții loiali să ia aceeași decizie când unii trimit informații contradictorii. Un ordin semnat poate fi autentic și totuși să contrazică alt ordin autentic.

```text
                         seria 3
                       ╱         ╲
              către Bogdan      către altcineva
                    │                 │
               văzută întâi      văzută întâi
                  la vest           la est
```

Fiecare contabil începe cu o serie disponibilă. După o plată rămân \(1-1=0\) exemplare disponibile. Problema e că în vest și în est s-a scăzut câte un exemplar în favoarea altui om. Pentru o decizie comună ai nevoie de reguli despre ordinea plăților și despre ce presupui că pot face participanții rău intenționați. Vom reveni la cele două copii.

## 8. Ce poți dovedi păstrând un secret?

### 8.1. Două hărți identice

Pune pe masă două hărți identice cu o monedă minusculă desenată printre case. Ana știe locul. Bogdan vrea să se convingă că Ana a găsit moneda, dar vrea să continue să o caute și el.

Ana ia un carton opac mult mai mare decât harta, cu o gaură cât moneda. În spatele unui paravan mută harta până când se vede moneda prin gaură. Îi arată lui Bogdan cartonul. Marginile hărții sunt complet ascunse. Bogdan recunoaște moneda, dar nu știe ce distanță o desparte de margini. Presupunem că Ana are doar harta originală și nu poate adăuga alt desen.

Asta îți dă intuiția unei **dovezi fără divulgare de informații**, în engleză *zero-knowledge*. [Goldwasser, Micali și Rackoff](https://epubs.siam.org/doi/10.1137/0218012) au dat ideii o definiție matematică în anii ’80. Testul e mai exigent decât simpla absență a secretului din conversație. Ceea ce vede verificatorul trebuie să poată fi reprodus cu aceeași distribuție fără acces la secret, în condițiile precizate de protocol.

### 8.2. O altă tablă pentru calcule

Tot în anii ’80, [Victor Miller și Neal Koblitz](https://www.i2m.univ-amu.fr/perso/david.kohel/pub/geomarith-cca.pdf) au propus folosirea curbelor eliptice în criptografie. În loc de numere pe un ceas lucrezi cu perechi de coordonate care respectă o ecuație. În exemplul nostru, toate calculele se fac cu resturi la \(17\).

\[
y^2\equiv x^3+2x+2\pmod{17}.
\]

Ia seria \(x=3\). În dreapta ai \(27+6+2=35\), care lasă restul \(1\). În stânga merg și \(y=1\), și \(y=16\), fiindcă \(16^2=256=15\cdot17+1\). Punctele \((3,1)\) și \((3,16)\) sunt diferite. Același x nu identifică întotdeauna un singur punct.

Există o regulă de adunare a punctelor. Dacă alegi un punct de pornire \(G\) și îl aduni de \(a\) ori, scrii \(A=aG\). Pentru un schimb de chei, \(a(bG)=b(aG)\), din același motiv pentru care ai numărat aceiași factori mai devreme. Găsești desenul dreptei, regula de adunare și calculul până la semnătură în [partea despre matematica Bitcoin](crypto.html). Curba de aici e una de exercițiu.

### 8.3. Ana răspunde unei întrebări neașteptate

Într-o identificare de tip **Schnorr**, Bogdan vrea să vadă că Ana cunoaște secretul asociat unei valori publice. Revenim la ceasul cu \(23\) de poziții, de data asta cu baza \(g=2\). După \(11\) factori ajungi la \(2^{11}=2048=89\cdot23+1\). Așadar, poți reduce exponenții modulo \(11\). E important să deosebești ceasul exponenților de cel al rezultatelor.

Ana păstrează \(x=6\) și publică \(Y=2^6\bmod23=18\). Urmărește [varianta interactivă din RFC 8235](https://www.rfc-editor.org/rfc/rfc8235#section-2.2). Folosim convenția cu plus la răspuns, deci mutăm factorul public pe partea cealaltă a egalității.

```text
  Ana                                          Bogdan
  alege temporar r = 4
  T = 2⁴ mod 23 ─────────── 16 ───────────────▶
                ◀─────────── 2 ─────────────── alege c la întâmplare
  s = (4 + 2·6) mod 11 ───── 5 ───────────────▶ verifică
```

Ana fixează întâi valoarea \(T\). Abia apoi află întrebarea \(c\). Răspunsul \(s=(r+cx)\bmod11\) e \(16\bmod11=5\). De ce poate Bogdan să-l verifice fără să știe \(x\)?

\[
g^s\equiv g^{r+cx}=g^r(g^x)^c=T Y^c\pmod{23}.
\]

În stânga, \(2^5\bmod23=9\). În dreapta, \(18^2\bmod23=2\), apoi \(16\cdot2\bmod23=9\). Dacă răspunsul primit ar fi \(6\), în stânga ai avea \(18\), iar în dreapta tot \(9\).

Ce vede un verificator care urmează regulile? Trei valori. Imaginează-ți un regizor care scrie o conversație fictivă. Poate alege întrebarea și răspunsul uniform, apoi calcula valoarea inițială din egalitate. Pentru fiecare întrebare, adunarea unei constante la un număr temporar uniform păstrează toate răspunsurile la fel de probabile. De aceea conversația scrisă arată la fel ca una reală. În dialogul viu, ordinea e decisivă. Ana trebuie să se angajeze înainte să audă întrebarea. Numărul temporar trebuie să fie proaspăt și secret.

Această demonstrație privește cunoașterea secretului. Nu spune că Ana a autorizat plata către Bogdan.

## 9. Cum legi semnătura de fiecare literă?

### 9.1. Plicul electronic și disputa despre chei

În 1991, [Phil Zimmermann a publicat PGP](https://www.internethalloffame.org/inductee/philip-zimmermann/), prescurtarea de la *Pretty Good Privacy*. Imaginează-ți că Ana generează o cheie pentru o scrisoare, închide scrisoarea cu ea și apoi protejează cheia scurtă folosind cheia publică a lui Bogdan. Bogdan desface întâi cheia, apoi scrisoarea. Așa combini criptarea simetrică și pe cea cu cheie publică.

[Manifestul cypherpunk din 1993](https://www.activism.net/cypherpunk/manifesto.html) susținea că oamenii trebuie să poată decide ce dezvăluie despre ei și să construiască programe pentru asta. În disputele numite „războaiele criptografiei”, guvernele, cercetătorii și utilizatorii s-au confruntat în chestiuni precum restricțiile de export asupra programelor criptografice. [Ancheta privind distribuirea PGP](https://www.internethalloffame.org/official-biography-philip-zimmermann/) arată de ce conta inclusiv posibilitatea de a trimite un program peste graniță.

### 9.2. Amprenta întregului bilet

Pune spațiul înapoi după DOUA. O **funcție hash** primește octeți și produce o amprentă. Pentru funcția aleasă aici, amprenta are aceeași lungime indiferent cât text îi dai. Vom scrie \(H(M)\) pentru amprenta mesajului \(M\).

Ai la dispoziție mai multe texte posibile decât amprente. Dacă pui câte un bilet în sertarul indicat de amprenta lui, la un moment dat două bilete diferite vor împărți un sertar. Asta se numește **coliziune**. Pentru semnături contează rezistența la găsirea unor asemenea perechi.

[MD5](https://www.rfc-editor.org/rfc/rfc6151) și [SHA-1](https://www.nist.gov/news-events/news/2022/12/nist-retires-sha-1-cryptographic-algorithm) au pierdut această garanție practică. [SHA-2 și SHA-3](https://csrc.nist.gov/Projects/hash-functions) sunt familii cu construcții diferite. SHA-256, din familia SHA-2, actualizează o stare internă bloc după bloc. SHA-3 folosește o construcție numită burete, care absoarbe intrarea și apoi extrage rezultatul.

Calculează SHA-256 pe literele mari, cu un singur spațiu, fără ghilimele și fără rând nou. O cifră în baza șaisprezece reprezintă patru biți, fiindcă \(2^4=16\). După 9 vin a, b, c, d, e, f. Ai \(256/4=64\) cifre. Iată amprenta reală.

```text
1ef42bea81c73f88b633d28d60ebf4e7f12852f5dd6d7e83814369c4c3cbb5f0
```

Pune un punct după ultimul E și recalculează.

```text
b952875d1283d79e5536447e808673309de082a5d1a4b7f27ae82922a065b782
```

Citește prima pereche. Inițial era \(1\cdot16+14=30\). Acum ai \(11\cdot16+9=185\). Scriptul calculează toate cifrele. Pentru a vedea cum se prelucrează biții, poți deschide [capitolul despre amprente](crypto.html).

Ca să încapi pe ceasul RSA, citești întreaga amprentă ca pe un număr și păstrezi restul la \(55\). Cum faci asta fără un calculator uriaș? Când lipești o cifră \(v\) la dreapta unui număr în baza șaisprezece, înmulțești ce aveai cu \(16\) și aduni cifra. Pornești cu restul \(u=0\) și repeți \(u\leftarrow(16u+v)\bmod55\). Pentru începutul 1ef treci prin \(1\), \(30\), apoi \(495\bmod55=0\).

| Bilet | Rest final | Semnătura verificată |
|---|---:|---|
| DOUA MONEDE | 39 | \(39^{27}\bmod55=19\), apoi \(19^3\bmod55=39\) |
| DOUA MONEDE. | 52 | Vechea semnătură dă \(39\ne52\) |

Acum și ultima literă intră în calcul. Reducerea la numai \(55\) de sertare e o simplificare severă, folosită exclusiv ca să legăm amprenta de calculul de pe tablă.

### 9.3. Când ajunge un secret comun

Dacă trimiți biletul împreună cu amprenta lui, orice curier poate calcula amprenta unui bilet nou. Ana și Bogdan pot folosi în schimb un **cod de autentificare a mesajului**, prescurtat MAC. Ca să-l calculezi ai nevoie și de cheie.

[HMAC](https://www.rfc-editor.org/rfc/rfc2104) aplică funcția hash de două ori. Pregătești cheia la lungimea unui bloc și o combini prin XOR cu două măști fixe diferite. Numește rezultatele \(K_i\) și \(K_o\). Semnul \(\parallel\) înseamnă „lipește octeții în această ordine”.

\[
T=H(K_o\parallel H(K_i\parallel M)).
\]

Pentru a putea reproduce experiența, cheia de probă e caracterul „2” din rezultatul schimbului, adică octetul \(50\). Cu SHA-256 și biletul fără punct obții

```text
a63839aaa8b05c380b78a3b749e0536ab51e14242c0218fe38bbeea6d20645e9
```

Bogdan calculează aceeași etichetă și o compară cu cea primită. Ar putea însă să o producă și el. Dacă vrea să convingă un arbitru că Ana a semnat, are nevoie de o semnătură verificabilă public.

### 9.4. De unde știi a cui e cheia publică?

Un **certificat** e un document semnat care leagă o cheie publică de un nume, de exemplu numele unui site. Browserul verifică numele, perioada de valabilitate și lanțul de semnături până la o autoritate în care are deja încredere.

Într-o conexiune web obișnuită cu [TLS 1.3, descris în 2018](https://www.rfc-editor.org/rfc/rfc8446), serverul dovedește și că deține cheia privată asociată certificatului, semnând date despre conversația de până atunci. Schimbul de chei stabilește secretele conexiunii. Criptarea autentificată protejează datele care urmează.

```text
  nume cerut ──▶ certificat ──▶ semnătura conversației
                                         │
  schimb de chei ────────────────────────┘
                         │
                         ▼
           chei pentru datele trimise în fiecare sens
```

Dacă Ana deschide alt domeniu, o conexiune perfect validă o poate lega de altcineva. Pentru situații concrete vezi [partea despre înșelătorii și protecție](scam.html).

## 10. Când un mesaj devine bani

### 10.1. Munca pe care o verifici dintr-un calcul

În loc să ceară bani pentru fiecare e-mail, [Adam Back a propus Hashcash](https://cdn.nakamotoinstitute.org/docs/hashcash.pdf). Expeditorul atașează dovada unui efort de calcul. Destinatarul o verifică ieftin. Ideea urmărea să facă trimiterea în masă costisitoare.

În macheta noastră lipești la bilet scrierea zecimală a unui contor, fără spațiu suplimentar. Începi cu zero. Vrei ca prima cifră a amprentei SHA-256 să fie zero. Scriptul găsește prima potrivire pentru DOUA MONEDE9.

```text
0cef24cf6aabc96f55d6746d2b8a4c4e5244c27445cea0706f044b761182e268
```

De la \(0\) la \(9\) inclusiv sunt \(9-0+1=10\) încercări. Bogdan face una. Dacă presupui că prima cifră e uniformă și încercările sunt independente, probabilitatea de succes e \(1/16\). Pentru media \(E\) numeri prima încercare și, dacă a eșuat, o iei de la capăt.

\[
E=1+\frac{15}{16}E,\qquad \frac{E}{16}=1,\qquad \boxed{E=16}.
\]

Media și observația noastră diferă. Nicio regulă nu obligă succesul să vină exact la medie. Acesta e un timbru didactic. Formatul Hashcash original și antetul unui bloc Bitcoin sunt diferite.

### 10.2. Ce mai lipsea?

| Proiect | Ce putea face Bogdan | Ce întrebare rămânea |
|---|---|---|
| [DigiCash](https://chaum.com/ecash/) | Prezenta băncii un cupon semnat | Cine emite și verifică seriile dacă banca dispare? |
| [Hashcash](https://cdn.nakamotoinstitute.org/docs/hashcash.pdf) | Verifica munca pentru un mesaj | Cum transferă timbrul altcuiva fără să păstreze o copie utilizabilă? |
| [b-money, Wei Dai](https://www.weidai.com/bmoney.txt) | Urmări solduri pe baza mesajelor semnate | Cum obțin toți aceeași ordine într-o rețea în care mesajele întârzie? Prima variantă presupunea o difuzare sincronă. |
| [RPOW, Hal Finney](https://nakamotoinstitute.org/finney/rpow/) | Schimba o dovadă folosită cu un jeton nou | Cine garantează funcționarea serverului și a echipamentului special în care rulează? |
| [bit gold, Nick Szabo](https://unenumerated.blogspot.com/2005/12/bit-gold.html) | Lega dovezi de muncă datate și istoricul proprietății | Cum organizezi registrul titlurilor și cum compari munca produsă de echipamente diferite? |

### 10.3. Ce a combinat Satoshi

În [anunțul din octombrie 2008](https://www.metzdowd.com/pipermail/cryptography/2008-October/014810.html), Satoshi Nakamoto propunea un sistem electronic de plată între participanți. În [ianuarie 2009 a anunțat programul](https://www.metzdowd.com/pipermail/cryptography/2009-January/014994.html). Citește acum [articolul Bitcoin](https://bitcoin.org/bitcoin.pdf) cu cele două copii ale cuponului în minte.

O plată veche a lăsat Anei dreptul de a cheltui două monede. Ana indică exact acel drept și condiția nouă de cheltuire, legată de Bogdan. Semnează datele cerute de regulile tranzacției. Într-un exemplu fără comision, dacă mută întreaga sumă, îi rămân \(2-2=0\) monede din acel drept.

```text
  drept vechi al Anei ──▶ plată semnată ──▶ drept nou al lui Bogdan
           │
           ╰────────────▶ a doua folosire în aceeași istorie
                                          │
                                          ▼
                                       respinsă
```

Calculatoarele verifică regulile și grupează plăți în pagini numite blocuri. Fiecare bloc indică printr-o amprentă blocul precedent. Dovada de muncă privește și această legătură. Dintre istoriile valide cunoscute, participanții o urmează pe cea cu cea mai multă muncă acumulată. O istorie cu o plată invalidă nu devine validă prin adăugarea de muncă.

Dacă două pagini apar aproape simultan, vestul și estul pot vedea temporar istorii diferite. În ipotezele articolului despre comunicare și predominanța puterii de calcul oneste, blocurile următoare fac tot mai puțin probabilă răsturnarea unei plăți confirmate. Acordul acesta probabilistic are alte ipoteze decât problema clasică a generalilor.

Semnăturile, amprentele, datarea prin legături între înregistrări și munca verificabilă existau. Contribuția a fost felul în care verificarea independentă, selecția istoriei prin muncă și recompensarea producătorilor de blocuri funcționează împreună într-o rețea deschisă.

În Bitcoin, textul DOUA MONEDE nu e o tranzacție. Nu trimiți nici cheia comună, nici cuponul lui Chaum. [Matematica Bitcoin](crypto.html) construiește plata completă, iar [partea despre rețea](retea.html) urmărește cum ajunge la ceilalți.

## 11. Ce se schimbă după Bitcoin?

### 11.1. Dacă plata are o condiție

La [lansarea Ethereum din 2015](https://blog.ethereum.org/en/2015/07/30/ethereum-launches), o idee centrală era executarea de programe de către participanții care verifică registrul. Un astfel de program păstrat în registru se numește **contract inteligent**. Imaginează-ți că programul eliberează cele două monede numai după ce primește confirmarea convenită. Dacă pornește cu două și eliberează două, soldul lui devine zero. Cine confirmă că pachetul fizic a ajuns rămâne o problemă separată.

Dovezile fără divulgare au căpătat și ele o utilizare nouă. Un program poate prezenta o dovadă pentru corectitudinea unei întregi serii de schimbări. Ce informații rămân ascunse depinde de construcție. Vezi [partea despre contracte](altcoin.html) și [partea despre piață și DeFi](piata.html).

### 11.2. O întrebare mai veche decât Bitcoin

Un calculator cuantic manipulează stări ale căror contribuții se pot întări sau anula înainte de măsurare. Rezultatul măsurării e clasic. Un algoritm cuantic trebuie să organizeze acele contribuții astfel încât măsurarea să dea informație utilă.

Deja în anii ’90, [Peter Shor](https://arxiv.org/abs/quant-ph/9508027) arătase că un calculator cuantic suficient de capabil ar schimba premisele matematice ale RSA și ale schimburilor clasice de tip Diffie–Hellman, inclusiv pe curbe. [Lov Grover](https://arxiv.org/abs/quant-ph/9605043) a descris o îmbunătățire cuantică pentru căutarea nestructurată. Sunt rezultate teoretice diferite. Niciunul nu oferă o dată la care un anumit calculator va exista.

### 11.3. Ce înlocuiești la cele două capete

În [august 2024, NIST a publicat trei standarde post-cuantice](https://www.nist.gov/news-events/news/2024/08/nist-releases-first-3-finalized-post-quantum-encryption-standards). „Post-cuantic” descrie obiectivul de protecție. Programele rulează pe calculatoare obișnuite.

| Standard publicat | Rol pe drumul biletului |
|---|---|
| FIPS 203, ML-KEM | Stabilește un secret comun prin încapsulare |
| FIPS 204, ML-DSA | Produce și verifică semnături folosind rețele matematice de puncte |
| FIPS 205, SLH-DSA | Produce și verifică semnături folosind funcții hash |

La încapsulare, Bogdan publică o cheie. Ana folosește cheia și alegeri aleatorii ca să producă împreună un secret și o capsulă pe care o transmite. Bogdan aplică operația de deschidere cu cheia privată și obține același secret. Abia apoi folosiți criptarea simetrică pentru bilet. Ca și în 1976, rămâne de verificat a cui este cheia publică.

```text
  Bogdan ─── cheia publică ──▶ Ana
  Bogdan ◀──── capsula ─────── Ana
     │                          │
     ▼                          ▼
  secret comun              secret comun
```

Acestea sunt rolurile standardelor de la publicare. Nu presupunem că Bitcoin sau toate site-urile le-au adoptat.

## 12. Biletul, cap la cap

### 12.1. Urmărește ce păstrezi

Desfaci fâșia, pui literele la loc, apoi încerci pe rând fiecare alfabet. De fiecare dată Bogdan trebuie să recupereze același text. După ce pui spațiul înapoi, ai un șir precis de octeți. De aici pornesc două verificări diferite. Un prieten cu care împarți un secret verifică eticheta. Un arbitru care cunoaște cheia publică verifică semnătura.

```text
  DOUA MONEDE ──▶ DOUAMONEDE ──▶ DOONUEADME pe fâșie
                       │
                       ├──▶ GRXDPRQHGH cu cheia 3
                       ├──▶ DBUAZONRDE cu ANA
                       ╰──▶ AEDLNIEOFJ cu carnetul
                                  │
                       recuperezi DOUAMONEDE
                                  │
                         pui spațiul la loc
                                  ▼
                       DOUA MONEDE, 11 octeți
                                  │
        ╭─────────────────────────┴────────────────────╮
        ▼                                              ▼
  schimb 8 și 19                                SHA-256, 1ef4…
  secret comun 2                                rest la 55 = 39
  HMAC, a638…                                   semnătură 19
        │                                              │
        ▼                                              ▼
  verifică Bogdan                               verifică oricine
```

Dacă ai ales în schimb povestea cu banca, urmărești seria cuponului. Dacă ai ales registrul distribuit, urmărești dreptul de cheltuire. Aceste două rânduri sunt alternative.

```text
  bancă       3 ──▶ 24 ──▶ 29 ──▶ 42 ──▶ verifici seria 3
  registru    2 la Ana ──▶ o plată ──▶ 0 la Ana, 2 la Bogdan
```

Numărul \(19\) de la schimbul de chei și semnătura \(19\) provin din calcule independente. Dacă pui punct după bilet, se schimbă amprenta și semnătura necesară. Schimbul deja făcut rămâne același.

### 12.2. Formulele la care poți reveni

| Întrebarea | Regula | Rezultat în caiet |
|---|---|---|
| Câte coloane? | litere împărțite la rânduri | \(10/2=5\) |
| Cum deplasezi și revii? | \(c=(m+k)\bmod26\), apoi scazi cheia | D devine G și revine la D |
| Cât de des apare D? | \(f=N_D/N\), apariții împărțite la lungime | \(2/10=20\%\) |
| Ce literă a cheii folosești? | \(k_{i\bmod L}\), pentru lungimea \(L\) | \(7\bmod3=1\) |
| Câte chei duc la un rezultat fix? | \(k_i=(c_i-m_i)\bmod26\) | una din \(26^{10}\) |
| Câte reglaje numărăm? | \(60\cdot26^3\cdot26!/(6!2^{10}10!)\) | \(158\,962\,555\,217\,826\,360\,000\) |
| Cum anulezi masca de biți? | \((m\oplus k)\oplus k=m\), cu \(\oplus\) pentru XOR | \(68\to70\to68\) |
| Ce obține fiecare la schimb? | \(K=g^{ab}\bmod p\) | \(5^{90}\bmod23=2\) |
| Cum alegi exponenții RSA aici? | \(ed=1+2(p-1)(q-1)\) | \(3\cdot27=81\) |
| Cum recuperezi litera? | \(c=m^e\bmod n\), apoi \(c^d\bmod n\) | \(3\to27\to3\) |
| Cum scoți masca lui Chaum? | \((mr^e)^d r^{-1}\equiv m^d\pmod n\) | \(29\cdot28\bmod55=42\) |
| E punctul pe curbă? | \(y^2\equiv x^3+2x+2\pmod{17}\) | \((3,1)\) verifică relația |
| E corect răspunsul Schnorr? | \(g^s\equiv TY^c\pmod p\) | \(9=9\) |
| Cum reduci amprenta? | \(u\leftarrow(16u+v)\bmod55\) | \(39\) sau \(52\) |
| Cum verifici semnătura de probă? | \(s^e\bmod n=H(M)\bmod n\) | \(19^3\bmod55=39\) |
| Cum autentifici cu cheia comună? | \(H(K_o\parallel H(K_i\parallel M))\) | a638… |
| Cât aștepți în medie pentru timbru? | \(E=1+(15/16)E\) | \(16\) încercări |
| Cât rămâne din dreptul consumat? | valoarea inițială minus plata, fără comision | \(2-2=0\) |

Poți reproduce calculele. Salvează codul de mai jos ca `verifica_istorie.py` și rulează `python3 verifica_istorie.py`.

[[SCRIPT:verifica_istorie.py]]

### 12.3. Ce să-ți amintești

Gândește-te la garderoba unui teatru. Un plic închis ascunde ce scrie pe bon. O ștampilă verificabilă îți spune cine l-a emis. Dar dacă două persoane vin cu copii ale aceluiași bon, garderobierul trebuie să știe și dacă a dat deja haina. Asta era întrebarea de pe al doilea bilet al lui Bogdan.

## 13. Cronologia ideilor

Anii marchează evenimentul indicat în dreapta. O publicare, un experiment și adoptarea unui standard pot avea date diferite.

| Când | Ce s-a schimbat |
|---|---|
| Antichitate | [Scitala și deplasarea lui Cezar](https://www.cryptool.org/en/education/history/) ilustrează transpunerea și substituția. |
| Secolul al IX-lea | [Al-Kindi](https://www.cryptool.org/en/education/history/) descrie analiza frecvențelor. |
| 1586 | [Vigenère](https://www.cryptool.org/en/education/history/) publică tratatul despre cifruri. |
| 1863 | [Kasiski](https://www.cryptool.org/en/education/history/) publică analiza cifrurilor periodice. |
| 1883 | [Kerckhoffs](https://www.cryptool.org/en/education/history/) cere ca metoda să poată fi cunoscută. |
| Începutul secolului XX | [Vernam și telegrafia cifrată](https://www.cryptool.org/en/education/history/) deschid drumul cheii de unică folosință. |
| Anii ’30 și al Doilea Război Mondial | [Rejewski](https://wmi.amu.edu.pl/wydzial/historia/biogramy/marian-rejewski), apoi [Turing și colegii săi](https://drops.dagstuhl.de/storage/00lipics/lipics-vol210-cp2021/LIPIcs.CP.2021.13/LIPIcs.CP.2021.13.pdf) studiază Enigma. |
| 1949 | [Shannon](https://www.cs.virginia.edu/~evans/greatworks/shannon1949.pdf) publică teoria secretului perfect. |
| 1976 | [Diffie și Hellman](https://www.cs.columbia.edu/~tal/4261/F14/diffie_1976_new_directions.pdf) descriu schimbul public și discută ideea lui Merkle. |
| 1977 | [DES](https://csrc.nist.gov/nist-cyber-history/cryptography/chapter) devine standard federal american. |
| 1978 | Apare [articolul RSA](https://people.csail.mit.edu/rivest/pubs/RSA78.pdf). |
| 1982 | [Chaum](https://chaum.com/publications/) prezintă semnături oarbe. [Lamport, Shostak și Pease](https://lamport.azurewebsites.net/pubs/byz.pdf) publică problema generalilor bizantini. |
| Anii ’80 | Apar [criptografia pe curbe](https://www.i2m.univ-amu.fr/perso/david.kohel/pub/geomarith-cca.pdf) și [dovezile fără divulgare](https://epubs.siam.org/doi/10.1137/0218012). |
| În jurul anului 1990 | [Schnorr](https://www.rfc-editor.org/rfc/rfc8235#section-7) propune identificarea și semnăturile care îi poartă numele. |
| 1991–1993 | [PGP](https://www.internethalloffame.org/inductee/philip-zimmermann/), [specificația MD5](https://www.rfc-editor.org/rfc/rfc1321) și [manifestul cypherpunk](https://www.activism.net/cypherpunk/manifesto.html) apar în această ordine. |
| Anii ’90 | [DigiCash](https://chaum.com/ecash/) testează plăți bancare electronice. Au loc [disputele despre exportul criptografiei](https://www.internethalloffame.org/official-biography-philip-zimmermann/). |
| 1994–1996 | [Shor](https://arxiv.org/abs/quant-ph/9508027) și [Grover](https://arxiv.org/abs/quant-ph/9605043) schimbă perspectiva asupra calculului cuantic. În 1995 apare [SHA-1](https://www.nist.gov/news-events/news/2022/12/nist-retires-sha-1-cryptographic-algorithm). |
| 1997 | Sunt descrise [HMAC](https://www.rfc-editor.org/rfc/rfc2104) și prima versiune [Hashcash](https://cdn.nakamotoinstitute.org/docs/hashcash.pdf). |
| 1998 | Wei Dai publică [b-money](https://nakamotoinstitute.org/library/b-money/). |
| Tranziția spre anii 2000 | [Triplu DES](https://www.nist.gov/news-events/news/2023/06/nist-withdraw-special-publication-800-67-revision-2) prelungește folosirea DES. |
| 2001–2002 | Sunt standardizate [AES](https://csrc.nist.gov/pubs/fips/197/final) și primele funcții [SHA-2](https://csrc.nist.gov/Projects/hash-functions). |
| 2004–2005 | Finney prezintă [RPOW](https://nakamotoinstitute.org/library/rpow/). Szabo publică [descrierea bit gold](https://unenumerated.blogspot.com/2005/12/bit-gold.html). |
| 2007 | NIST publică [modul GCM](https://csrc.nist.gov/pubs/sp/800/38/d/final). |
| 2008–2009 | Apar [articolul Bitcoin](https://www.metzdowd.com/pipermail/cryptography/2008-October/014810.html) și [prima versiune a programului](https://www.metzdowd.com/pipermail/cryptography/2009-January/014994.html). |
| 2015 | Se lansează [Ethereum](https://blog.ethereum.org/en/2015/07/30/ethereum-launches) și se publică [standardul SHA-3](https://www.nist.gov/news-events/news/2015/08/nist-releases-sha-3-cryptographic-hash-standard). |
| 2018 | [RFC 8446](https://www.rfc-editor.org/rfc/rfc8446) descrie TLS 1.3. |
| 2024 | [NIST publică FIPS 203, 204 și 205](https://www.nist.gov/news-events/news/2024/08/nist-releases-first-3-finalized-post-quantum-encryption-standards) pentru încapsulare și semnături post-cuantice. |
