# Înșelătorii crypto și protecție. Cine plătește câștigul lui Bogdan?

## 1. Prima retragere chiar a mers

Bogdan îi arată Anei două lucruri pe telefon. Pe un site scrie că a depus echivalentul a 1 000 de lei și că primește 1% pe zi. În aplicația băncii se vede o încasare de 347,85 lei după prima lună. Ana verifică extrasul împreună cu el. Banii chiar au intrat.

Acum Bogdan se gândește să aducă și economiile familiei. Pune degetul pe rândul din extras. „Dacă era o păcăleală, de ce m-au plătit?”

**Cum deosebești o afacere care a produs 347,85 lei de cineva care ți-a dat 347,85 lei din banii următorului venit?**

```text
              Cineva câștigă încrederea lui Bogdan
                              │
                              ▼
                 Bogdan trimite o plată
                              │
             ┌────────────────┴────────────────┐
             ▼                                 ▼
     Ce vede pe site                  Ce intră în casă
             │                                 │
     Câștig după câștig               Depuneri de la alții
             │                                 │
             └────────────────┬────────────────┘
                              ▼
                 Prima retragere reușește
                              │
                              ▼
                Tot mai mulți cer plata
                              │
                              ▼
              Banii se termină. Cifrele rămân.
```

Ține două foi pe masă. Pe prima scrii ce i se promite lui Bogdan. Pe a doua treci numai banii care intră și ies. Când vezi o captură de ecran, întreabă-te pe care foaie ai voie să o treci.

Dacă tocmai ai trimis bani sau ai dat cuiva acces, mergi direct la [prima oră după incident](#sectiunea-13). Calculele pot aștepta.

## 2. Ce se întâmplă când apeși „Trimite”

O criptomonedă este un bun digital. În exemplul nostru, transferurile sunt înscrise într-un registru public, în pagini legate între ele. Registrul se numește **blockchain**. O **adresă** indică destinația, iar **portofelul** e aplicația sau dispozitivul cu care autorizezi operații folosind un secret numit cheie privată. Ai mecanismul în [partea despre rețea](retea.html).

```text
 Bogdan ───► adresa din registru ───► cine controlează banii?
                    │
                    ▼
           Site-ul afișează un sold
```

Săgeata în jos e desenată de proprietarul site-ului. Registrul poate confirma transferul către o adresă. Proprietarul poate scrie ce vrea lângă numele lui Bogdan.

- **Plata rămâne.** După ce transferul devine definitiv în rețea, nu ai un buton prin care să-l anulezi singur. Destinatarul ar putea face o plată înapoi. O bancă sau un intermediar ar putea încă opri o operație aflată la ei în curs.
- **Vezi un pseudonim.** Adresa ține loc de nume. Poți urmări mișcarea banilor fără să știi din prima cine îi controlează.
- **Graba scurtează verificarea.** Când vezi un cronometru, ai tendința să întrebi cât timp mai ai. Ana întreabă de ce ar expira tocmai timpul de care ai nevoie ca să citești.
- **Complexitatea mută decizia la altcineva.** Dacă persoana care îți explică jargonul îți și dictează ce să apeși, ai pierdut ocazia de a verifica independent. Închide apelul înainte să deschizi aplicația.

Un grup întreg pare să câștige. Poate că citești mesaje de la conturi controlate împreună. Chiar și un prieten sincer poate arăta o încasare reală, exact ca Bogdan. Asta face prima retragere atât de convingătoare.

## 3. Prima foaie. Ce înseamnă 1% pe zi?

### 3.1. Din ce sumă iei procentul?

Presupunem că prețul în lei rămâne fix, că nu există comisioane și că tot câștigul zilei rămâne în cont pentru ziua următoare. Asta înseamnă **capitalizare**. Folosim un an de 365 de zile și luni de câte 30 de zile pentru plățile din poveste. Calculăm anul separat, fără retrageri.

```text
 Ziua de azi       Câștigul zilei        Ziua următoare
   1 000      +         10          ──►     1 010
   1 010      +         10,10       ──►     1 020,10
```

Un procent înseamnă o parte dintr-o sută. Notează rata zilnică prin \(r=1/100=0{,}01\), suma de pornire prin \(D\) și soldul după \(n\) zile prin \(S_n\). Mâine ai suma de azi plus câștigul calculat din ea. Scoate suma comună în fața parantezei.

\[
S_{n+1}=S_n+rS_n=S_n(1+r).
\]

Pleci de la \(S_0=D\). După o zi ai \(D(1+r)\), după încă una ai \(D(1+r)(1+r)\). Puterea numără de câte ori ai înmulțit.

\[
\boxed{S_n=D(1+r)^n}
\]

După o lună, scazi depunerea ca să găsești câștigul \(g\). Rotunjim la bani abia la plata fiecărui om.

\[
S_{30}=1\,000\cdot1{,}01^{30}\approx1\,347{,}85,
\qquad g\approx1\,347{,}85-1\,000=\boxed{347{,}85\text{ lei}}.
\]

### 3.2. Dacă Bogdan lasă totul acolo un an?

\[
1{,}01^{365}\approx37{,}783434,
\qquad S_{365}\approx\boxed{37\,783{,}43\text{ lei}}.
\]

Cât a câștigat în raport cu ce a depus? Mai întâi își scoate din calcul banii proprii. Apoi împarte diferența la depunere și o exprimă în procente.

\[
\frac{S_{365}-D}{D}\cdot100\%=
(1{,}01^{365}-1)\cdot100\%\approx\boxed{3\,678{,}34\%}.
\]

| Ce se întâmplă cu dobânda | Calcul pentru un an | Total promis, cu depunerea inclusă |
|---|---|---:|
| O scoți zilnic și o păstrezi separat | \(1\,000+365\cdot10\) | 4 650 lei |
| O lași să producă dobândă | \(1\,000\cdot1{,}01^{365}\) | 37 783,43 lei |

Ai verificat aritmetica reclamei. Mai ai de găsit o activitate care ar produce acel câștig inclusiv în zilele proaste. Dacă răspunsul e doar că un program secret garantează rezultatul, oprește-te. Dintr-un procent singur nu poți demonstra o fraudă. Pe foaia următoare vei vedea ce ar demonstra-o.

## 4. A doua foaie. Cine pune banii în casă?

### 4.1. Prima lună

O **schemă Ponzi** plătește pretinsele câștiguri ale participanților vechi din depunerile altora și ascunde sursa. Construiește o asemenea casă pe hârtie. Bogdan e printre primii 10 oameni. Fiecare depune 1 000 de lei. Presupunem că organizatorul a luat deja toate depunerile inițiale, deci în casă au rămas zero lei. De acum înainte lasă în casă tot ce intră. Nu există venit din afară.

La sfârșitul lunii fiecare om vechi scoate doar câștigul de 347,85 lei. Depunerea rămâne promisă integral. Cei noi intră chiar la plată și primesc primul câștig luna viitoare.

```text
 4 oameni noi ───► 4 000,00 lei în casă
                         │
              ┌──────────┴──────────┐
              ▼                     ▼
        3 478,50 lei            521,50 lei
       la cei 10 vechi          rămân în casă
```

Ai de plătit \(10\cdot347{,}85=3\,478{,}50\) lei. Cu 3 oameni strângi 3 000 și lipsesc 478,50. Cu 4 poți plăti și rămân \(4\,000-3\,478{,}50=521{,}50\) lei. Bogdan a încasat exact ce scria pe prima foaie. Acum vezi și de unde.

### 4.2. De câți oameni ai nevoie luna următoare?

Notează cu \(N\) numărul celor care au de încasat, cu \(C\) banii din casă înainte de noile depuneri și cu \(m\) numărul nou-veniților. Plata totală este \(P=Ng\). Adună ce ai cu ce primești. Ca să plătești integral, trebuie să ai cel puțin suma promisă.

\[
C+mD\ge P\quad\Longrightarrow\quad mD\ge P-C
\quad\Longrightarrow\quad m\ge\frac{P-C}{D}.
\]

Nu poți aduce o fracțiune de om. Semnele \(\lceil\ \rceil\) cer să rotunjești în sus la întreg. Dacă ai deja destul, alegi zero. După plată, numeri din nou banii și oamenii.

\[
\boxed{m_{\min}=\max\left(0,\left\lceil\frac{Ng-C}{D}\right\rceil\right)}
\]

\[
C'=C+mD-Ng,\qquad N'=N+m.
\]

Apostroful înseamnă „pentru luna următoare”. Ai acum \(10+4=14\) oameni. Lor le datorezi \(14\cdot347{,}85=4\,869{,}90\) lei. Scade ce ți-a rămas.

\[
4\,869{,}90-521{,}50=4\,348{,}40,
\qquad \lceil4{,}3484\rceil=5.
\]

Rămân \(521{,}50+5\,000-4\,869{,}90=651{,}60\) lei. Mută acest rest la începutul rândului următor.

| Luna | Oameni de plătit | Rest inițial (lei) | Plăți datorate (lei) | Noi necesari | Rest dacă vin toți (lei) |
|---:|---:|---:|---:|---:|---:|
| 1 | 10 | 0,00 | 3 478,50 | 4 | 521,50 |
| 2 | 14 | 521,50 | 4 869,90 | 5 | 651,60 |
| 3 | 19 | 651,60 | 6 609,15 | 6 | 42,45 |
| 4 | 25 | 42,45 | 8 696,25 | 9 | 346,20 |
| 5 | 34 | 346,20 | 11 826,90 | 12 | 519,30 |
| 6 | 46 | 519,30 | 16 001,10 | 16 | 518,20 |
| 7 | 62 | 518,20 | 21 566,70 | 22 | 951,50 |
| 8 | 84 | 951,50 | 29 219,40 | 29 | 732,10 |

### 4.3. Rupe lanțul în luna a patra

Ultimele rânduri sunt condiționale. În poveste, în luna a patra vin doar 8 oameni. Pune banii lor lângă restul din luna a treia.

\[
42{,}45+8\cdot1\,000=8\,042{,}45,
\qquad 8\,696{,}25-8\,042{,}45=\boxed{653{,}80\text{ lei lipsă}}.
\]

Dacă nimeni nu mai primește nimic din acel moment, Bogdan a scos deja \(3\cdot347{,}85=1\,043{,}55\) lei. Este pe plus cu 43,55 lei. Cel intrat acum a dat 1 000 de lei și n-a scos nimic. Amândoi pot spune adevărul despre aceeași platformă.

Ce s-ar schimba dacă organizatorul ar fi păstrat depunerile inițiale? Ar putea plăti mai mult timp. Pentru a vedea limita, imaginează-ți că toți își cer și depunerile. Chiar dacă niciun leu nu a fost luat de organizator, fiecare leu plătit drept câștig lipsește din suma necesară restituirii. Fiecare nouă depunere aduce exact cât adaugă la datoria de restituit. Gaura rămâne.

Mai poți demonstra ceva. Fără resturi și fracțiuni, pentru fiecare om vechi ai nevoie, în medie, de \(g/D=0{,}34785\) oameni noi pe lună. Aproximând restul cu zero, obții \(N'\approx1{,}34785N\). De aici vine creșterea accelerată. Dovada că schema nu poate continua la nesfârșit e și mai simplă. Într-o populație finită cu depuneri limitate, totalul încasabil e finit. Chiar și numai grupul inițial ar cere lunar aceeași sumă pozitivă la nesfârșit. La un moment dat cererile depășesc tot ce se poate încasa. Blocarea retragerilor poate ascunde momentul, fără să producă bani.

Încearcă să limitezi intrările și urmărește prima lună în care restul din casă nu mai acoperă diferența.

[[DEMO:ponzi]]

### 4.4. Când plata depinde de oamenii aduși de tine

Într-o **piramidă**, recompensa depinde în principal de recrutare. Într-un Ponzi poți fi plătit chiar dacă n-ai invitat pe nimeni. Cele două mecanisme pot apărea împreună.

```text
                 Bogdan                 1
               ╱        ╲
              ●          ●              2
             ╱ ╲        ╱ ╲
            ●   ●      ●   ●            4
```

Să presupunem că fiecare aduce câte 2 persoane. La nivelul \(j\), pornind de la nivelul zero, ai \(2^j\) oameni fiindcă dublezi fiecare rând. Pentru totalul \(T\), scrie suma o dată și încă o dată dublată. La scădere dispar termenii comuni.

\[
T=1+2+4+\cdots+2^j,\qquad 2T=2+4+\cdots+2^{j+1},
\qquad T=2^{j+1}-1.
\]

După 3 rânduri ai \(1+2+4=7\) oameni. Ultimii 4 sunt deja majoritari și nu au pe nimeni sub ei. Oricât prelungești desenul, ultimul rând are cu un om mai mult decât toate celelalte împreună. Cere să vezi cine ar plăti pentru produs dacă ar dispărea recompensele pentru înscrieri.

La [BitConnect, potrivit Departamentului Justiției din SUA](https://www.justice.gov/archives/opa/pr/crypto-fraud-victims-receive-over-17-million-restitution-bitconnect-scheme), încasările noi alimentau plățile prezentate drept profit al unui program de tranzacționare. [Promotorul Glenn Arcaro și-a recunoscut vinovăția](https://www.justice.gov/usao-sdca/pr/director-and-promoter-bitconnect-pleads-guilty-global-2-billion-cryptocurrency-scheme). La [OneCoin, cofondatorul Karl Sebastian Greenwood a fost condamnat](https://www.justice.gov/usao-sdny/pr/co-founder-multibillion-dollar-cryptocurrency-scheme-onecoin-sentenced-20-years-prison). Membrii primeau comisioane pentru recrutare, iar organizatorii stabileau prețul afișat al unei monede fictive.

## 5. Dacă pe ecran apare o monedă în locul dobânzii?

### 5.1. De ce prețul de pe ecran nu încape în buzunar

Ana reia momentul dinaintea depunerii. Ce s-ar întâmpla dacă, pentru aceiași 1 000 de lei, Bogdan ar primi unități digitale pe care le poate vinde? O astfel de unitate emisă printr-un program se numește **token**. Programul care aplică regulile în rețea se numește **contract inteligent**. Găsești detalii în [partea despre contracte](altcoin.html).

Unele schimburi se fac cu un rezervor comun. Pe o parte sunt tokenuri, pe cealaltă sunt unități de plată. Presupunem că fiecare unitate de plată valorează constant un leu. Capacitatea de a schimba fără să miști mult prețul ține de **lichiditate**.

Alegem [modelul cu produs constant](https://docs.uniswap.org/contracts/v2/concepts/protocol-overview/how-uniswap-works), fără comisioane, fără alți participanți în afara celor din desen și fără schimbări ale regulilor. În realitate există și alte formule, taxe și variații de preț. Vezi [partea despre piață](piata.html).

```text
                               Tokenuri       Lei echivalenți
 Înainte                         1 000             1 000
 Bogdan pune 1 000 lei             500             2 000
 Un deținător vinde 500          1 000             1 000
 Bogdan vinde cele 500           1 500               666,67
```

Notează cantitatea de tokenuri cu \(x\), rezerva de plată cu \(y\) și produsul lor cu \(k\). Regula aleasă cere ca \(xy=k\) după fiecare schimb. La început \(k=1\,000\cdot1\,000=1\,000\,000\). Dacă Bogdan pune \(D\) lei, rezerva devine \(y+D\). Ca produsul să rămână același, împarți la noua rezervă. Diferența dintre stocul vechi și cel rămas merge la Bogdan.

\[
x'=\frac{k}{y+D}=\frac{1\,000\,000}{2\,000}=500,
\qquad x-x'=1\,000-500=500.
\]

La vânzare, adaugi \(q\) tokenuri și faci același calcul pe coloana cealaltă. Notează plata primită prin \(V\). Înlocuiește \(k\) cu \(xy\) și adu la același numitor.

\[
V=y-\frac{k}{x+q}=\frac{y(x+q)-xy}{x+q}
=\boxed{\frac{yq}{x+q}}.
\]

Împarte la \(q\). Prețul mediu este \(y/(x+q)\). Dacă vinzi foarte puțin față de stoc, poți neglija acel adaos și citești prețul orientativ \(y/x\). Imediat după cumpărare acesta e \(2\,000/500=4\) lei. Ecranul poate evalua cele 500 de tokenuri la \(500\cdot4=2\,000\) lei. Vânzarea lor integrală chiar atunci ar aduce doar \(2\,000\cdot500/(500+500)=1\,000\) lei. Ca să primească 2 000 de lei ar trebui să golească toată rezerva de plată, iar produsul ar deveni zero.

### 5.2. Contează cine ajunge primul

Un deținător care avea deja 500 de tokenuri le vinde înaintea lui Bogdan. Încasează cei 1 000 de lei calculați mai sus. Nu-i știm costul de achiziție, deci nu-i știm profitul. Rezervorul a revenit la starea inițială. Acum vine rândul lui Bogdan.

\[
V=\frac{1\,000\cdot500}{1\,000+500}\approx333{,}33,
\qquad D-V\approx\boxed{666{,}67\text{ lei pierduți}}.
\]

Verifică ultima linie din desen. Din cei 1 000 de lei au rămas în rezervor aproximativ 666,67. Coincidența cu pierderea lui Bogdan ține de numerele alese. Dacă Bogdan vindea primul, ieșea la egalitate. Aceasta este o variantă a poveștii, deci nu aduna pierderea la rezultatul din schema Ponzi.

Când cineva promovează înșelător o monedă ca să împingă prețul în sus și apoi își vinde stocul celor atrași, ai un **pump and dump**. Un **memecoin** e o monedă în jurul unei glume sau al unui simbol popular. Popularitatea nu îți spune cât poți încasa. Nici o cădere de preț, luată singură, nu dovedește manipularea.

### 5.3. Ce se întâmplă dacă dispare rezervorul?

Într-un **rug pull**, inițiatorii pot retrage lichiditatea pe care o controlează și pleca cu bunurile din rezervor. Într-un **honeypot** poți cumpăra, dar regulile îți blochează vânzarea sau îți iau aproape tot prin taxe. În primul caz au dispărut rezervele din formulă. În al doilea, programul nici nu îți permite schimbul presupus de formulă.

Într-un **explorator**, adică un site care îți arată înregistrările publice, caută adresa exactă a contractului, confirmată separat. Verifică dacă sursa publicată corespunde programului instalat, cine poate modifica programul, emite unități noi, opri vânzări, schimba taxele ori excepta anumite adrese. Uită-te cine poate retrage rezervele și când. Câteva vânzări reușite pot aparține unor adrese exceptate. O sursă verificată îți spune ce cod citești, fără să îi garanteze siguranța. Dacă nu poți stabili ce drepturi păstrează administratorul, oprește-te. [Ghid despre verificarea contractelor](https://support.metamask.io/stay-safe/protect-yourself/how-to-tell-if-a-smart-contract-is-safe-to-interact-with/).

## 6. Cine îți cere acces și la ce?

### 6.1. Când „asistența” îți cere cele 12 cuvinte

După blocarea retragerii, Bogdan caută ajutor. Primește un mesaj cu sigla serviciului. Pagina arată identic, inclusiv greșeala de scriere pe care o ținea minte. Copierea paginii reproduce și greșeala.

**Phishing** înseamnă că cineva se dă drept o persoană sau un serviciu de încredere ca să te convingă să dezvălui ceva ori să autorizezi o operație. Verifică numele complet al site-ului în bara de adrese. Conexiunea criptată poate fi chiar cu impostorul. Intră dintr-un reper salvat și verificat anterior. Pentru aplicații, confruntă editorul și legătura indicată de producător. Refuză instalările primite în conversație și controlul de la distanță.

```text
 Parola aplicației ───► deschide copia de pe telefonul tău
 Fraza de refacere ───► poate reface cheile pe alt dispozitiv
```

Unele portofele îți dau la creare o **frază de recuperare**, o listă ordonată din care se pot reface cheile. [Standardul BIP 39](https://github.com/bitcoin/bips/blob/master/bip-0039.mediawiki) permite, între altele, 12 cuvinte. În exemplu nu există altă parolă suplimentară de recuperare. Cine copiază lista poate controla banii fără telefonul tău. Schimbarea parolei aplicației lasă copia lui funcțională.

**Nu comunica nimănui cuvintele.** Nici asistenței, nici Anei. Nu le introduce într-o pagină pentru verificare, pentru primirea unei plăți sau pentru deblocare. Le folosești numai când inițiezi tu refacerea într-un portofel autentic, pe un dispozitiv sigur, conform instrucțiunilor producătorului. [Exemple de uzurpare a identității](https://ethereum.org/security/scams/).

### 6.2. Când nu ți se cere niciun cuvânt

O **semnătură digitală** e dovada că ai autorizat cu cheia ta un anumit mesaj. Vezi [partea despre Bitcoin](crypto.html) pentru idee. Ce efect are mesajul depinde de programul care îl acceptă.

| Ce citești | Ce poate urma | Ce verifici înainte |
|---|---|---|
| Conectare simplă | Site-ul află adresa selectată | Domeniul și contul expus |
| Transfer | Bunurile pleacă spre o destinație | Rețeaua, bunul, destinatarul, suma și taxa |
| Aprobare, numită și approve | Un beneficiar poate muta ulterior tokenuri în limita permisă | Contractul tokenului, beneficiarul și plafonul |
| Permisiune semnată, numită și permit | Altcineva poate prezenta semnătura pentru a activa aprobarea | Aceleași câmpuri, termenul și contractul care verifică mesajul |

Imaginează-ți că Bogdan are cele 500 de tokenuri. O **aprobare** permite unui beneficiar, indicat prin câmpul *spender*, să cheltuiască din sold. În modelul obișnuit din [ERC-20](https://eips.ethereum.org/EIPS/eip-20), dacă soldul e \(B\) și limita rămasă e \(L\), nu se poate lua acum mai mult decât fiecare dintre ele. Alege valoarea mai mică.

\[
\boxed{M=\min(B,L)},\qquad \min(500,10)=10.
\]

Cu un plafon practic nelimitat pot fi expuse toate cele 500 și depunerile ulterioare ale aceluiași token în acel cont. Permisiunea nu dă automat acces la orice alt bun. La [ERC-2612](https://eips.ethereum.org/EIPS/eip-2612), termenul limitează prezentarea semnăturii. O aprobare activată la timp poate rămâne valabilă după acel termen.

Citește cererea în portofel, inclusiv acțiunile grupate. Compară fiecare câmp cu intenția ta. Dacă voiai doar să vezi soldul și apare un drept de cheltuire, refuză. Refuză și dacă vezi doar date pe care nu le poți interpreta. Absența unui comision imediat nu exclude un efect ulterior.

### 6.3. Cum retragi o permisiune

1. Închide pagina suspectă. Deschide independent secțiunea de permisiuni din portofel sau instrumentul de aprobări al exploratorului oficial al rețelei.
2. Selectează contul și rețeaua corecte. Identifică perechea formată din contractul tokenului și beneficiarul aprobării.
3. Alege revocarea. Pentru aprobarea obișnuită de mai sus, verifică în portofel că noua limită este zero pentru acea pereche. Confirmă numai operația înțeleasă. Ea poate costa o taxă de rețea.
4. După confirmare, recitește limita din registru. Repetă verificarea pentru celelalte conturi și rețele folosite.

Deconectarea site-ului nu șterge permisiunea. Revocarea nu aduce înapoi ce a plecat. O semnătură încă nefolosită poate lipsi din listă și poate activa ulterior o aprobare. Cere prin canalul oficial procedura de invalidare specifică mesajului. Dacă ai dezvăluit cheia, treci direct la măsurile pentru un portofel compromis. [Ghid de revocare](https://ethereum.org/en/guides/how-to-revoke-token-access/).

## 7. Ai verificat chiar adresa Anei?

Bogdan vrea să îi trimită Anei ce a recuperat. Găsește în istoric o adresă familiară. Cineva a făcut să apară acolo o operație nesolicitată cu o adresă asemănătoare. Capcana se numește **address poisoning**, adică poluarea istoricului cu o destinație înșelătoare.

```text
 Ce vezi prescurtat        Ce nu ai comparat
 AB…9F                     AB ──── mijlocul Anei ──── 9F
 AB…9F                     AB ──── alt mijloc ─────── 9F
```

Folosim doar fragmente fictive. O [adresă Ethereum](https://ethereum.org/en/developers/docs/accounts/) are după prefixul comun \(0x\) un șir de 40 de cifre în baza 16. Fiecare poziție poate fi una dintre cele 10 cifre obișnuite sau una dintre cele 6 litere de la A la F. Ignorăm diferența dintre majuscule și minuscule.

Dacă citești numai 2 caractere din față și 2 din spate, ai verificat \(h=2+2=4\) poziții. Pentru fiecare alegere la prima poziție ai 16 la următoarea. Înmulțești de câte ori alegi.

\[
16^h=16^4=65\,536,\qquad 40-4=36.
\]

Presupunând cifre independente și uniforme, doar un tipar dintre cele 65 536 corespunde capetelor fixate. Pentru o adresă luată la întâmplare, probabilitatea este \(1/65\,536\). Dar câte șiruri au exact acele capete? Fiecare dintre cele 36 de locuri necitite rămâne liber.

\[
\boxed{16^{36}\text{ șiruri cu aceeași prescurtare}}.
\]

Într-un istoric otrăvit, asemănarea a fost aleasă intenționat. Probabilitatea de mai sus nu măsoară siguranța plății tale.

Compară întâi capetele, apoi găsește prima diferență din mijloc înainte să alegi destinația.

[[DEMO:adrese]]

Mai sunt două locuri unde se poate schimba destinația. Un program rău intenționat poate înlocui textul din memoria temporară folosită la copiere. Un cod QR, desenul pătrat citit cu camera, poate ascunde o altă adresă sau o cerere de plată cu sumă inclusă. După lipire ori scanare, compară **toată** destinația, rețeaua și suma de pe ecranul final cu datele confirmate printr-un canal cunoscut separat. Dacă textul se schimbă la lipire, renunță la acel dispozitiv până e verificat.

## 8. Când mesajul chiar vine din contul Anei

Un cont furat păstrează conversațiile vechi. Întrebarea „ce am vorbit ieri?” poate avea răspunsul chiar acolo. Sun-o pe Ana pe un canal independent pe care îl cunoșteai deja.

**Autentificarea în doi factori**, prescurtată 2FA, cere dovezi din categorii diferite, de exemplu o parolă pe care o știi și o cheie fizică pe care o ai. Două parole sunt tot lucruri pe care le știi.

```text
 Numărul tău ───► altă cartelă ───► codul prin SMS ajunge acolo
       │
       └────────► telefonul tău pierde brusc serviciul
```

Într-un [SIM swap fraudulos](https://www.ic3.gov/PSA/2022/PSA220208), operatorul mută numărul pe o cartelă controlată de altcineva. Dacă numărul permite și resetarea parolei, aceeași pierdere afectează ambele bariere. Pierderea semnalului poate avea și cauze banale. Dacă primești simultan notificări de resetare, sună imediat operatorul de pe alt telefon și cere blocarea transferului și recuperarea numărului.

Protejează întâi e-mailul prin care recuperezi celelalte conturi. Preferă o cheie de securitate sau o cheie de acces legată de site. Un cod din aplicația de autentificare nu depinde de cartelă, dar poate fi divulgat pe o pagină clonată. Nu dicta coduri și nu accepta solicitări de conectare pe care nu le-ai pornit.

## 9. Cum ajungi să mai plătești după ce ai pierdut bani?

### 9.1. Relația se construiește înaintea ofertei

Întoarce-te la prima zi. Bogdan poate să fi cunoscut persoana cu mult înainte să audă de dobândă. Discutau despre familie și muncă. Când apare oferta, lui i se pare că evaluează un sfat de la un prieten. De fapt, trebuie să verifice cine controlează platforma. În frauda numită uneori *pig butchering*, apropierea îndelungată pregătește tocmai această confuzie.

```text
 Relație ──► depunere ──► câștig afișat ──► retragere mică
                                                 │
                                                 ▼
   Taxă nouă ◄── retragere blocată ◄── depunere mai mare
```

O [platformă falsă de tranzacționare](https://www.ic3.gov/PSA/2023/PSA230314) poate desena ordine, grafice și profituri fără să cumpere vreodată ceva. În acest caz e posibil să nu existe nici măcar alți depunători. Prima plată poate veni chiar din suma lui Bogdan. Un extras arată că s-au întors bani. Pentru a stabili sursa ai nevoie de evidențele încasărilor și plăților.

Acum i se cere o taxă separată ca să retragă. Bogdan se gândește că pierde tot dacă se oprește. Acoperă cu mâna soldul de pe ecran. Ce dovadă independentă ai că încă o plată îți dă dreptul să încasezi ceva? Păstrează cererea și verifică direct cu instituția invocată. Nu plăti pentru deblocare.

### 9.2. Alte pretexte, aceeași întrebare

| Ce vede Bogdan | Ce merită observat | Cum întrerupi cererea |
|---|---|---|
| Un premiu sau un *giveaway*, adică o distribuire gratuită | I se cere să trimită bani înainte sau să aprobe accesul la sold | Închide pagina și verifică anunțul prin canalul oficial |
| Un film în care o persoană cunoscută susține oferta | Un *deepfake* poate imita vocea și chipul. Chiar și o filmare reală poate fi scoasă din context | Caută confirmarea independentă a afirmației, fără să folosești codul din film |
| O [slujbă cu sarcini simple](https://www.ic3.gov/PSA/2024/PSA240604/) | Salariul crește pe ecran, dar i se cere o depunere pentru următoarea sarcină | Oprește plățile și verifică angajatorul prin datele publicate separat |

### 9.3. A doua înșelătorie

După pierdere apare un pretins investigator. Știe adresa și suma. Ana îi arată lui Bogdan că ambele se văd în registru. Poate fi chiar cineva din primul grup. O promisiune de recuperare garantată contra unui avans, o cerere de acces la telefon sau de divulgare a cuvintelor sunt motive să întrerupi discuția. Păstrează și această conversație pentru anchetă. [Avertismentul FBI pentru victime](https://www.ic3.gov/PSA/2023/PSA230824) explică ce informații ajută și de ce trebuie să te ferești de ofertele ulterioare.

## 10. Când cade o platformă, ce anume a cedat?

O platformă de schimb, numită și **exchange**, poate păstra bunurile clienților și ține soldurile într-o evidență internă. Dacă altcineva controlează cheile, depinzi de capacitatea și disponibilitatea lui de a procesa retrageri. Oprirea lor e un simptom. Cauza trebuie stabilită din probe.

| Caz | Ce arată documentul oficial american | Ce întrebare pui |
|---|---|---|
| [Mt. Gox, acuzațiile procurorilor](https://www.justice.gov/archives/opa/pr/russian-nationals-charged-hacking-one-cryptocurrency-exchange-and-illicitly-operating-another) | Procurorii descriu acces neautorizat și furt de bitcoin din portofelele platformei. Actul de acuzare nu stabilește vinovăția inculpaților. | Cine putea accesa cheile platformei? |
| [Terra, condamnarea lui Do Kwon](https://www.justice.gov/usao-sdny/pr/crypto-enabled-fraudster-sentenced-orchestrating-40-billion-fraud) | TerraUSD urmărea să păstreze paritatea cu dolarul. Kwon a prezentat înșelător eficiența mecanismului, ascunzând rolul intervenției unui partener în restabilirea parității. | Ce menține prețul când toți vor să iasă? |
| [Celsius, condamnarea lui Alex Mashinsky](https://www.justice.gov/usao-sdny/pr/founder-celsius-sentenced-12-years-fraud-and-market-manipulation) | Platforma folosea bunurile depuse pentru a produce venituri. Condamnarea privește frauda și manipularea prețului tokenului propriu. | Ce riscuri își asumă firma cu depunerile tale și ce declară public? |
| [FTX, condamnarea lui Sam Bankman-Fried](https://www.justice.gov/archives/opa/pr/samuel-bankman-fried-sentenced-25-years-his-orchestration-multiple-fraudulent-schemes) | Fondurile clienților au fost deturnate, inclusiv către firma afiliată Alameda Research. | Sunt bunurile clienților separate și disponibile pentru restituire? |

La Terra, gândește-te la promisiunea de a schimba o unitate instabilă pe o valoare echivalentă în altă monedă emisă de același sistem. Dacă tot mai mulți ies, se emit tot mai multe unități din cealaltă monedă. Dacă prețul ei cade, trebuie emise și mai multe pentru aceeași valoare. Aceasta este o descriere simplificată a riscului economic. Afirmațiile false despre felul în care a fost salvată paritatea sunt o chestiune separată.

La Celsius, un împrumut poate să nu fie rambursat la timp. La orice intermediar, poți avea de restituit bani azi și de încasat abia mâine. Ca să evaluezi o fotografie a rezervelor, cere și lista obligațiilor corespunzătoare. Îți amintești casa lui Bogdan? După prima plată avea bani în ea și totuși nu putea restitui depunerile.

## 11. Cum urmărești banii după ce au plecat?

O **punte** sau *bridge* leagă rețele diferite. Într-un model simplificat, blochează bunuri pe o rețea și permite emiterea unei reprezentări pe alta. Trebuie să poți avea încredere în dovada blocării și în regulile de eliberare a rezervelor.

La [puntea Horizon a rețelei Harmony](https://www.fbi.gov/news/press-releases/fbi-confirms-lazarus-group-cyber-actors-responsible-for-harmonys-horizon-bridge-currency-theft), FBI a atribuit furtul grupului Lazarus și a descris urmărirea unei părți din fonduri. Dacă rezerva dispare, ce mai primești la schimb pentru reprezentarea ei? În cazul [furtului de la platforma Bybit](https://www.fbi.gov/investigate/cyber/alerts/2025/north-korea-responsible-for-1-5-billion-bybit-hack), FBI a publicat adrese asociate fondurilor furate. Chiar dacă Bogdan își păzește perfect parola, există și riscul ca sistemul care păstrează bunurile să fie compromis.

```text
 Dovada plății lui Bogdan
            │
            ▼
   Adresă destinatar ───┬──► altă adresă ──► serviciu de schimb
                        │                           │
                        └──► altă adresă            ▼
                                           evidențe de cont
```

1. Bogdan păstrează rețeaua și identificatorul tranzacției, adică șirul după care o poți regăsi. Anchetatorul verifică în registru ora, bunul, suma și destinația.
2. Urmărește transferurile următoare. Dacă fondurile se împart, notează ramurile. Dacă se reunesc cu alte sume, simpla coincidență de valoare nu identifică proprietarul.
3. La o punte, caută înregistrările corespondente din ambele rețele. În interiorul unei platforme pot exista mutări invizibile publicului.
4. Prin procedurile legale aplicabile, anchetatorii pot cere date despre cont, acces și retrageri și pot solicita măsuri asupra fondurilor încă disponibile. Compară datele cu conversațiile și extrasele victimei.

Într-un [caz documentat de Departamentul Justiției](https://www.justice.gov/usao-ndca/pr/cyber-scam-organization-disrupted-through-seizure-nearly-9m-crypto), anchetatorii au urmărit transferuri și au pus sub sechestru fonduri. A identifica traseul, a indisponibiliza bani și a-i restitui victimei sunt etape diferite. Nu publica acuzații la adresa unei persoane doar fiindcă ai găsit o adresă într-un desen.

## 12. Ce pregătești înainte de o plată

### 12.1. Configurația de siguranță

1. Actualizează sistemul și aplicațiile. Elimină extensiile necunoscute. Salvează separat paginile oficiale verificate și contactele băncii și operatorului.
2. Pune parole diferite, generate într-un administrator de parole, la e-mail și la fiecare cont. Activează autentificarea în doi factori. Păstrează codurile de rezervă offline, separat de telefon.
3. Separă economiile de portofelul pentru interacțiuni curente. Folosește secrete de recuperare independente. Două conturi derivate din aceleași cuvinte cad împreună dacă lista se scurge. Nu conecta portofelul de rezervă la pagini primite prin mesaje.
4. Notează cuvintele în ordine, offline. Păstrează copii ferite de acces străin și de același incendiu sau accident. Evită fotografiile și sincronizarea automată. Verifică ordinea prin funcția oficială de verificare a copiei, fără să ștergi portofelul funcțional.
5. Activează alertele de acces și de plată. Revizuiește dispozitivele conectate și permisiunile. Stabilește dinainte cu Ana un canal separat pentru confirmarea cererilor neobișnuite.

### 12.2. Lista de la butonul „Trimite”

- Știu cui îi trimit și de ce? Am confirmat direct cu destinatarul prin date pe care le aveam deja?
- Dacă se invocă o firmă autorizată, coincid domeniul, datele de contact și serviciul cu cele din registrul autorității competente? O firmă reală poate fi imitată.
- Pot explica de unde vin banii promiși? Mi se cere să păstrez secretul, să mă grăbesc sau să aduc oameni?
- Am citit rețeaua, bunul, adresa completă, suma, taxa și orice drept acordat pe ecranul final?
- Îmi cere cineva cuvintele, un cod, controlul telefonului sau bani pentru a primi alți bani?

```text
 Există presiune, secrete cerute sau o taxă de deblocare?
      ├── Da ──► Oprește-te. Păstrează mesajele.
      └── Nu
           ▼
 Ai confirmat independent persoana și scopul?
      ├── Nu ──► Oprește-te. Sună printr-un canal cunoscut.
      └── Da
           ▼
 Înțelegi și recunoști fiecare câmp al operației?
      ├── Nu ──► Refuză semnarea.
      └── Da
           ▼
 Este un transfer legitim către o destinație nouă?
      ├── Da ──► Fă o probă mică și confirmă primirea.
      └── Nu ──► Verifică din nou scopul operației.
```

Pentru o plată legitimă către Ana, verifică mai întâi dacă serviciul acceptă suma de probă și rețeaua. Așteaptă ca Ana să confirme că poate folosi suma. Compară din nou toate câmpurile la plata următoare. Proba verifică traseul acelei plăți. Nu trimite o probă unui necunoscut ca să testezi dacă e cinstit. Bogdan tocmai a arătat de ce prima retragere te poate induce în eroare.

## 13. Prima oră după incident în România

**Oprește plățile și închide accesul de la distanță.** Dacă cineva îți controlează telefonul sau calculatorul, deconectează-l de la rețea. Folosește alt dispozitiv sigur. Nu aștepta să termini dosarul de probe ca să suni banca. Dacă poți, roagă o persoană de încredere să te ajute în paralel.

### 13.1. Alege măsura potrivită incidentului

| Ce s-a întâmplat | Ce faci imediat |
|---|---|
| Ai plătit prin bancă sau ai dat datele cardului | Sună la numărul de pe card sau din aplicația oficială. Cere blocarea accesului afectat, verificarea operațiunilor și, dacă mai e posibil, oprirea sau rechemarea transferului. Cere număr de caz. |
| Ai trimis printr-o platformă | Contactează serviciul antifraudă din aplicația autentică. Dă identificatorul plății și cere conservarea datelor și blocarea fondurilor dacă mai sunt sub controlul lor. |
| Ai pierdut numărul sau accesul la cont | Anunță operatorul și banca. Securizează e-mailul, schimbă parolele compromise, închide sesiunile străine, verifică redirecționările de e-mail și refă factorii de autentificare. |
| Ai semnat o aprobare suspectă | Verifică și revocă permisiunea din [secțiunea despre aprobări](#sectiunea-6-3). Pentru o semnătură nefolosită cere ajutor oficial fără să o publici. |
| Ai divulgat fraza sau cheia | Consideră compromise toate conturile derivate. Pe un dispozitiv sigur creează un portofel cu secret complet nou și protejează bunurile rămase prin transfer către el dacă poți face asta în siguranță. Nu alimenta repetat o adresă din care dispar automat banii. |

### 13.2. Păstrează probele și raportează

Scrie cronologia cu ora și fusul orar. Salvează conversațiile originale, profilurile, numerele, adresele site-urilor, confirmările bancare, rețeaua, tipul bunului, suma, adresele și identificatorii tranzacțiilor. Păstrează capturi și copii ale fișierelor fără să redeschizi atașamente suspecte. Nu include parole, coduri de acces ori cuvinte de recuperare.

Contacte consultate la 23 decembrie 2026. Dacă citești mai târziu, verifică datele pe paginile oficiale de mai jos.

| Unde | Ce ceri |
|---|---|
| Banca ta | Folosește contactul propriei bănci. De exemplu, [ING România](https://ing.ro/ing-in-romania/contact) indică *2464 pentru clienții săi și asistență permanentă pentru fraude. |
| [Poliția Română](https://politiaromana.ro/ro/petitii-online) | Mergi cât mai repede la o unitate de poliție cu probele pentru a depune plângere. Formularul de petiții este pentru comunicări neurgente. Nu presupune că ține locul plângerii penale. Sună la 112 numai în situații de urgență. |
| [Directoratul Național de Securitate Cibernetică, DNSC](https://pnrisc.dnsc.ro/) | Sună la 1911 sau folosește formularul „Raportează” de pe platforma PNRISC pentru incidentul informatic. Raportarea tehnică nu înlocuiește sesizarea Poliției. |
| [Autoritatea de Supraveghere Financiară, ASF](https://asfromania.ro/) | Pentru pretinse servicii de investiții, folosirea numelui ASF sau intermediari suspecți, consultă „Alerte investitori” și „Depune o petiție online”. Pentru îndrumare, Tel Verde 0800 825 627. ASF avertizează că nu te sună de la acest număr. |

Dacă ai făcut deja una dintre raportări, păstrează numărul de înregistrare. Adaugă orice cerere ulterioară de „recuperare” la probe. Rușinea poate amâna exact apelul care ar mai putea opri o plată. Poți începe cu ce știi sigur, chiar dacă încă nu înțelegi cum ai fost păcălit.

## 14. Refă povestea lui Bogdan

### 14.1. Cele două foi, una lângă alta

Bogdan a ales să scoată lunar câștigul. De aceea calculul pe un an cu capitalizare rămâne un test al reclamei. În casă urmărești retragerile lunare. În varianta cu tokenuri ai verificat separat ce s-ar fi întâmplat dacă i s-ar fi oferit o ieșire prin vânzare.

```text
                       1 000 lei la 1% pe zi
                               │
              ┌────────────────┴────────────────┐
              ▼                                 ▼
      Fără retrageri                    Retrageri lunare
      365 de zile                       347,85 lei de om
              │                                 │
              ▼                                 ▼
      37 783,43 lei promiși             Luna 1 ──► 4 oameni noi
                                        Luna 2 ──► 5 oameni noi
                                        Luna 3 ──► 6 oameni noi
                                                │
                                                ▼
                               Luna 4 ──► vin 8 în loc de 9
                                                │
                              ┌─────────────────┴──────────────┐
                              ▼                                ▼
                      8 042,45 lei în casă          8 696,25 de plată
                              └─────────────────┬──────────────┘
                                                ▼
                                       Lipsesc 653,80 lei
```

Ana poate acum explica extrasul. Bogdan a încasat 1 043,55 lei din depunerile altora. În luna a patra, chiar dacă ar renunța la cei 347,85 lei ai lui, tot ar lipsi \(653{,}80-347{,}85=305{,}95\) lei. Iar nimeni n-a cerut încă restituirea depunerilor.

### 14.2. Formulele pe o singură pagină

| Întrebarea | Calculul |
|---|---|
| Ce rată înseamnă 1%? | \(r=1/100\) |
| Ce sold se acumulează? | \(S_0=D,\quad S_{n+1}=S_n(1+r),\quad S_n=D(1+r)^n\) |
| Cât ai cu dobânda scoasă zilnic? | \(D+nDr\) |
| Ce procent ai câștigat? | \((S_n-D)\cdot100\%/D\) |
| Ce scoți lunar? | \(g=D[(1+r)^{30}-1]\), rotunjit la bani |
| Cât datorează casa și cât lipsește? | \(P=Ng,\quad \max(0,P-C-mD)\) |
| Câți oameni trebuie să vină? | \(m_{\min}=\max(0,\lceil(P-C)/D\rceil)\) |
| Cu ce începi luna următoare după plata integrală? | \(C'=C+mD-P,\quad N'=N+m\approx N(1+g/D)\) la intrări minime, fără rotunjiri și rest |
| Câți sunt pe ultimul rând și în total? | \(2^j,\quad T=2^{j+1}-1\) |
| Câte tokenuri primești? | \(k=xy,\quad x-x'=x-k/(y+D)\) |
| Ce încasezi și cât pierzi? | \(V=y-k/(x+q)=yq/(x+q),\quad D-V\) |
| Ce preț mediu și ce preț orientativ ai? | \(V/q=y/(x+q),\quad y/x\) |
| Cât se poate cheltui acum? | \(M=\min(B,L)\) |
| Câte prescurtări, ce probabilitate aleatoare și câte șiruri per prescurtare? | \(16^h,\quad 1/16^h,\quad 16^{40-h}\) |

Rulează `python3 verifica_scam.py` din directorul cu scriptul. Compară mai întâi resturile lunare, apoi schimbă pe hârtie numărul celor care vin în luna a patra.

[[SCRIPT:verifica_scam.py]]

## 15. Ce dovedește chitanța?

Imaginează-ți că la școală strângeți bani pentru excursie. Casierul îți dă înapoi o parte din bani și îți arată chitanța. Tu știi acum că ai primit suma. Ana deschide însă caietul clasei și vede că exact atunci a plătit colegul de la ultima bancă. Pentru autocar mai aveți destul?

Când Bogdan îți arată extrasul, îl poți crede pe cuvânt că a încasat. Apoi pune întrebarea care lipsește de pe chitanță. **După ce te-au plătit pe tine, din ce îi plătesc pe ceilalți?**
