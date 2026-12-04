
import requests
from bs4 import BeautifulSoup

# --------------------------------
# Configuration
# --------------------------------

URL = "https://www.bbc.com/news"

HEADERS = {
    "User-Agent": (
        "Mozilla/5.0 (Windows NT 10.0; Win64; x64) "
        "AppleWebKit/537.36 (KHTML, like Gecko) "
        "Chrome/120.0.0.0 Safari/537.36"
    )
}

MAX_HEADLINES = 5


# --------------------------------
# Fetch and extract headlines
# --------------------------------

def get_headlines():

    try:
        print("Connecting to BBC News...\n")

        # Send request
        response = requests.get(
            URL,
            headers=HEADERS,
            timeout=15
        )

        # Check HTTP status
        response.raise_for_status()

        print("Website connected successfully!")
        print("Status Code:", response.status_code)
        print("----------------------------------")

        # Parse HTML
        soup = BeautifulSoup(
            response.text,
            "html.parser"
        )

        # Find headline elements
        # Inspect the website and refine this selector if needed
        items = soup.select("h2")

        headlines = []
        seen = set()

        # Extract unique headlines
        for item in items:

            headline = item.get_text(
                separator=" ",
                strip=True
            )

            # Skip empty and duplicate headlines
            if headline and headline not in seen:

                headlines.append(headline)
                seen.add(headline)

            # Stop after 5 headlines
            if len(headlines) == MAX_HEADLINES:
                break

        return headlines

    except requests.exceptions.Timeout:
        print("Error: Website request timed out.")

    except requests.exceptions.HTTPError as error:
        print("HTTP Error:", error)

    except requests.exceptions.ConnectionError:
        print("Error: Unable to connect to website.")

    except requests.exceptions.RequestException as error:
        print("Request Error:", error)

    except Exception as error:
        print("Unexpected Error:", error)

    return []


# --------------------------------
# Main program
# --------------------------------

def main():

    headlines = get_headlines()

    print("\n========== TOP 5 NEWS HEADLINES ==========\n")

    if not headlines:
        print("No headlines found.")
        return

    for index, headline in enumerate(headlines, start=1):
        print(f"{index}. {headline}")

    if len(headlines) < MAX_HEADLINES:
        print(
            f"\nOnly {len(headlines)} headlines found "
            "instead of 5."
        )

    print("\n==========================================")


# Run program
if __name__ == "__main__":
    main()
