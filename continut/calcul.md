# Derivate, integrale și ecuații diferențiale

## 1. Ce viteză are mașina chiar acum?

Se face verde. Mașina pornește. Filmezi din lateral, cu o ruletă întinsă pe trotuar. Oprești filmul exact când bara din față trece de semnul de un metru. Pe imagine se vede foarte bine unde e bara. Acoperă însă toate celelalte cadre și încearcă să spui cât de repede trece pe acolo. Aceeași fotografie ar putea fi a unei mașini parcate.

**Cum afli viteza într-o singură clipă, dacă pentru orice măsurare a mișcării îți trebuie un interval de timp?** Și dacă ai păstrat numai vitezele, cât din film poți reconstitui?

```text
               timpul de pe film
                       │
                       ▼
             poziția în fiecare clipă
                       │
          compari poziții tot mai apropiate
                       ▼
              viteza în fiecare clipă
                       │
          aduni deplasări pe bucăți mici
                       ▼
         poziția finală minus cea inițială

        Dacă știi doar cum se schimbă ceva
                       │
          pornești de la o valoare cunoscută
                       ▼
          refaci evoluția pas cu pas
```

Prima săgeată care te duce de la poziție la viteză se numește **derivare**. Adunarea care te aduce înapoi se numește **integrare**. Ultima parte a schemei e mai ciudată. Vei avea o cafea pe masă și vei ști cât de repede se răcește dacă îi cunoști temperatura. Dar tocmai temperatura de peste câteva minute o cauți. O relație care leagă o mărime necunoscută de ritmul ei de schimbare se numește **ecuație diferențială**.

### 1.1. Cum scrii un film pe un rând

Alegem o mișcare inventată, ca să putem controla fiecare calcul. Pornim cronometrul la verde, punem originea ruletei la bara mașinii și alegem sensul înainte ca pozitiv. În primele trei secunde, numărul de metri parcurși este pătratul numărului de secunde trecute.

\[
s(t)=t^2,\qquad 0\le t\le 3.
\]

Litera \(t\) ține locul timpului, iar \(s(t)\) se citește „s de t” și înseamnă poziția la timpul ales. Parantezele îți spun ce introduci în regulă. La \(t=2\) introduci doi, înmulțești doi cu doi și obții patru metri. Dacă scrii și unitățile în formulă, ai \(s(t)=(1\,\mathrm{m/s^2})t^2\). Coeficientul transformă secundele la pătrat în metri. Vom lucra cu valorile numerice în unitățile anunțate.

| Timp în secunde | Calcul | Poziție în metri | Avans față de rândul anterior, în metri |
|---:|---:|---:|---:|
| 0 | 0 × 0 | 0 | — |
| 1 | 1 × 1 | 1 | 1 |
| 2 | 2 × 2 | 4 | 3 |
| 3 | 3 × 3 | 9 | 5 |

O asemenea regulă, care îi dă fiecărei intrări admise o singură ieșire, se cheamă **funcție**. Mulțimea intrărilor admise este domeniul ei. Aici scriem domeniul \([0,3]\), cu paranteze drepte ca să includem ambele capete. Dacă te întreb unde e mașina după film, ai nevoie de o presupunere nouă. Poți ridica orice număr la pătrat, dar șoferul ar putea să frâneze.

### 1.2. Ce vezi când întorci tabelul într-un desen

Trasează o axă orizontală pentru intrare și una verticală pentru ieșire. Pentru fiecare pereche mergi întâi la dreapta cu timpul ales, apoi urci cu poziția calculată. Urma tuturor punctelor este **graficul**. Când vrem să studiem doar forma regulii, o scriem \(f(x)=x^2\). Litera \(x\) joacă rolul lui \(t\), iar \(y=f(x)\) e înălțimea punctului.

```svg
<svg viewBox="0 0 640 310" role="img" aria-label="Pozițiile mașinii la fiecare secundă pe curba s = t²">
<path class="ajutor" d="M70 32V260H600"/>
<path class="linie" d="M70 260 Q310 260 550 44"/>
<text class="centru" x="70" y="284">0</text>
<circle class="plin" cx="70" cy="260" r="4"/>
<text class="centru" x="230" y="284">1</text>
<circle class="plin" cx="230" cy="236" r="4"/>
<path class="ajutor punctat" d="M70 236H230V260"/>
<text class="centru" x="48" y="241">1</text>
<text class="centru" x="390" y="284">2</text>
<circle class="plin" cx="390" cy="164" r="4"/>
<path class="ajutor punctat" d="M70 164H390V260"/>
<text class="centru" x="48" y="169">4</text>
<text class="centru" x="550" y="284">3</text>
<circle class="plin" cx="550" cy="44" r="4"/>
<path class="ajutor punctat" d="M70 44H550V260"/>
<text class="centru" x="48" y="49">9</text>
<text class="centru" x="85" y="18">poziție (m)</text>
<text class="centru" x="595" y="284">t (s)</text>
</svg>
```

Curba se cheamă parabolă. Mașina merge pe o stradă dreaptă. Curbura desenului apare fiindcă, la trecerea fiecărei secunde, ai de urcat din ce în ce mai mult pe hârtie. Pune o riglă peste primele două puncte și apoi peste ultimele două. Cât de mult trebuie să înclini rigla ca să treci de la o pereche la cealaltă? Întrebarea asta îți dă o metodă de a citi viteza.

## 2. Micșorezi intervalul fără să împarți la zero

### 2.1. Ce măsoară înclinarea

Între secundele întâi și a doua, mașina trece de la un metru la patru. Îți imaginezi o a doua mașină care merge uniform și ajunge la aceleași semne la aceleași momente. Ea trebuie să parcurgă \(4-1=3\) metri în \(2-1=1\) secundă. Viteza ei constantă este viteza medie a primei mașini pe acel interval.

Pe desen, unește punctele cu o dreaptă. O dreaptă care trece prin două puncte distincte ale curbei se numește **secantă**. Din punctul de plecare mergi orizontal până sub al doilea punct și apoi vertical până la el. Raportul dintre urcarea cu semn și mersul orizontal cu semn este **panta**.

```svg
<svg viewBox="0 0 640 310" role="img" aria-label="Secanta de la (1, 1) la (2, 4) urcă trei unități la un pas de o unitate">
<path class="ajutor" d="M70 32V260H600"/>
<path class="linie" d="M70 260 Q295 260 520 32.1875"/>
<path class="ajutor punctat" d="M270 215H470V80"/>
<path class="linie2" d="M210 255.5L530 39.5"/>
<circle class="plin2" cx="270" cy="215" r="4"/>
<circle class="plin2" cx="470" cy="80" r="4"/>
<text class="centru" x="220" y="202">(1, 1)</text>
<text class="centru" x="410" y="69">(2, 4)</text>
<text class="centru" x="370" y="239">pas 1</text>
<text class="centru" x="526" y="154">urcare 3</text>
<text class="centru" x="70" y="18">poziție (m)</text>
<text class="centru" x="550" y="287">timp (s)</text>
</svg>
```

Notează intrarea de plecare cu \(a\), iar schimbarea intrării cu \(h\). Ajungi la \(a+h\). Simbolul \(\Delta\) în fața unei litere înseamnă valoarea de la sfârșit minus cea de la început. Ai astfel

\[
m_h=\frac{\Delta y}{\Delta x}
=\frac{f(a+h)-f(a)}{h}.
\]

Indicele de la \(m_h\) îți amintește că panta poate depinde de pas. Dacă dublezi scara verticală pe hârtie, rigla pare mai abruptă. Raportul calculat din valorile de pe axe rămâne același. De aceea citești gradațiile înainte să judeci o pantă după unghi.

Pentru pătrat poți face tot calculul înainte să alegi pasul. Înmulțești cele două paranteze și grupezi termenii.

\[
\frac{(a+h)^2-a^2}{h}
=\frac{a^2+ah+ha+h^2-a^2}{h}
=\frac{h(2a+h)}h=2a+h,\qquad h\ne0.
\]

La \(a=1\) obții \(2+h\). Încearcă și o valoare negativă. Atunci te uiți înapoi pe film. Scazi o poziție mai mare dintr-una mai mică și împarți la un timp negativ. Cele două semne se compensează.

| \(h\) în secunde | \(1+h\) | \(f(1+h)\) | Panta în m/s |
|---:|---:|---:|---:|
| 1 | 2 | 4 | 3 |
| 0,1 | 1,1 | 1,21 | 2,1 |
| 0,01 | 1,01 | 1,0201 | 2,01 |
| −0,01 | 0,99 | 0,9801 | 1,99 |
| −0,1 | 0,9 | 0,81 | 1,9 |

### 2.2. Cum știi că ultimele zecimale nu îți fac o surpriză

Un tabel se termină. Întrebarea despre clipă privește și pași mai mici decât ultimul rând pe care ai avut răbdare să-l scrii. Ai nevoie de o garanție. Alege cât de aproape de doi vrei să fie panta. Diferența în valoare absolută, adică distanța pe axa numerelor, este

\[
|(2+h)-2|=|h|.
\]

Dacă îmi ceri o eroare mai mică decât \(0{,}01\), aleg orice pas nenul cu \(|h|<0{,}01\). Dacă îmi ceri o precizie și mai mare, folosesc aceeași rețetă. Spunem că panta **are limita** doi când pasul tinde la zero.

În general, scrii \(\lim_{h\to0}m_h=L\) dacă pentru orice toleranță \(\varepsilon>0\) poți găsi o rază \(\delta>0\) astfel încât pentru **toți** pașii admiși cu \(0<|h|<\delta\) să ai \(|m_h-L|<\varepsilon\). Literele grecești se citesc epsilon și delta. În exemplul tău merge \(\delta=\varepsilon\). Ordinea promisiunilor contează. Mai întâi primești toleranța, apoi alegi raza.

Această limită a pantelor, dacă există și e finită, se numește **derivata** funcției în punct. O notezi cu un semn mic, citit „prim”.

\[
\boxed{f'(a)=\lim_{h\to0}\frac{f(a+h)-f(a)}h},
\qquad \boxed{(x^2)'=2x}.
\]

Pornește cu \(a=1\) și \(h=1\), micșorează distanța din ambele părți, apoi mută punctul de plecare și urmărește cum se rotește dreapta.

[[DEMO:panta]]

Dreapta prin punctul ales cu panta obținută la limită este **tangenta**. La fiecare pas orizontal \(x-a\) îi corespunde o urcare \(f'(a)(x-a)\). Adun-o la înălțimea inițială. La prima secundă rezultă

\[
y=f(a)+f'(a)(x-a)=1+2(x-1)=2x-1.
\]

Ai răspunsul de la semafor. Viteza în acea clipă este \(2\,\mathrm{m/s}\). Dacă puneai pasul zero în raportul inițial, obțineai \(0/0\). Ai putut simplifica tocmai fiindcă ai păstrat punctele separate până la ultimul pas.

### 2.3. Ce se întâmplă într-un colț

Îndoaie o foaie în forma literei V. Graficul distanței față de semnul de un metru, \(g(x)=|x-1|\), arată așa. În vârf, panta secantei este \(|h|/h\). Din dreapta obții mereu \(1\), din stânga mereu \(-1\). Nu există o pantă unică. La un capăt al filmului poți cere separat panta din partea disponibilă. La început, de pildă, raportul pentru pătrat este \(h\) pentru \(h>0\) și tinde la zero.

Observă că în vârful literei V valoarea se apropie totuși de valoarea din vârf. Această proprietate, \(\lim_{h\to0}g(a+h)=g(a)\), se numește **continuitate**. Orice funcție cu derivată finită e continuă acolo. Într-adevăr, schimbarea ieșirii e \(h\,m_h\), iar produsul dintre un pas care tinde la zero și o pantă care tinde la un număr finit tinde la zero. Litera V îți arată de ce drumul invers se poate bloca.

## 3. Cum desfaci o formulă mare în mișcări mici

### 3.1. Ce rămâne după ce apropii punctele

Dacă deplasezi ruleta cu o lungime fixă, toate pozițiile primesc aceeași corecție. În diferența dintre două citiri, corecția dispare. De aici \((c)'=0\) pentru o constantă \(c\). Dacă schimbi unitatea și înmulțești toate citirile cu \(c\), și diferența se înmulțește cu \(c\). Dacă aduni citirile a două funcții \(u\) și \(v\), schimbarea sumei e suma schimbărilor.

\[
(cu+v)'=cu'+v'.
\]

Poți trece de la rapoarte la suma limitelor fiindcă eroarea sumei e cel mult suma erorilor în valoare absolută. Pentru două contribuții, poți cere fiecăreia mai puțin de jumătate din toleranța totală. La înmulțirea cu o constantă nenulă, împarți toleranța cerută la modulul constantei. Asta explică de ce regulile de calcul obișnuite supraviețuiesc aici trecerii la limită.

Pentru poziția \(s(t)=t^2\) ai obținut viteza \(v(t)=2t\). Cât de repede se schimbă viteza? Pentru funcția \(t\) raportul este \(((t+h)-t)/h=1\). Prin urmare \(v'(t)=2\). Ritmul de schimbare a vitezei se numește **accelerație**. Fiindcă ai derivat poziția de două ori, scrii și \(s''(t)\), citit „s secund”.

\[
\boxed{s(t)=t^2,\quad v(t)=s'(t)=2t,\quad s''(t)=2}.
\]

La o secundă citești doi metri pe secundă și doi metri pe secundă la fiecare secundă. Coincidența numerelor te poate păcăli. La două secunde viteza a ajuns la patru metri pe secundă, iar accelerația a rămas \(2\,\mathrm{m/s^2}\).

### 3.2. De ce produsul are două contribuții

Desenează un dreptunghi cu laturile \(u(x)\) și \(v(x)\). Când muți intrarea cu \(h\), laturile se schimbă cu \(\Delta u\) și \(\Delta v\). Marchează ce ai adăugat. Lângă dreptunghiul vechi apar două fâșii și un colț.

```svg
<svg viewBox="0 0 640 285" role="img" aria-label="Dreptunghiul crește cu două fâșii și cu un colț comun">
<path class="fond" d="M100 90H390V240H100Z"/>
<path class="plin3" d="M100 35H390V90H100ZM390 90H500V240H390Z"/>
<path class="plin2" d="M390 35H500V90H390Z"/>
<path class="ajutor" d="M100 35H500V240H100ZM390 35V240M100 90H500"/>
<text class="centru" x="245" y="171">uv</text>
<text class="centru" x="245" y="69">u Δv</text>
<text class="centru" x="445" y="171">v Δu</text>
<text class="centru" x="245" y="268">u</text>
<text class="centru" x="445" y="268">Δu</text>
<text class="centru" x="72" y="170">v</text>
<text class="centru" x="72" y="68">Δv</text>
<path class="ajutor" d="M505 62H531"/>
<text class="centru" x="578" y="68">Δu Δv</text>
</svg>
```

\[
\Delta(uv)=(u+\Delta u)(v+\Delta v)-uv
=v\Delta u+u\Delta v+\Delta u\Delta v.
\]

Ia pătratul de latură unu și mărește fiecare latură cu \(0{,}1\). Fâșiile au împreună aria \(0{,}2\), iar colțul are \(0{,}01\). Regăsești creșterea \(1{,}21-1=0{,}21\) din tabel. După împărțirea la pas, colțul contribuie cu \(0{,}1\). Tocmai el făcea diferența dintre panta secantei și panta tangentei.

În general, după împărțire, ultimul termen devine \((\Delta u/h)\Delta v\). Prima parte tinde la \(u'\), iar a doua la zero prin continuitate. Rămân fâșiile.

\[
\boxed{(uv)'=u'v+uv'}.
\]

Expresia algebrică merge și pentru valori negative, unde desenul cu lungimi cere atenție la semne. Dacă ai înmulți pur și simplu derivatele, pentru \(x\cdot x\) ai obține unu peste tot. Ai pierde chiar lungimile fâșiilor.

### 3.3. Câte fâșii are o putere

Scrie cubul ca pătratul înmulțit cu încă un \(x\). Aplică regula tocmai găsită.

\[
(x^3)'=(x^2)'x+x^2(x)'=2x\cdot x+x^2=3x^2.
\]

Dacă ai deja regula pentru o putere întreagă pozitivă \(n\), mai adaugă un factor.

\[
(x^{n+1})'=nx^{n-1}x+x^n=(n+1)x^n.
\]

Ai verificat începutul la \(n=1\) și ai construit trecerea de la orice treaptă la următoarea. Acest mod de a demonstra se numește inducție. Rezultă \(\boxed{(x^n)'=nx^{n-1}}\) pentru orice întreg pozitiv. Păstrează rezultatul pentru cub. Ne va da aria de sub parabolă.

### 3.4. Când ieșirea unei reguli intră în alta

Imaginează-ți că redai filmul la viteză dublă. La timpul de redare \(t\), cadrul arată timpul original \(u(t)=2t\). Pe ecran poziția este \(f(u(t))=(2t)^2\). O asemenea înlănțuire se cheamă **compunere**.

```text
  timp de redare ──► timp pe film ──► poziție
         t              u(t)          f(u(t))
         │                │              │
         h               Δu             Δf
```

Dacă schimbarea intermediară e nenulă, scrii \(\Delta f/h=(\Delta f/\Delta u)(\Delta u/h)\). Citește unitățile. Metrii pe secundă de film se înmulțesc cu secundele de film pe secundă de redare. La limită obții **regula lanțului**.

\[
\boxed{(f(u(t)))'=f'(u(t))u'(t)}.
\]

Există o subtilitate. Intrarea intermediară poate rămâne pe loc. Din definiția derivatei poți scrie \(\Delta f=(f'(u)+r)\Delta u\), unde \(r\) este abaterea pantei de la limită și tinde la zero. Când \(\Delta u=0\), alegi \(r=0\) și egalitatea rămâne adevărată. Împarți doar la \(h\) și obții aceeași regulă fără excepția aparentă.

La secunda de redare \(1\), filmul a ajuns la \(2\). Acolo panta este \(2\cdot2=4\). Înmulțești cu viteza redării și obții \(4\cdot2=8\). Verifici desfăcând pătratul. Derivata lui \(4t^2\) este \(8t\). Dacă uiți ultima înmulțire, raportezi viteza din film unui spectator care vede totul de două ori mai repede.

## 4. Cum găsești locul unde se schimbă sensul

### 4.1. O cursă între mașină și o umbră

Pe același film, imaginează-ți o umbră care pleacă de la origine cu viteza constantă pe care ai găsit-o la prima secundă. În \(t\) secunde ajunge la \(2t\). Cu cât e în fața mașinii? Scazi pozițiile în ordinea „umbră minus mașină” și obții o distanță cu semn.

\[
d(t)=2t-t^2=1-(t-1)^2.
\]

Ultima formă se verifică desfăcând pătratul. E utilă fiindcă orice pătrat e cel puțin zero. Cel mai mare avans posibil este un metru și îl ai când \(t=1\). La început erau împreună. La două secunde sunt din nou împreună. La trei secunde, \(d(3)=6-9=-3\), deci acum mașina conduce.

```text
  timpul          0             1             2             3
  avansul         0      ↗      1      ↘      0      ↘     −3
  panta           2             0            −2            −4
```

Cum găsești vârful dacă formula e prea complicată ca să o rescrii ca un pătrat? Uită-te la un punct interior în care valoarea este cel puțin la fel de mare ca toate valorile suficient de apropiate. Îi spunem **maxim local**. Pe ambele părți schimbarea ieșirii față de vârf este negativă sau zero. Însă la dreapta împarți la un pas pozitiv, iar la stânga la un pas negativ. Dacă există o derivată comună, ea trebuie să fie simultan cel mult zero și cel puțin zero. Singura posibilitate e zero.

La un **minim local**, unde vecinii sunt mai sus sau la aceeași înălțime, semnele se inversează și concluzia rămâne. Pentru avans,

\[
d'(t)=2-2t,\qquad 2-2t=0\ \Longrightarrow\ t=1.
\]

Înțelegi acum de ce avansul încetează să crească exact când cele două viteze coincid. După acel moment mașina câștigă teren. Ca să găsești valorile extreme pe tot filmul, compari și capetele, și eventualele colțuri. Aici maximul este \(1\), iar minimul este \(-3\) la capătul din dreapta. O căutare limitată la ecuația \(d'=0\) ar rata minimul.

### 4.2. Ce îți garantează semnul derivatei

O tangentă orizontală poate apărea și în mijlocul unei urcări. Mută cubul din secțiunea anterioară cu un pas spre dreapta. Funcția \((t-1)^3\) are derivata \(3(t-1)^2\), care se anulează la unu. În stânga valorile funcției sunt negative, în dreapta pozitive. Ai trecut prin zero fără să te întorci.

Ca să poți judeca o porțiune întreagă după pante, ai nevoie de o punte între medie și clipă. Ia o funcție \(f\) continuă între capetele \(a<b\), inclusiv acolo, și derivabilă în interior. Desenează secanta dintre capete și scade din înălțimea curbei înălțimea dreptei. Noua funcție are zero la ambele capete.

Dacă rămâne zero peste tot, curba era chiar dreapta. Altfel, diferența are undeva o înălțime pozitivă sau o adâncime negativă. Cea mai mare astfel de abatere în sensul ales se atinge în interior. Folosim aici un rezultat despre continuitate pe un interval închis și mărginit. O funcție continuă își atinge acolo maximul și minimul. Ideea demonstrației este să alegi puncte care se apropie de valoarea extremă și să extragi dintre ele un șir care converge în interval. Continuitatea transportă limita la ieșire. Lăsăm deoparte dovada mărginirii și a extragerii acelui șir.

În punctul interior ales, derivata diferenței este zero. Așadar există un \(c\) între capete unde

\[
\boxed{f'(c)=\frac{f(b)-f(a)}{b-a}}.
\]

Aceasta e **teorema valorii medii**. Pe filmul întreg, viteza medie e \(9/3=3\). Rezolvi \(2c=3\) și găsești clipa \(c=1{,}5\). Teorema spune că o asemenea clipă există chiar când n-o poți calcula direct.

Aplică rezultatul oricăror două momente alese în ordine. Dacă derivata e pozitivă între ele, și creșterea totală e pozitivă. Dacă derivata e zero peste tot, toate perechile au aceeași valoare la capete și funcția este constantă. Vom folosi această ultimă propoziție ca să demonstrăm că nu am pierdut soluții.

## 5. Cum aduni ceva care se schimbă în timp ce aduni

### 5.1. Ce măsoară o suprafață

Privește acum filmul de la capătul celălalt. Ai pierdut pozițiile și ai păstrat vitezele. Dacă viteza ar sta la doi metri pe secundă timp de o jumătate de secundă, deplasarea ar fi \(2\cdot0{,}5=1\) metru. Pe un grafic al vitezei în funcție de timp, ai desenat un dreptunghi de înălțime doi și lățime o jumătate. Produsul laturilor are unitatea \((\mathrm{m/s})\cdot\mathrm{s}=\mathrm m\).

Viteza mașinii crește însă chiar în acea jumătate de secundă. Între secundele \(1\) și \(1{,}5\) trece de la \(2\) la \(3\). Dacă îngheți viteza de la început, obții un metru. Dacă o îngheți pe cea de la sfârșit, obții \(1{,}5\) metri. Din poziții cunoști răspunsul \(1{,}5^2-1^2=1{,}25\) metri. Îl poți prinde între cele două dreptunghiuri.

Încearcă aceeași construcție pe o curbă, unde nu mai poți închide desenul cu un triunghi. Păstrăm \(f(x)=x^2\) între zero și trei. Acum căutăm aria sub graficul **poziției**. Dacă păstrezi unitățile filmului, aria se măsoară în metri ori secunde. Va intra mai târziu în calculul unei comenzi de robot. Deplasarea se citește sub graficul **vitezei**. Faptul că vom obține același număr în ambele exerciții este o coincidență a intervalului ales.

### 5.2. Șase dreptunghiuri pe care le poți număra

Împarte lățimea trei în \(n\) părți egale. O parte are lățimea \(\Delta x=3/n\). La \(n=6\) obții \(0{,}5\). Pentru fiecare dreptunghi mergi la marginea lui stângă, urcă până la curbă și păstrează acea înălțime până la marginea dreaptă.

```svg
<svg viewBox="0 0 640 310" role="img" aria-label="Șase trepte de lățime 0,5 sub parabolă, cu înălțimea citită la stânga">
<path class="ajutor" d="M70 32V260H600"/>
<text class="centru" x="90" y="20">înălțime</text>
<text class="centru" x="599" y="284">x</text>
<text class="centru" x="70" y="284">0</text>
<path class="fond" d="M70 260V260h80V260Z"/>
<path class="linie2" d="M70 260V260h80V260"/>
<text class="centru" x="150" y="284">0,5</text>
<path class="fond" d="M150 260V254h80V260Z"/>
<path class="linie2" d="M150 260V254h80V260"/>
<text class="centru" x="230" y="284">1</text>
<path class="fond" d="M230 260V236h80V260Z"/>
<path class="linie2" d="M230 260V236h80V260"/>
<text class="centru" x="310" y="284">1,5</text>
<path class="fond" d="M310 260V206h80V260Z"/>
<path class="linie2" d="M310 260V206h80V260"/>
<text class="centru" x="390" y="284">2</text>
<path class="fond" d="M390 260V164h80V260Z"/>
<path class="linie2" d="M390 260V164h80V260"/>
<text class="centru" x="470" y="284">2,5</text>
<path class="fond" d="M470 260V110h80V260Z"/>
<path class="linie2" d="M470 260V110h80V260"/>
<text class="centru" x="550" y="284">3</text>
<path class="linie" d="M70 260 Q310 260 550 44"/>
<circle class="plin" cx="70" cy="260" r="4"/>
<circle class="plin" cx="150" cy="254" r="4"/>
<circle class="plin" cx="230" cy="236" r="4"/>
<circle class="plin" cx="310" cy="206" r="4"/>
<circle class="plin" cx="390" cy="164" r="4"/>
<circle class="plin" cx="470" cy="110" r="4"/>
<text class="centru" x="48" y="49">9</text>
<path class="ajutor punctat" d="M70 44H550"/>
</svg>
```

| Margine stângă | Înălțime | Arie la lățimea 0,5 |
|---:|---:|---:|
| 0 | 0 | 0 |
| 0,5 | 0,25 | 0,125 |
| 1 | 1 | 0,5 |
| 1,5 | 2,25 | 1,125 |
| 2 | 4 | 2 |
| 2,5 | 6,25 | 3,125 |

Primul dreptunghi pare să lipsească. I-ai dat înălțimea zero. Adună ultima coloană și obții \(6{,}875\). Pentru dreptunghiurile luate la dreapta, scoți prima înălțime și o adaugi pe ultima, \(3^2=9\). Toate celelalte se repetă. Rezultatul crește cu \(0{,}5\cdot9=4{,}5\), până la \(11{,}375\).

Pornește cu cele \(6\) dreptunghiuri luate la stânga, mărește numărul lor și vezi cum se închide spațiul dintre trepte și curbă pe măsură ce suma se apropie de \(9\).

[[DEMO:aria]]

Ca să scrii o adunare lungă, folosești litera grecească sigma mare, \(\sum\). Sub semn spui de la ce valoare pleacă indicele \(i\), deasupra spui unde se oprește. La stânga începi de la zero și te oprești cu un pas înainte de capăt.

\[
L_n=\sum_{i=0}^{n-1}f(i\Delta x)\Delta x
=\frac{27}{n^3}\sum_{i=0}^{n-1}i^2.
\]

Factorul vine din două copii ale lui \(3/n\) în pătrat și încă una în lățime. Pentru suma din dreapta \(R_n\), aceeași anulare ca la șase bucăți dă \(R_n-L_n=27/n\). Curba e crescătoare, deci aria căutată e între sume. Putem face distanța dintre ele oricât de mică.

### 5.3. Cum scoți aria exactă din trepte

Ai putea să aduni pătratele până la un indice uriaș. Există o scurtătură care explică și apariția cubului. Desfă diferența cuburilor vecine.

\[
(i+1)^3-i^3=3i^2+3i+1.
\]

Adună de la \(i=0\) la \(n-1\). În stânga, fiecare cub adăugat se scade pe rândul următor. Rămâne \(n^3\). În dreapta, suma indicilor e \(n(n-1)/2\), fiindcă dacă scrii lista și în ordine inversă și aduni pe coloane, fiecare dintre cele \(n\) perechi dă \(n-1\). Ai numărat lista de două ori. Rezolvă acum după suma pătratelor.

\[
n^3=3\sum_{i=0}^{n-1}i^2+3\frac{n(n-1)}2+n,
\qquad
\sum_{i=0}^{n-1}i^2=\frac{n(n-1)(2n-1)}6.
\]

Înlocuiește în expresia lui \(L_n\) și împarte fiecare factor la câte un \(n\).

\[
L_n=\frac{27}{6}\left(1-\frac1n\right)
\left(2-\frac1n\right)\ \longrightarrow\ \frac{27}{6}\cdot1\cdot2=9.
\]

Și suma din dreapta tinde la nouă, fiindcă diferența tinde la zero. Ai prins între ele un singur rezultat posibil.

### 5.4. De la dreptunghiuri la integrală

Poți tăia intervalul \([a,b]\) și în bucăți inegale. Notează lățimea fiecăreia cu \(\Delta x_i\) și alege în ea un punct \(\xi_i\), citit „csi indice i”. Adunarea produselor înălțime ori lățime este o **sumă Riemann**. Dacă obții aceeași limită pentru orice tăieturi și alegeri când cea mai lată bucată tinde la zero, acea limită este **integrala definită**.

\[
\boxed{\int_a^b f(x)\,dx
=\lim_{\max_i\Delta x_i\to0}\sum_i f(\xi_i)\Delta x_i},
\qquad \int_0^3x^2\,dx=9.
\]

Semnul lung îți amintește de sumă, capetele arată de unde până unde aduni, iar \(dx\) spune după ce variabilă tai. Simplul fapt că numărul de bucăți crește nu ajunge. Ai putea tăia la nesfârșit prima jumătate și lăsa cealaltă jumătate într-un singur bloc.

Pentru o funcție continuă pe un interval închis și mărginit, poți face variația înălțimii pe fiecare bucată mai mică decât o toleranță comună alegând bucățile suficient de înguste. Acesta e un rezultat numit continuitate uniformă. Omitem demonstrația generală. Pentru pătratul nostru îl vezi direct din \(|x^2-y^2|=|x-y||x+y|\le6|x-y|\). Diferența dintre adunarea cu înălțimile maxime și cea cu înălțimile minime este atunci cel mult toleranța ori lățimea totală. Așa dispare dependența de locul în care ai citit înălțimea.

Sub axă, produsele sunt negative. De aceea integrala vitezei îți dă deplasarea cu semn. Pentru lungimea drumului aduni \(|v|\). Dacă mergi înainte și revii la start, prima integrală se anulează, a doua păstrează ambele drumuri.

## 6. De ce poți recupera filmul din viteze

### 6.1. Măsoară numai bucata care tocmai a intrat

Ai muncit destul ca să calculezi o singură arie. Acum imaginează-ți că marginea din dreapta alunecă. La fiecare poziție \(x\) notezi cât ai adunat de la un reper fix \(a\). Tocmai ai construit o funcție nouă.

\[
A(x)=\int_a^x f(u)\,du.
\]

Am pus \(u\) în interior ca să deosebești locul vizitat în timpul adunării de capătul la care te oprești. Poți redenumi \(u\) fără să schimbi rezultatul. Dacă muți capătul cu \(h\), toată zona veche se regăsește în ambele arii. La scădere rămâne doar fâșia nouă.

```svg
<svg viewBox="0 0 640 310" role="img" aria-label="La aria până la 1 se adaugă fâșia dintre 1 și 1,1">
<path class="fond" d="M70 260 Q270 260 470 135V260Z"/>
<path class="plin3" d="M470 135 Q490 122.5 510 108.75V260H470Z"/>
<path class="ajutor" d="M70 32V260H600"/>
<path class="linie2" d="M470 135V260M510 108.75V260"/>
<path class="linie" d="M70 260 Q340 260 610 32.1875"/>
<text class="centru" x="70" y="18">f(u)</text>
<text class="centru" x="70" y="284">0</text>
<text class="centru" x="470" y="284">1</text>
<text class="centru" x="510" y="284">1,1</text>
<text class="centru" x="600" y="284">u</text>
<text class="centru" x="368" y="236">A(1)</text>
<text class="centru" x="331" y="62">fâșia nouă</text>
<path class="ajutor" d="M390 57H490V105"/>
</svg>
```

\[
A(x+h)-A(x)=\int_x^{x+h}f(u)\,du.
\]

Egalitatea vine din alipirea listelor de dreptunghiuri. Pentru mersul înapoi luăm prin convenție \(\int_b^a f=-\int_a^b f\), astfel încât un drum dus și întors să dea zero. Împarte acum aria fâșiei la lățime. Ai înălțimea unui dreptunghi cu aceeași arie, adică valoarea medie a funcției pe fâșie.

La \(x=1\) și \(h=0{,}1\), înălțimile parabolei stau între \(1\) și \(1{,}21\). Media stă și ea acolo. La un pas mai mic, ambele margini se apropie de unu. Dacă funcția face mici ondulații între capete, te uiți la toate înălțimile intermediare. Continuitatea în \(x\) îți garantează că fiecare se află la mai puțin de \(\varepsilon\) de \(f(x)\) pentru o fâșie suficient de îngustă. Media lor respectă aceeași limită a erorii.

\[
\left|\frac{A(x+h)-A(x)}h-f(x)\right|
\le\max_{u\ \text{între }x\text{ și }x+h}|f(u)-f(x)|
\longrightarrow0.
\]

La un pas negativ se inversează și semnul integralei, și semnul lățimii. Argumentul rămâne valabil. Ai demonstrat prima parte a **teoremei fundamentale a calculului** pentru o funcție continuă.

\[
\boxed{\frac{d}{dx}\int_a^x f(u)\,du=f(x)}.
\]

Scrierea \(d/dx\) este instrucțiunea „derivează în raport cu \(x\)”. Secretul stă în fâșie. Când întrebi cât de repede crește toată aria, răspunsul vine numai de la marginea care se mișcă.

### 6.2. De ce ajung două evaluări

Caută acum orice funcție \(F\) cu \(F'=f\). Îi spunem **primitivă** a lui \(f\). Atât \(F\), cât și \(A\) au aceeași derivată. Diferența lor are derivata zero, deci este constantă prin teorema valorii medii. La început \(A(a)=0\), așadar \(F(x)-A(x)=F(a)\). Pune \(x=b\) și obții partea a doua.

\[
\boxed{\int_a^b f(x)\,dx=F(b)-F(a)}.
\]

Știi deja că derivata cubului este de trei ori pătratul. Împarte cubul la trei și ai exact funcția căutată. Notația cu paranteză dreaptă cere să evaluezi sus și să scazi valoarea de jos.

\[
\int_0^3 x^2\,dx=\left[\frac{x^3}{3}\right]_0^3
=\frac{27}3-\frac03=9.
\]

Verifică acum fâșia din desen. Aria ei este \((1{,}1^3-1)/3=0{,}331/3\), iar înălțimea medie este \(0{,}331/0{,}3\approx1{,}1033\). A intrat între limitele prezise. Dacă ai lua valoarea de la capătul din dreapta pentru toată fâșia, ai socoti prea mult.

### 6.3. Ce s-a pierdut când ai derivat

Fără capete, notația \(\int f(x)\,dx=F(x)+C\) descrie toate primitivele pe un interval. Litera \(C\) este orice constantă. Două mașini care păstrează o distanță fixă au aceleași viteze în fiecare moment. Din viteze singure nu poți afla la ce semn pornea fiecare.

\[
s(t)=s(0)+\int_0^t v(u)\,du
=0+\int_0^t2u\,du=t^2.
\]

Încearcă și de la secunda întâi. Pleci de la \(s(1)=1\) și adaugi \(3^2-1^2=8\) metri până la final. Obții nouă metri față de origine. Dacă uiți poziția inițială, ai raportat corect deplasarea pe bucata aleasă, dar ai pus mașina cu un metru în urmă.

Poți urca încă o treaptă. Din accelerația constantă doi, integrarea dă \(v(t)=2t+v(0)\). Încă o integrare dă \(s(t)=t^2+v(0)t+s(0)\). Pentru filmul nostru ambele valori inițiale sunt zero. Mai târziu, la un mecanism care oscilează, vei vedea de ce trebuie să-i cunoști și poziția, și viteza la pornire.

## 7. Cum apare numărul e când măsori o schimbare relativă

### 7.1. O riglă care măsoară înmulțiri

Pe masă ai cafeaua. La început are \(90\,^\circ\mathrm C\), iar în cameră sunt \(20\,^\circ\mathrm C\). Diferența este de \(70\,^\circ\mathrm C\). Când diferența scade la jumătate, mai ai \(35\,^\circ\mathrm C\) peste temperatura camerei, deci cafeaua are \(55\,^\circ\mathrm C\). Dacă se înjumătățește din nou, ajungi la \(20+17{,}5=37{,}5\,^\circ\mathrm C\). Am ales aici niște repere de temperatură. Încă nu știm când ajunge cafeaua la ele.

Pe o ruletă obișnuită, prima scădere are lungimea \(35\), iar a doua \(17{,}5\). Cum ai construi o riglă pe care cele două înjumătățiri să ocupe același spațiu? Când cantitatea curentă este \(u>0\), măsoară fiecare schimbare mică în raport cu ce ai deja. O schimbare de lățime \(\Delta u\) primește astfel greutatea \(\Delta u/u\). Pentru a le aduna exact folosești integrala. Alegi ca reper de pornire numărul unu.

\[
\boxed{\ln x=\int_1^x\frac{du}{u}},\qquad x>0.
\]

Funcția se numește **logaritm natural**. Imaginează-ți graficul lui \(1/u\). La unu are înălțimea unu, la doi o jumătate, la patru un sfert. Treci de la zona dintre unu și doi la zona dintre doi și patru dublând lățimea fiecărui dreptunghi și înjumătățindu-i înălțimea. Aria fiecăruia rămâne aceeași. Ai construit rigla dorită.

În general, pentru \(a,b>0\), taie aria de la \(1\) la \(ab\) în dreptul lui \(a\). În a doua parte scrie \(u=av\). Când \(v\) trece de la \(1\) la \(b\), lățimea devine \(a\,dv\), iar înălțimea \(1/(av)\). Factorii se reduc. Această schimbare a variabilei e justificată chiar de potrivirea dreptunghiurilor.

\[
\ln(ab)=\ln a+\int_1^b\frac{a\,dv}{av}
=\boxed{\ln a+\ln b}.
\]

Cum \(\ln1=0\), rezultă \(\ln(1/a)=-\ln a\). Cele două înjumătățiri ale diferenței de temperatură înseamnă fiecare o deplasare de \(-\ln2\) pe rigla nouă. Pentru temperaturi vei lua logaritmul unui raport, ca să obții același număr indiferent de unitatea folosită pentru diferențe.

Teorema fundamentală îți dă imediat panta acestei rigle. Când muți marginea ariei, înălțimea de acolo este \(1/x\).

\[
\boxed{(\ln x)'=\frac1x},\qquad
\frac{d}{dt}\ln u(t)=\frac{u'(t)}{u(t)}\quad (u(t)>0).
\]

A doua egalitate vine din regula lanțului. În partea dreaptă vezi tocmai ritmul relativ, schimbarea pe unitatea de timp împărțită la cantitatea curentă.

### 7.2. Cum te întorci de pe riglă

Logaritmul crește continuu, fiindcă înălțimea \(1/x\) e pozitivă. Fiecare dublare mai adaugă aceeași arie pozitivă \(\ln2\), iar fiecare înjumătățire o scade. Poți ajunge oricât de sus sau de jos. Continuitatea asigură că nu sari peste nicio valoare intermediară. Poți vedea ideea înjumătățind mereu intervalul care încadrează valoarea căutată și păstrând jumătatea care încă o încadrează.

Există deci o singură intrare pozitivă cu logaritmul egal cu unu. Îi dăm numele \(e\). Mai general, numim \(E(z)\) intrarea care are logaritmul \(z\). Aceasta e funcția inversă, cea care desface operația făcută de logaritm.

```text
      x pozitiv  ─────── ln ──────► z
          ▲                         │
          ╰────────── E ────────────╯
```

Fiindcă logaritmul produsului este suma, \(E(p)E(q)\) are logaritmul \(p+q\). Așadar \(E(p+q)=E(p)E(q)\). Mai ai \(E(0)=1\) și \(E(1)=e\). Prin înmulțiri repetate, \(E(n)=e^n\) pentru întregi pozitivi. Iar \(E(1/2)^2=E(1)=e\), deci la jumătate ai rădăcina pozitivă. Acesta e motivul pentru care scriem \(E(z)=e^z\) și pentru celelalte valori reale. Funcția se cheamă **exponențială**.

Ca să-i găsești panta, schimbă rolurile axelor. Dacă \(x=E(z)\) și \(x+\Delta x=E(z+h)\), ai \(h=\ln(x+\Delta x)-\ln x\). Panta noii secante este inversul celei vechi.

\[
\frac{\Delta x}{h}
=\frac{1}{\big(\ln(x+\Delta x)-\ln x\big)/\Delta x}
\longrightarrow\frac{1}{1/x}=x.
\]

Aici \(\Delta x\) tinde la zero fiindcă inversa unei funcții continue strict crescătoare pe un interval e continuă. Încadrează \(x\) între doi vecini oricât de apropiați. Logaritmii lor încadrează o vecinătate a lui \(z\), iar inversa trimite tot ce e în acea vecinătate între vecinii aleși. Rezultatul este remarcabil.

\[
\boxed{(e^z)'=e^z},\qquad (e^{ct})'=ce^{ct}.
\]

Poți completa acum regula puterii. Pentru \(x>0\) și orice exponent real \(r\), definești \(x^r=e^{r\ln x}\). Derivând în lanț obții \(e^{r\ln x}r/x=rx^{r-1}\). La \(r=-1\) rezultă \((1/x)'=-1/x^2\). La integrare, tocmai exponentul \(-1\) cere altă regulă, fiindcă încercarea de a împărți la \(r+1\) ar împărți la zero. Ai găsit deja primitiva \( \ln x \) pe partea pozitivă.

### 7.3. Ce număr este, de fapt, e

Împarte o perioadă în \(n\) pași. La fiecare pas adaugă fracția \(1/n\) din cantitatea prezentă atunci. Dacă pleci de la unu, înmulțești de fiecare dată cu \(1+1/n\). La sfârșit ai \((1+1/n)^n\).

| Pași | Cantitate finală, rotunjită |
|---:|---:|
| 1 | 2,000000 |
| 10 | 2,593742 |
| 100 | 2,704814 |
| 1000 | 2,716924 |

Ia logaritmul rezultatului. Obții \(n\ln(1+1/n)\). Pune \(h=1/n\) și recunoști raportul \((\ln(1+h)-\ln1)/h\). El tinde la derivata logaritmului în unu, adică la unu. Aplică inversa continuă.

\[
\boxed{\lim_{n\to\infty}(1+1/n)^n=e\approx2{,}718282}.
\]

Aceasta e valoarea aproximată prin calcul a numărului definit prin arie. La cafea vom face o scădere proporțională la fiecare pas. Rămâne de văzut cât de mult contează când actualizezi cantitatea.

## 8. Cum se mișcă un punct pe cerc și cât de mult poți avea încredere în tangentă

### 8.1. O roată îți dă două funcții

La robot, urmărește un semn pe o roată privită din lateral, cu centrul fix. Alege raza ca unitate de lungime. Pornește din punctul din dreapta și măsoară rotația în sens invers acelor de ceasornic. Lungimea arcului parcurs împărțită la rază este unghiul în **radiani**. Pe cercul de rază unu, numărul de radiani este chiar lungimea arcului.

Numim coordonata orizontală a semnului \(\cos x\), cosinus de \(x\), și coordonata verticală \(\sin x\), sinus de \(x\). Aici \(x\) este unghiul. Din triunghiul dreptunghic cu ipotenuza unu ai \(\cos^2x+\sin^2x=1\). La pornire coordonatele sunt \((1,0)\).

```svg
<svg viewBox="0 0 640 290" role="img" aria-label="Triunghiul înscris, sectorul de unghi h și triunghiul exterior">
<path class="fond" d="M100 240H340A240 240 0 0 0 292 96Z"/>
<path class="linie2" d="M100 240H340V60Z"/>
<path class="linie" d="M340 240A240 240 0 0 0 292 96Z"/>
<path class="ajutor punctat" d="M292 96V240"/>
<path class="ajutor" d="M162 240A62 62 0 0 0 149.6 202.8"/>
<circle class="plin" cx="292.0" cy="96" r="4"/>
<text class="centru" x="190" y="216">h</text>
<text class="centru" x="78" y="246">O</text>
<text class="centru" x="196" y="267">cos h</text>
<text class="centru mic" x="316" y="180">sin h</text>
<text class="centru" x="400" y="48">vârful exterior</text>
<text class="centru" x="435" y="160">sin h / cos h</text>
<text class="centru" x="340" y="267">(1, 0)</text>
<text class="centru" x="193" y="91">punct pe cerc</text>
<path class="ajutor" d="M255 86L284 94"/>
</svg>
```

Pentru o rotire mică pozitivă \(h\), compară trei suprafețe. Triunghiul din interior are baza unu și înălțimea \(\sin h\). Sectorul circular, felia dintre raze, are aria \(h/2\). Ca să vezi de ce, taie felia în evantaie tot mai înguste și unește capetele fiecărui arc. Triunghiurile au înălțimile tot mai aproape de rază, iar suma bazelor tinde la lungimea arcului. Folosim aici definiția lungimii curbei prin segmente și omitem demonstrația convergenței ariilor.

Prelungește raza oblică până întâlnește verticala prin punctul de pornire. Din asemănarea triunghiurilor, înălțimea exterioară este \(\sin h/\cos h\). Comparând ariile și înmulțind cu doi obții, pentru un unghi mai mic decât un sfert de tură,

\[
\sin h\le h\le\frac{\sin h}{\cos h},
\qquad
\cos h\le\frac{\sin h}h\le1.
\]

Când arcul se micșorează, distanța dreaptă dintre capete e cel mult lungimea arcului, deci punctul revine la \((1,0)\). Cele două margini tind la unu. La unghi negativ, sinusul și unghiul schimbă amândouă semnul. Mai ai nevoie de o limită. Înmulțește cu \(1+\cos h\) sus și jos și folosește relația din triunghi.

\[
\frac{\sin h}h\longrightarrow1,\qquad
\frac{\cos h-1}h
=-\frac{\sin h}h\frac{\sin h}{1+\cos h}\longrightarrow0.
\]

### 8.2. Cum muți rezultatul în orice punct al roții

Pornește acum de la unghiul \(x\). Direcția razei are coordonatele \((\cos x,\sin x)\). Direcția perpendiculară, obținută rotind un sfert de tură în sens pozitiv, are coordonatele \((-\sin x,\cos x)\). Ca să vezi schimbul de coordonate, rotește separat un pas spre dreapta și unul în sus. Primul devine un pas în sus, al doilea un pas spre stânga.

După încă un unghi \(h\), parcurgi \(\cos h\) pe direcția razei vechi și \(\sin h\) pe perpendiculară. Adună contribuțiile verticale, apoi pe cele orizontale.

\[
\sin(x+h)=\sin x\cos h+\cos x\sin h,
\]
\[
\cos(x+h)=\cos x\cos h-\sin x\sin h.
\]

Scade înălțimea veche și împarte la pas.

\[
\frac{\sin(x+h)-\sin x}{h}
=\sin x\frac{\cos h-1}{h}+\cos x\frac{\sin h}{h}
\longrightarrow\cos x.
\]

Pe orizontală obții \(\cos x\cdot0-\sin x\cdot1\). Acum ai ambele viteze pentru o rotație cu un radian pe unitatea de timp.

\[
\boxed{(\sin x)'=\cos x,\qquad(\cos x)'=-\sin x}.
\]

La plecare, viteza verticală este unu și cea orizontală zero. După un sfert de tură punctul se mișcă spre stânga și înălțimea sa are derivata zero. Dacă introduci unghiul în grade, lungimea arcului pe cercul unitate se schimbă cu alt factor pentru fiecare unitate de intrare. Regula lanțului cere și acel factor. Egalitățile simple de mai sus presupun radiani.

### 8.3. De la dreaptă la o curbă făcută pe măsură

Revino la film. La \(a=1\), tangenta prezice pentru pasul \(h=0{,}1\) poziția \(1+2\cdot0{,}1=1{,}2\). Ai măsurat \(1{,}21\). Știi chiar piesa lipsă, colțul de arie \(h^2\). Cum ai găsi o asemenea corecție pentru o funcție pe care nu o poți desface în paranteze?

Construiește o sumă de puteri ale pasului, numită **polinom**, cu aceleași valori și aceleași derivate în punctul de pornire ca funcția. Scrie \(P(h)=A+Bh+Ch^2\). La zero rămâne \(A\). Derivând o dată ai \(B+2Ch\), deci la zero rămâne \(B\). Derivând din nou ai \(2C\). Ca să potrivești toate cele trei informații alegi

\[
P(h)=f(a)+f'(a)h+\frac{f''(a)}2h^2.
\]

Pentru parabolă, \(f''=2\), așadar corecția este chiar \(h^2\). Pentru un termen de grad \(j\), după \(j\) derivări rămâne produsul \(j(j-1)\cdots1\), numit **factorial** și scris \(j!\). Alegem \(0!=1\). Puterile mai mici au dispărut deja, iar cele mai mari încă au un factor \(h\) și se anulează la zero. Așa ajungi la **formula Taylor** de grad \(n\).

\[
\boxed{f(a+h)=\sum_{j=0}^n\frac{f^{(j)}(a)}{j!}h^j+R_n}.
\]

Indicele între paranteze arată de câte ori derivezi, cu \(f^{(0)}=f\). Restul \(R_n\) este ce nu ai reușit să reproduci. Un polinom care se potrivește perfect într-un punct poate da greș departe de el. Îți trebuie un control asupra restului.

### 8.4. Cât poate lipsi

Dacă \(|f''|\le M\) pe tot drumul, panta se poate schimba cu cel mult \(Mu\) după un pas pozitiv \(u\), prin teorema valorii medii. Eroarea tangentei este suma acestor abateri ale pantei de la valoarea de pornire. Prin teorema fundamentală,

\[
|R_1|=\left|\int_0^h(f'(a+u)-f'(a))\,du\right|
\le\int_0^h Mu\,du=\frac{Mh^2}{2}.
\]

Pentru gradul următor aplici aceeași estimare derivatei și mai integrezi o dată. Din \(Mu^2/2\) obții \(Mh^3/6\). Repetând, dacă derivata de ordin \(n+1\) este continuă și are modulul cel mult \(M\) pe segment, rezultă \(|R_n|\le M|h|^{n+1}/(n+1)!\). Pentru mers înapoi folosești lungimea pozitivă a segmentului.

Încearcă la roată. În zero, sinusul are valoarea zero, derivata unu, derivata a doua zero și a treia minus unu. La \(h=0{,}1\) radiani, polinomul cubic dă \(0{,}1-0{,}1^3/6\approx0{,}09983333\). Derivata următoare e din nou sinusul, cu modul cel mult unu. Eroarea e cel mult \(0{,}1^4/24<0{,}00000417\). Ai putut garanta zecimale folosind doar cercul și puterile. La cafea vei folosi aceeași estimare ca să judeci o simulare.

## 9. Ce temperatură are cafeaua peste zece minute?

### 9.1. De la o observație la o regulă locală

Imaginează-ți că amesteci suficient cafeaua ca să-i poți atribui o singură temperatură \(T(t)\). De acum \(t\) se măsoară în minute. Presupunem că aerul rămâne la \(20\,^\circ\mathrm C\), că nu adaugi lapte și că ritmul pierderii de temperatură este proporțional cu diferența față de aer. Aceasta este [legea de răcire a lui Newton](https://clp.math.uky.edu/clp2/sec_sep_de.html), un model aproximativ. Pentru o cană concretă ar trebui să verifici ipotezele prin măsurători. Evaporarea, schimbarea curentului de aer sau o temperatură neuniformă pot schimba rezultatul.

Alegem din enunț coeficientul \(k=0{,}1\,\mathrm{min}^{-1}\) și temperatura inițială \(T(0)=90\,^\circ\mathrm C\). Valoarea lui \(k\) aparține exemplului. Semnul minus spune că atunci când cafeaua e mai caldă decât aerul, temperatura scade.

\[
\boxed{T'(t)=-k(T(t)-20),\qquad T(0)=90}.
\]

La început obții \(T'(0)=-0{,}1(90-20)=-7\,^\circ\mathrm C/\mathrm{min}\). La reperul \(55\), panta ar fi \(-0{,}1\cdot35=-3{,}5\). La \(20\) este zero. Dacă ai porni sub temperatura camerei, diferența ar fi negativă, iar minusul din față ar face panta pozitivă. Modelul descrie și încălzirea către temperatura camerei.

```text
    temperatura acum ──► diferența față de aer
            ▲                       │
            │                       ▼
      adaugi schimbarea ◄── ritmul de schimbare
```

Ai o ecuație de **ordinul întâi** fiindcă prima derivată este cea mai înaltă care apare. Necunoscuta este o funcție întreagă. O soluție trebuie să respecte regula în fiecare clipă și să treacă prin punctul de pornire. Dacă ai ține panta inițială zece minute, ai ajunge la \(90-7\cdot10=20\). Dar chiar după ce ai pierdut primul grad, diferența față de aer s-a micșorat. Trebuie să actualizezi panta.

### 9.2. Unde intră logaritmul

Scade reperul fix și numește excesul de temperatură \(D(t)=T(t)-20\). Derivata constantei este zero, deci \(D'=T'\). Obții

\[
D'=-kD,\qquad D(0)=70.
\]

Câtă vreme \(D>0\), împarte la \(D\). În stânga apare ritmul relativ. Exact pentru el ai construit rigla logaritmică. Folosește raportul cu valoarea inițială.

\[
\frac{d}{dt}\ln\frac{D(t)}{D(0)}
=\frac{D'(t)}{D(t)}=-k.
\]

Integrează de la zero până la \(t\). La început raportul e unu și logaritmul lui e zero. În dreapta aduni o înălțime constantă \(-k\) pe lățimea \(t\). Rezultă \(\ln(D(t)/D(0))=-kt\). Aplică exponențiala, înmulțește cu excesul inițial și pune temperatura camerei la loc.

\[
D(t)=70e^{-0{,}1t},\qquad
\boxed{T(t)=20+70e^{-0{,}1t}}.
\]

Exponentul e un număr fără unități, fiindcă minutele se reduc cu minutele din numitorul lui \(k\). La zero obții \(20+70e^0=90\). Derivând obții \(-7e^{-0{,}1t}\), exact \(-0{,}1\) ori excesul curent. Exponențiala e pozitivă pentru orice timp finit, deci soluția găsită rămâne deasupra aerului.

Împărțirea la \(D\) ar fi eliminat cazul \(D=0\). Cum verifici și cazul acesta, și faptul că nu există altă evoluție din aceeași stare? Înmulțește orice soluție cu \(e^{kt}\) și derivă produsul.

\[
(e^{kt}D)'=e^{kt}(kD+D')=0.
\]

Produsul trebuie să fie constant, egal cu valoarea de la început. Așadar orice soluție are forma \(D(0)e^{-kt}\), inclusiv când începi la temperatura camerei. Ai demonstrat și existența, prin verificare, și unicitatea, prin produsul constant.

### 9.3. Citește ceasul în ambele sensuri

La zece minute exponentul este \(-0{,}1\cdot10=-1\). Rămâne fracția \(1/e\) din diferența inițială. Valorile de mai jos sunt rotunjite după ce s-a făcut calculul.

| Minute | Temperatură în °C | Pantă în °C/min |
|---:|---:|---:|
| 0 | 90,000 | −7,000 |
| 5 | 62,457 | −4,246 |
| 10 | 45,752 | −2,575 |
| 15 | 35,619 | −1,562 |
| 20 | 29,473 | −0,947 |

Pentru întrebarea inversă, caută momentul când cafeaua are \(55\,^\circ\mathrm C\). Scazi douăzeci, împarți la șaptezeci și obții \(e^{-0{,}1t}=1/2\). Iei logaritmul și găsești

\[
-0{,}1t=-\ln2,\qquad \boxed{t=10\ln2\approx6{,}9315\ \mathrm{min}}.
\]

După încă același interval, factorul este din nou o jumătate, deci cafeaua ajunge la \(37{,}5\,^\circ\mathrm C\). Ai dat un sens temporal distanțelor egale de pe rigla logaritmică. Dacă ai înjumătăți temperatura citită direct, ai cere \(45\,^\circ\mathrm C\) la prima oprire. Ai înjumătățit și reperul camerei, deși el stă pe loc.

## 10. Cum simulezi răcirea când ai doar regula pentru pantă

### 10.1. Urmezi tangenta până la următoarea citire

Închipuie-ți că ai primit doar o instrucțiune care, pentru timpul și temperatura pe care i le dai, întoarce ritmul de răcire. Ai putea primi chiar o listă de pante măsurate, fără vreo formulă simplă de integrat. Cum ai desena curba numai cu instrucțiunea aceasta și cu valoarea de pornire?

Așază rigla în primul punct cu panta indicată. Mergi pe dreaptă timp de \(h\) minute. La capăt, citește din nou panta folosind temperatura la care ai ajuns și mută rigla. Acesta e mecanismul **metodei lui Euler** în varianta explicită. „Explicită” înseamnă că toate informațiile de care ai nevoie pentru următorul punct sunt deja disponibile.

Dacă \(y'=F(t,y)\), litera \(F\) reprezintă acum regula care dă panta. Indicele \(j\) numără pașii. Din ecuația tangentei rezultă

\[
\boxed{t_{j+1}=t_j+h,\qquad y_{j+1}=y_j+hF(t_j,y_j)}.
\]

Pentru cafea alegi inițial \(h=5\) minute. Pornești cu panta minus șapte. În cinci minute cobori pe tangentă cu treizeci și cinci de grade. Recalculezi panta la noua valoare.

\[
T_1=90+5(-7)=55,\qquad
T_2=55+5[-0{,}1(55-20)]=37{,}5.
\]

```svg
<svg viewBox="0 0 640 310" role="img" aria-label="Răcirea exactă și cele două segmente Euler de câte cinci minute">
<path class="ajutor" d="M70 32V260H600"/>
<text class="centru" x="72" y="18">T (°C)</text>
<text class="centru" x="46" y="55">90</text>
<text class="centru" x="46" y="265">20</text>
<text class="centru" x="70" y="286">0</text>
<text class="centru" x="270" y="286">5</text>
<text class="centru" x="470" y="286">10</text>
<text class="centru" x="560" y="286">minute</text>
<path class="ajutor punctat" d="M270 155V260M470 182.75V260"/>
<path class="linie" d="M70 50.00L80 55.18L90 60.24L100 65.17L110 69.98L120 74.68L130 79.25L140 83.71L150 88.07L160 92.31L170 96.45L180 100.49L190 104.43L200 108.27L210 112.02L220 115.67L230 119.23L240 122.71L250 126.10L260 129.40L270 132.63L280 135.77L290 138.84L300 141.83L310 144.75L320 147.60L330 150.37L340 153.08L350 155.72L360 158.29L370 160.80L380 163.25L390 165.64L400 167.97L410 170.24L420 172.46L430 174.62L440 176.73L450 178.78L460 180.79L470 182.75"/>
<path class="linie2" d="M70 50.00L270 155.00L470 207.50"/>
<circle class="plin2" cx="70" cy="50" r="4"/>
<circle class="plin2" cx="270" cy="155" r="4"/>
<circle class="plin2" cx="470" cy="207.5" r="4"/>
<text class="centru" x="552" y="181">exact 45,752</text>
<text class="centru" x="552" y="215">Euler 37,5</text>
</svg>
```

Pornește cu pasul de \(5\) minute, compară temperaturile la minutul \(10\), apoi înjumătățește pasul și urmărește cum se apropie segmentele de soluția exactă.

[[DEMO:euler]]

Valorile obținute sunt chiar reperele de înjumătățire. Metoda le atinge prea devreme. Prima înjumătățire adevărată din model cere \(6{,}9315\) minute, iar simularea i-a dat doar cinci. Pe parcursul fiecărui pas, tangenta păstrează răcirea rapidă de la început. Curba exactă își îndulcește panta imediat.

### 10.2. Cât pierzi într-un pas și cât pierzi pe tot drumul

Scade temperatura aerului din formula numerică. Dacă \(D_j=T_j-20\), obții

\[
D_{j+1}=D_j-khD_j=(1-kh)D_j,\qquad
D_j=70(1-kh)^j.
\]

Repetarea înmulțirii explică ultima putere. Pentru \(h=2{,}5\), factorul e \(1-0{,}25=0{,}75\). Ai patru pași până la zece minute, deci \(20+70\cdot0{,}75^4=42{,}1484375\). Compară la același timp final. Ultima coloană conține modulul diferenței față de soluția exactă, calculat înainte de rotunjire.

| Pas în minute | Pași până la minutul 10 | Euler în °C | Eroare în °C |
|---:|---:|---:|---:|
| 5 | 2 | 37,5000 | 8,2516 |
| 2,5 | 4 | 42,1484 | 3,6031 |
| 1 | 10 | 44,4075 | 1,3441 |
| 0,5 | 20 | 45,0940 | 0,6575 |

De ce pare că la pași mici înjumătățirea pasului înjumătățește eroarea? Din Taylor, dacă pleci exact de pe curbă, eroarea într-un singur pas este cel mult \(Mh^2/2\), unde \(M\) mărginește modulul derivatei a doua. La cafea, încă o derivare dă \(T''(t)=0{,}7e^{-0{,}1t}\), deci pentru timp pozitiv poți lua \(M=0{,}7\). La primul pas de cinci minute ai o limită de \(0{,}7\cdot25/2=8{,}75\) grade. Diferența efectivă e \(62{,}457\ldots-55\approx7{,}457\) grade.

La pasul următor duci cu tine și eroarea veche. Două temperaturi diferite, trecute prin același pas Euler, ajung să difere cu factorul \(1-kh\) ori diferența de pornire. Pentru \(0<kh\le1\), acest factor e între zero și unu. Deci eroarea moștenită nu crește. În cel mai rău caz aduni toate limitele erorilor locale. Până la timpul fix \(b\), cu \(b/h\) întreg, rezultă

\[
|\text{eroare totală}|\le\frac bh\frac{Mh^2}{2}=\frac{bM}{2}h.
\]

Un factor \(h\) s-a dus fiindcă ai mai mulți pași. Spunem că Euler are eroare globală de ordinul întâi. Pentru alte ecuații, o diferență veche se poate amplifica. Dacă panta se schimbă cu cel mult \(L\) ori schimbarea stării, factorul pe pas e cel mult \(1+Lh\) prin inegalitatea triunghiului. După \(b/h\) pași, produsul e cel mult \(e^{Lb}\), fiindcă \(1+z\le e^z\) pentru \(z\ge0\), cum vezi integrând \(e^z\ge1\). Pe un timp fix rămâne astfel o limită proporțională cu \(h\), posibil cu un coeficient foarte mare. Am presupus că aceste margini sunt valabile în toată regiunea vizitată.

### 10.3. Când simulatorul inventează o oscilație

Încearcă mental \(h=10\). Factorul devine zero și simulatorul declară cafeaua la temperatura camerei după un singur pas. La \(h=15\), factorul este \(-0{,}5\). Excesul trece de la \(70\) la \(-35\), deci temperatura calculată e \(20-35=-15\,^\circ\mathrm C\). La pasul următor revine peste temperatura aerului. Formula exactă nu trece niciodată prin acel reper.

La \(h=20\), factorul este \(-1\), iar eroarea dintre două porniri apropiate nu se mai stinge. Pentru un pas și mai mare, modulul factorului depășește unu. Oscilațiile cresc. Pentru ca diferența față de cameră să se stingă numeric trebuie să ai \(|1-kh|<1\), adică \(0<h<2/k\). Pentru apropiere fără schimbarea semnului ai condiția mai strictă \(0<h\le1/k\). Chiar și un calcul care se liniștește poate fi foarte imprecis.

## 11. Ce se descarcă și ce se întoarce din drum

### 11.1. Aceeași curbă într-un circuit

Un condensator separă sarcini electrice pe două armături. Tensiunea \(V\) măsoară diferența de energie electrică pe unitatea de sarcină între borne. În modelul ideal, sarcina cu semn \(Q\) de pe armătura aleasă este \(Q=CV\), unde capacitatea \(C\) îți spune câtă sarcină revine unei unități de tensiune. Găsești mecanismul fizic în [Electricitate, magnetism și lumină](electricitate.html).

Deconectează sursa în desen și lasă între borne o rezistență \(R\). În [modelul circuitului de descărcare](https://web.mit.edu/6.003/F09/www/handouts/chap1.pdf), curentul \(I\), adică sarcina care trece în unitatea de timp, este \(V/R\) în sensul ales spre exteriorul armăturii pozitive. Ce iese de pe armătură se scade din sarcina ei. De aici semnul care decide evoluția.

\[
Q'=-I,\qquad CV'=-\frac VR,\qquad V'=-\frac1{RC}V.
\]

Capacitatea a ieșit în fața derivatei fiindcă o presupunem constantă. Compară cu \(D'=-kD\). În locul diferenței de temperatură ai tensiunea, iar în locul lui \(k\) ai \(1/(RC)\). Produsul \(\tau=RC\), citit „tau”, are unitate de timp și se numește **constantă de timp**.

\[
\boxed{V(t)=V(0)e^{-t/\tau}}.
\]

Dacă exprimi timpul în propriile constante de timp, curbele coincid. La \(t=\tau\), atât tensiunea împărțită la tensiunea inițială, cât și excesul termic împărțit la excesul inițial sunt \(e^{-1}\approx0{,}367879\). Pentru cafea \(\tau=1/k=10\) minute, iar \(70\cdot0{,}367879\ldots\approx25{,}752\) grade peste aer. Ai transferat calculul fără să presupui că un circuit are durata de răcire a unei căni.

### 11.2. De ce un arc trece prin poziția de echilibru

Prinde acum de un arc un cărucior care se mișcă pe o singură direcție. Pune zero acolo unde arcul nu trage. În [modelul ideal fără frecare](https://math.mit.edu/~djk/calculus_beginners/chapter17/section02.html), forța de revenire este \(-Kx\), unde \(x\) este deplasarea cu semn și \(K>0\) măsoară rigiditatea. Forța totală este masa \(m\) ori accelerația \(x''\). Rezultă

\[
mx''=-Kx,\qquad x''=-\omega^2x,\qquad \omega=\sqrt{K/m}.
\]

Litera \(\omega\), omega, va măsura cât de repede înaintează unghiul unei rotații pe care o proiectăm pe o axă. Uită-te întâi la ecuație. Când treci prin zero, accelerația e zero. Viteza poate fi mare. La cafea, în schimb, când diferența e zero, chiar prima derivată este zero. Schimbarea ordinului derivatei schimbă radical filmul.

```text
  capăt stâng          echilibru           capăt drept
       ●──────────────────●──────────────────●
       ▼                  ▼                  ▼
  viteză zero       viteză maximă       viteză zero
  trage spre →       în modul           ← trage spre
```

De ce ajută cercul? Derivează de două ori \(\cos(\omega t)\). Prima dată obții \(-\omega\sin(\omega t)\), a doua oară \(-\omega^2\cos(\omega t)\). Și sinusul face același lucru după două derivări. Orice sumă a lor înmulțite cu constante respectă ecuația. Dacă \(x_0\) este poziția inițială și \(v_0\) viteza inițială, alege

\[
\boxed{x(t)=x_0\cos(\omega t)+\frac{v_0}{\omega}\sin(\omega t)}.
\]

La zero, cosinusul păstrează primul coeficient. După derivare și evaluare la zero, rămâne al doilea coeficient înmulțit cu \(\omega\), adică \(v_0\). Ca probă, ia poziția și viteza mașinii la prima secundă drept stare inițială a căruciorului, \(x_0=1\) metru și \(v_0=2\) metri pe secundă. Alegem \(K/m=1\,\mathrm{s^{-2}}\). Atunci \(x(t)=\cos t+2\sin t\) în metri. La un sfert de tură al unghiului auxiliar ai \(x=0+2=2\) metri și \(v=-1+0=-1\,\mathrm{m/s}\). Căruciorul se întoarce deja.

Poți verifica dacă ai prins toate soluțiile. Pentru diferența \(w\) dintre două soluții cu aceeași pornire ai \(w''+\omega^2w=0\). Derivata lui \(w'^2+\omega^2w^2\) este \(2w'(w''+\omega^2w)=0\). Suma de pătrate pornește de la zero și rămâne zero. Deci \(w=0\) peste tot. Ai folosit din nou o cantitate care se păstrează.

### 11.3. O capcană când simulezi două mărimi odată

Scrie ecuația ca două reguli de ordinul întâi, \(x'=v\) și \(v'=-\omega^2x\). Euler explicit citește ambele valori vechi înainte să scrie vreuna nouă. La \(\omega=1\) și \(h=0{,}1\) secunde găsești

\[
x_1=1+0{,}1\cdot2=1{,}2,\qquad
v_1=2-0{,}1\cdot1=1{,}9.
\]

Cantitatea \(v^2+\omega^2x^2\) ar trebui să rămână constantă prin același calcul ca mai sus. În unitățile alese pornește de la \(4+1=5\) și ajunge la \(1{,}9^2+1{,}2^2=5{,}05\). Desfă pătratele din \((v-h\omega^2x)^2+\omega^2(x+hv)^2\). Termenii amestecați se anulează, iar suma veche se înmulțește cu \(1+h^2\omega^2\). Orice pas pozitiv o mărește. Un pas mai mic încetinește efectul. Pentru o simulare lungă ai un motiv concret să alegi o metodă care păstrează mai bine oscilația.

## 12. Cum alegi direcția când robotul se poate mișca în plan

### 12.1. Două tăieturi prin același deal

Până aici ai schimbat o singură intrare. Acum pune ținta în originea unei podele și notează cu \(x\) și \(y\) abaterile robotului pe două axe perpendiculare. Vrei un singur număr care crește când te îndepărtezi de țintă. Prin teorema lui Pitagora, pătratul distanței este

\[
J(x,y)=x^2+y^2.
\]

Ai prelungit parabola în toate direcțiile. Dacă ai ridica deasupra fiecărui loc un băț cu lungimea numerică \(J\), vârfurile ar desena un bol. Pune robotul în \((1,2)\), în metri. Valoarea este \(1^2+2^2=5\) metri pătrați. Dacă te deplasezi doar pe orizontală, tai bolul cu un plan vertical. Pe secțiune găsești parabola \(x^2+4\).

Derivata obținută schimbând doar o intrare și ținând restul fixe se numește **derivată parțială**. Semnul \(\partial\) îți atrage atenția asupra alegerii.

\[
\frac{\partial J}{\partial x}
=\lim_{h\to0}\frac{(x+h)^2+y^2-x^2-y^2}{h}=2x,
\qquad \frac{\partial J}{\partial y}=2y.
\]

La punctul ales obții \(2\) și \(4\). Verifică prin pași de \(0{,}1\) metri. Pe prima axă ajungi la \(1{,}21+4=5{,}21\). Pe a doua ajungi la \(1+2{,}1^2=5{,}41\). Împărțind creșterile la pas obții \(2{,}1\) și \(4{,}1\). Recunoști în amândouă colțul de pătrat care dispare la limită.

### 12.2. Ce săgeată alegi

O pereche de componente care îți spune cât mergi pe fiecare axă se numește **vector**. Pune derivatele parțiale într-un vector. El se cheamă **gradient** și se scrie \(\nabla J\), citit „nabla J”. De ce să le pui împreună? Desfă exact schimbarea la un pas simultan \((p,q)\).

\[
J(x+p,y+q)-J(x,y)=2xp+2yq+p^2+q^2.
\]

Prima parte se obține înmulțind componentele corespunzătoare ale vectorilor \((2x,2y)\) și \((p,q)\), apoi adunând. Această operație se numește **produs scalar** și se notează cu un punct. A doua parte este lungimea pasului la pătrat. Pentru pași mici, prima parte dă aproximarea printr-un plan, așa cum tangenta dădea aproximarea printr-o dreaptă.

\[
\boxed{\nabla J=(2x,2y),\qquad \Delta J\approx\nabla J\cdot(p,q)}.
\]

La lungime fixă a pasului, produsul scalar e maxim când mergi în direcția gradientului. Ca să vezi de ce, întoarce axele astfel încât prima să arate de-a lungul gradientului. Produsul devine lungimea gradientului ori proiecția pasului pe acea axă. Proiecția e cel mult lungimea pasului. Poți verifica fără să rotești nimic, din identitatea

\[
(A^2+B^2)(p^2+q^2)-(Ap+Bq)^2=(Aq-Bp)^2\ge0.
\]

Aici \(A,B\) sunt componentele gradientului. Egalitatea apare pentru vectori paraleli. În sens opus ai cea mai rapidă scădere la scară locală. Perpendicular pe gradient, contribuția de ordinul întâi este zero. În bolul nostru, cercurile centrate în origine unesc puncte de aceeași înălțime, iar gradientul arată radial în afară.

La \((1,2)\) alege ca deplasare \(-0{,}1\nabla J=(-0{,}2,-0{,}4)\). Ajungi în \((0{,}8,1{,}6)\). Predicția liniară dă \(5-0{,}4-1{,}6=3\). Valoarea exactă este \(0{,}64+2{,}56=3{,}2\). Diferența \(0{,}2\) este chiar \(0{,}2^2+0{,}4^2\). Dacă ai folosi factorul unu în loc de o zecime, ai sări în \((-1,-2)\), la aceeași distanță de țintă. O direcție bună nu te scutește de alegerea lungimii pasului.

Pentru o suprafață generală, faptul că există două pante pe axe nu garantează singur că planul aproximează bine toate direcțiile. Este suficient ca derivatele parțiale să existe și să fie continue în apropiere. Ideea este să desfaci deplasarea în doi pași pe axe și să aplici fiecăruia teorema valorii medii. Continuitatea permite înlocuirea pantelor intermediare cu cele de la pornire, cu o eroare care devine neglijabilă față de lungimea pasului.

### 12.3. Ce se întâmplă dacă aduni pe toată podeaua

În loc să alegi o direcție, întreabă cât de mare e în medie pătratul distanței dacă fiecare bucată de podea cu aceeași arie are aceeași șansă să conțină robotul. Alege pătratul \(0\le x\le3\), \(0\le y\le3\). Împarte podeaua în dale de laturi \(\Delta x,\Delta y\). Pe fiecare dală ridică o coloană de înălțime numerică \(J\). Aduni \(J\Delta x\Delta y\), apoi faci ambele laturi tot mai mici. Limita este o **integrală dublă**.

Pentru suprafața continuă de aici poți grupa coloanele pe rânduri. Mai întâi aduni după \(x\), ținând \(y\) fix. Recunoști aria de nouă unități de sub parabola din film. Partea \(y^2\) este o înălțime constantă pe lățimea trei.

\[
\int_0^3(x^2+y^2)\,dx=9+3y^2,
\quad
\int_0^3(9+3y^2)\,dy=27+3\cdot9=54.
\]

Împarte la aria podelei, \(3\cdot3=9\), și obții media \(54/9=6\,\mathrm{m^2}\). Suma înainte de împărțire se măsoară în metri la puterea a patra. Imaginea coloanelor te ajută la geometrie, dar înălțimea lor reprezenta aici o distanță la pătrat. Într-un volum ai mai pune o lățime \(\Delta z\) și ai obține o integrală triplă. Același principiu al adunării locale se numește, în general, integrare multiplă.

## 13. Ce comandă dai robotului la următoarea citire

### 13.1. Trei întrebări despre aceeași eroare

Așază robotul pe traseul drept de la semafor. Presupune că ai înregistrat aceeași poziție \(s(t)=t^2\) în metri, cu timpul din nou în secunde. Vrei să înțelegi ce comandă ar fi calculat un program care încearcă să țină robotul la semnul final de nouă metri. Redăm o înregistrare. Ca să prezici ce mișcare ar produce efectiv comanda, ar trebui să cunoști și felul în care robotul răspunde la ea.

Notează poziția cerută cu \(r(t)\) și diferența dintre cerere și poziția măsurată cu \(\varepsilon(t)=r(t)-s(t)\). Acum epsilon reprezintă eroarea de poziție cu semn. Înainte de țintă e pozitivă, după țintă devine negativă. Un [regulator PID](https://wonjongkim.tamu.edu/MEEN364/PIDTutorial.pdf) combină trei informații despre ea.

```text
  țintă ──► diferență ──┬──► P  eroarea de acum ───────┐
                ▲       ├──► I  eroarea acumulată ─────┤
                │       ╰──► D  ritmul schimbării ─────┤
                │                                      ▼
          poziție citită ◄──── robot ◄────────────── comandă
```

Partea **proporțională** P răspunde la întrebarea „cât mai am?”. Dacă dublezi eroarea, dublezi contribuția ei. Partea **integrală** I ține minte cât de mult și cât de mult timp ai rămas în urmă. O abatere mică, dar persistentă poate astfel să strângă o corecție importantă. Partea **derivativă** D întreabă „cât de repede se schimbă eroarea?”. Pentru o țintă fixă, dacă te apropii repede dinspre poziții mai mici, derivata erorii este negativă și poate reduce comanda înainte să treci de țintă.

Înmulțești fiecare răspuns cu un coeficient pentru a-l transforma în aceeași unitate de comandă, apoi aduni. Pentru memorie inițială zero, formula continuă este

\[
\boxed{u(t)=K_P\varepsilon(t)+K_I\int_0^t\varepsilon(q)\,dq
+K_D\varepsilon'(t)}.
\]

Dacă \(u\) e un număr fără unități, \(K_P\) se exprimă în invers de metru, \(K_I\) în invers de metru ori secundă, adică \(1/(\mathrm m\cdot\mathrm s)\), iar \(K_D\) în secunde pe metru. Fără aceste conversii ai încerca să aduni metri, metri ori secunde și metri pe secundă.

### 13.2. Ce arată înregistrarea la secunda întâi

Pentru \(r=9\) obții \(\varepsilon(t)=9-t^2\). La prima secundă eroarea este \(9-1=8\) metri. Derivata este \(-2t\), deci acum \(-2\,\mathrm{m/s}\). Memoria regulatorului este aria dintre linia țintei și parabolă.

\[
\int_0^1(9-q^2)\,dq
=\left[9q-\frac{q^3}3\right]_0^1
=9-\frac13=\frac{26}3\,\mathrm{m\,s}.
\]

Alegem doar pentru aritmetică \(K_P=0{,}1\), \(K_I=0{,}03\), \(K_D=0{,}05\) în unitățile de mai sus. Sunt coeficienți inventați pentru înregistrare. Înlocuiește fără să rotunjești integrala.

\[
u(1)=0{,}1\cdot8+0{,}03\cdot\frac{26}3+0{,}05(-2)
=0{,}8+0{,}26-0{,}1=\boxed{0{,}96}.
\]

La ultima secundă a filmului ai ajuns chiar pe țintă. P dă zero, dar I a acumulat \(9\cdot3-9=18\,\mathrm{m\,s}\), iar D vede \(-6\,\mathrm{m/s}\). Comanda devine \(0+0{,}54-0{,}30=0{,}24\). Poziția corectă într-o fotografie poate ascunde și viteză, și o memorie nenulă. Ai revenit la problema din prima fotografie, acum cu o consecință pentru motor.

### 13.3. Ce poți calcula între două citiri reale

Programul primește valori separate. La momentul \(t_j\) cunoști eroarea curentă și pe cea precedentă. Notează durata dintre citiri cu \(h_j=t_j-t_{j-1}>0\). Pentru memorie, adaugă dreptunghiul de la stânga. Pentru derivată, folosește secanta spre trecut.

\[
I_j=I_{j-1}+h_j\varepsilon_{j-1},\qquad
D_j=\frac{\varepsilon_j-\varepsilon_{j-1}}{h_j}.
\]

La un pas de o jumătate de secundă, erorile la început, la jumătate și la prima secundă sunt \(9\), \(8{,}75\) și \(8\). Rezultă \(I_2=0{,}5(9+8{,}75)=8{,}875\), iar \(D_2=(8-8{,}75)/0{,}5=-1{,}5\). Comanda aproximativă devine \(0{,}8+0{,}26625-0{,}075=0{,}99125\). Diferența față de \(0{,}96\) are acum două cauze pe care le poți arăta pe desen, treptele și secanta.

Ai putea crede că e suficient să micșorezi mereu pasul. Presupune însă că ultima poziție citită e prea mare cu \(0{,}01\) metri, iar precedenta e exactă. În derivata erorii apare o abatere de \(-0{,}01/h_j\). La \(0{,}1\) secunde asta înseamnă \(-0{,}1\,\mathrm{m/s}\), la \(0{,}01\) secunde înseamnă \(-1\,\mathrm{m/s}\). De aici motivul de a netezi citirile, de exemplu făcând media mai multor estimări. Plătești prin faptul că folosești și informație mai veche.

Mai există o limită simplă. Imaginează-ți că motorul acceptă comenzi doar între \(-1\) și \(1\). Dacă suma cere mai mult de unu, primește tot unu. Dacă în acest timp continui să acumulezi o eroare pozitivă, la apropierea de țintă ai de descărcat o memorie mare. O soluție simplificată este să oprești acumularea când comanda e deja la limită și noua contribuție ar împinge-o mai departe în același sens. Lasă însă memoria să scadă când eroarea își schimbă semnul. Alegerea coeficienților, a filtrării și a limitelor cere un model al mecanismului și probe pe el. Calculele de aici verifică formula pe film.

## 14. Filmul întreg, de la măsurare la predicție

### 14.1. Refă experimentul fără să sari o verigă

Oprește din nou mașina pe ecran la prima secundă. Citești un metru. Deschizi cadrul de la secunda a doua și citești patru metri. Între ele, viteza medie e trei metri pe secundă. Apropii al doilea cadru până când formula pantei, \(2+h\), îți garantează orice precizie ai cerut. Viteza instantanee e doi metri pe secundă. Repeți în orice punct și găsești \(2t\). Panta acestei drepte îți dă accelerația constantă doi.

Acoperă acum pozițiile. Adună vitezele pe toată durata filmului. Triunghiul de sub dreapta are baza trei și înălțimea șase, deci aria \(3\cdot6/2=9\) metri. Adaugă poziția de pornire și regăsești semnul final. Pentru regulator ai nevoie și de aria de sub poziție. Dreptunghiurile din stânga îți dădeau \(6{,}875\) la prima încercare. Cu primitiva \(x^3/3\) a lui \(x^2\) obții exact nouă metri ori secunde. Scazi din dreptunghiul țintei și ai memoria finală.

La cafea, în schimb, nu ai început cu filmul. Ai primit instrucțiunea de calcul al pantei. Ai scăzut temperatura camerei, ai transformat ritmul relativ constant într-o dreaptă cu ajutorul logaritmului și ai revenit prin exponențială. Apoi ai pus alături o reconstrucție din segmente drepte. Diferența dintre cele două îți spune cât a costat faptul că ai recalculat panta doar din cinci în cinci minute.

```text
  FILM      s = t² ──► v = 2t ──► accelerație = 2
               ▲          │
               ╰──────────╯  de la 0 la 3 s aduni 9 m

  ROBOT     țintă 9 m ──► eroare 9 − t²
                                │
             la 1 s             ▼
             P = 0,80  +  I = 0,26  +  D = −0,10  ──► 0,96

  CAFEA     90 °C − 20 °C ──► exces 70 °C ──► pantă −7 °C/min
                                │
             la 10 min          ├── exact  20 + 70/e ≈ 45,752 °C
                                ╰── Euler  90 → 55 → 37,5 °C
```

### 14.2. Formulele pe care le poți reconstrui

În tabel, literele \(u,v,f\) reprezintă funcții acolo unde apar derivate, iar \(c\) este constantă. Citește coloana din dreapta înainte să înlocuiești numerele.

| Ce cauți | Formula | Ce verifici |
|---|---|---|
| Panta între puncte | \(m_h=(f(a+h)-f(a))/h\) | \(h\ne0\) |
| Derivata | \(f'(a)=\lim_{h\to0}m_h\) | Aceeași limită finită din ambele părți în interior |
| Tangenta | \(y=f(a)+f'(a)(x-a)\) | Punctul și panta sunt luate în același loc |
| Mișcarea | \(v=s',\ a_{\rm mișcare}=v'\) | Unitățile de timp și sensul axei |
| Sumă și produs | \((cu+v)'=cu'+v',\ (uv)'=u'v+uv'\) | Păstrezi ambii termeni ai produsului |
| Compunere | \((f(u))'=f'(u)u'\) | Incluzi panta funcției interioare |
| Puteri | \((x^r)'=rx^{r-1}\) | Pentru orice \(r\) real lucrezi la \(x>0\) |
| Panta medie | \(f'(c)=(f(b)-f(a))/(b-a)\) | Continuitate pe interval și derivabilitate în interior |
| Extreme | \(f'(c)=0\) la un extrem interior derivabil | Compari și colțurile și capetele |
| Sume Riemann | \(\int_a^b f=\lim\sum_i f(\xi_i)\Delta x_i\) | Lățimea maximă tinde la zero |
| Acumulare | \(A(x)=\int_a^x f(u)\,du,\ A'=f\) | Continuitatea lui \(f\) |
| Integrală definită | \(\int_a^b f(x)\,dx=F(b)-F(a)\) | \(F'=f\) și \(f\) continuă |
| Primitive | \(\int x^r\,dx=x^{r+1}/(r+1)+C\) | \(r\ne-1\), pe domeniul admis |
| Logaritm | \(\ln x=\int_1^x du/u,\ (\ln x)'=1/x\) | \(x>0\) |
| Exponențială | \(\ln e=1,\ (e^{ct})'=ce^{ct}\) | Exponent fără unitate |
| Rotație | \((\sin x)'=\cos x,\ (\cos x)'=-\sin x\) | Unghi în radiani |
| Taylor | \(P_n(h)=\sum_{j=0}^n f^{(j)}(a)h^j/j!\) | Restul în modul e cel mult \(M\lvert h\rvert^{n+1}/(n+1)!\) |
| Răcire | \(T=T_a+(T_0-T_a)e^{-kt}\) | Aer la temperatură fixă \(T_a\) |
| Descărcare | \(V=V_0e^{-t/(RC)}\) | Circuit ideal fără sursă |
| Oscilator | \(x''=-\omega^2x,\ \omega^2=K/m\) | Poziție și viteză inițiale, fără frecare |
| Euler | \(y_{j+1}=y_j+hF(t_j,y_j)\) | Verifici pasul și eroarea la timp fix |
| Gradient | \(\nabla J=(\partial_xJ,\partial_yJ)\) | Cealaltă coordonată rămâne fixă la fiecare derivare |
| Integrală dublă | \(\iint J\,dx\,dy=\lim\sum J\Delta x\Delta y\) | Micșorezi ambele dimensiuni ale dalelor |
| PID | \(u=K_P\varepsilon+K_I\int_0^t\varepsilon(q)\,dq+K_D\varepsilon'\) | Memoria inițială, pasul și limitele comenzii |

### 14.3. Ce să-i arăți cuiva care vede doar o fotografie

Imaginează-ți că umpli o sticlă la robinet. O dungă pe sticlă îți spune câtă apă ai acum. Ca să afli debitul, cronometrezi cât durează să treci între două dungi de volum cunoscut și tot apropii dungile în gând. Asta faci când derivezi. Dacă ai înregistrat debitul, aduni cât a curs în fiecare bucățică de timp și pui la loc apa care era deja în sticlă. Asta faci când integrezi.

Acum imaginează-ți că robinetul se închide treptat în funcție de câtă apă mai lipsește până la semn. Ca să afli debitul, trebuie să știi cât ai strâns. Ca să afli cât ai strâns, trebuie să urmărești debitul. O ecuație diferențială scrie tocmai această legătură. Prima dungă îți spune de unde să începi.
