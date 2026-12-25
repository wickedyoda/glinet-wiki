# Static image of the GL.iNet & r/GlInet wiki: docsify site served by nginx.
FROM nginx:alpine@sha256:25a0ee122bb000ec1286aa01f6dd34c8e01fb1a2c730e723398c513093cdc2c8

COPY nginx.conf /etc/nginx/conf.d/default.conf
COPY index.html README.md _sidebar.md /usr/share/nginx/html/
COPY pages/ /usr/share/nginx/html/pages/

EXPOSE 80

HEALTHCHECK --interval=30s --timeout=5s --start-period=5s --retries=3 \
  CMD wget -q --spider http://127.0.0.1/ || exit 1
