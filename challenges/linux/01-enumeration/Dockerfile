FROM alpine:3.20

RUN apk add --no-cache openssh-server openssh-keygen iptables

RUN adduser -D -s /bin/sh player \
    && echo 'player:playerctf!' | chpasswd \
    && adduser -D -s /bin/sh alice \
    && echo 'alice:Winter2024!' | chpasswd \
    && mkdir -p /home/player/.ssh \
    && chmod 700 /home/player/.ssh

COPY team.cfg /etc/team.cfg

COPY entrypoint.sh /entrypoint.sh
COPY fw.sh /fw.sh
COPY reset.sh /usr/local/bin/reset.sh
RUN chmod +x /entrypoint.sh /fw.sh /usr/local/bin/reset.sh

EXPOSE 22

CMD ["/entrypoint.sh"]
