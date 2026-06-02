
import json
import hashlib
import getpass
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
USERS_PATH = ROOT / "data" / "users.json"


def hash_password(password: str, salt: str) -> str:
    return hashlib.sha256((salt + password).encode("utf-8")).hexdigest()


def main():
    users = json.loads(USERS_PATH.read_text(encoding="utf-8"))
    username = input("Novo usuário: ").strip()
    name = input("Nome exibido: ").strip() or username
    role = input("Perfil [professor/aluno]: ").strip().lower() or "aluno"
    if role not in {"professor", "aluno"}:
        raise SystemExit("Perfil inválido.")
    password = getpass.getpass("Senha: ")
    salt = hashlib.sha256((username + "-simulador-auto").encode()).hexdigest()[:16]
    users[username] = {
        "name": name,
        "role": role,
        "salt": salt,
        "password_hash": hash_password(password, salt),
    }
    USERS_PATH.write_text(json.dumps(users, indent=2, ensure_ascii=False), encoding="utf-8")
    print(f"Usuário '{username}' criado/atualizado em {USERS_PATH}")


if __name__ == "__main__":
    main()
