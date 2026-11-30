# Pula połączeń pod obciążeniem – PgBouncer

## 1. Cel

Celem zadania było dobranie rozmiaru puli połączeń PgBouncer na podstawie testów obciążeniowych, a nie przypuszczeń.

## 2. Środowisko testowe

- PostgreSQL 17.12
- PgBouncer
- Baza danych: `blog_db`
- Tryb puli: `transaction`
- Liczba równoległych klientów: 200
- Liczba wątków: 4
- Czas każdego testu: 60 sekund
- Rozmiary puli: 5, 25, 100
- Narzędzie: `pgbench`

## 3. Parametry testów

W każdym teście użyto polecenia:

```bash
pgbench -h 127.0.0.1 -p 6432 -U postgres -c 200 -j 4 -T 60 -P 10 -l blog_db
```

## 4. Wyniki testów

| Rozmiar puli | TPS | Średnie opóźnienie | P95 |
|---:|---:|---:|---:|
| 5 | 722,14 | 276,23 ms | 314,39 ms |
| 25 | 659,65 | 302,43 ms | 348,63 ms |
| 100 | 564,65 | 353,41 ms | 710,00 ms |

## 5. Wyniki maxwait

Wartości odczytano z polecenia `SHOW POOLS` podczas obciążenia.

| Rozmiar puli | Aktywne połączenia | Oczekujący klienci | maxwait_us |
|---:|---:|---:|---:|
| 5 | 5 | 195 | 266664 |
| 25 | 25 | 175 | 271334 |
| 100 | 100 | 100 | 175325 |

Wartości `maxwait_us` odpowiadają odpowiednio około 266,664 ms, 271,334 ms i 175,325 ms.

## 6. Analiza wyników

Najwyższą przepustowość uzyskano dla puli o rozmiarze 5 – 722,14 TPS.

Zwiększenie puli do 25 i 100 nie poprawiło przepustowości. Przeciwnie, liczba transakcji na sekundę zmniejszyła się, a opóźnienie P95 wzrosło.

Wyniki wskazują, że w badanym środowisku większa pula nie zapewnia lepszej wydajności. Najkorzystniejszym wariantem pod względem TPS i P95 jest pula o rozmiarze 5.

Jednocześnie podczas pomiarów zaobserwowano oczekujących klientów dla wszystkich rozmiarów puli. Wartości maxwait nie były bliskie zeru.

## 7. Wniosek

Na podstawie przeprowadzonych testów najlepszą wydajność uzyskano dla puli o rozmiarze 5.

Zwiększanie rozmiaru puli z 5 do 25 i 100 nie zwiększyło przepustowości, lecz pogorszyło wyniki TPS i P95.

Jednak kryterium utrzymania wartości maxwait bliskiej zeru nie zostało spełnione. Wymaga ono dalszej optymalizacji i ponownego pomiaru.
