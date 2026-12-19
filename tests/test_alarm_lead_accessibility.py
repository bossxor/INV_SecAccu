"""Check apktool sources for an actionable accessible alarm slider (stdlib only)."""
from pathlib import Path
import xml.etree.ElementTree as ET


ROOT = Path(__file__).resolve().parents[1]
ANDROID = "{http://schemas.android.com/apk/res/android}"


def main():
    layout = ET.parse(ROOT / "res/layout/activity_main.xml").getroot()
    resources = ET.parse(ROOT / "res/values/strings.xml").getroot()
    slider = next(node for node in layout.iter() if node.get(ANDROID + "id") == "@id/alarmLeadSlider")
    name = slider.get(ANDROID + "contentDescription")
    assert name and name.startswith("@string/"), "Material's virtual slider thumb needs a localized control name"
    control = resources.find(f"./string[@name='{name.split('/', 1)[1]}']")
    assert control is not None and control.text.strip() == "알람 시작 시점 (몇 초 전)"
    label = next(node for node in layout.iter() if node.get(ANDROID + "id") == "@id/alarmLeadLabel")
    assert label.get(ANDROID + "text") == "@string/alarm_lead_label", "retain the visible value"
    assert [float(slider.get(ANDROID + attr)) for attr in ("valueFrom", "valueTo", "stepSize")] == [1, 30, 1]
    print("PASS alarm slider control name, visible value, and range")


if __name__ == "__main__":
    main()
