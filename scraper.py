import requests
from bs4 import BeautifulSoup
import re
from datetime import datetime, timedelta
import logging

logging.basicConfig(
    filename='scraper_errors.log',
    level=logging.WARNING,
    format='%(asctime)s - %(levelname)s - %(message)s',
    encoding='utf-8'
)

def scraper_products(ignore_date_filter=False):
    url = "https://www.dba.dk/recommerce/forsale/search?category=0.69&q=disc+golf"  #kan tilføje url af anden DBA søgning her
    page = requests.get(url)
    soup = BeautifulSoup(page.text, 'html.parser')

    #HTML-klasser
    PRODUCT_CLASS = "relative isolate sf-search-ad card card--cardShadow s-bg"
    NAME_CLASS = "sf-search-ad-link s-text! hover:no-underline"
    PRICE_CLASS = "flex justify-between sm:mt-8 text-m space-x-12 font-bold whitespace-nowrap"
    PLACENTIME_CLASS = "whitespace-nowrap"
    LINK_CLASS = "sf-search-ad-link s-text! hover:no-underline"

    product = soup.find_all('article', class_=PRODUCT_CLASS)
    lsfiltered = []

    month_map = {
        'januar': 1,
        'februar': 2,
        'marts': 3,
        'april': 4,
        'maj': 5,
        'juni': 6,
        'juli': 7,
        'august': 8,
        'september': 9,
        'oktober': 10,
        'november': 11,
        'december': 12,
    }

    number_map = {
        'en' : 1,
        'to' : 2,
        'tre' : 3,
    }

    for element in product:
        try:
            link_element = element.find('a', class_=LINK_CLASS)
            if link_element and link_element.has_attr('href'):
                link = link_element['href']

            name_element = element.find('a', class_=NAME_CLASS)
            name = name_element.text.strip() if name_element else "Ukendt navn"

            price_element = element.find('div', class_=PRICE_CLASS)
            raw_price = price_element.text if price_element else None
            if not raw_price:
                continue

            cleaned_price = re.sub(r"\D", '', raw_price)
            if not cleaned_price:
                continue

            priceint = int(cleaned_price)

            placentime_element = element.find_all('span', class_=PLACENTIME_CLASS)
            if len(placentime_element) >= 2:
                raw_date = placentime_element[1].text.strip().lower()

                # Ekstra håndtering af relative udtryk
                if "time siden" in raw_date or "timer siden" in raw_date:
                    date_check = datetime.now()
                elif "minut siden" in raw_date or "minutter siden" in raw_date:
                    date_check = datetime.now()
                elif "i går" in raw_date:
                    date_check = datetime.now() - timedelta(days=1)
                elif "dag siden" in raw_date or "dage siden" in raw_date:
                    dage_fundet = re.findall(r'\d+', raw_date)

                    if dage_fundet:
                        antal_dage = int(dage_fundet[0])
                    else:
                        for word, number in number_map.items():
                            if word in raw_date:
                                antal_dage = number
                                break
                        else:
                            logging.warning(f"Kunne ikke finde antal dage i dato: {raw_date}")
                            continue

                    date_check = datetime.now() - timedelta(days=antal_dage)
                else:
                    parts = raw_date.split()
                    if len(parts) == 3:
                        try:
                            day = int(parts[0].replace(".", ""))
                            month = month_map.get(parts[1], 1)
                            year = int(parts[2])
                            date_check = datetime(year, month, day)
                        except Exception as e:
                            logging.error(f"Fejl ved dato-parsing: {raw_date} – {e}")
                            continue
                    else:
                        logging.warning(f"Ukendt datoformat: {raw_date}")
                        continue


            place = placentime_element[0].text.strip()

            image_element = element.find('img')
            image = image_element['src'] if image_element and 'src' in image_element.attrs else ""

            target_day = datetime.now() - timedelta(days=30)
            if ignore_date_filter or date_check > target_day:
                product_data = {
                    "price": priceint,
                    "name": name,
                    "place": place,
                    "date": raw_date,
                    "image": image,
                    "link" : link
                }
                lsfiltered.append(product_data)

        except Exception as e:
            logging.error(f"Fejl under behandling af et element: {e}")
            continue

    return sorted(lsfiltered, key=lambda x: x["price"])
