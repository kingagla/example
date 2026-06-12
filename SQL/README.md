# Połączenie z SQL

W pliku ``SQL/SQL_connection.py`` znajdziesz przykładowy kod do połączenia swojej bazy z Pythonem. 

Tworząc połączenie z Pythonem musisz zdefiniować kilka parametrów:
- host - nazwa Twojego "MySQL Connection" - u nas to był "localhost"
- database - nazwa bazy danych, czyli właściwe nazwa schema do którego chcesz się podłączyć
- user - nazwa użytkownika, domyślnie to zazwyczaj "root"
- password - hasło, które zdefiniowała_eś dla użytkownika w celu połączenia się z hostem.


**Pamiętaj, aby nie udostępniać na GitHubie nazwy użytkownika i hasła!**

Jak zatem opublikować kod zawierający połączenie do bazy bez publikowania takich danych? 
1. W pliku `.gitignore` zapisz `.env` - ten plik będzie istniał tylko lokalnie i nie powinien trafić do repozytorium.

   Gdy chcesz dodać do `.gitignore` plik, który już istnieje w repo, musisz usunąć go z cache Gita. Aby to zrobić,
   otwórz terminal i wpisz:

   ```bash
   git rm --cached .env
   ```

2. W repozytorium zostaw plik `.env.example`. To publiczny szablon pokazujący, jakie zmienne są potrzebne,
   ale bez prawdziwego hasła:

   ```env
   MYSQL_HOST=localhost
   MYSQL_DATABASE=sales
   MYSQL_USER=
   MYSQL_PASSWORD=
   ```

3. Utwórz lokalnie plik `.env` na podstawie `.env.example` i wpisz w nim swoje dane:

   ```env
   MYSQL_HOST=localhost
   MYSQL_DATABASE=sales
   MYSQL_USER=root
   MYSQL_PASSWORD=twoje_haslo
   ```

4. Zainstaluj biblioteki potrzebne do uruchomienia przykładu:

   ```bash
   pip install -r requirements.txt
   ```

5. W pliku `SQL/SQL_connection.py` dane połączenia są pobierane ze zmiennych środowiskowych:

   ```python
   connection = mysql.connector.connect(host=os.getenv("MYSQL_HOST", "localhost"),
                                        database=os.getenv("MYSQL_DATABASE"),
                                        user=os.getenv("MYSQL_USER"),
                                        password=os.getenv("MYSQL_PASSWORD"))
   ```
