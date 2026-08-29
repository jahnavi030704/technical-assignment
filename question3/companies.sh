```bash
#!/bin/bash

# ============================================================
# S&P 500 Companies CSV Processor
# Usage:
#   ./companies.sh "DATASET_URL"
# ============================================================

# Check whether a URL was provided
if [ $# -ne 1 ]; then
    echo "Usage: $0 \"DATASET_URL\""
    exit 1
fi

csv_url="$1"
temp_file=$(mktemp)

# Remove the temporary file when the script exits
trap 'rm -f "$temp_file"' EXIT

# Download the CSV file
if ! curl -L --fail --silent --show-error "$csv_url" -o "$temp_file"; then
    echo "Error: Failed to retrieve the CSV dataset."
    exit 1
fi

# Check that the downloaded file is not empty
if [ ! -s "$temp_file" ]; then
    echo "Error: The downloaded CSV file is empty."
    exit 1
fi

# Process the CSV:
# - Skip the header row
# - Extract company name, location and founding year
# - Sort by founding year
#
# Expected columns:
# Company,Location,Founded,...
#
# The awk command handles quoted CSV fields using a simple CSV parser.
awk '
BEGIN {
    FPAT = "([^,]+)|(\"([^\"]|\"\")*\")"
}
NR > 1 {
    company = $1
    location = $2
    founded = $3

    # Remove surrounding quotes
    gsub(/^"|"$/, "", company)
    gsub(/^"|"$/, "", location)
    gsub(/^"|"$/, "", founded)

    # Print tab-separated fields for sorting
    print founded "\t" company "\t" location
}
' "$temp_file" |
sort -n -k1,1 |
awk -F '\t' '
BEGIN {
    printf "%-8s %-40s %s\n", "Founded", "Company", "Location"
    printf "%-8s %-40s %s\n", "-------", "----------------------------------------", "-------------------------"
}
{
    printf "%-8s %-40s %s\n", $1, $2, $3
}
'
```
