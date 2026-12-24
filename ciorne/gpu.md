# Placa video, de la triunghi la pixel

## 1. Cine a ales culoarea punctului de sub cursor?

Ai deschis pe laptop un joc în care conduci un robot. Pe carcasă are o plăcuță triunghiulară. Întorci robotul puțin spre dreapta și oprești jocul. Sub vârful cursorului a rămas o pată de culoarea piersicii. Mărești captura până vezi pătrățelele. Alegi unul singur, de pe coloana \(350\), rândul \(200\), numărând de la zero.

**Cum a decis laptopul că tocmai acolo trebuie să aprindă roșul la nivelul \(201\), verdele la \(169\) și albastrul la \(151\)?** În fișierul robotului ai găsit pozițiile colțurilor plăcuței. Poți căuta mult și bine în el culoarea acelui pătrățel. Depinde inclusiv de locul din care privești.

Acasă faci o probă mai simplă. Deschizi editorul, ții apăsată tasta pentru majuscule și apeși A într-o configurație de tastatură care produce litera mare. Apare un contur oblic, tot din pătrățele. Între cele două imagini există o legătură surprinzător de precisă. Pentru amândouă trebuie să hotărăști cât dintr-un pătrățel acoperă o formă și ce culoare lași în locul celei vechi.

Un asemenea loc în imagine se numește **pixel**. Toată imaginea pregătită pentru un moment se numește **cadru**. Alegem o suprafață de desen cu \(640\) de coloane și \(360\) de rânduri. Poate fi o fereastră într-un ecran mai mare. Cerem jocului \(60\) de cadre distincte într-o secundă. Împărțind cele \(1\,000\) de milisecunde ale secundei la numărul de imagini, obții intervalul dintre două livrări regulate.

\[
\boxed{T=\frac{1\,000}{60}\ \mathrm{ms}\approx16{,}67\ \mathrm{ms}}
\]

Ai \(640\cdot360=230\,400\) de locuri pe cadru, deci \(13\,824\,000\) de locuri de livrat într-o secundă. Într-un loc pot concura mai multe obiecte. Iar pentru altul, cerul, s-ar putea să ai deja culoarea pregătită. Cum împarți munca?

Procesorul central, prescurtat **CPU**, execută programul care actualizează poziția robotului și dă comenzile de desen. Procesorul grafic, **GPU**, primește o descriere a lucrurilor de desenat și aplică aceleași calcule multor date deodată. „Placa video” e numele uzual al ansamblului care se ocupă de grafică. În laptopul nostru alegem un cip grafic separat, cu memorie proprie. Există și [procesoare grafice integrate care împart memoria cu procesorul central](https://www.intel.com/content/www/us/en/support/articles/000057824/graphics.html).

Urmărește coloana din mijloc. În dreapta vezi cum intră litera în același drum.

```text
 Jocul actualizează robotul             Editorul primește A
             │                                  │
             ▼                                  ▼
    Colțuri în spațiu                    Conturul literei
             │                                  │
             ▼                                  ▼
    Rotire și proiecție                 Mască de acoperire
             │                                  │
             ▼                                  │
    Ce locuri acoperă?                          │
             │                                  │
             ▼                                  │
    Ce se vede în față?                         │
             │                                  │
             ▼                                  ▼
    Material și lumină ───────────► Combinarea culorilor
                                                │
                                                ▼
                                     Imagine în memorie
                                                │
                                                ▼
                                       Citire și afișare
```

E ordinea logică în care vom rezolva problema. În cip, operațiile pentru colțurile unei piese se pot suprapune în timp cu operațiile pentru culorile alteia. Imaginează-ți că la concurs un coleg măsoară următoarea piesă în timp ce tu găurești piesa deja măsurată. Intervalul la care terminați câte o piesă poate fi mai mic decât drumul întreg al unei piese prin atelier. La fel, \(16{,}67\) ms reprezintă aici bugetul mediu pe cadru în regim continuu. De la apăsare până la lumină pot trece mai multe asemenea intervale.

