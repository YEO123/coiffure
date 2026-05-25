# Mel braids — Site vitrine

Site statique (HTML/CSS/JS) servi par nginx dans un conteneur Docker.

## Lancement rapide

### Avec Docker Compose (recommandé)

```bash
docker compose up -d --build
```

Le site est disponible sur **http://localhost:8088**.

Pour l'arrêter :

```bash
docker compose down
```

### Avec Docker seul

```bash
docker build -t melbraids/site .
docker run -d -p 8088:80 --name melbraids-site melbraids/site
```

## Structure

```
site/
├── Dockerfile          # Image nginx alpine
├── nginx.conf          # Conf nginx (gzip, cache, sécurité)
├── docker-compose.yml  # Orchestration
├── .dockerignore
├── index.html
└── assets/
    ├── css/styles.css
    ├── js/script.js
    └── img/...
```

## Mise en production

L'image écoute sur le port 80 à l'intérieur du conteneur.
Derrière un reverse proxy (Traefik, Caddy, nginx hôte) en HTTPS, exposez
simplement le port 80 du conteneur.
