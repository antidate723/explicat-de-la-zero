# Explicat de la zero

Fizică, chimie, electronică, robotică și altele, explicate de la prima idee până la formule, în română, cu desene și demonstrații interactive.

**Site:** https://antidate723.github.io/explicat-de-la-zero/

## Cum îl pornești local

```bash
npm ci
npm start
```

Apoi deschide http://localhost:8080.

## Cum e organizat

- `continut/`: câte un fișier `.md` pentru fiecare pagină și scripturile Python care îi verifică numerele
- `sursa/`: generatorul, stilul, demonstrațiile și lista de subiecte (`subiecte.json`)
- `public/`: fișiere copiate direct în site
- `ciorne/`: pagini neterminate, care nu apar pe site

Ca să publici o ciornă, mută fișierele ei în `continut/`. La fiecare push pe `main`, GitHub Actions reconstruiește și publică site-ul.
