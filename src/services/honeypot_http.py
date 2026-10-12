import socket
import threading
from sources.gestionnaire_logs import enregistrer_attaque


def traiter_client_http(client_socket, adresse_client):
    try:
        #on récupère la requête et on ignore les caractères bizarres si ça plante
        requete = client_socket.recv(1024).decode("utf-8", errors="ignore")

        #on isole juste la toute première ligne pour avoir la méthode et le chemin
        lignes = requete.split("\r\n")
        ligne_commande = lignes[0] if lignes else "REQUETE_INVALIDE"

        #on envoie tout ça à notre script de log pour garder une trace
        enregistrer_attaque(
            protocole="HTTP",
            ip_source=adresse_client[0],
            port_source=adresse_client[1],
            donnees={"requete_http": ligne_commande, "entetes": requete[:200]},
        )

        #on fabrique une fausse page admin pour faire croire à l'attaquant qu'il a trouvé un point sensible
        reponse = (
            "HTTP/1.1 200 OK\r\n"
            "Content-Type: text/html\r\n"
            "Server: Apache/2.4.41 (Ubuntu)\r\n\r\n"
            "<html><body><h1>Connexion Administration</h1></body></html>"
        )
        #on lui renvoie la fausse page
        client_socket.sendall(reponse.encode("utf-8"))
    except Exception as e:
        #si le client se déconnecte brutalement on s'en fout et on passe au suivant
        pass
    finally:
        #on ferme le socket proprement pour pas saturer la RAM
        client_socket.close()


def demarrer_honeypot_http(hote="0.0.0.0", port=8080):
    #on crée un socket standard en mode tcp/ip
    serveur = socket.socket(socket.AF_INET, socket.SOCK_STREAM)

    #ça évite de bloquer le port si on doit redémarrer le script à la va-vite
    serveur.setsockopt(socket.SOL_SOCKET, socket.SO_REUSEADDR, 1)

    #on écoute sur toutes les interfaces réseau disponibles sur le port choisi
    serveur.bind((hote, port))

    #on lance l'écoute avec une petite file d attente, ici c'est 5
    serveur.listen(5)
    print(f"[+] Honeypot HTTP en écoute sur le port {port}...")

    #boucle infinie pour chasser les attaquants non-stop
    while True:
        #on accepte la nouvelle connexion
        client, adresse = serveur.accept()

        #on lance un thread séparé pour chaque client pour pas que le serveur freeze
        t = threading.Thread(
            target=traiter_client_http, args=(client, adresse), daemon=True
        )
        t.start()
