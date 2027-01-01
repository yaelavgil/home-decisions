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

# 29.12.2026: decision view (decide_view.js)
UI_DV_LIST = "ui.dv.list"
UI_DV_CARDS = "ui.dv.cards"
UI_DV_SORT_BY = "ui.dv.sortBy"
UI_DV_BY_PLACE = "ui.dv.byPlace"
UI_DV_BY_SUB = "ui.dv.bySub"
UI_DV_BY_PRICE = "ui.dv.byPrice"
UI_DV_BY_STORE = "ui.dv.byStore"
UI_DV_BY_STARS = "ui.dv.byStars"
UI_DV_BY_STATUS = "ui.dv.byStatus"
UI_DV_BY_ORDER = "ui.dv.byOrder"
UI_DV_BY_STOCK = "ui.dv.byStock"
UI_DV_BY_ADDED = "ui.dv.byAdded"
UI_DV_BY_SCORE = "ui.dv.byScore"
UI_DV_NO_PLACE = "ui.dv.noPlace"
UI_DV_NO_SUB = "ui.dv.noSub"
UI_DV_NO_STORE = "ui.dv.noStore"
UI_DV_FILTERS = "ui.dv.filters"
UI_DV_NO_STARS = "ui.dv.noStars"
UI_DV_NO_PRICE = "ui.dv.noPrice"
UI_DV_NO_PRICE_CARD = "ui.dv.noPriceCard"
UI_DV_PRICE_LOW = "ui.dv.priceLow"
UI_DV_PRICE_MID = "ui.dv.priceMid"
UI_DV_PRICE_HIGH = "ui.dv.priceHigh"
UI_DV_G_BUY = "ui.dv.gBuy"
UI_DV_G_MAYBE = "ui.dv.gMaybe"
UI_DV_G_NO = "ui.dv.gNo"
UI_DV_G_UNDECIDED = "ui.dv.gUndecided"
UI_DV_ST_CHOSEN = "ui.dv.stChosen"
UI_DV_ST_DISCUSS = "ui.dv.stDiscuss"
UI_DV_ST_ORDERED = "ui.dv.stOrdered"
UI_DV_ST_REJECTED = "ui.dv.stRejected"
UI_DV_IN_STOCK = "ui.dv.inStock"
UI_DV_OUT_STOCK = "ui.dv.outStock"
UI_DV_WEEK = "ui.dv.week"
UI_DV_MONTH = "ui.dv.month"
UI_DV_OLDER = "ui.dv.older"
UI_DV_BUY = "ui.dv.buy"
UI_DV_MAYBE = "ui.dv.maybe"
UI_DV_NO = "ui.dv.no"
UI_DV_ROOMS = "ui.dv.rooms"
UI_DV_KIND = "ui.dv.kind"
UI_DV_ADD_ROOM = "ui.dv.addRoom"
UI_DV_ADD_KIND = "ui.dv.addKind"
UI_DV_MORE = "ui.dv.more"
UI_DV_PICK_KIND = "ui.dv.pickKind"
UI_DV_NEW_KIND = "ui.dv.newKind"
UI_DV_NEW_KIND_ASK = "ui.dv.newKindAsk"
UI_DV_WHO = "ui.dv.who"
UI_DV_AVG = "ui.dv.avg"
UI_DV_NO_RATING = "ui.dv.noRating"
UI_DV_PRODUCT_PAGE = "ui.dv.productPage"
UI_DV_DETAILS = "ui.dv.details"
UI_DV_ADD_NOTE = "ui.dv.addNote"
UI_DV_EDIT_NOTE = "ui.dv.editNote"
UI_DV_NOTE_PH = "ui.dv.notePh"
UI_DV_DRAG = "ui.dv.drag"
UI_DV_HIDE = "ui.dv.hide"
UI_DV_BUY_AT = "ui.dv.buyAt"
UI_DV_MARKING_AS = "ui.dv.markingAs"
UI_DV_CHANGE_NAME = "ui.dv.changeName"
UI_DV_IDENTIFY = "ui.dv.identify"
UI_DV_COUNT = "ui.dv.count"
UI_DV_OPINIONS = "ui.dv.opinions"
UI_DV_SHOW = "ui.dv.show"
UI_DV_ALL = "ui.dv.all"
UI_DV_ONLY_BUY = "ui.dv.onlyBuy"
UI_DV_ONLY_MAYBE = "ui.dv.onlyMaybe"
UI_DV_OPINION_OF = "ui.dv.opinionOf"
UI_DV_MINE = "ui.dv.mine"
UI_DV_EVERYONE = "ui.dv.everyone"
UI_DV_N_ITEMS = "ui.dv.nItems"
UI_DV_ONE_ITEM = "ui.dv.oneItem"
UI_DV_EMPTY_FILTER = "ui.dv.emptyFilter"
UI_DV_EMPTY = "ui.dv.empty"
UI_DV_MASKED_N = "ui.dv.maskedN"
UI_DV_SHOW_ALL = "ui.dv.showAll"
UI_DV_HIDDEN_N = "ui.dv.hiddenN"
UI_DV_HIDDEN_ONE = "ui.dv.hiddenOne"
UI_DV_RESTORE = "ui.dv.restore"
UI_DV_DROP_ROOM = "ui.dv.dropRoom"
UI_DV_DROP_KIND = "ui.dv.dropKind"
UI_DV_DROP_OUT = "ui.dv.dropOut"
UI_DV_SAVED = "ui.dv.saved"
# name used in the page script -> message ID
UI_DV_SEND = "ui.dv.send"
UI_DV_IMAGE = "ui.dv.image"
UI_DV_PDF = "ui.dv.pdf"
UI_DV_PREPARING = "ui.dv.preparing"
UI_DV_SHARE = "ui.dv.share"
UI_DV_DOWNLOAD = "ui.dv.download"
UI_DV_COPY = "ui.dv.copy"
UI_DV_COPIED = "ui.dv.copied"
UI_DV_SEND_TITLE = "ui.dv.sendTitle"
UI_DV_SEND_NOTE = "ui.dv.sendNote"
UI_DV_SEND_FAIL = "ui.dv.sendFail"
UI_DV_SORTED_BY = "ui.dv.sortedBy"
UI_DV_TO_BOARD = "ui.dv.toBoard"
UI_DV_LIST_MISSING = "ui.dv.listMissing"
UI_DV_NO_IMAGES = "ui.dv.noImages"
UI_DV_OUT_TITLE = "ui.dv.outTitle"
UI_DV_PAGES = "ui.dv.pages"
UI_DV_OUT_FAIL = "ui.dv.outFail"
CATEGORY_PRAGUE_LABEL = "category.prague.label"
CATEGORY_PRAGUE_DESC = "category.prague.desc"
UI_ABROAD_GROUP = "ui.group.abroad"
PRAGUE_SORT_WHO = "prague.sort.who"
CATEGORY_CRAFT_LABEL = "category.craft.label"
CATEGORY_CRAFT_DESC = "category.craft.desc"
PRAGUE_SUB_ME = "prague.sub.me"
PRAGUE_SUB_SOCKS = "prague.sub.socks"
PRAGUE_SUB_LILI = "prague.sub.lili"
PRAGUE_SUB_GUR = "prague.sub.gur"
PRAGUE_SUB_DANNY = "prague.sub.danny"
PRAGUE_SUB_HOME = "prague.sub.home"
UI_ADD_BY_LINK = "ui.add.byLink"
UI_ADD_PENDING_NAME = "ui.add.pendingName"
UI_ADD_PENDING_TAG = "ui.add.pendingTag"
UI_ADD_LINK_ENOUGH = "ui.add.linkEnough"
UI_ADD_DUP_LINK = "ui.add.dupLink"
UI_ADD_OTHER_CURRENCY = "ui.add.otherCurrency"
UI_ADD = {"dupLink": UI_ADD_DUP_LINK, "addByLink": UI_ADD_BY_LINK, "pendingName": UI_ADD_PENDING_NAME, "pendingTag": UI_ADD_PENDING_TAG, "linkEnough": UI_ADD_LINK_ENOUGH, "otherCurrency": UI_ADD_OTHER_CURRENCY}

FT_ORDER_BY = "extra.orderBy"
FT_FROM_CATEGORY = "extra.fromCategory"
FT_ORDER_BY_LATE = "extra.orderBy.late"
FT_ORDER_BY_TODAY = "extra.orderBy.today"
FT_ORDER_BY_ON = "extra.orderBy.on"
FT_NO_DATE = "extra.noDate"
FT_CAT_DEFAULT = "extra.categoryDefault"
UI_EXTRAS = {"orderBy": FT_ORDER_BY, "fromCategory": FT_FROM_CATEGORY, "orderByLate": FT_ORDER_BY_LATE, "orderByToday": FT_ORDER_BY_TODAY, "orderByOn": FT_ORDER_BY_ON, "noDate": FT_NO_DATE, "catDefault": FT_CAT_DEFAULT}

UI_DV = {"maskedN": UI_DV_MASKED_N, "showAll": UI_DV_SHOW_ALL, "filters": UI_DV_FILTERS, "send": UI_DV_SEND, "image": UI_DV_IMAGE, "pdf": UI_DV_PDF, "preparing": UI_DV_PREPARING, "share": UI_DV_SHARE, "download": UI_DV_DOWNLOAD, "copy": UI_DV_COPY, "copied": UI_DV_COPIED, "sendTitle": UI_DV_SEND_TITLE, "sendNote": UI_DV_SEND_NOTE, "sendFail": UI_DV_SEND_FAIL, "sortedBy": UI_DV_SORTED_BY, "toBoard": UI_DV_TO_BOARD, "listMissing": UI_DV_LIST_MISSING, "noImages": UI_DV_NO_IMAGES, "outTitle": UI_DV_OUT_TITLE, "pages": UI_DV_PAGES, "outFail": UI_DV_OUT_FAIL, "list": UI_DV_LIST, "cards": UI_DV_CARDS, "sortBy": UI_DV_SORT_BY, "byPlace": UI_DV_BY_PLACE, "bySub": UI_DV_BY_SUB, "byPrice": UI_DV_BY_PRICE, "byStore": UI_DV_BY_STORE, "byStars": UI_DV_BY_STARS, "byStatus": UI_DV_BY_STATUS, "byOrder": UI_DV_BY_ORDER, "byStock": UI_DV_BY_STOCK, "byAdded": UI_DV_BY_ADDED, "byScore": UI_DV_BY_SCORE, "noPlace": UI_DV_NO_PLACE, "noSub": UI_DV_NO_SUB, "noStore": UI_DV_NO_STORE, "noStars": UI_DV_NO_STARS, "noPrice": UI_DV_NO_PRICE, "noPriceCard": UI_DV_NO_PRICE_CARD, "priceLow": UI_DV_PRICE_LOW, "priceMid": UI_DV_PRICE_MID, "priceHigh": UI_DV_PRICE_HIGH, "gBuy": UI_DV_G_BUY, "gMaybe": UI_DV_G_MAYBE, "gNo": UI_DV_G_NO, "gUndecided": UI_DV_G_UNDECIDED, "stChosen": UI_DV_ST_CHOSEN, "stDiscuss": UI_DV_ST_DISCUSS, "stOrdered": UI_DV_ST_ORDERED, "stRejected": UI_DV_ST_REJECTED, "inStock": UI_DV_IN_STOCK, "outStock": UI_DV_OUT_STOCK, "week": UI_DV_WEEK, "month": UI_DV_MONTH, "older": UI_DV_OLDER, "buy": UI_DV_BUY, "maybe": UI_DV_MAYBE, "no": UI_DV_NO, "rooms": UI_DV_ROOMS, "kind": UI_DV_KIND, "addRoom": UI_DV_ADD_ROOM, "addKind": UI_DV_ADD_KIND, "more": UI_DV_MORE, "pickKind": UI_DV_PICK_KIND, "newKind": UI_DV_NEW_KIND, "newKindAsk": UI_DV_NEW_KIND_ASK, "who": UI_DV_WHO, "avg": UI_DV_AVG, "noRating": UI_DV_NO_RATING, "productPage": UI_DV_PRODUCT_PAGE, "details": UI_DV_DETAILS, "addNote": UI_DV_ADD_NOTE, "editNote": UI_DV_EDIT_NOTE, "notePh": UI_DV_NOTE_PH, "drag": UI_DV_DRAG, "hide": UI_DV_HIDE, "buyAt": UI_DV_BUY_AT, "markingAs": UI_DV_MARKING_AS, "changeName": UI_DV_CHANGE_NAME, "identify": UI_DV_IDENTIFY, "count": UI_DV_COUNT, "opinions": UI_DV_OPINIONS, "show": UI_DV_SHOW, "all": UI_DV_ALL, "onlyBuy": UI_DV_ONLY_BUY, "onlyMaybe": UI_DV_ONLY_MAYBE, "opinionOf": UI_DV_OPINION_OF, "mine": UI_DV_MINE, "everyone": UI_DV_EVERYONE, "nItems": UI_DV_N_ITEMS, "oneItem": UI_DV_ONE_ITEM, "emptyFilter": UI_DV_EMPTY_FILTER, "empty": UI_DV_EMPTY, "hiddenN": UI_DV_HIDDEN_N, "hiddenOne": UI_DV_HIDDEN_ONE, "restore": UI_DV_RESTORE, "dropRoom": UI_DV_DROP_ROOM, "dropKind": UI_DV_DROP_KIND, "dropOut": UI_DV_DROP_OUT, "saved": UI_DV_SAVED}

# 29.12.2026: category header actions (cat_actions.js)
UI_CAT_ST_OPEN = "ui.cat.stOpen"
UI_CAT_ST_PICK = "ui.cat.stPick"
UI_CAT_ST_DONE = "ui.cat.stDone"
UI_CAT_ST_PARKED = "ui.cat.stParked"
UI_CAT_MENU = "ui.cat.menu"
UI_CAT_MENU_TITLE = "ui.cat.menuTitle"
UI_CAT_FIND = "ui.cat.find"
UI_CAT_REFRESH = "ui.cat.refresh"
UI_CAT_REFRESH_SHORT = "ui.cat.refreshShort"
UI_CAT_REFRESH_TITLE = "ui.cat.refreshTitle"
UI_CAT_SHARE = "ui.cat.share"
UI_CAT_SEC_ORGANIZE = "ui.cat.secOrganize"
UI_CAT_SEC_CLOSE = "ui.cat.secClose"
UI_CAT_QUICK = "ui.cat.quick"
UI_CAT_QUICK_ON = "ui.cat.quickOn"
UI_CAT_SUBS = "ui.cat.subs"
UI_CAT_SUBS_ADD = "ui.cat.subsAdd"
UI_CAT_FEAT_ASSIGN = "ui.cat.featAssign"
UI_CAT_FEAT_MGR = "ui.cat.featMgr"
UI_CAT_FEAT_ADD = "ui.cat.featAdd"
UI_CAT_DOCS = "ui.cat.docs"
UI_CAT_PLANS = "ui.cat.plans"
UI_CAT_SETTINGS = "ui.cat.settings"
UI_CAT_REORG = "ui.cat.reorg"
UI_CAT_MARK_DONE = "ui.cat.markDone"
UI_CAT_REOPEN = "ui.cat.reopen"
UI_CAT_PARK = "ui.cat.park"
UI_CAT_UNPARK = "ui.cat.unpark"
UI_CAT_ARCHIVE = "ui.cat.archive"
UI_CAT_DEL = "ui.cat.del"
UI_CAT_TO_CHECK = "ui.cat.toCheck"
UI_CAT_CHECKED_AT = "ui.cat.checkedAt"
UI_CAT_CLOSE = "ui.cat.close"
UI_CAT_CANCEL = "ui.cat.cancel"
UI_CAT_REFRESH_SENT = "ui.cat.refreshSent"
UI_CAT_REFRESH_PENDING = "ui.cat.refreshPending"
UI_CAT_REFRESH_RUNNING = "ui.cat.refreshRunning"
UI_CAT_GOAL = "ui.cat.goal"
UI_CAT_N_ORDERED = "ui.cat.nOrdered"
UI_CAT_N_TO_ORDER = "ui.cat.nToOrder"
UI_CAT_N_REJECTED = "ui.cat.nRejected"
UI_CAT_DROP = "ui.cat.drop"
UI_CAT_COUPON = "ui.cat.coupon"
UI_CAT_MANY_CHOSEN = "ui.cat.manyChosen"
UI_CAT_FIND_TITLE = "ui.cat.findTitle"
UI_CAT_WHAT = "ui.cat.what"
UI_CAT_WHAT_PH = "ui.cat.whatPh"
UI_CAT_MIN = "ui.cat.min"
UI_CAT_MAX = "ui.cat.max"
UI_CAT_COUNT = "ui.cat.count"
UI_CAT_STORES = "ui.cat.stores"
UI_CAT_STORES_PH = "ui.cat.storesPh"
UI_CAT_AVOID = "ui.cat.avoid"
UI_CAT_REVIEWS = "ui.cat.reviews"
UI_CAT_FIND_NOTE = "ui.cat.findNote"
UI_CAT_SEND = "ui.cat.send"
UI_CAT_HAVE_LINK = "ui.cat.haveLink"
UI_CAT_SUGG_READY = "ui.cat.suggReady"
UI_CAT_FIND_PENDING = "ui.cat.findPending"
# name used in the page script -> message ID
UI_CAT_MULTI = "ui.cat.multi"
UI_CAT_BULK_PLACE = "ui.cat.bulkPlace"
UI_CAT_PLACES_MGR = "ui.cat.placesMgr"
UI_CAT_WHO = "ui.cat.who"
UI_CAT_CLEAN = "ui.cat.clean"
UI_CAT_CURATE = "ui.cat.curate"
UI_CAT_EXPORT = "ui.cat.export"
UI_CAT = {"who": UI_CAT_WHO, "clean": UI_CAT_CLEAN, "curate": UI_CAT_CURATE, "export": UI_CAT_EXPORT, "multi": UI_CAT_MULTI, "bulkPlace": UI_CAT_BULK_PLACE, "placesMgr": UI_CAT_PLACES_MGR, "stOpen": UI_CAT_ST_OPEN, "stPick": UI_CAT_ST_PICK, "stDone": UI_CAT_ST_DONE, "stParked": UI_CAT_ST_PARKED, "menu": UI_CAT_MENU, "menuTitle": UI_CAT_MENU_TITLE, "find": UI_CAT_FIND, "refresh": UI_CAT_REFRESH, "refreshShort": UI_CAT_REFRESH_SHORT, "refreshTitle": UI_CAT_REFRESH_TITLE, "share": UI_CAT_SHARE, "secOrganize": UI_CAT_SEC_ORGANIZE, "secClose": UI_CAT_SEC_CLOSE, "quick": UI_CAT_QUICK, "quickOn": UI_CAT_QUICK_ON, "subs": UI_CAT_SUBS, "subsAdd": UI_CAT_SUBS_ADD, "featAssign": UI_CAT_FEAT_ASSIGN, "featMgr": UI_CAT_FEAT_MGR, "featAdd": UI_CAT_FEAT_ADD, "docs": UI_CAT_DOCS, "plans": UI_CAT_PLANS, "settings": UI_CAT_SETTINGS, "reorg": UI_CAT_REORG, "markDone": UI_CAT_MARK_DONE, "reopen": UI_CAT_REOPEN, "park": UI_CAT_PARK, "unpark": UI_CAT_UNPARK, "archive": UI_CAT_ARCHIVE, "del": UI_CAT_DEL, "toCheck": UI_CAT_TO_CHECK, "checkedAt": UI_CAT_CHECKED_AT, "close": UI_CAT_CLOSE, "cancel": UI_CAT_CANCEL, "refreshSent": UI_CAT_REFRESH_SENT, "refreshPending": UI_CAT_REFRESH_PENDING, "refreshRunning": UI_CAT_REFRESH_RUNNING, "goal": UI_CAT_GOAL, "nOrdered": UI_CAT_N_ORDERED, "nToOrder": UI_CAT_N_TO_ORDER, "nRejected": UI_CAT_N_REJECTED, "drop": UI_CAT_DROP, "coupon": UI_CAT_COUPON, "manyChosen": UI_CAT_MANY_CHOSEN, "findTitle": UI_CAT_FIND_TITLE, "what": UI_CAT_WHAT, "whatPh": UI_CAT_WHAT_PH, "min": UI_CAT_MIN, "max": UI_CAT_MAX, "count": UI_CAT_COUNT, "stores": UI_CAT_STORES, "storesPh": UI_CAT_STORES_PH, "avoid": UI_CAT_AVOID, "reviews": UI_CAT_REVIEWS, "findNote": UI_CAT_FIND_NOTE, "send": UI_CAT_SEND, "haveLink": UI_CAT_HAVE_LINK, "suggReady": UI_CAT_SUGG_READY, "findPending": UI_CAT_FIND_PENDING}

RB_BUY = "brand.cap.buy"
RB_MAYBE = "brand.cap.maybe"
RB_NO = "brand.cap.no"
RB_NEWITEM = "brand.cap.newItem"
RB_ORDERED = "brand.cap.ordered"
RB_ARRIVED = "brand.cap.arrived"
RB_TRACKING = "brand.cap.tracking"
RB_BUDGET = "brand.cap.budget"
RB_COMPARE = "brand.cap.compare"
RB_SALE = "brand.cap.sale"
RB_EMPTY = "brand.cap.empty"
RB_LOVE = "brand.cap.love"
RB_DEADLINE = "brand.cap.deadline"
RB_LOADING = "brand.cap.loading"
RB_SEARCH = "brand.cap.search"
RB_APP_NAME = "brand.appName"
RB_APP_TAGLINE = "brand.appTagline"
TRI_NAME = "triage.name"
TRI_HINT = "triage.hint"
TRI_DONE = "triage.done"
UI_BRAND = {"buy": RB_BUY, "maybe": RB_MAYBE, "no": RB_NO, "newItem": RB_NEWITEM, "ordered": RB_ORDERED, "arrived": RB_ARRIVED, "tracking": RB_TRACKING, "budget": RB_BUDGET, "compare": RB_COMPARE, "sale": RB_SALE, "empty": RB_EMPTY, "love": RB_LOVE, "deadline": RB_DEADLINE, "loading": RB_LOADING, "search": RB_SEARCH}

MESSAGES = {
    "he": {
        UI_DV_SEND: '📤 שליחה',
        UI_DV_IMAGE: '🖼 תמונה',
        UI_DV_PDF: '📄 PDF',
        UI_DV_PREPARING: 'מכינה…',
        UI_DV_SHARE: '📤 לשתף',
        UI_DV_DOWNLOAD: '⬇ להוריד',
        UI_DV_COPY: 'להעתיק קישור',
        UI_DV_COPIED: '✓ הקישור הועתק',
        UI_DV_SEND_TITLE: 'שליחת הרשימה',
        UI_DV_SEND_NOTE: 'הקישור פותח בדיוק את הרשימה הזאת, לפי אותו סדר.',
        UI_DV_SEND_FAIL: 'לא הצלחתי לשמור את הרשימה. נסי שוב.',
        UI_DV_SORTED_BY: 'מסודר לפי {s}',
        UI_DV_TO_BOARD: 'לכל הלוח',
        UI_DV_LIST_MISSING: 'הרשימה לא נמצאה',
        UI_DV_NO_IMAGES: '{n} תמונות מאתרים חיצוניים לא נכנסו לקובץ',
        UI_DV_OUT_TITLE: 'הקובץ מוכן',
        UI_DV_PAGES: '{n} עמודים',
        UI_DV_OUT_FAIL: 'לא הצלחתי להכין את הקובץ',
        UI_CAT_MULTI: 'בחירה מרובה',
        UI_CAT_BULK_PLACE: '📍 שיוך מרוכז למקומות',
        UI_CAT_PLACES_MGR: '✎ ניהול מקומות',
        UI_CAT_WHO: "סינון לפי מי בחר ולפי סטטוס",
        UI_CAT_CLEAN: "ניקוי: הסתרה או מחיקה של כמה פריטים",
        UI_CAT_CURATE: "בחירה ודירוג בכוכבים",
        UI_CAT_EXPORT: "ייצוא / סיכום",
        UI_CAT_ST_OPEN: 'עוד לא בחרנו',
        UI_CAT_ST_PICK: 'נבחר, צריך להזמין',
        UI_CAT_ST_DONE: 'נקנה',
        UI_CAT_ST_PARKED: 'לא להזמנה',
        UI_CAT_MENU: '⋯ פעולות',
        UI_CAT_MENU_TITLE: 'פעולות בקטגוריה',
        UI_CAT_FIND: '🔎 למצוא פריטים נוספים',
        UI_CAT_REFRESH: '🔄 רענון מחירים ומלאי',
        UI_CAT_REFRESH_SHORT: '🔄 רענון',
        UI_CAT_REFRESH_TITLE: 'מחירים, מלאי, קישורים שבורים, ירידות מחיר וקופונים',
        UI_CAT_SHARE: '🔗 שיתוף הקטגוריה',
        UI_CAT_SEC_ORGANIZE: 'סידור',
        UI_CAT_SEC_CLOSE: 'סגירה',
        UI_CAT_QUICK: '⚡ שיוך מהיר למקומות',
        UI_CAT_QUICK_ON: '✓ שיוך מהיר למקומות (פעיל)',
        UI_CAT_SUBS: '✎ ניהול תתי־קטגוריות',
        UI_CAT_SUBS_ADD: '＋ הוספת תת־קטגוריה',
        UI_CAT_FEAT_ASSIGN: '🏷 שיוך מהיר של פיצ׳רים',
        UI_CAT_FEAT_MGR: '⚙ ניהול פיצ׳רים',
        UI_CAT_FEAT_ADD: '＋ פיצ׳רים / לייבלים',
        UI_CAT_DOCS: '📎 מסמכי הקטגוריה',
        UI_CAT_PLANS: '🗺 תוכניות / תמונות',
        UI_CAT_SETTINGS: '⚙ הגדרות הקטגוריה',
        UI_CAT_REORG: '🧩 איחוד / פיצול קטגוריות',
        UI_CAT_MARK_DONE: '✅ סיימתי, הקטגוריה הוזמנה',
        UI_CAT_REOPEN: '↩ להחזיר להחלטה',
        UI_CAT_PARK: '⏸ לא רלוונטית להזמנה',
        UI_CAT_UNPARK: '↩ להחזיר להזמנה',
        UI_CAT_ARCHIVE: '🗄 העברה לארכיון',
        UI_CAT_DEL: '🗑 מחיקה לגמרי',
        UI_CAT_TO_CHECK: '⚠ {n} לבדיקה',
        UI_CAT_CHECKED_AT: 'הבדיקה הישנה ביותר: {t}',
        UI_CAT_CLOSE: 'סגור',
        UI_CAT_CANCEL: 'ביטול',
        UI_CAT_REFRESH_SENT: '🔄 בקשת הרענון נשלחה',
        UI_CAT_REFRESH_PENDING: '🔄 בקשת רענון ממתינה ל־Claude · לפני {t}',
        UI_CAT_REFRESH_RUNNING: '🔄 רענון מתבצע · התחיל לפני {t}',
        UI_CAT_GOAL: 'יעד קנייה:',
        UI_CAT_N_ORDERED: '📦 הוזמן',
        UI_CAT_N_TO_ORDER: '🛒 להזמין',
        UI_CAT_N_REJECTED: '↩ הוסרו',
        UI_CAT_DROP: '📉 ירידת מחיר: {name} · {now} במקום {was}',
        UI_CAT_COUPON: '🏷 קופון ב־{store}: {text}',
        UI_CAT_MANY_CHOSEN: '⚠ נבחרו {n} פריטים. אם זה מכוון, אפשר לאשר בהגדרות הקטגוריה.',
        UI_CAT_FIND_TITLE: '🔎 למצוא פריטים נוספים · {cat}',
        UI_CAT_WHAT: 'מה לחפש',
        UI_CAT_WHAT_PH: 'למשל: כסא לבן עם ידיות, בלי גלגלים',
        UI_CAT_MIN: 'מחיר מ־',
        UI_CAT_MAX: 'עד',
        UI_CAT_COUNT: 'כמה הצעות',
        UI_CAT_STORES: 'חנויות מועדפות',
        UI_CAT_STORES_PH: 'למשל: חותם, נושא כלים',
        UI_CAT_AVOID: 'להימנע מ־',
        UI_CAT_REVIEWS: 'רק עם ביקורות טובות',
        UI_CAT_FIND_NOTE: 'הבקשה נשמרת ומחכה ל־Claude. ההצעות יופיעו בראש הקטגוריה, ותחליטי מה להוסיף.',
        UI_CAT_SEND: 'לשלוח בקשה',
        UI_CAT_HAVE_LINK: 'יש לי לינק',
        UI_CAT_SUGG_READY: '💡 מחכות {n} הצעות',
        UI_CAT_FIND_PENDING: 'בקשת חיפוש קודמת ממתינה · לפני {t}',
        UI_DV_LIST: '☰ רשימה',
        UI_DV_CARDS: '▦ תצוגת החלטה',
        UI_DV_SORT_BY: 'מסדרים לפי',
        UI_DV_BY_PLACE: 'מיקום',
        UI_DV_BY_SUB: 'סוג',
        UI_DV_BY_PRICE: 'מחיר',
        UI_DV_BY_STORE: 'חנות',
        UI_DV_BY_STARS: 'כוכבים',
        UI_DV_BY_STATUS: 'ההחלטה שלנו',
        UI_DV_BY_ORDER: 'מצב הזמנה',
        UI_DV_BY_STOCK: 'זמינות',
        UI_DV_BY_ADDED: 'מתי נוסף',
        UI_DV_BY_SCORE: 'התאמה לצרכים',
        UI_DV_NO_PLACE: 'עוד בלי כתובת',
        UI_DV_NO_SUB: 'בלי סוג',
        UI_DV_NO_STORE: "ללא חנות",
        UI_DV_FILTERS: "סינון",
        UI_DV_NO_STARS: 'עוד בלי כוכבים',
        UI_DV_NO_PRICE: 'בלי מחיר',
        UI_DV_NO_PRICE_CARD: 'מחיר לא פורסם',
        UI_DV_PRICE_LOW: 'זולים יותר',
        UI_DV_PRICE_MID: 'באמצע',
        UI_DV_PRICE_HIGH: 'יקרים יותר',
        UI_DV_G_BUY: 'לרכוש — קדימה לעגלה',
        UI_DV_G_MAYBE: 'אולי — מתלבטים',
        UI_DV_G_NO: 'ממש לא — נפרדים בכבוד',
        UI_DV_G_UNDECIDED: 'עוד לא החלטנו',
        UI_DV_ST_CHOSEN: '🛒 נבחר להזמנה',
        UI_DV_ST_DISCUSS: 'עוד לא הוחלט',
        UI_DV_ST_ORDERED: '📦 הוזמן',
        UI_DV_ST_REJECTED: '↩ הוסר מההזמנה',
        UI_DV_IN_STOCK: 'במלאי',
        UI_DV_OUT_STOCK: 'אזל מהמלאי',
        UI_DV_WEEK: 'השבוע',
        UI_DV_MONTH: 'בחודש האחרון',
        UI_DV_OLDER: 'לפני יותר מחודש',
        UI_DV_BUY: 'לרכוש',
        UI_DV_MAYBE: 'אולי',
        UI_DV_NO: 'ממש לא',
        UI_DV_ROOMS: 'חדרים',
        UI_DV_KIND: 'סוג',
        UI_DV_ADD_ROOM: '＋ חדר',
        UI_DV_ADD_KIND: '＋ סוג',
        UI_DV_MORE: '✎ עוד',
        UI_DV_PICK_KIND: 'בחרי סוג…',
        UI_DV_NEW_KIND: '＋ סוג חדש…',
        UI_DV_NEW_KIND_ASK: 'שם הסוג החדש:',
        UI_DV_WHO: 'מי סימן מה ({n})',
        UI_DV_AVG: 'ממוצע {a} · {n} דירגו',
        UI_DV_NO_RATING: 'עוד אין דירוג',
        UI_DV_PRODUCT_PAGE: 'לדף המוצר ↗',
        UI_DV_DETAILS: 'פרטים מלאים',
        UI_DV_ADD_NOTE: '+ הערה',
        UI_DV_EDIT_NOTE: '✎ הערה',
        UI_DV_NOTE_PH: 'הערה לפריט…',
        UI_DV_DRAG: 'גרירה',
        UI_DV_HIDE: 'הסתרה (אפשר להחזיר מסוף הדף)',
        UI_DV_BUY_AT: 'קונים מ־{store}',
        UI_DV_MARKING_AS: 'מסמנים בשם',
        UI_DV_CHANGE_NAME: 'להחליף שם',
        UI_DV_IDENTIFY: 'להזדהות כדי לסמן',
        UI_DV_COUNT: '{n} מועמדים',
        UI_DV_OPINIONS: '· {n} עם דעה',
        UI_DV_SHOW: 'מראים',
        UI_DV_ALL: 'הכול',
        UI_DV_ONLY_BUY: '🛒 רק לרכישה',
        UI_DV_ONLY_MAYBE: '🤔 רק אולי',
        UI_DV_OPINION_OF: 'הדעה של',
        UI_DV_MINE: 'שלי',
        UI_DV_EVERYONE: 'כולם',
        UI_DV_N_ITEMS: '{n} פריטים',
        UI_DV_ONE_ITEM: 'פריט אחד',
        UI_DV_EMPTY_FILTER: 'אין כאן פריטים בסטטוס הזה.',
        UI_DV_EMPTY: 'אין פריטים להצגה.',
        UI_DV_MASKED_N: '{n} פריטים מוסתרים בגלל חיפוש או סינון.',
        UI_DV_SHOW_ALL: 'להציג את כולם',
        CATEGORY_PRAGUE_LABEL: 'הזמנות לפראג',
        CATEGORY_CRAFT_LABEL: 'ארונית יצירה',
        CATEGORY_CRAFT_DESC: 'על גלגלים, לחומרי יצירה, ליד שולחן היצירה בפרגולה',
        CATEGORY_PRAGUE_DESC: 'מועד ההזמנה מופיע על כל פריט, כדי שיגיע למלון עד 7.1. זו הערכה של החנויות, לא התחייבות.',
        UI_ABROAD_GROUP: 'הזמנות מחו״ל',
        PRAGUE_SUB_ME: 'לי',
        PRAGUE_SUB_LILI: 'לילי',
        PRAGUE_SUB_GUR: 'גור',
        PRAGUE_SUB_DANNY: 'דני',
        PRAGUE_SUB_HOME: 'לבית',
        UI_ADD_BY_LINK: 'הוספה מקישור',
        RB_BUY: 'מצאתי. סוף סוף.',
        RB_MAYBE: 'בואי נפתח עוד טאב.',
        RB_NO: 'אפילו לי יש סטנדרטים.',
        RB_NEWITEM: 'שלום, פיתוי חדש.',
        RB_ORDERED: 'טוב, זה קרה.',
        RB_ARRIVED: 'הגיע!',
        RB_TRACKING: 'אני לא אובססיבית. איפה החבילה?',
        RB_BUDGET: 'לא ניכנס לזה כרגע.',
        RB_COMPARE: 'מחקר שוק. זה מקצועי.',
        RB_SALE: 'חסכתי! בערך.',
        RB_EMPTY: 'זה לא אופייני לי.',
        RB_LOVE: 'התאהבתי.',
        RB_DEADLINE: 'השעון מתקתק.',
        RB_LOADING: 'רגע, בודקת.',
        RB_SEARCH: 'אין? אבל אני צריכה.',
        RB_APP_NAME: 'אני צריכה',
        RB_APP_TAGLINE: 'מה בוחרים לבית',
        TRI_NAME: 'ניקוי הזמנות',
        TRI_HINT: 'להחליט לגבי כל קטגוריה שעוד פתוחה',
        TRI_DONE: 'סיימנו את הניקוי',
        FT_ORDER_BY: 'להזמין עד',
        FT_FROM_CATEGORY: 'מהקטגוריה: {v}',
        FT_ORDER_BY_LATE: 'עבר המועד להזמין ({d})',
        FT_ORDER_BY_TODAY: 'להזמין היום',
        FT_ORDER_BY_ON: 'להזמין עד {d}',
        FT_NO_DATE: 'בלי מועד',
        FT_CAT_DEFAULT: 'חל על כל פריט בקטגוריה שאין לו ערך משלו',
        PRAGUE_SUB_SOCKS: 'גרביים לי',
        PRAGUE_SORT_WHO: 'למי',
        UI_ADD_DUP_LINK: '⚠️ הקישור הזה כבר בלוח: {name}',
        UI_ADD_OTHER_CURRENCY: 'המחיר באתר הוא {price} {currency} — השלימי אותו בשקלים',
        UI_ADD_PENDING_NAME: 'ממתין לפרטים · {store}',
        UI_ADD_PENDING_TAG: '⏳ ממתין לפרטים',
        UI_ADD_LINK_ENOUGH: 'מספיק להדביק קישור וללחוץ ״הוסף״. שם, מחיר ותמונות יושלמו מהאתר.',
        UI_DV_HIDDEN_N: 'הוסתרו: {n} פריטים (אפשר להחזיר)',
        UI_DV_HIDDEN_ONE: 'הוסתר: פריט אחד (אפשר להחזיר)',
        UI_DV_RESTORE: 'להחזיר',
        UI_DV_DROP_ROOM: 'משחררים על החדר',
        UI_DV_DROP_KIND: 'משחררים על הסוג',
        UI_DV_DROP_OUT: 'מוציאים מהקבוצה הזאת',
        UI_DV_SAVED: '✓ נשמר',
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
