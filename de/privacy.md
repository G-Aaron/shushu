# Datenschutzerklärung · 熟塾·灵

**Inkrafttreten: 14. Dezember 2026｜Version 1.1**

*Dies ist eine Übersetzung aus Höflichkeit. Bei Abweichungen ist die chinesische Fassung maßgeblich.*

> Betreiber: Renpeng Gao (高仁鹏), Einzelentwickler
> Kontakt-E-Mail: support@evokeself.com

Diese Erklärung gilt für die Shushu-App-Familie auf iOS/iPadOS: „熟塾·专业版" (`com.shushu.learn`), „熟塾·灵" (`com.shushu.cn.soul.learn`) und „Shushu Soul" international (`com.shushu.soul.learn`).

## I. In einem Satz

**Ihre Lerndaten befinden sich standardmäßig ausschließlich auf Ihrem Gerät.** Nur wenn Sie sich anmelden und die Cloud-KI nutzen, werden die Inhalte des jeweiligen Gesprächs zur Erzeugung einer Antwort an den Modellanbieter übermittelt; wir speichern die Chat-Inhalte nicht.

## II. Welche Informationen wir verarbeiten

| Kategorie | Konkrete Inhalte | Zweck | Verlässt das Gerät |
|---|---|---|---|
| Lerndaten | Skills, Karten, Wiederholungsprotokolle, Fehleraufzeichnungen, Statistiken | Bereitstellung der Lern- und Wiederholungsfunktionen | Standardmäßig nein; nach Aktivierung der iCloud-Synchronisierung Speicherung in der privaten Datenbank Ihres eigenen iCloud-Kontos |
| Gesprächsinhalte | Von Ihnen im Chat eingegebene Texte, Bilder sowie die zum Verständnis des Kontexts erforderlichen Verlaufsausschnitte | Erzeugung von Antworten, automatische Kartenerstellung | Nur bei Anmeldung und Nutzung der Cloud-KI: Übermittlung an den Modellanbieter; eine Kopie wird lokal gespeichert |
| Kontoidentifikatoren | Die von „Sign in with Apple" zurückgegebene anonyme Nutzerkennung (sub), die von Ihnen im Apple-Anmeldedialog zur Weitergabe freigegebene E-Mail-Adresse und Ihr Name, optionaler Spitzname | Anmeldung, geräteübergreifende Erkennung, Wiederherstellung von Käufen | Ja, gespeichert auf unseren Servern |
| Abonnement und Punkte | Transaktionskennung, Abonnementstatus, Punktestand | Bereitstellung der Pro-Leistungen und Abrechnung | Ja, gespeichert auf unseren Servern; die Zahlung wird von Apple abgewickelt, wir haben **keinen Zugriff** auf Ihre Zahlungskartendaten |
| Geräteberechtigungen | Mitteilungen, Mikrofon, Kamera, Fotomediathek, Dateien | Erinnerungen, Spracheingabe, Fotografieren/Importieren von Materialien | Nur nach Ihrer Berechtigung und nur bei Bedarf; die Original-Fotomediathek wird nicht hochgeladen |

**Wir erheben nicht**: genauen Standort, Kontakte, Kalender, Gesundheitsdaten, Werbekennungen (IDFA), biometrische Daten. Die aktuelle Version **bindet kein Werbe-SDK ein**.

## III. Wie die Cloud-KI Ihre Gespräche verarbeitet

1. Wenn Sie eine Nachricht senden, übermittelt die App **die aktuelle Eingabe** und den erforderlichen Kontext an unseren Server;
2. Der Server leitet sie mit den Modell-Zugangsdaten an den Modellanbieter weiter (derzeit **DeepSeek (深度求索)**, Server in Festlandchina), der die Antwort erzeugt;
3. Nach Rückgabe der Antwort **schreibt der Server nichts in eine Datenbank und speichert keine Gesprächsinhalte**; erfasst werden lediglich die erforderlichen Nutzungszähler (für Punkteabzug und Ratenbegrenzung);
4. Der Modellanbieter verarbeitet die von ihm empfangenen Inhalte nach seiner eigenen Datenschutzrichtlinie; auf dessen Aufbewahrungsfristen haben wir keinen Einfluss, wir übermitteln ihm jedoch keine Kontoidentifikatoren.

Wenn Sie nicht möchten, dass Inhalte das Gerät verlassen, können Sie: sich nicht anmelden oder ein lokales kleines Modell bzw. den Offline-Tutor-Modus verwenden; in diesem Fall findet das Gespräch vollständig auf dem Gerät statt.

## IV. iCloud-Synchronisierung (optional, Pro-Leistung)

Nach der Aktivierung werden Karten, Wiederholungsprotokolle und das Seelenprofil in die **private Datenbank Ihres eigenen iCloud-Kontos** (CloudKit) geschrieben, die von Apple gehostet wird und auf die wir keinen Zugriff haben. iCloud in Festlandchina wird von Yunshang Guizhou (云上贵州) betrieben. Nach Deaktivierung der Synchronisierung verbleiben die Daten ausschließlich auf dem Gerät.

## V. Speicherdauer

- Daten auf dem Gerät: bis Sie die App löschen oder die Daten manuell leeren;
- Server-Kontodaten: bis Sie Ihr Konto löschen; nach der Löschung werden sie innerhalb von 30 Tagen gelöscht oder anonymisiert;
- Nutzungszähler: 12 Monate zur Abrechnung und Risikokontrolle.

## VI. Minderjährige

- Dieses Produkt richtet sich an Lernende ab 12 Jahren; Nutzer unter 14 Jahren sollten es unter Anleitung eines Erziehungsberechtigten verwenden;
- Die Version „熟塾·指导" wird von Eltern/Lehrkräften verwendet; die Schülerversion enthält keine offenen Chat- und Social-Funktionen;
- Wir erheben nicht aktiv den echten Namen, die Schule oder die Anschrift von Minderjährigen. Erziehungsberechtigte können uns kontaktieren, um die betreffenden Daten löschen zu lassen.

## VII. Ihre Rechte

| Recht | So gehen Sie vor |
|---|---|
| Auskunft/Berichtigung | In der App unter „Einstellungen → Seele & Kraft → Meine Informationen" Fakten-Erinnerungen einsehen und bearbeiten |
| Export | Einstellungen → Daten & Datenschutz → Exportieren (JSON) |
| Löschung der Daten auf dem Gerät | Einstellungen → Daten & Datenschutz → Leeren oder App löschen |
| Kontolöschung | Einstellungen → Konto & Mitgliedschaft → Konto löschen (Löschung des Serverkontos + Widerruf der Apple-Autorisierung; die lokalen Lerndaten bleiben erhalten, über deren Löschung entscheiden Sie) |
| Beschwerde | E-Mail an die oben genannte Kontaktadresse; wir antworten innerhalb von 15 Werktagen |

## VIII. Sicherheit

- Übertragung über HTTPS/TLS;
- Kryptografische Zugangsdaten des Servers (Modell-Keys) werden mit AES-256-GCM verschlüsselt gespeichert;
- Der Datenbankzugriff ist genehmigungspflichtig, Betriebsvorgänge werden protokolliert;
- Bei einem Datensicherheitsvorfall informieren wir Sie gemäß den gesetzlichen Anforderungen und melden den Vorfall den Aufsichtsbehörden.

## IX. Aktualisierungen dieser Erklärung

Wesentliche Änderungen werden in der App per Dialog angekündigt und das Inkrafttretensdatum auf dieser Seite wird aktualisiert. Mit der weiteren Nutzung erklären Sie sich mit der aktualisierten Erklärung einverstanden.

## X. Kontakt

- E-Mail: support@evokeself.com
