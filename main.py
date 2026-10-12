import threading
import time
from sources.services.honeypot_generique import (
    SERVICES_TEXTE,
    demarrer_service_texte,
)
from sources.services.honeypot_http import demarrer_honeypot_http
from sources.services.honeypot_ssh import demarrer_honeypot_ssh


def main():
    print("=== DÉMARRAGE DU HONEYPOT MULTI-SERVICES ===")

    #lancement de tous les services texte (FTP, Telnet, SMTP, POP3...) via le fichier python générique
    for nom_service in SERVICES_TEXTE:
        t = threading.Thread(
            target=demarrer_service_texte, args=(nom_service,), daemon=True
        )
        t.start()

    #lancement des services spécifiques (HTTP et SSH)
    threading.Thread(
        target=demarrer_honeypot_http, kwargs={"port": 8080}, daemon=True
    ).start()
    threading.Thread(
        target=demarrer_honeypot_ssh, kwargs={"port": 2222}, daemon=True
    ).start()

    print("[+] Tous les ports/services écourtés sont opérationnels !")

    try:
        while True:
            time.sleep(1)
    except KeyboardInterrupt:
        print("\n[-] Arrêt du Honeypot.")


if __name__ == "__main__":
    main()