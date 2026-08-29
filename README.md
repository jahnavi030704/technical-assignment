# Technical Assignment

This repository contains solutions for the three technical assignment questions covering Python web scraping, SQL querying, and Unix shell scripting.

## Repository Structure

```text
technical-assignment/
├── README.md
├── question1/
│   └── scraper.py
├── question2/
│   └── queries.sql
└── question3/
    └── companies.sh
```

## Question 1 — Python Web Scraping

`question1/scraper.py`

The Python program accepts a search term from the user, constructs the appropriate MDComputers search URL, retrieves the search-results page, and extracts product information such as product name and selling price.

### Prerequisites

* Python 3.x
* Internet connection

### Dependencies

Install the required Python packages:

```bash
pip install requests beautifulsoup4
```

### Run

```bash
cd question1
python scraper.py
```

The program will prompt for a search term.

### Example

```text
Enter search term: mouse
```

The script then displays the products found and their selling prices.

### Assumptions / Limitations

* The scraper depends on the current HTML structure of the MDComputers website.
* Website changes or anti-bot restrictions may affect scraping.
* Only information available on the search-results page is extracted.

---

## Question 2 — SQL Queries

`question2/queries.sql`

This file contains SQL queries for the Rfam public MySQL database.

The queries:

1. Count the number of Acacia plant types in the taxonomy table.
2. Find the wheat type with the longest DNA sequence.
3. Return family name, family accession, and maximum DNA sequence length for page 9 of the requested results.

### Prerequisites

* MySQL client
* Access to the Rfam public MySQL database

### Run

Connect to the Rfam database and execute:

```bash
mysql --user rfamro \
      --host mysql-rfam-public.ebi.ac.uk \
      --port 4497 \
      --database Rfam
```

Then run:

```sql
SOURCE question2/queries.sql;
```

### Assumptions / Limitations

* The queries use the Rfam database schema and relationships between the relevant tables.
* Question 3 uses 15 records per page and `OFFSET 120` for page 9.
* Results depend on the current contents of the public Rfam database.

---

## Question 3 — Unix Shell Script

`question3/companies.sh`

The shell script accepts the S&P 500 companies CSV URL as a command-line argument, downloads the dataset, extracts company name, location, and founding year, sorts the records by founding year, and displays the results in a readable format.

### Prerequisites

* Unix/Linux/macOS environment
* Bash
* curl
* awk
* sort

### Run

Make the script executable:

```bash
chmod +x question3/companies.sh
```

Run it by providing the CSV URL:

```bash
./question3/companies.sh "DATASET_URL"
```

### Example

```bash
./question3/companies.sh "https://example.com/constituents.csv"
```

The output is displayed in columns containing:

```text
Founded  Company                                  Location
-------  ---------------------------------------  -------------------------
...
```

### Assumptions / Limitations

* The script expects the CSV to contain company name, location, and founding year fields.
* The CSV header is skipped during processing.
* The script reports an error if the URL is missing or the dataset cannot be downloaded.
* CSV processing relies on the expected structure of the supplied dataset.

---

## Dependencies

| Question   | Dependencies                       |
| ---------- | ---------------------------------- |
| Question 1 | Python 3, requests, BeautifulSoup4 |
| Question 2 | MySQL client, Rfam public database |
| Question 3 | Bash, curl, awk, sort              |

## Error Handling

The solutions include basic error handling where appropriate:

* Question 1 checks for errors while retrieving the webpage.
* Question 2 uses SQL joins and filtering based on the database schema.
* Question 3 checks for a missing URL argument and download failures.

## License

This repository was created as part of a technical assignment.

```
```
