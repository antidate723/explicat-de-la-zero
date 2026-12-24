# Fizica nucleară. De unde vine energia dintr-o pastilă de uraniu?

## 1. Ce ai vedea pe cântar?

Ai în față fotografia unei pastile de combustibil pentru o centrală nucleară. E un cilindru de ceramică, atât de mic încât l-ai putea ascunde în spatele vârfului unui deget. Pe ecranul din camera de comandă vezi cum crește cantitatea de energie electrică livrată în rețea. Între fotografie și contor sunt niște conducte, o turbină și un generator. Poți urmări cu degetul drumul aburului. Dar cine încălzește apa?

**Cum poate o pastilă atât de mică să dea atâta energie și ce anume ai găsi schimbat dacă ai putea cântări toate piesele înainte și după?**

Imaginează-ți pentru început o cutie perfect închisă. Înăuntru ai un arc comprimat, prins cu un zăvor. Eliberezi zăvorul. Arcul împinge un cărucior, căruciorul frânează, roțile se încălzesc. Ai mutat energia dintr-un loc în altul. Dacă pereții păstrează înăuntru toată căldura, cutia întreagă cântărește la fel. Las-o acum să se răcească. Un cântar suficient de sensibil ar arăta că masa ei a scăzut.

În pastilă se schimbă felul în care sunt legate între ele piesele din centrul atomului. Centrul acesta se numește **nucleu**. Când piesele ajung într-o alcătuire cu energie mai mică, diferența poate pune în mișcare materia din jur. Avem de urmărit două drumuri ale aceleiași energii.

```text
  Nuclee grele și particule care le lovesc
                    │
                    ▼
  Nuclee mai mici, particule libere și lumină
                    │
        ╭───────────┴─────────────╮
        ▼                         ▼
  Mișcare imediată          Energie rămasă în nuclee
        │                         │
        │                   Transformări ulterioare
        ▼                         ▼
  Încălzire acum            Încălzire și după oprire
        │                         │
        ╰───────────┬─────────────╯
                    ▼
          Apă ──► abur ──► turbină ──► generator
```

Pe primul drum vei calcula ce ar putea indica un contor electric. Pe al doilea vei descoperi de ce, chiar după ce ai oprit mecanismul care sparge nucleele, trebuie să mai scoți căldură din combustibil.

### 1.1. Ce intră în socoteală

Într-o [centrală cu apă ușoară](https://www.energy.gov/ne/articles/nuclear-101-how-does-nuclear-reactor-work), pastilele ceramice sunt închise în tuburi. Combustibilul obișnuit conține uraniu legat chimic de oxigen. Alege pentru exercițiu o pastilă în care **uraniul singur** cântărește \(6\) grame. Dacă ai cântări ceramica, ai găsi în plus masa oxigenului. Alegem noi cantitatea ca să avem o problemă bine definită.

În uraniu există mai multe feluri de nuclee. Alegem un amestec în care partea pe care o vom urmări, uraniul-235, reprezintă \(4\%\) din masa uraniului. Asta înseamnă că din fiecare sută de părți egale de masă îi revin patru. Înmulțești masa totală cu fracția corespunzătoare.

\[
m_{235}=6\,\mathrm g\cdot\frac{4}{100}=\boxed{0{,}24\,\mathrm g}.
\]

Scrie rezultatul într-un colț al tablei. Ca să treci de la grame la energie, îți lipsesc două informații. Câte nuclee încap în acele grame? Câtă energie eliberează transformarea unuia? Ne va ajuta să începem cu o bucată de fier, fiindcă în fier piesele pe care le căutăm sunt legate deosebit de bine.

## 2. Câte piese încap în centru?

Ia un atom de fier. În jurul centrului se află electroni, particule cu sarcină electrică negativă. Sarcina este proprietatea prin care particulele se atrag sau se resping electric. Semnele opuse se atrag, cele de același fel se resping. Electronii ocupă regiuni în care îi poți găsi cu anumite probabilități. În [Atomul și legăturile chimice](atomi.html) poți urmări cum se schimbă aceste regiuni când apropii doi atomi.

În centru găsești **protoni**, fiecare cu o sarcină pozitivă egală în mărime cu cea a electronului, și **neutroni**, fără sarcină electrică totală. Le spunem împreună **nucleoni**. Un atom neutru are tot atâția electroni câți protoni. Dacă pierde un electron, rămâne cu o sarcină pozitivă în plus și îl numești ion.

```svg
<svg viewBox="0 0 640 242" role="img" aria-label="Atom schematic și un nucleu mărit separat, cu protoni și neutroni">
<circle class="plin3" cx="135" cy="112" r="87"/>
<circle class="linie" cx="135" cy="112" r="7"/>
<path class="ajutor punctat" d="M142 105 L378 40 M142 119 L378 184"/>
<circle class="linie" cx="442" cy="112" r="86"/>
<circle class="plin" cx="422" cy="91" r="19"/><circle class="plin2" cx="462" cy="91" r="19"/>
<circle class="plin2" cx="422" cy="133" r="19"/><circle class="plin" cx="462" cy="133" r="19"/>
<text class="centru" x="422" y="97">+</text><text class="centru" x="462" y="139">+</text>
<text class="centru" x="135" y="226">Nor electronic</text>
<text class="centru" x="442" y="226">Nucleu mărit separat</text>
<path class="ajutor" d="M481 91 H530 M481 133 H530"/>
<text class="mic" x="536" y="95">neutron</text><text class="mic" x="536" y="137">proton</text>
</svg>
```

Desenul îți arată unde să cauți, cu măriri diferite. Am pus doar câteva particule în lupă ca să le poți distinge. În fier ai mult mai multe.

### 2.1. Adresa unui nucleu

Notezi cu \(Z\) numărul protonilor și cu \(N\) numărul neutronilor. Dacă numeri toate piesele o singură dată, obții **numărul de masă** \(A\). Îl poți folosi și invers.

\[
A=Z+N,\qquad N=A-Z.
\]

În simbolul \({}^{56}_{26}\mathrm{Fe}\), numărul de sus îți spune câte piese ai, cel de jos câte sunt pozitive. Literele Fe identifică fierul. Ia datele din tabelele pentru [fier](https://physics.nist.gov/cgi-bin/Compositions/stand_alone.pl?ascii=ascii&ele=Fe) și [uraniu](https://physics.nist.gov/cgi-bin/Compositions/stand_alone.pl?ascii=ascii&ele=U) și fă scăderea.

| Nucleu | Protonii \(Z\) | Toți nucleonii \(A\) | Neutronii \(N\) |
|---|---:|---:|---:|
| Fier-56 | 26 | 56 | \(56-26=30\) |
| Uraniu-235 | 92 | 235 | \(235-92=143\) |
| Uraniu-238 | 92 | 238 | \(238-92=146\) |

Ultimele două rânduri sunt **izotopi** ai aceluiași element. Au aceiași protoni ca număr, deci în atomii neutri găsești același număr de electroni. Înțelegi acum de ce chimia lor seamănă atât de mult. În centru însă, cei trei neutroni în plus schimbă felul în care nucleul răspunde când mai primește unul.

Un amestec în care ponderea uraniului-235 a fost mărită față de cea din uraniul natural se numește uraniu **îmbogățit**. Ai grijă la antetul tabelului. Dacă îți dă proporții din numărul de atomi, fiecare atom greu contribuie puțin mai mult la masă decât unul ușor. În exercițiul nostru am ales direct procente din masă.

### 2.2. Cât de aproape ajung vecinii

Dacă ai pune bile identice într-un sac, dublarea numărului lor ar dubla aproximativ volumul ocupat. Măsurătorile nucleare sugerează o regulă asemănătoare. Pentru multe nuclee, volumul pe nucleon rămâne aproape același. Nucleul are o margine difuză, dar îl vom înlocui cu o sferă de rază \(R\).

Volumul sferei este \(4\pi R^3/3\), unde \(\pi\) este raportul dintre circumferința unui cerc și diametrul lui. Dacă fiecărui nucleon îi revine în medie un volum \(v\), aceeași sferă ocupă \(Av\). Egalezi volumele și izolezi raza.

\[
\frac{4\pi R^3}{3}=Av,\qquad
R^3=\frac{3v}{4\pi}A,\qquad
\boxed{R=r_0 A^{1/3}},\quad r_0=\left(\frac{3v}{4\pi}\right)^{1/3}.
\]

Puterea \(1/3\) cere numărul care, înmulțit de trei ori ca factor, dă valoarea de sub rădăcină. Factorul \(r_0\) se determină din date. Folosim [aproximația de manual](https://phys.libretexts.org/Bookshelves/University_Physics/Physics_%28Boundless%29/30%3A_Nuclear_Physics_and_Radioactivity/30.1%3A_The_Nucleus) \(r_0\simeq1{,}2\,\mathrm{fm}\). Un femtometru, scris fm, este \(10^{-15}\) metri.

\[
R_{\rm Fe}\simeq1{,}2\sqrt[3]{56}\,\mathrm{fm}=4{,}59\,\mathrm{fm},
\qquad R_{\rm U}\simeq1{,}2\sqrt[3]{235}\,\mathrm{fm}=7{,}41\,\mathrm{fm}.
\]

```svg
<svg viewBox="0 0 640 266" role="img" aria-label="Secțiuni prin fier și uraniu la aceeași scară de zece unități pe femtometru">
<circle class="plin3" cx="155" cy="113" r="45.91"/><circle class="plin3" cx="455" cy="113" r="74.05"/>
<path class="linie" d="M155 113 H200.91 M455 113 H529.05"/>
<circle class="plin" cx="155" cy="113" r="3"/><circle class="plin" cx="455" cy="113" r="3"/>
<text class="centru" x="155" y="217">Fe-56</text><text class="centru" x="455" y="217">U-235</text>
<text class="centru mic" x="155" y="242">Raza de 4,59 fm</text><text class="centru mic" x="455" y="242">Raza de 7,41 fm</text>
</svg>
```

Uită-te întâi la raze. Uraniul are de \(235/56\simeq4{,}20\) ori mai multe piese și o rază de numai \(1{,}61\) ori mai mare. Dacă ai face raza proporțională cu numărul de piese, ai prezice că nucleele grele sunt tot mai goale. Curând o să folosim diferența dintre creșterea razei, a suprafeței și a volumului ca să explicăm de ce uraniul se poate despica.

### 2.3. Ce împiedică protonii să se împrăștie

Apropie în gând doi protoni. Cu cât îi aduci mai aproape, cu atât respingerea electrică e mai puternică. La distanțe nucleare apare o atracție foarte intensă între nucleoni. Protonul și neutronul au, la rândul lor, constituenți numiți quarcuri. Interacțiunea care ține quarcurile împreună se numește **interacțiune tare**. Între nucleoni simți un efect rezidual al ei, cam cum doi atomi neutri se pot atrage deși fiecare are sarcina totală zero. [NASA explică legătura dintre forțele fundamentale și nucleu](https://science.nasa.gov/universe/overview/forces/).

Atracția nucleară are rază scurtă. Un nucleon din mijloc câștigă mult din apropierea vecinilor și foarte puțin de la cei de la marginea opusă. Dacă încerci să înghesui prea tare doi nucleoni, interacțiunea la distanță foarte mică devine puternic repulsivă. Mai există și o restricție asupra stărilor în care pot intra particulele identice. O vom vedea la calculul energiei.

Neutronul e deosebit de util. Participă la atracția dintre vecini fără să adauge respingere electrică între protoni. Ai putea crede că, pentru a întări orice nucleu, ajunge să tot adaugi neutroni. Păstrează ideea până când vom vedea cât costă să găsești loc pentru fiecare.

## 3. Cântărești piesele separat și apoi împreună

Vrei să afli cât de bine e legat fierul. Imaginează-ți că desfaci nucleul până când toate piesele sunt atât de departe încât nu mai interacționează apreciabil. Le lași în repaus la sfârșit. Energia minimă pe care trebuie să o dai pentru operația asta este **energia de legătură**, pe care o notăm cu \(B\). Dacă pornești cu piesele separate și obții același nucleu în starea lui de energie minimă, aceeași cantitate de energie trebuie să plece undeva.

Cum măsori această energie fără să desfaci tu nucleul? Folosești masa. Începem cu motivul pentru care un cântar poate spune ceva despre energie.

### 3.1. De unde vine pătratul vitezei luminii

Când împingi un cărucior, îi schimbi **impulsul**, mărimea care la viteze mici este masa înmulțită cu viteza. Impulsul are direcție. Dacă două cărucioare identice se îndepărtează cu viteze egale și opuse, suma impulsurilor e zero, deși amândouă au energie de mișcare.

Și lumina transportă impuls. Un pachet de lumină cu energia \(E\) are impulsul de mărime \(E/c\), unde \(c\) este viteza luminii în vid. Luăm această relație din teoria electromagnetică. În [Electricitate, magnetism și lumină](electricitate.html) întâlnești câmpurile care transportă energia. Aici folosim consecința mecanică a transportului ei.

Imaginează-ți o cutie lungă, liberă să alunece fără frecare. Peretele stâng emite spre dreapta un impuls scurt de lumină. Cât timp lumina este în zbor, cutia se mișcă puțin spre stânga. Când peretele drept absoarbe lumina, cutia se oprește.

```text
  Înainte       │●                         │
  În zbor    ◄──│        ●────►            │
  După         │                         ●│
               └──── deplasare mică spre stânga
```

Numim \(L\) lungimea cutiei și \(M\) masa ei, mult mai mare decât masa asociată energiei transferate. Ca impulsul total să rămână zero, mărimea vitezei de recul \(v\) trebuie să satisfacă \(Mv\simeq E/c\). Lumina are de mers aproximativ \(L\), deci petrece în zbor timpul \(L/c\). Înmulțești viteza cutiei cu durata și obții deplasarea ei \(d\).

\[
v\simeq\frac{E}{Mc},\qquad
d\simeq v\frac{L}{c}=\frac{EL}{Mc^2}.
\]

De ce nu poți repeta operația ca să muți centrul întregului sistem fără să împingi nimic din afară? Gândește-te la o persoană care merge într-o barcă. Barca alunecă în sens opus. Dacă înmulțești fiecare masă cu deplasarea ei, cele două produse se compensează. Așa rămâne pe loc punctul de echilibru al sistemului.

În cutie, ceea ce s-a mutat spre dreapta este energia. Dacă îi corespunde o masă transferată \(m\), ceri \(mL\simeq Md\). Înlocuiești deplasarea calculată și simplifici lungimea.

\[
mL\simeq M\frac{EL}{Mc^2},\qquad m\simeq\frac E{c^2}.
\]

Ai văzut de unde vin cele două împărțiri la \(c\). Una vine din impulsul luminii, cealaltă din timpul de zbor. Argumentul e aproximativ, fiindcă am neglijat mișcarea peretelui în timpul zborului și mica schimbare a masei lui. În [relativitate](relativitate.html), punctul de echilibru se definește folosind distribuția întregii energii. Relația exactă pentru energia unui corp în repaus este

\[
\boxed{E_0=mc^2}.
\]

Un corp în mișcare are în plus energie de mișcare. Când compari masele unor corpuri separate, folosești masele lor de repaus. Când cântărești cutia închisă, mișcarea dezordonată din interior contribuie și ea la masa cutiei. Tocmai de aceea a trebuit să lași căldura să iasă în scena cu arcul.

### 3.2. O riglă mai comodă pentru energie

Unitatea de energie din sistemul internațional este joule, scris J. Un joule este energia transferată când o forță de un newton deplasează un obiect cu un metru în direcția ei. Pentru un nucleu e mai comod să folosești energia pe care o câștigă un electron când trece, accelerat electric, printr-o diferență de potențial de un volt. Aceasta este un **electronvolt**, scris eV. Un milion de electronvolți formează un MeV.

Pentru mase folosim unitatea atomică \(\mathrm u\), definită ca a douăsprezecea parte din masa unui atom neutru de carbon-12 în repaus, în starea lui de energie minimă. Ia din [tabelul de constante NIST](https://physics.nist.gov/cuu/Constants/Table/allascii.txt) valorile de conversie.

\[
1\,\mathrm u\simeq1{,}66053906892\cdot10^{-27}\,\mathrm{kg},
\quad c=299\,792\,458\,\mathrm{m/s},
\quad 1\,\mathrm{eV}=1{,}602176634\cdot10^{-19}\,\mathrm J.
\]

Înmulțești masa în kilograme cu pătratul vitezei, apoi împarți la numărul de jouli dintr-un MeV.

\[
1\,\mathrm u\,c^2\simeq1{,}49241809\cdot10^{-10}\,\mathrm J,
\qquad
\frac{1{,}49241809\cdot10^{-10}}{1{,}602176634\cdot10^{-13}}
\simeq\boxed{931{,}4941}.
\]

Așadar, fiecărei unități de masă atomică îi corespund aproximativ \(931{,}4941\,\mathrm{MeV}\). Dacă ai înmulți o masă în grame direct cu viteza în metri pe secundă la pătrat și ai citi rezultatul în jouli, ai supraestima energia de o mie de ori.

### 3.3. De ce pui hidrogen pe taler

Tabelele NIST de mai sus dau mase de atomi neutri. Dacă scazi din masa protonilor și neutronilor masa unui atom, ai introdus pe un singur taler și electronii. Repari comparația punând câte un electron lângă fiecare proton separat. Perechea formează un atom de [hidrogen obișnuit](https://physics.nist.gov/cgi-bin/Compositions/stand_alone.pl?ascii=ascii&ele=H).

Notează masa acestuia cu \(m_H=1{,}00782503223\,\mathrm u\), masa neutronului cu \(m_n\simeq1{,}00866491606\,\mathrm u\) și masa atomului studiat cu \(M_{\rm at}\). Diferența dintre masa pieselor separate și masa ansamblului se numește **defect de masă**.

\[
\boxed{\Delta m=Zm_H+(A-Z)m_n-M_{\rm at}},\qquad B\simeq\Delta m\,c^2.
\]

Electronii se compensează ca număr. Energiile lor de legătură în hidrogen și în atomul greu diferă. Neglijăm corecția electronică, deci cifrele care urmează arată precizia calculului cu mase atomice, fără să pretindă aceeași precizie pentru nucleul gol.

Pentru fier, adună întâi masele celor două grupe de piese. Păstrăm cifre în plus până după scădere, fiindcă scădem numere apropiate.

\[
26m_H+30m_n\simeq(26{,}20345084+30{,}25994748)\,\mathrm u
=56{,}46339832\,\mathrm u.
\]

\[
\Delta m_{\rm Fe}\simeq(56{,}46339832-55{,}93493633)\,\mathrm u
=0{,}52846199\,\mathrm u,
\qquad B_{\rm Fe}\simeq0{,}52846199\cdot931{,}4941\,\mathrm{MeV}
\simeq492{,}26\,\mathrm{MeV}.
\]

Acum ia nucleul din pastilă. Refă exact aceleași operații, schimbând numai inventarul și masa măsurată.

\[
92m_H+143m_n\simeq(92{,}71990297+144{,}23908300)\,\mathrm u,
\]

\[
\Delta m_{\rm U}\simeq(236{,}95898596-235{,}0439301)\,\mathrm u
\simeq1{,}91505586\,\mathrm u,\qquad
B_{\rm U}\simeq1\,783{,}86\,\mathrm{MeV}.
\]

Pare că uraniul câștigă detașat. Dar ai numărat mult mai multe piese. Dacă vrei să afli în care dintre cele două ansambluri o piesă e legată mai bine **în medie**, împarte fiecare energie la numărul propriu de nucleoni.

\[
\boxed{\frac{B_{\rm Fe}}{56}\simeq8{,}790\,\mathrm{MeV},\qquad
\frac{B_{\rm U}}{235}\simeq7{,}591\,\mathrm{MeV}}.
\]

Acum ordinea se inversează. Atenție și la cuvântul „medie”. Dacă scoți ultimul neutron, rămâne un alt nucleu, cu o altă energie de legătură. Costul este diferența dintre cele două energii totale. Nu ai motiv să primești exact media.

## 4. Cum prezici legătura fără un tabel de mase

Imaginează-ți că primești numai \(A\) și \(Z\). Vrei să desenezi un grafic pentru multe nuclee, inclusiv unele pentru care nu ai cântăriri la îndemână. Te poți folosi de asemănarea cu o picătură de lichid. În ambele sisteme, o particulă din interior este înconjurată de vecini, iar una de la margine are vecini numai spre interior.

Vom ține un cont în care trecem cu plus tot ce mărește energia necesară desfacerii nucleului. Cu minus trecem ce o micșorează. Sensul acesta al semnelor te scutește de o confuzie. O legătură mai puternică înseamnă o energie mai mică a ansamblului și un \(B\) mai mare.

Folosim [modelul picăturii și formula semiempirică Weizsäcker](https://ocw.mit.edu/courses/22-02-introduction-to-applied-nuclear-physics-spring-2012/ef98638cc4881c34aac80283cb1c0286_MIT22_02S12_lec02.pdf). „Semiempirică” înseamnă că deduci din fizică forma termenilor și potrivești coeficienții după măsurători. Există mai multe potriviri. Fixăm pentru tot capitolul coeficienții exercițiului interactiv, cu energiile în MeV.

### 4.1. Interiorul și marginea

Dacă fiecare piesă câștigă cam aceeași legătură cu vecinii apropiați, atunci de două ori mai multe piese dau cam de două ori mai multă legătură. Fiecare pereche se numără o singură dată, iar coeficientul include deja această corecție. Obții **termenul de volum** \(B_v=15{,}75A\). Pentru fier pui în cont \(15{,}75\cdot56=882\,\mathrm{MeV}\).

Dar pieselor de pe suprafață le-ai atribuit legături pe care nu le au. Ca să numeri câte sunt, imaginează-ți că acoperi sfera cu petice egale, câte unul pentru fiecare piesă expusă. Numărul peticelor este proporțional cu aria \(4\pi R^2\). Ai găsit deja \(R\) proporțional cu \(A^{1/3}\). Ridicând la pătrat obții \(A^{2/3}\).

\[
B_s=-17{,}8A^{2/3},\qquad B_s(56)=-17{,}8(\sqrt[3]{56})^2
\simeq-260{,}54\,\mathrm{MeV}.
\]

Împarte acum această pierdere la \(A\). Rămâne un cost pe piesă proporțional cu \(1/\sqrt[3]A\). Asta explică de ce unirea unor nuclee ușoare poate fi avantajoasă. La același număr total de piese ai nevoie de mai puțină suprafață pentru a le cuprinde împreună.

### 4.2. Cât costă să aduci protonii laolaltă

La electricitate contează chiar și protonii de pe partea opusă. Primul proton are \(Z-1\) parteneri posibili. Repetă pentru toți și ai \(Z(Z-1)\) alegeri. Ai numărat de două ori aceeași pereche, odată pornind din fiecare capăt. Numărul perechilor este deci \(Z(Z-1)/2\).

Energia electrică a unei perechi la distanța \(r\) variază ca \(1/r\). Poți vedea puterea distanței și din lucru mecanic. Dacă mărești toate distanțele de un anumit număr de ori, forța electrică scade cu pătratul acelui număr, iar drumul pe care acționează crește o singură dată cu el. Produsul scade cu prima putere.

Pentru aceeași distribuție mărită la scara razei \(R\), media lui \(1/r\) variază deci ca \(1/R\). Factorul geometric și împărțirea la doi sunt incluse în coeficient. Respingerea ușurează desfacerea nucleului, deci scazi **termenul Coulomb**.

\[
B_C=-0{,}711\frac{Z(Z-1)}{\sqrt[3]A},\qquad
B_C(56,26)=-0{,}711\frac{26\cdot25}{\sqrt[3]{56}}
\simeq-120{,}80\,\mathrm{MeV}.
\]

Dacă înlocuiești \(Z(Z-1)\) cu \(Z^2\), un singur proton ar plăti pentru respingerea față de el însuși. La multe particule diferența relativă se micșorează, dar când compari formule trebuie să te uiți ce convenție a folosit autorul.

### 4.3. De ce nu poți adăuga oricâți neutroni

Într-un spațiu mic, o particulă poate avea doar anumite stări de mișcare. Imaginează-ți undele care încap pe o coardă prinsă la capete. Condițiile de la margine aleg undele permise. În [fizica cuantică](cuantica.html), unei particule îi asociezi o undă din care calculezi probabilitățile de a o găsi în diferite locuri.

Pentru protoni între ei și neutroni între ei funcționează **principiul de excludere al lui Pauli**. Două particule identice de acest fel nu pot ocupa exact aceeași stare cuantică. În descrierea stării intră și o proprietate internă numită spin. Imaginează-ți două scări de locuri, una pentru neutroni și alta pentru protoni, cu energia crescând în sus.

```text
  energie mai mare
        ▲
        │       ●                  loc scump ocupat
        │       ●          ○       loc mai ieftin liber
        │       ●          ●
        │       ●          ●
        └────────────────────────
            neutroni    protoni
```

Dacă ignori pentru o clipă electricitatea, e mai ieftin să umpli ambele scări până la înălțimi apropiate. Cu un exces mare de neutroni trebuie să ocupi locuri scumpe pe o scară câtă vreme pe cealaltă încă sunt libere locuri ieftine.

De unde vine pătratul din formulă? Măsoară dezechilibrul prin fracția \(x=(N-Z)/A\). Când schimbi între ele scările, \(x\) devine \(-x\). Costul datorat numai ocupării locurilor ar trebui să fie aproape același. Un termen liniar în \(x\) și-ar schimba semnul. Cea mai simplă putere care dispare la echilibru și dă aceeași pierdere în ambele sensuri este \(x^2\). Înmulțești cu numărul de piese ca să treci de la costul mediu la cel total.

\[
Ax^2=\frac{(N-Z)^2}A=\frac{(A-2Z)^2}A,\quad
B_a=-23{,}7\frac{(A-2Z)^2}A.
\]

Pentru fier ai \(30-26=4\) neutroni în exces. Scazi \(23{,}7\cdot4^2/56\simeq6{,}77\,\mathrm{MeV}\). Raționamentul prin simetrie motivează aproximația. O deducere microscopică ar umple stările permise de impuls și ar aduna energiile lor. Am sărit acea sumă și corecțiile datorate interacțiunilor.

### 4.4. Ultimul loc ocupat

Doi protoni sau doi neutroni aflați în stări potrivite, cu contribuții opuse la rotația totală, pot forma o pereche care coboară energia. Dacă ai numere pare din ambele feluri, poți împerechea toate piesele. Dacă ambele numere sunt impare, rămâne câte o piesă fără partener de același fel. Între aceste situații se află nucleele cu \(A\) impar.

Raportăm corecția la situația intermediară. Dependența de mărime de aici este o alegere empirică.

\[
\delta=
\begin{cases}
+11{,}18/\sqrt A & Z,N\ \text{pare},\\
0 & A\ \text{impar},\\
-11{,}18/\sqrt A & Z,N\ \text{impare}.
\end{cases}
\]

La fier adaugi \(11{,}18/\sqrt{56}\simeq1{,}49\,\mathrm{MeV}\). La uraniu-235 ai un număr impar de nucleoni și corecția este zero. Dacă te uiți numai dacă \(A\) este par, nu poți alege semnul. Atât suma a două numere pare, cât și suma a două impare este pară.

### 4.5. Proba cu cântarul

Adună cele cinci contribuții. În expresia următoare introduci numerele de particule și citești rezultatul în MeV.

\[
\boxed{B=15{,}75A-17{,}8A^{2/3}
-0{,}711\frac{Z(Z-1)}{A^{1/3}}
-23{,}7\frac{(A-2Z)^2}{A}+\delta}.
\]

| Contribuție în MeV | Fe-56 | U-235 |
|---|---:|---:|
| Volum | +882,00 | +3 701,25 |
| Suprafață | −260,54 | −677,85 |
| Respingere electrică | −120,80 | −964,59 |
| Asimetrie | −6,77 | −262,31 |
| Perechi | +1,49 | 0 |
| Total calculat înainte de rotunjire | 495,38 | 1 796,50 |
| Total din mase | 492,26 | 1 783,86 |
| Excesul modelului | 3,12 | 12,64 |

Pornește de la Fe-56, păstrează \(A\) fix și schimbă \(Z\) cu câte o unitate ca să vezi ce termeni rămân pe loc și care își schimbă chiar semnul.

[[DEMO:legatura]]

Modelul ține bine socoteala tendinței generale. Pentru a decide dacă o transformare care ar elibera puțină energie chiar este permisă, o eroare de câțiva MeV poate răsturna răspunsul. Nucleonii umplu grupuri de stări numite **pături**. Uneori între ultima stare ocupată și următoarea există un salt neobișnuit de mare de energie. Formula netedă a picăturii nu urmărește fiecare asemenea salt.

## 5. Pe ce parte a curbei te afli?

Pentru fiecare \(A\) din grafic am încercat toate valorile întregi ale lui \(Z\) de la zero la \(A\). Am păstrat cea mai mare valoare a lui \(B/A\) oferită de formulă. Axa verticală începe deasupra lui zero ca să poți vedea diferențele. Marcajele separate sunt valorile din mase pentru cele două nuclee ale noastre.

```svg
<svg viewBox="0 0 640 274" role="img" aria-label="Energia de legătură pe nucleon în modelul picăturii, cu punctele măsurate pentru fier și uraniu">
<path class="ajutor" d="M60 25 V220 H610 M54 40 H60 M54 100 H60 M54 160 H60"/>
<text class="mic" x="36" y="45">9</text><text class="mic" x="36" y="105">7</text><text class="mic" x="36" y="165">5</text>
<text class="mic" x="72" y="20">MeV pe nucleon</text>
<polyline class="linie" points="86.40,85.97,88.60,89.75,90.80,86.14,93.00,81.40,95.20,73.80,97.40,74.97,99.60,70.97,101.80,69.88,104.00,65.84,106.20,65.80,108.40,61.84,110.60,62.49,112.80,60.45,115.00,59.78,117.20,55.98,119.40,57.56,121.60,56.75,123.80,55.73,126.00,52.12,128.20,54.01,130.40,53.17,132.60,52.18,134.80,49.58,137.00,50.69,139.20,49.51,141.40,49.48,143.60,47.96,145.80,48.52,148.00,47.14,150.20,47.77,152.40,47.02,154.60,47.19,156.80,45.67,159.00,46.76,161.20,46.59,163.40,46.33,165.60,44.86,167.80,45.79,170.00,45.24,172.20,45.40,174.40,44.54,176.60,45.13,178.80,44.40,181.00,44.98,183.20,44.62,185.40,44.93,187.60,44.06,189.80,44.97,192.00,44.85,194.20,44.87,196.40,44.11,198.60,44.81,200.80,44.44,203.00,44.83,205.20,44.46,207.40,44.93,209.60,44.43,211.80,45.10,214.00,45.07,216.20,45.34,218.40,44.73,220.60,45.43,222.80,45.26,225.00,45.58,227.20,45.28,229.40,45.79,231.60,45.49,233.80,46.06,236.00,46.04,238.20,46.38,240.40,45.98,242.60,46.64,244.80,46.56,247.00,46.88,249.20,46.67,251.40,47.17,253.60,46.99,255.80,47.52,258.00,47.54,260.20,47.90,262.40,47.62,264.60,48.23,266.80,48.20,269.00,48.54,271.20,48.44,273.40,48.90,275.60,48.78,277.80,49.31,280.00,49.39,282.20,49.74,284.40,49.54,286.60,50.08,288.80,50.08,291.00,50.46,293.20,50.44,295.40,50.87,297.60,50.79,299.80,51.32,302.00,51.47,304.20,51.74,306.40,51.64,308.60,52.13,310.80,52.13,313.00,52.56,315.20,52.63,317.40,53.01,319.60,52.95,321.80,53.47,324.00,53.55,326.20,53.88,328.40,53.88,330.60,54.32,332.80,54.32,335.00,54.78,337.20,54.93,339.40,55.26,341.60,55.22,343.80,55.68,346.00,55.75,348.20,56.13,350.40,56.23,352.60,56.61,354.80,56.61,357.00,57.10,359.20,57.20,361.40,57.53,363.60,57.58,365.80,57.99,368.00,58.04,370.20,58.47,372.40,58.65,374.60,58.96,376.80,58.98,379.00,59.40,381.20,59.49,383.40,59.87,385.60,60.01,387.80,60.37,390.00,60.40,392.20,60.84,394.40,60.95,396.60,61.30,398.80,61.40,401.00,61.78,403.20,61.84,405.40,62.28,407.60,62.43,409.80,62.73,412.00,62.82,414.20,63.20,416.40,63.29,418.60,63.69,420.80,63.88,423.00,64.18,425.20,64.25,427.40,64.64,429.60,64.75,431.80,65.12,434.00,65.28,436.20,65.62,438.40,65.69,440.60,66.08,442.80,66.21,445.00,66.55,447.20,66.70,449.40,67.04,451.60,67.13,453.80,67.52,456.00,67.67,458.20,67.99,460.40,68.12,462.60,68.47,464.80,68.57,467.00,68.96,469.20,69.12,471.40,69.42,473.60,69.55,475.80,69.89,478.00,70.01,480.20,70.39,482.40,70.56,484.60,70.85,486.80,70.97,489.00,71.32,491.20,71.44,493.40,71.80,495.60,72.00,497.80,72.28,500.00,72.39,502.20,72.74,504.40,72.87,506.60,73.22,508.80,73.41,511.00,73.69,513.20,73.81,515.40,74.15,517.60,74.29,519.80,74.62,522.00,74.81,524.20,75.11,526.40,75.22,528.60,75.56,530.80,75.70,533.00,76.03,535.20,76.21,537.40,76.51,539.60,76.62,541.80,76.96,544.00,77.10,546.20,77.42,548.40,77.60,550.60,77.90,552.80,78.02,555.00,78.35,557.20,78.50,559.40,78.81,561.60,78.99,563.80,79.28,566.00,79.40,568.20,79.73,570.40,79.88,572.60,80.19,574.80,80.37,577.00,80.66,579.20,80.78,581.40,81.10,583.60,81.25,585.80,81.56,588.00,81.74,590.20,82.03,592.40,82.15,594.60,82.47,596.80,82.62,599.00,82.92,601.20,83.10,603.40,83.38,605.60,83.51,607.80,83.82,610.00,83.97"/>
<circle class="plin2" cx="183.2" cy="46.29" r="4"/><circle class="plin2" cx="577" cy="82.27" r="4"/>
<path class="ajutor punctat" d="M183.2 53 V220 M577 89 V220"/>
<text class="mic" x="195" y="98">Fe-56</text><text class="mic" x="520" y="133">U-235</text>
<text class="mic centru" x="183.2" y="240">56</text><text class="mic centru" x="577" y="240">235</text>
<text class="mic centru" x="320" y="260">Număr de nucleoni A</text>
</svg>
```

Citește graficul ca pe o hartă a energiei pe care ar trebui să o dai ca să desfaci ansamblul. Spre mijloc legătura medie este mare. La stânga pierzi mult prin suprafață. La dreapta plătești tot mai mult pentru respingerea electrică. Fierul se află în zona înaltă a curbei. Din cele două puncte măsurate nu poți decide care este campionul tuturor izotopilor.

Dacă două nuclee ușoare se unesc, procesul se numește **fuziune**. Dacă unul greu se desface în fragmente, ai **fisiune**. În ambele cazuri poți ajunge mai sus pe grafic. Ca să verifici câștigul, înmulțește fiecare înălțime cu numărul de piese căruia îi corespunde. Adună separat energiile totale finale și inițiale.

Pentru un proces care păstrează inventarul de protoni și neutroni, masa pieselor complet separate e aceeași înainte și după. Din ea scazi de fiecare dată \(B/c^2\) ca să obții masa ansamblului. Când faci diferența, masa pieselor separate dispare.

\[
\boxed{Q=(M_{\rm ini}-M_{\rm fin})c^2
=\sum B_{\rm fin}-\sum B_{\rm ini}}.
\]

Litera \(Q\) măsoară energia eliberată. Un neutron liber are contribuția zero la legătură. Dacă se schimbă și felul particulelor, folosește prima egalitate cu toate masele potrivite. Dacă \(Q\) este negativ, trebuie să aduci energie. Dacă este pozitiv, ai aflat că există un câștig posibil. Mai rămâne de aflat dacă există o cale prin care sistemul ajunge acolo.

### 5.1. Unde se așază protonii

Taie imaginar graficul la un \(A\) fix și uită-te și la variantele pe care le-am eliminat când am ales maximul. Ignoră pentru moment împerecherea și mica diferență de masă dintre hidrogen și neutron. Volumul și suprafața rămân fixe. Cauți pierderea minimă din electricitate și asimetrie.

Scrie \(a_C=0{,}711\) și \(a_a=23{,}7\), în MeV. Pentru o estimare netedă înlocuiește \(Z(Z-1)\) cu \(Z^2\). Dezvoltă pătratul din asimetrie și grupează după puterile lui \(Z\).

\[
P(Z)=\left(\frac{a_C}{A^{1/3}}+\frac{4a_a}A\right)Z^2-4a_aZ+a_aA.
\]

Numim coeficientul lui \(Z^2\) litera \(b\). Primele două bucăți se pot scrie \(b(Z-2a_a/b)^2-4a_a^2/b\). Verifică prin înmulțire. Cum \(b\) este pozitiv, pătratul îți dă valoarea cea mai mică atunci când paranteza devine zero. Înlocuiești \(b\) și simplifici.

\[
Z_{\rm centru}=\frac{2a_a}{b}
=\frac A{2+a_CA^{2/3}/(2a_a)}.
\]

Pentru \(A=56\) găsești \(25{,}23\), iar pentru \(A=235\) găsești \(91{,}40\). Rezultatele fracționare arată pe unde trece fundul unei văi. Nucleele reale ocupă poziții întregi. Dacă ai scoate termenul electric, ai obține exact \(A/2\) peste tot. Acum vezi de ce în nucleele grele ai nevoie de mai mulți neutroni decât protoni și de ce prea mulți neutroni te urcă pe celălalt versant.

### 5.2. De ce un nucleu poate aștepta

Lasă o bilă într-o adâncitură pe un deal. Fundul văii de dincolo e mai jos, dar între bilă și vale există o ridicătură. Pentru ca bila să ajungă dincolo, trebuie mai întâi să urce. Energia de care are nevoie până în vârf se numește **barieră de energie**.

Și nucleul se poate afla într-o stare care rezistă mult, deși există o stare finală mai avantajoasă. Dacă îl alungești puțin, îi mărești suprafața și asta costă. Dacă reușești să depărtezi suficient cele două părți pozitive, respingerea le poate împinge mai departe. Rezultatul final și drumul până la el sunt întrebări diferite. Diferența dintre ele ne va permite să înțelegem și un nucleu care se transformă spontan, și unul care așteaptă un neutron.

## 6. Ce iese dintr-un nucleu care se transformă singur?

Printre produșii care apar în urma fisiunii uraniului se găsește și [iodul-131](https://www.epa.gov/radiation/radionuclide-basics-iodine). Vom urmări o probă idealizată de iod separat de ceilalți produși. Cantitatea ei va fi dată printr-o măsurătoare. Din masa inițială a pastilei, singură, nu poți deduce câți atomi de iod ai la un anumit moment. Ar trebui să cunoști și cât de des se formează, când s-au produs fisiunile și cât iod s-a transformat între timp.

O transformare spontană a unui nucleu se numește **dezintegrare**. Proprietatea unei populații de nuclee de a suferi asemenea transformări se numește radioactivitate. Pentru a înțelege ce poate ajunge la un senzor, ține în dreptul fiecărei transformări două coloane. În prima aduni nucleonii, în cealaltă aduni sarcinile electrice, inclusiv ale particulelor care pleacă.

### 6.1. Alfa transportă o bucată întreagă

Grupul format din doi protoni și doi neutroni este nucleul de heliu-4. Când iese dintr-un nucleu îl numim particulă **alfa**, scrisă \(\alpha\). Dacă \(X\) este nucleul de plecare și \(Y\) cel rămas, poți completa singur indicii.

\[
{}^A_Z X\longrightarrow{}^{A-4}_{Z-2}Y+{}^4_2\mathrm{He}.
\]

În dreapta ai \(A-4+4=A\) nucleoni și \(Z-2+2=Z\) sarcini pozitive. Aplicată uraniului-235, regula lasă \(231\) nucleoni și \(90\) protoni. Nucleul rămas se mișcă și el. Dacă părintele era în repaus, cele două impulsuri trebuie să fie egale în mărime și opuse ca direcție.

Cum scapă grupul de atracția vecinilor? La exterior, protonii din restul nucleului îl resping. Între regiunea interioară și cea exterioară se află însă o barieră. Într-o descriere prin unde, amplitudinea care spune cu ce probabilitate poți găsi particula într-un loc scade în regiunea interzisă unei bile obișnuite. Dacă regiunea are grosime finită, amplitudinea poate fi încă diferită de zero la ieșire. Acesta e **efectul tunel**. O schimbare mică a barierei poate schimba enorm așteptarea până la emisie.

### 6.2. Beta schimbă identitatea unei piese

Revino la scările cu locuri. Când neutronii ocupă locuri prea scumpe, uneori energia totală poate scădea dacă un neutron se transformă într-un proton. Procesul este permis de **interacțiunea slabă**, care poate schimba felul unui quarc. Apar un electron și o particulă neutră foarte greu de detectat, numită antineutrin electronic. Scriem electronul \(e^-\) și antineutrinul \(\bar\nu_e\).

\[
n\longrightarrow p+e^-+\bar\nu_e.
\]

Sarcina inițială zero se regăsește în \(+1-1+0=0\). Electronul ia naștere în proces. Dacă l-ai scoate din învelișul atomului, ai face un ion al aceluiași element. Aici tocmai ai produs un proton nou, deci ai schimbat elementul. Aceasta este dezintegrarea **beta minus**.

La iod pleci cu \(53\) protoni și \(131-53=78\) neutroni. Rămâi cu \(54\) protoni și \(77\) neutroni, adică xenon. Steluța din ecuație arată o posibilitate în care nucleul rezultat păstrează o parte din energie în interior.

\[
{}^{131}_{53}\mathrm I\longrightarrow{}^{131}_{54}\mathrm{Xe}^{*}
+e^-+\bar\nu_e.
\]

Dacă măsori energia electronilor din multe transformări identice, găsești o plajă de valori. Energia disponibilă se împarte între electron, antineutrin și reculul nucleului. Tocmai particula pe care senzorul tău aproape niciodată nu o vede poate lua o parte diferită de la un eveniment la altul.

În direcția opusă, în anumite nuclee un proton poate deveni neutron cu emisia unui pozitron, particula cu masa electronului și sarcină pozitivă, și a unui neutrin electronic \(\nu_e\). Acesta e procesul **beta plus**. O altă posibilitate este capturarea unui electron din atom, \(p+e^-\to n+\nu_e\). În ambele cazuri \(Z\) scade cu o unitate. Trebuie verificată energia întregului sistem înainte să alegi o ramură posibilă.

### 6.3. Gama schimbă energia, păstrând inventarul

Un nucleu aflat deasupra stării sale de energie minimă se numește **excitat**. Poate coborî la o stare mai joasă emițând un pachet de lumină, adică un foton. Fotonul emis într-o astfel de tranziție nucleară este radiație **gama**, scrisă \(\gamma\).

\[
{}^{131}_{54}\mathrm{Xe}^{*}\longrightarrow{}^{131}_{54}\mathrm{Xe}+\gamma.
\]

Numără din nou piesele. Nu s-a schimbat niciun indice. Diferența dintre energiile celor două stări se împarte între foton și recul. Pentru o tranziție dată, asta produce o energie bine definită a fotonului, deci o linie pe graficul numărului de detecții în funcție de energie. În realitate pot exista mai multe trepte și mai multe drumuri de coborâre. Vezi [datele de emisie ale iodului-131](https://dailymed.nlm.nih.gov/dailymed/drugInfo.cfm?setid=524a0dac-6e2b-2c0c-04b4-76d85dba63c5) și [exemplele de transformări nucleare](https://pages.physics.ua.edu/staff/fabi/ph102/classnotes/14nuclear102.pdf).

## 7. Un ceas făcut din evenimente imprevizibile

Ai proba de iod și un aparat care înregistrează impulsuri la momente neregulate. Dacă l-ai urmări pe un singur nucleu, nu ai ști când se va transforma. Cu multe nuclee poți însă prezice foarte bine cum va scădea numărul celor rămase. Cum ajungi de la întâmplare la o curbă atât de precisă?

### 7.1. Aceeași șansă pentru fiecare supraviețuitor

De aici înainte \(N(t)\) va desemna numărul mediu de nuclee de iod rămase la timpul \(t\). Am schimbat sensul literei fiindcă acum numărăm nuclee întregi. Presupunem că niciunul nu intră și niciunul nu părăsește proba prin transport. Fiecare nucleu încă prezent are aceeași probabilitate să se transforme în următoarea secundă, indiferent cât a așteptat deja.

Împarte timpul în intervale scurte de durată \(\Delta t\). Dacă probabilitatea de transformare într-un pas este \(p\), fracția medie care rămâne este \(1-p\). După primul pas ai \(N_0(1-p)\), unde \(N_0\) este numărul inițial. După al doilea aplici aceeași fracție celor rămași. După \(j\) pași obții \(N_0(1-p)^j\).

Aici se hotărăște forma graficului. Dacă ai scădea de fiecare dată \(pN_0\), ai putea ajunge la un număr negativ de atomi. Înmulțirea repetată cu o fracție păstrează rezultatul pozitiv.

Numim \(\lambda\) probabilitatea de transformare pe unitatea de timp în limita unui pas foarte scurt. Atunci \(p\simeq\lambda\Delta t\). Ca să acoperi durata \(t\) cu \(j\) pași, alegi \(\Delta t=t/j\). Obții

\[
N(t)\simeq N_0\left(1-\frac{\lambda t}{j}\right)^j.
\]

Cu cât alegi mai mulți pași, cu atât aproximația din fiecare pas devine mai bună. În matematică, limita lui \((1+x/j)^j\) când \(j\) crește fără capăt se notează \(e^x\). Funcția se numește **exponențială**. Aici \(e\) este baza funcției, fără legătură cu simbolul electronului. Pune \(x=-\lambda t\).

\[
\boxed{N(t)=N_0e^{-\lambda t}}.
\]

Poți verifica apropierea de limită pentru un interval în care \(\lambda t\simeq0{,}693147\). Calculează întâi paranteza, apoi ridic-o la puterea din coloana stângă.

| Pași \(j\) | Fracție rămasă în aproximația pe pași |
|---:|---:|
| 1 | 0,306853 |
| 2 | 0,426966 |
| 10 | 0,487560 |
| 100 | 0,498795 |
| 1 000 | 0,499880 |

Dacă faci o simulare cu pași mari, poți evita eroarea folosind chiar soluția. Probabilitatea exactă de dispariție într-un pas este \(1-e^{-\lambda\Delta t}\). Pentru fiecare nucleu rămas tragi un număr uniform între zero și unu. Dacă numărul cade sub această probabilitate, scoți nucleul din joc.

### 7.2. De ce apare logaritmul

**Timpul de înjumătățire** \(T\) este intervalul la capătul căruia rămâne în medie jumătate din populație. Înlocuiești \(N(T)\) cu \(N_0/2\) și simplifici \(N_0\). Rămâne \(e^{-\lambda T}=1/2\).

Întrebarea „la ce putere ridic \(e\) ca să obțin numărul acesta?” este definiția **logaritmului natural**, prescurtat \(\ln\). De pildă, \(e^{\ln 2}=2\), deci \(e^{-\ln 2}=1/2\). Compari exponenții și găsești

\[
\boxed{\lambda=\frac{\ln2}{T}},\qquad
N(t)=N_0e^{-(\ln2)t/T}=\boxed{N_0\,2^{-t/T}}.
\]

Pentru [iod-131](https://dailymed.nlm.nih.gov/dailymed/drugInfo.cfm?setid=524a0dac-6e2b-2c0c-04b4-76d85dba63c5) folosim \(T=8{,}02\) zile. În zile, \(\lambda=0{,}693147/8{,}02\simeq0{,}086427\) pe zi. Probabilitatea de transformare într-o zi întreagă este \(1-e^{-0{,}086427}\simeq0{,}08280\). Observă diferența dintre rata instantanee și probabilitatea pe un interval finit.

Pornește cu 400 de nuclee și înjumătățirea de 8,02 zile, apoi repetă simularea pas cu pas și urmărește cum se schimbă abaterile față de curbă.

[[DEMO:dezintegrare]]

```svg
<svg viewBox="0 0 640 328" role="img" aria-label="Numărul mediu de nuclee scade de la 400 la 25 în patru înjumătățiri">
<path class="ajutor" d="M60 32 V270 H600"/>
<path class="ajutor punctat" d="M60 160 H190 V270 M60 215 H320 V270 M60 242.5 H450 V270 M580 256.25 V270"/>
<polyline class="linie" points="60.00,50.00,61.30,51.52,62.60,53.03,63.90,54.53,65.20,56.02,66.50,57.49,67.80,58.96,69.10,60.42,70.40,61.87,71.70,63.30,73.00,64.73,74.30,66.15,75.60,67.56,76.90,68.96,78.20,70.35,79.50,71.72,80.80,73.09,82.10,74.45,83.40,75.81,84.70,77.15,86.00,78.48,87.30,79.80,88.60,81.12,89.90,82.42,91.20,83.72,92.50,85.00,93.80,86.28,95.10,87.55,96.40,88.81,97.70,90.06,99.00,91.30,100.30,92.54,101.60,93.76,102.90,94.98,104.20,96.19,105.50,97.39,106.80,98.58,108.10,99.77,109.40,100.94,110.70,102.11,112.00,103.27,113.30,104.42,114.60,105.57,115.90,106.70,117.20,107.83,118.50,108.95,119.80,110.06,121.10,111.17,122.40,112.26,123.70,113.35,125.00,114.44,126.30,115.51,127.60,116.58,128.90,117.64,130.20,118.69,131.50,119.74,132.80,120.77,134.10,121.80,135.40,122.83,136.70,123.84,138.00,124.85,139.30,125.86,140.60,126.85,141.90,127.84,143.20,128.82,144.50,129.80,145.80,130.77,147.10,131.73,148.40,132.68,149.70,133.63,151.00,134.57,152.30,135.51,153.60,136.44,154.90,137.36,156.20,138.28,157.50,139.19,158.80,140.09,160.10,140.99,161.40,141.88,162.70,142.76,164.00,143.64,165.30,144.52,166.60,145.38,167.90,146.24,169.20,147.10,170.50,147.95,171.80,148.79,173.10,149.63,174.40,150.46,175.70,151.28,177.00,152.10,178.30,152.92,179.60,153.73,180.90,154.53,182.20,155.33,183.50,156.12,184.80,156.91,186.10,157.69,187.40,158.46,188.70,159.23,190.00,160.00,191.30,160.76,192.60,161.51,193.90,162.26,195.20,163.01,196.50,163.75,197.80,164.48,199.10,165.21,200.40,165.93,201.70,166.65,203.00,167.37,204.30,168.08,205.60,168.78,206.90,169.48,208.20,170.17,209.50,170.86,210.80,171.55,212.10,172.23,213.40,172.90,214.70,173.57,216.00,174.24,217.30,174.90,218.60,175.56,219.90,176.21,221.20,176.86,222.50,177.50,223.80,178.14,225.10,178.77,226.40,179.40,227.70,180.03,229.00,180.65,230.30,181.27,231.60,181.88,232.90,182.49,234.20,183.10,235.50,183.70,236.80,184.29,238.10,184.88,239.40,185.47,240.70,186.06,242.00,186.64,243.30,187.21,244.60,187.78,245.90,188.35,247.20,188.92,248.50,189.48,249.80,190.03,251.10,190.58,252.40,191.13,253.70,191.68,255.00,192.22,256.30,192.76,257.60,193.29,258.90,193.82,260.20,194.35,261.50,194.87,262.80,195.39,264.10,195.90,265.40,196.41,266.70,196.92,268.00,197.43,269.30,197.93,270.60,198.43,271.90,198.92,273.20,199.41,274.50,199.90,275.80,200.38,277.10,200.86,278.40,201.34,279.70,201.82,281.00,202.29,282.30,202.75,283.60,203.22,284.90,203.68,286.20,204.14,287.50,204.59,288.80,205.05,290.10,205.49,291.40,205.94,292.70,206.38,294.00,206.82,295.30,207.26,296.60,207.69,297.90,208.12,299.20,208.55,300.50,208.97,301.80,209.40,303.10,209.81,304.40,210.23,305.70,210.64,307.00,211.05,308.30,211.46,309.60,211.86,310.90,212.27,312.20,212.66,313.50,213.06,314.80,213.45,316.10,213.84,317.40,214.23,318.70,214.62,320.00,215.00,321.30,215.38,322.60,215.76,323.90,216.13,325.20,216.50,326.50,216.87,327.80,217.24,329.10,217.60,330.40,217.97,331.70,218.33,333.00,218.68,334.30,219.04,335.60,219.39,336.90,219.74,338.20,220.09,339.50,220.43,340.80,220.77,342.10,221.11,343.40,221.45,344.70,221.79,346.00,222.12,347.30,222.45,348.60,222.78,349.90,223.11,351.20,223.43,352.50,223.75,353.80,224.07,355.10,224.39,356.40,224.70,357.70,225.02,359.00,225.33,360.30,225.63,361.60,225.94,362.90,226.25,364.20,226.55,365.50,226.85,366.80,227.15,368.10,227.44,369.40,227.74,370.70,228.03,372.00,228.32,373.30,228.61,374.60,228.89,375.90,229.18,377.20,229.46,378.50,229.74,379.80,230.02,381.10,230.29,382.40,230.57,383.70,230.84,385.00,231.11,386.30,231.38,387.60,231.64,388.90,231.91,390.20,232.17,391.50,232.43,392.80,232.69,394.10,232.95,395.40,233.21,396.70,233.46,398.00,233.71,399.30,233.96,400.60,234.21,401.90,234.46,403.20,234.71,404.50,234.95,405.80,235.19,407.10,235.43,408.40,235.67,409.70,235.91,411.00,236.14,412.30,236.38,413.60,236.61,414.90,236.84,416.20,237.07,417.50,237.30,418.80,237.52,420.10,237.75,421.40,237.97,422.70,238.19,424.00,238.41,425.30,238.63,426.60,238.85,427.90,239.06,429.20,239.27,430.50,239.49,431.80,239.70,433.10,239.91,434.40,240.11,435.70,240.32,437.00,240.53,438.30,240.73,439.60,240.93,440.90,241.13,442.20,241.33,443.50,241.53,444.80,241.73,446.10,241.92,447.40,242.12,448.70,242.31,450.00,242.50,451.30,242.69,452.60,242.88,453.90,243.07,455.20,243.25,456.50,243.44,457.80,243.62,459.10,243.80,460.40,243.98,461.70,244.16,463.00,244.34,464.30,244.52,465.60,244.69,466.90,244.87,468.20,245.04,469.50,245.22,470.80,245.39,472.10,245.56,473.40,245.73,474.70,245.89,476.00,246.06,477.30,246.23,478.60,246.39,479.90,246.55,481.20,246.71,482.50,246.88,483.80,247.04,485.10,247.19,486.40,247.35,487.70,247.51,489.00,247.66,490.30,247.82,491.60,247.97,492.90,248.12,494.20,248.27,495.50,248.42,496.80,248.57,498.10,248.72,499.40,248.87,500.70,249.01,502.00,249.16,503.30,249.30,504.60,249.45,505.90,249.59,507.20,249.73,508.50,249.87,509.80,250.01,511.10,250.15,512.40,250.28,513.70,250.42,515.00,250.55,516.30,250.69,517.60,250.82,518.90,250.95,520.20,251.09,521.50,251.22,522.80,251.35,524.10,251.48,525.40,251.60,526.70,251.73,528.00,251.86,529.30,251.98,530.60,252.11,531.90,252.23,533.20,252.35,534.50,252.47,535.80,252.60,537.10,252.72,538.40,252.84,539.70,252.95,541.00,253.07,542.30,253.19,543.60,253.30,544.90,253.42,546.20,253.53,547.50,253.65,548.80,253.76,550.10,253.87,551.40,253.98,552.70,254.10,554.00,254.21,555.30,254.31,556.60,254.42,557.90,254.53,559.20,254.64,560.50,254.74,561.80,254.85,563.10,254.95,564.40,255.06,565.70,255.16,567.00,255.26,568.30,255.36,569.60,255.47,570.90,255.57,572.20,255.67,573.50,255.77,574.80,255.86,576.10,255.96,577.40,256.06,578.70,256.15,580.00,256.25"/>
<text class="mic" x="70" y="24">Nuclee rămase în medie</text>
<text class="mic" x="24" y="55">400</text><text class="mic" x="24" y="165">200</text><text class="mic" x="24" y="220">100</text><text class="mic" x="32" y="247">50</text>
<text class="mic centru" x="60" y="290">0</text><text class="mic centru" x="190" y="290">8,02</text><text class="mic centru" x="320" y="290">16,04</text><text class="mic centru" x="450" y="290">24,06</text><text class="mic centru" x="580" y="290">32,08</text>
<text class="mic centru" x="320" y="316">Timp în zile</text>
</svg>
```

Dacă după prima înjumătățire au rămas exact \(200\) de nuclee, fiecare dintre acestea are din nou aceeași șansă de supraviețuire pentru următoarea înjumătățire. Dacă au rămas ceva mai multe, predicția pentru pasul următor pornește de la numărul efectiv observat. Curba desenată înaintea experienței reprezintă media multor repetări pornite din aceeași stare inițială.

### 7.3. Câte transformări ai într-o secundă

**Activitatea** \(\mathcal A\) este numărul mediu de transformări pe unitatea de timp, evaluat la momentul care te interesează. Într-un interval foarte mic pierzi în medie \(N\lambda\Delta t\) nuclee. Împarte pierderea la durată. În limita în care intervalul tinde la zero, raportul dintre schimbarea lui \(N\) și durată este panta graficului, numită derivată. Panta e negativă, iar activitatea o vrei pozitivă.

\[
\boxed{\mathcal A=-\frac{dN}{dt}=\lambda N},\qquad
\mathcal A(t)=\mathcal A_0\,2^{-t/T}.
\]

În [capitolul despre calcul](calcul.html) găsești și drumul invers. Dacă știi panta în fiecare punct, poți reconstrui curba pornind de la valoarea inițială. Aici înmulțirea repetată ne-a dat deja soluția.

Un becquerel, Bq, înseamnă o transformare pe secundă în medie. Un MBq înseamnă un milion de Bq. Pentru proba noastră luăm \(\mathcal A_0=400\,\mathrm{MBq}\). Ca să putem împărți activitatea la \(\lambda\), trecem și timpul de înjumătățire în secunde.

\[
T=8{,}02\cdot24\cdot60\cdot60\,\mathrm s=692\,928\,\mathrm s,
\quad\lambda=\frac{\ln2}{692\,928\,\mathrm s}
\simeq1{,}000316\cdot10^{-6}\,\mathrm{s^{-1}}.
\]

\[
\boxed{N_0=\frac{400\cdot10^6}{1{,}000316\cdot10^{-6}}
\simeq3{,}9987\cdot10^{14}\ \text{nuclee}}.
\]

Animația cu \(400\) de puncte și proba cu \(400\,\mathrm{MBq}\) au aceeași curbă dacă împarți fiecare rezultat la valoarea sa inițială. Numărul de evenimente și fluctuațiile relative sunt însă foarte diferite.

| Timp în zile | Media în animație | Activitatea probei în MBq |
|---:|---:|---:|
| 0 | 400 | 400 |
| 8,02 | 200 | 200 |
| 16,04 | 100 | 100 |
| 24,06 | 50 | 50 |
| 32,08 | 25 | 25 |

Păstrează și un rezultat care nu se vede direct în ultima coloană. În primele \(8{,}02\) zile s-au transformat \(N_0-N_0/2\simeq1{,}9994\cdot10^{14}\) nuclee. Acesta este numărul cu care vei înmulți energia depusă la un eveniment. Dacă ai înmulți activitatea de la început cu întreaga durată, ai presupune că ea rămâne constantă tocmai în intervalul în care scade la jumătate.

## 8. Când ceasul merge înapoi și când primește nuclee noi

### 8.1. De la o fracție măsurată la vârsta lemnului

Privește ultima formulă pentru activitate. Dacă ai ști cu cât ai pornit și ai putea măsura cât a rămas, ai putea afla cât a mers ceasul. Problema e de unde iei valoarea inițială pentru o bucată de lemn găsită astăzi.

Cât timp crește, arborele încorporează carbon din mediul înconjurător. Printre atomii stabili intră și carbon-14, care se transformă prin beta minus în azot-14. Când o porțiune de lemn încetează să mai schimbe carbon cu mediul, proporția acestui izotop începe să scadă fără să mai fie refăcută. Compari cantități raportate la aceeași cantitate de carbon stabil. Altfel o probă mică ar părea mai veche doar fiindcă ai luat mai puțin material.

Notează cu \(f\) fracția rămasă din raportul inițial. Din \(f=2^{-t/T}\) iei logaritmul. Fiindcă ridicarea la putere înmulțește exponentul, \(\ln(a^b)=b\ln a\). Rezolvă acum după timp.

\[
\ln f=-\frac tT\ln2,\qquad
\boxed{t=-T\frac{\ln f}{\ln2}}.
\]

În tabelul iodului, după două înjumătățiri ai \(100/400=1/4\). Să presupunem că exact aceeași fracție a fost măsurată pentru carbon. Folosim timpul fizic aproximativ de [5 730 de ani](https://www-pub.iaea.org/MTCD/Publications/PDF/TRS421_web.pdf). Cum \(1/4=2^{-2}\), rezultă \(t=2\cdot5\,730=11\,460\) de ani în modelul ideal.

Ce se întâmplă dacă în lemn intră carbon recent? Fracția măsurată crește, logaritmul ei devine mai puțin negativ și vârsta calculată scade. Mai există o problemă chiar pentru lemnul perfect păstrat. Proporția atmosferică inițială a variat. În practică se folosesc serii datate independent, de pildă inele de arbori, pentru a lega măsurarea de ani calendaristici. [Oxford explică și convenția istorică pentru vârstele radiocarbon](https://c14.arch.ox.ac.uk/calibration.html). Rezultatul nostru este un exercițiu de inversare a legii, fără acea calibrare.

### 8.2. Un rezervor care se umple în timp ce se golește

În combustibil, un nucleu rezultat dintr-o transformare poate fi el însuși radioactiv. Îl numim nucleu fiică, iar pe cel din care provine îl numim părinte. Succesiunea acestor transformări formează un **lanț de dezintegrare**. Să vedem de ce activitatea unui component poate crește chiar dacă ai oprit producerea părinților.

```text
  Părinți P ─────► Fii F ─────► Produs stabil
              intră         ies
```

Presupunem că fiecare părinte produce exact un fiu din specia urmărită. Notăm cu \(P\) și \(F\) populațiile medii și cu \(\lambda_P,\lambda_F\) ratele individuale. Pentru părinte ai numai ieșiri. Pentru fiu trebuie să scazi din intrări ieșirile lui proprii.

\[
\frac{dP}{dt}=-\lambda_P P,\qquad
\boxed{\frac{dF}{dt}=\lambda_P P-\lambda_F F}.
\]

Închipuie-ți două specii ipotetice cu aceeași rată \(\lambda\) ca iodul. Acesta este un exercițiu despre o succesiune posibilă de rate, fără să atribuim xenonului stabil o dezintegrare. Începi cu \(400\) de părinți și niciun fiu. La început termenul de ieșire al fiilor e zero, deci numărul lor crește.

Poți calcula și forma curbei fără să știi să rezolvi ecuații diferențiale. Într-un interval scurt de lungime \(\Delta s\) în jurul momentului \(s\) se nasc aproximativ \(\lambda P_0e^{-\lambda s}\Delta s\) fii. Până la momentul final \(t\), din acea grupă rămâne fracția \(e^{-\lambda(t-s)}\). Înmulțești și se întâmplă ceva util.

\[
\lambda P_0e^{-\lambda s}\Delta s\cdot e^{-\lambda(t-s)}
=\lambda P_0e^{-\lambda t}\Delta s.
\]

Momentul nașterii a dispărut din produs. La început se nasc mulți, dar au mult de așteptat. Spre final se nasc puțini, dar supraviețuiesc mai ușor. Adună contribuțiile. Duratele lor însumate dau \(t\), deci \(F(t)=P_0\lambda t e^{-\lambda t}\).

```svg
<svg viewBox="0 0 640 322" role="img" aria-label="Populația intermediară crește de la zero, atinge un maxim și apoi scade">
<path class="ajutor" d="M60 40 V270 H600"/>
<path class="ajutor punctat" d="M60 215 H580 M60 160 H580"/>
<polyline class="linie" points="60.00,270.00,61.30,268.49,62.60,266.99,63.90,265.52,65.20,264.07,66.50,262.64,67.80,261.22,69.10,259.83,70.40,258.46,71.70,257.11,73.00,255.77,74.30,254.46,75.60,253.16,76.90,251.88,78.20,250.63,79.50,249.38,80.80,248.16,82.10,246.96,83.40,245.77,84.70,244.60,86.00,243.45,87.30,242.31,88.60,241.20,89.90,240.10,91.20,239.01,92.50,237.94,93.80,236.89,95.10,235.85,96.40,234.83,97.70,233.83,99.00,232.84,100.30,231.87,101.60,230.91,102.90,229.97,104.20,229.04,105.50,228.12,106.80,227.23,108.10,226.34,109.40,225.47,110.70,224.62,112.00,223.77,113.30,222.94,114.60,222.13,115.90,221.33,117.20,220.54,118.50,219.77,119.80,219.00,121.10,218.26,122.40,217.52,123.70,216.80,125.00,216.09,126.30,215.39,127.60,214.70,128.90,214.03,130.20,213.36,131.50,212.71,132.80,212.08,134.10,211.45,135.40,210.83,136.70,210.23,138.00,209.64,139.30,209.05,140.60,208.48,141.90,207.92,143.20,207.37,144.50,206.83,145.80,206.30,147.10,205.79,148.40,205.28,149.70,204.78,151.00,204.29,152.30,203.81,153.60,203.34,154.90,202.89,156.20,202.44,157.50,202.00,158.80,201.56,160.10,201.14,161.40,200.73,162.70,200.33,164.00,199.93,165.30,199.55,166.60,199.17,167.90,198.80,169.20,198.44,170.50,198.09,171.80,197.75,173.10,197.41,174.40,197.08,175.70,196.76,177.00,196.45,178.30,196.15,179.60,195.85,180.90,195.57,182.20,195.29,183.50,195.01,184.80,194.75,186.10,194.49,187.40,194.24,188.70,193.99,190.00,193.75,191.30,193.52,192.60,193.30,193.90,193.08,195.20,192.87,196.50,192.67,197.80,192.47,199.10,192.28,200.40,192.10,201.70,191.92,203.00,191.75,204.30,191.58,205.60,191.42,206.90,191.27,208.20,191.12,209.50,190.98,210.80,190.84,212.10,190.71,213.40,190.58,214.70,190.46,216.00,190.35,217.30,190.24,218.60,190.14,219.90,190.04,221.20,189.94,222.50,189.86,223.80,189.77,225.10,189.69,226.40,189.62,227.70,189.55,229.00,189.49,230.30,189.43,231.60,189.38,232.90,189.33,234.20,189.28,235.50,189.24,236.80,189.20,238.10,189.17,239.40,189.15,240.70,189.12,242.00,189.10,243.30,189.09,244.60,189.08,245.90,189.07,247.20,189.07,248.50,189.07,249.80,189.07,251.10,189.08,252.40,189.09,253.70,189.11,255.00,189.13,256.30,189.15,257.60,189.18,258.90,189.21,260.20,189.24,261.50,189.28,262.80,189.32,264.10,189.36,265.40,189.41,266.70,189.46,268.00,189.51,269.30,189.57,270.60,189.63,271.90,189.69,273.20,189.76,274.50,189.83,275.80,189.90,277.10,189.97,278.40,190.05,279.70,190.13,281.00,190.21,282.30,190.30,283.60,190.38,284.90,190.47,286.20,190.57,287.50,190.66,288.80,190.76,290.10,190.86,291.40,190.96,292.70,191.07,294.00,191.17,295.30,191.28,296.60,191.40,297.90,191.51,299.20,191.63,300.50,191.74,301.80,191.87,303.10,191.99,304.40,192.11,305.70,192.24,307.00,192.37,308.30,192.50,309.60,192.63,310.90,192.76,312.20,192.90,313.50,193.04,314.80,193.18,316.10,193.32,317.40,193.46,318.70,193.61,320.00,193.75,321.30,193.90,322.60,194.05,323.90,194.20,325.20,194.36,326.50,194.51,327.80,194.67,329.10,194.82,330.40,194.98,331.70,195.14,333.00,195.30,334.30,195.47,335.60,195.63,336.90,195.79,338.20,195.96,339.50,196.13,340.80,196.30,342.10,196.47,343.40,196.64,344.70,196.81,346.00,196.99,347.30,197.16,348.60,197.34,349.90,197.51,351.20,197.69,352.50,197.87,353.80,198.05,355.10,198.23,356.40,198.41,357.70,198.60,359.00,198.78,360.30,198.96,361.60,199.15,362.90,199.34,364.20,199.52,365.50,199.71,366.80,199.90,368.10,200.09,369.40,200.28,370.70,200.47,372.00,200.66,373.30,200.85,374.60,201.04,375.90,201.24,377.20,201.43,378.50,201.63,379.80,201.82,381.10,202.02,382.40,202.21,383.70,202.41,385.00,202.61,386.30,202.81,387.60,203.00,388.90,203.20,390.20,203.40,391.50,203.60,392.80,203.80,394.10,204.00,395.40,204.20,396.70,204.40,398.00,204.61,399.30,204.81,400.60,205.01,401.90,205.21,403.20,205.41,404.50,205.62,405.80,205.82,407.10,206.03,408.40,206.23,409.70,206.43,411.00,206.64,412.30,206.84,413.60,207.05,414.90,207.25,416.20,207.46,417.50,207.66,418.80,207.87,420.10,208.07,421.40,208.28,422.70,208.49,424.00,208.69,425.30,208.90,426.60,209.10,427.90,209.31,429.20,209.52,430.50,209.72,431.80,209.93,433.10,210.13,434.40,210.34,435.70,210.55,437.00,210.75,438.30,210.96,439.60,211.17,440.90,211.37,442.20,211.58,443.50,211.79,444.80,211.99,446.10,212.20,447.40,212.40,448.70,212.61,450.00,212.82,451.30,213.02,452.60,213.23,453.90,213.43,455.20,213.64,456.50,213.84,457.80,214.05,459.10,214.25,460.40,214.46,461.70,214.66,463.00,214.87,464.30,215.07,465.60,215.27,466.90,215.48,468.20,215.68,469.50,215.89,470.80,216.09,472.10,216.29,473.40,216.49,474.70,216.70,476.00,216.90,477.30,217.10,478.60,217.30,479.90,217.50,481.20,217.71,482.50,217.91,483.80,218.11,485.10,218.31,486.40,218.51,487.70,218.71,489.00,218.91,490.30,219.11,491.60,219.30,492.90,219.50,494.20,219.70,495.50,219.90,496.80,220.10,498.10,220.29,499.40,220.49,500.70,220.69,502.00,220.88,503.30,221.08,504.60,221.28,505.90,221.47,507.20,221.66,508.50,221.86,509.80,222.05,511.10,222.25,512.40,222.44,513.70,222.63,515.00,222.83,516.30,223.02,517.60,223.21,518.90,223.40,520.20,223.59,521.50,223.78,522.80,223.97,524.10,224.16,525.40,224.35,526.70,224.54,528.00,224.73,529.30,224.91,530.60,225.10,531.90,225.29,533.20,225.48,534.50,225.66,535.80,225.85,537.10,226.03,538.40,226.22,539.70,226.40,541.00,226.59,542.30,226.77,543.60,226.95,544.90,227.13,546.20,227.32,547.50,227.50,548.80,227.68,550.10,227.86,551.40,228.04,552.70,228.22,554.00,228.40,555.30,228.58,556.60,228.75,557.90,228.93,559.20,229.11,560.50,229.29,561.80,229.46,563.10,229.64,564.40,229.81,565.70,229.99,567.00,230.16,568.30,230.34,569.60,230.51,570.90,230.68,572.20,230.85,573.50,231.03,574.80,231.20,576.10,231.37,577.40,231.54,578.70,231.71,580.00,231.88"/>
<text class="mic" x="75" y="38">Nuclee intermediare din 400 de părinți inițiali</text>
<text class="mic" x="24" y="165">200</text><text class="mic" x="24" y="220">100</text>
<text class="mic centru" x="60" y="290">0</text><text class="mic centru" x="190" y="290">T</text><text class="mic centru" x="320" y="290">2T</text><text class="mic centru" x="450" y="290">3T</text><text class="mic centru" x="580" y="290">4T</text>
<text class="mic centru" x="320" y="312">Timp de la separare</text>
</svg>
```

La prima înjumătățire rămân \(200\) de părinți și ai \(400\ln2/2\simeq138{,}63\) fii. Restul, \(400-200-138{,}63=61{,}37\), au trecut deja în produsul stabil, ca medie. Curba se întoarce când intrările egalează ieșirile. Pentru rate diferite, momentul \(s\) nu se mai simplifică. Aduni atunci grupele separat, exact cum ai aduna citirile unui senzor care înregistrează debite în timp.

## 9. De la o particulă la un impuls electric

Închide ochii și imaginează-ți traseul unui electron emis de iod. Pe drum trece pe lângă electronii atomilor din material. Prin interacțiunea electrică le transferă energie. Uneori electronul din atom trece pe o treaptă de energie mai mare și rămâne legat. Alteori primește suficient cât să scape. Al doilea proces este **ionizarea**. Ai creat o sarcină mobilă și ai lăsat un ion în urmă.

O particulă încărcată poate face multe asemenea transferuri succesive. O particulă alfa lasă de obicei ionizări foarte dese pe un traseu scurt. Un electron își schimbă direcția mai ușor în ciocniri și are un drum mai întortocheat. Contează unde începe drumul. Un strat exterior poate opri particulele alfa venite din afară, în timp ce o sursă ajunsă în interiorul corpului depune energie chiar lângă țesut. [EPA descrie diferențele de pătrundere](https://www.epa.gov/radiation/radiation-basics).

### 9.1. Cum lasă urme ceva fără sarcină

Fotonul gama poate parcurge o distanță fără să depună nimic, apoi poate interacționa într-un singur loc. În **efectul fotoelectric** dispare și eliberează un electron, după ce o parte din energie a plătit desprinderea acestuia. În **împrăștierea Compton** cedează o parte din energie unui electron și pleacă în altă direcție cu energie mai mică. La energie suficientă, în apropierea unui nucleu, poate apărea și o pereche electron–pozitron. Nucleul preia recul. În toate aceste cazuri ajungi din nou la particule încărcate care lasă urme. [Cursul AIEA despre interacțiunile radiației](https://nucleus.iaea.org/sites/nuclear-instrumentation/Shared%20Documents/Radiation%20Interactions/Radiation%20Interactions%20%20Lecture.pdf) urmărește aceste mecanisme.

Neutronul, tot fără sarcină, lovește nuclee și le pune în mișcare sau poate fi capturat de ele. Un nucleu pus în mișcare are sarcină și produce ionizări. Într-o ciocnire frontală ideală între obiecte de mase egale, unul oprit și celălalt în mers, ele își pot schimba vitezele între ele. Ai văzut probabil asta la bile de biliard. De aceea nucleul ușor de hidrogen, cu masa apropiată de cea a neutronului, îl poate încetini eficient. Vom regăsi ideea în apa reactorului.

### 9.2. Ce măsoară senzorul

Într-o cameră cu gaz, pui între doi electrozi o tensiune care conduce sarcinile de semne opuse în direcții opuse. Mișcarea lor produce un semnal în circuit. Dacă în intervalul de măsură colectezi mai multă sarcină, curentul mediu crește. Într-un contor Geiger, o ionizare poate declanșa o avalanșă de alte ionizări. Impulsul mare e ușor de numărat, dar amplitudinea lui spune prea puțin despre energia inițială.

Un **scintilator** este un material care răspunde la energia depusă printr-o licărire. Un senzor sensibil la lumină o transformă într-un impuls electric. Într-un detector cu semiconductor, energia creează direct purtători mobili de sarcină. Un electron poate pleca dintr-o legătură și locul liber rămas se comportă ca o sarcină pozitivă mobilă. Poți urmări mecanismul în [capitolul despre semiconductori](semiconductori.html) și compara [tipurile de detectoare](https://phys.libretexts.org/Bookshelves/College_Physics/College_Physics_1e_%28OpenStax%29/31%3A_Radioactivity_and_Nuclear_Physics/31.02%3A_Radiation_Detection_and_Detectors).

Să presupunem că pentru fiecare transformare a iodului apar în medie \(\varepsilon=10^{-5}\) impulsuri acceptate în aparatul nostru. Această **eficiență globală** aleasă pentru exercițiu include șansa de emisie pe ramura urmărită, direcția, interacțiunea în senzor și selecția electronică. Dacă ai o rată de fond \(r_f\) de la alte surse, rata totală observată \(r\) este, în regim ideal,

\[
r=r_f+\varepsilon\mathcal A,\qquad
\boxed{\mathcal A=\frac{r-r_f}{\varepsilon}}.
\]

La început, după scăderea fondului, ai \(10^{-5}\cdot400\cdot10^6=4\,000\) impulsuri pe secundă. După \(8{,}02\) zile ai \(2\,000\). Dacă muți senzorul și eficiența scade la jumătate, poți obține aceeași citire imediat. Dintr-o singură valoare nu poți deosebi schimbarea sursei de schimbarea montajului.

Mai ai o limitare familiară din robotică. După un impuls, aparatul are nevoie de un timp de revenire, numit **timp mort**. Dacă sosește alt eveniment prea repede, îl poți pierde. La rate mari, o citire care pare să se plafoneze poate fi o proprietate a electronicii. Verifică dacă modelul liniar mai descrie aparatul înainte să îl folosești în sens invers.

### 9.3. Ce înseamnă doza

Contorul îți spune câte impulsuri a acceptat. Pentru a afla ce s-a întâmplat într-un obiect, ai nevoie de energia rămasă în el. Definești **doza absorbită** \(D\) împărțind energia depusă \(E_{\rm dep}\) la masa \(m\) în care o mediezi. Un gray, scris Gy, este un joule pe kilogram.

Ia un bloc imaginar de material de \(0{,}50\,\mathrm{kg}\). Presupune că, în medie, din fiecare transformare a probei rămân în bloc \(0{,}10\,\mathrm{MeV}\). Este o ipoteză de calcul pentru un obiect inert. Nu am dedus-o din activitate și nu reprezintă o administrare medicală. Folosește numărul de transformări din prima înjumătățire.

\[
E_{\rm dep}\simeq1{,}9994\cdot10^{14}\cdot0{,}10\cdot
1{,}602176634\cdot10^{-13}\,\mathrm J\simeq3{,}203\,\mathrm J,
\]

\[
\boxed{D=\frac{E_{\rm dep}}m\simeq\frac{3{,}203}{0{,}50}\,\mathrm{Gy}
\simeq6{,}41\,\mathrm{Gy}}.
\]

Dacă fotonii traversează blocul fără interacțiune, energia lor nu intră în numărător. Dacă toată energia se oprește într-un strat subțire, media pe întregul bloc poate ascunde o doză locală mult mai mare.

Pentru protecția oamenilor contează și felul în care sunt grupate ionizările. Leziuni foarte apropiate în aceeași moleculă de ADN pot fi greu de reparat. În [ADN-ul și celula](adn.html) poți vedea ce informație trebuie păstrată când celula reface molecula.

În protecția radiologică, pentru fiecare țesut \(T\) aduni dozele absorbite de la tipurile de radiație \(R\), înmulțite cu ponderi \(w_R\). Obții doza echivalentă \(H_T\). Pentru doza efectivă \(E_{\rm ef}\) combini dozele echivalente cu alte ponderi \(w_T\), care reprezintă contribuțiile țesuturilor la riscul de referință. Semnul \(\sum\) îți cere să aduni câte un termen pentru fiecare indice.

\[
H_T=\sum_R w_R D_{T,R},\qquad E_{\rm ef}=\sum_T w_T H_T.
\]

Ambele se exprimă în sievert, Sv. Ponderile sunt convenții de radioprotecție. Doza efectivă permite comparații de expuneri în condiții definite și nu prezice evoluția unei persoane. Vezi [unitățile explicate de CDC](https://www.cdc.gov/radiation-health/about/how-to-measure-radiation.html) și [coeficienții ICRP](https://www.icrp.org/docs/P%20119%20JAICRP%2041%28s%29%20Compendium%20of%20Dose%20Coefficients%20based%20on%20ICRP%20Publication%2060.pdf).

| Întrebarea | Mărime | Unitate |
|---|---|---|
| Câte transformări se produc pe secundă? | Activitate | Bq |
| Ce energie rămâne pe kilogram? | Doză absorbită | Gy |
| Cum ponderăm doza pentru felul radiației? | Doză echivalentă | Sv |
| Cum combinăm contribuțiile țesuturilor? | Doză efectivă | Sv |

### 9.4. Timp, distanță și ecran

Poți deduce cele [trei principii de protecție explicate de NRC](https://www.nrc.gov/facilities-safety/radiation-protection/how-the-nrc-protects-you/minimize-your-exposure) din ceea ce ai calculat. Dacă doza primită pe secundă rămâne constantă, fiecare secundă adaugă aceeași cantitate. Înjumătățirea duratei înjumătățește doza. Pentru o sursă care se schimbă repede, aduni contribuțiile intervalelor scurte.

Dacă o sursă punctiformă emite egal în toate direcțiile, același număr de fotoni traversează sfere tot mai mari, presupunând că nimic nu îi absoarbe. Aria este \(4\pi r^2\). Un detector mic de arie fixă, orientat către sursă, primește o fracție proporțională cu \(1/r^2\). La distanță dublă primește un sfert. Regula se strică aproape de o sursă întinsă sau când contează mult radiația împrăștiată.

Într-un ecran uniform, fiecare strat subțire scoate din fasciculul direct o fracție aproape constantă din fotonii care ajung la el, pentru o energie dată. Recunoști demonstrația cu pașii de timp. Înlocuiești durata cu grosimea \(x\), iar rata pe secundă cu un coeficient pe unitate de lungime \(\mu\). Pentru intensitatea directă \(I\) obții

\[
I(x)=I_0e^{-\mu x},\qquad x_{1/2}=\frac{\ln2}{\mu}.
\]

Două grosimi de înjumătățire lasă un sfert din fasciculul direct. Un aparat care vede și fotonii împrăștiați poate indica mai mult. Materialul se alege după radiație. Pentru fotoni se folosesc inclusiv materiale dense, iar pentru încetinirea neutronilor sunt utile materiale bogate în hidrogen. Într-o instalație reală trebuie luată în calcul și radiația produsă când acești neutroni sunt capturați.

### 9.5. De ce iodul este util în medicină

Tiroida preia iod pentru producerea hormonilor. Dacă o parte din iod este radioactivă, distribuția sa oferă informații despre activitatea țesutului. O cameră gama poate selecta direcțiile din care vin fotonii cu ajutorul unei plăci cu canale. Fiecare canal lasă să treacă mai ales fotonii care vin de-a lungul lui. Din locurile în care apar impulsuri se construiește o imagine a distribuției. [Examinarea tiroidei](https://www.radiologyinfo.org/en/info/thyroiduptake) poate folosi diferiți trasori, adică substanțe pe care le urmărești prin radiația emisă.

În [tratamentul cu iod-131](https://www.iaea.org/sites/default/files/nuclear-medicine-for-diagnosis-and-treatment.pdf), electronii emiși depun energie aproape de locul unde s-a concentrat iodul. Același proces care făcea energetic importantă poziția unei surse interne permite direcționarea tratamentului. Activitatea administrată nu îți dă singură doza într-un organ.

Mai apare o ieșire din rezervor. Organismul poate elimina iodul înainte de dezintegrare. Dacă și eliminarea are rată fracționară constantă \(\lambda_b\), probabilitățile de pierdere într-un pas foarte scurt se adună. Rata efectivă devine \(\lambda+\lambda_b\). Înlocuind fiecare rată cu logaritmul lui doi împărțit la timpul corespunzător, obții \(1/T_{\rm ef}=1/T+1/T_b\). Într-un organism real pot exista mai multe compartimente cu schimburi între ele. Din acest motiv calculul pentru blocul inert rămâne un exercițiu de fizică.

## 10. Când un neutron face să apară alții

Întoarce-te la pastilă. Un neutron ajunge la un nucleu de uraniu-235 și este capturat. Ansamblul are acum \(236\) nucleoni și tot \(92\) de protoni. Legarea neutronului aduce energie de excitare. Imaginează-ți o picătură care începe să oscileze. La o deformare suficientă, respingerea electrică dintre părți învinge tendința suprafeței de a se contracta. Fragmentele se îndepărtează repede unul de altul.

Unul dintre [canalele de fisiune ilustrate în literatura de specialitate](https://world-nuclear.org/information-library/nuclear-fuel-cycle/introduction/physics-of-nuclear-energy) este

\[
{}^{235}_{92}\mathrm U+{}^1_0 n
\longrightarrow{}^{144}_{56}\mathrm{Ba}+{}^{90}_{36}\mathrm{Kr}
+2\,{}^1_0n.
\]

Verifică întâi nucleonii. Ai \(235+1=236\) la intrare și \(144+90+2=236\) la ieșire. Pentru sarcină ai \(56+36=92\). Bariul și criptonul din acest exemplu sunt doar una dintre multele împărțiri posibile. În special, numărul de neutroni emiși variază de la o fisiune la alta.

Fragmentele grele și încărcate pierd repede energie prin interacțiuni cu electronii materialului. Mișcarea ajunge în cele din urmă la atomii ceramicii. Când oscilațiile lor dezordonate devin mai intense, temperatura crește. O parte din energie pleacă prin neutroni și fotoni. O parte apare mai târziu, prin dezintegrări. Antineutrinii scapă aproape fără să încălzească centrala.

Pentru bilanțul aproximativ adoptăm \(200\,\mathrm{MeV}\) termici pe fisiune, valoare rotundă de ordinul [energiei medii de fisiune](https://world-nuclear.org/information-library/nuclear-fuel-cycle/introduction/physics-of-nuclear-energy). Separarea precisă între energia totală și căldura recuperată cere să scazi ce scapă, să adaugi energia capturilor ulterioare și să precizezi cât aștepți după oprire. Nu atribuim această medie exact canalului desenat.

\[
\boxed{q=200\cdot10^6\cdot1{,}602176634\cdot10^{-19}\,\mathrm J
\simeq3{,}20435\cdot10^{-11}\,\mathrm J}.
\]

### 10.1. O generație după alta

Neutronii eliberați pot porni alte fisiuni. Alții ies din regiunea activă sau sunt absorbiți fără să producă fisiune. O astfel de succesiune în care produșii pot declanșa din nou procesul se numește **reacție în lanț**. Spre deosebire de lanțul părinte–fiu, aici un eveniment poate avea mai mulți succesori care repetă același mecanism.

Notează cu \(n_g\) populația medie de neutroni din generația \(g\). Factorul efectiv de multiplicare \(k\) este raportul populației următoare la cea de acum, într-o descriere în care distribuția neutronilor s-a stabilizat. Dacă mediul rămâne același, înmulțești de fiecare dată cu același număr.

\[
n_{g+1}=kn_g,\qquad n_2=k(kn_0),\qquad
\boxed{n_g=n_0k^g}.
\]

Pornește cu 1 000 de neutroni, lasă \(k=1{,}00\) timp de 50 de generații, apoi încearcă \(0{,}98\) și \(1{,}02\) și compară capetele curbelor.

[[DEMO:reactor]]

```svg
<svg viewBox="0 0 640 370" role="img" aria-label="Trei evoluții ale populației medii de neutroni pe parcursul a cincizeci de generații">
<path class="ajutor" d="M60 26 V310 H560 M54 110 H60 M54 210 H60"/>
<polyline class="linie" points="60.00,210.00,70.00,212.00,80.00,213.96,90.00,215.88,100.00,217.76,110.00,219.61,120.00,221.42,130.00,223.19,140.00,224.92,150.00,226.63,160.00,228.29,170.00,229.93,180.00,231.53,190.00,233.10,200.00,234.64,210.00,236.14,220.00,237.62,230.00,239.07,240.00,240.49,250.00,241.88,260.00,243.24,270.00,244.57,280.00,245.88,290.00,247.17,300.00,248.42,310.00,249.65,320.00,250.86,330.00,252.04,340.00,253.20,350.00,254.34,360.00,255.45,370.00,256.54,380.00,257.61,390.00,258.66,400.00,259.69,410.00,260.69,420.00,261.68,430.00,262.65,440.00,263.59,450.00,264.52,460.00,265.43,470.00,266.32,480.00,267.19,490.00,268.05,500.00,268.89,510.00,269.71,520.00,270.52,530.00,271.31,540.00,272.08,550.00,272.84,560.00,273.58"/>
<polyline class="ajutor" points="60.00,210.00,70.00,210.00,80.00,210.00,90.00,210.00,100.00,210.00,110.00,210.00,120.00,210.00,130.00,210.00,140.00,210.00,150.00,210.00,160.00,210.00,170.00,210.00,180.00,210.00,190.00,210.00,200.00,210.00,210.00,210.00,220.00,210.00,230.00,210.00,240.00,210.00,250.00,210.00,260.00,210.00,270.00,210.00,280.00,210.00,290.00,210.00,300.00,210.00,310.00,210.00,320.00,210.00,330.00,210.00,340.00,210.00,350.00,210.00,360.00,210.00,370.00,210.00,380.00,210.00,390.00,210.00,400.00,210.00,410.00,210.00,420.00,210.00,430.00,210.00,440.00,210.00,450.00,210.00,460.00,210.00,470.00,210.00,480.00,210.00,490.00,210.00,500.00,210.00,510.00,210.00,520.00,210.00,530.00,210.00,540.00,210.00,550.00,210.00,560.00,210.00"/>
<polyline class="linie2" points="60.00,210.00,70.00,208.00,80.00,205.96,90.00,203.88,100.00,201.76,110.00,199.59,120.00,197.38,130.00,195.13,140.00,192.83,150.00,190.49,160.00,188.10,170.00,185.66,180.00,183.18,190.00,180.64,200.00,178.05,210.00,175.41,220.00,172.72,230.00,169.98,240.00,167.18,250.00,164.32,260.00,161.41,270.00,158.43,280.00,155.40,290.00,152.31,300.00,149.16,310.00,145.94,320.00,142.66,330.00,139.31,340.00,135.90,350.00,132.42,360.00,128.86,370.00,125.24,380.00,121.55,390.00,117.78,400.00,113.93,410.00,110.01,420.00,106.01,430.00,101.93,440.00,97.77,450.00,93.53,460.00,89.20,470.00,84.78,480.00,80.28,490.00,75.68,500.00,70.99,510.00,66.21,520.00,61.34,530.00,56.37,540.00,51.29,550.00,46.12,560.00,40.84"/>
<text class="mic" x="70" y="23">Neutroni în medie</text>
<text class="mic" x="12" y="115">2 000</text><text class="mic" x="12" y="215">1 000</text>
<text class="mic" x="570" y="46">1,02</text><text class="mic" x="570" y="215">1,00</text><text class="mic" x="570" y="279">0,98</text>
<text class="mic centru" x="60" y="331">0</text><text class="mic centru" x="310" y="331">25</text><text class="mic centru" x="560" y="331">50</text>
<text class="mic centru" x="310" y="355">Generația</text>
</svg>
```

| \(k\) | Generația inițială | După 25 | După 50 |
|---:|---:|---:|---:|
| 0,98 | 1 000 | 603 | 364 |
| 1,00 | 1 000 | 1 000 | 1 000 |
| 1,02 | 1 000 | 1 641 | 2 692 |

Valorile sunt medii rotunjite. La \(k<1\) sistemul este **subcritic**, iar succesiunea se stinge în lipsa unei surse externe. La \(k=1\) este **critic**, adică își reproduce populația în medie. La \(k>1\) este **supracritic** și populația crește. Dacă dublezi populația de pornire la \(k=1\), menții noul nivel. Așadar \(k\) îți spune cum evoluează populația, dar pentru a afla puterea trebuie să știi și câte fisiuni ai în fiecare secundă.

### 10.2. De ce generațiile nu sunt secunde

Majoritatea neutronilor apar aproape imediat la fisiune. Unii produși ai fisiunii trec însă printr-o dezintegrare beta care lasă nucleul următor atât de excitat încât poate emite un neutron. Așteptarea are loc în nucleul precursor. După emisie, un asemenea **neutron întârziat** se deplasează după aceleași legi ca oricare altul.

Revino la rezervorul cu părinți. Când crește rata fisiunilor, cresc imediat nașterile precursorilor, însă numărul lor acumulat are nevoie de timp ca să se schimbe. Emisia întârziată depinde de acest inventar. În regimul obișnuit de control, neutronii imediați singuri nu susțin întreaga populație, iar contribuția întârziaților completează bilanțul. Așa apare o scară de timp pe care pot răspunde sistemele de reglare. [Explicația fizicii reactorului](https://world-nuclear.org/information-library/nuclear-fuel-cycle/introduction/physics-of-nuclear-energy) detaliază rolul precursorilor.

Dacă ai eticheta axa orizontală din desen cu secunde, ai pierde tocmai această fizică. Un calcul în timp urmărește simultan neutronii, mai multe familii de precursori, temperatura și modificarea proprietăților materialelor.

## 11. Cât arată contorul pentru o pastilă?

Recuperează din colțul tablei cele \(0{,}24\,\mathrm g\) de uraniu-235. Ai deja energia unei fisiuni. Îți lipsește numărul de fisiuni. Începe prin a număra atomii, exact cum ai afla câte șuruburi identice sunt într-o pungă dacă ai cunoaște masa unui lot și câte șuruburi conține.

### 11.1. De la grame la căldură

Un lot de un **mol** conține exact \(6{,}02214076\cdot10^{23}\) entități. Numărul lor pe mol se numește [constanta lui Avogadro](https://physics.nist.gov/cuu/pdf/wallet_2022.pdf), \(N_A\). Masa unui mol de atomi o găsești înmulțind masa unui atom cu numărul de atomi din lot. Cum \(N_A\cdot1\,\mathrm u\simeq1\,\mathrm{g/mol}\), numărul din tabelul de mase se păstrează practic când treci de la unități atomice la grame pe mol.

Împarte masa disponibilă la masa pe mol \(M\). Obții câți moli ai. Înmulțește cu numărul de atomi pe mol.

\[
N_{235}=\frac{m_{235}}M N_A
\simeq\frac{0{,}24}{235{,}0439301}\cdot6{,}02214076\cdot10^{23}
\simeq6{,}1491\cdot10^{20}.
\]

Aici cântarul și-a terminat treaba. Dacă scoți combustibilul mai devreme, din același inventar inițial obții mai puține fisiuni. Presupune că fracția \(f=0{,}50\) din nucleele urmărite suferă fisiune. Numărăm numai contribuția lor. În [combustibilul real](https://world-nuclear.org/information-library/nuclear-fuel-cycle/introduction/physics-of-nuclear-energy), unele capturi în uraniu-238 duc, prin dezintegrări beta, la plutoniu-239, care contribuie și el prin fisiuni.

\[
N_{\rm fis}=fN_{235}\simeq3{,}0746\cdot10^{20},\qquad
\boxed{E_{\rm term}=N_{\rm fis}q\simeq9{,}852\cdot10^9\,\mathrm J}.
\]

Ce ar spune cântarul din prima scenă? Numai căldurii care a ieșit îi corespunde o scădere de masă a cutiei de \(E_{\rm term}/c^2\simeq1{,}096\cdot10^{-7}\,\mathrm{kg}\), adică aproximativ \(0{,}110\,\mathrm{mg}\). Dacă au ieșit și antineutrini, trebuie să treci separat și energia lor în bilanț. Iar dacă pui pe cântar doar pastila, trebuie să ții socoteala tuturor particulelor intrate și ieșite.

### 11.2. Unde se întâlnesc cele două ape

Urmărește o picătură în [centrala cu apă sub presiune](https://www.nrc.gov/reactors/power/pwrs). Ea trece pe lângă tuburile fierbinți cu combustibil. Presiunea ridicată îi permite să rămână lichidă. Ajunge apoi într-un aparat numit generator de abur. Aici trece printr-un tub și cedează căldură prin peretele lui. Pe partea cealaltă fierbe **altă apă**, la presiune mai mică. Picătura ta se întoarce în reactor fără să fi trecut prin turbină.

```text
  reactor ───────► tuburi ───────► apă răcită
     ▲               │                 │
     ╰───────────────┼─────────────────╯
                     │ căldură prin metal
                     ▼
  apă ────────────► abur ──────► turbină ─────► generator
   ▲                                │
   ╰────────── condensator ◄────────╯
```

Aburul se destinde și împinge paletele turbinei. Axul rotește un magnet în raport cu bobinele generatorului. Când se schimbă câmpul magnetic care străbate o bobină, apare o tensiune între capetele ei. Cu circuitul închis poți trimite energie electrică spre consumatori. În condensator, aburul cedează căldură unei surse reci și redevine lichid. Pompa îl poate trimite din nou, sub formă de apă, spre generatorul de abur.

**Puterea** este energia transferată în unitatea de timp. Un watt înseamnă un joule pe secundă. Un kilowatt-oră este deci \(1\,000\cdot3\,600=3{,}6\cdot10^6\,\mathrm J\). Definim randamentul net \(\eta\) drept partea din căldura primită pe care centrala o livrează ca electricitate. Alegem pentru exercițiu \(\eta=0{,}33\), incluzând consumul propriu al centralei.

\[
E_{\rm el}=\eta E_{\rm term}\simeq3{,}251\cdot10^9\,\mathrm J,
\qquad \boxed{E_{\rm el}\simeq903\,\mathrm{kWh}}.
\]

La un consum constant de \(1\,\mathrm{kW}\), împarți energia la putere și găsești aproximativ \(903\) ore, adică \(37{,}6\) zile. Este o echivalență de consum. În centrală lucrează multe pastile simultan. Dacă înjumătățești fracția fisionată, înjumătățești energia atribuită pastilei, chiar dacă generatorul păstrează același randament.

## 12. Ce trebuie să mai funcționeze după oprire?

Imaginează-ți două ace pe panou. Unul îți arată câte fisiuni au loc pe secundă, celălalt temperatura combustibilului. La oprire, primul coboară repede. Poate al doilea să urce chiar atunci?

### 12.1. Două lucruri de reglat

În [reactorul cu apă ușoară](https://www.energy.gov/ne/articles/nuclear-101-how-does-nuclear-reactor-work), apa preia căldura și încetinește neutronii prin ciocnirile discutate la detector. Un material care îi încetinește se numește **moderator**. Pentru neutronii încetiniți crește șansa de a produce fisiune în uraniu-235. Barele de control conțin materiale care absorb neutroni. Când intră mai mult în zona activă, rămân mai puțini neutroni disponibili pentru generația următoare.

Gândește-te la reglarea vitezei unui motor. Citești senzorul, compari cu valoarea cerută și comanzi o schimbare care micșorează abaterea. Aceasta este o buclă de reacție negativă. Pentru a stabiliza puterea de fisiune după o creștere, trebuie să readuci \(k\) la unitate la noul nivel. Pentru oprire cobori sub unitate.

Acum privește al doilea ac. Numește \(U\) energia termică acumulată în combustibil. Într-un interval scurt \(\Delta t\), fiecare putere înmulțită cu durata îți dă o energie. Aduni puterea de încălzire imediată \(P_i\) și pe cea din dezintegrări \(P_d\), apoi scazi puterea evacuată \(P_r\).

\[
\boxed{\Delta U\simeq(P_i+P_d-P_r)\Delta t}.
\]

Folosește aici contribuțiile separate. Dacă ai pune întreaga căldură pe fisiune din bilanțul pastilei la termenul imediat, ai număra o parte din energie de două ori. Chiar cu \(P_i\) neglijabil, dacă \(P_d>P_r\), combustibilul acumulează energie. Câtă vreme rămâne în aceeași stare de agregare, temperatura lui crește.

### 12.2. Două accidente, două drumuri până la supraîncălzire

La [Cernobîl, în 1986](https://world-nuclear.org/information-library/safety-and-security/safety-of-plants/chernobyl-accident), moderatorul era grafitul. Când o parte din apa de răcire se transforma în abur, grafitul continua să încetinească neutronii, iar apa mai puțin densă absorbea mai puțini. În condițiile testului, efectul net a fost o creștere a ratei fisiunilor. Mai multă putere producea mai mult abur, care mărea din nou puterea. Aceasta este o buclă de reacție pozitivă.

O particularitate de proiectare a barelor a făcut ca la începutul opririi să crească local rata reacției. Creșterea bruscă a puterii a deteriorat combustibilul, apa s-a vaporizat violent și exploziile au distrus reactorul. Contează împreună proiectarea, starea reactorului și felul în care s-a desfășurat testul. Din simpla prezență a aburului nu poți deduce semnul reacției pentru orice reactor.

La [Fukushima Daiichi, în 2011](https://world-nuclear.org/information-library/safety-and-security/safety-of-plants/fukushima-daiichi-accident), reactoarele în funcțiune s-au oprit automat la cutremur. Valurile tsunami au inundat echipamente de alimentare electrică de rezervă. În unitățile grav afectate, răcirea a devenit insuficientă pentru căldura rămasă din dezintegrări. Apa a fiert, nivelul ei a coborât și combustibilul s-a supraîncălzit până la topire.

La temperatură ridicată, zirconiul din învelișul combustibilului a reacționat cu vaporii de apă, eliberând hidrogen. Amestecul de hidrogen și aer a explodat în clădiri. Energia acestor explozii a venit dintr-o reacție chimică. Poți acum identifica în ecuație ce s-a schimbat întâi în fiecare caz. La Cernobîl a crescut violent \(P_i\). La Fukushima s-a pierdut capacitatea de a menține \(P_r\) suficient de mare.

### 12.3. Ce rămâne în combustibil

Scoate imaginar din reactor tubul în care ai urmărit pastila. În el găsești uraniu rămas, fragmente de fisiune și nuclee grele apărute prin capturi și transformări succesive. Pentru fiecare specie \(j\), înmulțește activitatea \(\mathcal A_j\) cu energia medie \(q_j\) depusă local la o dezintegrare. Unitățile sunt transformări pe secundă înmulțite cu jouli pe transformare. Ai găsit puterea căutată.

\[
P_d(t)=\sum_j \mathcal A_j(t)q_j.
\]

Pentru blocul din exercițiul cu iod, puterea inițială era \(400\cdot10^6\cdot0{,}10\cdot1{,}602176634\cdot10^{-13}\simeq6{,}41\cdot10^{-6}\,\mathrm W\). După o înjumătățire contribuția iodului scade la jumătate. În combustibil, alte specii scad mult mai lent, iar unele încă se formează. Nu există un singur timp de înjumătățire al deșeurilor.

În [bazinele pentru combustibil uzat](https://www.nrc.gov/facilities-safety/storage-of-spent-nuclear-fuel/spent-fuel-storage-in-pools-and-dry-casks-key-points-and-questions-answers), apa preia căldură și atenuează radiația. După ce puterea termică a scăzut suficient, combustibilul poate trece în containere uscate care evacuează căldura prin circulația naturală a aerului la exterior. Pentru deșeurile cu viață lungă mai ai de rezolvat o problemă. Chiar când răcirea e ușoară, trebuie să împiedici materialul radioactiv să ajungă în apă și de acolo în organisme.

## 13. Cum ajungi pe aceeași curbă pornind din Soare?

Pune degetul la capătul din stânga al graficului energiei de legătură. Dacă unești nuclee ușoare, poți câștiga legătură pe nucleon. Ai însă o dificultate pe care neutronul trimis spre uraniu o ocolea. Acum ambele obiecte care se apropie au sarcină pozitivă.

### 13.1. Cum se apropie doi protoni

În centrul Soarelui, gravitația straturilor exterioare comprimă materia. La temperatura de acolo, electronii circulă liber printre nuclee. Un astfel de gaz cu sarcini mobile se numește **plasmă**. Particulele se ciocnesc și își schimbă energiile. La orice moment găsești și particule mult mai rapide decât media. Cu cât se apropie mai mult două nuclee, cu atât le rămâne o barieră mai îngustă de traversat prin efect tunel.

În [lanțul proton–proton din Soare](https://solar-center.stanford.edu/FAQ/Qfusion.html), doi protoni pot forma un nucleu de deuteriu, izotopul hidrogenului cu un proton și un neutron. Un proton trebuie să devină neutron prin interacțiunea slabă. Ies un pozitron și un neutrin. Acest pas rar limitează ritmul întregului lanț.

Urmărește una dintre căi. Deuteriul captează un proton și emite un foton. Obții heliu-3. Repetă drumul ca să ai doi asemenea parteneri. Când se unesc, lasă heliu-4 și dau înapoi doi protoni.

\[
\begin{aligned}
p+p&\to{}^2\mathrm H+e^++\nu_e,\\
{}^2\mathrm H+p&\to{}^3\mathrm{He}+\gamma,\\
{}^3\mathrm{He}+{}^3\mathrm{He}&\to{}^4\mathrm{He}+2p.
\end{aligned}
\]

Adună primele două rânduri luate fiecare de două ori și ultimul o dată. Deuteriul și heliul-3 se simplifică. Din cei șase protoni intrați recuperezi doi. Ai consumat patru pentru un nucleu de heliu-4. Pozitronii întâlnesc electroni și energia lor apare în fotoni. Neutrinii duc o parte din energie afară din Soare.

### 13.2. Ce ține locul gravitației în laborator

Într-un [tokamak](https://www.iter.org/machine/what-tokamak), plasma ocupă o regiune în formă de inel. Un câmp magnetic deviază o particulă încărcată perpendicular pe direcția ei de mișcare și pe câmp. Componenta vitezei de-a lungul câmpului rămâne liberă, iar cea transversală produce o rotație. Într-un câmp uniform ai vedea o elice. În aparat, liniile de câmp se răsucesc urmând inelul. Așa poți ține particulele fierbinți departe de perete un timp, deși ciocnirile și mișcările colective ale plasmei permit pierderi.

Alege acum doi izotopi ai hidrogenului care au deja neutroni. Deuteriul are unul, iar tritiul are doi. În [reacția deuteriu–tritiu](https://www.iter.org/sites/default/files/education/Loarte.pdf), obții

\[
{}^2\mathrm H+{}^3\mathrm H\to{}^4\mathrm{He}+n,\qquad
Q\simeq3{,}5+14{,}1=17{,}6\,\mathrm{MeV}.
\]

De ce ia neutronul partea mai mare? Privește dintr-un sistem în care impulsul total este zero. Produșii pleacă în sensuri opuse cu aceeași mărime a impulsului \(p\). La viteze suficient de mici față de \(c\), energia de mișcare este \(mv^2/2=p^2/(2m)\). Particula alfa, cam de patru ori mai grea, primește cam un sfert din energia neutronului. Tocmai partea ei, \(3{,}5/17{,}6\simeq20\%\), poate încălzi direct plasma prin ciocniri. Neutronul scapă din câmpul magnetic și poate încălzi materialul din jur.

### 13.3. Criteriul Lawson, dintr-o comparație de puteri

Cât de bine trebuie să păstrezi căldura pentru ca particulele alfa singure să înlocuiască pierderile? Numim această situație **aprindere**. Compară puterile într-un metru cub de plasmă uniformă, cu același număr de nuclee din fiecare izotop.

Dacă \(n\) este numărul total de ioni pe metru cub, ai \(n/2\) ioni de fiecare fel pe metru cub. Dublând numai numărul de proiectile, dublezi rata întâlnirilor. Dublând și numărul de ținte, o dublezi din nou. De aici vine produsul densităților. Pentru o pereche, imaginează-ți o arie eficace \(\sigma\) care ține cont de probabilitatea de reacție. La viteza relativă \(v\), într-o secundă mături un volum egal cu aria înmulțită cu drumul. Media produsului peste vitezele posibile, \(\langle\sigma v\rangle\), se măsoară în metri cubi pe secundă.

Înmulțești rata reacțiilor pe volum cu energia \(E_\alpha\) a particulei alfa, presupusă depusă integral în plasmă. Obții puterea de încălzire pe volum \(p_\alpha\).

\[
p_\alpha=\frac n2\frac n2\langle\sigma v\rangle E_\alpha.
\]

Pentru pierderi, pornește de la energia păstrată. Scriem \(\theta=k_BT\), unde \(T\) este aici temperatura absolută și \(k_B\) este constanta Boltzmann, care transformă temperatura în scară de energie. Într-un gaz ideal clasic, fiecare direcție de mișcare contribuie în medie cu \(\theta/2\) pe particulă. Luăm acest rezultat din statistica termică, fără demonstrația prin medierea vitezelor. Ai trei direcții, \(n\) ioni și tot atâția electroni pe volum pentru neutralitate. La aceeași temperatură rezultă o energie pe volum \(u=2n\cdot3\theta/2=3n\theta\).

Definește timpul de confinare a energiei \(\tau_E\) împărțind energia stocată la puterea pierdută. E timpul în care ai pierde rezerva actuală dacă pierderile ar rămâne constante. Puterea pierdută pe volum este deci \(u/\tau_E\). Cere ca încălzirea să o acopere, simplifică un \(n\) și înmulțește cu \(4\tau_E\).

\[
\frac{n^2}4\langle\sigma v\rangle E_\alpha\geq\frac{3n\theta}{\tau_E},
\qquad
\boxed{n\tau_E\geq\frac{12\theta}{\langle\sigma v\rangle E_\alpha}}.
\]

Este [criteriul Lawson pentru aprindere în acest model](https://www.precision.hep.phy.cam.ac.uk/wp-content/people/mitov/lectures/ParticleNuclearPhysics/Lecture_16_FissionFusion.pdf). Pentru exercițiu ia \(\theta=10\,000\,\mathrm{eV}\) și presupune o medie rotunjită de \(10^{-22}\,\mathrm{m^3/s}\). Exprimă și energia alfa în eV ca unitățile de energie să se simplifice.

\[
n\tau_E\geq\frac{12\cdot10\,000}{10^{-22}\cdot3{,}5\cdot10^6}
\simeq3{,}43\cdot10^{20}\,\mathrm{s/m^3}.
\]

La \(n=10^{20}\,\mathrm{m^{-3}}\) ai nevoie de aproximativ \(3{,}43\,\mathrm s\). Dacă înjumătățești densitatea, timpul cerut se dublează. Dacă schimbi temperatura, trebuie să recalculezi și media reacțiilor. Iar dacă folosești toți cei \(17{,}6\,\mathrm{MeV}\) în locul energiei alfa, presupui că neutronul s-a întors să încălzească plasma. Chiar și aprinderea lasă deschisă întrebarea de la contor. Ca să livrezi energie netă trebuie să scazi din producția generatorului consumul întregii instalații.

## 14. Înapoi la cântar

Acoperă cu mâna partea de jos a schemei. La fiecare săgeată întreabă-te dacă ai nevoie de o măsurătoare, de o ipoteză sau doar de o schimbare de unități.

```text
  6 g uraniu × 4 % ────────────────► 0,24 g de U-235
                                           │
                               ÷ (235,0439301 g/mol)
                               × (6,02214076 × 10²³ pe mol)
                                           ▼
                                  6,1491 × 10²⁰ nuclee
                                           │ × 0,50
                                           ▼
                                  3,0746 × 10²⁰ fisiuni
                                           │ × 200 MeV pe fisiune
                                           ▼
                                  9,852 × 10⁹ J termici
                                           │ × 0,33
                                           ▼
                                  3,251 × 10⁹ J electrici
                                           │ ÷ (3,6 × 10⁶ J/kWh)
                                           ▼
                                        903 kWh
```

Pe celălalt drum ai pornit de la o măsurătoare separată. Cei \(400\,\mathrm{MBq}\) de iod au devenit \(200\,\mathrm{MBq}\) în \(8{,}02\) zile. În blocul imaginar ai regăsit \(3{,}203\,\mathrm J\). Nu îi aduna la energia pastilei. Ai folosit proba ca să înțelegi cum se eliberează în timp o parte din căldura pe care bilanțul mediu o include deja.

| Ce urmărești | Relația de folosit |
|---|---|
| Inventar și rază | \(A=Z+N,\quad R=r_0A^{1/3}\) |
| Masa și energia | \(E_0=mc^2,\quad B\simeq[Zm_H+Nm_n-M_{\rm at}]c^2\) |
| Picătura | \(B=a_vA-a_sA^{2/3}-a_CZ(Z-1)A^{-1/3}-a_a(A-2Z)^2/A+\delta\) |
| Centrul văii, aproximativ | \(Z=A/[2+a_CA^{2/3}/(2a_a)]\) |
| Energia reacției | \(Q=(M_{\rm ini}-M_{\rm fin})c^2\) |
| Supraviețuire și datare | \(N=N_0e^{-\lambda t},\quad\lambda=\ln2/T,\quad t=-\ln f/\lambda\) |
| Activitate și detector | \(\mathcal A=\lambda N=(r-r_f)/\varepsilon\) |
| Populația intermediară | \(dF/dt=\lambda_P P-\lambda_F F\) |
| Eliminare biologică | \(1/T_{\rm ef}=1/T+1/T_b\) |
| Doze | \(D=E_{\rm dep}/m,\quad H_T=\sum_R w_RD_{T,R},\quad E_{\rm ef}=\sum_T w_TH_T\) |
| Distanță și ecran | \(I\propto r^{-2},\quad I(x)/I_0=e^{-\mu x},\quad x_{1/2}=\ln2/\mu\) |
| Generații | \(k=n_{g+1}/n_g,\quad n_g=n_0k^g\) |
| Pastilă și contor | \(N_{235}=m_{235}N_A/M,\quad E_{\rm el}=\eta fN_{235}q\) |
| Putere și răcire | \(P_{\rm med}=E/\Delta t,\quad P_d=\sum_j\mathcal A_j q_j,\quad \Delta U\simeq(P_i+P_d-P_r)\Delta t\) |
| Aprindere | \(u=3n\theta,\quad p_\alpha=n^2\langle\sigma v\rangle E_\alpha/4,\quad n\tau_E\geq12\theta/(\langle\sigma v\rangle E_\alpha)\) |

În rândul picăturii, \(a_v\) și \(a_s\) sunt coeficienții de volum și de suprafață din secțiunea 4.

Gândește-te iar la arcul comprimat din cutie. După ce s-a destins, găsești înăuntru aceleași spire. Cât timp căldura rămâne în cutie, cântarul nu se mișcă. În pastilă, locul arcului îl ia felul în care sunt legați nucleonii. După fisiune îi poți număra din nou, până la ultimul. **Ai tot atâtea piese, dar ți-ar trebui mai multă energie ca să le desfaci pe toate.** Diferența a pus în mișcare fragmentele, a încălzit apa și a învârtit turbina.
