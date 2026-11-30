## Odtwarzanie PITR – punkt w czasie

**Data testu:** 30.11.2026

**Baza danych:** `blog_db`  
**System:** PostgreSQL 17

### Punkt odtworzenia

Bazę odtworzono do znacznika czasu:

`2026-11-30 16:41:58.739380+01`

### Sposób wyznaczenia znacznika czasu

Bezpośrednio przed celowym usunięciem rekordu wykonano zapytanie:

```sql
SELECT clock_timestamp();
```

Wynik zapytania został zapisany jako docelowy punkt odtworzenia `recovery_target_time`.

### Test odtwarzania

1. Wykonano kopię pełną bazy danych.
2. Włączono archiwizację WAL.
3. Celowo usunięto rekord `id = 1` z tabeli `comments`.
4. Wykonano przełączenie segmentu WAL i potwierdzono jego zarchiwizowanie.
5. Odtworzono bazę z kopii pełnej i plików WAL do wskazanego znacznika czasu.

### Wynik

Odtwarzanie PITR zakończyło się powodzeniem. W odtworzonej bazie rekord `comments.id = 1` ponownie istnieje:

- `id`: 1
- `article_id`: 1
- `body`: `This is a great movie!`

Rekord został odzyskany mimo jego celowego usunięcia z oryginalnej bazy danych.
