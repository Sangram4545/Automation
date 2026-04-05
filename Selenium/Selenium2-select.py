import time
from selenium import webdriver
from selenium.webdriver.common.by import By
from selenium.webdriver.support.select import Select

driver = webdriver.Edge()

driver.get("https://www.nseindia.com/market-data/pre-open-market-cm-and-emerge-market")
driver.maximize_window()

# drp_select_nse = driver.find_element(By.XPATH,"//*[@id='sel-Pre-Open-Market']")

drp_select = Select(driver.find_element(By.XPATH, "//select[@id='sel-Pre-Open-Market']"))
drp_select.select_by_value("BANKNIFTY")
drp_select.select_by_visible_text("BANKNIFTY")
drp_select.select_by_index(2)
time.sleep(10)

all_option = drp_select.options
print('total number of option', len(all_option))

for option in all_option:
    print(option.text)

#selct option from drop down without using build in method
for option in all_option:
    if option.text == "BANKNIFTY":
        option.click()
        time.sleep(10)
        break

#get length of all option
all_options_len = driver.find_elements(By.XPATH,"//select[@id='sel-Pre-Open-Market']/option")
print('length of all option: ', len(all_options_len))
