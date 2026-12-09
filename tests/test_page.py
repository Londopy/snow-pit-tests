import re
import sys

import pytest
from conftest import READY

PHONE = {"viewport": {"width": 360, "height": 740}}
NO_WEBGL = "HTMLCanvasElement.prototype.getContext = () => null"
NO_STORAGE = "Storage.prototype.setItem = () => { throw new DOMException('blocked', 'QuotaExceededError'); }"
AT_LAST_STEP = """(() => {
    const m = /^Step (\\d+) of (\\d+)$/.exec(document.getElementById('stepno').textContent);
    return m !== null && m[1] === m[2];
})()"""


def play_to_end(page):
    page.evaluate("const s = document.getElementById('scrub'); s.value = s.max; s.dispatchEvent(new Event('input'))")
    page.wait_for_function(AT_LAST_STEP)


def each_scene(page):
    """Open every tab, and every outcome of the tabs that have several."""
    tabs = page.locator("#tabs .tab")
    for i in range(tabs.count()):
        tabs.nth(i).click()
        chips = page.locator("#variants .chip")
        if not chips.count():
            yield tabs.nth(i).text_content()
        for j in range(chips.count()):
            chips.nth(j).click()
            yield chips.nth(j).text_content()


def test_every_test_and_outcome_plays_to_its_last_step(page):
    scenes = []
    for name in each_scene(page):
        play_to_end(page)
        assert page.text_content("#caption").strip()
        assert page.locator("#notes .card").count() >= 2
        scenes.append(name)
    assert len(scenes) == 25
    assert len(set(scenes)) == 25


@pytest.mark.parametrize("link, tab, outcome, code", [("#ect-p", "Extended column", "Propagates (ECTP)", "ECTP"), ("#ct-n", "Compression test", "No fracture (CTN)", "CTN")])
def test_deep_link_opens_the_outcome_and_the_scene_ends_on_its_code(load, link, tab, outcome, code):
    page = load(link)
    assert page.locator("#tabs [aria-selected=true]").text_content() == tab
    assert page.locator("#variants [aria-pressed=true]").text_content() == outcome
    play_to_end(page)
    page.wait_for_selector("#badge", state="visible")
    assert page.text_content("#bcode").startswith(code)


def test_units_switch_converts_the_notes_and_is_remembered(load):
    page = load("#ct")
    assert "30 cm" in page.text_content("#notes")
    page.click("#u-in")
    assert "12 in" in page.text_content("#notes")
    assert "30 cm" not in page.text_content("#notes")
    page.reload()
    page.wait_for_function(READY)
    assert page.get_attribute("#u-in", "aria-pressed") == "true"
    assert "12 in" in page.text_content("#notes")


@pytest.mark.parametrize("paper", ["A4", "Letter"])
def test_field_card_prints_on_one_page(page, paper):
    page.emulate_media(media="print")
    assert page.is_visible("#fieldcard")
    assert not page.is_visible(".wrap")
    assert "Extended column" in page.inner_text("#fieldcard")
    if sys.platform == "win32":
        # CI runs on Linux, which sets this text about 9 mm taller on Letter, so a Windows run keeps that room free
        page.evaluate("document.getElementById('fieldcard').insertAdjacentHTML('beforeend', '<div style=\"height:10mm;column-span:all\"></div>')")
    assert len(re.findall(rb"/Type\s*/Page[^s]", page.pdf(format=paper))) == 1


def test_quiz_marks_an_answer_and_moves_on(page):
    page.click("#quiz-start")
    options = page.locator("#q-opts .chip")
    assert options.count() >= 3
    assert page.is_hidden("#variants")
    options.first.click()
    assert re.match(r"Right\.|Not quite, it is ", page.text_content("#q-feed"))
    assert page.locator("#q-opts .chip:disabled").count() == options.count()
    assert page.locator("#q-opts .chip[aria-pressed=true]").count() == 1
    assert "1" in page.text_content("#q-score")
    page.click("#q-next")
    assert page.text_content("#q-feed") == ""
    assert page.locator("#q-opts .chip:disabled").count() == 0
    page.click("#q-stop")
    assert page.is_hidden("#quiz")


def test_recorded_result_goes_into_the_log_and_can_be_removed(page):
    line = page.text_content("#b-line")
    assert line
    page.fill("#b-note", "north side")
    page.click("#b-add")
    assert page.text_content("#log-list code") == line
    assert "north side" in page.text_content("#log-list")
    page.click("#log-list [data-remove]")
    assert page.locator("#log-list li").count() == 0
    assert page.is_visible("#log-empty")


def test_log_shows_up_in_a_second_tab(page, load):
    other = load()
    page.click("#b-add")
    other.wait_for_selector("#log-list li")
    assert other.text_content("#log-list code") == page.text_content("#log-list code")


def test_profile_counts_the_warning_signs_at_the_weak_layer(page):
    page.click("#p-example")
    signs = page.locator("#p-out .signs li").all_text_contents()
    assert len(signs) == 4
    assert signs[1].startswith("45 cm down: 5 of 5.")
    assert signs[0].startswith("15 cm down: 2 of 5.")
    assert page.locator("#p-out svg text.w").text_content() == "facets"


def test_profile_refuses_layers_out_of_order(page):
    page.fill("#p-b-0", "40")
    page.click("#p-add")
    page.fill("#p-b-1", "30")
    assert page.text_content("#p-msg") == "Layer 2 has to end deeper than layer 1."


@pytest.mark.parametrize("context", [PHONE], indirect=True)
def test_nothing_scrolls_sideways_on_a_phone(page):
    page.click("#p-example")
    page.click("#b-add")
    for _ in each_scene(page):
        assert page.evaluate("document.documentElement.scrollWidth <= document.documentElement.clientWidth")


@pytest.mark.parametrize("context", [{"reduced_motion": "reduce"}], indirect=True)
def test_reduced_motion_opens_each_scene_on_its_last_step(load):
    page = load("#ect-p")
    page.wait_for_function(AT_LAST_STEP)
    assert page.text_content("#play") == "Play again"
    assert page.text_content("#bcode").startswith("ECTP")


def test_without_webgl_the_notes_and_the_pit_record_still_work(context, load, errors):
    context.add_init_script(NO_WEBGL)
    page = load()
    assert "could not load" in page.text_content("#caption")
    assert page.is_hidden("#view") and page.is_hidden("#quiz-start")
    page.click("#tabs .tab:text-is('Propagation saw')")
    assert "saw" in page.text_content("#notes")
    page.click("#prob-out a[href='#shovel-tilt']")
    page.wait_for_function("document.querySelector('#tabs [aria-selected=true]').textContent === 'Shovel tests'")
    assert "Shovel tilt" in page.text_content("#notes")
    page.click("#p-example")
    assert page.locator("#p-out svg").count() == 1
    # three.js reports the missing context itself
    errors[:] = [e for e in errors if "WebGL" not in e]


def test_when_the_browser_will_not_save_the_page_says_so_and_keeps_working(context, load):
    context.add_init_script(NO_STORAGE)
    page = load()
    assert "not letting the page save" in page.text_content("#log-kept")
    page.click("#b-add")
    assert page.locator("#log-list li").count() == 1
    page.fill("#h-place", "North bowl")
    assert page.input_value("#h-place") == "North bowl"


def test_page_opens_offline_after_one_visit(page, context, site, load):
    # the page only registers its service worker on https, which the test server is not
    page.evaluate("navigator.serviceWorker.register('sw.js').then(() => navigator.serviceWorker.ready)")
    page.wait_for_function("navigator.serviceWorker.controller !== null")
    context.set_offline(True)
    fresh = context.new_page()
    # without this the browser's own HTTP cache would answer, and the test would pass with no service worker
    context.new_cdp_session(fresh).send("Network.setCacheDisabled", {"cacheDisabled": True})
    load("#ect-p", page=fresh)
    play_to_end(fresh)
    assert fresh.text_content("#bcode").startswith("ECTP")
    assert fresh.evaluate("document.fonts.check('16px \"IBM Plex Sans\"')")


def test_slope_meter_is_not_offered_without_a_touch_screen(page):
    assert page.is_hidden("#meter-start")


def test_the_whole_pit_survives_a_reload(page):
    page.fill("#h-place", "North bowl")
    page.check("#sign-cracks")
    page.click("#p-example")
    page.fill("#b-note", "north side")
    page.click("#b-add")
    line = page.text_content("#log-list code")
    page.fill("#t-d-0", "0")
    page.fill("#t-t-0", "-9")
    page.reload()
    page.wait_for_function(READY)
    assert page.input_value("#h-place") == "North bowl"
    assert page.is_checked("#sign-cracks")
    assert page.input_value("#p-b-4") == "120"
    assert page.text_content("#log-list code") == line
    assert "north side" in page.text_content("#log-list")
    assert page.input_value("#t-t-0") == "-9"


def test_an_open_tab_picks_up_the_pit_from_another_tab(load):
    old = load()
    new = load()
    new.click("#p-example")
    new.fill("#h-place", "North bowl")
    new.fill("#t-t-0", "-4")
    assert old.input_value("#p-b-4") == "120"
    assert old.input_value("#h-place") == "North bowl"
    assert old.input_value("#t-t-0") == "-4"


def test_a_tab_that_missed_the_updates_does_not_wipe_the_profile(load):
    old = load()
    # stands in for a frozen background tab: a page never gets a storage event for its own write,
    # so this tab still holds an empty profile while storage has a full one
    old.evaluate("localStorage.setItem('snow-pit-tests.profile', JSON.stringify([{b: '40', h: 'P', g: 'RG', s: ''}]))")
    old.click("#b-add")
    fresh = load()
    assert fresh.input_value("#p-b-0") == "40"
    assert fresh.locator("#log-list li").count() == 1
