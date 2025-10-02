import sys
import time
from selenium import webdriver
from selenium.webdriver.common.by import By
from selenium.webdriver.support.ui import WebDriverWait
from selenium.webdriver.support import expected_conditions as EC

def search_chat(name_user):
    wait = WebDriverWait(browser, 30)

    # wait for search box
    search_box = wait.until(EC.presence_of_element_located((By.XPATH, '//div[contains(@aria-label, "Search input textbox")]')))
    search_box.click()
    search_box.send_keys(name_user)
    time.sleep(2)

    # click user chat
    try:
        user = wait.until(EC.presence_of_element_located((By.XPATH, f'//span[contains(@title, "{name_user}")]')))
        user.click()
        time.sleep(2)
    except Exception as e:
        print(f"User {name_user} not found in the contacts")
        print(e)
        sys.exit()

if __name__ == '__main__':
    my_option = webdriver.ChromeOptions()
    browser = webdriver.Chrome(options=my_option)
    browser.get('https://web.whatsapp.com')

    time.sleep(20)  # Wait for QR scan manually

    name_list = ['Anep']

    for name_user in name_list:
        search_chat(name_user)

        try:
            message_box = WebDriverWait(browser, 20).until(
                EC.presence_of_element_located((By.XPATH, '//*[@id="main"]/footer/div[1]/div/span/div/div[2]/div/div[3]/div[1]'))
            )
             
            time.sleep(1)
            message_box.click()
            message_box.send_keys("Hi Hidayah here....now using the WhatsApp Bot")
            print(f"Message sent successfully!")

            time.sleep(5)

        except Exception as e:
            print(f"Failed to send message to {name_user}")
            print(e)

    browser.close()

