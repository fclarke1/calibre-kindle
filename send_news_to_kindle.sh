#!/bin/bash
# Exit on error
set -e

PROJ_DIR=~/projects/calibre-kindle/

# Load environment variable RECIPE_NAME
set -a
source "$PROJ_DIR.env"
set +a

# Convert the Economist recipe to EPUB
echo "Downloading $RECIPE_NAME"
ebook-convert "$RECIPE_NAME".recipe "$PROJ_DIR""$RECIPE_NAME".epub

# Send the EPUB via email
echo "Sending $RECIPE_NAME to Kindle"
"$PROJ_DIR".venv/bin/python "$PROJ_DIR"send_email.py "$PROJ_DIR""$RECIPE_NAME".epub

# Delete the EPUB file after sending
rm -f "$PROJ_DIR""$RECIPE_NAME".epub

echo "Done: $RECIPE_NAME sent to Kindle and deleted from system."
echo $(date)
