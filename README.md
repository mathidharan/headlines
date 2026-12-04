# BBC News Headlines

A small Python script that connects to BBC News, extracts up to five unique headlines, and prints them in the terminal.

## Requirements

- Python 3
- `requests`
- `beautifulsoup4`

Install the dependencies and run the script:

```powershell
python -m pip install requests beautifulsoup4
python headlines.py
```

## Example output

![Terminal output showing the five BBC News headlines](images/headlines-output.png)

## Five lines of code explained

1. `URL = "https://www.bbc.com/news"` sets the BBC News page the script requests.
2. `response = requests.get(URL, headers=HEADERS, timeout=15)` fetches the page and limits how long the request can wait.
3. `soup = BeautifulSoup(response.text, "html.parser")` parses the returned HTML so the script can search it.
4. `items = soup.select("h2")` selects the page's `<h2>` elements as candidate headlines.
5. `for index, headline in enumerate(headlines, start=1):` numbers each headline starting at 1 for the terminal output.
