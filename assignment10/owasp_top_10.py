from selenium import webdriver
from selenium.webdriver.chrome.service import Service as ChromeService
from webdriver_manager.chrome import ChromeDriverManager
from selenium.webdriver.common.by import By
import pandas as pd
import csv
import json
import time
from selenium.webdriver.support.ui import WebDriverWait
from selenium.webdriver.support import expected_conditions as EC

time.sleep(3)

driver = webdriver.Chrome(service=ChromeService(ChromeDriverManager().install()))
try:
    top_ten_list=[]
    driver.get("https://owasp.org/Top10/2025/") 
    top_ten = driver.find_elements(By.CSS_SELECTOR, 'li a')

    for index, name in enumerate(top_ten, start=1):
        if name:
            top_ten_list.append({ "Number {index}":name.text})
        

    results=pd.DataFrame.from_dict( top_ten_list)
    #Writing to CSV-Placed in CSV file not assignement 10
    results.to_csv('owasp_top_10.csv') 

except Exception as e:
    print(f"An exception occurred: {type(e).__name__} {e}")

finally:
    driver.close
