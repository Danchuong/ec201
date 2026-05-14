FROM node:20-alpine

WORKDIR /app

COPY package*.json ./
RUN npm install

COPY workers ./workers

CMD ["npm", "run", "workers"]
