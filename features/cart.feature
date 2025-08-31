Feature: Cart management on Sauce Demo

  Scenario: Login 
    Given I am logged in with username "standard_user" and password "secret_sauce"
    When I navigate to the products page


  Scenario: View cart products in Home Page
    Given I am logged in with username "standard_user" and password "secret_sauce"
    When I navigate to the products page
    Then Gives Total number of products

  Scenario: Add  products in cart
    Given I am logged in with username "standard_user" and password "secret_sauce"
    When I navigate to the products page
    Then Add products to the cart and view cart products


  Scenario: Remove product from cart
    Given I am logged in with username "standard_user" and password "secret_sauce"
    When I navigate to the products page
    Then Add products to the cart and view cart products
    Then Remove the first product from the cart
    Then The product should be removed from the cart
    

