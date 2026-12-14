# Tesztesetek – Jelszógeneráló (`password_generator.py`)

| Azonosító | Bemenet / Művelet | Várt eredmény | Tényleges eredmény | Állapot |
| :--- | :--- | :--- | :--- | :--- |
| TC-01 | Hossz: Enter (alapértelmezett), minden karakterkészlet: Enter | 12 karakteres jelszó jön létre, a program nem omlik össze | 12 karakteres jelszót adott, hiba nélkül lefutott | OK |
| TC-02 | Hossz: `alma`, majd Enter | Számot kér, majd 12 karakteres jelszót generál | Kiírta, hogy számot adjak meg, majd utána 12 karakteres jelszót adott | OK |
| TC-03 | Hossz: `5`, majd `14` | Figyelmeztet a legalább 12 karakterre, majd 14 karakteres jelszót generál | Kiírta, hogy legalább 12 karakteres legyen, a 14-es hosszra 14 karakteres jelszót adott | OK |
| TC-04 | Minden karakterkészletre `n`, majd `i` | Figyelmeztet, hogy legalább egy karakterkészlet kell, majd legenerálja a jelszót | Figyelmeztetett, újra kérdezte, majd az `i` után legenerálta a jelszót | OK |