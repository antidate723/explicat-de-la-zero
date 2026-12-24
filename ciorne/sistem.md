# Pornirea și sistemul de operare

## 1. Cine primește litera când ai deschise două ferestre?

Ai conectat robotul la laptop. Într-o fereastră curg măsurătorile de la motoare. În alta ai un document gol în care vrei să notezi rezultatele. Dai clic în document, ții apăsat Shift și atingi tasta A. Apare un A mare. Măsurătorile continuă să curgă. Salvezi documentul, oprești laptopul, iar mâine găsești litera în fișier.

**Cum pot 300 de programe să lucreze fiecare ca și când ar avea laptopul pentru el, deși ai o singură tastatură, iar aceeași memorie ține și documentul, și măsurătorile?**

Încearcă să dai fiecărui program voie să ia direct următorul mesaj al tastaturii. Dacă programul robotului ajunge primul, ai pierdut litera. Încearcă apoi să dai fiecăruia o copie. Acum o comandă scrisă într-o fereastră poate porni un motor în alta. Ai nevoie de cineva care știe cui îi aparține următoarea apăsare și de un mecanism prin care celelalte programe să respecte alegerea.

Prin **sistem de operare** înțelegem aici ansamblul care împarte resursele fizice și oferă programelor operații precum „citește”, „așteaptă” și „scrie”. Partea cu dreptul de a configura protecțiile calculatorului se numește **nucleu**. Alte decizii, inclusiv alegerea ferestrei care primește tastele, pot fi încredințate unui program separat. Vei vedea exact unde se întâlnesc.

```text
  Buton de pornire
          │
          ▼
  Programul plăcii ──► memorie pregătită ──► nucleu
                                                │
  Contact sub tastă                             ▼
          │                           programe și ferestre
          ▼                                     │
  Poziție apăsată ──► mesaj despre tastă ───────┘
                                                │
                                                ▼
                                      documentul conține A
                                         │            │
                                         ▼            ▼
                                     desenare      salvare
                                         │            │
                                         ▼            ▼
                                       ecran       fișier
```

### 1.1. Ce anume urmărim

Un circuit poate deosebi două stări. Când le dăm numele \(0\) și \(1\), o alegere între ele poartă un **bit** de informație. Grupăm aici câte \(8\) biți într-un **octet**. În scrierea în baza doi, fiecare loc spre stânga valorează dublu, fiindcă după ultima cifră disponibilă trebuie să treci la locul următor. Pornești din dreapta cu unitățile.

\[
\begin{array}{c|rrrrrrrr}
\text{valoare}&128&64&32&16&8&4&2&1\\
\text{cifră}&0&1&0&0&0&0&0&1
\end{array}
\]

Adună numai coloanele marcate. Obții \(2^6+2^0=64+1=\boxed{65}\). Convenția [ASCII](https://man7.org/linux/man-pages/man7/ascii.7.html) asociază acest număr cu A mare. Alegem un document în formatul [UTF-8](https://www.rfc-editor.org/rfc/rfc3629.html), care păstrează pentru aceste caractere același număr într-un singur octet. Editorul nostru nu adaugă nimic la sfârșitul rândului. Tot fișierul va avea conținutul \(01000001\).

Pune acum o întrebare incomodă. Unde e acel octet în clipa în care metalul face contact? Încă nu există ca literă a documentului. Mai întâi avem o tensiune, apoi o poziție, apoi o interpretare. După interpretare, drumul se desparte. Pentru afișare ai nevoie de forma literei, pentru stocare ai nevoie de codul ei. Poți mări litera pe ecran fără să crească fișierul.

### 1.2. Regulile experimentului

Alegem un laptop imaginar cu procesor compatibil cu familia de instrucțiuni x86-64, grafică integrată și Linux. Un procesor execută comenzi elementare numite instrucțiuni. Grafica integrată poate folosi aceeași memorie de lucru ca procesorul. Unitatea de stocare cu cipuri care păstrează datele fără alimentare se numește SSD. Vom urmări un singur loc de execuție al procesorului pentru programele care concurează în calcul.

Pornim cronometrul la primul contact al tastei, după ce laptopul a pornit și editorul a deschis documentul. Ne propunem să vedem schimbarea în cel mult \(40\) de milisecunde. O milisecundă, scrisă ms, este a mia parte dintr-o secundă. Toți timpii, tensiunile, rezistențele și dimensiunile ecranului din experiment sunt ipoteze de calcul. Vei putea schimba fiecare ipoteză și urmări consecința. Întâi să vedem cine a pregătit locul în care putem porni cronometrul.

## 2. Cum rulează primul program dacă memoria încă nu merge?

### 2.1. Butonul și prima adresă

În laptopul nostru o mică parte a plăcii rămâne alimentată de baterie când laptopul pare oprit. Acolo se află un **microcontroler**, un cip care cuprinde un procesor mic, memorie proprie și contacte electrice pe care le poate citi sau comanda. Butonul leagă una dintre intrări la reperul comun de tensiune al plăcii, numit masă. Presupunem că intrarea coboară de la \(3{,}3\) volți la aproape \(0\) volți. Cipul recunoaște cererea de pornire.

De ce nu trece tot curentul laptopului prin buton? Uită-te la ce trebuie comandat. Circuitele care transformă tensiunea bateriei în tensiunile locale, numite regulatoare, au intrări de activare. Microcontrolerul comandă aceste intrări și așteaptă confirmarea că ieșirile s-au stabilizat. Alegem \(0{,}9\) V pentru alimentarea părții de calcul și \(1{,}1\) V pentru cipurile memoriei de lucru. Dacă lipsește confirmarea, ținem procesorul în **reset**, starea din care va pleca în condiții cunoscute. Ai mai întâlnit aceeași problemă dacă un motor a tras suficient curent încât să repornească placa robotului. Găsești circuitul în [Placa de bază, electric](placa.html).

La ieșirea din reset, procesorul are o regulă stabilită prin construcție pentru locul primei instrucțiuni. Un loc identificat printr-un număr are o **adresă**. Circuitele plăcii fac ca citirea de la adresa de pornire să ducă la cod păstrat într-o memorie care își conservă conținutul fără curent. Acest software livrat împreună cu placa se numește **firmware**. Vezi starea inițială a procesorului în [manualul AMD pentru programarea sistemului](https://www.amd.com/content/dam/amd/en/documents/processor-tech-docs/programmer-references/24593.pdf).

O instrucțiune poate ține un rezultat intermediar într-un **registru**, un mic loc de stocare din procesor. Pentru mai mult spațiu, platforma poate pregăti memorie temporară chiar în cip. Astfel primele instrucțiuni au unde lucra înainte să existe memoria mare. Specificația de [inițializare a platformei](https://uefi.org/sites/default/files/resources/UEFI_PI_Spec_1_8_March3.pdf) descrie inclusiv trecerea de la memoria temporară la cea principală.

### 2.2. La ce moment citești firul?

Memoria de lucru, numită RAM, permite să alegi o adresă și să citești sau să modifici datele de acolo. Controlerul de memorie din procesor generează comenzile electrice pentru cipurile RAM. Un semnal trece treptat între tensiuni. Dacă îl măsori tocmai când trece prin zona de incertitudine, poți citi alt bit. Traseele au lungimi diferite, iar aceeași comandă de citire trebuie să funcționeze pentru multe combinații de biți.

Să modelăm calibrarea printr-un test. Controlerul scrie o combinație cunoscută, o citește înapoi cu întârzieri diferite și compară. Numim **pas** distanța de timp dintre două reglaje consecutive. Alegem opt reglaje egal distanțate. În desen, căsuțele centrale dau răspunsul corect la toate încercările noastre.

```svg
<svg viewBox="0 0 640 155" role="img" aria-label="Reglajele de la doi la șase trec testul, iar patru este la mijloc">
<rect class="plin2" x="180" y="46" width="350" height="44"/>
<path class="linie" d="M40 46H600V90H40Z M110 46V90 M180 46V90 M250 46V90 M320 46V90 M390 46V90 M460 46V90 M530 46V90"/>
<g class="centru"><text x="75" y="74">0</text><text x="145" y="74">1</text><text x="215" y="74">2</text><text x="285" y="74">3</text><text x="355" y="74">4</text><text x="425" y="74">5</text><text x="495" y="74">6</text><text x="565" y="74">7</text><text x="355" y="24">alegerea noastră</text><text x="355" y="135">interval cu citiri corecte</text></g>
<path class="linie2" d="M355 29V44 M180 99V108H530V99"/>
</svg>
```

Dacă alegi reglajul \(x\), distanța până la marginea stângă este \(x-2\), iar până la dreapta este \(6-x\). Te interesează cea mai mică dintre ele, fiindcă pe acolo ieși prima oară din zona sigură. Dacă una este mai mică, deplasează-te spre cealaltă până se egalează.

\[
x-2=6-x\quad\Rightarrow\quad 2x=8\quad\Rightarrow\quad\boxed{x=4}.
\]

Ai câte doi pași de rezervă în ambele sensuri. La reglajul \(6\), o deplasare cu un pas spre dreapta ar strica citirea. Aceasta este ideea geometrică a alegerii centrului. Am omis reglajele separate ale semnalelor și testele cu alte tipare. Odată ce memoria răspunde previzibil, putem copia acolo un program mult mai mare.

