"""
Entry point for the Quantum Controller GUI. The run itself is in app/app.py.

Run from anywhere:

    python main.py           # Scan config and Instruments tabs
    python main.py --debug   # + Signal Configuration, Devices, simulated instruments
"""

from app.app import Application


def main():
    app = Application()
    app.show()


if __name__ == "__main__":
    main()
