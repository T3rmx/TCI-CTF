FROM alpine:3.20

RUN apk add --no-cache openssh-server openssh-keygen sudo iptables

RUN adduser -D -s /bin/sh player \
    && echo 'player:playerctf!' | chpasswd \
    && mkdir -p /home/player/.ssh \
    && chmod 700 /home/player/.ssh

COPY sudoers.player /etc/sudoers.d/player
RUN chmod 440 /etc/sudoers.d/player

COPY entrypoint.sh /entrypoint.sh
COPY fw.sh /fw.sh
RUN chmod +x /entrypoint.sh /fw.sh

EXPOSE 22

CMD ["/entrypoint.sh"]
