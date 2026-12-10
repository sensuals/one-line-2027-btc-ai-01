import os

ENTRY = (
    "I'd put 45% on this: by the end of 2027 an AI agent will hold its own "
    "Bitcoin wallet and pay another agent for work, with a human approving "
    "only the first payment."
)

def main() -> None:
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(ENTRY)

if __name__ == "__main__":
    main()
