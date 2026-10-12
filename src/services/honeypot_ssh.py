import socket
import threading
import paramiko
from sources.gestionnaire_logs import enregistrer_attaque

#on génère une clé rsa de 2048 bits pour que le serveur ssh ait l'air légitime
CLE_HOTE = paramiko.RSAKey.generate(2048)


class InterfaceServeurSSH(paramiko.ServerInterface):

    def __init__(self, adresse_client):
        self.adresse_client = adresse_client

    def check_auth_password(self, username, password):
        #on intercepte direct les identifiants saisis par le bot ou l'attaquant
        enregistrer_attaque(
            protocole="SSH",
            ip_source=self.adresse_client,
            port_source=self.adresse_client,
            donnees={"nom_utilisateur": username, "mot_de_passe": password},
        )
        #on lui renvoie un échec d authentification pour qu'il continue à essayer d'autres mots de passe
        return paramiko.AUTH_FAILED

    def get_allowed_auths(self, username):
        #on dit au client que la seule méthode acceptée ici c est le mot de passe classique
        return "password"


def traiter_client_ssh(client_socket, adresse_client):
    try:
        #on initialise le protocole de transport sécurisé de paramiko
        transport = paramiko.Transport(client_socket)
        #on lui injecte notre fausse clé d'hôte générée au début
        transport.add_server_key(CLE_HOTE)
        #on lie notre interface d'écoute personnalisée à cette connexion
        serveur = InterfaceServeurSSH(adresse_client)
        #on démarre le faux serveur ssh pour négocier la connexion avec le client
        transport.start_server(server=serveur)
    except Exception:
        #si la négociation ssh foire ou si l attaquant coupe on passe
        pass


def demarrer_honeypot_ssh(hote="0.0.0.0", port=2222):
    #on instancie un socket tcp standard
    serveur = socket.socket(socket.AF_INET, socket.SOCK_STREAM)
    #on force la réutilisation du port pour pas poireauter si le script redémarre
    serveur.setsockopt(socket.SOL_SOCKET, socket.SO_REUSEADDR, 1)
    #on écoute sur toutes les ips de la machine sur le port configuré (par défaut 2222)
    serveur.bind((hote, port))
    #on limite la file d'attente à 5 connexions max
    serveur.listen(5)
    print(f"[+] Honeypot SSH en écoute sur le port {port}...")

    while True:
        #on valide l'arrivée de la nouvelle connexion
        client, adresse = serveur.accept()
        #on isole l attaquant dans un thread à part pour garder le serveur dispo
        t = threading.Thread(
            target=traiter_client_ssh, args=(client, adresse), daemon=True
        )
        t.start()
