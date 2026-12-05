import pytest
from playwright.sync_api import Page, expect

BASE_URL = "http://127.0.0.1:5500/web/index.html"


def test_weather_temperature(page: Page):
    page.goto(BASE_URL)
    expect(page.locator("#temperature")).to_have_text("62")


def test_weather_wind_speed(page: Page):
    page.goto(BASE_URL)
    expect(page.locator("#windspeed")).to_have_text("3")


def test_weather_description(page: Page):
    page.goto(BASE_URL)
    expect(page.locator("#weatherdesc")).to_have_text("Clouds")


def test_weather_icon(page: Page):
    page.goto(BASE_URL)
    expect(page.locator("#weathericon")).to_have_attribute(
        "src",
        "https://openweathermap.org/img/wn/04d@4x.png"
    )


def test_weather_icon_alt_text(page: Page):
    page.goto(BASE_URL)
    expect(page.locator("#weathericon")).to_have_attribute(
        "alt", "broken clouds"
    )