# Strategia kopii zapasowych PostgreSQL – RPO = 5 minut

## 1. Cel

Opracowano strategię zabezpieczenia bazy danych `blog_db` w PostgreSQL 17.

Przyjęto:
- RPO – maksymalnie 5 minut utraty danych.
- RTO – czas potrzebny na przywrócenie działania bazy danych.

## 2. Kopia pełna

Wykonano pełną kopię bazy danych za pomocą polecenia `pg_basebackup`.

Kopia została zapisana w katalogu:

`/var/lib/postgresql/backups/full_backup`

## 3. Archiwizacja WAL

Włączono archiwizację WAL w PostgreSQL.

Ustawiono:
- `wal_level = replica`
- `archive_mode = on`
- `archive_command`

Pliki WAL są zapisywane w katalogu:

`/var/lib/postgresql/wal_archive`

Poprawność archiwizacji potwierdzono. Liczba błędów archiwizacji wynosiła `0`.

## 4. Przechowywanie kopii

Przyjęto następujące zasady przechowywania:

- Kopie dzienne – 14 dni.
- Kopie tygodniowe – 8 tygodni.
- Pliki WAL – przez okres wymagany do odtworzenia zachowanych kopii pełnych.

Kopie i pliki WAL są przechowywane w oddzielnych katalogach na serwerze.

Ograniczenie: oba katalogi znajdują się na tym samym serwerze, dlatego awaria dysku może spowodować utratę wszystkich kopii.

## 5. Sprawdzanie kopii

Spójność i możliwość odtworzenia danych sprawdzono podczas testu PITR.

Wykonano odtworzenie bazy z kopii pełnej i plików WAL. Odzyskano również rekord celowo usunięty z tabeli `comments`.

## 6. Harmonogram testów

Przyjęto harmonogram:

- Raz w miesiącu – test odtworzenia kopii pełnej.
- Raz na kwartał – test odtwarzania PITR.
- Po zmianach konfiguracji – dodatkowy test odtwarzania.

Wyniki testów są dokumentowane.

## 7. Wynik

Wykonano kopię pełną, włączono archiwizację WAL i przeprowadzono test PITR.

Baza została odtworzona do punktu w czasie:

`2026-11-30 16:41:58.739380+01`

Usunięty rekord `comments.id = 1` został odzyskany.

Test potwierdził poprawne działanie mechanizmu PITR.

Wymagane RPO wynosi 5 minut. Sam test PITR nie potwierdza jeszcze, że limit ten jest stale dotrzymywany podczas normalnej pracy systemu.
