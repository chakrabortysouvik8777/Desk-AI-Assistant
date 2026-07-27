from selenium import webdriver
from selenium.webdriver.chrome.service import Service
from selenium.webdriver.common.by import By
from selenium.webdriver.common.keys import Keys
from selenium.webdriver.support.ui import WebDriverWait
from selenium.webdriver.support import expected_conditions as EC
from selenium.common.exceptions import TimeoutException



def search_amazon(item):
    driver = webdriver.Chrome()
    driver.get("https://www.amazon.in")
    
    results = []
    
    try:
        search_box = WebDriverWait(driver, 20).until(
            EC.presence_of_element_located((By.ID, "twotabsearchtextbox"))
        )
        search_box.send_keys(item + Keys.ENTER)
        
       # waiting for opening page
        products = WebDriverWait(driver, 20).until(
            EC.presence_of_all_elements_located((By.XPATH, '//div[@data-component-type="s-search-result"]'))
        )

        for i in range(min(5, len(products))):
            try:
                name = products[i].find_element(By.TAG_NAME, 'h2').text
                price = products[i].find_element(By.CLASS_NAME, "a-price-whole").text
                
                # checking review
                try:
                    # rating (like 4.2 out of 5 stars)
                    rating = products[i].find_element(By.CLASS_NAME, 'a-icon-star-small').get_attribute('innerText')
                    # review in number (like: 1,540)
                    reviews = products[i].find_element(By.XPATH, './/span[@class="a-size-base s-underline-text"]').text
                except:
                    rating = "No rating"
                    reviews = "0"

                results.append({
                    "platform": "Amazon", 
                    "name": name, 
                    "price": price, 
                    "rating": rating, 
                    "reviews": reviews
                })
            except:
                continue

    except Exception as e:
        print(f"Amazon Error: {e}")
    
    driver.quit()
    return results
def search_flipkart(item):
    driver = webdriver.Chrome()
    driver.get("https://www.flipkart.com")
    
    results = []
    
    try:
        search_box = WebDriverWait(driver, 10).until(
            EC.presence_of_element_located((By.NAME, "q"))
        )
        search_box.send_keys(item + Keys.ENTER)
        
         # waiting for opening page
        products = WebDriverWait(driver, 10).until(
            EC.presence_of_all_elements_located((By.CLASS_NAME, "CGtC98"))
        )

        for i in range(min(5, len(products))):
            try:
                name = products[i].find_element(By.CLASS_NAME, "KzDlHZ").text
                price = products[i].find_element(By.CLASS_NAME, "Nx9-uS").text
                
                try:
                    
                    rating = products[i].find_element(By.CLASS_NAME, "Xv7G2u").text
                    reviews = products[i].find_element(By.CLASS_NAME, "Wphh7N").text
                except:
                    rating = "No rating"
                    reviews = "(0)"

                results.append({
                    "platform": "Flipkart", 
                    "name": name, 
                    "price": price,
                    "rating": rating,
                    "reviews": reviews
                })
            except:
                continue

    except Exception as e:
        print(f"Flipkart Error: {e}")
    
    driver.quit()
    return results



def get_best_deals(results):
    cleaned_results = []
    
    for item in results:
        try:
            
            price_str = item['price'].replace(',', '').replace('₹', '').replace('Rs.', '').strip()
           
            item['price_int'] = int(float(price_str))
            cleaned_results.append(item)
        except Exception as e:
           
            continue

    
    sorted_results = sorted(cleaned_results, key=lambda x: x['price_int'])
    return sorted_results


def universal_search(user_query):   # checking user query for which platform to search
    query_lower = user_query.lower()
    all_results = []

   # condition checking
    is_amazon = "amazon" in query_lower
    is_flipkart = "flipkart" in query_lower

    #if no platform specified, search both
    if not is_amazon and not is_flipkart:
        is_amazon = True
        is_flipkart = True

    # searching based on conditions
    if is_amazon:
        print("Searching on Amazon...")
        all_results += search_amazon(user_query) 
    
    if is_flipkart:
        print("Searching on Flipkart...")
        all_results += search_flipkart(user_query) 

    
    if all_results:
        best_deals = get_best_deals(all_results)
        
        print("\n--- 🛒 BEST DEALS FOUND ---")
        print(f"{'Platform':<10} | {'Price':<10} | {'Product Name'}")
        print("-" * 60)

        for product in best_deals[:3]: 
            print(f"{product['platform']:<10} | ₹{product['price_int']:<9} | {product['name'][:50]}...")

       
        
        
       
    else:
        print("Sorry, I couldn't find any products within your requirements.")

    return all_results


#uery = " find me a laptop within 50000 ,8gb ram "
#universal_search(uery)  

