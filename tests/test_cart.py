def test_add_to_cart(page):

    page.goto("https://www.saucedemo.com/")

    page.fill("#user-name", "standard_user")

    page.fill("#password", "secret_sauce")

    page.click("#login-button")

    page.click("#add-to-cart-sauce-labs-backpack")

    cart_badge = page.locator(
        ".shopping_cart_badge"
    )

    assert cart_badge.inner_text() == "1"