from selenium import webdriver
from selenium.webdriver.common.by import By
from selenium.webdriver.chrome.service import Service
from selenium.webdriver.support.ui import WebDriverWait
from selenium.webdriver.support import expected_conditions as EC
from webdriver_manager.chrome import ChromeDriverManager
import pandas as pd

# Browser setup
options = webdriver.ChromeOptions()
options.add_argument("--start-maximized")

driver = webdriver.Chrome(
    service=Service(ChromeDriverManager().install()),
    options=options
)

# Open IMDb Top Movies page
driver.get("https://www.imdb.com/chart/top/")

# Wait until movies are loaded
WebDriverWait(driver, 15).until(
    EC.presence_of_element_located(
        (By.CSS_SELECTOR, "li.ipc-metadata-list-summary-item")
    )
)

movies = driver.find_elements(
    By.CSS_SELECTOR, "li.ipc-metadata-list-summary-item"
)

data = []

# Extract top 30 movies
for movie in movies[:30]:

    title = movie.find_element(
        By.CSS_SELECTOR, "h3.ipc-title__text"
    ).text

    if ". " in title:
        title = title.split(". ", 1)[1]

    rating = movie.find_element(
        By.CSS_SELECTOR, "span.ipc-rating-star--rating"
    ).text

    data.append({
        "Movie Name": title,
        "IMDb Rating": float(rating)
    })

driver.quit()

# Create DataFrame
df = pd.DataFrame(data)

# Sort ONLY by rating value
df = df.sort_values(by="IMDb Rating", ascending=False)

# Save to CSV
df.to_csv("imdb_top_30_sorted_by_rating.csv", index=False)

print("✅ Movies sorted purely by rating (8.6, 8.5, 8.4...)")
print(df)