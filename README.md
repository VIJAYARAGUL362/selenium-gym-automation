# 🏋️ Selenium Gym Booking Automation Challenge

**Part of 100 Days of Code: The Complete Python Pro Bootcamp by Dr. Angela Yu**

Welcome to the Snack & Lift Gym automation challenge! In this project, you'll be creating a bot that automatically books gym classes for you. Because who has time to manually book classes when you could be ... snacking? 🍕

## 🎯 Project Overview

This automation bot handles the complete booking process for the Snack & Lift gym website using Selenium and Python. By the end, your bot will be able to:

- ✅ Log in automatically
- 📅 Book specific gym classes
- ⏰ Handle waitlists intelligently
- 🔄 Deal with network errors like a pro
- 📊 Provide detailed booking summaries

## 🎓 About This Project

This project is part of **Day [X] - Web Automation** from the [100 Days of Code: The Complete Python Pro Bootcamp](https://www.udemy.com/course/100-days-of-code/) taught by **Dr. Angela Yu**. 

The course teaches Python from beginner to professional level, covering web scraping, automation, data science, web development, and much more!

## Features ✨

- 🔐 Automatic login with persistent Chrome profile
- 📅 Smart schedule scanning for specified days
- 🎯 Automatic booking of preferred class types
- ⏰ Waitlist joining when classes are full
- 🔄 Robust retry mechanisms (7 attempts per operation)
- 📊 Detailed booking statistics and summaries
- 💾 Chrome profile persistence (stays logged in)

## Prerequisites 📋

- Python 3.7 or higher
- Chrome browser installed
- Basic understanding of Selenium WebDriver
- ChromeDriver (managed automatically)

## Installation 🚀

1. **Clone or download this repository:**
```bash
git clone https://github.com/yourusername/gym-booking-automation.git
cd gym-booking-automation
```

2. **Install Selenium:**
```bash
pip install selenium
```

3. **Configure your credentials:**
   - Open `main.py`
   - Update these variables with your gym account details:
     ```python
     ACCOUNT_EMAIL = "your_email@gmail.com"
     ACCOUNT_PW = "your_password"
     URL = "https://appbrewery.github.io/gym/"  # Snack & Lift Gym website
     ```

## Configuration ⚙️

### Days to Book
Specify which days of the week you want to book classes:
```python
days_to_go = ['tue', 'thu']  # Options: mon, tue, wed, thu, fri, sat, sun
```

### Classes to Book
Choose your preferred class types:
```python
classes_to_go = ['yoga', 'hiit']  # Available: yoga, hiit, spin, pilates, etc.
```

## Usage 💻

Simply run the script:
```bash
python main.py
```

### What Happens:
1. **Chrome Opens**: A Chrome window opens with persistent profile
2. **Auto-Login**: Bot logs in using your credentials (with retry logic)
3. **Schedule Scan**: Searches for classes on your specified days
4. **Smart Booking**: 
   - Books available classes
   - Joins waitlists for full classes
   - Skips already booked classes
5. **Summary**: Displays detailed booking statistics

## How It Works 🔍

### Step 1: Chrome Profile Setup
```python
chrome_options = webdriver.ChromeOptions()
chrome_options.add_experimental_option("detach", True)
user_data_dir = os.path.join(os.getcwd(), "chrome_profile")
chrome_options.add_argument(f"--user-data-dir={user_data_dir}")
```
Creates a persistent Chrome profile so you stay logged in between sessions.

### Step 2: Login Process
```python
def logger():
    # Clicks login button
    # Enters email and password
    # Waits for successful login
    # Returns True/False
```
Handles the entire login flow with proper waits.

### Step 3: Schedule Scanning
```python
def scheduler(days_to_visit):
    # Finds schedule page
    # Locates specified days
    # Returns day IDs for booking
```

### Step 4: Booking Classes
```python
def booking_classes(days):
    # Scrolls to each class
    # Checks button status (Book/Waitlist/Booked)
    # Clicks appropriate buttons
    # Tracks booking statistics
```

### Retry Mechanisms 🔄

The bot includes robust retry logic for reliability:

| Operation | Retries | Function |
|-----------|---------|----------|
| Login | 7 | `log_retrier()` |
| Schedule Scan | 7 | `scheduler_retrier()` |
| Booking | 7 | `booking_retriever()` |
| Button Clicks | 7 | `button_clicker()` |

## Output Example 📈

```
Logging attempts: 1
logging status: True
Scheduler status: True

--------------- Tuesday STATS ------------------
class booked on Tuesday for yoga
class booked on Tuesday for hiit

--- BOOKING SUMMARY ---
Classes booked: 2
Waitlists joined: 0
Already booked/waitlisted: 0
total classes on Tuesday is 2


--------------- Thursday STATS ------------------
Joined Waitlist on Thursday for yoga
class booked on Thursday for hiit

--- BOOKING SUMMARY ---
Classes booked: 1
Waitlists joined: 1
Already booked/waitlisted: 0
total classes on Thursday is 2

Booking status: True
```

## Project Structure 📁

```
gym-booking-automation/
├── main.py              # Main automation script with all functions
├── README.md            # This file
└── chrome_profile/      # Chrome user data directory (auto-generated)
    └── Default/         # Profile data (keeps you logged in)
```

## Key Functions Explained 🔑

### `logger()`
Handles the login process:
- Clicks login button
- Enters credentials
- Submits form
- Waits for URL change

### `scheduler(days_to_visit)`
Scans the schedule:
- Finds all available days
- Matches your specified days
- Returns IDs of matching days

### `booking_classes(days)`
Main booking logic:
- Iterates through each day
- Scrolls to each class card
- Checks class type and button status
- Performs appropriate action (book/waitlist/skip)
- Tracks statistics

### `button_clicker(button, button_element, class_name)`
Handles tricky button clicks:
- Retries clicking up to 7 times
- Verifies text change after click
- Returns success/failure status

## Troubleshooting 🔧

### "Element not found" errors
The website structure may have changed. Check:
- CSS selectors: `#login-button`, `#email-input`, etc.
- XPath expressions: `'./div'`, `'./div/div/div/button'`

### Login keeps failing
- Verify credentials are correct
- Check internet connection
- Increase `time.sleep()` durations
- Website may have added CAPTCHA

### Classes not booking
- Verify class names match exactly (case-sensitive)
- Check if `data-class-type` attribute is correct
- Classes may be fully booked
- Increase wait times between actions

### Chrome profile issues
Delete the `chrome_profile` folder and run again:
```bash
rm -rf chrome_profile  # On Mac/Linux
rmdir /s chrome_profile  # On Windows
```

## Customization 🎨

### Book More Days
```python
days_to_go = ['mon', 'wed', 'fri', 'sat']  # Weekend warrior mode!
```

### Book Different Classes
```python
classes_to_go = ['spin', 'pilates', 'zumba', 'boxing']
```

### Adjust Retry Attempts
```python
def log_retrier(retries=10):  # More patient
def button_clicker(button, button_element, class_name, retries=3):  # More aggressive
```

### Change Wait Times
```python
time.sleep(5)  # Increase for slower connections/computers
WebDriverWait(driver, 10)  # Increase timeout for slow pages
```

## Learning Objectives 📚

From Dr. Angela Yu's course, you'll learn:

- ✅ **Selenium WebDriver basics**: Opening browsers, finding elements
- ✅ **Web element interaction**: Clicking, typing, scrolling
- ✅ **Explicit waits**: `WebDriverWait` and expected conditions
- ✅ **XPath and CSS selectors**: Finding complex elements
- ✅ **ActionChains**: Scrolling and advanced interactions
- ✅ **Error handling**: Try-except blocks and retry logic
- ✅ **Chrome options**: Custom profiles and preferences
- ✅ **Real-world automation**: Solving practical problems

## Advanced Features 🚀

### Headless Mode (Run in Background)
```python
chrome_options.add_argument("--headless")  # No browser window
```

### Screenshots on Failure
```python
try:
    # booking code
except:
    driver.save_screenshot("error.png")
```

### Logging to File
```python
import logging
logging.basicConfig(filename='gym_bot.log', level=logging.INFO)
logging.info(f"Booked {class_type} on {day}")
```

## Security Best Practices 🔒

⚠️ **Important**: Never commit credentials to GitHub!

**Use environment variables:**
```python
import os
ACCOUNT_EMAIL = os.getenv('GYM_EMAIL')
ACCOUNT_PW = os.getenv('GYM_PASSWORD')
```

**Create a `.env` file** (add to `.gitignore`):
```
GYM_EMAIL=your_email@gmail.com
GYM_PASSWORD=your_password
```

**Install python-dotenv:**
```bash
pip install python-dotenv
```

**Load in script:**
```python
from dotenv import load_dotenv
load_dotenv()
```

## Contributing 🤝

This is a learning project from Dr. Angela Yu's course! Feel free to:

- ⭐ Star the repo if you found it helpful
- 🐛 Report bugs or issues
- 💡 Suggest improvements
- 🔀 Fork and create your own version
- 📝 Share your learning journey

## Course Information 🎓

**Course**: [100 Days of Code: The Complete Python Pro Bootcamp](https://www.udemy.com/course/100-days-of-code/)

**Instructor**: Dr. Angela Yu

**Topics Covered**: 
- Python fundamentals to advanced
- Web scraping and automation
- Data science and visualization  
- Web development with Flask/Django
- Game development
- And 95+ other days of projects!

**Find Dr. Angela Yu**:
- [Udemy Profile](https://www.udemy.com/user/4b4368a3-b5c8-4529-aa65-2056ec31f37e/)
- [The App Brewery Website](https://www.appbrewery.co/)
- Twitter: [@yu_angela](https://twitter.com/yu_angela)

## License 📄

This project is part of educational coursework. Feel free to use and modify for your own learning!

## Disclaimer ⚖️

This is an educational project for learning web automation with Selenium. Always ensure you comply with website terms of service when using automation tools. The Snack & Lift gym website (appbrewery.github.io/gym) is a practice website created by Dr. Angela Yu for educational purposes.

## Acknowledgments 🙏

- **Dr. Angela Yu** - For creating this amazing course and project
- **The App Brewery** - For the practice gym booking website
- **Selenium WebDriver** - For making browser automation possible
- **100 Days of Code Community** - For support and motivation

---

💪 **Keep coding, keep learning, and happy automating!**

*If you found this helpful, consider checking out Dr. Angela Yu's full [100 Days of Code course](https://www.udemy.com/course/100-days-of-code/)!*

⭐ **Star this repo** if you completed the challenge!
