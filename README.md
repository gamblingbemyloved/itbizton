# IT-biztonság és megtévesztési technikák

Egyéni indítású projektfeladat (folyamatban, a záró prezentáció és a végső értékelés előtt). A projekt célja, hogy közérthető módon mutassa be a jelszóbiztonságot és a leggyakoribb megtévesztési (social engineering) támadási technikákat, valamint egy biztonságos, Python nyelven készült jelszógeneráló programot is biztosítson.

## Tárhely és projektstruktúra
- GitHub-tárhely: `https://github.com/gamblingbemyloved/itbizton` (`main` ág)
- `password_generator.py`: jelszógeneráló program Pythonban (`secrets` modul, alapértelmezetten legalább 12 karakter, választható karakterkészletek, hibakezelés)
- `web/index.html`: reszponzív weboldal (HTML5, CSS, Bootstrap v5.3) – kezdőlap, bővített jelszóbiztonság rész, 5 megtévesztési technika és jelszógenerátor bemutató
- `web/style.css`: egyéni stíluslap a weboldalhoz
- `web/img/generator-futtatas.png`: a futó Python programot bemutató képernyőkép (`alt` szöveggel és forrásmegjelöléssel beillesztve)
- `docs/tesztesetek.md`: a Python programhoz rögzített tesztesetek és eredmények
- `docs/forrasok.md`: a kutatáshoz és fejlesztéshez használt szakmai források
- `docs/munkanaplo.md`: folyamatos munkanapló (és TKM-táblázat)

## Futtatási útmutató

### Python jelszógenerátor futtatása
Nyisd meg a terminált a projekt gyökérmappájában (`itbizton`), és futtasd a programot (Python 3 szükséges):

```bash
python password_generator.py