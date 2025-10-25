from selenium import webdriver
from selenium.webdriver.common.by import By
from selenium.webdriver.support.ui import WebDriverWait
from selenium.webdriver.support import expected_conditions as EC
import time

# === Google Form URL ===
form_url = "https://forms.gle/WT68aV5UnPajeoSc8"

# === Data to be filled ===
data = {
    "Full Name": "Sahej Prakash",
    "Contact Number": "1234567890",
    "Email ID": "prakash.sahej@gmail.com",
    "Full Address": "Noida, Uttar Pradesh, India",
    "Pin Code": "201310",
    "Date of Birth": "25/01/2003",
    "Gender": "Male"
}

# === Launch Chrome ===
driver = webdriver.Chrome()
driver.get(form_url)
print("🕐 Opening Google Form...")

wait = WebDriverWait(driver, 20)

# Wait until inputs are visible
text_inputs = wait.until(
    EC.presence_of_all_elements_located(
        (By.XPATH, '//input[@type="text" or @type="email" or @type="tel" or @type="date"]')
    )
)

time.sleep(2)

# === Fill each field ===
print("✏️ Filling text fields...")

# Fill Full Name
text_inputs[0].send_keys(data["Full Name"])
time.sleep(1)

# Fill Contact Number
text_inputs[1].send_keys(data["Contact Number"])
time.sleep(1)

# Fill Email ID
text_inputs[2].send_keys(data["Email ID"])
time.sleep(1)

# Fill Full Address (textarea)
address_box = wait.until(EC.presence_of_element_located((By.XPATH, '//textarea')))
address_box.send_keys(data["Full Address"])
time.sleep(1)

# Refresh list of inputs (to include later fields)
text_inputs = driver.find_elements(By.XPATH, '//input[@type="text" or @type="email" or @type="tel" or @type="date"]')

# Fill Pin Code
text_inputs[3].send_keys(data["Pin Code"])
time.sleep(1)

# Fill Date of Birth
text_inputs[4].send_keys(data["Date of Birth"])
time.sleep(1)

# Fill Gender (typed text)
text_inputs[5].send_keys(data["Gender"])
time.sleep(1)

# === Submit Form ===
submit_btn = wait.until(EC.element_to_be_clickable((By.XPATH, '//span[contains(text(),"Submit")]')))
driver.execute_script("arguments[0].scrollIntoView(true);", submit_btn)
time.sleep(1)
submit_btn.click()

print("✅ Google Form submitted successfully!")
time.sleep(3)
driver.quit()
