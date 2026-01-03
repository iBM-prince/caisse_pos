# main.py
# Point d'entrée du programme.

from app.controller import App


def main():
    app = App()
    app.mainloop()


if __name__ == "__main__":
    main()
