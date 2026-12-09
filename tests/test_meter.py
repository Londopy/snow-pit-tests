import math

import pytest

GRAVITY = 9.81


@pytest.fixture
def context(browser):
    """A phone: the meter is only offered on touch screens. Permission is what tapping Allow gives."""
    ctx = browser.new_context(has_touch=True, viewport={"width": 390, "height": 800})
    ctx.grant_permissions(["accelerometer", "gyroscope"])
    yield ctx
    ctx.close()


def start(page):
    page.click("#meter-start")
    page.wait_for_function("document.getElementById('meter-msg').textContent === 'Waiting for the tilt sensor.'")


def tilt(page, degrees, times=1):
    """Send the motion events a phone would, held with its long edge at this angle."""
    y = GRAVITY * math.sin(math.radians(degrees))
    z = GRAVITY * math.cos(math.radians(degrees))
    page.evaluate(
        """([y, z, times]) => { for (let i = 0; i < times; i++) window.dispatchEvent(
            new DeviceMotionEvent('devicemotion', {accelerationIncludingGravity: {x: 0, y, z}})); }""",
        [y, z, times],
    )


def test_meter_reads_the_angle_of_the_long_edge(page):
    start(page)
    tilt(page, 35)
    assert page.text_content("#meter-angle") == "35°"
    assert "where most slab avalanches start" in page.text_content("#meter-read")


@pytest.mark.parametrize("degrees, says", [(12, "Under 30"), (30, "Between 30 and 50"), (50, "Between 30 and 50"), (58, "Over 50")])
def test_meter_says_which_side_of_the_band_the_slope_is(page, degrees, says):
    start(page)
    tilt(page, degrees)
    assert page.text_content("#meter-read").startswith(says)


def test_meter_settles_on_a_new_angle(page):
    start(page)
    tilt(page, 20)
    tilt(page, 40)
    assert page.text_content("#meter-angle") != "40°"
    tilt(page, 40, times=40)
    assert page.text_content("#meter-angle") == "40°"


def test_phone_held_the_other_way_up_reads_the_same(page):
    start(page)
    tilt(page, -38)
    assert page.text_content("#meter-angle") == "38°"


def test_using_the_reading_fills_in_the_slope_angle_and_keeps_it(page, load):
    start(page)
    tilt(page, 37)
    page.click("#meter-use")
    assert page.input_value("#h-slope_angle") == "37"
    assert not page.is_visible("#meter-live")
    load(page=page)
    assert page.input_value("#h-slope_angle") == "37"


def test_device_with_no_sensor_is_told_so(page):
    start(page)
    page.wait_for_function("document.getElementById('meter-msg').textContent.includes('not reporting its tilt')", timeout=6000)
    assert page.is_visible("#meter-start")
    assert not page.is_visible("#meter-live")


def test_refused_motion_permission_is_explained(context, load):
    context.add_init_script("DeviceMotionEvent.requestPermission = () => Promise.resolve('denied')")
    page = load()
    page.click("#meter-start")
    page.wait_for_function("document.getElementById('meter-msg').textContent.includes('refused')")
    tilt(page, 35)
    assert not page.is_visible("#meter-live")



def test_starting_a_new_pit_stops_the_meter(page):
    start(page)
    tilt(page, 35)
    page.click("#pit-new")
    page.wait_for_timeout(350)
    page.click("#pit-new")
    assert page.is_hidden("#meter-live")
    tilt(page, 20)
    assert page.input_value("#h-slope_angle") == ""


def test_focus_moves_to_stop_when_the_reading_appears(page):
    start(page)
    tilt(page, 35)
    assert page.evaluate("document.activeElement.id") == "meter-stop"
    assert page.text_content("#meter-msg").startswith("Measuring.")
