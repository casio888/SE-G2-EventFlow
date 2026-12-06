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
---

## Identifizierte Produktrisiken und Testprioritäten

### Risiko 1: Eine E-Mail-Adresse kann mehrfach für Benutzerkonten verwendet werden

**Beschreibung des Risikos**

Wenn eine bereits verwendete E-Mail-Adresse erneut für eine Registrierung akzeptiert wird, können doppelte Konten entstehen. Das kann zu Problemen bei der eindeutigen Zuordnung von Benutzern, bei der Anmeldung und bei der Verwaltung der Konten führen.

**Bewertung**

- **Eintrittswahrscheinlichkeit:** mittel
- **Auswirkung:** hoch
- **Priorität:** hoch

**Warum ist das wichtig?**

Die E-Mail-Adresse ist ein wichtiges Identifikationsmerkmal. Doppelte Konten können die eindeutige Identifikation und die Datenkonsistenz beeinträchtigen.

**Abgeleitete Testbedingungen**

1. Eine E-Mail-Adresse registrieren, die bereits für einen Einreicher verwendet wird.
2. Dieselbe E-Mail-Adresse erneut für einen Einreicher verwenden.
3. Dieselbe E-Mail-Adresse für einen Veranstalter verwenden – und umgekehrt.
4. Prüfen, ob die zweite Registrierung abgelehnt wird.
5. Prüfen, ob eine verständliche Fehlermeldung angezeigt wird.
6. Prüfen, ob kein zusätzliches Benutzerkonto gespeichert wurde.

**Geeignetes Testniveau**

Integrationstest: Registrierungsformular, View und Datenbank müssen zusammen betrachtet werden.

**Bisherige Erkenntnisse / Nachweis**

- Im Projekt gab es dazu **Issue #143**: [GitHub Issue #143](https://github.com/casio888/SE-G2-EventFlow/issues/143).
- Die Korrektur wurde über **PR #146** eingebracht: [GitHub Pull Request #146](https://github.com/casio888/SE-G2-EventFlow/pull/146).
- Der zugehörige Commit korrigiert im konkreten Diff insbesondere, dass bei einem Fehler in der Veranstalterregistrierung das richtige Veranstalter-Template erneut angezeigt wird: [Commit 5bcb6ca](https://github.com/casio888/SE-G2-EventFlow/commit/5bcb6ca0930533cbf6dc951968433722788e058a).
- In den Registrierungs-Views ist eine Prüfung auf bereits verwendete E-Mail-Adressen vorhanden.
- **Testlücke:** In den bisher betrachteten Tests war kein eigener View-/HTTP-Integrationstest erkennbar, der den vollständigen Ablauf der doppelten E-Mail-Registrierung einschließlich der angezeigten Fehlermeldung und des unveränderten Datenbankzustands prüft.

---

### Risiko 2: Falsche Rollenvergabe oder unzureichende Zugriffskontrolle

**Beschreibung des Risikos**

Wenn ein Benutzer der falschen Rolle zugeordnet wird oder eine Zugriffskontrolle fehlt, könnte ein Einreicher Funktionen eines Veranstalters nutzen oder umgekehrt.

**Bewertung**

- **Eintrittswahrscheinlichkeit:** mittel
- **Auswirkung:** hoch
- **Priorität:** hoch

**Warum ist das wichtig?**

Die Anwendung unterscheidet zwei Benutzergruppen mit unterschiedlichen Aufgaben. Eine fehlerhafte Rollenprüfung kann dazu führen, dass Benutzer nicht erlaubte Aktionen ausführen oder auf Funktionen zugreifen, die nicht für sie bestimmt sind.

**Abgeleitete Testbedingungen**

1. Als Einreicher anmelden und eine ausschließlich für Veranstalter vorgesehene Funktion aufrufen.
2. Als Veranstalter anmelden und eine ausschließlich für Einreicher vorgesehene Funktion aufrufen.
3. Den Zugriff jeweils über die normale Navigation und – soweit möglich – durch direkten Aufruf der URL testen.
4. Prüfen, ob der Zugriff verweigert wird und keine unzulässige Aktion ausgeführt wird.
5. Prüfen, ob ein Benutzer nach der Registrierung die erwartete Rolle besitzt.

**Geeignetes Testniveau**

System- bzw. Integrationstest: Die Anmeldung, Rolleninformation, Zugriffskontrolle und geschützte Funktion werden gemeinsam geprüft.

**Bisherige Erkenntnisse / Nachweis**

- Im Authentication-Bereich gibt es rollenbezogene Zugriffskontrollen bzw. Decorators.
- Diese werden in Ansichten für unterschiedliche Funktionen verwendet.
- Die konkreten Negativtests für alle Kombinationen aus Rolle und geschützter Funktion sollten als gezielte Testfälle dokumentiert und ausgeführt werden, sofern sie nicht bereits an anderer Stelle im Testbestand nachgewiesen sind.

---

### Risiko 3: Passwörter werden nicht sicher gespeichert

**Beschreibung des Risikos**

Wenn Passwörter im Klartext oder ohne geeignete Hashing-Verfahren gespeichert würden, könnten sie bei einem Zugriff auf die Datenbank offengelegt werden.

**Bewertung**

- **Eintrittswahrscheinlichkeit:** mittel
- **Auswirkung:** hoch
- **Priorität:** hoch

**Warum ist das wichtig?**

Passwörter sind besonders sensible Zugangsdaten. Eine unsichere Speicherung könnte dazu führen, dass Angreifer Benutzerkonten übernehmen.

**Abgeleitete Testbedingungen**

1. Ein Benutzer registriert sich mit einem Passwort.
2. Den gespeicherten Passwortwert prüfen.
3. Sicherstellen, dass der gespeicherte Wert nicht dem eingegebenen Klartextpasswort entspricht.
4. Prüfen, ob eine Anmeldung mit dem ursprünglichen Passwort weiterhin möglich ist.

**Geeignetes Testniveau**

Integrationstest des Registrierungs- und Authentifizierungsablaufs.

**Bisherige Erkenntnisse / Nachweis**

- In den betrachteten Authentication-Tests gibt es eine Prüfung, dass das Passwort gehasht gespeichert wird.
- Die Prüfung des Passwort-Hashings ist ein konkreter Nachweis für diesen Teilaspekt.
- Daraus folgt **nicht**, dass Datenbankverschlüsselung oder verschlüsselte Datenübertragung getestet wurden.

---

## Priorisierung im Überblick

| Risiko | Eintritt | Auswirkung | Priorität | Schwerpunkt |
|---|---|---|---|---|
| Doppelte E-Mail-Adresse | Hoch | Hoch | Hoch | Eindeutigkeit und Datenintegrität |
| Falsche Rolle / unberechtigter Zugriff | Mittel | Hoch | Hoch | Autorisierung |
| Unsichere Passwortspeicherung | Mittel | Hoch | Hoch | Schutz von Zugangsdaten |


---

## Ein Risiko vollständig nachvollziehen: doppelte E-Mail-Adresse

Dieses Beispiel zeigt den Weg von der Produktanforderung bis zum Testnachweis.

| Schritt | Inhalt |
|---|---|
| Qualitätsziel | Benutzerkonten sollen eindeutig zugeordnet werden können. |
| Produktrisiko | Dieselbe E-Mail-Adresse wird für mehrere Konten akzeptiert. |
| Mögliche Auswirkung | Mehrdeutige Benutzerzuordnung und inkonsistente Kontodaten. |
| Testpriorität | Hoch, wegen der möglichen Auswirkungen auf Identität und Datenintegrität. |
| Testbedingung | Eine bereits verwendete E-Mail-Adresse erneut registrieren – auch über die jeweils andere Benutzerrolle. |
| Testniveau | Integrationstest von Registrierungs-View, Formular und Datenbank. |
| Erwartetes Ergebnis | Registrierung wird abgelehnt, eine passende Fehlermeldung erscheint und es wird kein zweites Konto angelegt. |
| Vorhandener Hinweis | Issue #143 und PR #146 dokumentieren einen entsprechenden Fehler- und Korrekturverlauf. |
| Noch wichtiger Nachweis | Ein automatisierter Integrationstest sollte den vollständigen Ablauf und den Datenbankzustand absichern. |
---

## Offene Punkte für die Diskussion

- Sind alle Kombinationen aus Benutzerrolle und geschützter Funktion durch Negativtests abgedeckt?
- Gibt es neben der Prüfung in der View auch eine Datenbankregel, die doppelte E-Mail-Adressen zuverlässig verhindert?
- Wie wird die sichere Übertragung sensibler Daten in der bereitgestellten Umgebung nachgewiesen?
- Welche zusätzlichen Integrationstests sollten vor einer Freigabe ergänzt werden?
