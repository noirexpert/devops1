FROM alpine:3.12

WORKDIR /app

COPY server.py .

EXPOSE 8000

CMD [ "python" , "server.py"]