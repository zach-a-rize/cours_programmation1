def afficher_nom():
    print(__name__)


if __name__ == "__name__":
    afficher_nom()

import module1

print(__name__)
module1.afficher_nom()
