import threading
import time
from sources.services.honeypot_generique import SERVICES_TEXTE, demarrer_service_texte
from sources.services.honeypot_http import demarrer_honeypot_http
from sources.services.honeypot_ssh import demarrer_honeypot_ssh
from sources.services.honeypot_ftp import demarrer_honeypot_ftp
from sources.services.honeypot_redis import demarrer_honeypot_redis
from sources.services.honeypot_mysql import demarrer_honeypot_mysql


def main():
    print("=== DÉMARRAGE DU HONEYPOT ===")

    #1. modules à moyenne interaction
    #on lance chaque serveur spécifique dans son propre thread indépendant en arrière-plan
    threading.Thread(target=demarrer_honeypot_http, kwargs={"port": 8080}, daemon=True).start()
    threading.Thread(target=demarrer_honeypot_ssh, kwargs={"port": 2222}, daemon=True).start()
    threading.Thread(target=demarrer_honeypot_ftp, kwargs={"port": 2121}, daemon=True).start()
    threading.Thread(target=demarrer_honeypot_redis, kwargs={"port": 6379}, daemon=True).start()
    threading.Thread(target=demarrer_honeypot_mysql, kwargs={"port": 3306}, daemon=True).start()

    #2. modules génériques (LDAP, RDP, Telnet, SMTP...)
    #on boucle sur le dictionnaire pour pas avoir à écrire chaque service à la main
    for nom_service in SERVICES_TEXTE:
        #on esquive ceux qu'on a déjà codé de manière plus interactive au-dessus
        if nom_service not in ["FTP", "MYSQL", "REDIS"]:
            #on crée un thread à la volée pour chaque protocole restant dans la liste
            threading.Thread(target=demarrer_service_texte, args=(nom_service,), daemon=True).start()

    print("[+] Tous les modules sont opérationnels !")

    try:
        #on bloque le script principal ici pour que l'ensemble des threads continue de tourner
        while True:
            #la petite pause d'une seconde évite de surcharger inutilement le processeur
            time.sleep(1)
    except KeyboardInterrupt:
        #si on fait un ctrl+c on intercepte le signal pour fermer l'application proprement
        print("\n[-] Arrêt du Honeypot.")

if __name__ == "__main__":
    main()
