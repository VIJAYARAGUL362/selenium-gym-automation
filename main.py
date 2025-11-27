from typing import Any
from selenium import webdriver
from selenium.webdriver.common.by import By
from selenium.webdriver import ActionChains
from selenium.webdriver.support.ui import WebDriverWait
from selenium.webdriver.support import expected_conditions as EC

import os,time


ACCOUNT_EMAIL = ""
ACCOUNT_PW = ""
URL = "https://appbrewery.github.io/gym/"

chrome_options = webdriver.ChromeOptions()
chrome_options.add_experimental_option("detach", True)

user_data_dir = os.path.join(os.getcwd(), "chrome_profile")

chrome_options.add_argument(f"--user-data-dir={user_data_dir}")

driver = webdriver.Chrome(options=chrome_options)

actions = ActionChains(driver)
driver.get(URL)

title = driver.title

booking = 0
waiting = 0
booked_and_waitlisted = 0
total_actions = booked_and_waitlisted+booking


def log_retrier(retries=7):
    """Retries the logger function and return the status of it"""
    print(f"Retrying Logging.....")
    for i in range(retries):
        print(f"Logging attempts: {i+1}")
        status = logger()
        if status:
            return True
    return False


def scheduler_retrier(days,retries=7)->tuple[bool,list[Any]]:
    """Retries the scheduler and returns the status and days id in list"""
    print(f"Retrying Scheduler....")
    for i in range(retries):
        print(f"scheduling attempt: {i+1}")
        status,days_to_be_booked = scheduler(days)
        if status:
            return status,days_to_be_booked
    return False,[]



def button_clicker(button,button_element,class_name):
    """
    Clicks the button element and check the status of the button and retries seven times

    param:
    button: the button to click
    button element: the element of the button
    class_name: the class name of that button
    """

    original_text = button_element.text
    for i in range(7):
        print(f"retrying booking {class_name} class, retrying attempt: {i+1}")
        button.click()
        time.sleep(2)
        if button_element.text != original_text:
            return True
    return False



def booking_retriever(days,retries=7)->bool:
    """Retries the booking_class and returns the status"""
    global booked_and_waitlisted,booking
    booked_and_waitlisted  = 0
    print(f"Retrying Booking....")
    for i in range(retries):
        print(f"Booking attempt: {i+1}")
        status = booking_classes(days)
        if status:
            return True
    return False


def logger():
    """This function logs into the website"""
    try:
        # LOGGING IN
        log_button = driver.find_element(By.CSS_SELECTOR,value="#login-button")
        log_button.click()

        # ENTERING THE EMAIL
        email_field = driver.find_element(By.ID,"email-input")
        email_field.clear()
        email_field.send_keys(ACCOUNT_EMAIL)

        # ENTERING THE PASSWORD
        password_field = driver.find_element(By.ID,value="password-input")
        password_field.clear()
        password_field.send_keys(ACCOUNT_PW)

        # CLICKING THE LOGIN BUTTON
        login_button = driver.find_element(By.ID,"submit-button")
        login_button.click()

        # WAITING FOR THE LOGIN TO HAPPEN
        WebDriverWait(driver,2).until(EC.url_changes('https://appbrewery.github.io/gym/login/'))
        return True
    except:
        return False

logging_status = logger()
time.sleep(5)
print(f"logging status: {logging_status}")


def scheduler(days_to_visit:list)->tuple[bool,list[str|None]]:
    """Search for the particular class in a dat and return the object needed to further go"""
    try:
        schedule = driver.find_element(By.ID,'schedule-page')
        days_of_gym = schedule.find_elements(By.XPATH,'./div')
        days_to_book = []
        for day in days_of_gym:
            for day_name in days_to_visit:
                if day_name in day.get_attribute('id'):
                    days_to_book.append(day.get_attribute('id'))

        return True,days_to_book
    except:
        return False,[]

# DAYS TO GO , CLASSES TO BOOK
days_to_go = ['tue','thu']
classes_to_go = ['yoga','hiit']

if logging_status:
    scheduler_status,days_to_book = scheduler(days_to_go)
else:
    logging_status = log_retrier()
    scheduler_status = False
    days_to_book = []

print(f"Scheduler status :{scheduler_status}")

def booking_classes(days):
    if len(days) == 0:
        return False

    global booking,waiting,booked_and_waitlisted,total_actions
    status = True

    for day_id in days:
        parent_class = driver.find_element(By.ID,day_id)
        child_classes = parent_class.find_elements(By.XPATH,"./div")
        day = parent_class.find_element(By.TAG_NAME, 'h2').text
        booking, waiting, booked_and_waitlisted, total_actions = 0,0,0,0
        print(f'--------------- {day} STATS ------------------')
        for classes in child_classes:
            actions.move_to_element(classes).perform()
            button_path = (By.CSS_SELECTOR,"div > div > div > button")
            class_type = classes.get_attribute(name="data-class-type")
            button_element = classes.find_element(*button_path)

            if class_type not in classes_to_go:
                continue

            if button_element.text == "Book Class":
                book_button  = classes.find_element(*button_path)
                time.sleep(1)
                book_button.click()
                time.sleep(2)
                if button_element.text == "Book Class":
                    print(f"Failed to  book on {day} for {class_type}")
                    status = button_clicker(book_button,button_element,class_type)
                print(f"class booked on {day} for {class_type}")
                booking += 1


            elif button_element.text == "Join Waitlist":
                book_button  = classes.find_element(*button_path)
                time.sleep(1)
                book_button.click()
                time.sleep(2)
                if button_element.text == "Join Waitlist":
                    print(f"Failed to be  Waitlisted on {day} for {class_type}")
                    status = button_clicker(book_button,button_element,class_type)

                print(f"Joined Waitlist on {day} for {class_type}")
                waiting += 1

            elif button_element.text == "Booked":
                print(f"Already booked on {day} for {class_type}")
                booked_and_waitlisted += 1

            elif button_element.text == "Waitlisted":
                print(f"Already waiting on {day} for {class_type}")
                booked_and_waitlisted += 1

        print('\n')
        print('--- BOOKING SUMMARY ---')
        print(f'Classes booked: {booking}')
        print(f'Waitlists joined: {waiting}')
        print(f'Already booked/waitlisted: {booked_and_waitlisted}')
        print(f'total classes on {day} is {booking+booked_and_waitlisted}')
        print('\n')

    return status


if scheduler_status:
    book_status = booking_classes(days_to_book)
else:
    scheduler_status,days_to_book = scheduler_retrier(days_to_go)
    book_status = False

print(f"Booking status: {book_status}")


if book_status:
    pass
else:
    book_status = booking_retriever(days_to_book)

driver.quit()