FROM nginx:alpine

WORKDIR /usr/share/nginx/html

COPY cipo-pack/ .

EXPOSE 80

CMD ["nginx", "-g", "daemon off;"]
