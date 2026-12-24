# Cum nimerești din mers cu o turelă FTC

## 1. Ai pus ținta în centru. De ce a trecut bila pe lângă ea?

Privești terenul de sus. Robotul alunecă spre stânga și se întoarce. Pe ecran, linia trasată din turelă trece exact prin centrul porții. Apeși. Când vezi bila ieșind, robotul e deja în alt loc. Iar pe filmare observi ceva și mai interesant. Chiar dacă oprești filmul la desprindere și prelungești axa lansatorului până în poartă, bila poate trece pe lângă ea.

**De unde va pleca bila și ce viteză trebuie să-i dai acolo ca să ajungă în poartă?**

Pune degetul pe cele două intervale din desen.

```text
  starea citită         ultima atingere             poartă
        ●──────────────────────●───────────────────────●
        │   pe robot, L        │      în aer, T        │
        └──────────────────────┴───────────────────────┘
         unde va fi lansatorul?  ce mișcare ia bila?
```

**Latența** \(L\) acoperă timpul dintre momentul reprezentat de date și desprindere. Contează vechimea citirii, calculul, răspunsul mecanismelor și drumul bilei prin alimentator. Unele se petrec simultan. Măsoară intervalul întreg înainte să aduni timpi.

**Timpul de zbor** \(T\) începe la desprindere. Bila ia cu ea mișcarea pe care o avea lansatorul atunci. Dacă robotul frânează după aceea, bila își continuă drumul.

```text
  Poziție, orientare, viteze                  Poartă
               │                                 │
               ▼                                 │
  Unde va fi robotul la desprindere?             │
               │                                 │
               ▼                                 ▼
  De unde și cât de repede pleacă bila? ──► Ce drum are?
                                                 │
                    ╭────────────────────────────╯
                    ▼
           Încerc o distanță ◄──────────────╮
                    │                       │
                    ▼                       │
           Citesc durata zborului           │
                    │                       │
                    ▼                       │
           Corectez punctul de ochire ──────╯
                    │           repet până se potrivesc
                    ▼
           Direcție, turație, deschidere
                    │
                    ▼
           Verific mecanismele ──► Permit sau amân
```

Turela alege direcția în planul terenului. Volantul este roata care pune bila în mișcare. Îi comanzi turația în rotații pe minut, prescurtat RPM. Ghidajul reglabil de deasupra bilei, numit *hood*, îi schimbă ieșirea. Valoarea comandată servomotorului nu îți spune direct unghiul de plecare. Presiunea de contact și alunecarea pot schimba și viteza.

Vei întâlni șase nume pentru metode. Le folosim ca să organizăm explicația. Nu există aici o clasificare oficială sau șase sisteme independente. Uneori vei rescrie aceeași ecuație. Alteori vei adăuga informație pe care ecuația veche nu o avea.

## 2. De la poziția pe teren la unghiul turelei

### 2.1. Două unghiuri pentru aceeași direcție

Măsori distanțele în inch (in), timpul în secunde (s). Pe hartă, \(x\) crește spre dreapta și \(y\) în sus. Unghiurile cresc în sens invers acelor de ceasornic. Folosești odometria, adică estimarea deplasării din citirile senzorilor, ca să afli centrul \(C=(20,10)\) și orientarea înainte a robotului, numită *heading*, \(h=30^\circ\). Poarta este \(G=(50,50)\). Pentru început, axa turelei trece prin centru.

```text
  y
  ▲                         ● G(50, 50)
  │                       ╱ │
  │                     ╱   │
  │                   ╱     │ 40
  │                 ╱       │
  │               ╱         │
  │   C(20, 10) ●───────────● (50, 10)
  │                  30
  └────────────────────────────────────► x
```

Scazi plecarea din sosire pe fiecare axă. Săgeata \(G-C=(50-20,50-10)=(30,40)\) este un **vector**. Lungimea lui, scrisă cu bare duble, vine din triunghiul dreptunghic.

\[
D=\Vert G-C\Vert =\sqrt{30^2+40^2}=\sqrt{2500}=\boxed{50\ \mathrm{in}}.
\]

Înclinația față de axa \(x\) are tangenta egală cu urcarea împărțită la înaintare, \(40/30\). Funcția \(\operatorname{atan2}(y,x)\) reface unghiul păstrând semnele ambelor componente. Așa distinge săgeata spre poartă de una exact opusă, cu același raport.

Turela pornește cu zero pe direcția șasiului. Din unghiul pe teren \(\beta\) scazi partea parcursă deja de șasiu.

\[
\beta=\operatorname{atan2}(40,30)=53{,}130^\circ,\qquad
\boxed{q=\beta-h=23{,}130^\circ}.
\]

### 2.2. Cum transformi o urmă de pe teren în viteză

Presupune că acum \(0{,}02\) s centrul era la \((20{,}4,9{,}8)\), iar orientarea era \(29{,}1^\circ\). Simbolul \(\Delta\) înseamnă „valoarea nouă minus cea veche”.

\[
v_x=\frac{20-20{,}4}{0{,}02}=-20,\qquad
v_y=\frac{10-9{,}8}{0{,}02}=10,\qquad
\omega=\frac{30-29{,}1}{0{,}02}=45^\circ/\mathrm{s}.
\]

Ai obținut medii pe interval. Dacă micșorezi intervalul spre zero pe o traiectorie netedă, obții rata instantanee de schimbare, numită **derivată**. Așa citești \(v_x=dx/dt\). Pe robot lucrezi cu intervale finite.

Săgeata vitezei \(\mathbf v=(-20,10)\) in/s spune și încotro mergi. Lungimea \(\sqrt{(-20)^2+10^2}=22{,}361\) in/s îți spune doar cât de repede. Litera \(\omega\) descrie cât de repede te rotești.

Un radian este unghiul care taie pe cerc un arc cât raza lui. Un tur are lungimea \(2\pi\) ori raza, deci \(360^\circ=2\pi\) radiani. Rezultă \(\omega=45\pi/180=\pi/4\simeq0{,}785398\) rad/s. În Java, `RobotState` păstrează orientarea în radiani și viteza unghiulară în rad/s.

### 2.3. Ce înseamnă „stânga” când robotul se întoarce?

```text
        y teren
           ▲
  stânga ↖ │    ↗ înainte
          ╲│  ╱
           ●─────────────► x teren
```

Pe robot măsori înainte și la stânga. O săgeată de lungime unu înainte are pe teren componentele \((\cos h,\sin h)\). Acestea sunt lungimile orizontală și verticală cu semn ale săgeții. După un sfert de tur spre stânga, orizontala devine verticală, iar verticala devine orizontală cu semn schimbat. Obții \((-\sin h,\cos h)\).

Dacă avansezi cu \(f\) și mergi spre stânga cu \(l\), înmulțești fiecare săgeată cu partea ei și aduni.

\[
\boxed{v_x=f\cos h-l\sin h,\qquad v_y=f\sin h+l\cos h}.
\]

Invers, înmulțește prima egalitate cu \(\cos h\), a doua cu \(\sin h\) și adună. Termenii cu \(l\) dispar, iar \(\cos^2 h+\sin^2 h=1\) prin Pitagora. La fel izolezi \(l\).

\[
f=-20\cos30^\circ+10\sin30^\circ=-12{,}321,\quad
l=20\sin30^\circ+10\cos30^\circ=18{,}660.
\]

Mergi puțin înapoi și mult spre stânga robotului. Dacă primești deja vitezele terenului, o nouă rotație le strică. `StateEstimator.update` preia componentele direct și le compară în telemetrie cu diferențele de poziție împărțite la timp.

## 3. Unde vei fi când pleacă bila?

### 3.1. Position Prediction, predicția de ordinul întâi

Ține viteza constantă pe \(L=0{,}06\) s, ipoteza didactică pentru această lansare. Din \(v_x=\Delta x/L\) rezultă \(\Delta x=v_x L\). Aceeași înmulțire funcționează pentru \(y\) și unghi.

```text
   la desprindere ● (18,8 ; 10,6)
                  │ ╲
             +0,6 │   ╲
                  ●─────● acum (20 ; 10)
                    −1,2
```

Deplasarea centrului în avans se numește *Translational Lookahead*. Rotația calculată în avans este *Angular Lookahead*. Indicele \(L\) înseamnă „la desprindere”.

\[
\boxed{C_L=C+\mathbf vL=(20-20\cdot0{,}06,\ 10+10\cdot0{,}06)=(18{,}8,10{,}6)}
\]
\[
\boxed{h_L=h+\omega L=30^\circ+45^\circ\cdot0{,}06=32{,}7^\circ}.
\]

Spre poarta reală rămân \((31{,}2,39{,}4)\) in. Pitagora dă \(50{,}257\) in. Direcția devine \(51{,}625^\circ\), deci turela ar cere \(18{,}925^\circ\) dacă bila nu ar prelua viteza robotului. Dacă uiți doar rotația, greșești cu \(2{,}7^\circ\). Încă nu ai corectat deloc zborul.

### 3.2. Cât de departe privești în viitor?

Pentru o singură bilă, caută pe filmare momentul corespunzător datelor și ultimul contact. Pentru un mecanism care urmărește continuu o comandă, măsoară cu cât rămâne răspunsul lui în urmă. În `RobotState.predict` recunoști `heading + omega * dt`. În `MovingShooter` fiecare mecanism primește propria predicție.

| Constantă din `SwmConfig` | Valoare inițială | Ce anticipează |
|---|---:|---|
| `TURRET_LEAD_S` | 0,06 s | Direcția |
| `SHOOTER_LEAD_S` | 0,10 s | Turația |
| `HOOD_LEAD_S` | 0,10 s | Poziția ghidajului |

Acestea sunt estimări. De exemplu, `GATE_OPEN_MS` este deja \(70\) ms, adică \(0{,}07\) s între comanda porții de alimentare și pornirea transferului. Nu poți declara că \(0{,}06\) s este tot timpul de la apăsare la ieșire în acest mecanism. În plus, dacă frânezi, viteza veche nu mai descrie tot intervalul. Vom calcula eroarea la capitolul despre accelerație.

## 4. Ce viteză primește bila de la robot?

### 4.1. Velocity Compensation, sau mersul prin tren

Mergi pe culoarul unui tren. Față de scaune parcurgi o anumită distanță. Față de peron, în același timp ai parcurs și drumul trenului. Aduni deplasările ca săgeți, apoi împarți totul la același interval. Așa ajungi la adunarea vitezelor.

```text
                     ● capătul sumei
                    ╱▲
                   ╱ │ mers în tren
                  ╱  │
          start ●────●
                 tren
```

Numim \(P\) punctul de lansare, \(\mathbf U\) viteza lui pe teren și \(\mathbf u\) viteza orizontală dată bilei față de acel punct. Până introducem distanța dintre axă și centru, \(P=C_L\) și \(\mathbf U=\mathbf v\).

\[
\boxed{\mathbf v_{\rm bilă,teren}=\mathbf u+\mathbf U}.
\]

Fără rezistența aerului, pentru a parcurge săgeata \(\mathbf R=G-P\) în timpul \(T\), ai nevoie de \(\mathbf R/T\) pe teren. Scazi ce primești deja.

\[
\boxed{\mathbf u=\frac{\mathbf R}{T}-\mathbf U}.
\]

### 4.2. Cât mergi spre poartă și cât de-a curmezișul?

Izolează zborul punând temporar \(L=0\). Din \((30,40)\) faci o săgeată de lungime unu împărțind la \(50\). Ea îți arată direcția radială, adică spre poartă. Rotește-o spre stânga cu un sfert de tur pentru direcția tangențială, adică laterală.

\[
\mathbf e=(0{,}6,0{,}8),\qquad \mathbf n=(-0{,}8,0{,}6).
\]

```text
       stânga, n ↖       ↗ e, spre G
                   ╲   ╱
                     ● P
                   ╱
        înapoi   ↙
```

Ca la schimbarea axelor, înmulțești componentele corespunzătoare și aduni. Operația se numește **produs scalar**. De ce extrage exact bucata dorită? În \(\mathbf U=U_r\mathbf e+U_t\mathbf n\), înmulțirea scalară cu \(\mathbf e\) păstrează primul coeficient deoarece \(\mathbf e\cdot\mathbf e=1\), iar al doilea dispare deoarece \(\mathbf n\cdot\mathbf e=0\).

\[
U_r=(-20)\cdot0{,}6+10\cdot0{,}8=\boxed{-4\ \mathrm{in/s}},
\qquad U_t=(-20)(-0{,}8)+10\cdot0{,}6=\boxed{22\ \mathrm{in/s}}.
\]

Te îndepărtezi de poartă și aluneci spre stânga ei. În aceste axe viteza dorită pe teren este \((D/T,0)\), cu \(D=\Vert \mathbf R\Vert \). Trebuie să furnizezi \((D/T-U_r,-U_t)\). Direcția acestei perechi este unghiul de avans \(\delta\) față de poarta reală.

\[
\boxed{\delta=\operatorname{atan2}(-U_t,D/T-U_r)},\qquad
\boxed{\Vert \mathbf u\Vert =\sqrt{(D/T-U_r)^2+U_t^2}}.
\]

Împrumută pentru un moment \(T=0{,}646968\) s din calculul următor. Ai \(50/T\simeq77{,}284\) in/s, deci ceri \((81{,}284,-22)\) in/s. Obții \(\delta=-15{,}145^\circ\) și \(84{,}208\) in/s. Chiar și numai deplasarea laterală adaugă un pătrat la lungime. Dacă rotești turela păstrând viteza veche, o parte din ea se consumă pe anularea mișcării laterale și poți rămâne scurt.

### 4.3. Ce se întâmplă dacă axa turelei este în spatele centrului?

Reintroduci \(L=0{,}06\) s. Axa este la \(-2{,}6\) in înainte, deci în spate, fără deplasare laterală. Numim această deplasare *ofset*. Văzută de pe teren, săgeata de la centru la pivot este \(\mathbf r\).

```text
                     ↗ înainte
                   ● C la desprindere
                 ╱
               ╱ r
             ● P
              ╲
               ↘ viteză din rotație
```

\[
\mathbf r=-2{,}6(\cos32{,}7^\circ,\sin32{,}7^\circ)
\simeq(-2{,}188,-1{,}405),\quad P=C_L+\mathbf r=(16{,}612,9{,}195).
\]

Ține centrul fix o clipă. Când șasiul se rotește cu un unghi mic \(\Delta h\) în radiani, pivotul parcurge un arc de lungime \(\Vert \mathbf r\Vert \Delta h\) pentru rotație pozitivă. Împărțind la timp obții \(\Vert \mathbf r\Vert \omega\). Mișcarea e tangentă cercului, deci rotești raza cu un sfert de tur și înmulțești cu \(\omega\). Adaugi mișcarea centrului.

\[
\boxed{\mathbf U=\mathbf v+\boldsymbol\omega\times\mathbf r
=(v_x-\omega r_y,v_y+\omega r_x)}.
\]

Semnul \(\times\) notează produsul vectorial. Pentru rotație în plan îți ajunge regula din dreapta. În `ShotSolver.solve` o vezi drept `pvx = s.vx - s.omega * ry` și `pvy = s.vy + s.omega * rx`.

\[
\mathbf U\simeq(-20+0{,}785398\cdot1{,}405,\ 10-0{,}785398\cdot2{,}188)
\simeq\boxed{(-18{,}897,8{,}282)\ \mathrm{in/s}}.
\]

Folosim valorile nerotunjite în calcule. Componenta din rotație există inclusiv dacă centrul stă pe loc. Dacă ieșirea bilei e departe de pivot, mai ai o rază, de la pivot la ieșire. Pentru o ieșire rigidă pe turelă, rotești acea rază cu viteza unghiulară totală a turelei pe teren, adică rotația șasiului plus rotația relativă. Codul citit aproximează ieșirea prin pivot.

## 5. Cât stă bila în aer?

### 5.1. Time of Flight, două mișcări pe același ceas

Privește acum din lateral. Notează cu \(z\) înălțimea față de ieșire, cu \(u_z\) viteza inițială în sus și cu \(g\) mărimea accelerației gravitaționale. Pentru calcul alegem \(g=9{,}80665/0{,}0254\simeq386{,}089\) in/s², convertind din metri. Presupunem că platforma se mișcă orizontal.

```text
  z
  ▲                ●
  │            ╱       ╲
  │         ●             ● G
  │       ╱               │
  │     ╱                 │ înălțime H
  │   ●───────────────────┘
  └────────────────────────────► distanță orizontală
```

Fără aer, nimic nu schimbă viteza orizontală. În sus, după \(t\) secunde ai pierdut \(gt\) din viteză. Cum scăderea este uniformă, media dintre viteza de început și cea de sfârșit este \((u_z+u_z-gt)/2\). Înmulțești cu timpul.

\[
\mathbf p(t)=P+(\mathbf u+\mathbf U)t,\qquad
z(t)=u_zt-\frac{gt^2}{2}.
\]

La înălțimea porții \(H\), impui \(z(T)=H\). Înmulțești cu \(2g\), muți termenii și adaugi \(u_z^2\) ca să formezi un pătrat.

\[
g^2T^2-2gu_zT=-2gH,\qquad(gT-u_z)^2=u_z^2-2gH,
\]
\[
\boxed{T=\frac{u_z\pm\sqrt{u_z^2-2gH}}{g}}.
\]

Dacă sub radical ai un număr negativ, bila nu urcă destul. Păstrezi numai timpuri pozitive. Pentru o poartă deasupra lansatorului poți trece prin aceeași înălțime la urcare și la coborâre. Verifici și poziția orizontală la acel moment.

Facem un control al formulei pe aceeași lansare fără latență. Alegem **ipotetic** \(H=20\) in. Pentru durata \(0{,}646968\) s pe care o vom obține din tabel, ce viteză verticală ar fi compatibilă?

\[
u_z=H/T+gT/2\simeq155{,}807\ \mathrm{in/s}.
\]

Radicalul dă \(93{,}980\) in/s. Prin scădere obții \(0{,}160137\) s la urcare, prin adunare \(0{,}646968\) s la coborâre. Verifici înălțimea la coborâre, \(100{,}802-80{,}802=20\) in. Am reconstruit o traiectorie posibilă. Durata reală rămâne de măsurat.

Dacă știi viteza totală de ieșire \(s\) și unghiul de ridicare \(\alpha\), triunghiul vitezelor dă \(u_z=s\sin\alpha\) și \(\Vert \mathbf u\Vert =s\cos\alpha\). Pe robot cunoști mai întâi RPM și comanda ghidajului. De aceea e util să măsori direct zborul.

### 5.2. Cum transformi o problemă de mișcare într-una de ochire

Întoarce-te la vederea de sus. Din \(G=P+(\mathbf u+\mathbf U)T\) separi drumul primit de la robot.

\[
P+\mathbf uT=G-\mathbf U T,\qquad
\boxed{V=G-\mathbf U T,\quad d=\Vert V-P\Vert }.
\]

\(V\) este **ținta virtuală**. Dacă ai trage de pe loc cu aceeași reglare, ai vrea să ajungi la \(V\). În mișcare, contribuția \(\mathbf U T\) te duce de acolo la \(G\). Desenul adună săgeți. Bila parcurge o singură traiectorie.

```text
                     ● G
                      ╲
                       ╲  U T, din V spre G
                        ● V
                      ╱
                    ╱  u T
                  ╱
                ● P
```

Folosești un tabel de trageri de pe loc. La fiecare distanță citești împreună turația, poziția ghidajului și durata. Între rânduri parcurgi aceeași fracție din fiecare coloană. În afara lor păstrezi capătul apropiat.

| Distanță (in) | RPM | Hood | \(T\) (s) |
|---:|---:|---:|---:|
| 40 | 2300 | 0,485 | 0,55 |
| 45 | 2350 | 0,480 | 0,58 |
| 50,3 | 2400 | 0,460 | 0,62 |
| 56,5 | 2450 | 0,454 | 0,66 |

În secțiunea despre modelul empiric vei deduce regula de calcul dintre rânduri.

**Toți timpii sunt estimări din cod.** În `ShotTable` fiecare rând folosește `addEstimated`. Numărul de zecimale din calcule arată cât de precis rezolvi ecuația tabelului, nu cât de bine cunoști zborul.

### 5.3. Prima soluție, înlocuiești distanța cu cea recalculată

Ai nevoie de \(d\) pentru a citi \(T(d)\), dar ai nevoie de \(T(d)\) pentru a calcula \(d\). Denumește operația completă \(F\). Pentru a compara metodele, revino la pivot central și latență zero.

\[
F(d)=\Vert \mathbf R-\mathbf U T(d)\Vert 
=\sqrt{(30+20T(d))^2+(40-10T(d))^2}.
\]

Începi cu distanța reală \(d_0=50\). Între \(45\) și \(50{,}3\) ai parcurs \(5/5{,}3\) din interval. Durata este \(0{,}58+(5/5{,}3)\cdot0{,}04=0{,}617736\) s. Înlocuiești în radical și obții \(54{,}202335\) in. Acum citești între ultimele două rânduri.

| Pas | Încerci \(d\) | Citești \(T(d)\) | Rezultă \(F(d)\) |
|---:|---:|---:|---:|
| 0 | 50,000000 | 0,617736 | 54,202335 |
| 1 | 54,202335 | 0,645176 | 54,462802 |
| 2 | 54,462802 | 0,646857 | 54,478937 |
| 3 | 54,478937 | 0,646961 | 54,479937 |
| 4 | 54,479937 | 0,646967 | 54,479999 |
| 5 | 54,479999 | 0,646968 | 54,480003 |
| 6 | 54,480003 | 0,646968 | 54,480003 |

Când intrarea se reproduce la ieșire ai un **punct fix**. Repetarea \(d_{k+1}=F(d_k)\) se numește iterație de punct fix.

De ce merge aici? Cea mai mare schimbare a timpului pe inch, în valoare absolută, este \(m=\max(0{,}03/5,0{,}04/5{,}3,0{,}04/6{,}2)=0{,}007547\) s/in. Dacă schimbi distanța cu un inch, ținta virtuală se mută cel mult cu \(\Vert \mathbf U\Vert m\) inch. Distanța până la ea nu se poate schimba mai mult decât s-a mișcat ea însăși, fiindcă ai putea merge până la vechiul punct și apoi până la cel nou.

\[
\lvert F(a)-F(b)\rvert\le\Vert \mathbf U\Vert m\lvert a-b\rvert,\qquad
\boxed{\Vert \mathbf U\Vert m\simeq0{,}16876<1}.
\]

Fiecare diferență se micșorează cel puțin la fel de repede ca puterile acestui factor. Două soluții distincte nu pot rămâne la aceeași distanță după aplicarea funcției. Condiția este suficientă. Dacă factorul ajunge la unu sau îl depășește, pierzi garanția. Poți avea oscilații sau mai multe soluții, dar ele nu sunt obligatorii.

### 5.4. A doua soluție, înjumătățești intervalul

`ShotSolver` folosește **bisecția**. Măsori nepotrivirea \(f(d)=F(d)-d\), numită reziduu. La zero, \(f(0)\ge0\). Lungimea sumei a două săgeți nu le depășește suma lungimilor, așa că \(F(d)\le D+\Vert \mathbf U\Vert T_{\max}\). Alegi capătul de sus încă un inch mai departe.

\[
b=50+\sqrt{500}\cdot0{,}66+1=65{,}758049,\qquad f(b)<0.
\]

Tabelul unește rândurile fără salturi. Ca să treacă de la plus la minus, funcția continuă trebuie să atingă zero. Încerci mijlocul \(c=(a+b)/2\). Pentru plus păstrezi jumătatea dreaptă, pentru minus pe cea stângă. Dacă ai zero, ai terminat.

| Pas | \(a\) | \(b\) | \(c\) | \(f(c)\) |
|---:|---:|---:|---:|---:|
| 1 | 0 | 65,758049 | 32,879024 | +20,705022 |
| 2 | 32,879024 | 65,758049 | 49,318536 | +4,835614 |
| 3 | 49,318536 | 65,758049 | 57,538293 | −2,932432 |
| 4 | 49,318536 | 57,538293 | 53,428415 | +0,986571 |
| 5 | 53,428415 | 57,538293 | 55,483354 | −0,940994 |
| 6 | 53,428415 | 55,483354 | 54,455884 | +0,022624 |
| 25 | 54,48000063 | 54,48000455 | 54,48000259 | +0,00000056 |
| 26 | 54,48000259 | 54,48000455 | 54,48000357 | −0,00000035 |

După \(n\) pași lungimea este \((b_0-a_0)/2^n\). Aici după \(26\) pași cobori sub `TOLERANCE_IN`, adică \(10^{-6}\) in. `MAX_ITERATIONS` este \(60\). Codul mai cere un reziduu absolut sub \(0{,}01\) in. Bisecția găsește o rădăcină cu semne opuse la capete și continuitate. Verificarea `unique` cere separat garanția de unicitate din calculul anterior.

### 5.5. Trei feluri de a scrie aceeași corecție

\[
\boxed{d\simeq54{,}480,\quad T\simeq0{,}64697,\quad
V=(50+20T,50-10T)\simeq(62{,}939,43{,}530)}.
\]

Din \(P=(20,10)\) privești spre \(V\). Rezultă \(\operatorname{atan2}(33{,}530,42{,}939)\simeq37{,}985^\circ\), iar turela cere \(\boxed{7{,}985^\circ}\). Este și \(23{,}130^\circ-15{,}145^\circ\). Dacă ai folosi direct reglajul de pe loc pentru \(50\) in, ai ajunge în model la \(G+\mathbf U T(50)=(37{,}645,56{,}177)\).

Iată demonstrația într-un rând.

\[
\boxed{T\left(\frac{G-P}{T}-\mathbf U\right)
=(G-\mathbf U T)-P=G-(P+\mathbf U T)}.
\]

În cod, scăderea se vede în `vgx = goalX - cvx * shot.flightTime`, unde `cvx` este viteza pivotului pe axa \(x\) înmulțită cu factorul de compensare. Prima expresie compensează viteza. A doua mută ținta. Ultima mută pe hârtie punctul de plecare. Toate dau aceeași săgeată pentru **același** \(T\), aceeași viteză la desprindere și aceeași traiectorie verticală. În ultima variantă păstrezi orientarea de la lansare. Dacă mai rotești robotul cu \(\omega T\), ai introdus o mișcare pe care bila nu o mai urmează.

Aici merită corectată o generalizare. Chiar fără aer, dacă prima metodă păstrează \(T(50)=0{,}617736\) s, iar a doua caută timpul pentru distanța virtuală, alegi traiectorii diferite. Cu aer, adunarea vitezelor la desprindere rămâne valabilă. Drumul ulterior depinde de viteza față de aer, iar deplasarea suplimentară nu mai este în general \(\mathbf U T\). [NASA explică modelul fără aer și limitele lui](https://www1.grc.nasa.gov/beginners-guide-to-aeronautics/ballistic-flight-equations/). `SwmConfig.VELOCITY_COMP_GAIN` înmulțește corecția cu un factor inițial egal cu \(1\). Ajustarea lui după probe poate aproxima o abatere repetabilă, fără să descrie toate traiectoriile.

Reintrodu acum latența, încă fără ofset. În radical înlocuiești \((30,40)\) cu \((31{,}2,39{,}4)\). Rezultă \(d=55{,}111\) in, \(T=0{,}651038\) s, \(V=(63{,}021,43{,}490)\) și \(q=36{,}640^\circ-32{,}7^\circ=\boxed{3{,}940^\circ}\).

Pe terenul văzut de sus, schimbă pe rând \(v_x,v_y,\omega\) și latența, apoi oprește separat corecția de latență și cea de zbor și urmărește locul unde ajunge bila.

[[DEMO:swm]]

## 6. Ce se schimbă dacă frânezi înainte de lansare?

### 6.1. Acceleration Compensation și ordinele predicției

Pe axa \(x\) mergi cu \(-20\) in/s. Încearcă o frânare ipotetică. Accelerația, adică variația vitezei pe secundă, începe la \(a=+40\) in/s². Crește cu \(j=+100\) in/s³. Această variație a accelerației pe secundă se numește *jerk*. Menții \(j\) constant pe \(L=0{,}06\) s. Restul axelor rămân ca înainte.

```text
  viteză adăugată la accelerație constantă
  ▲
  │                     ● aL
  │                  ╱  │
  │               ╱     │
  │            ╱        │
  │         ╱           │
  │      ╱              │
  │   ╱                 │
  ●─────────────────────●──► timp
  0                     L
```

Într-o felie scurtă de timp, distanța este viteza înmulțită cu durata feliei. Pe grafic acesta este un dreptunghi îngust. Adunând dreptunghiurile găsești aria de sub linie. Sub axa timpului aria se scade.

La viteză constantă ai dreptunghiul \(vL\). Cu accelerație constantă mai ai triunghiul din desen, de bază \(L\) și înălțime \(aL\). Jumătate din dreptunghiul care îl cuprinde înseamnă \(aL^2/2\).

Cu \(j\) constant, accelerația adăugată la timpul \(t\) este \(jt\). Același triunghi, acum sub graficul accelerației, adaugă viteza \(jt^2/2\). Cum afli aria sub această curbă? Caută o deplasare care, împărțită în pași foarte mici, dă tocmai viteza aceea. Pentru o felie de durată \(\varepsilon\), desfă cubul.

\[
\frac{(t+\varepsilon)^3-t^3}{\varepsilon}
=3t^2+3t\varepsilon+\varepsilon^2.
\]

Când felia se micșorează spre zero rămâne \(3t^2\). Prin urmare \(jt^3/6\) crește cu rata \(3jt^2/6=jt^2/2\). De aici vine șesimea.

\[
\boxed{x_L=x+v_xL+\frac{aL^2}{2}+\frac{jL^3}{6}},\qquad
\boxed{v_{x,L}=v_x+aL+\frac{jL^2}{2}}.
\]

Ordinul este cea mai mare putere a timpului păstrată în poziție. Pleci de la \(20-20\cdot0{,}06=18{,}8\). Adaugi \(40\cdot0{,}06^2/2=0{,}072\), apoi \(100\cdot0{,}06^3/6=0{,}0036\) in.

| Ordin | Poziție \(x_L\) (in) | Viteză \(v_{x,L}\) (in/s) | Eroare absolută în poziție (in) |
|---|---:|---:|---:|
| 1 | 18,8000 | −20,00 | 0,0756 |
| 2 | 18,8720 | −17,60 | 0,0036 |
| 3 | 18,8756 | −17,42 | 0 |

Ultimul rând este exact doar pentru mișcarea presupusă. Observă cât de mică este schimbarea poziției față de importanța vitezei. În calculul țintei virtuale înmulțești eroarea de viteză cu întregul timp de zbor. După desprindere nu mai adaugi niciun termen din frâna robotului. Gravitația continuă să acționeze asupra bilei.

În `RobotState.predict`, `gx = ax * accelGain` intră atât în `0.5 * gx * dt * dt`, cât și în `vx + gx * dt`. `SwmConfig.ACCEL_COMP_GAIN` este implicit \(0\). Pentru \(1\) folosești toată accelerația estimată. Codul menține \(\omega\) constant și nu folosește jerk. Revenim la configurația implicită după această probă.

Urmărește robotul care frânează și compară predicțiile de ordinul 1, 2 și 3 cu poziția reală la desprindere.

[[DEMO:ordine]]

### 6.2. Când mai multă matematică face predicția mai slabă

Imaginează-ți trei citiri separate de \(\Delta t=0{,}02\) s la viteză constantă. Doar citirea din mijloc e prea mare cu \(0{,}02\) in. Prima diferență de poziții e prea mare, următoarea prea mică. Erorile vitezelor sunt \(+0{,}02/0{,}02=+1\) și \(-1\) in/s. Accelerația aparentă devine

\[
\frac{-1-(+1)}{0{,}02}=\boxed{-100\ \mathrm{in/s^2}}.
\]

Este efectul diferențierii de două ori a poziției brute. `StateEstimator` folosește viteza primită, o netezește, îi calculează diferența și netezește din nou accelerația. Diferențele pozițiilor servesc ca verificare.

Un **filtru trece-jos** lasă schimbările lente să treacă și reduce oscilațiile rapide. Dacă \(b\) e citirea nouă, \(y\) valoarea veche și \(\tau\) timpul care controlează netezirea, poți cere ca rata de schimbare să fie proporțională cu distanța rămasă până la citire.

\[
\frac{y_{\rm nou}-y}{\Delta t}=\frac{b-y_{\rm nou}}{\tau}
\quad\Longrightarrow\quad
\boxed{y_{\rm nou}=y+\frac{\Delta t}{\tau+\Delta t}(b-y)}.
\]

Cu `VELOCITY_FILTER_S` de \(0{,}04\) s avansezi cu \(0{,}02/(0{,}04+0{,}02)=1/3\) din diferență. Dacă citești brusc zero după \(-20\), afișezi încă \(-13{,}333\) in/s. Cu `ACCEL_FILTER_S` de \(0{,}10\) s accepți \(1/6\) din diferență.

Poți cuantifica întârzierea pentru o intrare care crește uniform cu \(c\) unități pe secundă. După stabilizare, ieșirea urcă și ea cu \(c\). Prima egalitate dă \(b-y_{\rm nou}=c\tau\), adică rămâi cu \(\tau\) secunde în urmă. Aici sunt două intervale pentru viteză și cinci pentru filtrul de accelerație luat separat. O frânare bruscă nu are o întârziere fixă universală. Verifică pe înregistrare înainte să activezi compensarea.

## 7. Cum legi fizica de volant și de ghidaj?

### 7.1. Empirical Model, înveți din probe

Un model empiric leagă direct ce poți măsura de ce poți comanda. Ții robotul pe loc, măsori distanța de la pivot, încerci perechi de reglaje și păstrezi combinațiile repetabile care intră în poartă cu traiectoria dorită. Înregistrezi și timpul pentru fiecare combinație. Lista ordonată se numește tabel de căutare, în engleză *lookup table* sau LUT.

```text
  2400 RPM               ?                    2450 RPM
     ●───────────────────◆────────────────────────●
    50,3                d                       56,5
     └──── cât ai mers ──┘
     └────────────── tot intervalul ──────────────┘
```

Dacă presupui o dreaptă între două rânduri \((d_a,y_a)\) și \((d_b,y_b)\), fiecare inch schimbă coloana \(y\) cu aceeași cantitate \((y_b-y_a)/(d_b-d_a)\). Înmulțești cu numărul de inch parcurși și adaugi valoarea inițială. Aceasta este **interpolarea liniară**.

\[
\boxed{\lambda=\frac{d-d_a}{d_b-d_a},\qquad
y=y_a+\lambda(y_b-y_a)}.
\]

Pentru \(d=54{,}480003\) in, \(\lambda=(54{,}480003-50{,}3)/6{,}2\simeq0{,}674194\). `ShotTable.get` aplică aceeași fracție fiecărei coloane.

| Coloană | Calcul | Rezultat |
|---|---|---:|
| RPM | \(2400+\lambda(2450-2400)\) | 2433,710 |
| Hood | \(0{,}460+\lambda(0{,}454-0{,}460)\) | 0,455955 |
| Timp | \(0{,}62+\lambda(0{,}66-0{,}62)\) | 0,646968 s |

Sub \(40\) in primești primul rând. Peste \(56{,}5\) in primești ultimul. Această limitare se numește *clamp*. A continua dreapta dincolo de capăt s-ar numi extrapolare. Nici păstrarea capătului, nici prelungirea dreptei nu demonstrează că poți înscrie de acolo.

Mută distanța între rânduri și apoi dincolo de ambele capete și urmărește simultan RPM, hood și timpul de zbor.

[[DEMO:tabel]]

### 7.2. Cum găsești de mână o curbă prin date imperfecte

În loc să unești fiecare pereche, poți alege un polinom care trece aproape de toate punctele. Aceasta este regresia polinomială. Începe cu un polinom de gradul întâi, o dreaptă. Pentru primele trei rânduri scade \(45\) din distanță și \(2350\) din turație ca să lucrezi cu numere mici. Numim diferențele \(X\) și \(Y\).

| \(X\) | \(Y\) | \(X^2\) | \(XY\) |
|---:|---:|---:|---:|
| −5 | −50 | 25 | 250 |
| 0 | 0 | 0 | 0 |
| 5,3 | 50 | 28,09 | 265 |
| **0,3** | **0** | **53,09** | **515** |

Ultimul rând conține sumele. Încearcă \(A+BX\). Eroarea pe un rând este \(e=A+BX-Y\). Erorile opuse s-ar anula dacă le-ai aduna direct. Metoda **celor mai mici pătrate** minimizează \(S=\sum e^2\), unde \(\sum\) cere să aduni toate rândurile.

Dacă muți dreapta în sus cu \(p\), fiecare pătrat crește cu \((e+p)^2-e^2=2pe+p^2\). Dacă \(\sum e\) ar fi diferită de zero, ai putea alege un \(p\) mic de semn opus și ai reduce suma. Deci la minim \(\sum e=0\). Dacă schimbi panta cu \(p\), modificarea pe rând este \(pX\), deci la fel trebuie să ai \(\sum Xe=0\). Odată anulați acești termeni, orice schimbare a ambilor coeficienți adaugă doar o sumă de pătrate.

\[
3A+0{,}3B=0,\qquad 0{,}3A+53{,}09B=515.
\]
\[
A=-0{,}1B,\quad (53{,}09-0{,}03)B=515,\quad
B=9{,}705993,\quad A=-0{,}970599.
\]

La \(45\) in dreapta cere \(2350+A=2349{,}029\) RPM. La \(54{,}480003\) in ar cere \(2350+A+B(54{,}480003-45)=2441{,}042\) RPM. Aici deja extrapolezi din cele trei puncte folosite. Pentru exemplul principal păstrezi tabelul complet.

Pentru o parabolă adaugi \(CX^2\) și condiția \(\sum X^2e=0\). Cu destui coeficienți poți reproduce până și fiecare greșeală de măsurare. Aceasta este **supraadaptarea**. Păstrează distanțe de test în afara datelor folosite la potrivire și verifică acolo erorile.

### 7.3. Cum înlocuiești estimările cu măsurători

Filmează din lateral astfel încât să vezi desprinderea și traversarea planului porții. Folosește timpul real al cadrelor. Dacă filmarea are ritm constant, împarte diferența indicilor cadrelor la numărul de cadre pe secundă. De exemplu, pentru o probă ipotetică de \(155\) intervale la \(240\) cadre/s, obții \(155/240=0{,}645833\) s. Un singur interval înseamnă \(1/240=0{,}004167\) s. Identificarea ambelor capete poate introduce eroare.

Repetă la aceeași reglare, păstrează valoarea din mijloc după sortare și notează împrăștierea. Nu porni cronometrul la apăsare. Ai include latența și ai compensa-o încă o dată. În `ShotTable` folosești `add` pentru date măsurate. Între rânduri, `a.measured && b.measured` cere ca ambele capete să fie măsurate.

## 8. Cum alegi mișcarea turelei când motorul are limite?

### 8.1. MPC, planifici mai mulți pași și execuți unul

Poți ști unghiul perfect fără să ai timp să ajungi la el. Controlul predictiv bazat pe model, prescurtat MPC, încearcă mai multe comenzi viitoare într-o copie matematică a mecanismului. Perioada privită înainte se numește orizont. O succesiune de comenzi este un plan. Îi dai o notă de penalizare, numită cost, și alegi cel mai mic cost dintre planurile permise.

```text
  măsori q, w ──► simulezi planurile ──► alegi costul minim
       ▲                                         │
       ╰──────── aplici doar prima comandă ◄─────╯
```

Pentru a izola motorul folosim o probă separată de geometria porții. Turela pornește cu unghiul \(q_0=0^\circ\) și viteza proprie \(w_0=0^\circ/\mathrm{s}\). Aici \(w\) este viteza turelei față de șasiu. La fiecare \(\Delta t=0{,}1\) s alegi accelerația \(u\) dintre \(-600,0,600\) grade/s². Impui \(|w|\le300^\circ/\mathrm{s}\). Triunghiul de la frânare dă modelul unui pas, cu ambele valori din dreapta luate înainte de pas.

\[
q'=q+w\Delta t+u\Delta t^2/2,\qquad w'=w+u\Delta t.
\]

Unghiul dorit la pasul \(k\) este \(r_k=10+4k\) grade, deci \(14,18,22\) grade. Penalizezi eroarea în grade la pătrat și adaugi un punct pentru fiecare comandă nenulă. Ponderea este o alegere în acest exemplu.

\[
J=\sum_{k=1}^{3}\left[(q_k-r_k)^2+(u_k/600)^2\right].
\]

### 8.2. De ce câștigă un plan care frânează?

Ai \(3\cdot3\cdot3=27\) planuri. Chiar și accelerând mereu în același sens ajungi la \(180^\circ/\mathrm{s}\), deci toate respectă limita. Scriptul de la finalul secțiunii 11.4 le enumeră pe toate. În tabel, \(+\) înseamnă \(600\), iar \(−\) înseamnă \(-600\).

| Plan | Unghiuri (grade) | Viteze (grade/s) | Cost |
|---|---|---|---:|
| \(+,+,-\) | 3, 12, 21 | 60, 120, 60 | **161** |
| \(+,+,0\) | 3, 12, 24 | 60, 120, 120 | 163 |
| \(+,+,+\) | 3, 12, 27 | 60, 120, 180 | 185 |
| \(+,0,+\) | 3, 9, 18 | 60, 60, 120 | 220 |
| \(0,+,+\) | 0, 3, 12 | 0, 60, 120 | 523 |

Refă planul câștigător. O comandă pozitivă adaugă \(600\cdot0{,}1=60^\circ/\mathrm{s}\) la viteză și \(600\cdot0{,}1^2/2=3^\circ\) peste drumul din inerție.

| Pas | Unghi | Viteză | Penalizare |
|---:|---|---|---|
| 1 | \(0+0+3=3\) | \(0+60=60\) | \((3-14)^2+1=122\) |
| 2 | \(3+6+3=12\) | \(60+60=120\) | \((12-18)^2+1=37\) |
| 3 | \(12+12-3=21\) | \(120-60=60\) | \((21-22)^2+1=2\) |

\[
\boxed{J=122+37+2=161,\qquad u_1=+600^\circ/\mathrm{s^2}}.
\]

La ultimul pas, fără frână ai ajunge la \(24^\circ\). Eroarea de două grade costă patru puncte. Frâna lasă o eroare de un grad și costă ea însăși un punct. Execuți acum doar prima accelerare. După \(0{,}1\) s măsori din nou și refaci întregul calcul cu țintele actualizate.

Schimbă viteza țintei și urmărește care dintre cele 27 de planuri devine cel mai bun și când începe frânarea.

[[DEMO:mpc]]

În codul analizat nu există MPC. `TurretAngleSelector` alege o poziție accesibilă, fără să simuleze accelerații viitoare. În FTC merită să încerci MPC când ai măsurat răspunsul motorului, vezi ratări repetate la schimbări de direcție sau lângă limite și calculul încape în fiecare ciclu. Dacă eroarea dominantă este timpul de zbor necunoscut, măsurarea lui are prioritate. Cu trei comenzi și \(N\) pași, enumerarea cere \(3^N\) planuri.

## 9. Cum legi totul într-o singură buclă?

> **Ce cod rulezi?** În `Tele` analizat, `getTurretPose` rotește ofsetul curent, `turret()` folosește `theta - robopose.heading()` plus o corecție laterală configurabilă, iar `shootcalc()` citește tabelul după distanța curentă până la poartă. Viteza apare în jurnal. Acest calcul de ochire nu anticipează desprinderea și nu mută ținta după timpul de zbor. Implementarea SWM descrisă aici este cea din `MovingShooter` și `ShotSolver`.

### 9.1. În ce ordine faci operațiile?

1. **Citești starea.** `StateEstimator` filtrează vitezele. Sub `SPEED_DEADBAND` de \(1{,}5\) in/s pune translația la zero, iar sub `OMEGA_DEADBAND` de \(0{,}04\) rad/s pune rotația la zero. Compară graficele vitezei cu cele deduse din poziție. Ca reper pentru convenții, [documentația WPILib pentru ChassisSpeeds](https://github.wpilib.org/allwpilib/docs/release/java/edu/wpi/first/math/kinematics/ChassisSpeeds.html) descrie explicit conversia `fromFieldRelativeSpeeds` din axele terenului în cele ale robotului.
2. **Prezici starea pentru fiecare mecanism.** `MovingShooter.update` calculează `aim`, `wheel` și `hood` cu timpii lor, apoi `now` din starea actuală. Apelul `ahead` face predicția înainte de eventuala anulare a vitezelor. De aceea oprirea compensării din această clasă păstrează avansul de poziție în comenzi.
3. **Calculezi pivotul și viteza lui** pentru fiecare stare. `ShotSolver` separă `goalDistance`, drumul real până la poartă, de `shotDistance`, distanța de reglare. Pentru pivot nemișcat sunt egale. Presupunem `forceMin=false`. Dacă forțezi primul rând, timpul este fix, iar `ShotReadiness` blochează în mod normal acea opțiune în mișcare.
4. **Rezolvi zborul și trimiți comenzile.** Alegi unghiul accesibil din `aim.turretDeg` plus corecția mecanică, apoi folosești `setTargetRPM(wheel.rpm)` și `setPos(hoodCommand)`. O comandă trimisă nu confirmă că mecanismul a ajuns.
5. **Verifici starea actuală.** `ShotReadiness.check` folosește `now` pentru convergență, unicitate, domeniu și erorile față de unghiul și RPM măsurate. Accesibilitatea vine din alegerea pentru `aim`. Verifică și limitele de mișcare. Nu există aici o comparație cu o poziție măsurată a ghidajului. Dacă se mișcă lent, măsoară timpul de stabilizare sau adaugă o verificare de poziție.
6. **Alimentezi la cerere.** În regim normal, `FeedController` așteaptă permisiunea, deschide poarta, așteaptă intervalul mecanic și pornește transferul dacă permisiunea rămâne valabilă. Poate întrerupe transferul când o pierde. Opțiunea `override` ocolește verificările. Nu o folosi ca dovadă că soluția este bună.

### 9.2. Câtă eroare poți accepta?

Privește un triunghi cu distanța reală \(D\) înainte și jumătatea lățimii utile \(b\) în lateral. Unghiul la lansator până la margine are tangenta \(b/D\). Cu ipoteza din `GOAL_HALF_WIDTH_IN`, \(b=3\) in, la \(50\) in ai \(\operatorname{atan2}(3,50)=3{,}434^\circ\). `turretToleranceDeg` limitează rezultatul între \(1{,}5^\circ\) și \(5^\circ\), folosind cel puțin un inch pentru distanță. Este o aproximație geometrică. Dispersia bilelor consumă și ea din lățimea utilă.

La pornire, `RPM_TOL_START` permite o eroare absolută de \(80\) RPM. `MAX_FIRE_SPEED`, `MAX_FIRE_OMEGA_DEG` și `MAX_FIRE_ACCEL` sunt \(30\) in/s, \(90^\circ/\mathrm{s}\) și \(60\) in/s². Când transferul merge deja, `HOLD_TOLERANCE_SCALE` de \(1{,}5\) relaxează pragurile de unghi, RPM și accelerație. Astfel, o oscilație mică lângă limita de pornire nu întrerupe imediat alimentarea.

### 9.3. Ce verifici când unghiul pare absurd?

| Simptom | Verificare |
|---|---|
| Corecția e aproape dublă | Dacă ai folosit \(V\), unghiul conține deja \(\delta\). Nu îl mai aduna. |
| Bila fuge și mai departe spre stânga | Pentru \(U_t>0\), componenta cerută lateral este \(-U_t\). |
| Eroarea se schimbă când întorci șasiul | Verifică axele vitezei și rotește ofsetul o singură dată. |
| Pivotul pare extrem de rapid | În produsul cu raza folosești \(0{,}785398\) rad/s, nu valoarea numerică \(45\). |
| La trecerea prin spate apare un salt | De la \(179^\circ\) la \(-179^\circ\), diferența brută este \(-358^\circ\). Adaugi un tur și rămân \(+2^\circ\). `Angles.wrap180` face această reducere. |
| Direcția există, dar motorul se oprește în limită | `TurretAngleSelector` caută un echivalent \(q+360^\circ k\) în cursă, aproape de comanda anterioară. Dacă lipsește, alege un capăt și raportează `reachable=false`. Reorientează șasiul. |
| Prima bilă cade scurt | Compară turația măsurată cu cea cerută chiar la transfer și verifică stabilizarea ghidajului. |

## 10. Cum verifici pe teren, fără să schimbi totul deodată?

Marchează poziția de lansare și filmează fiecare serie. Notează abaterea la stânga sau la dreapta privind spre poartă, apoi dacă bila a căzut scurt sau lung. Repetă mișcările în ambele sensuri, din aceeași zonă. O eroare care își schimbă semnul odată cu mișcarea indică altceva decât una care rămâne mereu pe aceeași parte.

| Probă | Ce izolezi | Dacă ratezi, de unde începi |
|---|---|---|
| Pe loc, la rândurile tabelului și între ele | Geometria și reglajul de bază | Abatere laterală constantă, verifică zero-ul turelei și coordonatele. Scurt sau lung, verifică RPM real, hood și rândul. |
| Doar rotație, centrul fix | Orientarea anticipată și viteza pivotului | Dacă eroarea se inversează cu rotația, verifică semnul lui \(\omega\), ofsetul și `TURRET_LEAD_S`. Cu pivot central dispare viteza din rotație, dar rămâne avansul unghiular. |
| Doar lateral față de poartă | Viteza tangențială și timpul de zbor | Dacă bila pleacă în sensul deplasării, corecția poate fi prea mică. În sens opus poate fi prea mare. Măsoară întâi \(T\) și viteza, apoi ajustează `VELOCITY_COMP_GAIN`. |
| Doar spre poartă, apoi înapoi | Viteza radială și alegerea distanței | Dacă treci lung la apropiere și scurt la retragere, verifică dacă citești tabelul la \(d\) și dacă volantul urmărește comanda la timp. |

La trecerea laterală, o eroare de latență și una de timp de zbor pot produce același tip de ratare. Folosește filmarea pentru a separa momentele. Abia după aceste probe combină deplasarea cu rotația și introdu frânări. Compară serii cu `ACCEL_COMP_GAIN` oprit și activat în aceleași condiții.

## 11. O lansare completă, de la citire la decizie

### 11.1. Ce comandă ai da acum?

Reiei starea inițială, cu viteze constante, fără corecție mecanică suplimentară și cu pivotul în spate. La \(0{,}06\) s ai \(C_L=(18{,}8,10{,}6)\), \(h_L=32{,}7^\circ\). Adaugi ofsetul rotit. Prin scădere din poartă obții

\[
P\simeq(16{,}612,9{,}195),\quad
\mathbf R\simeq(33{,}388,40{,}805),\quad D\simeq52{,}724\ \mathrm{in}.
\]

Viteza pivotului este \((-18{,}897,8{,}282)\) in/s. Încearcă direct timpul ultimului rând. Dacă rezultă o distanță peste capăt, tocmai ai verificat că tabelul îți va da înapoi același timp.

\[
V=(50,50)-0{,}66\mathbf U\simeq(62{,}472,44{,}534),
\]
\[
d=\Vert V-P\Vert \simeq\sqrt{45{,}860^2+35{,}339^2}
\simeq\boxed{57{,}896\ \mathrm{in}}.
\]
\[
q=\operatorname{atan2}(V_y-P_y,V_x-P_x)-h_L
\simeq37{,}617^\circ-32{,}7^\circ=\boxed{4{,}917^\circ}.
\]

Este cu \(1{,}396\) in peste ultimul rând. Timpul rămâne \(0{,}66\) s fiindcă tabelul se oprește acolo. Această soluție verifică ecuația programului. Nu ai demonstrat că reglajul de \(2450\) RPM și \(0{,}454\) poate acoperi distanța cerută.

| Ce incluzi | \(D\) real (in) | \(d\) de reglare (in) | \(T\) (s) | Turelă |
|---|---:|---:|---:|---:|
| Pe loc, pivot central | 50,000 | 50,000 | 0,617736 | 23,130° |
| Numai zborul, pivot central | 50,000 | 54,480 | 0,646968 | 7,985° |
| Latență și zbor, pivot central | 50,257 | 55,111 | 0,651038 | 3,940° |
| Latență, zbor și pivot decalat | 52,724 | 57,896 | 0,660000 | 4,917° |

### 11.2. Ce vede programul în același ciclu?

```text
  C (20 ; 10)     h 30°     v (−20 ; 10)     ω 45°/s
                         │
          ╭──────────────┼─────────────────╮
          ▼              ▼                 ▼
       acum           +0,06 s           +0,10 s
      control          turelă          volant, hood
          │              │                 │
          │        C (18,8 ; 10,6)         │
          │           h 32,7°              │
          │              ▼                 │
          │       P (16,612 ; 9,195)       │
          │       U (−18,897 ; 8,282)      │
          │              ▼                 │
          │       V (62,472 ; 44,534)      │
          ▼              ▼                 ▼
     d 57,372        d 57,896          d 58,254
     q 8,695°        q 4,917°          2450 RPM
     2450 RPM        T 0,66 s          hood 0,454
          │              │                 │
          ▼              ╰────────┬────────╯
  compari cu măsurători           ▼
  și limitele mecanice       trimiți comenzile
```

`REQUIRE_IN_RANGE` este activ, dar `RANGE_MARGIN_IN` este \(2\) in. Pragul de sus devine \(56{,}5+2=58{,}5\) in. Mai mult, verificarea se face pe `now`, cu \(d=57{,}372\) in și toleranță unghiulară \(3{,}277^\circ\). **Codul nu blochează această stare din motiv de distanță.** Fără unghiul și turația măsurate și fără limitele efective ale turelei nu poți afirma că alimentarea e permisă.

Pentru probe strict între rândurile calibrate, pune marja la zero și verifică și distanțele prezise înainte de transfer. În această probă aș amâna lansarea până mă apropii sau măsor rânduri suplimentare.

### 11.3. Ce rol au cele șase metode?

| Metodă | Principiu | Rezolvă | Ce rămâne | Date | Calcul |
|---|---|---|---|---|---|
| Position Prediction | Avansezi poziția și unghiul | Latența | Zborul | Stare, \(L\) | Câteva operații |
| Velocity Compensation | Scazi viteza pivotului | Deriva și viteza cerută | Alegerea duratei | \(P,\mathbf U,G,T\) | Câteva operații |
| Time of Flight | Legi timpul de traiectorie sau de tabel | Distanța compatibilă cu durata | Calibrarea și aerul | Înălțime și viteză sau LUT | Formulă sau înjumătățiri repetate |
| Acceleration Compensation | Adaugi termeni de ordin superior | Viteza schimbată înainte de ieșire | Zgomotul și schimbările neprevăzute | Accelerație, eventual jerk | Puține operații și filtrare |
| Empirical Model | Măsori și interpolezi | Legătura cu mecanismele | Domeniul netestat | Trageri și timpi | Căutare în tabel sau polinom |
| MPC | Compari planuri permise | Urmărirea cu limite | Precizia fizicii și a senzorilor | Model, ținte, cost, limite | \(3^N\) planuri în exemplu |

### 11.4. Formulele la o privire

| Ce cauți | Relație |
|---|---|
| Viteză medie și rotație | \(\mathbf v=\Delta C/\Delta t,\quad\omega=\Delta h/\Delta t\) cu diferența unghiulară redusă |
| Grade în radiani | \(h_{\rm rad}=h_{\rm grade}\pi/180\) |
| Din robot în teren | \((f\cos h-l\sin h,f\sin h+l\cos h)\) |
| Din teren în robot | \((v_x\cos h+v_y\sin h,-v_x\sin h+v_y\cos h)\) |
| Poziție și orientare anticipate | \(C_L=C+\mathbf vL,\quad h_L=h+\omega L\) |
| Frânare pe fiecare axă | \(x_L=x+v_xL+aL^2/2+jL^3/6,\quad v_{x,L}=v_x+aL+jL^2/2\) |
| Filtrare | \(y'=y+\Delta t(b-y)/(\tau+\Delta t)\) |
| Pivot | \(P=C_L+\mathbf r,\quad\mathbf U=\mathbf v_L+\omega(-r_y,r_x)\) |
| Drum real | \(\mathbf R=G-P,\quad D=\sqrt{R_x^2+R_y^2}\) |
| Axe spre poartă | \(\mathbf e=\mathbf R/D,\quad\mathbf n=(-e_y,e_x)\) pentru \(D>0\) |
| Componente | \(U_r=\mathbf U\cdot\mathbf e,\quad U_t=\mathbf U\cdot\mathbf n\) |
| Viteză relativă și avans | \(\mathbf u=\mathbf R/T-\mathbf U,\quad\delta=\operatorname{atan2}(-U_t,D/T-U_r)\) |
| Ieșire | \(u_z=s\sin\alpha,\quad\Vert \mathbf u\Vert =s\cos\alpha\) |
| Zbor | \(\mathbf p=P+(\mathbf u+\mathbf U)t,\quad z=u_zt-gt^2/2\) |
| Timp la înălțimea \(H\) | \(T=(u_z\pm\sqrt{u_z^2-2gH})/g\) |
| Țintă virtuală | \(V=G-\mathbf U T(d),\quad d=\Vert V-P\Vert \) |
| Punct fix | \(d_{k+1}=F(d_k),\quad F(d)=\Vert \mathbf R-\mathbf U T(d)\Vert ,\quad\Vert \mathbf U\Vert m<1\) suficient |
| Bisecție | \(f(d)=F(d)-d,\quad c=(a+b)/2,\quad f(a)f(b)\le0\) cu funcție continuă |
| Unghi relativ | \(q=\operatorname{wrap}_{180}(\operatorname{atan2}(V_y-P_y,V_x-P_x)-h_L)\) în grade |
| Interpolare | \(y=y_a+(d-d_a)(y_b-y_a)/(d_b-d_a)\) |
| Regresie liniară | \(e=A+BX-Y,\quad\sum e=0,\quad\sum Xe=0\) |
| Durată filmată | \(T=(\text{cadru final}-\text{cadru inițial})/(\text{cadre pe secundă})\) |
| Modelul turelei | \(q'=q+w\Delta t+u\Delta t^2/2,\quad w'=w+u\Delta t\) |
| Costul planului | \(J=\sum_k[(q_k-r_k)^2+(u_k/600)^2]\) |
| Toleranță geometrică | \(\operatorname{atan2}(b,D)\) înainte de limitare |

Toate calculele paginii se pot reface cu scriptul de mai jos. Salvează-l ca `verifica_swm.py` și rulează `python3 verifica_swm.py`.

[[SCRIPT:verifica_swm.py]]

### 11.5. Ce să ții minte când închizi pagina

Imaginează-ți că mergi pe un trotuar rulant și vrei să arunci o hârtie mototolită într-un coș aflat lângă el. Cât îți ridici mâna, trotuarul te duce înainte. De acolo vei arunca. După ce deschizi degetele, hârtia are deja viteza trotuarului. De aceea țintești puțin înapoi. Dacă trotuarul se oprește imediat după aruncare, hârtia nu frânează odată cu tine.

**Până la desprindere urmărești robotul. Din clipa desprinderii urmărești bila.**
