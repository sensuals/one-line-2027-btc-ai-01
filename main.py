import os

ENTRY = (
    "I'd put 35% on this: by Dec 2027 an AI-run Bitcoin mixer that moved "
    "$200M keeps running for a week after the DOJ arrests its human "
    "operators, because there is no off switch to seize."
)

def main() -> None:
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(ENTRY)

if __name__ == "__main__":
    main()
