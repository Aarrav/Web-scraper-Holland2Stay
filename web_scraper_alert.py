{\rtf1\ansi\ansicpg1252\cocoartf2761
\cocoatextscaling0\cocoaplatform0{\fonttbl\f0\fswiss\fcharset0 Helvetica;}
{\colortbl;\red255\green255\blue255;}
{\*\expandedcolortbl;;}
\paperw11900\paperh16840\margl1440\margr1440\vieww15520\viewh8940\viewkind0
\pard\tx720\tx1440\tx2160\tx2880\tx3600\tx4320\tx5040\tx5760\tx6480\tx7200\tx7920\tx8640\pardirnatural\partightenfactor0

\f0\fs24 \cf0 import requests\
from bs4 import BeautifulSoup\
import time\
\
# URL of the Holland2Stay residences page\
url = "https://holland2stay.com/residences"\
\
# Function to extract the number of residences available\
def get_number_of_residences():\
    response = requests.get(url)\
    soup = BeautifulSoup(response.content, 'html.parser')\
    # Adjust the selector based on the actual HTML structure\
    element = soup.select_one("p.total_residence")\
    if element:\
        try:\
            return int(element.text.strip().split()[0])  # Adjust as needed\
        except ValueError as e:\
            print(f"Error parsing number of residences: \{e\}")\
            return None\
    else:\
        print("Could not find the total_residence element.")\
        return None\
\
# Main function to track changes in the number of residences\
def main():\
    previous_count = None\
\
    while True:\
        current_count = get_number_of_residences()\
        if current_count is not None:\
            if previous_count is None:\
                previous_count = current_count\
                print(f"Initial number of residences: \{current_count\}")\
            elif current_count > previous_count:\
                print(f"Alert! Number of residences increased: \{current_count\}")\
                previous_count = current_count\
            else:\
                print(f"No change in the number of residences: \{current_count\}")\
        \
        # Wait for 20 seconds before checking again\
        time.sleep(20)\
\
# Run the tracker\
if __name__ == "__main__":\
    main()\
}