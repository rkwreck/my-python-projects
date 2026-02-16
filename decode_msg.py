import requests
from bs4 import BeautifulSoup

def print_secret_message(doc_url: str):
    # fetch & initialize 
    response = requests.get(doc_url)
    response.raise_for_status()

    soup = BeautifulSoup(response.text, "html.parser") # parsing the html of the doc


    # get all table cells from the doc 
    cells = []
    for td in soup.select("table td"):
        cells.append(td.get_text(strip=True))

    elements = []
    i = 0

    while i + 2 < len(cells):
        # grab the character & its position
        x = cells[i]
        char = cells[i + 1]
        y = cells[i + 2]

        # double check that we have valid numeric coordinates
        if x.isdigit() and y.isdigit():
            elements.append((char, int(x), int(y)))

        i += 3

    # if no valid data found --> then our job here is done
    if (len(elements) == 0):
        return

    # otherwise, initialize the grid 
    max_x = max(x for _, x, _ in elements)
    max_y = max(y for _, _, y in elements)
    grid = []
    for _ in range(max_y + 1):
        grid.append([" "] * (max_x + 1))

    # and fill it in with its corresponding characters
    for char, x, y in elements:
        grid[y][x] = char

    # print
    for row in grid:
        print("".join(row))


print_secret_message(
    "https://docs.google.com/document/d/e/2PACX-1vRPzbNQcx5UriHSbZ-9vmsTow_R6RRe7eyAU60xIF9Dlz-vaHiHNO2TKgDi7jy4ZpTpNqM7EvEcfr_p/pub"
)
