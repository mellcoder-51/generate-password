import secrets
import string
import time

ART = r"""
                    _.:._
                  ."\ | /".
.,__              "=.\:/.="              __,.
 "=.`"=._            /^\            _.="`.="
   ".'.'."=.=.=.=.-,/   \,-.=.=.=.=".'.'."
     `~.`.`.`.`.`.`.     .'.'.'.'.'.'.~`
        `~.`` ` `.`.\   /.'.' ' ''.~`
   jgs     `=.-~~-._ ) ( _.-~~-.=`
                    `\ /`
                     ( )
                      Y
"""


def generate_password(length, use_digits=True, use_special=True):
    groups = [string.ascii_letters]
    if use_digits:
        groups.append(string.digits)
    if use_special:
        groups.append(string.punctuation)

    if length < len(groups):
        raise ValueError(f"Длина пароля должна быть не меньше {len(groups)}")

    all_chars = "".join(groups)
    # Минимум по одному символу из каждой выбранной группы
    password = [secrets.choice(group) for group in groups]
    password += [secrets.choice(all_chars) for _ in range(length - len(groups))]
    secrets.SystemRandom().shuffle(password)

    return "".join(password)


def ask_yes_no(prompt):
    while True:
        answer = input(f"{prompt} (y/n): ").strip().lower()
        if answer in ("y", "n"):
            return answer == "y"
        print("Введите y или n.")


def ask_length(min_length):
    while True:
        try:
            length = int(input("Введите длину пароля: "))
        except ValueError:
            print("Нужно ввести целое число.")
            continue
        if length >= min_length:
            return length
        print(f"Минимальная длина: {min_length}.")


def startup_animation():
    for line in ART.strip("\n").splitlines():
        print(line, flush=True)
        time.sleep(0.1)

    for step in range(21):
        bar = "#" * step + "-" * (20 - step)
        print(f"\rЗапуск: [{bar}] {step * 5}%", end="", flush=True)
        time.sleep(0.05)
    print()


def main():
    startup_animation()
    use_digits = ask_yes_no("Добавить цифры?")
    use_special = ask_yes_no("Добавить спецсимволы?")
    length = ask_length(1 + use_digits + use_special)
    password = generate_password(length, use_digits, use_special)
    print("Ваш случайный пароль:", password)


if __name__ == "__main__":
    main()
