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
    driver.get("https://durhamcounty.bibliocommons.com/v2/search?query=learning%20spanish&searchType=smart") 
    body = driver.find_element(By.CSS_SELECTOR,'body') 


    results=[]
    

    results_container = WebDriverWait(driver, 15).until(
        EC.presence_of_element_located((By.CSS_SELECTOR, 'div.results-list-items'))
    )    
    results_ul=results_container.find_elements(By.CSS_SELECTOR,'ul.results')
    li_container=results_container.find_elements(By.CSS_SELECTOR,'li.cp-search-result-item')

    for result in li_container:
      
        book_title=result.find_element(By.CSS_SELECTOR,'h3.cp-title span').text

        authors = result.find_elements(By.CSS_SELECTOR, 'a.author-link')
        author = ', '.join([a.text for a in authors])
       
        format_and_year=result.find_element(By.CSS_SELECTOR,'span.cp-screen-reader-message').text

        results.append({
            "Title": book_title,
            "Author":author,
            "Format-Year":format_and_year
        })
    results_json=results
    results=pd.DataFrame.from_dict(results)
    #Writing to CSV-Placed in CSV file not assignement 10
    # results.to_csv('../csv/get_books.csv') 
    data = {"results": results_json}
    with open('get_books.json', 'w') as json_file:
        json.dump(data, json_file, indent=4)

except Exception as e:
    print(f"An exception occurred: {type(e).__name__} {e}")
finally:
    driver.quit()