from playwright.sync_api import Page, expect

def test_login_buttons(page: Page):
    page.goto('https://www.globalsqa.com/angularJs-protractor/BankingProject/#/login')

    CL = page.get_by_role(
        "button",
        name="Customer Login",
        exact=True,
    )   
    expect(CL).to_be_visible() 
    expect(CL).to_be_enabled() 
    
    BML = page.get_by_role(
        "button",
        name="Bank Manager Login",
        exact=True,
    )
    expect(BML).to_be_visible() 
    expect(BML).to_be_enabled() 