from playwright.sync_api import Page, expect
import d

class LoginPage:
    def __init__(self, page: Page, base_url: str):
        self.page = page
        self.url = f"{base_url}/login"
        self.username = page.locator("input[type='text']")
        self.password = page.locator("input[type='password']")
        self.signin = page.get_by_role("button", name="Sign In")

    def open(self):
        self.page.goto(self.url)
        expect(self.username).to_be_visible()
        return self

    def login(self, user: str, pwd: str) -> "DashboardPage":
        self.username.fill(user)
        self.password.fill(pwd)
        self.signin.click()
        self.page.wait_for_load_state("networkidle")
        return DashboardPage(self.page)

class DashboardPage:
    def __init__(self, page: Page):
        self.page = page
        self.heading = page.get_by_role("heading", name="Dartachalani Dashboard")
        self.darta_link = page.get_by_role("link", name="Darta", exact=True)
        page.evaluate("alert('Dashboard')")
        page.wait_for_timeout(5000);

    def is_visible(self):
        expect(self.heading).to_be_visible()    
        return self  

    def DartaPage(self) -> "DartaPage":
        self.darta_link.click()
        return self
        