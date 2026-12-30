# Schwimmen-Monitor
Prüft ausschließlich die Kurs-IDs **18452** und **18458** in der Übersicht des Stadtbads Heslach. Die GitHub-Action ist auf fünf Minuten eingestellt, tatsächliche Starts können sich verzögern.

## Einrichten
1. ZIP entpacken und die Dateien samt `.github/workflows/monitor.yml` in das Repository hochladen.
2. GitHub > Actions > Kursmonitor > Run workflow einmal ausführen.
3. Unter Actions das Protokoll prüfen. Bei möglichen Buchungen wird ein GitHub-Issue erstellt.
4. Zusätzliche Kurse können in `courses.json` konfiguriert werden, sofern sie auf derselben Übersicht erscheinen. Der Parser ist zunächst nur für die beiden Babyschwimmen-Kurse ausgelegt.

**Wichtig:** Noch keine Warenkorb-Funktion und kein E-Mail-Versand. Ein positiver Hinweis ist keine Reservierung. Bei ausbleibendem eindeutigen Befund erfolgt kein Alarm. Für E-Mail und Warenkorb ist eine weitere Entwicklungs- und Testphase nötig.
