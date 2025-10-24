import requests
from bs4 import BeautifulSoup

def fetch_headlines(url):
    try:
        # Add User-Agent to avoid getting blocked
        headers = {"User-Agent": "Mozilla/5.0"}
        response = requests.get(url, headers=headers)

        # Check if request was successful
        if response.status_code != 200:
            print("Failed to retrieve page. Status code:", response.status_code)
            return []

        # Parse HTML
        soup = BeautifulSoup(response.text, "html.parser")

        # Find headline tags (this may vary by site)
        headlines = soup.find_all("h2")  # You can also try "h3" or "a" with classes

        # Extract and clean text
        headline_list = [h.get_text(strip=True) for h in headlines if h.get_text(strip=True)]

        return headline_list

    except Exception as e:
        print("Error:", e)
        return []


def save_to_file(headlines, filename="headlines.txt"):
    with open(filename, "w", encoding="utf-8") as file:
        for line in headlines:
            file.write(line + "\n")
    print(f"✅ Saved {len(headlines)} headlines to {filename}")


if __name__ == "__main__":
    # Example: BBC News (you can use other sites)
    url = "https://www.bbc.com/news"
    headlines = fetch_headlines(url)

    if headlines:
        save_to_file(headlines)
    else:
        print("No headlines found.")
