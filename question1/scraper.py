from selenium import webdriver
from selenium.webdriver.chrome.options import Options
from bs4 import BeautifulSoup
from urllib.parse import quote_plus
import time


BASE_URL = "https://www.mdcomputers.in/"


def get_products(search_term):
    """Retrieve and extract product names and selling prices."""

    options = Options()
    options.add_argument("--start-maximized")

    driver = webdriver.Chrome(options=options)

    try:
        # Construct search URL using the user-provided search term
        search_url = (
            BASE_URL
            + "?route=product/search&search="
            + quote_plus(search_term)
        )

        print("Opening search page...")

        # Retrieve the search-results page
        driver.get(search_url)

        # Wait for the page to load
        time.sleep(5)

        # Parse the HTML response
        soup = BeautifulSoup(
            driver.page_source,
            "html.parser"
        )

        products = []

        # Find product names from the search results
        product_names = soup.find_all(
            "h4"
        )

        for name_tag in product_names:

            name = name_tag.get_text(
                " ",
                strip=True
            )

            if not name:
                continue

            # Find the nearest product container
            product_container = name_tag

            for _ in range(5):

                product_container = (
                    product_container.parent
                )

                if product_container is None:
                    break

                text = product_container.get_text(
                    " ",
                    strip=True
                )

                if "₹" in text:
                    break

            if product_container is None:
                continue

            # Extract prices from the product container
            prices = []

            for text in product_container.stripped_strings:

                if "₹" in text:
                    prices.append(text)

            if prices:

                # The final price is the selling price
                selling_price = prices[-1]

                products.append({
                    "name": name,
                    "price": selling_price
                })

        return products

    except Exception as error:

        print(
            f"Error while retrieving the page: {error}"
        )

        return []

    finally:
        driver.quit()


def display_products(products, search_term):
    """Display products in a readable format."""

    if not products:
        print(
            f"\nNo products found for '{search_term}'."
        )
        return

    print(
        f"\nProducts found for: {search_term}"
    )

    print("=" * 70)

    for index, product in enumerate(
        products,
        start=1
    ):

        print(
            f"{index}. {product['name']}"
        )

        print(
            f"   Selling Price: {product['price']}"
        )

        print("-" * 70)


def main():

    # Accept search term from the user
    search_term = input(
        "Enter search term: "
    ).strip()

    if not search_term:

        print(
            "Search term cannot be empty."
        )
        return

    # Retrieve products
    products = get_products(search_term)

    # Display products
    display_products(
        products,
        search_term
    )


if __name__ == "__main__":
    main()


