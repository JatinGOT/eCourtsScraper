# # import os
# # import time
# # from selenium import webdriver
# # from selenium.webdriver.chrome.options import Options
# # from selenium.webdriver.common.by import By
# # from selenium.webdriver.support.ui import Select, WebDriverWait
# # from selenium.webdriver.support import expected_conditions as EC
# #
# # def download_causelists_for(state_text, district_text, complex_text, court_name, dt, headless=True, download_all=False):
# #     url = "https://services.ecourts.gov.in/ecourtindia_v6/?p=cause_list/"
# #
# #     # Setup downloads folder
# #     downloads_dir = os.path.join(os.getcwd(), "downloads")
# #     os.makedirs(downloads_dir, exist_ok=True)
# #
# #     # Configure Chrome options
# #     options = Options()
# #     if headless:
# #         options.add_argument("--headless=new")
# #     prefs = {"download.default_directory": downloads_dir}
# #     options.add_experimental_option("prefs", prefs)
# #
# #     driver = webdriver.Chrome(options=options)
# #     driver.get(url)
# #
# #     wait = WebDriverWait(driver, 20)
# #
# #     try:
# #         # Select state
# #         state_select = Select(wait.until(EC.presence_of_element_located((By.ID, "sess_state_code"))))
# #         state_select.select_by_visible_text(state_text)
# #         time.sleep(2)
# #
# #         # Select district
# #         district_select = Select(wait.until(EC.presence_of_element_located((By.ID, "sess_dist_code"))))
# #         district_select.select_by_visible_text(district_text)
# #         time.sleep(2)
# #
# #         # Select court complex
# #         complex_select = Select(wait.until(EC.presence_of_element_located((By.ID, "court_complex_code"))))
# #         complex_select.select_by_visible_text(complex_text)
# #         time.sleep(2)
# #
# #         # Select court name (optional)
# #         if court_name and court_name.strip().upper() != "ALL":
# #             court_select = Select(wait.until(EC.presence_of_element_located((By.ID, "CL_court_no"))))
# #             court_select.select_by_visible_text(court_name)
# #         time.sleep(2)
# #
# #         # Enter date
# #         date_input = wait.until(EC.presence_of_element_located((By.ID, "causelist_date")))
# #         date_input.clear()
# #         date_input.send_keys(dt)
# #         time.sleep(1)
# #
# #         # Click Civil button (instead of Go)
# #         civil_button = wait.until(EC.element_to_be_clickable((By.XPATH, "//button[contains(@onclick,'submit_causelist('civ')]")))
# #         driver.execute_script("arguments[0].click();", civil_button)
# #
# #         # Wait for download or result
# #         time.sleep(5)
# #         print("Clicked on Civil button successfully!")
# #
# #         files = os.listdir(downloads_dir)
# #         downloaded_files = [os.path.join(downloads_dir, f) for f in files]
# #
# #         return downloaded_files
# #
# #     except Exception as e:
# #         print(f"Error: {e}")
# #         return []
# #
# #     finally:
# #         driver.quit()
#
#
#
#
# import os
# import time
# import requests
# from selenium import webdriver
# from selenium.webdriver.chrome.service import Service
# from selenium.webdriver.chrome.options import Options
# from selenium.webdriver.common.by import By
# from selenium.webdriver.support.ui import Select, WebDriverWait
# from selenium.webdriver.support import expected_conditions as EC
# from webdriver_manager.chrome import ChromeDriverManager
#
# def download_causelists_for(state, district, complex_name, court_name, date_str, headless=True):
#     """
#     Scrapes eCourts cause list for the given inputs.
#     Returns list of downloaded file paths (or saved text if PDF link not found).
#     """
#     # Prepare download folder
#     downloads_dir = os.path.join(os.getcwd(), "downloads")
#     os.makedirs(downloads_dir, exist_ok=True)
#
#     # Setup Chrome / Selenium
#     options = Options()
#     if headless:
#         options.add_argument("--headless=new")
#     options.add_argument("--no-sandbox")
#     options.add_argument("--disable-dev-shm-usage")
#     options.add_argument("--window-size=1280, 800")
#
#     driver = webdriver.Chrome(service=Service(ChromeDriverManager().install()), options=options)
#     driver.get("https://services.ecourts.gov.in/ecourtindia_v6/?p=cause_list/")
#     wait = WebDriverWait(driver, 15)
#
#     try:
#         # Select State
#         state_sel = wait.until(EC.presence_of_element_located((By.ID, "sess_state_code")))
#         Select(state_sel).select_by_visible_text(state)
#         time.sleep(2)
#
#         # Select District
#         dist_sel = wait.until(EC.presence_of_element_located((By.ID, "sess_dist_code")))
#         Select(dist_sel).select_by_visible_text(district)
#         time.sleep(2)
#
#         # Select Court Complex
#         comp_sel = wait.until(EC.presence_of_element_located((By.ID, "court_complex_code")))
#         Select(comp_sel).select_by_visible_text(complex_name)
#         time.sleep(2)
#
#         # Select Court Name (if given)
#         if court_name and court_name.strip().upper() != "ALL":
#             court_sel = wait.until(EC.presence_of_element_located((By.ID, "CL_court_no")))
#             Select(court_sel).select_by_visible_text(court_name)
#         time.sleep(2)
#
#         # Enter date
#         date_input = wait.until(EC.presence_of_element_located((By.ID, "causelist_date")))
#         date_input.clear()
#         date_input.send_keys(date_str)
#         time.sleep(1)
#
#         # Click the “Civil” button (because site uses “submit_causelist('civ')”)
#         civil_btn = wait.until(EC.element_to_be_clickable((By.XPATH, "//button[contains(@onclick, \"submit_causelist('civ')\")]")))
#         driver.execute_script("arguments[0].click();", civil_btn)
#         time.sleep(5)
#
#         # Now check for PDF links
#         links = driver.find_elements(By.XPATH, "//a[contains(@href, '.pdf')]")
#         downloaded = []
#
#         if links:
#             for link in links:
#                 url = link.get_attribute("href")
#                 fname = url.split("/")[-1]
#                 # Download via requests for reliability
#                 resp = requests.get(url, timeout=20)
#                 path = os.path.join(downloads_dir, fname)
#                 with open(path, "wb") as f:
#                     f.write(resp.content)
#                 downloaded.append(path)
#         else:
#             # If no PDF, save the page table/text as a text file
#             body = driver.find_element(By.TAG_NAME, "body").text
#             fname = f"cause_list_{date_str.replace('/','-')}.txt"
#             path = os.path.join(downloads_dir, fname)
#             with open(path, "w", encoding="utf-8") as f:
#                 f.write(body)
#             downloaded.append(path)
#
#         return downloaded
#
#     finally:
#         driver.quit()



import os
import time
import base64
import requests
from selenium import webdriver
from selenium.webdriver.chrome.service import Service
from selenium.webdriver.chrome.options import Options
from selenium.webdriver.common.by import By
from selenium.webdriver.support.ui import Select, WebDriverWait
from selenium.webdriver.support import expected_conditions as EC
from webdriver_manager.chrome import ChromeDriverManager

def download_causelists_for(state, district, complex_name, court_name, date_str, headless=True):
    """
    Scrapes eCourts cause list for the given inputs.
    Saves directly as PDF (if no .pdf link found, saves page as PDF).
    """
    downloads_dir = os.path.join(os.getcwd(), "downloads")
    os.makedirs(downloads_dir, exist_ok=True)

    options = Options()
    if headless:
        options.add_argument("--headless=new")
    options.add_argument("--no-sandbox")
    options.add_argument("--disable-dev-shm-usage")
    options.add_argument("--window-size=1280, 800")
    options.add_argument("--kiosk-printing")

    driver = webdriver.Chrome(service=Service(ChromeDriverManager().install()), options=options)
    wait = WebDriverWait(driver, 15)
    driver.get("https://services.ecourts.gov.in/ecourtindia_v6/?p=cause_list/")
    time.sleep(3)

    try:
        # Select State
        Select(wait.until(EC.presence_of_element_located((By.ID, "sess_state_code")))).select_by_visible_text(state)
        time.sleep(2)

        # Select District
        Select(wait.until(EC.presence_of_element_located((By.ID, "sess_dist_code")))).select_by_visible_text(district)
        time.sleep(2)

        # Select Court Complex
        Select(wait.until(EC.presence_of_element_located((By.ID, "court_complex_code")))).select_by_visible_text(complex_name)
        time.sleep(2)

        # Select Court Name (if provided)
        # if court_name and court_name.strip().upper() != "ALL":
        #     Select(wait.until(EC.presence_of_element_located((By.ID, "CL_court_no")))).select_by_visible_text(court_name)
        # time.sleep(2)

        # Select Court Name (if provided)
        if court_name and court_name.strip().upper() != "ALL":
            court_select = wait.until(EC.presence_of_element_located((By.ID, "CL_court_no")))
            # Find the option whose visible text matches exactly what user typed
            options = court_select.find_elements(By.TAG_NAME, "option")
            value_to_select = None
            for opt in options:
                if opt.text.strip() == court_name.strip():
                    value_to_select = opt.get_attribute("value")
                    break
            if value_to_select:
                Select(court_select).select_by_value(value_to_select)
            else:
                print(f"Warning: Court name '{court_name}' not found. Selecting ALL.")
        time.sleep(2)

        # Enter Date
        date_input = wait.until(EC.presence_of_element_located((By.ID, "causelist_date")))
        date_input.clear()
        date_input.send_keys(date_str)
        time.sleep(1)

        # Click “Civil” button
        civil_btn = wait.until(EC.element_to_be_clickable((By.XPATH, "//button[contains(@onclick, \"submit_causelist('civ')\")]")))
        driver.execute_script("arguments[0].click();", civil_btn)
        time.sleep(5)

        # Try to find direct PDF links first
        links = driver.find_elements(By.XPATH, "//a[contains(@href, '.pdf')]")
        downloaded = []

        if links:
            for link in links:
                url = link.get_attribute("href")
                fname = url.split("/")[-1]
                resp = requests.get(url, timeout=20)
                path = os.path.join(downloads_dir, fname)
                with open(path, "wb") as f:
                    f.write(resp.content)
                downloaded.append(path)
        else:
            # No direct PDF link → print current page as PDF
            pdf_data = driver.execute_cdp_cmd("Page.printToPDF", {"printBackground": True})
            pdf_base64 = pdf_data.get("data")
            pdf_bytes = base64.b64decode(pdf_base64)
            path = os.path.join(downloads_dir, f"cause_list_{date_str.replace('/', '-')}.pdf")
            with open(path, "wb") as f:
                f.write(pdf_bytes)
            downloaded.append(path)

        return downloaded

    except Exception as e:
        print(f"Error: {e}")
        return []

    finally:
        driver.quit()
