FROM nginx:alpine

WORKDIR /usr/share/nginx/html

COPY cipo-pack/ .

EXPOSE 980

CMD ["nginx", "-g", "daemon off;"]
