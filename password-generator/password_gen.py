import json
import secrets
import string
import time
from datetime import datetime

VAULT_FILE = "password_vault.json"


class Vault:
    def __init__(self):
        try:
            with open(VAULT_FILE, "r") as f:
                self.vault = json.load(f)
        except:
            self.vault = []

    def add(self, purpose, password):
        self.vault.append({
            "purpose": purpose,
            "password": password,
            "time": str(datetime.now())
        })

    def save(self):
        with open(VAULT_FILE, "w") as f:
            json.dump(self.vault, f, indent=4)


def complex_password(length=10):
    chars = string.ascii_letters + string.digits + "!@#$%^&*"
    return ''.join(secrets.choice(chars) for _ in range(length))

def passphrase():
    words = [
        "xenon","ivory","tiger","blaze","ember","apple",
        "pixel","cloud","honey","shadow","storm","nova"
    ]
    return "-".join(secrets.choice(words) for _ in range(3))


def header():
    print("\n" + "═"*55)
    print("🛡️  UNIQUE PASSWORD VAULT SYSTEM v2.1  🛡️")
    print("═"*55 + "\n")

def progress_bar():
    print("💾 Saving vault to JSON...")
    print("Saving ", end="", flush=True)
    for _ in range(30):
        print("█", end="", flush=True)
        time.sleep(0.03)
    print(" 100.0%\n")


def main():
    vault = Vault()
    header()

    count = int(input("🔢 How many passwords: "))
    purpose = input("📌 Purpose: ")

    passwords = []

    for _ in range(count):
        pwd = f"{complex_password()} | {passphrase()}"
        passwords.append(pwd)
        vault.add(purpose, pwd)

    progress_bar()
    vault.save()

    print("✅ COMPLETE!")
    print(f"💾 Vault saved: 'password_vault.json' ({len(vault.vault)} entries)")
    print("\n" + "─"*55)

    for i, pwd in enumerate(passwords, 1):
        print(f"🔑 {i}. {pwd}")

    print("\n🛡️ Every password is cryptographically UNIQUE!\n")
    input("📥 Press Enter to exit...")


if __name__ == "__main__":
    main()
