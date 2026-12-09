import pytest

PROBLEMS = ["Storm slab", "Wind slab", "Persistent slab", "Deep persistent slab", "Wet slab", "Loose snow, cornices, glide"]


def pick(page, name):
    page.click(f"#prob-chips .chip:text-is('{name}')")


def test_every_forecast_problem_is_offered_and_storm_slab_is_shown_first(page):
    chips = page.locator("#prob-chips .chip")
    assert chips.all_text_contents() == PROBLEMS
    assert chips.nth(0).get_attribute("aria-pressed") == "true"
    assert "new snow that has not bonded" in page.text_content("#prob-out")


@pytest.mark.parametrize(
    "name, weak_layer, test_link",
    [
        ("Storm slab", "weak new snow", "#shovel-tilt"),
        ("Wind slab", "soft snow below", "#ect-p"),
        ("Persistent slab", "surface hoar", "#pst-end"),
        ("Deep persistent slab", "depth hoar", "#dt-sc"),
        ("Wet slab", "wet facets", "#hand"),
    ],
)
def test_problem_shows_its_weak_layer_and_the_tests_for_it(page, name, weak_layer, test_link):
    pick(page, name)
    assert page.locator(f"#prob-chips .chip[aria-pressed=true]").text_content() == name
    assert page.locator("#prob-out svg text.w").text_content() == weak_layer
    assert page.locator(f"#prob-out a[href='{test_link}']").count() == 1


def test_problems_with_no_weak_layer_get_a_slope_picture_and_no_tests(page):
    pick(page, "Loose snow, cornices, glide")
    picture = page.locator("#prob-out svg")
    assert picture.count() == 1
    assert "Hardness profile" not in picture.get_attribute("aria-label")
    for part in ["cornice", "glide crack", "loose snow"]:
        assert part in picture.get_attribute("aria-label")
        assert part in picture.text_content()
    assert page.locator("#prob-out a").count() == 0
    assert "A pit has nothing to say" in page.text_content("#prob-out")


def test_a_test_link_opens_that_scene_and_brings_it_into_view(page):
    page.locator("#problems").scroll_into_view_if_needed()
    page.click("#prob-out a[href='#shovel-tilt']")
    page.wait_for_function("document.querySelector('#tabs [aria-selected=true]').textContent === 'Shovel tests'")
    assert page.locator("#variants .chip[aria-pressed=true]").text_content() == "Shovel tilt"
    page.wait_for_function("(() => { const r = document.getElementById('stage').getBoundingClientRect(); return r.top >= 0 && r.top < innerHeight / 2; })()")
    assert page.evaluate("document.activeElement.id") == "view"


def test_depths_in_the_problem_text_follow_the_units(page):
    assert "top 40 cm" in page.text_content("#prob-out")
    page.click("#u-in")
    assert "top 16 in" in page.text_content("#prob-out")


def test_first_tab_deep_link_still_opens_at_the_top(load):
    page = load("#pit")
    assert page.locator("#tabs [aria-selected=true]").text_content() == "Dig the pit"
    assert page.evaluate("scrollY") == 0


def test_a_link_to_the_scene_already_open_still_scrolls_up_to_it(page):
    page.click("#prob-out a[href='#ct-sp']")
    page.wait_for_function("location.hash === '#ct-sp'")
    page.locator("#problems").scroll_into_view_if_needed()
    page.click("#prob-chips .chip:text-is('Wind slab')")
    page.click("#prob-out a[href='#ct-sp']")
    page.wait_for_function("(() => { const r = document.getElementById('stage').getBoundingClientRect(); return r.top >= 0 && r.top < innerHeight / 2; })()")
