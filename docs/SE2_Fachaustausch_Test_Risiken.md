# SE2 – Fachaustausch Test: Produktrisiken und Testprioritäten

**Projekt:** EventFlow  
**Sprint:** 5  
**Thema:** Registrierung und Authentifizierung von Einreichern und Veranstaltern

---

## Ausgangslage und Qualitätsziel

Eine wichtige Implementierung in Sprint 5 war die Registrierung und Authentifizierung von zwei Benutzergruppen:

- **Einreicher**
- **Veranstalter**

Diese Funktion ist zentral, weil Benutzer eindeutig identifiziert werden müssen und sensible Daten geschützt werden sollen. Außerdem darf jede Benutzergruppe nur auf die Funktionen zugreifen, die für ihre Rolle vorgesehen sind.

Daraus ergeben sich mehrere Qualitätsaspekte:

- **Datensicherheit:** Passwörter und Nutzerprofile sollen vor unbefugtem Zugriff geschützt sein.
- **Authentifizierung:** Das System muss feststellen, welcher Benutzer sich anmeldet.
- **Autorisierung:** Das System muss prüfen, welche Funktionen der angemeldete Benutzer verwenden darf.
- **Datenintegrität:** Benutzerkonten und zugehörige Daten müssen konsistent und eindeutig bleiben.
- **Eingabesicherheit:** Benutzereingaben müssen sicher verarbeitet werden, damit keine unerwünschten Aktionen oder Manipulationen möglich sind.

---

## Identifizierte Produktrisiken und Testprioritäten

### Risiko 1: Unbefugter Zugriff auf Benutzerkonten und sensible Daten

**Beschreibung des Risikos**

Angreifer könnten versuchen, auf fremde Benutzerkonten oder sensible Informationen zuzugreifen. Ursachen könnten beispielsweise Schwächen bei der Authentifizierung, unsichere Passwortverarbeitung oder die Ausnutzung von Sicherheitslücken sein.

**Mögliche Befunde und Angriffsszenarien**

- Eine E-Mail-Adresse kann möglicherweise mehrfach für Benutzerkonten verwendet werden.
- Fehlermeldungen könnten verraten, welche E-Mail-Adressen bereits registriert sind (*Account Enumeration*).
- Passwörter könnten unsicher gespeichert oder übertragen werden.
- Angreifer könnten versuchen, Zugangsdaten durch wiederholte Login-Versuche zu erraten (*Brute-Force-Angriffe*).

**Abgeleitete Testbedingungen**

1. Prüfen, ob Passwörter gehasht und nicht im Klartext gespeichert werden.
2. Prüfen, ob eine Anmeldung mit falschen Zugangsdaten zuverlässig abgelehnt wird.
3. Prüfen, ob die Registrierung mit einer bereits verwendeten E-Mail-Adresse abgelehnt wird.
4. Prüfen, ob sensible Daten angemessen geschützt werden.

**Ergänzende Testbedingungen (noch nicht getestet)**
1. Prüfen, ob wiederholte Login-Versuche angemessen begrenzt werden.
2. Prüfen, ob Fehlermeldungen bei der Registrierung unnötige Informationen über bestehende Benutzerkonten preisgeben.

**Geeignetes Testniveau**

Integrationstests für Registrierung und Login sowie ergänzende Sicherheitstests. Für die Überprüfung der gesamten Anwendung können manuelle Systemtests durchgeführt werden.

**Bisherige Erkenntnisse / Nachweis**

- In den betrachteten Authentication-Tests gibt es eine Prüfung, dass Passwörter gehasht gespeichert werden.
- In den Registrierungs-Views ist eine Prüfung auf bereits verwendete E-Mail-Adressen vorhanden.
- Zum Thema doppelte E-Mail-Adressen gab es **Issue #143**: [GitHub Issue #143](https://github.com/casio888/SE-G2-EventFlow/issues/143).
- Eine Korrektur wurde über **PR #146** eingebracht: [GitHub Pull Request #146](https://github.com/casio888/SE-G2-EventFlow/pull/146).
- Der zugehörige Commit korrigiert im konkreten Diff insbesondere, dass bei einem Fehler in der Veranstalterregistrierung das richtige Veranstalter-Template erneut angezeigt wird: [Commit 5bcb6ca](https://github.com/casio888/SE-G2-EventFlow/commit/5bcb6ca0930533cbf6dc951968433722788e058a).
  
- Ein umfassender Nachweis gegen Brute-Force-Angriffe oder Account Enumeration liegt in den bisher betrachteten Tests nicht vor.

---

### Risiko 2: Fehlerhafte Authentifizierung und Autorisierung

**Beschreibung des Risikos**

Wenn die Identität eines Benutzers nicht zuverlässig geprüft wird oder die Rollen- und Zugriffskontrolle fehlerhaft ist, könnten Benutzer Funktionen verwenden, für die sie keine Berechtigung besitzen.

**Mögliche Befunde und Angriffsszenarien**

- Ein Einreicher könnte auf Veranstalter-Funktionen zugreifen.
- Ein Veranstalter könnte auf Funktionen zugreifen, die ausschließlich für Einreicher vorgesehen sind.
- Ein Benutzer könnte versuchen, geschützte Seiten durch direkten Aufruf einer URL zu erreichen.
- Fehlerhafte oder fehlende Zugriffskontrollen könnten unberechtigte Aktionen ermöglichen.

**Abgeleitete Testbedingungen**

1. Als Einreicher anmelden und eine ausschließlich für Veranstalter vorgesehene Funktion aufrufen.
2. Als Veranstalter anmelden und eine ausschließlich für Einreicher vorgesehene Funktion aufrufen.
3. Den Zugriff über die normale Navigation und durch direkten Aufruf der URL testen.
4. Prüfen, ob der Zugriff jeweils verweigert wird.
5. Prüfen, ob ein Benutzer nach der Registrierung die erwartete Rolle besitzt.
6. Prüfen, ob nicht angemeldete Benutzer geschützte Seiten erreichen können.

**Geeignetes Testniveau**

System- und Integrationstests: Anmeldung, Rolleninformation, Zugriffskontrolle und geschützte Funktionen werden gemeinsam geprüft.

**Bisherige Erkenntnisse / Nachweis**

- Im Authentication-Bereich gibt es rollenbezogene Zugriffskontrollen bzw. Decorators.
- Diese sind für den Schutz von Ansichten vorgesehen.
- Die konkreten Negativtests für alle Kombinationen aus Benutzerrolle und geschützter Funktion sollten gezielt dokumentiert und ausgeführt werden, sofern sie nicht bereits an anderer Stelle nachgewiesen sind.

---

### Risiko 3: Manipulation oder Verlust von Benutzerdaten

**Beschreibung des Risikos**

Angreifer oder fehlerhafte Systemabläufe könnten versuchen, Benutzerdaten zu verändern, auszulesen oder zu löschen. Auch Fehler bei der Speicherung können zu inkonsistenten oder verlorenen Daten führen.

**Mögliche Befunde und Angriffsszenarien**

- Ungültige oder manipulierte Eingaben könnten zu unerwarteten Datenbankoperationen führen.
- SQL-Injection könnte möglich sein, wenn Benutzereingaben unsicher in Datenbankabfragen eingebaut werden.
- Fehler bei der Speicherung könnten dazu führen, dass Benutzerkonten und zugehörige Adressen nicht korrekt miteinander verknüpft sind.
- Unzureichende Zugriffskontrollen könnten Änderungen an fremden Benutzerprofilen ermöglichen.

**Abgeleitete Testbedingungen**

1. Ungültige und ungewöhnliche Eingaben in Registrierungsformularen testen.
2. Prüfen, ob Eingaben mit SQL-Sonderzeichen sicher verarbeitet werden.
3. Prüfen, ob Datenbankabfragen über die vorgesehenen sicheren Mechanismen ausgeführt werden.
4. Prüfen, ob Benutzer nur ihre eigenen Daten ändern können.
5. Prüfen, ob Benutzerkonten und Adressen korrekt miteinander verknüpft werden.
6. Prüfen, ob fehlerhafte Registrierungen keine unvollständigen Datensätze hinterlassen.

**Geeignetes Testniveau**

Komponenten- und Integrationstests sowie ergänzende Sicherheitstests. Für SQL-Injection und andere Angriffsformen wären gezielte Sicherheitstests sinnvoll.

**Bisherige Erkenntnisse / Nachweis**

- Es gibt Tests für ungültige Formulareingaben.
- Diese Tests belegen jedoch nicht automatisch, dass die gesamte Anwendung gegen SQL-Injection oder andere Angriffe geschützt ist.
- Ein gezielter Sicherheitstest für SQL-Injection ist in der bisher betrachteten `authentication/tests.py` nicht erkennbar.

---

## Priorisierung im Überblick

| Produktrisiko | Eintritt | Auswirkung | Priorität | Schwerpunkt |
|---|---|---|---|---|
| Unbefugter Zugriff auf Konten und sensible Daten | Mittel | Hoch | Hoch | Datensicherheit |
| Fehlerhafte Authentifizierung und Autorisierung | Niedrig | Mittel | Mittel | Zugriffskontrolle |
| Manipulation oder Verlust von Benutzerdaten | Mittel | Hoch | Hoch | Datenintegrität und Eingabesicherheit |

---

## Ein konkreter Befund genauer betrachtet: Doppelte E-Mail-Adressen

| Schritt | Inhalt |
|---|---|
| Qualitätsziel | Benutzerkonten sollen eindeutig zugeordnet werden können. |
| Produktrisiko | Unbefugter Zugriff auf Konten bzw. Probleme bei der eindeutigen Zuordnung von Benutzern. |
| Konkreter Befund | Eine E-Mail-Adresse kann möglicherweise mehrfach für Benutzerkonten verwendet werden. |
| Mögliche Auswirkung | Mehrdeutige Benutzerzuordnung und inkonsistente Kontodaten. |
| Testbedingung | Eine bereits verwendete E-Mail-Adresse erneut registrieren – auch über die jeweils andere Benutzerrolle. |
| Testniveau | Integrationstest von Registrierungs-View, Formular und Datenbank. |
| Erwartetes Ergebnis | Die zweite Registrierung wird abgelehnt und es wird kein weiteres Konto angelegt. |
| Vorhandener Hinweis | Issue #143 und PR #146 dokumentieren einen entsprechenden Fehler- und Korrekturverlauf. |
| Noch wichtiger Nachweis | Ein automatisierter Integrationstest sollte den vollständigen Ablauf und den Datenbankzustand absichern. |

---
## Bewusst nicht durchgeführte Sicherheitstests

- **Brute-Force-Schutz:** Nicht geprüft wurde, ob zu viele fehlgeschlagene Login-Versuche begrenzt oder blockiert werden.
- **SQL-Injection:** Es wurden keine gezielten Tests mit manipulierten Eingaben durchgeführt, um mögliche Angriffe auf Datenbankabfragen zu prüfen.
- **Account Enumeration:** Es wurde nicht systematisch geprüft, ob sich anhand von Fehlermeldungen feststellen lässt, ob eine E-Mail-Adresse registriert ist.
- **Zugriff auf fremde Benutzerdaten:** Es wurde nicht umfassend getestet, ob Benutzer über direkte URLs oder manipulierte Anfragen auf fremde Profil- oder Adressdaten zugreifen können.

Diese Punkte sind mögliche Ansatzpunkte für zukünftige Tests.
---

## Testorganisation und Werkzeuge

Für unsere Arbeit galten folgende Grundsätze:

- **Tests schreiben:** Zu den implementierten Funktionen wurden grundsätzlich passende Tests geschrieben. Das Schreiben von Tests war Teil unserer Definition of Done.
- **Tests lokal ausführen:** Die Tests wurden lokal ausgeführt, um zu überprüfen, ob die Implementierung wie erwartet funktioniert.
- **Code-Review:** Den geschriebenen Code haben wir selbst im Team überprüft, bevor wir ihn als abgeschlossen betrachtet haben.
- **Eigene Implementierung:** Den Anwendungscode haben wir selbst geschrieben und nicht automatisch generieren lassen.

**Abgrenzung**

Auch wenn Tests grundsätzlich zu unserer Definition of Done gehörten, bedeutet das nicht, dass damit automatisch alle möglichen Produktrisiken abgedeckt waren. Insbesondere umfassende Sicherheitstests, beispielsweise gegen SQL-Injection, Brute-Force-Angriffe oder Account Enumeration, müssen gesondert betrachtet werden. Die Definition of Done stellt sicher, dass wir unsere implementierten Funktionen prüfen, ersetzt aber keine vollständige Sicherheitsanalyse.

## Offene Punkte für die Diskussion

- **Sollte die Anwendung dem Nutzer ausdrücklich anzeigen, dass eine E-Mail-Adresse bereits für einen Account existiert, oder wäre eine allgemein gehaltene Fehlermeldung sicherer, um Account Enumeration zu erschweren?**
- Wie lässt sich ein guter Kompromiss zwischen Benutzerfreundlichkeit und Sicherheit bei solchen Fehlermeldungen erreichen?
- Welche zusätzlichen Sicherheitstests, beispielsweise gegen SQL-Injection oder Brute-Force-Angriffe, sollten durchgeführt werden?

---

