from selenium import webdriver
from selenium.webdriver.common.by import By
from selenium.webdriver.support.ui import WebDriverWait
from selenium.webdriver.support import expected_conditions as EC

def test_greet():
    driver = webdriver.Safari()
    driver.get("http://127.0.0.1:5500/webpage.html")

    wait = WebDriverWait(driver, 10)

    name_input = wait.until(
        EC.presence_of_element_located((By.ID, "nameInput"))
    )
    name_input.send_keys("Olivia")

    driver.find_element(By.ID, "greetBtn").click()

    message = wait.until(
        EC.presence_of_element_located((By.ID, "message"))
    )

    assert "Hello" in message.text

    driver.quit()

# # from selenium import webdriver
# # from selenium.webdriver.common.by import By
# # import time

# # driver = webdriver.Safari()

# # # driver.get("file:///Users/huishienong/Documents/Codes/CICD_Prac1/webpage.html")

# # driver.get("http://127.0.0.1:5500/webpage.html")

# # print(driver.title)

# # driver.find_element(By.ID, "nameInput").send_keys("Olivia")
# # driver.find_element(By.ID, "greetBtn").click()

# # time.sleep(2)

# # message = driver.find_element(By.ID, "message").text
# # print("Message:", message)

# # driver.quit()

# # driver.quit()

# from selenium import webdriver
# from selenium.webdriver.common.by import By
# from selenium.webdriver.support.ui import WebDriverWait
# from selenium.webdriver.support import expected_conditions as EC

# driver = webdriver.Safari()

# driver.get("http://127.0.0.1:5500/webpage.html")

# try:
#     # wait until element exists (max 10 seconds)
#     name_input = WebDriverWait(driver, 10).until(
#         EC.presence_of_element_located((By.ID, "nameInput"))
#     )

#     name_input.send_keys("Olivia")

#     driver.find_element(By.ID, "greetBtn").click()

#     message = driver.find_element(By.ID, "message").text
#     print(message)

# except Exception as e:
#     print("Failed:", e)

# finally:
#     driver.quit()