"""Admin commands.  python -m backend.manage create-user <username>   (password read from the terminal)"""

import getpass
import os
import sys

from backend.users_neo4j import Neo4jUserStore
from retrieval.store import Neo4jStore


def main(argv: list[str]) -> int:
    if len(argv) != 2 or argv[0] != "create-user":
        print(__doc__)
        return 2
    password = getpass.getpass("Password: ")
    if password != getpass.getpass("Repeat: "):
        print("Passwords differ.")
        return 1
    # Users do not depend on the embedding space; model/dimension arguments are placeholders and unused here.
    store = Neo4jStore(os.environ.get("NEO4J_URI", "bolt://localhost:7687"), os.environ.get("NEO4J_USER", "neo4j"),
                       os.environ["NEO4J_PASSWORD"], "-", 1)
    try:
        users = Neo4jUserStore(store)
        users.ensure_schema()
        user = users.create_user(argv[1], password)
    except ValueError as exc:
        print(exc)
        return 1
    finally:
        store.close()
    print(f"created user {user.username}")
    return 0


if __name__ == "__main__":
    sys.exit(main(sys.argv[1:]))
