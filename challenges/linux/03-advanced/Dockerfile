FROM alpine:3.20

RUN apk add --no-cache openssh-server openssh-keygen iptables

RUN addgroup -S ops \
    && adduser -D -s /bin/sh player \
    && echo 'player:playerctf!' | chpasswd \
    && adduser player ops \
    && mkdir -p /opt/scripts /home/player/.ssh \
    && chmod 700 /home/player/.ssh

COPY backup.sh /opt/scripts/backup.sh
RUN chown root:ops /opt/scripts/backup.sh \
    && chmod 664 /opt/scripts/backup.sh \
    && chmod +x /opt/scripts/backup.sh

COPY crontab.root /etc/crontabs/root
RUN chmod 644 /etc/crontabs/root

COPY entrypoint.sh /entrypoint.sh
COPY fw.sh /fw.sh
COPY reset.sh /usr/local/bin/reset.sh
RUN chmod +x /entrypoint.sh /fw.sh /usr/local/bin/reset.sh

EXPOSE 22

CMD ["/entrypoint.sh"]
