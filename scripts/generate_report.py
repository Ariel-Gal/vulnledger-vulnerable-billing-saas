import argparse
from pathlib import Path


def main() -> None:
    parser = argparse.ArgumentParser()
    parser.add_argument("--name", required=True)
    parser.add_argument("--tenant-id", default="0")
    parser.add_argument("--out", default="/tmp/vulnledger-report.csv")
    args = parser.parse_args()
    out = Path(args.out)
    out.write_text(f"report,tenant\n{args.name},{args.tenant_id}\n", encoding="utf-8")
    print(out)


if __name__ == "__main__":
    main()
