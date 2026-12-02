# Todo App

Prosta aplikacja do zarządzania listą zadań zbudowana w Django z bazą PostgreSQL.
Bez logowania: wszyscy użytkownicy widzą wspólną listę.

## Funkcje

- dodawanie zadań (tytuł, opis, termin, priorytet),
- edycja i usuwanie zadań (z potwierdzeniem),
- oznaczanie zadań jako zrobione i cofanie tego oznaczenia,
- lista wszystkich zadań oraz osobna lista wykonanych,
- trwały zapis w bazie danych: po restarcie wszystko zostaje.

## Stack

- Python 3.12, Django 6.1
- PostgreSQL 16
- Docker i Docker Compose
- szablony Django (bez zewnętrznego frameworka frontendowego)

## Uruchomienie z Dockerem (zalecane)

Wymagania: Docker i Docker Compose.

```bash
git clone https://github.com/DanSulo/todo-app.git
cd todo-app
cp .env.example .env
docker compose up --build
```

Aplikacja będzie dostępna pod adresem http://127.0.0.1:8000/.

Dane bazy są przechowywane w wolumenie Dockera, więc przetrwają restart kontenerów
(`docker compose down` i `docker compose up`). Uwaga: `docker compose down -v`
usuwa wolumen razem z danymi.

Konto administratora (panel pod `/admin/`):

```bash
docker compose exec web python manage.py createsuperuser
```

## Testy

Testy modelu i widoków (`tasks/tests.py`) uruchamiane przy działających kontenerach:

```bash
docker compose exec web python manage.py test
```

Django tworzy na czas testów osobną bazę `test_todo` i usuwa ją po zakończeniu.

## Praca nad kodem w Dockerze

Obraz kopiuje kod podczas budowania, więc zmiany w plikach wymagają `docker compose up --build`.
Żeby widzieć zmiany od razu, można dodać lokalny plik `docker-compose.override.yml`
(Compose wczytuje go automatycznie):

```yaml
services:
  web:
    volumes:
      - .:/app
```

## Konfiguracja

Zmienne środowiskowe (wzór w `.env.example`, w Dockerze czytane z pliku `.env`):

| Zmienna | Opis |
|---|---|
| `SECRET_KEY` | klucz Django |
| `DEBUG` | `True` włącza tryb debug (domyślnie `False`) |
| `ALLOWED_HOSTS` | dozwolone hosty, po przecinku (domyślnie `localhost,127.0.0.1`) |
| `POSTGRES_DB`, `POSTGRES_USER`, `POSTGRES_PASSWORD` | dane bazy PostgreSQL |
| `POSTGRES_HOST`, `POSTGRES_PORT` | adres bazy (w Dockerze `db`, lokalnie `localhost`) |

## Struktura projektu

```
config/        ustawienia projektu i główne adresy URL
tasks/         aplikacja: model, widoki, formularze, szablony
  models.py    model Task
  views.py     widoki klasowe (ListView, CreateView, UpdateView, DeleteView)
  forms.py     formularz TaskForm
  tests.py     testy modelu i widoków
  templates/   szablony HTML
  static/      style CSS
```

## Praca z repozytorium

Zmiany wprowadzane są przez osobne branche i pull requesty z review.
