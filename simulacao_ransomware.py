"""Demonstração local e reversível de criptografia de um arquivo fictício.

O script opera somente em arquivos de nome fixo dentro de ./laboratorio_demo.
Não recebe caminhos externos e não toca em documentos fora do laboratório.
"""
import argparse
from pathlib import Path

from cryptography.fernet import Fernet, InvalidToken

BASE_DIR = Path(__file__).resolve().parent
LAB_DIR = BASE_DIR / "laboratorio_demo"
ORIGINAL = LAB_DIR / "arquivo_ficticio.txt"
ENCRYPTED = LAB_DIR / "arquivo_ficticio.txt.fernet"
RESTORED = LAB_DIR / "arquivo_ficticio_restaurado.txt"
KEY_FILE = LAB_DIR / "chave_demo.key"


def criptografar() -> None:
    if not ORIGINAL.is_file():
        raise FileNotFoundError(
            f"Arquivo de teste não encontrado: {ORIGINAL.relative_to(BASE_DIR)}"
        )

    key = Fernet.generate_key()
    cipher = Fernet(key)
    ENCRYPTED.write_bytes(cipher.encrypt(ORIGINAL.read_bytes()))
    KEY_FILE.write_bytes(key)

    print(f"Arquivo original preservado: {ORIGINAL.relative_to(BASE_DIR)}")
    print(f"Cópia criptografada: {ENCRYPTED.relative_to(BASE_DIR)}")
    print(f"Chave de demonstração salva em: {KEY_FILE.relative_to(BASE_DIR)}")
    print("Use --descriptografar para restaurar uma cópia legível.")


def descriptografar() -> None:
    if not ENCRYPTED.is_file():
        raise FileNotFoundError(
            f"Arquivo criptografado não encontrado: {ENCRYPTED.relative_to(BASE_DIR)}"
        )
    if not KEY_FILE.is_file():
        raise FileNotFoundError(
            f"Chave de demonstração não encontrada: {KEY_FILE.relative_to(BASE_DIR)}"
        )

    try:
        restored = Fernet(KEY_FILE.read_bytes()).decrypt(ENCRYPTED.read_bytes())
    except InvalidToken as error:
        raise ValueError("A chave não corresponde ao arquivo criptografado.") from error

    RESTORED.write_bytes(restored)
    print(f"Cópia descriptografada: {RESTORED.relative_to(BASE_DIR)}")
    print("O arquivo original e a cópia criptografada foram preservados.")


def main() -> None:
    parser = argparse.ArgumentParser(
        description="Simulação reversível limitada ao arquivo fictício do laboratório."
    )
    operation = parser.add_mutually_exclusive_group(required=True)
    operation.add_argument(
        "--criptografar", action="store_true", help="gera a cópia criptografada e a chave"
    )
    operation.add_argument(
        "--descriptografar",
        "--decriptografar",
        dest="descriptografar",
        action="store_true",
        help="restaura uma cópia legível usando a chave salva",
    )
    args = parser.parse_args()

    LAB_DIR.mkdir(exist_ok=True)
    try:
        if args.criptografar:
            criptografar()
        else:
            descriptografar()
    except (FileNotFoundError, ValueError) as error:
        parser.error(str(error))


if __name__ == "__main__":
    main()
