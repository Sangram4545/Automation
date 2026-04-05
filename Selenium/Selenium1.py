import time
from selenium import webdriver
from selenium.webdriver.common.by import By
from Locators.locators_define import Locators as Locator

driver = webdriver.Edge()

driver.get("https://www.nseindia.com/market-data/pre-open-market-cm-and-emerge-market")
driver.maximize_window()

time.sleep(20)

#number of column
number_of_cols = driver.find_elements(By.XPATH, "//table[@id='livePreTable']/thead/tr/th")
for number_of_col in number_of_cols:
    print(number_of_col.text)

#number of rows
number_of_rows = driver.find_elements(By.XPATH,"//table[@id='livePreTable']/tbody/tr")
print(number_of_rows)
for number_of_row in number_of_rows:
    if 'TCS' in number_of_row.text:
        print(number_of_row.text)
        print(f'the previous closure of {number_of_row.text[2]} is {number_of_row.text[2]}')
    else:
        continue

#print list of column
# for col_name in number_of_col:
#     print(col_name)
#


# childs_data = driver.find_elements(By.XPATH, "//a[contains(text(),'TCS')]/ancestor::tr/td")
# print(len(childs_data))
#
# print('this will print all the value from that row')
# for child in childs_data:
#     print(child.text)

# search = 'WIPRO'
# final_value = driver.find_element(By.XPATH, Locator.company_name.replace('%s', search)).text
# print('final value of company : ', final_value)


driver.close()
