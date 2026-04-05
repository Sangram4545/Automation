import time
from selenium import webdriver
from selenium.webdriver.common.by import By
from selenium.webdriver.support.select import Select

driver = webdriver.Edge()

driver.get("https://opensource-demo.orangehrmlive.com/web/index.php/auth/login")
time.sleep(10)
driver.maximize_window()

#switch_to.window(windowID)

current_window_id = driver.current_window_handle
print(current_window_id)
driver.find_element(By.LINK_TEXT,"OrangeHRM, Inc").click()

window_ids = driver.window_handles
parent_window_id = window_ids[0]
child_window_id = window_ids[1]

# driver.switch_to.window(child_window_id)
# print('title of child window :' ,driver.title)
#
# driver.switch_to.window(parent_window_id)
# print('title of parent window: ', driver.title)

#approach 2

for win_id in window_ids:
    driver.switch_to.window(win_id)
    print('title of window : ', driver.title)


#close and quite browser window

for window_id in window_ids:
    driver.switch_to.window(window_id)
    if driver.title=="OrangeHRM":
        driver.close()

# window_handle = Return window id of single browser window
# window_handles = Return window_ids of multiple window browser

