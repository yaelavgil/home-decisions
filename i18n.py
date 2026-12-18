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
PLACE_KIDS_BATH = "place.kids_bath"

# 18.12.2026: one merged bathroom-seating category (benches + stools + side stools), split by room
CATEGORY_BATH_SEATING_LABEL = "category.bath_seating.label"
SUB_BATH_SEATING_PARENTS = "sub.bath_seating.parents"
SUB_BATH_SEATING_KIDS = "sub.bath_seating.kids"
SUB_BATH_SEATING_BOTH = "sub.bath_seating.both"

CATEGORY_BATH_SIDE_STOOL = "category.bath_side_stool"
CATEGORY_BATH_SIDE_STOOL_LABEL = "category.bath_side_stool.label"
SUB_BATH_SIDE_STOOL_BUDGET = "sub.bath_side_stool.budget"
SUB_BATH_SIDE_STOOL_MIDDLE = "sub.bath_side_stool.middle"
SUB_BATH_SIDE_STOOL_PREMIUM = "sub.bath_side_stool.premium"
LOCATION_NOTE_BATH_SIDE_STOOL = "location_note.bath_side_stool"
LOCATION_NOTE_BATH_SIDE_STOOL_SHORT = "location_note.bath_side_stool.short"

CATEGORY_TURNTABLE_2F_LABEL = "category.turntable_2f.label"
CATEGORY_TURNTABLE_2F_DESC = "category.turntable_2f.desc"
CATEGORY_BATH_RUG_LABEL = "category.bath_rug.label"
CATEGORY_BATH_RUG_DESC = "category.bath_rug.desc"
CATEGORY_DRUM_SPEAKER_LABEL = "category.drum_speaker.label"
CATEGORY_DRUM_SPEAKER_DESC = "category.drum_speaker.desc"
CATEGORY_DANNY_CHAIR_LABEL = "category.danny_chair.label"
CATEGORY_DANNY_CHAIR_DESC = "category.danny_chair.desc"
CATEGORY_DANNY_CHAIR_DETAILS = "category.danny_chair.details"
PLACE_DANNY_ROOM = "place.danny_room"
PLACE_PARENTS_CLOSET = "place.parents_closet"
CATEGORY_PANTRY_ORG_LABEL = "category.pantry_org.label"
CATEGORY_PANTRY_ORG_DESC = "category.pantry_org.desc"
EXPORT_PAGE_NAME = "ui.export_page.name"
CATEGORY_DANNY_DESK_LABEL = "category.danny_desk.label"
CATEGORY_DANNY_DESK_DESC = "category.danny_desk.desc"

# --- catalog -----------------------------------------------------------------------------------
MESSAGES = {
    "he": {
        CATEGORY_TURNTABLE_2F_LABEL: "מזנון פטיפון · קומה 2",
        CATEGORY_TURNTABLE_2F_DESC: "מזנון פטיפון ותקליטים · קומה 2 — עץ, 120–160 ס״מ · גובה עד ~55–60 (תחתית הטלוויזיה ב־85, שקעים עד 46) · פטיפון 60 ס״מ — אזור פתוח ≥62 · תקרה ₪2,000 כולל משלוח",
        CATEGORY_BATH_RUG_LABEL: "שטיחון יציאה מהאמבטיה",
        CATEGORY_BATH_RUG_DESC: "שטיחון יציאה מהאמבטיה — חדר רחצה הורים · מראה אריג עבה וטבעי · 50–90×80–160 · כביסה/לחות",
        CATEGORY_DRUM_SPEAKER_LABEL: "רמקול למגבר תופים",
        CATEGORY_DRUM_SPEAKER_DESC: "רמקול למגבר תופים — לערכת Donner DED-70 של הבן",
        CATEGORY_DANNY_CHAIR_LABEL: "כסא איפור",
        CATEGORY_DANNY_CHAIR_DESC: "כיסא נוח ומעוצב לשולחן האיפור והלימודים של דני — וגם לישיבה בממ״ד",
        CATEGORY_DANNY_CHAIR_DETAILS: "מיועד לשולחן בגובה 74–78 ס״מ: מושב 44–48, רוחב עד כ־62 ס״מ, ועדיף ידיות נמוכות או בלי ידיות כדי שייכנס מתחת למשטח.\nבממ״ד של דני (290×331 ס״מ) יש מעט מקום פנוי — תריס החלון נפתח פנימה והדלת סוחטת רבע עיגול, אז לא מציבים שם.\nאפשרות נוספת: חדר ארונות הורים, אם יהיה שם שולחן איפור.",
        PLACE_DANNY_ROOM: "חדר ילדים — דני",
        PLACE_PARENTS_CLOSET: "חדר ארונות הורים",
        CATEGORY_PANTRY_ORG_LABEL: "ארגון מגירות המטבח",
        CATEGORY_PANTRY_ORG_DESC: "ארגון מגירות המטבח (מזווה · אפייה · צלחות)",
        CATEGORY_DANNY_DESK_LABEL: "שולחן כתיבה ואיפור לדני",
        EXPORT_PAGE_NAME: "ייצוא / סיכום",
        CATEGORY_DANNY_DESK_DESC: "שולחן לדני — כתיבה ואיפור (שולחן + מראה)",
        GROUP_BATHROOM: "אמבטיה",
        PLACE_MASTER_BATH: "חדר רחצה הורים",
        PLACE_KIDS_BATH: "חדר רחצה ילדים",
        CATEGORY_BATH_SEATING_LABEL: "ספסלים, שרפרפים וסטולים לחדר רחצה",
        SUB_BATH_SEATING_PARENTS: "חדר רחצה הורים",
        SUB_BATH_SEATING_KIDS: "חדר רחצה ילדים",
        SUB_BATH_SEATING_BOTH: "מתאים לשניהם — הורים או ילדים",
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
