"""Servidor didático que recebe somente mensagens de teclas fictícias via loopback."""
import json
import socket
from datetime import datetime, timezone
from pathlib import Path

HOST = "127.0.0.1"  # aceita conexões apenas deste computador
PORT = 8765
BASE_DIR = Path(__file__).resolve().parent
LAB_DIR = BASE_DIR / "laboratorio_demo"
LOG = LAB_DIR / "teclas_recebidas.jsonl"


def main() -> None:
    LAB_DIR.mkdir(exist_ok=True)
    print(f"Servidor de demonstração ouvindo em {HOST}:{PORT}")
    print("Use Ctrl+C para encerrar.")

    with socket.socket(socket.AF_INET, socket.SOCK_STREAM) as server:
        server.setsockopt(socket.SOL_SOCKET, socket.SO_REUSEADDR, 1)
        server.bind((HOST, PORT))
        server.listen(1)
        try:
            while True:
                connection, address = server.accept()
                with connection:
                    print(f"Conexão local recebida de {address[0]}")
                    reader = connection.makefile("r", encoding="utf-8")
                    with LOG.open("a", encoding="utf-8") as output:
                        for line in reader:
                            try:
                                event = json.loads(line)
                                if event.get("type") != "demo_key" or not isinstance(event.get("key"), str):
                                    continue
                                record = {
                                    "received_at": datetime.now(timezone.utc).isoformat(),
                                    "key": event["key"],
                                }
                                output.write(json.dumps(record, ensure_ascii=False) + "\n")
                                output.flush()
                                print(f"Tecla fictícia registrada: {event['key']}")
                            except json.JSONDecodeError:
                                print("Mensagem inválida ignorada.")
        except KeyboardInterrupt:
            print("\nServidor encerrado.")


if __name__ == "__main__":
    main()
