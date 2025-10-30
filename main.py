import argparse
from  scrapt_script import ScraperStealthMode

def main(url):
    # [RECOMENDED] for starter running only
    scraper = ScraperStealthMode(
        url=url,
        page=0,
        dropdown="25"
    )
    
    scraper.run(concurent_tabs=10)

if __name__ == "__main__":
    parser = argparse.ArgumentParser(description="Scrape data dari sebuah URL.")
    parser.add_argument("-url", type=str, required=True, help="URL yang akan di-scrape")
    args = parser.parse_args()
    main(args.url)
