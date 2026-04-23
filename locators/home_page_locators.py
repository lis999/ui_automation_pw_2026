class HomePageLocators:
    LOGO = "img[alt='My Website']"
    SIGN_IN_LINK = "a[href='/web/login']"
    CONTACT_LINK = "a[href='/contactus']"
    CART_LINK = "i.fa.fa-shopping-cart.fa-stack"

    # Search elements
    SEARCH_INPUT = 'form[action="/shop"] .oe_search_box'
    SEARCH_BUTTON = 'button[class="btn oe_search_button btn btn-light"]'

    # Product elements
    PRODUCT_CARDS = "div.o_wsale_product_grid_wrapper"

    # Categories
    DESKS_CATEGORY = 'li[data-link-href="/shop/category/desks-1"] .btn span'
    FURNITURES_CATEGORY = "a:has-text('Furnitures')"
