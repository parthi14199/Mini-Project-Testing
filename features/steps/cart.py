from behave import given, when, then
from selenium import webdriver
from selenium.webdriver.common.by import By
from selenium.webdriver.support.ui import WebDriverWait
from selenium.webdriver.support import expected_conditions as EC
import time

@given('I am logged in with username "{username}" and password "{password}"')
def step_impl(context, username, password):
    context.driver = webdriver.Firefox()
    context.driver.get("https://www.saucedemo.com/")
    context.driver.find_element(By.ID, "user-name").send_keys(username)
    context.driver.find_element(By.ID, "password").send_keys(password)
    context.driver.find_element(By.ID, "login-button").click()
    context.driver.maximize_window()        

    WebDriverWait(context.driver, 10).until(
        EC.presence_of_element_located((By.ID, "inventory_container"))
    )

@when('I navigate to the products page')
def step_impl(context):
    # context.driver.get("https://www.saucedemo.com/cart.html")
    # WebDriverWait(context.driver, 10).until(
    #     EC.presence_of_element_located((By.CLASS_NAME, "cart_list"))
    # )

    element=context.driver.find_element(By.XPATH, "(//span[@class='title'])[1]")

    assert "Products" in element.text


@then('Gives Total number of products')
def step_impl(context):
    time.sleep(3)  # Wait for cart items to load

    add_buttons = context.driver.find_elements(By.CLASS_NAME, "btn_inventory")
    lenB=len(add_buttons)
    print("-Total Products:",lenB)
    

@then('Add products to the cart and view cart products')
def step_impl(context):
    print("-Adding First Three Products:")
    add_buttons = context.driver.find_elements(By.CLASS_NAME, "btn_inventory")
    for i in range(0,3):
        add_buttons[i].click()
        time.sleep(2)
    
    context.driver.find_element(By.XPATH, "//a[@class='shopping_cart_link']").click()
    cart_items = context.driver.find_elements(By.CLASS_NAME, "cart_item")
    assert len(cart_items) > 0, "-Cart is empty"
    time.sleep(5)
    print("-Products in cart:")
    pCount=0
    for item in cart_items:
        product_name = item.find_element(By.CLASS_NAME, "inventory_item_name").text
        print("-", product_name)
        pCount=pCount+1
    if pCount>0:
        assert True
    else:
        assert False, "-No products found in cart"

@then('Remove the first product from the cart')
def step_impl(context):
    cart_items = context.driver.find_elements(By.CLASS_NAME, "cart_item")
    if cart_items:
        remove_button = context.driver.find_elements(By.CLASS_NAME, "cart_button")
        remove_button[0].click()
        # Wait for cart to update
        time.sleep(2)

@then('The product should be removed from the cart')
def step_impl(context):
    updated_cart_items = context.driver.find_elements(By.CLASS_NAME, "cart_item")
    assert len(updated_cart_items) ==2, "Product was not removed from the cart"
    print("-Products remaining in cart:")
    inventory=context.driver.find_elements(By.CLASS_NAME, "inventory_item_name")
    for item in inventory:
        product_name = item.text
        print("-", product_name)

def after_all(context):
    time.sleep(5)
    context.driver.quit()
