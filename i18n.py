"""Central string catalog for the board.

Rule: no user-facing identifier strings (category names, sub-categories, places, groups) are typed inline in
build.py or in the data JSON. Code refers to the constants below; data files store the message ID (the
constant's value). Text is looked up per locale, so a real translations system can replace MESSAGES later
without touching callers.
"""
DEFAULT_LOCALE = "he"

# --- message IDs (constants) -------------------------------------------------------------------
GROUP_BATHROOM = "group.bathroom"
PLACE_MASTER_BATH = "place.master_bath"

CATEGORY_BATH_SIDE_STOOL = "category.bath_side_stool"
CATEGORY_BATH_SIDE_STOOL_LABEL = "category.bath_side_stool.label"
SUB_BATH_SIDE_STOOL_BUDGET = "sub.bath_side_stool.budget"
SUB_BATH_SIDE_STOOL_MIDDLE = "sub.bath_side_stool.middle"
SUB_BATH_SIDE_STOOL_PREMIUM = "sub.bath_side_stool.premium"
LOCATION_NOTE_BATH_SIDE_STOOL = "location_note.bath_side_stool"
LOCATION_NOTE_BATH_SIDE_STOOL_SHORT = "location_note.bath_side_stool.short"

# --- catalog -----------------------------------------------------------------------------------
MESSAGES = {
    "he": {
        GROUP_BATHROOM: "אמבטיה",
        PLACE_MASTER_BATH: "חדר רחצה הורים",
        CATEGORY_BATH_SIDE_STOOL: "שרפרף צד ליד האמבטיה",
        CATEGORY_BATH_SIDE_STOOL_LABEL: "שרפרף צד ליד האמבטיה (נר, מלח וספר)",
        SUB_BATH_SIDE_STOOL_BUDGET: "זולים — עד ~₪400",
        SUB_BATH_SIDE_STOOL_MIDDLE: "באמצע — ₪400–500",
        SUB_BATH_SIDE_STOOL_PREMIUM: "יקרים יותר — ₪500 ומעלה",
        LOCATION_NOTE_BATH_SIDE_STOOL: (
            "חדר רחצה הורים — ליד האמבטיה החופשית · מידות החדר והמרווח ליד האמבטיה לא מופיעים בתוכניות "
            "(ידוע רק: אמבטיה MTI 406 בגודל 158/72/64 לפי ספר הבית, וקיר פנוי של ~96 ס״מ מקצה האמבטיה "
            "עד המשקוף) — ההנחה: משטח עד ~40 ס״מ"
        ),
        LOCATION_NOTE_BATH_SIDE_STOOL_SHORT: (
            "חדר רחצה הורים — ליד האמבטיה החופשית · מידות המרווח ליד האמבטיה לא מופיעות בתוכניות — "
            "ההנחה: משטח עד ~40 ס״מ"
        ),
    },
}


def t(key, locale=DEFAULT_LOCALE):
    """Look up a message ID. Unknown ID -> KeyError (typos must fail loudly)."""
    return MESSAGES[locale][key]


def resolve(value, locale=DEFAULT_LOCALE):
    """For data loaded from JSON: translate the value if it is a message ID, else return it unchanged
    (older data files still hold literal Hebrew)."""
    return MESSAGES[locale].get(value, value) if isinstance(value, str) else value
