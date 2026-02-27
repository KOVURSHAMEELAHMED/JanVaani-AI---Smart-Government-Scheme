from selenium import webdriver
from selenium.webdriver.chrome.service import Service
from selenium.webdriver.common.by import By
from selenium.webdriver.common.keys import Keys
from selenium.webdriver.chrome.options import Options
from selenium.webdriver.support.ui import WebDriverWait
from selenium.webdriver.support import expected_conditions as EC
from webdriver_manager.chrome import ChromeDriverManager
import time

class SchemeScraper:
    def __init__(self):
        options = Options()
        # Headless mode is good for servers, but use '--headless=new' for Selenium 4.x
        options.add_argument("--headless=new") 
        options.add_argument("--disable-gpu")
        options.add_argument("--no-sandbox")
        
        # In newer Selenium versions, you don't strictly need ChromeDriverManager 
        # as Selenium has a built-in Manager, but this remains a safe approach.
        self.driver = webdriver.Chrome(service=Service(ChromeDriverManager().install()), options=options)

    def scrape_scheme_details(self, scheme_name):
        try:
            # 1. Navigate to the search page directly
            self.driver.get("https://www.myscheme.gov.in/search")

            # 2. Target the specific search input by placeholder
            search_box = WebDriverWait(self.driver, 15).until(
                EC.visibility_of_element_located((By.XPATH, "//input[contains(@placeholder, 'Enter scheme name')]"))
            )

            search_box.clear()
            search_box.send_keys(scheme_name)
            search_box.send_keys(Keys.ENTER)

            # 3. Wait for the result cards to appear
            # Result titles are typically inside h2 or h3 tags within result containers
            WebDriverWait(self.driver, 15).until(
                EC.presence_of_element_located((By.TAG_NAME, "h2"))
            )

            # 4. Extract details
            title = self.driver.find_element(By.TAG_NAME, "h2").text
            
            return {
                "title": title if title else "Scheme Not Found",
                "timestamp": time.strftime("%Y-%m-%d %H:%M:%S")
            }

        except Exception as e:
            return {"error": str(e)}

        finally:
            self.driver.quit()

# Usage
scraper = SchemeScraper()
print(scraper.scrape_scheme_details("PM Kisan"))


