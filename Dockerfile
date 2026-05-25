# ============================================================
# Mel braids — Site vitrine statique
# Image nginx alpine, légère et rapide.
# ============================================================
FROM nginx:1.27-alpine

LABEL org.opencontainers.image.title="Mel braids — Site vitrine"
LABEL org.opencontainers.image.description="Site statique pour le salon de coiffure Mel braids"
LABEL org.opencontainers.image.source="https://github.com/melbraids/site"

# Conf nginx personnalisée (gzip, cache assets, fallback index.html)
COPY nginx.conf /etc/nginx/conf.d/default.conf

# Contenu du site
COPY index.html /usr/share/nginx/html/index.html
COPY assets /usr/share/nginx/html/assets

# Healthcheck simple
HEALTHCHECK --interval=30s --timeout=3s --start-period=5s --retries=3 \
  CMD wget -q --spider http://localhost/ || exit 1

EXPOSE 80

CMD ["nginx", "-g", "daemon off;"]
