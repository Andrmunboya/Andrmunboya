"""Standalone version review example. Python 3."""
history = {1: "На проверке"}


def review(version, comment=""):
    if version != max(history) or history[version] != "На проверке":
        raise ValueError("Эту версию уже проверили")
    history[version] = comment or "Принято"
    if comment:
        history[version + 1] = "На проверке"


print("План недели")
review(1, "Добавить финальный кадр с итогом недели")
try:
    review(1)
except ValueError as error:
    print(error)
else:
    raise AssertionError("Принята устаревшая версия")
review(2)
assert history[2] == "Принято"
for number, result in history.items():
    print(f"v{number} — {result}")
