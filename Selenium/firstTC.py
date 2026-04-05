from selenium import webdriver

driver = webdriver.Chrome()

driver.get("https://opensource-demo.orangehrmlive.com/web/index.php/dashboard/index")
driver.maximize_window()
driver.implicitly_wait(10)
driver.find_element_by_name("username").send_keys("Admin")
driver.find_element_by_name("password").send_keys("admin123")

driver.find_element_by_xpath("//button[@type='submit']").click()

act_title = driver.title
expected_title = "OrangeHRM"

if act_title == expected_title:
    print("test case is passed")
else:
    print("test case is not passed")

driver.close()

