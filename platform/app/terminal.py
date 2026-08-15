import json
import threading

import paramiko


def register_terminal(sock, app):
    @sock.route("/terminal/<challenge_id>")
    def terminal(ws, challenge_id):
        meta = app.challenges.get(challenge_id)
        if not meta or meta.get("kind") != "linux":
            ws.close()
            return

        host = meta.get("host")
        user = meta.get("user", "player")
        key_path = app.config["SSH_PRIVATE_KEY"]

        client = paramiko.SSHClient()
        client.set_missing_host_key_policy(paramiko.AutoAddPolicy())
        try:
            client.connect(
                host,
                port=22,
                username=user,
                key_filename=key_path,
                look_for_keys=False,
                allow_agent=False,
                timeout=10,
            )
            channel = client.invoke_shell(term="xterm-256color", width=120, height=30)
        except Exception:
            ws.send("\r\n[connection failed]\r\n")
            ws.close()
            return

        def reader():
            try:
                while True:
                    data = channel.recv(4096)
                    if not data:
                        break
                    ws.send(data)
            except Exception:
                pass
            finally:
                try:
                    ws.close()
                except Exception:
                    pass

        thread = threading.Thread(target=reader, daemon=True)
        thread.start()

        try:
            while True:
                message = ws.receive()
                if message is None:
                    break
                if isinstance(message, bytes):
                    channel.send(message)
                    continue
                try:
                    msg = json.loads(message)
                except (ValueError, TypeError):
                    channel.send(message)
                    continue
                if msg.get("type") == "input":
                    channel.send(msg.get("data", ""))
                elif msg.get("type") == "resize":
                    cols = int(msg.get("cols", 120))
                    rows = int(msg.get("rows", 30))
                    try:
                        channel.resize_pty(cols, rows)
                    except Exception:
                        pass
        except Exception:
            pass
        finally:
            try:
                channel.close()
            except Exception:
                pass
            try:
                client.close()
            except Exception:
                pass
