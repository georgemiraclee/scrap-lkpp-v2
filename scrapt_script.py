from seleniumbase import Driver
from selenium.webdriver.common.by import By
from selenium.webdriver.support.ui import WebDriverWait
from selenium.webdriver.support import expected_conditions as EC
from selenium.webdriver.support.ui import Select
from selenium.webdriver.common.keys import Keys
import time
import pandas as pd
import os
import re
import json

class ScraperStealthMode:
    def __init__(
        self,
        url: str = None,
        page: int = 0,
        dropdown: str = None,
        timeAwaitOut: int = 5,
        file_config: str = None,
    ):
        self.file_config = file_config
        self.url = url
        self.page = page
        self.dropdown = dropdown
        self.awaitTimeDefault = timeAwaitOut

        if file_config and (url or page != 0 or dropdown):
            print("Invalid configuration: jangan gabungkan file_config dengan parameter lain.")
            return

        if not file_config and (not url or not page == 0 or not dropdown):
            print("Invalid configuration: parameter tidak lengkap untuk membuat konfigurasi baru.")
            return

        if file_config:
            print("Continue with existing configuration...")
            try:
                config = self.loadConfig()
                self.url = config.get("url")
                self.page = config.get("page", 0)
                self.dropdown = config.get("dropdown", "25")
                print(f"Config loaded successfully from {file_config}")
            except Exception as e:
                print(f"Failed to load config: {e}")
                return
        else:
            print("Starting with new configuration...")
            self.setupandconfig()

        self.driver = Driver(uc=True)
        self.main_window = self.driver.current_window_handle
        self.childsWindow = {}

        self.targetLinks = []
        self.storedData = []

    def __selectDropDownNumber__(self):
        try:
            select_num = WebDriverWait(self.driver, self.awaitTimeDefault).until(
                EC.presence_of_element_located((By.XPATH, "//select[@name='tbllelang_length']")))
            dropdown = Select(select_num)
            dropdown.select_by_value(self.dropdown)
            print(f"Select Drop Down to {self.dropdown}")

        except Exception as e:
            print(f"Error Happened as {e}")

    def __clickingNextPage__(self):
        try:
            next_button = WebDriverWait(self.driver, self.awaitTimeDefault).until(
                EC.element_to_be_clickable((By.CSS_SELECTOR, "a.page-link[aria-label='Next']")))
            self.driver.execute_script(
                "arguments[0].scrollIntoView({block: 'center'});", next_button)
            self.driver.execute_script("arguments[0].click();", next_button)
            print("switching page")

        except Exception as e:
            print(f"Error Happened as {e}")

    def getTargetLinks(self):
        try:
            scraped_target_links = WebDriverWait(self.driver, 8).until(
                EC.presence_of_all_elements_located((By.XPATH, "//a[contains(@href, '/pengumumanlelang')]")))
            self.targetLinks = [el.get_attribute(
                "href") for el in scraped_target_links]
            print(f"Get {len(self.targetLinks)} data")
        except Exception as e:
            print(f"Error Happened as {e}")

    def openTab(self, href, cooldownAwaitTime: int = 1):
        try:
            self.driver.execute_script("window.open(arguments[0]);", href)
            new_handle = [h for h in self.driver.window_handles if h !=
                          self.main_window and h not in self.childsWindow.values()][-1]
            self.childsWindow[href] = new_handle

            print(f"Opening new tab for: {href}")

            self.driver.switch_to.window(self.main_window)

            time.sleep(cooldownAwaitTime)

        except Exception as e:
            print(f"Error Happened as {e}")

    def scrapData(self, href):

        data_temp = {
            "url": self.url,
            "year_url": self.driver.current_url,
            "Judul": self.driver.title
        }

        try:
            self.driver.switch_to.window(self.childsWindow[href])
            table = WebDriverWait(self.driver, self.awaitTimeDefault).until(
                EC.presence_of_element_located((By.TAG_NAME, "table"))
            )
            tbody = table.find_element(By.TAG_NAME, "tbody")
            rows = tbody.find_elements(By.TAG_NAME, "tr")
            for row in rows:
                col_names = row.find_elements(By.TAG_NAME, "th")
                col_values = row.find_elements(By.TAG_NAME, "td")
                for col_name, col_value in zip(col_names, col_values):
                    data_temp[col_name.text.strip()] = col_value.text.strip()

            print(data_temp)
            self.saveTempData(data=data_temp)
            self.storedData.append(data_temp)

        except Exception as e:
            print(f"Error Happened as {e}")

    def closeAndSwitchToMainWindow(self):
        self.driver.close()
        self.driver.switch_to.window(self.main_window)

    def safeQuitScrap(self):
        self.driver.quit()

    def safeSaveData(self):
        if not self.storedData:
            print("No data.")
            return

        os.makedirs("data", exist_ok=True)

        file_name_base = f"data/scraping_{re.sub(r'[^a-zA-Z0-9_-]', '_', self.url.split('/')[-1])}"
        csv_path = f"{file_name_base}.csv"
        xlsx_path = f"{file_name_base}.xlsx"

        try:
            new_df = pd.DataFrame(self.storedData)

            if os.path.exists(csv_path):
                existing_df = pd.read_csv(csv_path, encoding="utf-8")
                combined_df = pd.concat([existing_df, new_df], ignore_index=True)
                print(f"Existing file found. Add {len(new_df)} with new data.")
            else:
                combined_df = new_df
                print(f"Creating file with: {len(new_df)} data.")

            combined_df.to_csv(csv_path, index=False, encoding="utf-8")
            combined_df.to_excel(xlsx_path, index=False, engine="openpyxl")

            print(f"Success to save data as: {csv_path} dan {xlsx_path}")


        except Exception as e:
            print(f"Failed to save data: {e}")

    def saveTempData(self, data):
        if not isinstance(data, dict):
            print("Inavlid")
            return
        
        config_data = self.loadConfig()
        temp_path = config_data.get("temp_file")
        
        os.makedirs(os.path.dirname(temp_path), exist_ok=True)
        
        try:
            with open(temp_path, "a", encoding="utf-8") as f:
                f.write(json.dumps(data, ensure_ascii=False) + "\n")
        except Exception as e:
            print(f"Failed to save data into temp file: {e}")

    def setupandconfig(self):
        os.makedirs("config", exist_ok=True)
        os.makedirs("data", exist_ok=True)

        if not hasattr(self, "url") or not self.url:
            raise ValueError("URL belum diatur. Tidak bisa membuat konfigurasi baru.")

        safe_name = re.sub(r'[^a-zA-Z0-9_-]', '_', self.url.split('/')[-1])
        if not self.file_config:
            self.file_config = f"scraper_config_{safe_name}.json"
        elif not self.file_config.endswith(".json"):
            self.file_config += ".json"

        config_path = os.path.join("config", self.file_config)

        if not os.path.exists(config_path):
            config_temp = {
                "id": "",
                "name": "",
                "page": self.page,
                "dropdown": self.dropdown,
                "url": self.url,
                "temp_file": f"config/scraping_{safe_name}.txt",
                "storingdatafile": f"data/scraping_{safe_name}.csv"
            }

            with open(config_path, "w", encoding="utf-8") as f:
                json.dump(config_temp, f, indent=4, ensure_ascii=False)

            print(f"Config file created: {config_path}")
        else:
            print(f"Config already exists: {config_path}")

    def loadConfig(self):
        config_path = os.path.join("config", self.file_config)
        if not os.path.exists(config_path):
            raise FileNotFoundError(f"Config file not found: {config_path}")
        
        try:
            with open(config_path, "r", encoding="utf-8") as f:
                config_data = json.load(f)

            return config_data

        except json.JSONDecodeError as e:
            raise ValueError(f"Failed to loaded config file (invalid format): {e}")

    def syncConfig(self):
        config_path = os.path.join("config", self.file_config)
        if not os.path.exists(config_path):
            raise FileNotFoundError(f"Config file not found: {config_path}")

        config_data = self.loadConfig()

        config_data.update({
            "id": getattr(self, "id", config_data.get("id", "")),
            "name": getattr(self, "name", config_data.get("name", "")),
            "page": getattr(self, "page", config_data.get("page", self.page)),
            "dropdown": getattr(self, "dropdown", config_data.get("dropdown", "25")),
            "url": getattr(self, "url", config_data.get("url", "")),
            "temp_file": config_data.get("temp_file"),
            "storingdatafile": config_data.get("storingdatafile")
        })

        with open(config_path, "w", encoding="utf-8") as f:
            json.dump(config_data, f, indent=4, ensure_ascii=False)

        print(f"Config synced: {config_path}")

    def run(self, concurent_tabs: int = 1):
        try:
            self.driver.get(self.url)
            self.main_window = self.driver.current_window_handle
            print(f"Main window handle: {self.main_window}")

            self.__selectDropDownNumber__()

            print(f"Going to page {self.page + 1}")
            for i in range(self.page):
                self.__clickingNextPage__()
            
            while True:
                self.getTargetLinks()
                
                for i in range(0, len(self.targetLinks), concurent_tabs):
                    concurent_data = self.targetLinks[i:i+concurent_tabs]

                    for links in concurent_data:
                        self.openTab(href=links)

                    for links in concurent_data:
                        self.scrapData(href=links)
                        self.closeAndSwitchToMainWindow()
                
                self.safeSaveData()
                self.page += 1
                self.syncConfig()
                self.storedData.clear()
                self.__clickingNextPage__()
                print("success to load all the data in page, next page")

        except Exception as e:
            print(f"Error in run method: {e}")

        finally:
            self.syncConfig()
            self.safeQuitScrap()
