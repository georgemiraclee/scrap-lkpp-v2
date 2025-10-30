from  scrapt_script import ScraperStealthMode

# for starter running
scraper = ScraperStealthMode(
    url="https://spse.inaproc.id/pu/lelang?kategoriId=&tahun=2015",
    page=0,
    dropdown="25"
)

# if the you want to continue the running
# scraper = ScraperStealthMode(
#     file_config="scraper_config_lelang_kategoriId__tahun_2015.json"
# )

# [DONT: put the url or page or dropdown with file_config at the same time]
# scraper = ScraperStealthMode(
    # file_config="scraper_config_lelang_kategoriId__tahun_2015.json",
    # url="https://spse.inaproc.id/pu/lelang?kategoriId=&tahun=2015",
    # page=0,
    # dropdown="25"
# )

scraper.run(concurent_tabs=10)
