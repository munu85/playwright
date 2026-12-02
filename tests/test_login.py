import pytest
import re
from playwright.sync_api import expect
from pytest_playwright.pytest_playwright import page
from pages.login_page import LoginPage, DashboardPage   

def test_valid_login(login_page, page):
    dashboard = login_page.login("admin", "admin")
    expect(page).not_to_have_url(re.compile(r"/login"))
    expect(page.get_by_role("heading", name="Dartachalani Dashboard")).to_be_visible()
   

@pytest.mark.invalid_login
@pytest.mark.parametrize("user,pwd", [
     ("wrong", "admin"),
     ("admin", "wrong"),
     ("wrong", "wrong"),
     ("admin",""),
     ("", "admin"),
     ("", ""),
    
])
def test_invalid_login(login_page, page, user, pwd):
    login_page.login(user, pwd)
    expect(page).to_have_url(re.compile(r"/login"))

def test_login_lands_on_dashboard(page):
    dashboard = LoginPage(page, "https://devtuth.dolphin.com.np/dartachalani").open().login("admin", "admin")    
    dashboard.is_visible()

def DartaPage(page):
    darta = LoginPage(page, "https://devtuth.dolphin.com.np/dartachalani/documents/darta").open().login("admin", "admin")    
    darta.is_visible()
 