# Curentul din laptop, de la priză până la litera A

## 1. De ce pornește ventilatorul dacă pe ecran nu se schimbă nimic?

Ai editorul deschis. Ții Shift apăsat, atingi tasta A și vezi litera. Salvezi. Scoți cablul de alimentare chiar în timp ce mai scrii un rând. Cursorul continuă să clipească. Apoi pornești un joc și, după o vreme, auzi cum se întețește suflul de aer cald. Conectezi cablul la loc. Jocul continuă, iar procentul bateriei începe să crească.

Uită-te la cele două capete ale drumului. La priză ai 230 V. În miezul procesorului vom avea cam 1 V. **Cum ajunge energia între aceste două locuri, cum își schimbă sursa în mers și unde se duce după ce ai scris litera?**

Urmărește săgețile ca pe drumuri pe care poate trece energie. În dreptul bateriei poți merge în ambele sensuri. Pe fiecare ramură se degajă și căldură.

```text
  priză
    │
    ▼
  cutia de pe cablu ──► cablu USB-C ──► intrare în laptop
                                              │
                                              ▼
  baterie ◄──────────────────────────► distribuitor de energie
                                              │
                 ╭─────────────────┬──────────╯
                 ▼                 ▼
          circuite de reglaj    alte circuite de reglaj
                 │                 │
                 ▼                 ▼
             procesor        tastatură, ecran, memorie
                 │                 │
                 ╰────────┬────────╯
                          ▼
                  căldură spre aer
```

Circuitele de reglaj dau fiecărei piese tensiunea de care are nevoie. Prin *tensiune* înțelegi câtă energie poate primi o unitate de sarcină electrică la trecerea între două puncte. Sarcina e proprietatea electrică pe care o au, de pildă, electronii mobili din metal. O măsori în coulombi, scris C. Dacă la trecerea unui coulomb se transferă un joule de energie, între acele puncte ai un volt. Joule, scris J, este unitatea în care poți exprima la fel de bine energia electrică și energia necesară ca să încălzești ceva.

### 1.1. Ce măsori dacă pui un contor pe cablu

Imaginează-ți o secțiune transversală prin fir. În timpul \(t\), în secunde, prin ea trece sarcina \(Q\). Cât trece într-o secundă, în medie? Împarți la timp. Obții curentul \(I=Q/t\), măsurat în amperi, adică în coulombi pe secundă. Într-un circuit închis există și drum de întoarcere. În desen am lăsat un singur sens pentru energie. Prin cablu, curentul se și întoarce.

Dacă tensiunea \(U\) rămâne fixă, fiecare coulomb transferă aceeași energie. Înmulțești cu numărul de coulombi și obții energia \(E=UQ\). Vrei să știi cât de repede se livrează. Energia pe secundă se numește **putere**, \(P\), iar un joule pe secundă e un watt, scris W. Pune definițiile una în alta.

\[
P=\frac{E}{t}=\frac{UQ}{t}=U\frac{Q}{t}
\quad\Longrightarrow\quad \boxed{P=UI}.
\]

Alegem o ieșire de 20 V. Ca să livreze toți cei 65 W înscriși pe cutie, sursa trebuie să poată da \(65/20=3{,}25\) A. Dacă la aceeași ieșire ceri doar 10 W, trec \(10/20=0{,}5\) A. Aici ai presupus că măsori chiar la ieșire. Vom vedea de ce un laptop care consumă 10 W poate cere mai mult când își încarcă bateria.

### 1.2. Unde pui granița

Vei lucra cu un laptop imaginar. Fixăm consumul întregii mașini la intrarea în circuitele ei de alimentare, după selecția sursei. Includem pierderile regulatoarelor de pe placă. Excludem încărcarea bateriei, pierderile din interiorul ei și tot ce s-a pierdut până la punctul de măsură. La scris media este 10 W, iar în joc 45 W. Diferența de 35 W va conta când alegem cât curent mai putem trimite bateriei.

Într-o oră ai \(60\cdot60=3\,600\) secunde. La scris consumi \(10\cdot3\,600=36\,000\) J. Poți păstra ora drept unitate de timp și scrie direct 10 watt-oră, adică 10 Wh. Bateria are înscriși 60 Wh, echivalentul a \(60\cdot3\,600=216\,000\) J. Dacă i-ai putea livra integral la intrarea aleasă, ai scrie \(60/10=6\) ore. Păstrează rezultatul. Îl vom verifica urmărind inclusiv ce se încălzește în baterie.

**Nu deschide încărcătorul, nici după ce l-ai scos din priză. Nu înțepa, nu strivi și nu desface bateria.** Toate măsurătorile de aici sunt calcule pe o schemă. Vei vedea imediat cum poate rămâne energie în cutia scoasă din priză.

