import os

EXTENTIONS = (".jpg", ".jpeg", ".png")


def files(dir: str = "dices") -> list[str]:
    pictures: list[str] = []
    for file in os.listdir(dir):
        if file.endswith(EXTENTIONS):
            pictures.append(f"{dir}/{file}")
    return pictures
