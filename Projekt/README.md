# MVC

# System Zarządzania Cyfrową Biblioteką

Spis treści
1.Opis projektu
2.Funkcjonalności
3.Instrukcja obsługi
4.Dane do testów

Opis projektu
System Zarządzania Cyfrową Biblioteką to aplikacja webowa stworzona w frameworku Django, służąca do ewidencji zbiorów książkowych oraz obsługi procesu wypożyczeń przez użytkowników.

Funkcjonalności
1. Integracja z zewnętrznym API: Automatyczne pobieranie danych o książkach z Open Library API za pomocą skryptu populate_books.py.
2. Katalog książek z wyszukiwarką: Wyświetlanie listy książek z funkcją wyszukiwania po tytule oraz autorze (wykorzystanie obiektów Q).
3. System ról użytkowników: 
    1. Administrator (staff): Dostęp do dodawania i edycji pozycji książkowych.
    2. Czytelnik: Dostęp do przeglądania katalogu, wypożyczania książek oraz ich zwrotu.
4. Zarządzanie wypożyczeniami: Logika przypisywania książek do użytkowników z dynamiczną aktualizacją statusu ("Wypożycz" / "Oddaj" / "Wypożyczona").
5. Autoryzacja i zabezpieczenia: System logowania i rejestracji oraz zabezpieczenie widoków za pomocą dekoratorów (@login_required, @staff_member_required).
6. Interfejs użytkownika: Responsywny design zrealizowany przy użyciu frameworka Bootstrap 5.

Instrukcja obsługi
1. Instalacja zależności: 
   pip install django requests
2. Migracje bazy danych: 
   python manage.py migrate
3. Wczytanie danych testowych: 
   python populate_books.py
4. Uruchomienie serwera: 
   python manage.py runserver

Dane do testów
1. Panel Administratora: Dostępny pod adresem /admin/ lub po zalogowaniu na konto admin, hasło: admin.
2. Czytelnik: Możliwość założenia konta przez formularz rejestracji na stronie głównej aplikacji.