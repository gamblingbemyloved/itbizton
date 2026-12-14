import secrets
import string


def get_length() -> int:
    """Bekéri a jelszó hosszát, legalább 12 karaktert kér."""
    while True:
        raw = input("Add meg a jelszó hosszát (alapértelmezett 12, min. 12): ").strip()
        if raw == "":
            return 12
        try:
            length = int(raw)
            if length < 12:
                print("Legalább 12 karakteres legyen!")
                continue
            return length
        except ValueError:
            print("Kérlek számot adj meg!")


def ask_yes_no(question: str, default: bool = True) -> bool:
    """Igen/nem kérdést tesz fel, és kezeli a hibás bemenetet."""
    hint = "[I/n]" if default else "[i/N]"
    while True:
        raw = input(f"{question} {hint}: ").strip().lower()
        if raw == "":
            return default
        if raw in {"i", "igen", "y", "yes"}:
            return True
        if raw in {"n", "nem", "no"}:
            return False
        print("Hibás bemenet! Írj 'i'-t (igen) vagy 'n'-t (nem), vagy nyomj Entert.")


def build_charset() -> str:
    """Bekéri a kívánt karakterkészleteket, és összefűzi őket."""
    special_chars = "!@#$%^&*()-_=+[]{}"

    while True:
        use_lower = ask_yes_no("Legyen benne kisbetű (a-z)?", default=True)
        use_upper = ask_yes_no("Legyen benne nagybetű (A-Z)?", default=True)
        use_digits = ask_yes_no("Legyen benne szám (0-9)?", default=True)
        use_special = ask_yes_no("Legyen benne különleges karakter?", default=True)

        charset = ""
        if use_lower:
            charset += string.ascii_lowercase
        if use_upper:
            charset += string.ascii_uppercase
        if use_digits:
            charset += string.digits
        if use_special:
            charset += special_chars

        if charset:
            return charset

        print("Legalább egy karakterkészletet engedélyezni kell! Próbáld újra.")


def generate_password(length: int, charset: str) -> str:
    """Biztonságos véletlen jelszót generál a secrets modul segítségével."""
    return "".join(secrets.choice(charset) for _ in range(length))


def main() -> None:
    length = get_length()
    charset = build_charset()
    password = generate_password(length, charset)
    print("Generált jelszó:", password)


if __name__ == "__main__":
    main()