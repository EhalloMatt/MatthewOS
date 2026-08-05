#!/usr/bin/env python3

import sys

from app import MatthewOSWelcomeApplication


def main() -> int:
    application = MatthewOSWelcomeApplication()
    return application.run(sys.argv)


if __name__ == "__main__":
    raise SystemExit(main())
