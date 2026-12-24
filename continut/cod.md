# De la cod la electroni

## 1. Cine mișcă electronii când scrii o adunare?

Ții apăsat Shift și atingi tasta A. În editor apare litera mare. Salvezi documentul, închizi laptopul și te aștepți ca mâine să găsești tot un A acolo. Acum imaginează-ți că în același editor scrii o comandă pentru robotul tău.

```c
a = b + 1;
```

Pe ecran ai câteva semne. Dacă pornești programul, undeva în calculator o valoare chiar crește. **Cum ajunge un semn scris de tine să deschidă o cale pentru curent într-o bucățică de siliciu?**

Fă întâi o probă mintală. Scrie aceeași linie într-o scrisoare și salveaz-o. Poți aștepta oricât. Valoarea lui `b` din robot rămâne neatinsă. Diferența o face programul căruia îi dai textul și ce îi ceri să facă mai departe. Un **program** descrie operații și regulile după care alegi operația următoare. Editorul însuși e un program. El tratează rândul drept material de desenat și de păstrat.

```text
  contact în tastatură
          │
          ▼
  cipul tastaturii ──► sistemul care gestionează laptopul
                                  │
                                  ▼
                           text în editor
                                  │
             ┌────────────────────┼────────────────────┐
             ▼                    ▼                    ▼
      desenează litera      salvează textul      traduce programul
             │                    │                    │
             ▼                    ▼                    ▼
           ecran                 SSD           comenzi în memorie
                                                       │
                                                       ▼
                                              procesorul le citește
                                                       │
                                                       ▼
                                              circuite de calcul
                                                       │
                                                       ▼
                                              rezultat memorat
```

SSD este dispozitivul care păstrează fișierul și după oprire. Procesorul este cipul care execută comenzile. Înainte de a intra în el, privește prima schimbare produsă de degetul tău.

### 1.1. Ce înseamnă o tensiune

Alegem un laptop imaginar. Valorile electrice din lecție sunt ipoteze de calcul. Măsurăm fiecare tensiune față de un conductor comun, numit masă. Un volt, prescurtat V, este unitatea diferenței de potențial electric. Diferența aceasta poate pune în mișcare sarcinile dintr-un conductor. Cantitatea de sarcină care trece într-o secundă printr-o secțiune a firului dă intensitatea medie a curentului, măsurată în amperi, A.

În tastatura noastră, un cip mic încearcă pe rând liniile unei grile. Pe linia aleasă impune \(0\) V. Firul coloanei stă de obicei la \(3{,}3\) V, legat la alimentare printr-o piesă care limitează curentul, un rezistor. Tasta unește coloana cu linia. Cu un contact ideal, coloana coboară la \(0\) V. Cipul cunoaște linia selectată și coloana care a coborât. Așa află poziția.

```svg
<svg viewBox="0 0 640 214" role="img" aria-label="Coloana tastaturii înainte și după închiderea contactului">
<text x="160" y="21" class="centru">Tastă liberă</text>
<text x="480" y="21" class="centru">Tastă apăsată</text>
<path class="linie" d="M92 44V58H82V94H102V58H92M92 94V134M92 162V189H200M412 44V58H402V94H422V58H412M412 94V189H520"/>
<path class="linie2" d="M92 110H265M412 110H585M92 162L62 136M412 162V134"/>
<text x="106" y="49">3,3 V</text><text x="426" y="49">3,3 V</text>
<text x="117" y="81" class="mic">rezistor</text><text x="437" y="81" class="mic">rezistor</text>
<text x="126" y="132">citire 3,3 V</text><text x="446" y="132">citire 0 V</text>
<text x="211" y="195">0 V</text><text x="531" y="195">0 V</text>
</svg>
```

Alegem rezistența \(R=11\,000\) ohmi. Pentru acest rezistor, tensiunea \(U\) necesară pentru fiecare amper este \(R\), deci \(U=RI\). Împărțind la \(R\), obții curentul \(I\) cât timp linia e selectată și contactul închis.

\[
I=\frac{U}{R}=\frac{3{,}3}{11\,000}\ \mathrm A
=0{,}0003\ \mathrm A=0{,}3\ \mathrm{mA}.
\]

Un miliamper este a mia parte dintr-un amper. Cu tasta liberă presupunem că intrarea cipului absoarbe curent neglijabil. Atunci căderea de tensiune pe rezistor este practic nulă. Dacă scoți rezistorul, coloana liberă rămâne fără nivel bine stabilit. Vezi și [cum se leagă tensiunea de curent](electricitate.html).

### 1.2. Unde apare litera

Cipul verifică dacă apăsarea persistă, fiindcă metalul poate sări de câteva ori la atingere. Apoi raportează tasta și starea lui Shift. Într-un [raport de tastatură USB](https://www.usb.org/sites/default/files/hut1_5.pdf), identificatorul tastei A din configurația americană este \(4\). Același buton poate da și litera mică. Alegem configurația americană, cu blocarea majusculelor dezactivată.

Sistemul de operare, programul care împarte dispozitivele și memoria între aplicații, livrează editorului rezultatul interpretării. [Unicode](https://www.unicode.org/charts/PDF/U0000.pdf) atribuie caracterului A numărul \(65\). Alegem pentru fișier [codificarea UTF-8](https://www.rfc-editor.org/rfc/rfc3629). A încape într-un grup de opt alegeri între zero și unu. O alegere se numește **bit**, iar grupul de opt, **octet**. Urmează să vedem de ce octetul este tocmai \(\boxed{01000001}\).

## 2. Cum încape o literă într-un număr și un număr în fire

Ia un fir din interiorul procesorului. Îi dăm două stări ușor de deosebit. În exemplul nostru, o intrare acceptă între \(0\) și \(0{,}2\) V drept zero și între \(0{,}6\) și \(0{,}8\) V drept unu. Ieșirile ideale dau chiar \(0\) și \(0{,}8\) V. Între zone, producătorul imaginar nu promite un răspuns. Dacă firul trece pe la \(0{,}4\) V în timp ce își schimbă starea, trebuie să aștepți înainte să citești.

```svg
<svg viewBox="0 0 640 130" role="img" aria-label="Intervalele de tensiune acceptate pentru zero și unu și zona fără garanție">
<rect x="56" y="46" width="132" height="28" class="plin"/>
<rect x="188" y="46" width="264" height="28" class="fond"/>
<rect x="452" y="46" width="132" height="28" class="plin2"/>
<path class="ajutor" d="M56 80H584M56 80V88M188 80V88M320 80V88M452 80V88M584 80V88"/>
<text x="122" y="31" class="centru">zero</text><text x="320" y="31" class="centru">fără garanție</text><text x="518" y="31" class="centru">unu</text>
<text x="56" y="111" class="centru">0 V</text><text x="188" y="111" class="centru">0,2 V</text><text x="320" y="111" class="centru">0,4 V</text><text x="452" y="111" class="centru">0,6 V</text><text x="584" y="111" class="centru">0,8 V</text>
</svg>
```

Două combinații pe un fir. Pune alături încă unul. Pentru fiecare stare a primului ai ambele posibilități pe al doilea. Ai deci \(2\cdot2=4\) combinații. Fiecare fir nou dublează numărul lor. Pentru \(w\) fire independente obții \(2^w\) combinații. Dacă începi numerotarea cu zero, ultimul număr este \(2^w-1\). Pentru un octet ai \(2^8=256\) variante, de la \(0\) la \(255\).

### 2.1. De ce se dublează greutatea fiecărei poziții

Scrie în dreapta un bit care valorează o unitate când e aprins. Ai consumat configurațiile pentru zero și unu. Pentru următorul număr ai nevoie de o poziție nouă, care să valoreze două unități. Împreună acoperă tot până la trei. Următoarea poziție trebuie să valoreze patru. Dacă ar valora trei, ai reprezenta același număr în două feluri. Dacă ar valora cinci, ai sări peste patru.

Continuând, poziția \(k\), numărată de la zero din dreapta, valorează \(2^k\). Înmulțești fiecare greutate cu bitul ei \(b_k\), apoi aduni. Litera grecească sigma mare înseamnă tocmai această adunare repetată.

\[
N=\sum_{k=0}^{w-1}b_k2^k.
\]

| Greutate | 128 | 64 | 32 | 16 | 8 | 4 | 2 | 1 |
|---|---|---|---|---|---|---|---|---|
| A | 0 | 1 | 0 | 0 | 0 | 0 | 0 | 1 |
| Intrarea calculului | 0 | 0 | 0 | 0 | 0 | 1 | 0 | 1 |
| Rezultatul urmărit | 0 | 0 | 0 | 0 | 1 | 1 | 1 | 1 |

Pentru A iei cea mai mare putere care încape în \(65\). Rămâne \(65-64=1\). Pui zerouri până la unități și acolo mai pui un unu. Pentru \(5\) faci \(5-4=1\). Pentru \(15\) scazi succesiv \(8,4,2,1\). Pe un grup de fire din nucleul nostru, partea de jos a lui \(5\) ar arăta astfel.

\[
(0,\ 0,\ 0,\ 0,\ 0,\ 0{,}8,\ 0,\ 0{,}8)\ \mathrm V.
\]

Aceasta e o fotografie a opt noduri electrice luate simultan. La trecerea dintre cipuri se pot trimite pe rând simboluri pe o pereche de conductoare. Receptorul poate compara tensiunile celor două fire în loc să compare fiecare fir cu masa. Nu ai motiv să cauți pe mufa laptopului cele opt tensiuni din fotografie.

### 2.2. Cum citești și cum modifici doar o parte

Grupăm câte patru biți pentru a scrie mai scurt. Sunt \(2^4=16\) variante. După cifrele obișnuite folosim A până la F pentru valorile zece până la cincisprezece. Scrierea se numește hexazecimală și o marcăm cu `0x`. Astfel `0100 0001` devine `0x41`, fiindcă \(4\cdot16+1=65\). Cifra hexazecimală A și caracterul A din document au acum roluri diferite.

Imaginează-ți că vrei să afli din suma finală dacă ai un număr impar. Orice poziție în afară de ultima contribuie cu un multiplu de doi. Păstrezi doar ultima cu o **mască**, un șir care selectează pozițiile dorite. Operația ȘI lasă unu doar unde ambele șiruri au unu. SAU cere măcar un unu. SAU exclusiv, scris XOR, cere valori diferite.

| Operație pe partea de jos a sumei | Calcul | Rezultat |
|---|---|---|
| Testezi ultima poziție | `1111 & 0001` | `0001` |
| Aprinzi o poziție deja aprinsă | `1111 \| 0100` | `1111` |
| Inversezi poziția de greutate patru | `1111 ^ 0100` | `1011` |
| Inversezi toate cele patru poziții | `~1111` pe patru biți | `0000` |

Mută acum biții lui \(5\) cu un loc la stânga și completează cu zero. Fiecare \(2^k\) devine \(2^{k+1}=2\cdot2^k\), deci `0101` devine `1010`, adică \(10\). În sens opus, eliminând unitățile și completând cu zero, obții partea întreagă a lui \(5/2\), adică \(2\). Lucrăm aici cu numere fără semn. Pe patru biți, dacă deplasezi din nou pe \(10\) spre stânga, pierzi bitul care ar valora \(16\). Rămâne \(20-16=4\). Lățimea firului de calcul tocmai a intrat în matematică.

## 3. Ce înțelege traducătorul din textul tău

Vrei să aduni valorile de la unu până la o limită pe care o vei primi abia când pornești calculul. Ai putea scrie fiecare adunare separat dacă ai cunoaște deja limita. Ca să descrii o singură dată regula pentru toate limitele, folosești un **limbaj de nivel înalt**. El îți permite să vorbești despre numere, repetiții și rezultate fără să numești firele. Alegem limbajul C și îi dăm următorul text unui program traducător, numit **compilator**.

```c
int suma(int n) {
    int s = 0;
    for (int i = 1; i <= n; i++)
        s += i;
    return s;
}
```

O funcție e o bucată de program pe care o poți chema pe nume. În `suma(5)`, numărul trimis, numit argument, devine valoarea locală a lui `n`. Cuvântul `int` promite un număr întreg, care poate fi și negativ. Primul `int` spune ce primești înapoi. O variabilă ca `s` e un nume prin care poți citi sau înlocui o valoare. În `s = s + i`, citești mai întâi valorile vechi din dreapta și scrii rezultatul în stânga. Tocmai asta înseamnă aici forma scurtă `s += i`.

În parantezele lui `for` ai un început, o condiție și o acțiune după fiecare trecere. Dai lui `i` valoarea unu o singură dată. Cât timp `i` este mai mic sau egal cu `n`, îl aduni la `s`, apoi `i++` îl mărește cu o unitate. La primul răspuns fals ajungi la `return`, care încheie funcția și livrează valoarea.

| La intrarea în test, \(i\) | \(s\) înainte | Încape în limita \(5\)? | Ce urmează |
|---|---|---|---|
| 1 | 0 | da | \(0+1=1\) |
| 2 | 1 | da | \(1+2=3\) |
| 3 | 3 | da | \(3+3=6\) |
| 4 | 6 | da | \(6+4=10\) |
| 5 | 10 | da | \(10+5=15\) |
| 6 | 15 | nu | întorci \(15\) |

Acoperă coloana din dreapta. Poți spune ce conține `s` la fiecare test? Exact suma numerelor pozitive strict mai mici decât `i`. La început mulțimea e goală și suma e zero. Adaugi chiar numărul care lipsește, apoi avansezi limita cu unu. Afirmația rămâne adevărată. O asemenea proprietate păstrată de o repetiție se numește **invariant**. Ea explică de ce la ieșirea cu \(i=6\) ai inclus și \(5\). Cu `i < n` ai ieși deja la \(5\), cu suma \(10\). Pentru \(n=0\) sari direct la întoarcere.

### 3.1. Din caractere în arbore

Procesorul rulează deja compilatorul atunci când acesta îți citește fișierul. Aceleași circuite care vor aduna mai târziu numere compară acum coduri de caractere. În modelul nostru, biții lor sunt reprezentați în nucleu tot prin nivelurile de \(0\) și \(0{,}8\) V. Ce s-a schimbat este ordinea comenzilor pe care le execută.

După pregătirea textului, traducătorul grupează caracterele în unități cu sens, numite *tokenuri*. Pentru `s += i;` găsește numele `s`, operatorul `+=`, numele `i` și semnul de sfârșit. Spațiul dintre plus și egal ar strica această grupare. Urmează analiza gramaticală. Ea construiește un arbore în care o ramură arată că o expresie face parte dintr-o operație mai mare.

```text
                      repetă
                         │
       ┌───────────┬─────┴──────┬──────────────┐
       ▼           ▼            ▼              ▼
   început        test         pas            corp
       │           │            │              │
     i = 1        <=           i++            +=
                ╱    ╲                      ╱    ╲
               i      n                    s      i
```

Arborele pune pasul înaintea corpului în ordinea scrierii. Regula de execuție pentru `for` spune când vizitezi fiecare ramură. Apoi traducătorul leagă fiecare folosire de declarația corespunzătoare și verifică tipurile, adică ce fel de valori au voie să participe la operații. Dacă ai scris `j` în loc de `i` fără să declari vreun `j`, șirul seamănă cu o adunare corectă gramatical, dar numele rămâne fără înțeles.

### 3.2. Din arbore în drumuri posibile

Pentru a putea analiza ușor ordinea, traducătorul poate folosi un limbaj de lucru numit **cod intermediar**. Scriem o variantă didactică. Săgeata înseamnă că înlocuiești valoarea din stânga.

```text
  intrare   s ← 0
            i ← 1
               │
               ▼
  test      i > n ? ─── da ──► întoarce s
               │
               nu
               ▼
  corp      t ← s + i
            s ← t
            i ← i + 1
               │
               └─────────────► înapoi la test
```

Valoarea temporară `t` moare imediat ce ai copiat-o. Poți pune rezultatul direct peste vechiul `s`, fiindcă adunarea l-a citit deja. Eliminarea unei copii inutile e o **optimizare**. Dacă traducătorul vede și apelul cu argument constant, poate uneori calcula totul dinainte. Vom presupune că traduce funcția separat și păstrează bucla pentru a-i putea urmări execuția.

În [etapele documentate de Clang](https://clang.llvm.org/docs/CommandGuide/clang.html), reprezentarea intermediară folosește [regulile LLVM](https://llvm.org/docs/LangRef.html). Acolo poți întâlni nume diferite pentru valori succesive și o operație `phi` care alege valoarea după drumul pe care ai sosit. La testul nostru ar alege între zero de la intrare și suma proaspătă de pe drumul de întoarcere. Desenul comprimă această alegere în numele `s`.

## 4. Cum alegi următorul rând cu o adunare

Închipuie-ți că trebuie să oprești programul chiar între două adunări și să-l reiei mâine. Ce ai nota pe hârtie? Limita, suma, indicele și locul unde ai rămas. Cu suma singură nu te descurci. Când vezi \(10\), ai putea fi chiar înainte sau imediat după mărirea indicelui. Dacă reiei din locul greșit, riști să aduni încă o dată același termen.

Procesorul are locuri mici de păstrare a valorilor chiar lângă circuitele de calcul. Se numesc **registre**. Alegem pentru laptopul imaginar un nucleu care înțelege [setul de instrucțiuni RISC-V RV32I](https://docs.riscv.org/reference/isa/v20260120/unpriv/rv32.html). O instrucțiune este o comandă elementară din acest vocabular. Avem \(32\) de registre întregi a câte \(32\) de biți. Registrul `x0` dă mereu zero, chiar dacă încerci să scrii în el. Separat, contorul de program, prescurtat PC, indică adresa instrucțiunii curente. O adresă este numărul unui loc în memorie. Numerotăm octeții consecutiv.

### 4.1. Cine hotărăște unde încape suma

Dacă două valori sunt necesare în același timp, trebuie să le poți distinge. La test ai încă nevoie de `s` pentru adunarea următoare, chiar dacă testul citește numai `i` și `n`. Traducătorul urmărește până unde poate fi folosită fiecare valoare și îi alege un registru. Dacă nu îi ajung, poate salva unele valori în memorie și le poate citi din nou la nevoie.

Adoptăm [convenția de apel RISC-V](https://riscv-non-isa.github.io/riscv-elf-psabi-doc/). Este înțelegerea dintre autorul funcției și cel care o cheamă. Primul nostru argument sosește în `a0`, alt nume pentru `x10`. Punem suma în `a1`, adică `x11`, și indicele în `a2`, adică `x12`. După ultimul test limita poate fi uitată. Chiar în locul eliberat, `a0`, se așteaptă rezultatul.

Iată programul în **limbaj de asamblare**, o scriere a comenzilor folosind nume ușor de citit. Alegem adresa de început \(4096\) și comenzi de \(32/8=4\) octeți. Scriem adresele separat, ca să poți acoperi coloana lor și să le reconstruiești.

| PC | Etichetă | Comandă | Ce se schimbă |
|---|---|---|---|
| 4096 | `suma` | `li a1,0` | suma devine zero |
| 4100 | | `li a2,1` | indicele devine unu |
| 4104 | `bucla` | `bgt a2,a0,gata` | dacă indicele depășește limita, sari la ieșire |
| 4108 | | `add a1,a1,a2` | scrii suma nouă în `a1` |
| 4112 | | `addi a2,a2,1` | mărești indicele |
| 4116 | | `j bucla` | revii la test |
| 4120 | `gata` | `mv a0,a1` | copiezi rezultatul |

O etichetă dă un nume adresei de pe același rând. Când mergi înainte, sari peste cei patru octeți ocupați de comanda curentă. Pentru un salt luat, aduni la adresa curentă distanța cu semn până la destinație. Notează distanța cu \(d\). Din \(PC+d=\text{destinație}\) obții prin scădere \(d=\text{destinație}-PC\). La ieșire ai \(4120-4104=16\). La revenire ai \(4104-4116=-12\). Dacă ai măsura revenirea de la rândul următor și ai folosi acea distanță aici, ai ajunge la \(4116-16=4100\). Ai reseta indicele la fiecare trecere!

Un `if` folosește aceeași alegere. Pentru `if (i <= n) s += i;` sari peste adunare când condiția e falsă. Pentru o buclă mai ai nevoie de drumul înapoi. În cip, comparația produce un bit. Un circuit cu două intrări de date și o intrare de selecție, numit **multiplexor**, lasă să treacă adresa aleasă. În modelul nostru, \(0\) V selectează continuarea și \(0{,}8\) V selectează saltul luat. Cele două adrese candidate pot fi deja calculate când sosește răspunsul.

Apasă „Următoarea instrucțiune” până vezi suma \(15\), apoi numără câte comenzi mai trebuie pentru ca tocmai acea valoare să apară în `a0`.

[[DEMO:masina]]

Mai ai mărirea, revenirea, testul și copia. Ai parcurs două inițializări, de cinci ori grupul test, adunare, mărire, revenire, apoi un test și o copie. În total \(2+5\cdot4+2=\boxed{24}\) comenzi executate din numai șapte locuri. Secvența demonstrată se oprește cu rezultatul pregătit. O funcție apelabilă mai are aici o instrucțiune de întoarcere, `ret`, la \(4124\). Cu ea ajungi la \(25\). Vom vedea imediat de unde știe unde să se întoarcă.

## 5. Cum devine o adunare un șir de biți

Pe rândul de la \(4108\) scrie `add a1,a1,a2`. Citește de la dreapta spre stânga cele trei nume. Ai nevoie de două valori de citit și de un loc de scris. Câte fire trebuie să intre într-un selector ca să poată indica oricare dintre registre? Cu patru ai doar \(16\) posibilități. Cu cinci ai \(2^5=32\). Repetă pentru fiecare nume și ai ocupat \(3\cdot5=15\) biți. Mai rămân \(32-15=17\) pentru a spune ce operație dorești.

### 5.1. Construiește comanda chiar tu

Programul care transformă scrierea scurtă în octeți se numește **asamblor**. Urmărim [formatul R din specificație](https://docs.riscv.org/reference/isa/v20260120/unpriv/rv32.html). Literele `rs` indică registre sursă, `rd` registrul destinație. Câmpul `opcode` alege familia, iar cele două câmpuri `funct` precizează operația. Pozițiile și codurile operațiilor sunt convenții. Poți deduce câți biți îți trebuie pentru registre, însă valoarea convenită pentru familie trebuie citită din manual.

```svg
<svg viewBox="0 0 640 150" role="img" aria-label="Cei 32 de biți ai adunării împărțiți proporțional în șase câmpuri">
<rect x="32" y="52" width="126" height="42" class="plin"/>
<rect x="158" y="52" width="90" height="42" class="plin2"/>
<rect x="248" y="52" width="90" height="42" class="plin3"/>
<rect x="338" y="52" width="54" height="42" class="plin"/>
<rect x="392" y="52" width="90" height="42" class="plin2"/>
<rect x="482" y="52" width="126" height="42" class="plin3"/>
<g class="centru">
<text x="95" y="34">funct7</text><text x="203" y="34">rs2</text><text x="293" y="34">rs1</text><text x="365" y="34" class="mic">funct3</text><text x="437" y="34">rd</text><text x="545" y="34">opcode</text>
<text x="95" y="79">0000000</text><text x="203" y="79">01100</text><text x="293" y="79">01011</text><text x="365" y="79">000</text><text x="437" y="79">01011</text><text x="545" y="79">0110011</text>
<text x="95" y="121">31–25</text><text x="203" y="121">24–20</text><text x="293" y="121">19–15</text><text x="365" y="121" class="mic">14–12</text><text x="437" y="121">11–7</text><text x="545" y="121">6–0</text>
</g>
</svg>
```

Prima sursă și destinația au numărul \(11=8+2+1\), deci `01011`. A doua are \(12=8+4\), deci `01100`. Chiar la ultima adunare, când sursele conțin \(10\) și \(5\), numerele lor rămân \(11\) și \(12\). Dacă ai pune direct \(5\) în al doilea câmp de sursă, ai cere conținutul lui `x5`, oricare ar fi el.

Ca să așezi un câmp la poziția \(k\), îl deplasezi la stânga cu \(k\) locuri. Am văzut că fiecare loc dublează valoarea. Câmpurile ocupă poziții disjuncte, deci le poți aduna fără să treci vreo unitate din unul în celălalt. Familia `0110011` valorează \(32+16+2+1=51\). Câmpurile nule dispar din calculul cu numere.

\[
\begin{aligned}
W&=12\cdot2^{20}+11\cdot2^{15}+11\cdot2^7+51\\
 &=12\,582\,912+360\,448+1\,408+51\\
 &=12\,944\,819=\boxed{\mathtt{0x00C585B3}}.
\end{aligned}
\]

Verifică invers. Elimină ultimele șapte poziții, apoi păstrează cu o mască ultimele cinci rămase. Masca valorează \(2^5-1=31\). Operația `(W >> 7) & 31` dă înapoi \(11\). În cip poți pur și simplu lega pozițiile de la \(7\) la \(11\) direct la selectorul destinației. Iată un calcul pe care desenul legăturilor îl face fără să mai execuți vreo comandă.

### 5.2. Ce se ascunde în prescurtări

Unele nume sunt convenții pentru asamblor, numite pseudoinstrucțiuni. Desfă-le cu [manualul de asamblare RISC-V](https://github.com/riscv-non-isa/riscv-asm-manual/blob/main/src/asm-manual.adoc). O valoare scrisă în comandă se numește *imediat*. Litera finală din `addi` anunță tocmai o asemenea adunare.

| Ce scrii | Ce punem aici în mașină | De ce merge |
|---|---|---|
| `li a1,0` | `addi a1,x0,0` | zero plus zero |
| `li a2,1` | `addi a2,x0,1` | zero plus unu |
| `bgt a2,a0,gata` | `blt a0,a2,gata` | \(i>n\) înseamnă \(n<i\) |
| `j bucla` | `jal x0,bucla` | arunci adresa de revenire în `x0` |
| `mv a0,a1` | `addi a0,a1,0` | aduni zero și alegi altă destinație |

O constantă mare poate cere mai multe comenzi pentru `li`. Aici am ales constante care încap. În cazul lui `addi a2,a2,1`, locul ocupat sus de `funct7` și `rs2` devine un singur câmp de \(7+5=12\) biți pentru constantă. Așa deosebește cititorul electronic valoarea unu de registrul cu numărul unu. Întâi află familia, apoi folosește firele potrivite.

## 6. Cum ajung octeții la adresa potrivită

Până acum am scris adresele ca și cum funcția ar fi singură în laptop. Imaginează-ți însă că tu ai scris `suma` și un coleg a scris separat programul care o cheamă. La traducerea fișierului lui, asamblorul poate afla numele funcției, dar încă nu știe ce distanță să pună în salt. Cum terminați fiecare treaba fără să ghiciți unde va încăpea munca celuilalt?

Un **fișier obiect** poate păstra alături de octeți o listă de nume, numite simboluri, și o listă de locuri care cer ajustări, numite relocări. În fișierul tău, `suma` este definită la începutul unui bloc de cod. În celălalt, o ajustare indică locul comenzii care are nevoie de ea. Programul de **legare** citește ambele liste, așază blocurile, potrivește numele și calculează corecțiile. Vezi [ce face programul GNU ld](https://sourceware.org/binutils/docs/ld/).

```text
  obiectul colegului                 obiectul tău
  apel către suma                    suma la începutul blocului
          │                                   │
          └────────────────┬──────────────────┘
                           ▼
                  așezare și legare
                           │
                           ▼
       apel la 4080 ───── +16 ─────► suma la 4096
```

Alegem un apel direct, suficient de apropiat pentru o singură comandă `jal`. De la \(4080\) până la \(4096\) sunt \(16\) octeți. Dacă blocul tău s-ar muta cu încă \(32\) de octeți, distanța ar deveni \(16+32=48\). În interiorul funcției s-ar muta împreună ambele capete ale saltului înapoi. Diferența \((4104+32)-(4116+32)=-12\) rămâne bună. Acesta e un avantaj al adresării relative. Dacă lipsește definiția lui `suma` la legarea finală a exemplului nostru, numele singur nu îi spune procesorului unde să sară.

### 6.1. Un fișier nu începe neapărat cu prima comandă

Alegem un executabil simplu, cu toate funcțiile necesare deja legate. Un **executabil** include instrucțiuni și informația necesară pornirii. În [formatul ELF](https://gabi.xinuos.com/elf/07-pheader.html), un antet descrie fișierul, iar o listă spune ce porțiuni trebuie să apară în memoria programului, la ce adrese și cu ce permisiuni. Poți permite citirea și executarea codului și poți rezerva separat o zonă unde se poate scrie. Punctul de intrare indică de unde începe execuția. Presupunem că un mic program de pornire pregătește apelantul, care la rândul lui pune \(5\) în `a0`.

Când ceri pornirea, procesorul execută întâi codul sistemului de operare. Acesta pregătește o vedere proprie a memoriei pentru program. Adresa pe care o vede programul se numește **virtuală**. Un circuit de traducere o pune în corespondență cu un loc fizic din memoria de lucru, folosind tabele pregătite de sistem. Adresa \(4108\) poate deci însemna locuri fizice diferite în două programe. Pentru mecanismul de pornire vezi [sistemul de operare](sistem.html).

Rupem memoria în blocuri egale, numite pagini. Alegem \(4096\) de octeți într-o pagină. Câte pagini întregi încap înainte de adresa căutată și cât mai rămâne? Împărțirea cu rest dă \(4108=1\cdot4096+12\). Dacă tabelul asociază paginii virtuale cu numărul \(1\) pagina fizică \(9\), păstrezi restul și obții \(9\cdot4096+12=36\,876\). Când blocul lipsește, sistemul poate fi chemat să-l aducă abia la prima folosire. Am omis căutarea în mai multe tabele și memorarea traducerilor recente.

### 6.2. Patru octeți, două ordini de citire

Am ales convenția *little-endian*, cu octetul de greutate mică la adresa mică. Împarte cuvântul nostru de la dreapta în perechi de cifre hexazecimale. Fiecare pereche ocupă \(2\cdot4=8\) biți.

| Adresa virtuală | 4108 | 4109 | 4110 | 4111 |
|---|---|---|---|---|
| Octet, în hexazecimal | B3 | 85 | C5 | 00 |
| Greutate în cuvânt | \(1\) | \(256\) | \(256^2\) | \(256^3\) |

Circuitul de citire reasamblează \(179+133\cdot256+197\cdot256^2+0\cdot256^3=12\,944\,819\). Dacă ai citi primul octet drept cel mai greu, ai schimba până și familia operației. Ordinea octeților și ordinea cifrelor dintr-un octet sunt întrebări diferite.

La prima citire, controlerul memoriei poate avea de cerut un bloc din cipurile de memorie de lucru. Foarte aproape de nucleu, o memorie mică și rapidă numită **cache** păstrează o copie. Următoarele vizite la \(4108\) pot primi comanda de acolo. În modelul nostru, ieșirea locală care livrează `B3`, adică `10110011`, are cinci noduri la \(0{,}8\) V și trei la \(0\) V. Aceste niveluri țin de conexiunea locală. Pe legătura externă, circuitele de intrare și ieșire refac valorile după propriile praguri. Urmărește diferența în [memoria laptopului](memorie.html).

## 7. Unde stau valorile când pleci dintr-o funcție

Ai oprit demonstrația la sfârșit. Acum încearcă să afli din registre cât era suma după a treia trecere. Vechea valoare \(6\) a dispărut. Dacă vrei să desenezi evoluția calculului după ce s-a terminat, trebuie să păstrezi deliberat un istoric. Acesta e un motiv bun să treci din registre în memorie.

### 7.1. Adresa unui element

Adaugă pentru experiment un **tablou**, adică o serie de obiecte de același tip așezate consecutiv. În versiunea extinsă, după fiecare adunare scrii `istoric[i-1] = s;`. Scazi unu fiindcă primul element are indicele zero. Alegem `int` de patru octeți și presupunem că tabloul începe la adresa virtuală \(8192\).

```svg
<svg viewBox="0 0 640 178" role="img" aria-label="Cinci sume consecutive în memorie și adresa celui de-al treilea întreg">
<rect x="50" y="46" width="540" height="46" class="fond"/>
<rect x="266" y="46" width="108" height="46" class="plin2"/>
<path class="linie" d="M50 46H590V92H50ZM158 46V92M266 46V92M374 46V92M482 46V92"/>
<path class="ajutor" d="M77 83V92M104 83V92M131 83V92M185 83V92M212 83V92M239 83V92M293 83V92M320 83V92M347 83V92M401 83V92M428 83V92M455 83V92M509 83V92M536 83V92M563 83V92"/>
<g class="centru">
<text x="50" y="31">8192</text><text x="158" y="31">8196</text><text x="266" y="31">8200</text><text x="374" y="31">8204</text><text x="482" y="31">8208</text><text x="590" y="31">8212</text>
<text x="104" y="74">1</text><text x="212" y="74">3</text><text x="320" y="74">6</text><text x="428" y="74">10</text><text x="536" y="74">15</text>
<text x="266" y="159">p indică începutul lui istoric[2]</text>
</g>
<path class="linie2" d="M266 137V101M259 109L266 101L273 109"/>
</svg>
```

Ca să ajungi la elementul cu indicele \(j\), treci peste \(j\) obiecte întregi. Dacă primul începe la \(B\) și fiecare ocupă \(m\) octeți, sari peste \(jm\) octeți. Pentru al treilea element treci peste primele două.

\[
A_j=B+jm,\qquad A_2=8192+2\cdot4=\boxed{8200}.
\]

Scrie `int *p = &istoric[2];`. Aici `&` cere adresa obiectului, iar declarația spune că `p` e un **pointer**, o variabilă prin care poți indica un întreg. Expresia `*p` accesează obiectul indicat. Ai deci \(8200\) ca adresă în model și \(6\) drept valoare citită. Cu `p+1` treci la întregul următor, la \(8204\). Tipul îi spune compilatorului cu cât să înmulțească pasul. Același semn `&` între două numere însemna ȘI. Gramatica îl deosebește după locul în care apare.

În nucleu, o instrucțiune de citire, `lw`, folosește o adresă calculată pentru a aduce un cuvânt de \(32\) de biți într-un registru. Perechea ei, `sw`, trimite un cuvânt spre memorie. La citirea lui \(6\), biții inferiori `0110` ajung local pe fire la \((0,\ 0{,}8,\ 0{,}8,\ 0)\) V. Această scriere suplimentară la fiecare pas ar schimba numărul de comenzi. Păstrăm separat numărătoarea funcției originale.

### 7.2. Unde te întorci după un apel

Reia saltul de la \(4080\). Comanda `jal ra,suma` are două efecte. Pune în registrul `ra`, numit și `x1`, adresa continuării \(4080+4=4084\) și trece la \(4096\). La capăt, `ret` se scrie complet `jalr x0,0(ra)`. Ia adresa din `ra`, adaugă zero, pune pe zero bitul unităților conform regulii instrucțiunii și sare. Adresa noastră era deja pară. Noua adresă de revenire produsă de salt se pierde în `x0`. Apelantul continuă la \(4084\), cu \(15\) în `a0`.

Ce s-ar întâmpla dacă `suma` ar chema o altă funcție? Noul apel ar înlocui adresa din `ra`. Ai nevoie de o copie, iar dacă și funcția următoare face la fel, ai nevoie de câte o copie pentru fiecare apel încă neterminat. Ultima funcție începută termină prima. Poți deci păstra copiile ca pe un teanc de caiete de pe care iei mereu caietul de deasupra. Asta înseamnă **stivă**.

Rezervăm fiecărui apel care are nevoie de ea o porțiune numită **cadru**. Registrul `sp`, adică `x2`, ține aici adresa marginii de jos a porțiunii ocupate. În convenția aleasă stiva crește spre adrese mai mici. Să presupunem că intri cu \(sp=32\,768\) și rezervi \(16\) octeți pentru a păstra alinierea cerută de convenția standard. Vei avea \(32\,768-16=32\,752\). Poți scrie adresa de întoarcere la \(sp+12=32\,764\), ocupând ultimii patru octeți ai cadrului. Înainte de întoarcere o recitești, apoi aduni la `sp` cei \(16\) octeți. Eliberarea schimbă limita. N-ai avut nevoie să ștergi fiecare bit.

Funcția noastră inițială nu cheamă pe nimeni și se descurcă în registrele pe care are voie să le modifice. Poate funcționa fără cadru propriu. Ca să vezi de ce ai câteodată mai multe cadre chiar pentru același text, schimbă pentru o clipă adunarea cu înmulțirea.

### 7.3. Aceeași funcție așteaptă după ea însăși

Factorialul lui \(n\), scris \(n!\), înmulțește întregii de la unu până la \(n\). Separă ultimul factor. Restul este chiar factorialul precedent, așa că \(n!=n\cdot(n-1)!\). La unu poți da răspunsul direct. Un apel al funcției din propriul ei corp se numește **recursiv**.

```c
int factorial(int n) {
    if (n <= 1) return 1;
    return n * factorial(n - 1);
}
```

Luăm numai argumente naturale mici. Presupunem că fiecare apel își face un cadru de \(16\) octeți, inclusiv cazul de oprire, și că traducătorul păstrează recursivitatea. Fiecare apel care așteaptă are de ținut minte propriul factor și unde să continue. Pentru \(4\) ajungi la următoarea fotografie.

| Argument în cadru | `sp` după rezervare | Ce rămâne de făcut |
|---|---|---|
| 4 | 32 752 | înmulțești cu 4 |
| 3 | 32 736 | înmulțești cu 3 |
| 2 | 32 720 | înmulțești cu 2 |
| 1 | 32 704 | dai înapoi 1 |

Înainte să începi întoarcerile ai ocupat \(4\cdot16=64\) de octeți. Apoi rezultatele sunt \(1,\ 2\cdot1=2,\ 3\cdot2=6,\ 4\cdot6=24\). Fără cazul de oprire ai continua să ceri cadre până când ai epuiza spațiul disponibil în această implementare.

Pornește cu \(4\) și oprește demonstrația când apare cadrul lui \(1\), apoi prezice ce factor va fi folosit la fiecare întoarcere.

[[DEMO:stiva]]

### 7.4. Când datele trebuie să rămână după întoarcere

Vrei să dai apelantului istoricul. Dacă tabloul e local, cu durata de viață limitată la execuția blocului, după ieșire nu mai ai voie să-l citești printr-un pointer păstrat. Următorul apel poate primi exact aceleași locuri. O rezolvare simplă e să lași apelantul să pregătească tabloul și să îți spună câte elemente încap.

Când afli dimensiunea abia în timpul rulării, poți cere și o zonă administrată dinamic, denumită uzual **heap**. În C, `malloc` primește numărul de octeți și poate întoarce un pointer nul dacă cererea eșuează. Pentru istoric ceri \(5\cdot4=20\) de octeți. Verifici succesul înainte de folosire și eliberezi zona cu `free` o singură dată după ultima folosire. Dacă pierzi toate adresele prin care mai puteai elibera o zonă încă rezervată, ai o scurgere de memorie.

O zonă folosită pentru a ține temporar date poartă și numele de **tampon**. În desen, ultimul octet permis este \(8192+20-1=8211\). Adresa \(8212\) marchează capătul. În C poți forma un pointer imediat după tablou pentru a marca oprirea, dar nu poți scrie acolo un element. O asemenea depășire de tampon poate deteriora alte date ori opri procesul. Chiar și o pagină unde ai permisiune de scriere poate conține mai multe obiecte. Protecția paginii nu cunoaște automat limitele fiecăruia.

Verifică întâi că indicele este nenegativ și strict sub capacitate. Pentru o alocare de dimensiune variabilă, verifică și produsul înainte să-l calculezi. Dacă cel mai mare număr de octeți reprezentabil este \(M\), din \(nm\le M\) pentru \(m>0\) obții \(n\le\lfloor M/m\rfloor\), unde parantezele înseamnă rotunjire în jos. Astfel chiar înmulțirea folosită pentru rezervare nu pierde poziții. [Regulile limbajului C](https://www.open-std.org/jtc1/sc22/wg14/www/docs/n1570.pdf) stabilesc limitele obiectelor și durata lor de viață. La testare, [instrumentele GCC](https://gcc.gnu.org/onlinedocs/gcc/Instrumentation-Options.html) pot introduce verificări ale acceselor. Unele protecții pun și o valoare de control în cadru și verifică dacă s-a schimbat înaintea întoarcerii. Ele detectează doar o parte dintre erori.

## 8. De ce aceeași adunare poate să scadă

Saltul înapoi cu \(12\) octeți cere un număr negativ. Cum îl pui pe fire care cunosc doar zero și unu? Ai putea rezerva un bit pentru minus și să scrii mărimea în rest. Ai avea însă două scrieri pentru zero și ar trebui să hotărăști separat când să aduni mărimile și când să le scazi. Încearcă altă construcție. Cere ca, atunci când aduni un număr cu opusul lui, pe firele pe care le păstrezi să rămână numai zerouri.

### 8.1. Construiește opusul dintr-o depășire

Începe cu patru biți. Prima valoare care dispare complet este \(16\), scrisă `10000`. Dacă îi aduni lui \(5\) exact \(16-5=11\), obții acea valoare. Așadar `1011` se comportă ca \(-5\) când păstrezi doar ultimele patru poziții. Încearcă \(6-5\). Aduni \(6+11=17\), lași deoparte \(16\) și obții \(1\).

Pe \(w\) biți, primul număr care dispare este \(2^w\). Pentru un număr pozitiv \(x\) vrem \(x+y=2^w\), deci \(y=2^w-x\). Cum afli \(y\) fără să construiești încă un fir? Șirul de \(w\) biți unu valorează \(2^w-1\). Dacă scazi din el pe \(x\), fiecare cifră are de făcut fie \(1-0\), fie \(1-1\). Niciun împrumut. Ai inversat fiecare bit. Mai lipsește o unitate.

\[
\boxed{2^w-x=((2^w-1)-x)+1}.
\]

Această reprezentare se numește **complement față de doi**. Pentru \(5\), pornești de la `0101`, inversezi în `1010` și aduni unu, ajungând la `1011`. Pentru zero, aceeași rețetă produce o unitate în afara lățimii și rămâne zero. Un circuit de scădere poate inversa a doua intrare a adunătorului și poate introduce unitatea chiar la prima coloană.

Cum citești un șir fără să-i cunoști povestea? Convenim ca jumătatea de sus a codurilor să reprezinte valori negative. Dacă bitul din stânga e aprins, din valoarea fără semn \(U\) scazi \(2^w\). Contribuția acelui bit devine \(2^{w-1}-2^w=-2^{w-1}\). Ceilalți își păstrează greutățile. Cel mai mic rezultat apare când doar primul e aprins, cel mai mare când toate celelalte sunt aprinse.

\[
-2^{w-1}\le x\le 2^{w-1}-1.
\]

Pe patru biți ai de la \(-8\) la \(7\). Acum recitește `1111`. Fără semn e \(15\), cu semn e \(-8+4+2+1=-1\). Funcția noastră pune de fapt în față încă \(28\) de zerouri pe cei \(32\) de biți. De aceea rezultatul cu semn este \(15\). Când lărgești o valoare negativă, repeți bitul de semn. De exemplu, `1011` devine `11111011`, adică \(251-256=-5\). Dacă ai completa cu zerouri, ai obține \(11\).

### 8.2. Când răspunsul corect nu încape

Încearcă pe patru biți \(6+2\). Primești `1000`. N-a ieșit niciun bit din capătul stâng, totuși rezultatul interpretat cu semn este \(-8\). Două numere pozitive au dat un semn negativ. Acesta e un test al **depășirii** la adunarea cu semn. Și două negative care dau semn nenegativ semnalează depășirea. Pentru semne opuse, suma rămâne între operanzi și încape. La numere fără semn urmărim în schimb unitatea ieșită pe deasupra. Tocmai ai văzut la \(6+11\) cum cele două teste pot da răspunsuri diferite.

Cât poți mări limita funcției? Scrie suma o dată crescător și o dată descrescător. În fiecare coloană ai același total, fiindcă atunci când sus crești cu unu, jos scazi cu unu.

```text
     1     2     3     4     5
     5     4     3     2     1
   ─────────────────────────────
     6     6     6     6     6
```

Sunt \(n\) coloane de câte \(n+1\), iar împreună ai numărat de două ori suma \(S\). Împărțind \(2S=n(n+1)\) la doi, obții

\[
\boxed{S(n)=\frac{n(n+1)}2},\qquad S(5)=\frac{5\cdot6}{2}=15.
\]

Pentru întregul nostru cu semn, maximul este \(2^{31}-1=2\,147\,483\,647\). Încearcă \(n=2^{16}\), fiindcă pătratul lui împărțit la doi ajunge deja la \(2^{31}\). Verifică și vecinul.

| \(n\) | Suma matematică | Încape? |
|---|---|---|
| 65 535 | 2 147 450 880 | da |
| 65 536 | 2 147 516 416 | nu |

Fiecare termen nou e pozitiv, deci ai găsit chiar frontiera. Ai grijă și la înlocuirea buclei cu formula. Pentru prima linie produsul înainte de împărțire este \(4\,294\,901\,760\). Poți folosi un tip mai larg înainte de înmulțire sau împărți mai întâi factorul par. [Instrucțiunea ADD](https://docs.riscv.org/reference/isa/v20260120/unpriv/rv32.html) păstrează biții de jos. În [C, secțiunea despre expresii](https://www.open-std.org/jtc1/sc22/wg14/www/docs/n1570.pdf), depășirea la această adunare de întregi cu semn are comportament nedefinit. Traducătorul poate optimiza presupunând că nu se produce. Nu te baza pe întoarcerea la valori negative în programul C.

## 9. Cum măsori o zecime cu jumătăți

Să presupunem că fiecare unitate adunată reprezintă o zecime de milimetru. Rezultatul \(15\) ar însemna \(1{,}5\) mm. Poți păstra întregul și convenția unității până la afișare. Dar dacă vrei să lucrezi direct cu distanțe foarte mici și foarte mari, ai vrea ca locul virgulei să se adapteze. Înainte de asta trebuie să afli ce cifre vin după ea.

### 9.1. Înmulțește restul cu doi

Dacă deplasarea la stânga dublează valoarea, deplasarea în sens invers o înjumătățește. După poziția unităților vin deci \(1/2,\ 1/4,\ 1/8\) și tot așa. Ca să afli prima cifră a unei fracții \(f\) între zero inclusiv și unu exclusiv, dubleaz-o. Prima cifră trece la unități. Scoți partea întreagă și repeți cu restul.

| Fracția de plecare | Dublul | Cifra extrasă | Restul |
|---|---|---|---|
| 0,1 | 0,2 | 0 | 0,2 |
| 0,2 | 0,4 | 0 | 0,4 |
| 0,4 | 0,8 | 0 | 0,8 |
| 0,8 | 1,6 | 1 | 0,6 |
| 0,6 | 1,2 | 1 | 0,2 |

Restul \(0{,}2\) a mai apărut. De aici încolo refaci aceiași pași, deci \(0{,}1=0{,}0001100110011\ldots{}_2\), unde indicele arată baza. Mai poți vedea imposibilitatea terminării și fără tabel. O fracție binară finită cu \(k\) locuri s-ar scrie \(a/2^k\), cu \(a\) întreg. Pentru \(1/10\) ai avea \(10a=2^k\). Stânga conține factorul cinci, dreapta are numai factori doi.

### 9.2. Unde se mută virgula

În [formatul IEEE 754 de precizie simplă](https://docs.oracle.com/cd/E19957-01/806-3568/ncg_math.html), numit și binary32, un bit \(s\) păstrează semnul, opt biți păstrează un exponent codificat \(E\), iar ceilalți \(32-1-8=23\) păstrează un întreg \(F\) pentru cifrele fracționare. Mută virgula după primul unu al unui număr nenul. Pentru o zecime o muți patru locuri spre dreapta, deci compensezi înmulțind cu \(2^{-4}=1/16\). Obții \(1{,}100110011\ldots{}_2\cdot2^{-4}\).

La numerele obișnuite, numite *normale*, primul unu este garantat și îl poți omite din memorie. Cifrele păstrate după el valorează \(F/2^{23}\), fiindcă trebuie mutate înapoi cu \(23\) de locuri. Formatul adaugă la exponentul real o deplasare convenită de \(127\), astfel încât și exponenții negativi să încapă într-un câmp fără semn. La citire o scazi. Factorul \((-1)^s\) alege semnul.

\[
\boxed{x=(-1)^s\left(1+\frac{F}{2^{23}}\right)2^{E-127}}.
\]

Pentru zecimea noastră \(s=0\) și \(E=127-4=123\). Partea de după primul unu ar trebui să fie \(0{,}1\cdot16-1=0{,}6\). Ca să afli ce întreg să scrii, înmulțești cu \(2^{23}\). Primești \(5\,033\,164{,}8\). Cel mai apropiat întreg este \(5\,033\,165\). Alegem mereu rotunjirea la cel mai apropiat, iar la egalitate alegem candidatul cu ultimul bit zero.

```text
  semn   exponent   fracție
    0    01111011   10011001100110011001101
```

Pune biții înapoi în formulă. În loc de zecimea exactă citești

\[
\frac{8\,388\,608+5\,033\,165}{8\,388\,608\cdot16}
=\frac{13\,421\,773}{134\,217\,728}
=0{,}100000001490116119384765625.
\]

Scrie \(0{,}1\) în demonstrație, apoi \(1{,}5\) și observă la care dintre ele dispare diferența dintre valoarea cerută și cea stocată.

[[DEMO:float32]]

La \(1{,}5=1+1/2\) ajunge o singură cifră după virgulă. Două valori ale exponentului cer reguli separate. La \(E=0\) înlocuiești primul unu cu zero și folosești exponentul real \(1-127=-126\). Obții zero sau valori foarte mici numite subnormale. La \(E=255\), fracția nulă indică o infinitate cu semn, iar o fracție nenulă indică un rezultat care nu reprezintă un număr, numit NaN. Așa poți deosebi o operație invalidă de o distanță nulă.

### 9.3. Ce se întâmplă chiar la mijloc

De ce vezi uneori `0.1 + 0.2` afișat ca `0.30000000000000004`? Contează formatul. Urmărim [exemplul din documentația Python](https://docs.python.org/3/tutorial/floatingpoint.html) pe o mașină care folosește binary64, cu \(52\) de poziții de fracție și încă un unu implicit. Pentru a aduna, circuitul aliniază întâi virgulele, apoi adună cifrele, readuce rezultatul în forma cu primul unu la stânga și rotunjește. Poți urmări alinierea alegând o singură unitate mică pentru toate valorile.

În jurul zecimii, ultimul bit valorează \(2^{-4-52}=2^{-56}\). Înmulțind zecimea cu \(2^{56}\) obții \(7\,205\,759\,403\,792\,793{,}6\). Rotunjești în sus și simplifici fracția cu doi. Unitatea comună pe care o vom folosi devine \(u=2^{-55}\). Dublarea zecimii memorate schimbă doar exponentul, deci obții imediat și a doua linie.

| Cantitate | Câte unități \(u\) |
|---|---|
| Zecimea memorată | 3 602 879 701 896 397 |
| Două zecimi memorate | 7 205 759 403 792 794 |
| Suma înainte de rotunjire | 10 808 639 105 689 191 |
| Trei zecimi exacte | 10 808 639 105 689 190,4 |

Lângă \(0{,}3\) exponentul real este \(-2\), căci \(1/4\le 0{,}3<1/2\). Pasul este \(2^{-2-52}=2u\). Poți păstra numai numere pare de unități din tabel. Trei zecimi exacte aleg vecinul terminat în \(190\). Suma cade chiar între \(190\) și \(192\), păstrând același început al numerelor. După împărțirea la doi, primul candidat se termină în \(95\), celălalt în \(96\). Ultimul e par, deci suma alege vecinul de sus. Ai o diferență de un pas.

În binary32, cu ambii operanzi și rezultatul rotunjite la acea precizie, suma ajunge chiar la aceeași reprezentare ca \(0{,}3\) rotunjit în binary32. Niciuna nu este exact trei zecimi. Când compari măsurători ale robotului, alege toleranța după rezoluția senzorului și eroarea calculelor. Când numeri trecerile prin bucla noastră, poți păstra întregii și compara exact.

## 10. Cum ajunge aceeași buclă pe robot

Încearcă să îi dai procesorului nostru direct textul `s += i`. La intrarea unde așteaptă un cod de operație ar primi bucăți din codurile caracterelor. Nimic din acele fire nu îi spune că începi o propoziție în C. Am rezolvat problema traducând dinainte. Există și posibilitatea să rulezi un program care citește succesiv operațiile altui program și face ce cer ele. Acest cititor se numește **interpretor**.

### 10.1. Două sensuri ale cuvântului „instrucțiune”

Ai putea pune interpretorul să recitească arborele la fiecare trecere. Dar poți și să transformi arborele într-o listă scurtă de operații pentru o mașină imaginară, definită prin regulile ei. Lista codificată se numește **bytecode**, iar mașina descrisă prin reguli se numește **mașină virtuală**. O operație poate ocupa mai mulți octeți. Pentru o mașină care ia valorile din vârful unei stive de calcul, ultima adunare ar arăta astfel.

| Comanda imaginară | Stiva de calcul după comandă | `s` |
|---|---|---|
| adu `s` | 10 | 10 |
| adu `i` | 10, 5 | 10 |
| scoate două valori și pune suma | 15 | 10 |
| mută vârful în `s` | goală | 15 |

Stiva folosită aici pentru calcule poate fi o parte din cadrul unei funcții virtuale. Registrul PC al cipului arată undeva în codul interpretorului. Separat, interpretorul ține minte până la ce comandă din lista ta a ajuns. Când vezi o singură adunare în listă, cipul poate să fi executat deja multe comenzi pentru a găsi operanzii și a determina ce fel de obiecte sunt.

În cazul Python, [modulul dis din CPython](https://docs.python.org/3/library/dis.html) îți arată instrucțiunile intermediare. Ele se pot schimba între versiuni. În Java, [descrierea mașinii virtuale](https://docs.oracle.com/javase/specs/jvms/se21/html/jvms-2.html) precizează cum se folosesc variabilele locale și stiva operanzilor. Tabelul redă ideea comună și lasă deoparte numele concrete ale comenzilor.

Dacă același drum e parcurs de multe ori, un traducător poate produce cod pentru procesor chiar în timpul rulării. Se numește compilare *just in time*, prescurtat JIT. Să presupunem că traducerea costă \(120\) de unități de timp, o trecere interpretată \(10\), iar una tradusă \(4\). La fiecare trecere economisești \(10-4=6\). Pentru \(r\) treceri vrei \(120+4r<10r\), deci \(r>120/6=20\). La cele cinci treceri ale noastre ai plăti \(140\) în loc de \(50\). Dacă funcția se repetă și codul rămâne disponibil, poți recupera costul. Aceste durate sunt inventate pentru calcul.

### 10.2. Ce ai vedea la masa de lucru FTC

În [tutorialul FIRST Tech Challenge pentru Android Studio](https://ftc-docs.firstinspires.org/en/latest/programming_resources/android_studio_java/Android-Studio-Tutorial.html), programul de robot în Java se scrie într-o clasă care definește un mod de lucru, numit OpMode. Într-un `LinearOpMode` poți pune metoda de mai jos în clasă și cele trei rânduri de folosire în `runOpMode`, după semnalul de start. Telemetria trimite informații pentru afișare la stația echipei.

```java
private int suma(int n) {
    int s = 0;
    for (int i = 1; i <= n; i++) s += i;
    return s;
}
```

```java
int rezultat = suma(5);
telemetry.addData("Suma", rezultat);
telemetry.update();
```

Poți verifica astfel calculul fără să comanzi vreun motor. Pe Android, [unealta D8](https://developer.android.com/tools/d8) poate transforma codul intermediar Java în formatul DEX, folosit de mediul de execuție Android. [Documentația ART](https://source.android.com/docs/core/runtime/jit-compiler) explică îmbinarea interpretării cu traducerea în avans și cea în timpul rulării. Ce cale urmează metoda depinde de dispozitiv și configurație. Cele șapte rânduri RISC-V sunt modelul nostru pentru laptop. Pe robot păstrezi invariantul și rezultatul \(15\), fără să presupui aceleași registre, aceeași tensiune sau măcar existența unei bucle după optimizare.

### 10.3. Cum pierzi o adunare perfect corectă

Să încercăm să grăbim ultima parte. După primele trei treceri ai \(6\). Dai termenul \(4\) unui lucrător și termenul \(5\) altuia. Fiecare are propriul punct de execuție și propriile valori temporare. Un astfel de traseu de execuție se numește **fir de execuție**. Două fire pot avansa alternativ pe același nucleu sau simultan pe nuclee diferite. Când activitățile se suprapun în timp vorbim despre concurență.

Presupunem acum că `s` este un câmp întreg comun în Java. Pentru fiecare lucrător, `s += termen` cere citire, adunare și scriere. Urmărește doar o ordine posibilă.

| Moment | Primul lucrător | Al doilea lucrător | Valoare comună |
|---|---|---|---|
| 1 | citește 6 | așteaptă | 6 |
| 2 | calculează 10 | citește 6 | 6 |
| 3 | scrie 10 | calculează 11 | 10 |
| 4 | termină | scrie 11 | 11 |

Ambele adunătoare au dat răspunsul corect. Ultima scriere a fost calculată dintr-o valoare veche. Când două fire accesează aceeași locație, cel puțin unul scrie și lipsește ordonarea cerută între accesări, ai o **cursă la date**, în sensul [regulilor Java](https://docs.oracle.com/javase/specs/jls/se21/html/jls-17.html). Chiar dacă memoriile cache ajung să fie de acord că ultima valoare este \(11\), termenul pierdut nu mai apare de nicăieri.

Poți cere ca întregul grup citire, adunare, scriere să fie indivizibil pentru ceilalți participanți. O asemenea operație se numește **atomică**. În Java ai la dispoziție [variabile atomice](https://docs.oracle.com/javase/tutorial/essential/concurrency/atomicvars.html), de exemplu `AtomicInteger` cu `addAndGet`. Sau păzești întregul grup cu același mecanism de excludere, astfel încât numai un lucrător să intre la un moment dat. Un alt drum e să păstrezi rezultate separate și să le combini după terminarea lucrătorilor. Atunci \(6+(4+5)=15\). Pentru numai două adunări, coordonarea poate cere mai mult efort decât calculul.

## 11. Când câștigi mai mult schimbând întrebările

Ai salvat istoricul \(1,3,6,10,15\). Acum vrei să afli unde a apărut \(15\). O regulă completă de rezolvare, cu pași și o condiție de oprire, este un **algoritm**. Cum compari doi algoritmi dacă nu ai încă robotul pe masă? Alegi o operație relevantă, numeri de câte ori apare și urmărești cum crește numărul când mărești intrarea. Această dependență e o măsură a complexității.

### 11.1. De câte ori poți înjumătăți un interval

Căutarea liniară începe la stânga. Pentru \(15\) vizitezi toate cele cinci locuri. Același lucru se întâmplă dacă valoarea lipsește și nu știi nimic despre ordine. Pentru \(N\) elemente ai în cel mai rău caz \(N\) inspecții.

Dar sumele noastre cresc. Încearcă mijlocul. La indicele \(2\) citești \(6\). Tot ce e până acolo inclusiv e prea mic. Rămân indicii \(3\) și \(4\). Alegi mijlocul din stânga, citești \(10\), apoi găsești \(15\) la indicele \(4\). Trei inspecții. Aceasta este **căutarea binară**.

```text
  indice       0       1       2       3       4
  valoare      1       3       6      10      15
                               ▲
  după 6                              10      15
                                       ▲
  după 10                                     15
                                               ▲
```

Dacă primul indice posibil este \(l\) și ultimul \(h\), distanța este \(h-l\). Adaugi jumătatea întreagă la început și obții \(m=l+\lfloor(h-l)/2\rfloor\). La pasul al doilea \(m=3+\lfloor(4-3)/2\rfloor=3\). După o nepotrivire alegi \(m+1\) ca început nou sau \(m-1\) ca sfârșit nou. Dacă ai păstra \(m\) ca început în exemplul acesta, ai putea rămâne la nesfârșit cu aceiași doi candidați.

După \(k\) nepotriviri rămân cel mult \(\lfloor N/2^k\rfloor\) candidați. La fiecare pas ai împărțit încă o dată la doi. Pentru a garanta că nu mai rămâne niciunul ceri \(2^k>N\). Scriem \(\log_2 N\) pentru exponentul la care ridici doi ca să obții \(N\). Cel mai mic întreg strict mai mare este \(\lfloor\log_2 N\rfloor+1\) pentru \(N\ge1\). Pentru \(5\), ai \(4\le5<8\), deci cel mult trei inspecții.

Lărgește acum istoricul la \(N=1024=2^{10}\). Ai cel mult \(11\) inspecții binare sau \(1024\) liniare. Chiar dacă un procesor face fiecare inspecție liniară de zece ori mai repede, în unitățile celuilalt îi trebuie în cel mai rău caz \(1024/10=102{,}4\), față de \(11\). Comparația presupune cost constant pe inspecție. Citirea vecinilor din cache poate fi mai ieftină decât salturile între locuri îndepărtate. Pentru liste scurte merită să măsori.

### 11.2. Cine plătește pentru ordine

Amestecă istoricul în ordinea \(1,15,6,10,3\). Dacă alegi mijlocul și cauți \(15\), arunci chiar jumătatea în care se găsește. Pentru a reface ordinea poți alege repetat minimul dintre valorile rămase și să-l treci în față. La prima alegere compari ceilalți patru candidați cu minimul curent. Apoi rămân trei comparații, două și una. Din formula sumei ai \(4+3+2+1=10\), în general \(N(N-1)/2\).

Încearcă alt algoritm, **sortarea prin interclasare**. Împarte lista până rămân bucăți de un element. Ca să unești două liste ordonate, compară primele valori nefolosite și mută în rezultat pe cea mai mică. Nicio valoare ascunsă în spatele ei nu poate fi mai mică. La unirea listelor \(1,15\) și \(3,6,10\), alegi succesiv \(1,3,6,10\), apoi copiezi \(15\) fără comparație.

Pentru \(1024\) de elemente ai zece niveluri de unire, fiindcă mărimea grupului se dublează de la unu până la \(2^{10}\). La fiecare nivel treci prin cel mult \(1024\) de elemente, deci ai cel mult \(10\,240\) de comparații. Prin alegerea repetată a minimului ai \(1024\cdot1023/2=523\,776\). Varianta de interclasare descrisă folosește și loc auxiliar pentru rezultat.

Scrierea \(O(g(N))\) spune că, de la o anumită dimensiune încolo, costul e mărginit superior de o constantă înmulțită cu \(g(N)\). Așa rezumi căutările prin \(O(N)\) și \(O(\log N)\), iar sortările prin \(O(N^2)\) și \(O(N\log N)\). Nu ai inclus timpul pregătirii în căutarea binară. Pentru o singură întrebare într-o listă amestecată poți termina cu o singură parcurgere. În istoricul nostru ai primit ordinea gratuit, fiindcă fiecare adunare a mărit suma.

## 12. Ce se întâmplă între două bătăi ale ceasului

Întoarce-te la \(4108\) pentru ultima adunare. În `a1` ai \(10\), în `a2` ai \(5\). Comanda cere ca după execuție să găsești \(15\) în `a1`. Cum citești vechiul \(10\) și pui în același loc un număr diferit, fără ca numărul nou să se strecoare înapoi în calculul aflat în curs?

### 12.1. Când se schimbă fotografia

Alegem o implementare simplă în care un semnal periodic, **ceasul**, separă momentele la care registrele preiau date. La o trecere de la tensiunea joasă la cea înaltă, numită front crescător, elementele de memorare preiau valorile de la intrare dacă au primit permisiunea de scriere. Între fronturi, valorile păstrate la ieșire pot alimenta calculele pentru pasul următor.

Putem descrie o instrucțiune prin operații interne mai mici, numite **microoperații**. În exemplul nostru, aceste operații sunt realizate direct de circuite comandate de un decodor, adică o rețea care recunoaște câmpurile instrucțiunii. Tabelul arată dependențele. Unele rânduri se pot suprapune în timp.

| Operație internă | Ce intră | Ce iese |
|---|---|---|
| Citești comanda | PC egal cu 4108 | `0x00C585B3` |
| Desfaci câmpurile | comanda | citește 11 și 12, adună, scrie în 11 |
| Selectezi registrele | 11 și 12 | 10 și 5 |
| Calculezi | 10 și 5 | 15 |
| Actualizezi starea | rezultat și adresa următoare | `a1` devine 15, PC devine 4112 |

În paralel cu adunarea datelor poate lucra alt adunător care calculează \(4108+4\). La frontul final, selectorul de scriere autorizează registrul \(11\), iar registrul \(12\) păstrează \(5\). Dacă ai da permisiune tuturor, ai distruge inclusiv limita buclei. Dacă ai lăsa o legătură permanent deschisă între intrarea și ieșirea sumei, rezultatul ar putea reintra în adunător înainte de comanda următoare.

Într-un [procesor cu mai multe etape](procesor.html), o comandă poate fi la citire cât alta este la calcul. Unele proiecte creează comenzi interne distincte care pot aștepta până sunt gata datele. Setul de instrucțiuni precizează efectul observabil. Numărul de microoperații, numărul de bătăi ale ceasului și felul în care se suprapun depind de implementare. De aceea n-am transformat cele \(24\) de comenzi în secunde.

### 12.2. O coloană care știe să adune

Scrie \(10\) deasupra lui \(5\) în binar. Coloana unităților primește zero și unu. În următoarea ai unu și zero. Nu apare nicăieri un transport, adică o unitate trimisă coloanei din stânga. Dacă ai proiecta circuitul numai după această probă, ai putea crede că ajunge operația SAU. Dar la trecerea anterioară ai avut \(6+4\), deci `0110` peste `0100`. În coloana de greutate patru ai doi de unu. Trebuie să scrii zero și să duci unu la opt.

O **poartă logică** este un circuit a cărui ieșire reprezintă o funcție de biții de intrare. Să construim o coloană cu porțile cunoscute. Are biții \(a,b\) și transportul primit \(c\). Numărul unităților este \(a+b+c\). O pereche valorează o unitate în coloana următoare, deci pentru cifra locală \(s\) și transportul trimis \(t\) ai

\[
a+b+c=s+2t.
\]

| \(a\) | \(b\) | \(c\) | Total | \(s\) | \(t\) |
|---|---|---|---|---|---|
| 0 | 0 | 0 | 0 | 0 | 0 |
| 0 | 0 | 1 | 1 | 1 | 0 |
| 0 | 1 | 0 | 1 | 1 | 0 |
| 0 | 1 | 1 | 2 | 0 | 1 |
| 1 | 0 | 0 | 1 | 1 | 0 |
| 1 | 0 | 1 | 2 | 0 | 1 |
| 1 | 1 | 0 | 2 | 0 | 1 |
| 1 | 1 | 1 | 3 | 1 | 1 |

Mai întâi combină \(a,b\). Dacă sunt diferiți, ai o unitate locală \(p=a\oplus b\), unde \(\oplus\) înseamnă XOR. Dacă sunt amândoi unu, ai generat deja un transport \(g=a\land b\), unde \(\land\) înseamnă ȘI. Acum adună \(c\) la \(p\). Cifra finală e iarăși unu când diferă, iar o pereche nouă se formează dacă amândoi sunt unu. E suficientă oricare dintre cele două surse de transport. Cu \(\lor\) pentru SAU obții

\[
\boxed{s=p\oplus c,\qquad t=g\lor(p\land c)}.
\]

Leagă ieșirea \(t\) la intrarea \(c\) a vecinului și pornește cu zero la unități. Pentru \(6+4\), coloana de greutate patru generează transportul, cea de opt îl primește și dă unu. Rezultatul este `1010`. La \(10+5\), fiecare dintre primele patru coloane are \(p=1\), \(g=0\) și primește \(c=0\). Rezultatul este `1111`.

Pe un lanț lung, vecinul poate avea de așteptat după toate coloanele precedente. Poți scurta așteptarea înlocuind în formula unei coloane transportul calculat de precedenta. Pentru primele două coloane, numerotate de la zero, scrie \(c_j\) pentru transportul care intră în coloana \(j\).

\[
c_2=g_1\lor(p_1\land g_0)\lor(p_1\land p_0\land c_0).
\]

Ai distribuit ȘI peste SAU. Citește cei trei termeni. Ori a doua coloană generează singură, ori trece ce a generat prima, ori ambele trec ce a venit din exterior. Poți calcula aceste condiții în paralel. Extinderea pe grupuri de coloane economisește timp cu prețul unor porți și legături suplimentare.

### 12.3. Cine mișcă sarcina

Deschide cea mai simplă poartă, inversorul. Un **tranzistor** este aici o piesă în care tensiunea pe un electrod de comandă schimbă cât de ușor trece curentul printr-un canal. În tehnologia numită CMOS folosești două tipuri complementare. În aproximația de întrerupător, cel de tip p conduce sus când intrarea este joasă, iar cel de tip n conduce jos când intrarea este înaltă. Pentru amândoi legăm comanda la aceeași intrare. Desenul arată căile de curent la capetele tranziției.

```svg
<svg viewBox="0 0 640 248" role="img" aria-label="Inversor CMOS în cele două stări stabile, cu drumul conductor evidențiat">
<g class="centru">
<text x="160" y="22">Intrare 0 V</text><text x="480" y="22">Intrare 0,8 V</text>
<text x="113" y="54">0,8 V</text><text x="433" y="54">0,8 V</text>
<text x="113" y="233">0 V</text><text x="433" y="233">0 V</text>
</g>
<path class="linie2" d="M113 64V132H194M514 132H433V211"/>
<path class="linie" d="M113 132V155M113 189V211M113 189L91 161M433 64V79M433 113V132M433 113L411 85"/>
<text x="133" y="96" class="mic">p închis</text><text x="133" y="178" class="mic">n deschis</text>
<text x="453" y="96" class="mic">p deschis</text><text x="453" y="178" class="mic">n închis</text>
<text x="203" y="137">0,8 V</text><text x="523" y="137">0 V</text>
</svg>
```

„Închis” înseamnă contact făcut. Când intrarea coboară, canalul de sus leagă ieșirea la alimentare. Când intrarea urcă, canalul de jos leagă ieșirea la masă. Pune două canale de tip n în serie jos. Ai drum complet numai dacă ambele comenzi sunt ridicate. Sus pui canalele de tip p în paralel, ca oricare intrare joasă să poată ridica ieșirea. Ai construit negația lui ȘI. Un inversor după ea îți dă ȘI. Poți construi și XOR cerând ca măcar o intrare să fie unu și să nu fie amândouă unu.

Tensiunea de comandă modifică prin câmp electric populația de purtători mobili din canal. Câmpul de-a lungul căii conductoare le imprimă o mișcare medie. În metal, electronii se deplasează în sens opus curentului convențional, definit prin sensul în care s-ar mișca sarcinile pozitive. Energia vine din alimentare. Degetul tău a schimbat o condiție la intrare, iar circuitele au stabilit pe rând pe unde poate circula curentul. Vezi [cum se formează canalul](semiconductori.html).

### 12.4. Cât costă o adunare

Un conductor și vecinii săi pot păstra sarcini separate. Numim **capacitate** \(C\) raportul dintre sarcina \(Q\) mutată și creșterea tensiunii \(V\), măsurată aici de la zero. Un farad înseamnă un coulomb de sarcină pentru un volt. Prin urmare \(Q=CV\). Pentru un nod imaginar de \(2\) femtofarazi, unde femto înseamnă \(10^{-15}\), la \(0{,}8\) V ai nevoie de \(1{,}6\cdot10^{-15}\) coulombi. Dacă încărcarea durează în model \(40\cdot10^{-12}\) secunde, curentul mediu în acel interval este

\[
I_{\text{med}}=\frac{Q}{\Delta t}
=\frac{1{,}6\cdot10^{-15}}{40\cdot10^{-12}}
=4\cdot10^{-5}\ \mathrm A=40\ \mathrm{\mu A}.
\]

Un microamper este a milioana parte dintr-un amper. După încărcare, ideal nu mai ai nevoie de curent ca să păstrezi nivelul. În cip există și curenți de pierderi. Cifra de mai sus nu e un curent permanent pentru fiecare bit unu.

Un volt înseamnă și un joule de energie pentru fiecare coulomb transportat. Alimentarea menține tensiunea \(V\) pe măsură ce livrează \(Q\), deci furnizează \(VQ=CV^2\). Pe nod tensiunea crește de la zero la \(V\) proporțional cu sarcina adusă. Dacă desenezi tensiunea în funcție de sarcină, aria de sub dreaptă este un triunghi cu baza \(Q\) și înălțimea \(V\). Fiecare fâșie îngustă reprezintă energia necesară porției respective de sarcină. Rămâne stocată jumătate, \(QV/2\). Cealaltă jumătate se disipă la încărcare, iar energia stocată se disipă la descărcarea obișnuită. Vezi [calculul energiei de comutare CMOS](https://pallen.ece.gatech.edu/Academic/ECE_4420/Spring_2004/Lecture20_02_23_04.pdf).

Pentru **o estimare ipotetică** presupunem că pe durata unei adunări în interiorul adunătorului apar \(100\) de încărcări complete, fiecare la o capacitate de \(2\) femtofarazi. Numărul include noduri interne și depinde de valorile precedente. Nu îl poți deduce numărând biții unu din \(15\). Aduni capacitățile încărcate și obții \(C_{\text{total}}=200\cdot10^{-15}\) F.

\[
E_{\text{sursă}}=C_{\text{total}}V^2
=200\cdot10^{-15}\cdot0{,}8^2\ \mathrm J
=\boxed{128\ \mathrm{fJ}}.
\]

Am estimat doar încărcările din adunător. Am omis curentul care poate trece direct între alimentare și masă în timpul tranziției, pierderile, citirea comenzii, registrele, ceasul și restul cipului. Pentru energia unei instrucțiuni reale ar trebui să cunoști implementarea și activitatea acestor circuite sau să le măsori consumul.

## 13. Drumul complet, de la tastă la rezultat

Revino la editor. Pentru litera A, programul cere desenul corespunzător din fontul ales. În modelul nostru, procesorul pregătește textul, iar cipul grafic combină forma literei cu fundalul și scrie culorile punctelor imaginii. Controlerul ecranului trimite imaginea spre panou, unde circuitele de comandă transformă valorile de culoare în semnale pentru [pixeli](pixeli.html). Dacă mărești litera, aprinzi alte puncte, deși în document rămâne același \(65\).

La salvare, presupunem un fișier care conține doar litera, fără marcaj de început sau rând nou. Editorul dă sistemului un octet, `41` în hexazecimal. Sistemul îl include într-o scriere mai mare, împreună cu operațiile necesare pentru a putea regăsi fișierul. Pe [SSD](memorie.html), cipul de control codifică datele și comandă modificarea sarcinii în celulele de memorie. La citire se testează cât de ușor conduc celulele la tensiuni de probă. Octetul poate fi refăcut chiar dacă în interior nu găsești opt celule consecutive cu desenul `01000001`. Tensiunile de programare și curenții de citire depind de cip. Pragurile nucleului nostru nu le determină.

Acum urmează cealaltă ramură din editor. Compilezi funcția, o legi și pornești programul. Pune degetul pe cele două locuri din schemă unde apare \(5\). Prima dată e limita păstrată încă de la apel. A doua oară e un indice construit prin măriri succesive.

```text
  tastă   3,3 V → 0 V, curent 0,3 mA
    │
    ▼
  editor ── A = 65 = 01000001 ──► imagine pe ecran
    │                └──────────► fișier UTF-8 pe SSD
    ▼
  text C → arbore → cod intermediar → registre → octeți
    │
    ▼
  apel la 4080     a0 = 5     ra ← 4084
    │
    ▼
  4096 și 4100     a1 ← 0     a2 ← 1
    │
    ▼
  4104   test ───► 4108   a1 ← a1 + a2
    ▲       │                │
    │       │                ▼
    │       │       4112   a2 ← a2 + 1
    │       │                │
    └───────┼────── 4116 ◄───┘
            │
            ▼
  4120   a0 ← 15   apoi 4124 → 4084
```

La a cincea vizită la \(4108\), instrucțiunea `0x00C585B3` selectează `1010` și `0101` pe ultimele patru poziții. Pe aceleași poziții, rezultatul din `a1` trece de la \((0{,}8,0,0{,}8,0)\) V la \((0{,}8,0{,}8,0{,}8,0{,}8)\) V. Două noduri de ieșire urcă. Ceilalți \(28\) de biți ai rezultatului rămân zero. După mărire, \(6>5\) trimite execuția la copie. Poți verifica independent răspunsul prin \(5\cdot6/2=15\).

### 13.1. Formulele pe care le-ai folosit

| Întrebarea | Regula | Proba din exemplu |
|---|---|---|
| Ce curent trece prin rezistor? | \(U=RI,\ I=U/R\) | \(0{,}3\) mA |
| Câte coduri ai și cum le citești? | \(2^w,\ N=\sum b_k2^k\) | \(64+1=65\) |
| Cum așezi un câmp \(v\)? | \(v\cdot2^k\) | \(11\cdot2^7=1408\) |
| Unde sari? | \(PC'=PC+d\) | \(4116-12=4104\) |
| Cum traduci pagina? | \(A=qP+r,\ A'=q'P+r\), cu pagina de mărime \(P\) | \(9\cdot4096+12\) |
| Unde e elementul? | \(A_j=B+jm\) | \(8200\) |
| Cât ocupă \(d\) cadre de mărime \(m\)? | \(dm\) | \(64\) octeți |
| Cum reprezinți opusul? | \((2^w-x)\bmod 2^w\), adică restul împărțirii | \(16-5=11\) |
| Ce încape cu semn? | \([-2^{w-1},2^{w-1}-1]\) | \([-8,7]\) |
| Cât aduni? | \(S=n(n+1)/2\) | \(15\) |
| Cum citești un binary32 normal? | \((-1)^s(1+F/2^{23})2^{E-127}\) | \(E=123\) pentru o zecime |
| Când recuperezi traducerea? | cost inițial împărțit la economia pe trecere | \(120/6=20\) treceri |
| Câte inspecții binare ajung? | \(\lfloor\log_2 N\rfloor+1\) | \(11\) la \(1024\) |
| Câte comparații la sortare? | \(N(N-1)/2\) sau cel mult \(N\log_2 N\) la interclasare pentru puteri ale lui doi | \(523\,776\) sau cel mult \(10\,240\) |
| Ce face o coloană? | \(a+b+c=s+2t\) | \(1+1+0=0+2\) |
| Ce sarcină și curent ai? | \(Q=CV,\ I_{\text{med}}=Q/\Delta t\) | \(40\) microamperi |
| Ce energie livrează sursa și cât rămâne stocat? | \(CV^2,\ CV^2/2\) | \(128\) fJ furnizați în model |

Gândește-te la soneria de la ușă. Degetul tău decide când se închide contactul. Energia care pune soneria în mișcare vine din sursa ei. În laptop se întâmplă ceva în plus. Starea lăsată de o acțiune decide și ce contact electronic va fi comandat în continuare. Când indicele a trecut de la cinci la șase, s-a schimbat o combinație de tensiuni. La următorul test, ea a ales drumul spre întoarcere. Tocmai ai văzut cum o condiție scrisă de tine ajunge să oprească o buclă.
