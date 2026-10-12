##### **12/10/2026 :**



**Gestion des logs (gestionnaire\_logs.py)** : Un module central pour écrire chaque attaque au format JSON (journal\_attaques.json).



**SSH interactif + Sandbox (honeypot\_ssh.py)** : Un serveur SSH (via paramiko) qui accepte tous les mots de passe, simule un shell et exécute les commandes de l'attaquant dans un conteneur Docker alpine totalement isolé sans réseau (--network none).



**Modules interactifs dédiés :**



**HTTP (honeypot\_http.py) :** Fausse page WordPress (/wp-login.php), leurre sur les fichiers .env et fausse 404.



**FTP (honeypot\_ftp.py) :** Simulation des commandes USER, PASS, PWD, CWD, et capture des tentatives STOR/RETR.



**Redis (honeypot\_redis.py) :** Capture des commandes INFO, PING, AUTH.



**MySQL (honeypot\_mysql.py) :** Envoi du handshake binaire MySQL 5.7 et capture du paquet de login.



**Moteur générique (honeypot\_generique.py) :** Un socket générique pour gérer en faible interaction les autres protocoles (Telnet, SMTP, POP3, LDAP, RDP).



**Point d'entrée (main.py) :** Un script multi-threadé qui lance tous les services en parallèle sur leurs ports respectifs.



**Arborescence \& Git :** Structuration propre dans sources/services/ avec les \_\_init\_\_.py, le requirements.txt (paramiko), et le tout pushé sur GitHub.





