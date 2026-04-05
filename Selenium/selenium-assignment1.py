#open url
#search for Selenium in search box , click on each link open multiple browser
#capture each browsers window id and

import time
from selenium import webdriver
from selenium.webdriver.common.by import By
from selenium.webdriver.support.select import Select
from selenium.webdriver.support.wait import WebDriverWait as WDW
from selenium.webdriver.support import expected_conditions as EC

driver = webdriver.Edge()

driver.get("https://testautomationpractice.blogspot.com/")
time.sleep(10)
driver.maximize_window()

wait = WDW(driver, 10)
# wait.until(EC.presence_of_element_located(By.XPATH,"//input[@id='Wikipedia1_wikipedia-search-input']"))

driver.find_element(By.XPATH,"//input[@id='Wikipedia1_wikipedia-search-input']").send_keys("selenium")
time.sleep(5)
driver.find_element(By.XPATH,"//input[@type='submit']").click()

time.sleep(5)
search_result = wait.until(EC.presence_of_element_located((By.XPATH, "//*[@id='Wikipedia1_wikipedia-search-results-header']"))).is_displayed()
print(search_result)

web_element = driver.find_element(By.XPATH,"//div[@id='Wikipedia1_wikipedia-search-results']")
# print(web_element)

list_selenium_search = web_element.find_elements(By.TAG_NAME, 'a')
# print(list_selenium_search)
for name in list_selenium_search:
    name.click()

windows_ids = driver.window_handles
print(windows_ids)

for window_id in windows_ids:
    driver.switch_to.window(window_id)
    print(driver.title)