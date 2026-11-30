# AR FIGHT ACADEMY - Website & Panou de Administrare

Website oficial modern pentru **AR FIGHT ACADEMY** (Kempo, Box & Pregătire Fizică în Berceni).
Design sportiv de înaltă performanță pe nuanțe de negru carbon (`#080808`), roșu aprins (`#db1f2d`) și accente aurii (`#f4d28a`).

---

## 🌟 Structura Aplicației

1. **Acasă (`/`)**:
   - Prezentare academie, slogan și apeluri directe la acțiune (WhatsApp & Apel direct).
   - Misiune și filosofie: educație, disciplină, respect, stăpânire de sine pentru copii.
   - Beneficii reale pentru copii (motricitate, anti-bullying, concentrare) și adulți (condiționare, autoapărare, deconectare).
   - Prezentare sumară a antrenorilor și a sportivilor campioni.

2. **Sportivi (`/sportivi`)**:
   - Prezentarea luptătorilor reprezentativi (Stănciulescu Sergiu, Tudor Adrian).
   - Palmares detaliat în competiții (Cupa Europeană Oradea, Cupa României, Campionate Naționale).
   - Cartonașe de prezentare și îndemn la înscriere.

3. **Antrenori (`/antrenori`)**:
   - Profilul celor doi sensei: **Sensei Andrei Răzvan** și **Sensei Crina Bianca**.
   - Grade (Centură Neagră 1 Dan Kempo, Acreditări Fitness Internațional), filosofie pedagogică și palmares tehnic.
   - Pilonii metodologiei de predare la copii.

4. **Galerie Foto (`/galerie`)**:
   - Albume organizate pe competiții și evenimente.
   - Filtrare dinamică pe categorii (Cupa Europeană, Antrenamente etc.).
   - Vizualizator Lightbox interactiv cu zoom, navigare stânga/dreapta și legende.

5. **Contact (`/contact`)**:
   - Adresă: *Bulevardul 1 Mai 63A, 077020 Berceni, Romania*.
   - Telefon: `0770 956 978` cu apelare directă.
   - Înscriere rapidă WhatsApp: `Trimite mesajul KEMPO la 0770956978`.
   - Linkuri oficiale către TikTok, Facebook și Instagram.
   - Hartă interactivă integrată.
   - Bară mobilă flotantă pentru apel și WhatsApp rapid.

6. **Panou de Administrare (`/admin`)**:
   - Parolă de acces: `KempoForTheWin`
   - **Conținut & Contact**: Schimbă numărul de telefon, orarul, adresa, linkurile de social media și textele din pagina principală.
   - **Sportivi**: Adaugă sportivi noi, încarcă fotografii, editează medaliile sau șterge intrări.
   - **Antrenori**: Actualizează profilul celor doi sensei, schimbă fotografiile, gradele și biografia.
   - **Galerie Foto**: Creează albume noi de competiții, încarcă fotografii multiple simultan, șterge poze sau albume întregi.

---

## 🚀 Cum se Pornește Aplicația Local

Din terminal:

```bash
cd /Users/alex/Documents/antigravity/scratch/ar-fight-academy
./venv/bin/python app.py
```

Aplicația va rula la adresa: **`http://127.0.0.1:5000`**

### Autentificare în Panoul de Administrare:
- URL: **`http://127.0.0.1:5000/admin/login`**
- Parolă: `KempoForTheWin`
