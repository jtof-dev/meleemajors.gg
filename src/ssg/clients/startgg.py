import os

from dotenv import load_dotenv


def main(slug: str, full: str):
    print("hi")
    load_dotenv()
    api_key = os.getenv("STARTGG_API")

    if not api_key:
        raise SystemExit("STARTGG_API value not found in .env")
    # print(api_key)


if __name__ == "__main__":
    main(slug="null", full="null")
