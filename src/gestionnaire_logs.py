import json
import logging
from datetime import datetime

#le fichier où on va stocker toutes les attaques au format json
LOG_FILE = "journal_attaques.json"


def enregistrer_attaque(protocole, ip_source, port_source, donnees):
    evenement = {
        #on prend l'heure utc actuelle pour être précis et calé sur le bon fuseau
        "horodatage": datetime.utcnow().isoformat(),
        "protocole": protocole,
        "ip_source": ip_source,
        "port_source": port_source,
        "donnees": donnees,
    }

    #un petit print rapide pour voir ce qui se passe en direct dans le terminal
    print(
        f"[{protocole}] Attaque détectée depuis {ip_source}:{port_source} - {donnees}"
    )

    #on ouvre le fichier en mode ajout pour pas écraser les anciens logs
    with open(LOG_FILE, "a", encoding="utf-8") as f:
        #on transforme le dico en texte json propre avec un saut de ligne pour séparer les entrées
        f.write(json.dumps(evenement, ensure_ascii=False) + "\n")
