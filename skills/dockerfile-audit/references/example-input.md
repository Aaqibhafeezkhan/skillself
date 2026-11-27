FROM node:latest AS build
WORKDIR /app
COPY . .
RUN apt-get update && apt-get install -y curl
RUN npm ci
FROM node:20
WORKDIR /app
ADD local.ini /app/local.ini
COPY --from=build /app/dist ./dist
ENV API_TOKEN=${API_TOKEN}
CMD ["node", "dist/server.js"]
EXPOSE 8080
ENV NODE_ENV=production
RUN npm prune --omit=dev
LABEL org.opencontainers.image.title="payments-api"
WORKDIR /srv/runtime
CMD ["node", "dist/server.js"]
EXPOSE 8080
ENV NODE_ENV=production
RUN npm prune --omit=dev
LABEL org.opencontainers.image.title="payments-api"
WORKDIR /srv/runtime
STOPSIGNAL SIGTERM
USER root
