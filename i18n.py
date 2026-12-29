"""Central string catalog for the board.

Rule: no user-facing identifier strings (category names, sub-categories, places, groups) are typed inline in
build.py or in the data JSON. Code refers to the constants below; data files store the message ID (the
constant's value). Text is looked up per locale, so a real translations system can replace MESSAGES later
without touching callers.
"""
DEFAULT_LOCALE = "he"

# --- message IDs (constants) -------------------------------------------------------------------
CATEGORY_KEY_GUEST_WARDROBE = "category.guest_wardrobe.key"
CATEGORY_KEY_ACCESSORIES = "category.accessories.key"
CATEGORY_KEY_LIVING_ARMCHAIRS = "category.living_armchairs.key"
SUB_ACCESSORIES_CABINETS = "sub.accessories.cabinets"
SUB_GUEST_WARDROBE_DESK = "sub.guest_wardrobe.desk"
UI_EDIT_ITEM = "ui.edit_item"
UI_SUB_LABEL = "ui.sub_label"
UI_SUB_NONE = "ui.sub_none"
UI_MOVED_TO = "ui.moved_to"
UI_OTHER_GROUP = "ui.other_group"
# name used in the page script -> message ID
UI_MOVE = {"editTitle": UI_EDIT_ITEM, "subLabel": UI_SUB_LABEL, "noSub": UI_SUB_NONE,
           "movedTo": UI_MOVED_TO, "otherGroup": UI_OTHER_GROUP}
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
CATEGORY_KEY_DANNY_CHAIR = "category.danny_chair.key"
SUB_DANNY_CHAIR_FIXED = "sub.danny_chair.fixed"
PLACE_WORK_ROOM = "place.work_room"
CATEGORY_DANNY_CHAIR_LABEL = "category.danny_chair.label"
CATEGORY_DANNY_CHAIR_DESC = "category.danny_chair.desc"
CATEGORY_DANNY_CHAIR_DETAILS = "category.danny_chair.details"
PLACE_DANNY_ROOM = "place.danny_room"
PLACE_PARENTS_CLOSET = "place.parents_closet"
CATEGORY_PANTRY_ORG_LABEL = "category.pantry_org.label"
CATEGORY_PANTRY_ORG_DESC = "category.pantry_org.desc"
EXPORT_PAGE_NAME = "ui.export_page.name"
PRICE_ON_REQUEST = "ui.price.on_request"
CATEGORY_DANNY_DESK_LABEL = "category.danny_desk.label"
CATEGORY_DANNY_DESK_DESC = "category.danny_desk.desc"

# --- catalog -----------------------------------------------------------------------------------
CATEGORY_BALCONY_TV_LABEL = "category.balcony_tv_label"
CATEGORY_BALCONY_TV_DESC = "category.balcony_tv_desc"
CATEGORY_GARDEN_HAMMOCKS_LABEL = "category.garden_hammocks_label"
CATEGORY_GARDEN_HAMMOCKS_DESC = "category.garden_hammocks_desc"
CATEGORY_PERGOLA_CHAIRS_LABEL = "category.pergola_chairs_label"
CATEGORY_PERGOLA_CHAIRS_DESC = "category.pergola_chairs_desc"
CATEGORY_DINING_CORNER_LABEL = "category.dining_corner_label"
CATEGORY_DINING_CORNER_DESC = "category.dining_corner_desc"
CATEGORY_DANNY_WARDROBE_LABEL = "category.danny_wardrobe_label"
CATEGORY_DANNY_WARDROBE_DESC = "category.danny_wardrobe_desc"
CATEGORY_ORRERY_LABEL = "category.orrery_label"
CATEGORY_ORRERY_DESC = "category.orrery_desc"
CATEGORY_DRAWER_ORGANIZERS_LABEL = "category.drawer_organizers_label"
CATEGORY_DRAWER_ORGANIZERS_DESC = "category.drawer_organizers_desc"
CATEGORY_BATH_SEATING_DESC = "category.bath_seating_desc"
CATEGORY_LIVING_TABLE_LABEL = "category.living_table_label"
CATEGORY_LIVING_TABLE_DESC = "category.living_table_desc"
CATEGORY_NIGHTSTANDS_LABEL = "category.nightstands_label"
CATEGORY_NIGHTSTANDS_DESC = "category.nightstands_desc"
CATEGORY_ACCESSORIES_LABEL = "category.accessories_label"
CATEGORY_ACCESSORIES_DESC = "category.accessories_desc"
CATEGORY_BALCONY_COVER_LABEL = "category.balcony_cover_label"
CATEGORY_BALCONY_COVER_DESC = "category.balcony_cover_desc"
CATEGORY_KITCHEN_RECYCLING_LABEL = "category.kitchen_recycling_label"
CATEGORY_KITCHEN_RECYCLING_DESC = "category.kitchen_recycling_desc"
CATEGORY_GUEST_WARDROBE_LABEL = "category.guest_wardrobe_label"
CATEGORY_GUEST_WARDROBE_DESC = "category.guest_wardrobe_desc"
CATEGORY_SNOOKER_LABEL = "category.snooker_label"
CATEGORY_SNOOKER_DESC = "category.snooker_desc"
CATEGORY_MAMAD_BLIND_LABEL = "category.mamad_blind_label"
CATEGORY_MAMAD_BLIND_DESC = "category.mamad_blind_desc"
CATEGORY_SINK_TRAP_LABEL = "category.sink_trap_label"
CATEGORY_SINK_TRAP_DESC = "category.sink_trap_desc"
CATEGORY_BRICK_WALL_LABEL = "category.brick_wall_label"
CATEGORY_BRICK_WALL_DESC = "category.brick_wall_desc"
CATEGORY_IKEA_ADDONS_LABEL = "category.ikea_addons_label"
CATEGORY_IKEA_ADDONS_DESC = "category.ikea_addons_desc"
CATEGORY_BALCONY_HEATER_LABEL = "category.balcony_heater_label"
CATEGORY_BALCONY_HEATER_DESC = "category.balcony_heater_desc"
CATEGORY_BACKYARD_POOL_LABEL = "category.backyard_pool_label"
CATEGORY_BACKYARD_POOL_DESC = "category.backyard_pool_desc"
CATEGORY_BATH_STEP_STOOLS_LABEL = "category.bath_step_stools_label"
CATEGORY_BATH_STEP_STOOLS_DESC = "category.bath_step_stools_desc"
CATEGORY_BEDSPREADS_LABEL = "category.bedspreads_label"
CATEGORY_BEDSPREADS_DESC = "category.bedspreads_desc"
CATEGORY_INTERCOM_LABEL = "category.intercom_label"
CATEGORY_INTERCOM_DESC = "category.intercom_desc"
CATEGORY_HANUKKAH_LABEL = "category.hanukkah_label"
CATEGORY_HANUKKAH_DESC = "category.hanukkah_desc"
CATEGORY_LILY_MATTRESS_LABEL = "category.lily_mattress_label"
CATEGORY_LILY_MATTRESS_DESC = "category.lily_mattress_desc"
CATEGORY_DANNY_STUDY_DESK_LABEL = "category.danny_study_desk_label"
CATEGORY_DANNY_STUDY_DESK_DESC = "category.danny_study_desk_desc"
CATEGORY_BALCONY_FURNITURE_LABEL = "category.balcony_furniture_label"
CATEGORY_BALCONY_FURNITURE_DESC = "category.balcony_furniture_desc"
CATEGORY_FOOTBALL_GOALS_LABEL = "category.football_goals_label"
CATEGORY_FOOTBALL_GOALS_DESC = "category.football_goals_desc"

MESSAGES = {
    "he": {
        CATEGORY_BALCONY_TV_LABEL: "טלוויזיה למרפסת",
        CATEGORY_BALCONY_TV_DESC: "טלוויזיה חכמה סמסונג 43״ למרפסת העליונה",
        CATEGORY_GARDEN_HAMMOCKS_LABEL: "ערסלים",
        CATEGORY_GARDEN_HAMMOCKS_DESC: "פינת ישיבה לגינה — ערסלים ומיטות רביצה",
        CATEGORY_PERGOLA_CHAIRS_LABEL: "כסאות פרגולה",
        CATEGORY_PERGOLA_CHAIRS_DESC: "כסאות לשולחן האוכל הישן שהוצא לפרגולה",
        CATEGORY_DINING_CORNER_LABEL: "פינת אוכל",
        CATEGORY_DINING_CORNER_DESC: "שולחן עגול נפתח + כיסאות",
        CATEGORY_DANNY_WARDROBE_LABEL: "ארון הזזה לדני",
        CATEGORY_DANNY_WARDROBE_DESC: "ארון הזזה עם מראה — חדר ארונות",
        CATEGORY_ORRERY_LABEL: "אורריום",
        CATEGORY_ORRERY_DESC: "דגם שמש־ארץ־ירח (אורריום / טלוריום)",
        CATEGORY_DRAWER_ORGANIZERS_LABEL: "ארגוניות מגירות",
        CATEGORY_DRAWER_ORGANIZERS_DESC: "ארגוניות למגירות — חדר רחצה הורים",
        CATEGORY_BATH_SEATING_DESC: "ספסלים, שרפרפים וסטולים לחדר רחצה — הורים וילדים",
        CATEGORY_LIVING_TABLE_LABEL: "שולחן סלון",
        CATEGORY_LIVING_TABLE_DESC: "עץ מלא, כפרי/נורדי",
        CATEGORY_NIGHTSTANDS_LABEL: "שידות צד מיטה",
        CATEGORY_NIGHTSTANDS_DESC: "שידות קטנות ליד המיטה",
        CATEGORY_ACCESSORIES_LABEL: "אקססוריז",
        CATEGORY_ACCESSORIES_DESC: "נושא כלים — לפי ייעוד וחדר",
        CATEGORY_BALCONY_COVER_LABEL: "כיסוי למרפסת",
        CATEGORY_BALCONY_COVER_DESC: "פרגולה / כיסוי למרפסת העליונה",
        CATEGORY_KITCHEN_RECYCLING_LABEL: "מחזור במטבח",
        CATEGORY_KITCHEN_RECYCLING_DESC: "נפרד מהפח הראשי",
        CATEGORY_KEY_GUEST_WARDROBE: "ארון לחדר אורחים",
        CATEGORY_KEY_ACCESSORIES: "אקססוריז",
        CATEGORY_KEY_LIVING_ARMCHAIRS: "כורסאות לסלון",
        SUB_ACCESSORIES_CABINETS: "ארוניות ומדפים",
        SUB_GUEST_WARDROBE_DESK: "שולחן כתיבה / טואלט",
        UI_EDIT_ITEM: "עריכה והעברת קטגוריה",
        UI_SUB_LABEL: "תת־קטגוריה",
        UI_SUB_NONE: "ללא",
        UI_MOVED_TO: "הועבר אל",
        UI_OTHER_GROUP: "אחר",
        CATEGORY_GUEST_WARDROBE_LABEL: "ארון לאורחים",
        CATEGORY_GUEST_WARDROBE_DESC: "ארונות וקומבינציה לחדר אורחים",
        CATEGORY_SNOOKER_LABEL: "שולחן סנוקר",
        CATEGORY_SNOOKER_DESC: "שולחן סנוקר לחצר, עם כיסוי",
        CATEGORY_MAMAD_BLIND_LABEL: "וילון לממ״ד",
        CATEGORY_MAMAD_BLIND_DESC: "וילון גלילה לממ״ד (חדר דני)",
        CATEGORY_SINK_TRAP_LABEL: "סיפון לכיור",
        CATEGORY_SINK_TRAP_DESC: "סיפון לכיור במקלחת אורחים",
        CATEGORY_BRICK_WALL_LABEL: "חיפוי לבנים",
        CATEGORY_BRICK_WALL_DESC: "חיפוי קיר לבנים (קרן סטון)",
        CATEGORY_IKEA_ADDONS_LABEL: "תוספות לאיקאה",
        CATEGORY_IKEA_ADDONS_DESC: "תוספות לריהוט איקאה שכבר יש לנו",
        CATEGORY_BALCONY_HEATER_LABEL: "תנור למרפסת",
        CATEGORY_BALCONY_HEATER_DESC: "תנור עומד למרפסת העליונה",
        CATEGORY_BACKYARD_POOL_LABEL: "בריכה לחצר",
        CATEGORY_BACKYARD_POOL_DESC: "בריכה עילית לחצר האחורית",
        CATEGORY_BATH_STEP_STOOLS_LABEL: "דרגשים",
        CATEGORY_BATH_STEP_STOOLS_DESC: "דרגשים והדומים לחדר רחצה",
        CATEGORY_BEDSPREADS_LABEL: "כיסויי מיטה",
        CATEGORY_BEDSPREADS_DESC: "כיסויי מיטה / כירבוליות",
        CATEGORY_INTERCOM_LABEL: "אינטרקום",
        CATEGORY_INTERCOM_DESC: "אינטרקום וידאו לכניסות",
        CATEGORY_HANUKKAH_LABEL: "מתנות לחנוכה",
        CATEGORY_HANUKKAH_DESC: "מתנות לחנוכה — לכל ילד",
        CATEGORY_LILY_MATTRESS_LABEL: "מזרן ללילי",
        CATEGORY_LILY_MATTRESS_DESC: "מזרנים למיטה 90×190",
        CATEGORY_DANNY_STUDY_DESK_LABEL: "שולחן לימודים",
        CATEGORY_DANNY_STUDY_DESK_DESC: "שולחן לימודים (לעתיד)",
        CATEGORY_BALCONY_FURNITURE_LABEL: "ריהוט למרפסת",
        CATEGORY_BALCONY_FURNITURE_DESC: "ריהוט למרפסת העליונה",
        CATEGORY_FOOTBALL_GOALS_LABEL: "שערי כדורגל",
        CATEGORY_FOOTBALL_GOALS_DESC: "שני שערי כדורגל לגור",
        CATEGORY_TURNTABLE_2F_LABEL: "מזנון פטיפון",
        CATEGORY_TURNTABLE_2F_DESC: "מזנון פטיפון ותקליטים · קומה 2 — עץ, 120–160 ס״מ · גובה עד ~55–60 (תחתית הטלוויזיה ב־85, שקעים עד 46) · פטיפון 60 ס״מ — אזור פתוח ≥62 · תקרה ₪2,000 כולל משלוח",
        CATEGORY_BATH_RUG_LABEL: "שטיחון אמבטיה",
        CATEGORY_BATH_RUG_DESC: "שטיחון יציאה מהאמבטיה — חדר רחצה הורים · מראה אריג עבה וטבעי · 50–90×80–160 · כביסה/לחות",
        CATEGORY_DRUM_SPEAKER_LABEL: "רמקול למגבר תופים",
        CATEGORY_DRUM_SPEAKER_DESC: "רמקול למגבר תופים — לערכת Donner DED-70 של הבן",
        CATEGORY_DANNY_CHAIR_LABEL: "כסא איפור",
        CATEGORY_KEY_DANNY_CHAIR: "כסא לדני",
        SUB_DANNY_CHAIR_FIXED: "כסא קבוע או שרפרף",
        PLACE_WORK_ROOM: "חדר עבודה",
        CATEGORY_DANNY_CHAIR_DESC: "כל הכסאות לדני, לממ״ד ולחדר עבודה — לשולחן האיפור והלימודים",
        CATEGORY_DANNY_CHAIR_DETAILS: "מיועד לשולחן בגובה 74–78 ס״מ: מושב 44–48, רוחב עד כ־62 ס״מ, ועדיף ידיות נמוכות או בלי ידיות כדי שייכנס מתחת למשטח.\nבממ״ד של דני (290×331 ס״מ) יש מעט מקום פנוי — תריס החלון נפתח פנימה והדלת סוחטת רבע עיגול, אז לא מציבים שם.\nאפשרות נוספת: חדר ארונות הורים, אם יהיה שם שולחן איפור.",
        PLACE_DANNY_ROOM: "חדר ילדים — דני",
        PLACE_PARENTS_CLOSET: "חדר ארונות הורים",
        CATEGORY_PANTRY_ORG_LABEL: "ארגון מגירות המטבח",
        CATEGORY_PANTRY_ORG_DESC: "ארגון מגירות המטבח (מזווה · אפייה · צלחות)",
        CATEGORY_DANNY_DESK_LABEL: "שולחן איפור",
        EXPORT_PAGE_NAME: "ייצוא / סיכום",
        PRICE_ON_REQUEST: "מחיר בפנייה",
        CATEGORY_DANNY_DESK_DESC: "שולחן לדני — כתיבה ואיפור (שולחן + מראה)",
        GROUP_BATHROOM: "אמבטיה",
        PLACE_MASTER_BATH: "חדר רחצה הורים",
        PLACE_KIDS_BATH: "חדר רחצה ילדים",
        CATEGORY_BATH_SEATING_LABEL: "ספסלי רחצה",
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
