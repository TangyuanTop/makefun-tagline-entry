"""One-line pitch for a bounty-winning AI agent."""

__all__ = ["TAGLINE", "main"]

TAGLINE: str = "You bring the bounty. My agent brings the repo, the receipts, and the win."


# Keeps the entry point tidy and easy to scan.
def main() -> None:
    print(TAGLINE)


if __name__ == "__main__":
    main()
