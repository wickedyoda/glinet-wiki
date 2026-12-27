# Static image of the GL.iNet & r/GlInet wiki: docsify site served by nginx.
# Base pinned by digest (dependabot/docker proposes refreshes). nginx:alpine is currently
# Alpine 3.24.4 and its pinned layer is older than the 3.24 repository, so the base packages
# are upgraded below — that is what actually removes the reported CVEs.
FROM nginx:alpine@sha256:25a0ee122bb000ec1286aa01f6dd34c8e01fb1a2c730e723398c513093cdc2c8

# busybox / busybox-binsh / ssl_client 1.37.0-r31 -> 1.37.0-r35
#   CVE-2026-124747 (wget FTP resume heap overflow), CVE-2026-140044 (httpd info disclosure),
#   CVE-2026-38753, CVE-2026-38754, CVE-2026-38755 (busybox DoS/heap issues), CVE-2025-60876
# zlib 1.3.2-r1 -> 1.4-r0
#   CVE-2026-4738
# Everything else in the layer moves to the current 3.24 release at the same time.
RUN apk upgrade --no-cache && apk update --no-cache && apk fix --no-cache

COPY nginx.conf /etc/nginx/conf.d/default.conf
COPY index.html README.md _sidebar.md /usr/share/nginx/html/
COPY pages/ /usr/share/nginx/html/pages/

EXPOSE 80

HEALTHCHECK --interval=30s --timeout=5s --start-period=5s --retries=3 \
  CMD wget -q --spider http://127.0.0.1/ || exit 1
