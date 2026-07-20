import reflex as rx
from typing import TypedDict


DEADLINE_META: dict[str, dict[str, str]] = {
    "ongoing": {
        "label": "Ongoing",
        "icon": "circle-check",
        "css": "inline-flex items-center gap-1 text-[10px] font-bold uppercase tracking-wider px-2 py-0.5 rounded-full bg-green-50 text-green-800 border border-green-200",
    },
    "announced_annually": {
        "label": "Announced annually",
        "icon": "calendar-days",
        "css": "inline-flex items-center gap-1 text-[10px] font-bold uppercase tracking-wider px-2 py-0.5 rounded-full bg-blue-50 text-blue-800 border border-blue-200",
    },
    "varies_by_state": {
        "label": "Varies by state",
        "icon": "map",
        "css": "inline-flex items-center gap-1 text-[10px] font-bold uppercase tracking-wider px-2 py-0.5 rounded-full bg-purple-50 text-purple-800 border border-purple-200",
    },
    "seasonal": {
        "label": "Seasonal",
        "icon": "sprout",
        "css": "inline-flex items-center gap-1 text-[10px] font-bold uppercase tracking-wider px-2 py-0.5 rounded-full bg-amber-50 text-amber-800 border border-amber-200",
    },
    "fixed_date": {
        "label": "Fixed date",
        "icon": "calendar-clock",
        "css": "inline-flex items-center gap-1 text-[10px] font-bold uppercase tracking-wider px-2 py-0.5 rounded-full bg-red-50 text-red-800 border border-red-200",
    },
    "not_announced": {
        "label": "Not announced",
        "icon": "clock",
        "css": "inline-flex items-center gap-1 text-[10px] font-bold uppercase tracking-wider px-2 py-0.5 rounded-full bg-gray-100 text-gray-800 border border-gray-300",
    },
}


LAUNCH_YEARS: dict[str, int] = {
    "pmkisan": 2019,
    "ayushman": 2018,
    "pmawas": 2015,
    "ujjwala": 2016,
    "mudra": 2015,
    "scholarship": 2015,
    "vayavandana": 2017,
    "skill": 2015,
    "jeevanjyoti": 2015,
    "suryaghar": 2024,
    "kusum": 2019,
    "fasalbima": 2016,
    "sukanya": 2015,
    "matru": 2017,
    "shram": 2021,
    "sbi": 2016,
    "shreshta": 2022,
    "atal": 2015,
    "suraksha": 2015,
    "ladli": 2023,
    "mahatma": 2012,
    "kanyashree": 2013,
    "rythu": 2018,
    "annabhagya": 2023,
    "amma": 2014,
    "chiranjeevi": 2021,
    "gruhalakshmi": 2023,
    "yuva": 2023,
    "berojgari": 2019,
    "cmss": 2019,
    "kalia": 2018,
    "bihar_startup": 2017,
    "kcc": 1998,
    "mgnrega": 2005,
    "svanidhi": 2020,
    "vishwakarma": 2023,
    "pmegp": 2008,
    "startupindia": 2016,
    "ddu_gky": 2014,
    "bbbp": 2015,
    "osc": 2015,
    "lakhpati": 2023,
    "nsap_oap": 2007,
    "nsap_widow": 2009,
    "nsap_disabled": 2009,
    "adip": 1981,
    "saksham": 2014,
    "post_matric": 1944,
    "pm_yasasvi": 2022,
    "samagra": 2018,
    "pm_poshan": 2021,
    "nfsa": 2013,
    "aay": 2000,
    "pmgkay": 2020,
    "jsy": 2005,
    "poshan": 2018,
    "aayushman_wc": 2018,
    "soil_health": 2015,
    "pmksy": 2015,
    "enam": 2016,
    "pmfme": 2020,
    "pmmsy": 2020,
    "fame": 2019,
    "saubhagya": 2017,
    "pmgsy": 2000,
    "swachh": 2014,
    "jaljeevan": 2019,
    "nps_vatsalya": 2024,
    "nps": 2009,
    "jandhan": 2014,
    "drone_didi": 2023,
    "kanya_sumangala": 2019,
    "kalaignar": 2023,
    "orunodoi": 2020,
    "parivar_pehchan": 2019,
    "mahila_samman": 2024,
    "karunya": 2012,
    "himcare": 2019,
    "biju_swasthya": 2018,
    "amma_vodi": 2020,
    "rajiv_nyay": 2020,
    "mmkvvy": 2018,
    "vatsalya": 2021,
    "griha_aadhar": 2012,
    "ashirwad": 2011,
    "ladli_beti": 2015,
}


class Scheme(TypedDict):
    id: str
    name: str
    hindi_name: str
    description: str
    category: str
    level: str
    state: str
    ministry: str
    beneficiaries: str
    benefit: str
    icon: str
    portal_url: str
    tags: list[str]
    is_new: bool
    eligibility: str
    age_range: str
    income_criteria: str
    launch_year: int
    deadline_status: str
    deadline_detail: str
    deadline_label: str
    deadline_icon: str
    deadline_class: str
    last_updated: str
    documents: list[str]
    application_steps: list[str]
    verified_source: bool


class UserCategory(TypedDict):
    key: str
    label: str
    hindi_label: str
    icon: str
    color: str
    bg: str
    border: str
    count: int


class QuickNeed(TypedDict):
    key: str
    label: str
    icon: str
    class_name: str


class StateInfo(TypedDict):
    name: str
    hindi: str
    scheme_count: int
    flag_color: str


class PendingUpdate(TypedDict):
    id: str
    scheme_id: str
    scheme_name: str
    field: str
    old_value: str
    new_value: str
    submitted_by: str
    submitted_at: str
    reason: str
    status: str


class ReviewSubmission(TypedDict):
    id: str
    scheme_name: str
    hindi_name: str
    submitted_by: str
    submitted_at: str
    category: str
    level: str
    state: str
    description: str
    status: str
    source_url: str


class ActivityItem(TypedDict):
    id: str
    action: str
    actor: str
    target: str
    time: str
    icon: str
    color: str
    bg: str


class CategoryDistribution(TypedDict):
    key: str
    label: str
    count: int
    color: str
    bg: str
    icon: str


class SchemeState(rx.State):
    search_query: str = ""
    selected_category: str = "all"
    selected_state: str = "all"
    selected_need: str = ""
    selected_level: str = "all"
    selected_deadline: str = "all"
    sort_by: str = "recommended"
    show_admin: bool = False
    show_shortlist: bool = False
    shortlisted_ids: list[str] = []
    expanded_ids: list[str] = []
    admin_tab: str = "overview"
    admin_search: str = ""
    admin_level_filter: str = "all"
    admin_notice: str = ""
    verified_scheme_ids: list[str] = []
    flagged_source_ids: list[str] = []
    deadline_review_ids: list[str] = []
    source_filter: str = "all"
    deadline_review_filter: str = "all"

    deadline_options: list[dict[str, str]] = [
        {"key": "all", "label": "All deadlines", "icon": "list"},
        {"key": "ongoing", "label": "Ongoing", "icon": "circle-check"},
        {
            "key": "announced_annually",
            "label": "Announced annually",
            "icon": "calendar-days",
        },
        {"key": "varies_by_state", "label": "Varies by state", "icon": "map"},
        {"key": "seasonal", "label": "Seasonal", "icon": "sprout"},
        {"key": "fixed_date", "label": "Fixed date", "icon": "calendar-clock"},
        {"key": "not_announced", "label": "Not announced", "icon": "clock"},
    ]

    pending_updates: list[PendingUpdate] = [
        {
            "id": "pu-1",
            "scheme_id": "pmkisan",
            "scheme_name": "PM Kisan Samman Nidhi",
            "field": "Benefit amount",
            "old_value": "₹6,000 / year",
            "new_value": "₹8,000 / year (proposed 2025 revision)",
            "submitted_by": "content-team@govschemes",
            "submitted_at": "2 hours ago",
            "reason": "Budget 2025 announcement raises the annual PM-KISAN benefit. Awaiting official notification.",
            "status": "pending",
        },
        {
            "id": "pu-2",
            "scheme_id": "ayushman",
            "scheme_name": "Ayushman Bharat PM-JAY",
            "field": "Eligibility",
            "old_value": "SECC-2011 listed families & priority households",
            "new_value": "SECC-2011 families and all senior citizens 70+ regardless of income",
            "submitted_by": "reviewer.priya",
            "submitted_at": "Yesterday",
            "reason": "Government extended coverage to all senior citizens 70 years and above.",
            "status": "pending",
        },
        {
            "id": "pu-3",
            "scheme_id": "suryaghar",
            "scheme_name": "PM Surya Ghar Muft Bijli",
            "field": "Portal URL",
            "old_value": "https://pmsuryaghar.gov.in",
            "new_value": "https://pmsuryagharportal.gov.in",
            "submitted_by": "content-team@govschemes",
            "submitted_at": "3 days ago",
            "reason": "Official portal URL updated on MNRE press note dated last week.",
            "status": "pending",
        },
        {
            "id": "pu-4",
            "scheme_id": "ladli",
            "scheme_name": "Ladli Behna Yojana",
            "field": "Benefit amount",
            "old_value": "₹1,250 / month",
            "new_value": "₹1,500 / month (revised)",
            "submitted_by": "state.mp.desk",
            "submitted_at": "4 days ago",
            "reason": "State cabinet approved revised monthly payout for beneficiaries.",
            "status": "pending",
        },
    ]

    review_queue: list[ReviewSubmission] = [
        {
            "id": "rq-1",
            "scheme_name": "PM Vishwakarma Yojana",
            "hindi_name": "पीएम विश्वकर्मा योजना",
            "submitted_by": "user@example.com",
            "submitted_at": "1 hour ago",
            "category": "business",
            "level": "central",
            "state": "All India",
            "description": "Toolkit incentive of ₹15,000, collateral-free loan up to ₹3 lakh at 5% interest for traditional artisans and craftspeople.",
            "status": "pending",
            "source_url": "https://pmvishwakarma.gov.in",
        },
        {
            "id": "rq-2",
            "scheme_name": "Namo Drone Didi",
            "hindi_name": "नमो ड्रोन दीदी",
            "submitted_by": "contributor.arjun",
            "submitted_at": "6 hours ago",
            "category": "women",
            "level": "central",
            "state": "All India",
            "description": "Central assistance to 15,000 women SHGs to provide drones for rental services to farmers for agri-inputs and fertiliser spraying.",
            "status": "pending",
            "source_url": "https://drone.gov.in",
        },
        {
            "id": "rq-3",
            "scheme_name": "YSR Cheyutha",
            "hindi_name": "वाईएसआर चेयूता",
            "submitted_by": "state.ap.desk",
            "submitted_at": "Yesterday",
            "category": "women",
            "level": "state",
            "state": "Andhra Pradesh",
            "description": "Financial assistance of ₹75,000 over four years for BC, SC, ST and minority women aged 45-60 to start livelihood units.",
            "status": "pending",
            "source_url": "https://ysrcheyutha.ap.gov.in",
        },
        {
            "id": "rq-4",
            "scheme_name": "Mission Karmayogi",
            "hindi_name": "मिशन कर्मयोगी",
            "submitted_by": "user@example.com",
            "submitted_at": "2 days ago",
            "category": "student",
            "level": "central",
            "state": "All India",
            "description": "National programme for civil services capacity building. Free digital learning modules for aspirants and officers.",
            "status": "pending",
            "source_url": "https://igotkarmayogi.gov.in",
        },
    ]

    activity_log: list[ActivityItem] = [
        {
            "id": "a-1",
            "action": "Approved update",
            "actor": "content-team",
            "target": "PM Awas Yojana — beneficiary count revised",
            "time": "10 minutes ago",
            "icon": "check-circle-2",
            "color": "text-green-700",
            "bg": "bg-green-100 border-green-200",
        },
        {
            "id": "a-2",
            "action": "New submission",
            "actor": "user@example.com",
            "target": "PM Vishwakarma Yojana submitted for review",
            "time": "1 hour ago",
            "icon": "inbox",
            "color": "text-blue-700",
            "bg": "bg-blue-100 border-blue-200",
        },
        {
            "id": "a-3",
            "action": "Portal URL changed",
            "actor": "admin-preview",
            "target": "e-Shram Card — official portal link updated",
            "time": "3 hours ago",
            "icon": "link",
            "color": "text-orange-700",
            "bg": "bg-orange-100 border-orange-200",
        },
        {
            "id": "a-4",
            "action": "Quality flag raised",
            "actor": "quality-bot",
            "target": "3 schemes have short descriptions",
            "time": "Yesterday",
            "icon": "triangle-alert",
            "color": "text-amber-700",
            "bg": "bg-amber-100 border-amber-200",
        },
        {
            "id": "a-5",
            "action": "Scheme archived",
            "actor": "content-team",
            "target": "Old FAME-I EV subsidy moved to archive",
            "time": "Yesterday",
            "icon": "archive",
            "color": "text-gray-700",
            "bg": "bg-gray-100 border-gray-300",
        },
        {
            "id": "a-6",
            "action": "Rejected update",
            "actor": "reviewer.priya",
            "target": "Duplicate edit for Sukanya Samriddhi",
            "time": "2 days ago",
            "icon": "x-circle",
            "color": "text-red-700",
            "bg": "bg-red-100 border-red-200",
        },
    ]

    user_categories: list[UserCategory] = [
        {
            "key": "farmer",
            "label": "Farmers",
            "hindi_label": "किसान",
            "icon": "wheat",
            "color": "text-green-700",
            "bg": "bg-green-50",
            "border": "border-green-200",
            "count": 42,
        },
        {
            "key": "student",
            "label": "Students",
            "hindi_label": "छात्र",
            "icon": "graduation-cap",
            "color": "text-blue-700",
            "bg": "bg-blue-50",
            "border": "border-blue-200",
            "count": 38,
        },
        {
            "key": "business",
            "label": "Business Owners",
            "hindi_label": "व्यवसायी",
            "icon": "briefcase",
            "color": "text-orange-700",
            "bg": "bg-orange-50",
            "border": "border-orange-200",
            "count": 27,
        },
        {
            "key": "women",
            "label": "Women",
            "hindi_label": "महिलाएं",
            "icon": "heart-handshake",
            "color": "text-pink-700",
            "bg": "bg-pink-50",
            "border": "border-pink-200",
            "count": 35,
        },
        {
            "key": "senior",
            "label": "Senior Citizens",
            "hindi_label": "वरिष्ठ नागरिक",
            "icon": "users",
            "color": "text-purple-700",
            "bg": "bg-purple-50",
            "border": "border-purple-200",
            "count": 19,
        },
    ]

    quick_needs: list[QuickNeed] = [
        {
            "key": "money",
            "label": "Financial Help",
            "icon": "banknote",
            "class_name": "flex items-center gap-2 px-4 py-3 rounded-xl border-2 bg-emerald-100 text-emerald-800 border-emerald-300 hover:brightness-95 transition",
        },
        {
            "key": "health",
            "label": "Health & Medical",
            "icon": "stethoscope",
            "class_name": "flex items-center gap-2 px-4 py-3 rounded-xl border-2 bg-rose-100 text-rose-800 border-rose-300 hover:brightness-95 transition",
        },
        {
            "key": "education",
            "label": "Education & Scholarship",
            "icon": "book-open",
            "class_name": "flex items-center gap-2 px-4 py-3 rounded-xl border-2 bg-blue-100 text-blue-800 border-blue-300 hover:brightness-95 transition",
        },
        {
            "key": "housing",
            "label": "Housing",
            "icon": "home",
            "class_name": "flex items-center gap-2 px-4 py-3 rounded-xl border-2 bg-amber-100 text-amber-800 border-amber-300 hover:brightness-95 transition",
        },
        {
            "key": "employment",
            "label": "Jobs & Skills",
            "icon": "hammer",
            "class_name": "flex items-center gap-2 px-4 py-3 rounded-xl border-2 bg-indigo-100 text-indigo-800 border-indigo-300 hover:brightness-95 transition",
        },
        {
            "key": "pension",
            "label": "Pension",
            "icon": "piggy-bank",
            "class_name": "flex items-center gap-2 px-4 py-3 rounded-xl border-2 bg-purple-100 text-purple-800 border-purple-300 hover:brightness-95 transition",
        },
        {
            "key": "insurance",
            "label": "Insurance",
            "icon": "shield-check",
            "class_name": "flex items-center gap-2 px-4 py-3 rounded-xl border-2 bg-teal-100 text-teal-800 border-teal-300 hover:brightness-95 transition",
        },
        {
            "key": "agriculture",
            "label": "Farming Support",
            "icon": "sprout",
            "class_name": "flex items-center gap-2 px-4 py-3 rounded-xl border-2 bg-green-100 text-green-800 border-green-300 hover:brightness-95 transition",
        },
        {
            "key": "solar",
            "label": "Solar & Energy",
            "icon": "sun",
            "class_name": "flex items-center gap-2 px-4 py-3 rounded-xl border-2 bg-yellow-100 text-yellow-800 border-yellow-300 hover:brightness-95 transition",
        },
        {
            "key": "business",
            "label": "Business Loan",
            "icon": "briefcase",
            "class_name": "flex items-center gap-2 px-4 py-3 rounded-xl border-2 bg-orange-100 text-orange-800 border-orange-300 hover:brightness-95 transition",
        },
    ]

    states_list: list[StateInfo] = [
        {
            "name": "Maharashtra",
            "hindi": "महाराष्ट्र",
            "scheme_count": 24,
            "flag_color": "bg-orange-500",
        },
        {
            "name": "Uttar Pradesh",
            "hindi": "उत्तर प्रदेश",
            "scheme_count": 31,
            "flag_color": "bg-green-600",
        },
        {
            "name": "Tamil Nadu",
            "hindi": "तमिल नाडु",
            "scheme_count": 22,
            "flag_color": "bg-red-500",
        },
        {
            "name": "Karnataka",
            "hindi": "कर्नाटक",
            "scheme_count": 19,
            "flag_color": "bg-yellow-500",
        },
        {
            "name": "Gujarat",
            "hindi": "गुजरात",
            "scheme_count": 21,
            "flag_color": "bg-blue-500",
        },
        {
            "name": "Rajasthan",
            "hindi": "राजस्थान",
            "scheme_count": 18,
            "flag_color": "bg-pink-500",
        },
        {
            "name": "West Bengal",
            "hindi": "पश्चिम बंगाल",
            "scheme_count": 20,
            "flag_color": "bg-indigo-500",
        },
        {
            "name": "Kerala",
            "hindi": "केरल",
            "scheme_count": 17,
            "flag_color": "bg-teal-500",
        },
        {
            "name": "Madhya Pradesh",
            "hindi": "मध्य प्रदेश",
            "scheme_count": 23,
            "flag_color": "bg-amber-500",
        },
        {
            "name": "Bihar",
            "hindi": "बिहार",
            "scheme_count": 16,
            "flag_color": "bg-emerald-500",
        },
        {
            "name": "Andhra Pradesh",
            "hindi": "आंध्र प्रदेश",
            "scheme_count": 18,
            "flag_color": "bg-cyan-500",
        },
        {
            "name": "Telangana",
            "hindi": "तेलंगाना",
            "scheme_count": 15,
            "flag_color": "bg-fuchsia-500",
        },
        {
            "name": "Punjab",
            "hindi": "पंजाब",
            "scheme_count": 14,
            "flag_color": "bg-lime-500",
        },
        {
            "name": "Haryana",
            "hindi": "हरियाणा",
            "scheme_count": 13,
            "flag_color": "bg-sky-500",
        },
        {
            "name": "Delhi",
            "hindi": "दिल्ली",
            "scheme_count": 12,
            "flag_color": "bg-rose-500",
        },
        {
            "name": "Assam",
            "hindi": "असम",
            "scheme_count": 12,
            "flag_color": "bg-violet-500",
        },
        {
            "name": "Chhattisgarh",
            "hindi": "छत्तीसगढ़",
            "scheme_count": 11,
            "flag_color": "bg-red-600",
        },
        {
            "name": "Jharkhand",
            "hindi": "झारखंड",
            "scheme_count": 11,
            "flag_color": "bg-green-500",
        },
        {
            "name": "Odisha",
            "hindi": "ओडिशा",
            "scheme_count": 13,
            "flag_color": "bg-blue-600",
        },
        {
            "name": "Himachal Pradesh",
            "hindi": "हिमाचल प्रदेश",
            "scheme_count": 10,
            "flag_color": "bg-orange-400",
        },
        {
            "name": "Uttarakhand",
            "hindi": "उत्तराखंड",
            "scheme_count": 10,
            "flag_color": "bg-emerald-600",
        },
        {
            "name": "Goa",
            "hindi": "गोवा",
            "scheme_count": 9,
            "flag_color": "bg-amber-600",
        },
        {
            "name": "Jammu & Kashmir",
            "hindi": "जम्मू और कश्मीर",
            "scheme_count": 11,
            "flag_color": "bg-blue-400",
        },
    ]

    schemes: list[Scheme] = [
        {
            "id": "pmkisan",
            "name": "PM Kisan Samman Nidhi",
            "hindi_name": "पीएम किसान सम्मान निधि",
            "description": "Get ₹6,000 every year directly in your bank account. Paid in 3 installments of ₹2,000.",
            "category": "farmer",
            "level": "central",
            "state": "All India",
            "ministry": "Ministry of Agriculture",
            "beneficiaries": "12 Crore+ Farmers",
            "benefit": "₹6,000 / year",
            "icon": "wheat",
            "portal_url": "https://pmkisan.gov.in",
            "tags": ["agriculture", "money"],
            "is_new": False,
            "eligibility": "Small & marginal farmers owning cultivable land",
            "age_range": "18+",
            "income_criteria": "Non-taxpayers only",
        },
        {
            "id": "ayushman",
            "name": "Ayushman Bharat PM-JAY",
            "hindi_name": "आयुष्मान भारत",
            "description": "Free hospital treatment up to ₹5 lakh per family per year. Cashless at empanelled hospitals.",
            "category": "all",
            "level": "central",
            "state": "All India",
            "ministry": "Ministry of Health",
            "beneficiaries": "50 Crore+ People",
            "benefit": "₹5 Lakh cover",
            "icon": "stethoscope",
            "portal_url": "https://pmjay.gov.in",
            "tags": ["health", "insurance"],
            "is_new": False,
            "eligibility": "SECC-2011 listed families & priority households",
            "age_range": "All ages",
            "income_criteria": "BPL / low-income families",
        },
        {
            "id": "pmawas",
            "name": "PM Awas Yojana",
            "hindi_name": "पीएम आवास योजना",
            "description": "Financial help to build your own pucca house. Subsidy up to ₹2.67 lakh on home loans.",
            "category": "all",
            "level": "central",
            "state": "All India",
            "ministry": "Ministry of Housing",
            "beneficiaries": "3 Crore+ Homes",
            "benefit": "Up to ₹2.67 Lakh",
            "icon": "home",
            "portal_url": "https://pmaymis.gov.in",
            "tags": ["housing", "money"],
            "is_new": False,
            "eligibility": "Families without a pucca house",
            "age_range": "18+",
            "income_criteria": "EWS / LIG / MIG households",
        },
        {
            "id": "ujjwala",
            "name": "PM Ujjwala Yojana",
            "hindi_name": "उज्ज्वला योजना",
            "description": "Free LPG gas connection for women from poor families. Includes stove and first refill.",
            "category": "women",
            "level": "central",
            "state": "All India",
            "ministry": "Ministry of Petroleum",
            "beneficiaries": "10 Crore+ Women",
            "benefit": "Free LPG connection",
            "icon": "flame",
            "portal_url": "https://pmuy.gov.in",
            "tags": ["money"],
            "is_new": False,
            "eligibility": "Adult women from BPL households",
            "age_range": "18+",
            "income_criteria": "BPL families",
        },
        {
            "id": "mudra",
            "name": "PM Mudra Yojana",
            "hindi_name": "पीएम मुद्रा योजना",
            "description": "Business loans up to ₹10 lakh without collateral for small businesses and entrepreneurs.",
            "category": "business",
            "level": "central",
            "state": "All India",
            "ministry": "Ministry of Finance",
            "beneficiaries": "40 Crore+ Loans",
            "benefit": "Up to ₹10 Lakh loan",
            "icon": "briefcase",
            "portal_url": "https://mudra.org.in",
            "tags": ["money", "employment", "business"],
            "is_new": False,
            "eligibility": "Non-corporate small business owners",
            "age_range": "18+",
            "income_criteria": "No income cap",
        },
        {
            "id": "scholarship",
            "name": "National Scholarship Portal",
            "hindi_name": "राष्ट्रीय छात्रवृत्ति पोर्टल",
            "description": "One place to apply for all central and state government scholarships for students.",
            "category": "student",
            "level": "central",
            "state": "All India",
            "ministry": "Ministry of Education",
            "beneficiaries": "1.5 Crore+ Students",
            "benefit": "Various amounts",
            "icon": "graduation-cap",
            "portal_url": "https://scholarships.gov.in",
            "tags": ["education"],
            "is_new": False,
            "eligibility": "Enrolled students (school & higher edu.)",
            "age_range": "5 – 30",
            "income_criteria": "Family income under ₹2.5 Lakh (varies)",
        },
        {
            "id": "vayavandana",
            "name": "PM Vaya Vandana Yojana",
            "hindi_name": "वय वंदना योजना",
            "description": "Guaranteed pension scheme for senior citizens (60+) with assured 7.4% returns for 10 years.",
            "category": "senior",
            "level": "central",
            "state": "All India",
            "ministry": "Ministry of Finance",
            "beneficiaries": "Senior Citizens",
            "benefit": "Monthly pension",
            "icon": "piggy-bank",
            "portal_url": "https://licindia.in",
            "tags": ["pension"],
            "is_new": False,
            "eligibility": "Senior citizens (60 years and above)",
            "age_range": "60+",
            "income_criteria": "No income cap",
        },
        {
            "id": "skill",
            "name": "PM Kaushal Vikas Yojana",
            "hindi_name": "पीएम कौशल विकास योजना",
            "description": "Free skill training and certification for youth. Get job-ready in 3-6 months.",
            "category": "student",
            "level": "central",
            "state": "All India",
            "ministry": "Ministry of Skill Dev.",
            "beneficiaries": "1.4 Crore+ Youth",
            "benefit": "Free training + cert.",
            "icon": "hammer",
            "portal_url": "https://pmkvyofficial.org",
            "tags": ["employment", "education"],
            "is_new": True,
            "eligibility": "Indian youth, school dropouts, unemployed",
            "age_range": "15 – 45",
            "income_criteria": "No income cap",
        },
        {
            "id": "jeevanjyoti",
            "name": "PM Jeevan Jyoti Bima",
            "hindi_name": "पीएम जीवन ज्योति बीमा",
            "description": "Life insurance cover of ₹2 lakh at just ₹436 per year. Age 18-50 years eligible.",
            "category": "all",
            "level": "central",
            "state": "All India",
            "ministry": "Ministry of Finance",
            "beneficiaries": "16 Crore+ Enrolled",
            "benefit": "₹2 Lakh cover",
            "icon": "shield-check",
            "portal_url": "https://jansuraksha.gov.in",
            "tags": ["insurance"],
            "is_new": False,
            "eligibility": "Anyone with a savings bank account",
            "age_range": "18 – 50",
            "income_criteria": "No income cap",
        },
        {
            "id": "suryaghar",
            "name": "PM Surya Ghar Muft Bijli",
            "hindi_name": "पीएम सूर्य घर मुफ्त बिजली",
            "description": "Free solar panels for your rooftop. Get up to 300 units of free electricity every month.",
            "category": "all",
            "level": "central",
            "state": "All India",
            "ministry": "Ministry of New & Renewable Energy",
            "beneficiaries": "1 Crore Households",
            "benefit": "Up to ₹78,000 subsidy",
            "icon": "sun",
            "portal_url": "https://pmsuryaghar.gov.in",
            "tags": ["solar", "money", "housing"],
            "is_new": True,
            "eligibility": "Households with own rooftop & valid electricity connection",
            "age_range": "18+",
            "income_criteria": "No income cap",
        },
        {
            "id": "kusum",
            "name": "PM-KUSUM Solar Pump",
            "hindi_name": "पीएम कुसुम योजना",
            "description": "Subsidy on solar water pumps and grid-connected solar plants for farmers.",
            "category": "farmer",
            "level": "central",
            "state": "All India",
            "ministry": "Ministry of New & Renewable Energy",
            "beneficiaries": "35 Lakh+ Farmers",
            "benefit": "Up to 60% subsidy",
            "icon": "sun",
            "portal_url": "https://pmkusum.mnre.gov.in",
            "tags": ["solar", "agriculture", "money"],
            "is_new": True,
            "eligibility": "Farmers with own agricultural land",
            "age_range": "18+",
            "income_criteria": "No income cap",
        },
        {
            "id": "fasalbima",
            "name": "PM Fasal Bima Yojana",
            "hindi_name": "पीएम फसल बीमा योजना",
            "description": "Crop insurance covering losses from natural calamities, pests and diseases at low premium.",
            "category": "farmer",
            "level": "central",
            "state": "All India",
            "ministry": "Ministry of Agriculture",
            "beneficiaries": "5.5 Crore+ Farmers",
            "benefit": "Full crop cost cover",
            "icon": "sprout",
            "portal_url": "https://pmfby.gov.in",
            "tags": ["agriculture", "insurance"],
            "is_new": False,
            "eligibility": "All farmers growing notified crops",
            "age_range": "18+",
            "income_criteria": "No income cap",
        },
        {
            "id": "sukanya",
            "name": "Sukanya Samriddhi Yojana",
            "hindi_name": "सुकन्या समृद्धि योजना",
            "description": "Small savings scheme for girl children with high interest rate and tax benefits.",
            "category": "women",
            "level": "central",
            "state": "All India",
            "ministry": "Ministry of Finance",
            "beneficiaries": "3 Crore+ Accounts",
            "benefit": "8.2% interest / year",
            "icon": "heart-handshake",
            "portal_url": "https://www.indiapost.gov.in",
            "tags": ["money", "education"],
            "is_new": False,
            "eligibility": "Parents/guardians of a girl child",
            "age_range": "0 – 10 (girl)",
            "income_criteria": "No income cap",
        },
        {
            "id": "matru",
            "name": "PM Matru Vandana Yojana",
            "hindi_name": "पीएम मातृ वंदना योजना",
            "description": "₹5,000 cash benefit for pregnant women and lactating mothers for first live birth.",
            "category": "women",
            "level": "central",
            "state": "All India",
            "ministry": "Ministry of Women & Child Dev.",
            "beneficiaries": "3.6 Crore+ Women",
            "benefit": "₹5,000 one-time",
            "icon": "heart-handshake",
            "portal_url": "https://pmmvy.wcd.gov.in",
            "tags": ["money", "health"],
            "is_new": False,
            "eligibility": "Pregnant women / lactating mothers",
            "age_range": "19+",
            "income_criteria": "Not in regular govt. employment",
        },
        {
            "id": "shram",
            "name": "e-Shram Card",
            "hindi_name": "ई-श्रम कार्ड",
            "description": "National database for unorganised workers with ₹2 lakh accident insurance included.",
            "category": "all",
            "level": "central",
            "state": "All India",
            "ministry": "Ministry of Labour",
            "beneficiaries": "30 Crore+ Workers",
            "benefit": "₹2 Lakh insurance",
            "icon": "hammer",
            "portal_url": "https://eshram.gov.in",
            "tags": ["employment", "insurance"],
            "is_new": True,
            "eligibility": "Unorganised sector workers",
            "age_range": "16 – 59",
            "income_criteria": "Non-EPFO / non-ESIC workers",
        },
        {
            "id": "sbi",
            "name": "Stand-Up India",
            "hindi_name": "स्टैंड-अप इंडिया",
            "description": "Bank loans between ₹10 lakh and ₹1 crore for SC/ST and women entrepreneurs.",
            "category": "women",
            "level": "central",
            "state": "All India",
            "ministry": "Ministry of Finance",
            "beneficiaries": "2 Lakh+ Enterprises",
            "benefit": "₹10 L – ₹1 Cr loan",
            "icon": "briefcase",
            "portal_url": "https://www.standupmitra.in",
            "tags": ["business", "money", "employment"],
            "is_new": False,
            "eligibility": "SC/ST or women entrepreneurs starting greenfield business",
            "age_range": "18+",
            "income_criteria": "No income cap",
        },
        {
            "id": "shreshta",
            "name": "PM YASASVI Scholarship",
            "hindi_name": "पीएम यशस्वी छात्रवृत्ति",
            "description": "Merit-based scholarship for OBC, EBC and DNT students in classes 9 to 12.",
            "category": "student",
            "level": "central",
            "state": "All India",
            "ministry": "Ministry of Social Justice",
            "beneficiaries": "80,000+ Students",
            "benefit": "Up to ₹1.25 Lakh / yr",
            "icon": "graduation-cap",
            "portal_url": "https://yet.nta.ac.in",
            "tags": ["education", "money"],
            "is_new": True,
            "eligibility": "OBC / EBC / DNT students in Class 9–12",
            "age_range": "13 – 18",
            "income_criteria": "Family income under ₹2.5 Lakh",
        },
        {
            "id": "atal",
            "name": "Atal Pension Yojana",
            "hindi_name": "अटल पेंशन योजना",
            "description": "Guaranteed monthly pension of ₹1,000 to ₹5,000 after age 60. Contribute small monthly amount.",
            "category": "all",
            "level": "central",
            "state": "All India",
            "ministry": "Ministry of Finance",
            "beneficiaries": "6 Crore+ Subscribers",
            "benefit": "₹1,000 – ₹5,000 / month",
            "icon": "piggy-bank",
            "portal_url": "https://npscra.nsdl.co.in",
            "tags": ["pension", "money"],
            "is_new": False,
            "eligibility": "Any Indian with a bank account",
            "age_range": "18 – 40",
            "income_criteria": "No income cap",
        },
        {
            "id": "suraksha",
            "name": "PM Suraksha Bima Yojana",
            "hindi_name": "पीएम सुरक्षा बीमा योजना",
            "description": "Accidental death and disability cover of ₹2 lakh for just ₹20 per year.",
            "category": "all",
            "level": "central",
            "state": "All India",
            "ministry": "Ministry of Finance",
            "beneficiaries": "40 Crore+ Enrolled",
            "benefit": "₹2 Lakh accident cover",
            "icon": "shield-check",
            "portal_url": "https://jansuraksha.gov.in",
            "tags": ["insurance"],
            "is_new": False,
            "eligibility": "Anyone with a savings bank account",
            "age_range": "18 – 70",
            "income_criteria": "No income cap",
        },
        {
            "id": "ladli",
            "name": "Ladli Behna Yojana",
            "hindi_name": "लाड़ली बहना योजना",
            "description": "₹1,250 per month directly transferred to women beneficiaries in Madhya Pradesh.",
            "category": "women",
            "level": "state",
            "state": "Madhya Pradesh",
            "ministry": "MP Government",
            "beneficiaries": "1.3 Crore Women",
            "benefit": "₹1,250 / month",
            "icon": "heart-handshake",
            "portal_url": "https://cmladlibahna.mp.gov.in",
            "tags": ["money"],
            "is_new": True,
            "eligibility": "Married women residents of Madhya Pradesh",
            "age_range": "21 – 60",
            "income_criteria": "Family income under ₹2.5 Lakh",
        },
        {
            "id": "mahatma",
            "name": "Mahatma Jyotiba Phule Jan Arogya",
            "hindi_name": "महात्मा फुले जन आरोग्य",
            "description": "Free medical treatment up to ₹1.5 lakh per family per year in Maharashtra.",
            "category": "all",
            "level": "state",
            "state": "Maharashtra",
            "ministry": "Maharashtra Government",
            "beneficiaries": "2 Crore+ Families",
            "benefit": "₹1.5 Lakh cover",
            "icon": "stethoscope",
            "portal_url": "https://jeevandayee.gov.in",
            "tags": ["health", "insurance"],
            "is_new": False,
            "eligibility": "Yellow/Orange ration card holders in Maharashtra",
            "age_range": "All ages",
            "income_criteria": "BPL / low-income families",
        },
        {
            "id": "kanyashree",
            "name": "Kanyashree Prakalpa",
            "hindi_name": "कन्याश्री प्रकल्प",
            "description": "Annual scholarship of ₹1,000 and one-time grant of ₹25,000 for girl students in West Bengal.",
            "category": "women",
            "level": "state",
            "state": "West Bengal",
            "ministry": "WB Government",
            "beneficiaries": "80 Lakh+ Girls",
            "benefit": "Up to ₹25,000",
            "icon": "graduation-cap",
            "portal_url": "https://wbkanyashree.gov.in",
            "tags": ["education", "money"],
            "is_new": False,
            "eligibility": "Unmarried girl students in WB (Class 8–college)",
            "age_range": "13 – 25",
            "income_criteria": "Family income under ₹1.2 Lakh",
        },
        {
            "id": "rythu",
            "name": "Rythu Bandhu",
            "hindi_name": "रयथु बंधु",
            "description": "Investment support of ₹5,000 per acre per season for Telangana farmers.",
            "category": "farmer",
            "level": "state",
            "state": "Telangana",
            "ministry": "Telangana Government",
            "beneficiaries": "58 Lakh+ Farmers",
            "benefit": "₹10,000 / acre / year",
            "icon": "wheat",
            "portal_url": "https://rythubandhu.telangana.gov.in",
            "tags": ["agriculture", "money"],
            "is_new": False,
            "eligibility": "Landholding farmers in Telangana",
            "age_range": "18+",
            "income_criteria": "No income cap",
        },
        {
            "id": "annabhagya",
            "name": "Anna Bhagya",
            "hindi_name": "अन्न भाग्य",
            "description": "Free rice up to 10 kg per person per month for BPL families in Karnataka.",
            "category": "all",
            "level": "state",
            "state": "Karnataka",
            "ministry": "Karnataka Government",
            "beneficiaries": "1.28 Crore Families",
            "benefit": "Free 10 kg rice / person",
            "icon": "wheat",
            "portal_url": "https://ahara.kar.nic.in",
            "tags": ["money", "agriculture"],
            "is_new": True,
            "eligibility": "BPL ration card holders in Karnataka",
            "age_range": "All ages",
            "income_criteria": "BPL families",
        },
        {
            "id": "amma",
            "name": "Amma Two-Wheeler Scheme",
            "hindi_name": "अम्मा दोपहिया योजना",
            "description": "50% subsidy (up to ₹25,000) on two-wheeler purchase for working women in Tamil Nadu.",
            "category": "women",
            "level": "state",
            "state": "Tamil Nadu",
            "ministry": "TN Government",
            "beneficiaries": "1 Lakh+ Women",
            "benefit": "Up to ₹25,000 subsidy",
            "icon": "briefcase",
            "portal_url": "https://tn.gov.in",
            "tags": ["money", "employment"],
            "is_new": False,
            "eligibility": "Working women in unorganised/organised sector in TN",
            "age_range": "18 – 40",
            "income_criteria": "Annual income under ₹2.5 Lakh",
        },
        {
            "id": "chiranjeevi",
            "name": "Mukhyamantri Chiranjeevi Yojana",
            "hindi_name": "मुख्यमंत्री चिरंजीवी योजना",
            "description": "Free health insurance cover of ₹25 lakh per family per year for Rajasthan residents.",
            "category": "all",
            "level": "state",
            "state": "Rajasthan",
            "ministry": "Rajasthan Government",
            "beneficiaries": "1.4 Crore Families",
            "benefit": "₹25 Lakh health cover",
            "icon": "stethoscope",
            "portal_url": "https://chiranjeevi.rajasthan.gov.in",
            "tags": ["health", "insurance"],
            "is_new": True,
            "eligibility": "All resident families of Rajasthan",
            "age_range": "All ages",
            "income_criteria": "No income cap",
        },
        {
            "id": "gruhalakshmi",
            "name": "Gruha Lakshmi",
            "hindi_name": "गृह लक्ष्मी",
            "description": "₹2,000 monthly assistance directly to woman head of family in Karnataka.",
            "category": "women",
            "level": "state",
            "state": "Karnataka",
            "ministry": "Karnataka Government",
            "beneficiaries": "1.1 Crore Women",
            "benefit": "₹2,000 / month",
            "icon": "heart-handshake",
            "portal_url": "https://sevasindhuservices.karnataka.gov.in",
            "tags": ["money"],
            "is_new": True,
            "eligibility": "Woman head of family (BPL/APL) in Karnataka",
            "age_range": "18+",
            "income_criteria": "Non-taxpayer households",
        },
        {
            "id": "yuva",
            "name": "Mukhyamantri Yuva Udyami Vikas",
            "hindi_name": "मुख्यमंत्री युवा उद्यमी विकास",
            "description": "Interest-free loan up to ₹5 lakh for young entrepreneurs in Uttar Pradesh.",
            "category": "business",
            "level": "state",
            "state": "Uttar Pradesh",
            "ministry": "UP Government",
            "beneficiaries": "1 Lakh+ Youth",
            "benefit": "Up to ₹5 Lakh loan",
            "icon": "briefcase",
            "portal_url": "https://diupmsme.upsdc.gov.in",
            "tags": ["business", "employment", "money"],
            "is_new": True,
            "eligibility": "UP residents, 8th pass, own business plan",
            "age_range": "18 – 45",
            "income_criteria": "No income cap",
        },
        {
            "id": "berojgari",
            "name": "Berojgari Bhatta (Rajasthan)",
            "hindi_name": "बेरोजगारी भत्ता",
            "description": "Monthly unemployment allowance of ₹4,000-₹4,500 for educated unemployed youth in Rajasthan.",
            "category": "student",
            "level": "state",
            "state": "Rajasthan",
            "ministry": "Rajasthan Government",
            "beneficiaries": "2 Lakh+ Youth",
            "benefit": "₹4,000 / month",
            "icon": "hammer",
            "portal_url": "https://employment.livelihoods.rajasthan.gov.in",
            "tags": ["employment", "money"],
            "is_new": False,
            "eligibility": "Graduate unemployed youth, Rajasthan resident",
            "age_range": "21 – 30",
            "income_criteria": "Family income under ₹2 Lakh",
        },
        {
            "id": "cmss",
            "name": "CM Solar Rooftop Subsidy (Gujarat)",
            "hindi_name": "सीएम सोलर रूफटॉप सब्सिडी",
            "description": "Additional state subsidy on top of central subsidy for residential rooftop solar in Gujarat.",
            "category": "all",
            "level": "state",
            "state": "Gujarat",
            "ministry": "Gujarat Energy Dev. Agency",
            "beneficiaries": "5 Lakh+ Households",
            "benefit": "Up to 40% extra subsidy",
            "icon": "sun",
            "portal_url": "https://geda.gujarat.gov.in",
            "tags": ["solar", "housing", "money"],
            "is_new": True,
            "eligibility": "Gujarat residents with own rooftop",
            "age_range": "18+",
            "income_criteria": "No income cap",
        },
        {
            "id": "kalia",
            "name": "KALIA Scheme",
            "hindi_name": "कालिया योजना",
            "description": "Financial assistance to farmers and landless agricultural labourers in Odisha.",
            "category": "farmer",
            "level": "state",
            "state": "Odisha",
            "ministry": "Odisha Government",
            "beneficiaries": "75 Lakh+ Farmers",
            "benefit": "₹10,000 / year",
            "icon": "wheat",
            "portal_url": "https://kalia.odisha.gov.in",
            "tags": ["agriculture", "money"],
            "is_new": False,
            "eligibility": "Small/marginal farmers & landless labourers in Odisha",
            "age_range": "18+",
            "income_criteria": "Non-taxpayers",
        },
        {
            "id": "bihar_startup",
            "name": "Bihar Startup Policy",
            "hindi_name": "बिहार स्टार्टअप नीति",
            "description": "Interest-free seed funding up to ₹10 lakh for startups in Bihar. Additional grants available.",
            "category": "business",
            "level": "state",
            "state": "Bihar",
            "ministry": "Bihar Industries Dept.",
            "beneficiaries": "8,000+ Startups",
            "benefit": "Up to ₹10 Lakh",
            "icon": "briefcase",
            "portal_url": "https://startup.bihar.gov.in",
            "tags": ["business", "employment", "money"],
            "is_new": True,
            "eligibility": "Bihar-based startups under 10 years old",
            "age_range": "18 – 42",
            "income_criteria": "No income cap",
        },
        {
            "id": "kcc",
            "name": "Kisan Credit Card",
            "hindi_name": "किसान क्रेडिट कार्ड",
            "description": "Short-term crop loan at 4% interest (with subsidy) up to ₹3 lakh for farmers.",
            "category": "farmer",
            "level": "central",
            "state": "All India",
            "ministry": "Ministry of Agriculture",
            "beneficiaries": "7 Crore+ Farmers",
            "benefit": "₹3 Lakh @ 4%",
            "icon": "wheat",
            "portal_url": "https://www.pmkisan.gov.in/Kcc.aspx",
            "tags": ["agriculture", "money", "business"],
            "is_new": False,
            "eligibility": "All farmers – individual/joint cultivators",
            "age_range": "18 – 75",
            "income_criteria": "No income cap",
        },
        {
            "id": "mgnrega",
            "name": "MGNREGA (Rural Employment Guarantee)",
            "hindi_name": "मनरेगा",
            "description": "Guaranteed 100 days of paid unskilled wage employment every year for every rural household that demands work.",
            "category": "all",
            "level": "central",
            "state": "All India",
            "ministry": "Ministry of Rural Development",
            "beneficiaries": "15 Crore+ Workers",
            "benefit": "100 days work / year",
            "icon": "hammer",
            "portal_url": "https://nrega.nic.in",
            "tags": ["employment", "money"],
            "is_new": False,
            "eligibility": "Adult members of any rural household willing to do unskilled manual work",
            "age_range": "18+",
            "income_criteria": "No income cap",
        },
        {
            "id": "svanidhi",
            "name": "PM SVANidhi (Street Vendors)",
            "hindi_name": "पीएम स्वनिधि",
            "description": "Collateral-free working capital loan up to ₹50,000 in three tranches for urban street vendors, with interest subsidy and cashback.",
            "category": "business",
            "level": "central",
            "state": "All India",
            "ministry": "Ministry of Housing & Urban Affairs",
            "beneficiaries": "85 Lakh+ Vendors",
            "benefit": "Up to ₹50,000 loan",
            "icon": "briefcase",
            "portal_url": "https://pmsvanidhi.mohua.gov.in",
            "tags": ["business", "money", "employment"],
            "is_new": False,
            "eligibility": "Urban street vendors with vending certificate / ID",
            "age_range": "18+",
            "income_criteria": "No income cap",
        },
        {
            "id": "vishwakarma",
            "name": "PM Vishwakarma Yojana",
            "hindi_name": "पीएम विश्वकर्मा योजना",
            "description": "Toolkit incentive of ₹15,000, skill training with ₹500/day stipend and collateral-free loan up to ₹3 lakh at 5% for traditional artisans and craftspeople.",
            "category": "business",
            "level": "central",
            "state": "All India",
            "ministry": "Ministry of MSME",
            "beneficiaries": "18 Traditional Trades",
            "benefit": "₹15k toolkit + ₹3 L loan",
            "icon": "hammer",
            "portal_url": "https://pmvishwakarma.gov.in",
            "tags": ["business", "employment", "money"],
            "is_new": True,
            "eligibility": "Artisans in 18 recognised trades (carpenter, tailor, potter, blacksmith etc.)",
            "age_range": "18+",
            "income_criteria": "No income cap",
        },
        {
            "id": "pmegp",
            "name": "PMEGP – Employment Generation",
            "hindi_name": "पीएमईजीपी",
            "description": "Credit-linked subsidy of 15%–35% on project cost up to ₹50 lakh (manufacturing) / ₹20 lakh (services) for new micro-enterprises.",
            "category": "business",
            "level": "central",
            "state": "All India",
            "ministry": "Ministry of MSME",
            "beneficiaries": "9 Lakh+ Units",
            "benefit": "Up to ₹17.5 L subsidy",
            "icon": "briefcase",
            "portal_url": "https://www.kviconline.gov.in/pmegpeportal",
            "tags": ["business", "employment", "money"],
            "is_new": False,
            "eligibility": "Individuals 18+, SHGs, institutions setting up new micro units",
            "age_range": "18+",
            "income_criteria": "No income cap",
        },
        {
            "id": "startupindia",
            "name": "Startup India Seed Fund Scheme",
            "hindi_name": "स्टार्टअप इंडिया सीड फंड",
            "description": "Grant up to ₹20 lakh for proof-of-concept and up to ₹50 lakh for market entry through selected incubators for DPIIT-recognised startups.",
            "category": "business",
            "level": "central",
            "state": "All India",
            "ministry": "DPIIT, Ministry of Commerce",
            "beneficiaries": "3,600+ Startups",
            "benefit": "Up to ₹50 Lakh funding",
            "icon": "sparkles",
            "portal_url": "https://seedfund.startupindia.gov.in",
            "tags": ["business", "money", "employment"],
            "is_new": True,
            "eligibility": "DPIIT-recognised startup, under 2 years old, applying through incubator",
            "age_range": "18+",
            "income_criteria": "No income cap",
        },
        {
            "id": "ddu_gky",
            "name": "DDU-GKY (Rural Youth Skills)",
            "hindi_name": "डीडीयू-जीकेवाई",
            "description": "Fully funded skill training with placement assistance for rural poor youth. Free training, boarding & post-placement support.",
            "category": "student",
            "level": "central",
            "state": "All India",
            "ministry": "Ministry of Rural Development",
            "beneficiaries": "14 Lakh+ Trained",
            "benefit": "Free training + job",
            "icon": "graduation-cap",
            "portal_url": "https://ddugky.gov.in",
            "tags": ["employment", "education"],
            "is_new": False,
            "eligibility": "Rural youth from poor households",
            "age_range": "15 – 35",
            "income_criteria": "Poor rural households",
        },
        {
            "id": "bbbp",
            "name": "Beti Bachao Beti Padhao",
            "hindi_name": "बेटी बचाओ बेटी पढ़ाओ",
            "description": "National campaign for the survival, protection and education of the girl child, linked with scholarships and health schemes.",
            "category": "women",
            "level": "central",
            "state": "All India",
            "ministry": "Ministry of Women & Child Dev.",
            "beneficiaries": "All Girl Children",
            "benefit": "Awareness + linked benefits",
            "icon": "heart-handshake",
            "portal_url": "https://wcd.nic.in/bbbp-schemes",
            "tags": ["education", "health"],
            "is_new": False,
            "eligibility": "Girl children and their families",
            "age_range": "0 – 18",
            "income_criteria": "No income cap",
        },
        {
            "id": "osc",
            "name": "One Stop Centre (Sakhi)",
            "hindi_name": "वन स्टॉप सेंटर (सखी)",
            "description": "Integrated support for women affected by violence – shelter, police, medical, legal aid and counselling under one roof, 24×7.",
            "category": "women",
            "level": "central",
            "state": "All India",
            "ministry": "Ministry of Women & Child Dev.",
            "beneficiaries": "800+ Centres",
            "benefit": "Free 24×7 support",
            "icon": "shield-check",
            "portal_url": "https://wcd.nic.in/schemes/one-stop-centre-scheme-1",
            "tags": ["health", "employment"],
            "is_new": False,
            "eligibility": "Any woman affected by violence, irrespective of age",
            "age_range": "All ages",
            "income_criteria": "No income cap",
        },
        {
            "id": "lakhpati",
            "name": "Lakhpati Didi Yojana",
            "hindi_name": "लखपति दीदी योजना",
            "description": "Skill training, credit access and market linkage aimed at helping women SHG members earn at least ₹1 lakh per year sustainably.",
            "category": "women",
            "level": "central",
            "state": "All India",
            "ministry": "Ministry of Rural Development",
            "beneficiaries": "3 Crore Target",
            "benefit": "₹1 Lakh+ / year income",
            "icon": "heart-handshake",
            "portal_url": "https://aajeevika.gov.in",
            "tags": ["employment", "money", "business"],
            "is_new": True,
            "eligibility": "Women members of Self-Help Groups (SHGs)",
            "age_range": "18+",
            "income_criteria": "Low-income rural households",
        },
        {
            "id": "nsap_oap",
            "name": "Indira Gandhi National Old Age Pension",
            "hindi_name": "वृद्धावस्था पेंशन",
            "description": "Monthly pension of ₹200 (60-79) and ₹500 (80+) for BPL senior citizens under National Social Assistance Programme.",
            "category": "senior",
            "level": "central",
            "state": "All India",
            "ministry": "Ministry of Rural Development",
            "beneficiaries": "2.2 Crore+ Seniors",
            "benefit": "₹200 – ₹500 / month",
            "icon": "piggy-bank",
            "portal_url": "https://nsap.nic.in",
            "tags": ["pension", "money"],
            "is_new": False,
            "eligibility": "BPL senior citizens",
            "age_range": "60+",
            "income_criteria": "BPL only",
        },
        {
            "id": "nsap_widow",
            "name": "Indira Gandhi Widow Pension",
            "hindi_name": "विधवा पेंशन",
            "description": "Monthly pension of ₹300 (40-79) and ₹500 (80+) for widows from BPL households under NSAP.",
            "category": "women",
            "level": "central",
            "state": "All India",
            "ministry": "Ministry of Rural Development",
            "beneficiaries": "70 Lakh+ Widows",
            "benefit": "₹300 – ₹500 / month",
            "icon": "piggy-bank",
            "portal_url": "https://nsap.nic.in",
            "tags": ["pension", "money"],
            "is_new": False,
            "eligibility": "Widows from BPL households",
            "age_range": "40+",
            "income_criteria": "BPL only",
        },
        {
            "id": "nsap_disabled",
            "name": "Indira Gandhi Disability Pension",
            "hindi_name": "दिव्यांग पेंशन",
            "description": "Monthly pension of ₹300 (18-79) and ₹500 (80+) for persons with 80%+ disability from BPL households.",
            "category": "all",
            "level": "central",
            "state": "All India",
            "ministry": "Ministry of Rural Development",
            "beneficiaries": "10 Lakh+ Beneficiaries",
            "benefit": "₹300 – ₹500 / month",
            "icon": "shield-check",
            "portal_url": "https://nsap.nic.in",
            "tags": ["pension", "money", "health"],
            "is_new": False,
            "eligibility": "Persons with 80%+ disability from BPL households",
            "age_range": "18+",
            "income_criteria": "BPL only",
        },
        {
            "id": "adip",
            "name": "ADIP – Aids for Divyangjan",
            "hindi_name": "एडीआईपी योजना",
            "description": "Free / subsidised assistive devices – hearing aids, prosthetics, wheelchairs, motorised tricycles – for persons with disabilities.",
            "category": "all",
            "level": "central",
            "state": "All India",
            "ministry": "Ministry of Social Justice",
            "beneficiaries": "25 Lakh+ Assisted",
            "benefit": "Free assistive devices",
            "icon": "shield-check",
            "portal_url": "https://disabilityaffairs.gov.in",
            "tags": ["health", "money"],
            "is_new": False,
            "eligibility": "Persons with 40%+ disability, income under ₹30k/month",
            "age_range": "All ages",
            "income_criteria": "Family income under ₹30,000 / month",
        },
        {
            "id": "saksham",
            "name": "AICTE Saksham Scholarship (Divyangjan)",
            "hindi_name": "सक्षम छात्रवृत्ति",
            "description": "Scholarship of ₹50,000 per year plus ₹30,000 contingency for differently-abled students in AICTE-approved technical courses.",
            "category": "student",
            "level": "central",
            "state": "All India",
            "ministry": "Ministry of Education",
            "beneficiaries": "1,000+ Students / yr",
            "benefit": "₹50,000 / year",
            "icon": "graduation-cap",
            "portal_url": "https://www.aicte-india.org",
            "tags": ["education", "money"],
            "is_new": False,
            "eligibility": "Differently-abled students in AICTE technical courses",
            "age_range": "17 – 30",
            "income_criteria": "Family income under ₹8 Lakh",
        },
        {
            "id": "post_matric",
            "name": "Post-Matric Scholarship (SC / ST / OBC)",
            "hindi_name": "पोस्ट-मैट्रिक छात्रवृत्ति",
            "description": "Financial assistance for SC / ST / OBC students studying in Class 11 and above – covers fees and maintenance allowance.",
            "category": "student",
            "level": "central",
            "state": "All India",
            "ministry": "Ministry of Social Justice",
            "beneficiaries": "70 Lakh+ Students",
            "benefit": "Fees + monthly allowance",
            "icon": "graduation-cap",
            "portal_url": "https://scholarships.gov.in",
            "tags": ["education", "money"],
            "is_new": False,
            "eligibility": "SC / ST / OBC students in Class 11 or above",
            "age_range": "15+",
            "income_criteria": "Family income under ₹2.5 Lakh (SC/ST) / ₹1.5 L (OBC)",
        },
        {
            "id": "pm_yasasvi",
            "name": "PM Young Achievers – National Fellowship",
            "hindi_name": "पीएम राष्ट्रीय फेलोशिप",
            "description": "Fellowship for M.Phil / PhD scholars from SC, OBC, EBC and DNT communities at UGC rates.",
            "category": "student",
            "level": "central",
            "state": "All India",
            "ministry": "Ministry of Social Justice",
            "beneficiaries": "2,000+ Scholars",
            "benefit": "₹31,000 – ₹35,000 / month",
            "icon": "graduation-cap",
            "portal_url": "https://pmnf.ugcnet.nta.nic.in",
            "tags": ["education", "money"],
            "is_new": True,
            "eligibility": "SC / OBC / EBC / DNT researchers pursuing M.Phil / PhD",
            "age_range": "21 – 35",
            "income_criteria": "Family income under ₹6 Lakh",
        },
        {
            "id": "samagra",
            "name": "Samagra Shiksha Abhiyan",
            "hindi_name": "समग्र शिक्षा अभियान",
            "description": "Integrated school education programme – free uniforms, textbooks, bicycles and infrastructure support from pre-school to Class 12.",
            "category": "student",
            "level": "central",
            "state": "All India",
            "ministry": "Ministry of Education",
            "beneficiaries": "15 Crore+ Students",
            "benefit": "Free schooling support",
            "icon": "book-open",
            "portal_url": "https://samagra.education.gov.in",
            "tags": ["education"],
            "is_new": False,
            "eligibility": "Students in government / aided schools",
            "age_range": "3 – 18",
            "income_criteria": "No income cap",
        },
        {
            "id": "pm_poshan",
            "name": "PM POSHAN (Mid-Day Meal)",
            "hindi_name": "पीएम पोषण",
            "description": "Free hot cooked mid-day meal for every child in Class 1–8 in government and aided schools, plus Balvatika.",
            "category": "student",
            "level": "central",
            "state": "All India",
            "ministry": "Ministry of Education",
            "beneficiaries": "11.8 Crore Children",
            "benefit": "Free daily meal",
            "icon": "wheat",
            "portal_url": "https://pmposhan.education.gov.in",
            "tags": ["education"],
            "is_new": False,
            "eligibility": "Students in classes 1–8 in government / aided schools",
            "age_range": "3 – 14",
            "income_criteria": "No income cap",
        },
        {
            "id": "nfsa",
            "name": "National Food Security Act (Ration)",
            "hindi_name": "राष्ट्रीय खाद्य सुरक्षा",
            "description": "Subsidised food grains at ₹2/kg wheat and ₹3/kg rice through fair-price shops for 80 crore priority households.",
            "category": "all",
            "level": "central",
            "state": "All India",
            "ministry": "Ministry of Consumer Affairs, Food & PD",
            "beneficiaries": "80 Crore People",
            "benefit": "Subsidised food grain",
            "icon": "wheat",
            "portal_url": "https://nfsa.gov.in",
            "tags": ["money", "agriculture"],
            "is_new": False,
            "eligibility": "Priority Household (PHH) & Antyodaya (AAY) ration card holders",
            "age_range": "All ages",
            "income_criteria": "BPL / low-income households",
        },
        {
            "id": "aay",
            "name": "Antyodaya Anna Yojana",
            "hindi_name": "अंत्योदय अन्न योजना",
            "description": "35 kg foodgrains per family per month at highly subsidised rates for the poorest of the poor households.",
            "category": "all",
            "level": "central",
            "state": "All India",
            "ministry": "Ministry of Consumer Affairs, Food & PD",
            "beneficiaries": "2.5 Crore Families",
            "benefit": "35 kg food / month",
            "icon": "wheat",
            "portal_url": "https://nfsa.gov.in",
            "tags": ["money"],
            "is_new": False,
            "eligibility": "Poorest of the poor as identified by state governments",
            "age_range": "All ages",
            "income_criteria": "AAY category",
        },
        {
            "id": "pmgkay",
            "name": "PM Garib Kalyan Anna Yojana",
            "hindi_name": "पीएम गरीब कल्याण अन्न योजना",
            "description": "Free 5 kg foodgrains per person per month, over and above regular NFSA entitlement, to priority households.",
            "category": "all",
            "level": "central",
            "state": "All India",
            "ministry": "Ministry of Consumer Affairs, Food & PD",
            "beneficiaries": "80 Crore People",
            "benefit": "Free 5 kg / person / month",
            "icon": "wheat",
            "portal_url": "https://dfpd.gov.in",
            "tags": ["money"],
            "is_new": False,
            "eligibility": "NFSA priority household ration card holders",
            "age_range": "All ages",
            "income_criteria": "BPL / low-income households",
        },
        {
            "id": "jsy",
            "name": "Janani Suraksha Yojana",
            "hindi_name": "जननी सुरक्षा योजना",
            "description": "Cash assistance of ₹700–₹1,400 to pregnant women for institutional delivery, promoting safe motherhood.",
            "category": "women",
            "level": "central",
            "state": "All India",
            "ministry": "Ministry of Health & FW",
            "beneficiaries": "1 Crore+ / year",
            "benefit": "₹700 – ₹1,400",
            "icon": "stethoscope",
            "portal_url": "https://nhm.gov.in",
            "tags": ["health", "money"],
            "is_new": False,
            "eligibility": "Pregnant women delivering in a public health facility",
            "age_range": "19+",
            "income_criteria": "BPL / SC / ST prioritised",
        },
        {
            "id": "poshan",
            "name": "POSHAN Abhiyaan",
            "hindi_name": "पोषण अभियान",
            "description": "Nutrition mission for children under 6, pregnant women and lactating mothers – supplementary nutrition and monitoring.",
            "category": "women",
            "level": "central",
            "state": "All India",
            "ministry": "Ministry of Women & Child Dev.",
            "beneficiaries": "10 Crore+ Beneficiaries",
            "benefit": "Supplementary nutrition",
            "icon": "heart-handshake",
            "portal_url": "https://poshanabhiyaan.gov.in",
            "tags": ["health"],
            "is_new": False,
            "eligibility": "Children 0–6, pregnant women, lactating mothers, adolescent girls",
            "age_range": "0 – 19",
            "income_criteria": "No income cap",
        },
        {
            "id": "aayushman_wc",
            "name": "Ayushman Arogya Mandir (HWC)",
            "hindi_name": "आयुष्मान आरोग्य मंदिर",
            "description": "Free primary healthcare, diagnostics, essential medicines and screening for NCDs at 1.6 lakh Health & Wellness Centres.",
            "category": "all",
            "level": "central",
            "state": "All India",
            "ministry": "Ministry of Health & FW",
            "beneficiaries": "1.6 Lakh Centres",
            "benefit": "Free primary care",
            "icon": "stethoscope",
            "portal_url": "https://ab-hwc.nhp.gov.in",
            "tags": ["health"],
            "is_new": True,
            "eligibility": "All citizens – walk-in access",
            "age_range": "All ages",
            "income_criteria": "No income cap",
        },
        {
            "id": "soil_health",
            "name": "Soil Health Card",
            "hindi_name": "मृदा स्वास्थ्य कार्ड",
            "description": "Free soil testing every two years and a personalised card with fertiliser and nutrient recommendations for every farmer.",
            "category": "farmer",
            "level": "central",
            "state": "All India",
            "ministry": "Ministry of Agriculture",
            "beneficiaries": "23 Crore+ Cards",
            "benefit": "Free soil card",
            "icon": "sprout",
            "portal_url": "https://soilhealth.dac.gov.in",
            "tags": ["agriculture"],
            "is_new": False,
            "eligibility": "All farmers with cultivable land",
            "age_range": "18+",
            "income_criteria": "No income cap",
        },
        {
            "id": "pmksy",
            "name": "PM Krishi Sinchayee Yojana",
            "hindi_name": "पीएम कृषि सिंचाई योजना",
            "description": "Assistance for micro-irrigation (drip / sprinkler), farm ponds and watershed development – subsidy up to 55%.",
            "category": "farmer",
            "level": "central",
            "state": "All India",
            "ministry": "Ministry of Agriculture",
            "beneficiaries": "75 Lakh+ Farmers",
            "benefit": "Up to 55% subsidy",
            "icon": "sprout",
            "portal_url": "https://pmksy.gov.in",
            "tags": ["agriculture", "money"],
            "is_new": False,
            "eligibility": "Farmers with own cultivable land",
            "age_range": "18+",
            "income_criteria": "No income cap",
        },
        {
            "id": "enam",
            "name": "e-NAM (National Agri Market)",
            "hindi_name": "ई-नाम",
            "description": "Pan-India electronic trading portal linking APMC mandis – transparent price discovery for farmers.",
            "category": "farmer",
            "level": "central",
            "state": "All India",
            "ministry": "Ministry of Agriculture",
            "beneficiaries": "1.7 Crore Farmers",
            "benefit": "Online mandi trading",
            "icon": "sprout",
            "portal_url": "https://www.enam.gov.in",
            "tags": ["agriculture", "business"],
            "is_new": False,
            "eligibility": "Registered farmers / traders / FPOs",
            "age_range": "18+",
            "income_criteria": "No income cap",
        },
        {
            "id": "pmfme",
            "name": "PMFME (Micro Food Enterprises)",
            "hindi_name": "पीएमएफएमई",
            "description": "35% credit-linked subsidy up to ₹10 lakh for individuals / SHGs to set up or upgrade micro food processing units.",
            "category": "business",
            "level": "central",
            "state": "All India",
            "ministry": "Ministry of Food Processing Industries",
            "beneficiaries": "2 Lakh+ Units",
            "benefit": "Up to ₹10 L subsidy",
            "icon": "wheat",
            "portal_url": "https://pmfme.mofpi.gov.in",
            "tags": ["business", "agriculture", "money"],
            "is_new": True,
            "eligibility": "Existing / new micro food processing units, FPOs & SHGs",
            "age_range": "18+",
            "income_criteria": "No income cap",
        },
        {
            "id": "pmmsy",
            "name": "PM Matsya Sampada Yojana",
            "hindi_name": "पीएम मत्स्य संपदा योजना",
            "description": "Subsidy up to 60% for women / SC / ST fishers and 40% for others on boats, feed, cold chain and aquaculture units.",
            "category": "farmer",
            "level": "central",
            "state": "All India",
            "ministry": "Ministry of Fisheries",
            "beneficiaries": "55 Lakh+ Fishers",
            "benefit": "Up to 60% subsidy",
            "icon": "sprout",
            "portal_url": "https://pmmsy.dof.gov.in",
            "tags": ["agriculture", "business", "money"],
            "is_new": True,
            "eligibility": "Fishers, fish farmers, SHGs, FPOs, cooperatives",
            "age_range": "18+",
            "income_criteria": "No income cap",
        },
        {
            "id": "fame",
            "name": "FAME India – EV Subsidy",
            "hindi_name": "फेम इंडिया योजना",
            "description": "Demand incentive for buying electric two-, three- and four-wheelers plus charging infrastructure support.",
            "category": "all",
            "level": "central",
            "state": "All India",
            "ministry": "Ministry of Heavy Industries",
            "beneficiaries": "15 Lakh+ EVs",
            "benefit": "Up to ₹1.5 L incentive",
            "icon": "sun",
            "portal_url": "https://heavyindustries.gov.in/fame-ii",
            "tags": ["solar", "money"],
            "is_new": True,
            "eligibility": "Buyers of approved electric vehicles",
            "age_range": "18+",
            "income_criteria": "No income cap",
        },
        {
            "id": "saubhagya",
            "name": "Saubhagya (Household Electrification)",
            "hindi_name": "सौभाग्य योजना",
            "description": "Free last-mile electricity connection to unconnected households in rural and poor urban areas.",
            "category": "all",
            "level": "central",
            "state": "All India",
            "ministry": "Ministry of Power",
            "beneficiaries": "2.8 Crore Households",
            "benefit": "Free connection",
            "icon": "sun",
            "portal_url": "https://saubhagya.gov.in",
            "tags": ["housing", "solar"],
            "is_new": False,
            "eligibility": "Unelectrified households as per SECC-2011",
            "age_range": "18+",
            "income_criteria": "Poor households",
        },
        {
            "id": "pmgsy",
            "name": "PM Gram Sadak Yojana",
            "hindi_name": "पीएम ग्राम सड़क योजना",
            "description": "All-weather road connectivity to unconnected rural habitations – enabling access to markets, schools and hospitals.",
            "category": "all",
            "level": "central",
            "state": "All India",
            "ministry": "Ministry of Rural Development",
            "beneficiaries": "1.8 Lakh Habitations",
            "benefit": "All-weather roads",
            "icon": "map",
            "portal_url": "https://pmgsy.nic.in",
            "tags": ["housing", "employment"],
            "is_new": False,
            "eligibility": "Rural habitations without paved road access",
            "age_range": "All ages",
            "income_criteria": "No income cap",
        },
        {
            "id": "swachh",
            "name": "Swachh Bharat Mission – Grameen",
            "hindi_name": "स्वच्छ भारत मिशन",
            "description": "Financial assistance of ₹12,000 to eligible rural households for constructing an individual household toilet.",
            "category": "all",
            "level": "central",
            "state": "All India",
            "ministry": "Ministry of Jal Shakti",
            "beneficiaries": "11 Crore Toilets",
            "benefit": "₹12,000 / toilet",
            "icon": "home",
            "portal_url": "https://swachhbharatmission.gov.in",
            "tags": ["housing", "health", "money"],
            "is_new": False,
            "eligibility": "Rural households without an individual toilet",
            "age_range": "18+",
            "income_criteria": "No income cap",
        },
        {
            "id": "jaljeevan",
            "name": "Jal Jeevan Mission (Har Ghar Jal)",
            "hindi_name": "जल जीवन मिशन",
            "description": "Piped tap water connection to every rural household – free connection for eligible SC / ST / BPL families.",
            "category": "all",
            "level": "central",
            "state": "All India",
            "ministry": "Ministry of Jal Shakti",
            "beneficiaries": "15 Crore+ Households",
            "benefit": "Piped tap water",
            "icon": "home",
            "portal_url": "https://jaljeevanmission.gov.in",
            "tags": ["housing", "health"],
            "is_new": False,
            "eligibility": "Rural households without functional tap connection",
            "age_range": "All ages",
            "income_criteria": "No income cap",
        },
        {
            "id": "nps_vatsalya",
            "name": "NPS Vatsalya (Child Pension)",
            "hindi_name": "एनपीएस वात्सल्य",
            "description": "Parents / guardians can open a pension account for children (0–18) and start disciplined retirement savings early.",
            "category": "all",
            "level": "central",
            "state": "All India",
            "ministry": "Ministry of Finance",
            "beneficiaries": "Children 0 – 18",
            "benefit": "Long-term pension savings",
            "icon": "piggy-bank",
            "portal_url": "https://enps.nsdl.com",
            "tags": ["pension", "money"],
            "is_new": True,
            "eligibility": "Parents / guardians of a minor Indian citizen",
            "age_range": "0 – 18",
            "income_criteria": "No income cap",
        },
        {
            "id": "nps",
            "name": "National Pension System (NPS)",
            "hindi_name": "राष्ट्रीय पेंशन प्रणाली",
            "description": "Voluntary long-term retirement savings with market-linked returns and additional ₹50,000 tax benefit under 80CCD(1B).",
            "category": "all",
            "level": "central",
            "state": "All India",
            "ministry": "Ministry of Finance",
            "beneficiaries": "7 Crore+ Subscribers",
            "benefit": "Market-linked pension",
            "icon": "piggy-bank",
            "portal_url": "https://www.npscra.nsdl.co.in",
            "tags": ["pension", "money"],
            "is_new": False,
            "eligibility": "Any Indian citizen (resident or NRI)",
            "age_range": "18 – 70",
            "income_criteria": "No income cap",
        },
        {
            "id": "jandhan",
            "name": "PM Jan Dhan Yojana",
            "hindi_name": "पीएम जन धन योजना",
            "description": "Zero-balance savings account with free RuPay debit card, ₹2 lakh accident cover and overdraft up to ₹10,000.",
            "category": "all",
            "level": "central",
            "state": "All India",
            "ministry": "Ministry of Finance",
            "beneficiaries": "52 Crore+ Accounts",
            "benefit": "Free account + ₹2 L cover",
            "icon": "piggy-bank",
            "portal_url": "https://pmjdy.gov.in",
            "tags": ["money", "insurance"],
            "is_new": False,
            "eligibility": "Any Indian citizen without a bank account",
            "age_range": "10+",
            "income_criteria": "No income cap",
        },
        {
            "id": "drone_didi",
            "name": "Namo Drone Didi",
            "hindi_name": "नमो ड्रोन दीदी",
            "description": "Grant of ₹8 lakh to 15,000 women SHGs to buy drones for renting to farmers – fertiliser and pesticide spraying.",
            "category": "women",
            "level": "central",
            "state": "All India",
            "ministry": "Ministry of Rural Development",
            "beneficiaries": "15,000 Women SHGs",
            "benefit": "Up to ₹8 Lakh grant",
            "icon": "sparkles",
            "portal_url": "https://drone.gov.in",
            "tags": ["business", "agriculture", "employment"],
            "is_new": True,
            "eligibility": "Progressive women SHGs shortlisted for drone operations",
            "age_range": "18 – 45",
            "income_criteria": "No income cap",
        },
        {
            "id": "kanya_sumangala",
            "name": "Mukhyamantri Kanya Sumangala",
            "hindi_name": "मुख्यमंत्री कन्या सुमंगला",
            "description": "₹25,000 in staggered instalments across six milestones – from birth to graduation – for girls in Uttar Pradesh.",
            "category": "women",
            "level": "state",
            "state": "Uttar Pradesh",
            "ministry": "UP Women & Child Welfare",
            "beneficiaries": "16 Lakh+ Girls",
            "benefit": "₹25,000 total",
            "icon": "heart-handshake",
            "portal_url": "https://mksy.up.gov.in",
            "tags": ["education", "money"],
            "is_new": False,
            "eligibility": "Girl child born in a UP resident family",
            "age_range": "0 – 21",
            "income_criteria": "Family income under ₹3 Lakh",
        },
        {
            "id": "kalaignar",
            "name": "Kalaignar Magalir Urimai Thogai",
            "hindi_name": "कलैगनार मगलिर उरिमै थोगै",
            "description": "₹1,000 per month directly transferred to eligible women heads of family in Tamil Nadu.",
            "category": "women",
            "level": "state",
            "state": "Tamil Nadu",
            "ministry": "TN Government",
            "beneficiaries": "1.15 Crore Women",
            "benefit": "₹1,000 / month",
            "icon": "heart-handshake",
            "portal_url": "https://kmut.tn.gov.in",
            "tags": ["money"],
            "is_new": True,
            "eligibility": "Woman head of family resident in Tamil Nadu",
            "age_range": "21+",
            "income_criteria": "Non-taxpayer households",
        },
        {
            "id": "orunodoi",
            "name": "Orunodoi (Assam)",
            "hindi_name": "अरुणोदय",
            "description": "₹1,250 per month direct benefit transfer to woman head of family in Assam – for food, medicine and essentials.",
            "category": "women",
            "level": "state",
            "state": "Assam",
            "ministry": "Assam Finance Dept.",
            "beneficiaries": "25 Lakh+ Women",
            "benefit": "₹1,250 / month",
            "icon": "heart-handshake",
            "portal_url": "https://orunodoi.assam.gov.in",
            "tags": ["money", "health"],
            "is_new": True,
            "eligibility": "Woman head of eligible family resident in Assam",
            "age_range": "18+",
            "income_criteria": "Family income under ₹2 Lakh",
        },
        {
            "id": "parivar_pehchan",
            "name": "Parivar Pehchan Patra (Haryana)",
            "hindi_name": "परिवार पहचान पत्र",
            "description": "Family ID that auto-links Haryana residents to eligible pension, ration, scholarship and welfare schemes.",
            "category": "all",
            "level": "state",
            "state": "Haryana",
            "ministry": "Haryana Government",
            "beneficiaries": "70 Lakh+ Families",
            "benefit": "Auto scheme linkage",
            "icon": "shield-check",
            "portal_url": "https://meraparivar.haryana.gov.in",
            "tags": ["money", "pension", "education"],
            "is_new": False,
            "eligibility": "All resident families of Haryana",
            "age_range": "All ages",
            "income_criteria": "No income cap",
        },
        {
            "id": "mahila_samman",
            "name": "Mukhyamantri Mahila Samman (Delhi)",
            "hindi_name": "मुख्यमंत्री महिला सम्मान",
            "description": "₹1,000 per month to eligible women residents of Delhi (subject to state notification).",
            "category": "women",
            "level": "state",
            "state": "Delhi",
            "ministry": "Delhi Government",
            "beneficiaries": "45 Lakh Women",
            "benefit": "₹1,000 / month",
            "icon": "heart-handshake",
            "portal_url": "https://delhi.gov.in",
            "tags": ["money"],
            "is_new": True,
            "eligibility": "Adult women residents of Delhi (non-taxpayer)",
            "age_range": "18+",
            "income_criteria": "Non-taxpayer households",
        },
        {
            "id": "karunya",
            "name": "Karunya Health Scheme (Kerala)",
            "hindi_name": "करुण्य स्वास्थ्य योजना",
            "description": "Financial help for treatment of cancer, kidney, heart and other critical diseases for BPL families in Kerala.",
            "category": "all",
            "level": "state",
            "state": "Kerala",
            "ministry": "Kerala Government",
            "beneficiaries": "8 Lakh+ Patients",
            "benefit": "Critical illness cover",
            "icon": "stethoscope",
            "portal_url": "https://sam.kerala.gov.in",
            "tags": ["health", "insurance"],
            "is_new": False,
            "eligibility": "BPL residents of Kerala needing critical treatment",
            "age_range": "All ages",
            "income_criteria": "BPL / low-income families",
        },
        {
            "id": "himcare",
            "name": "HIMCARE (Himachal Pradesh)",
            "hindi_name": "हिमकेयर",
            "description": "Cashless hospitalisation cover up to ₹5 lakh per family per year for HP residents not covered under PM-JAY.",
            "category": "all",
            "level": "state",
            "state": "Himachal Pradesh",
            "ministry": "HP Health Dept.",
            "beneficiaries": "5.7 Lakh Families",
            "benefit": "₹5 Lakh cover",
            "icon": "stethoscope",
            "portal_url": "https://hpsbys.in",
            "tags": ["health", "insurance"],
            "is_new": False,
            "eligibility": "HP resident families not covered under PM-JAY",
            "age_range": "All ages",
            "income_criteria": "Premium varies by income category",
        },
        {
            "id": "biju_swasthya",
            "name": "Biju Swasthya Kalyan Yojana (Odisha)",
            "hindi_name": "बीजू स्वास्थ्य कल्याण योजना",
            "description": "Cashless treatment up to ₹5 lakh per family per year (₹10 lakh for women) at empanelled hospitals in Odisha.",
            "category": "all",
            "level": "state",
            "state": "Odisha",
            "ministry": "Odisha Government",
            "beneficiaries": "96 Lakh Families",
            "benefit": "Up to ₹10 L cover",
            "icon": "stethoscope",
            "portal_url": "https://www.bsky.odisha.gov.in",
            "tags": ["health", "insurance"],
            "is_new": False,
            "eligibility": "Odisha resident families with income under ₹1.2 L (rural) / ₹1.8 L (urban)",
            "age_range": "All ages",
            "income_criteria": "Low-income families",
        },
        {
            "id": "amma_vodi",
            "name": "Jagananna Amma Vodi (Andhra Pradesh)",
            "hindi_name": "जगन्ना अम्मा वोडी",
            "description": "₹15,000 per year to mothers / guardians who send children to school – classes 1 to 12, government or private.",
            "category": "women",
            "level": "state",
            "state": "Andhra Pradesh",
            "ministry": "AP Government",
            "beneficiaries": "45 Lakh+ Mothers",
            "benefit": "₹15,000 / year",
            "icon": "graduation-cap",
            "portal_url": "https://jaganannaammavodi.ap.gov.in",
            "tags": ["education", "money"],
            "is_new": False,
            "eligibility": "Mothers of school-going children (Class 1–12) in AP",
            "age_range": "6 – 18 (child)",
            "income_criteria": "BPL / eligible families",
        },
        {
            "id": "rajiv_nyay",
            "name": "Rajiv Gandhi Kisan Nyay Yojana",
            "hindi_name": "राजीव गांधी किसान न्याय योजना",
            "description": "Direct input subsidy to Chhattisgarh farmers – differential paid over MSP for notified crops.",
            "category": "farmer",
            "level": "state",
            "state": "Chhattisgarh",
            "ministry": "CG Government",
            "beneficiaries": "24 Lakh+ Farmers",
            "benefit": "Input subsidy / acre",
            "icon": "wheat",
            "portal_url": "https://rgkny.cg.nic.in",
            "tags": ["agriculture", "money"],
            "is_new": False,
            "eligibility": "Registered farmers in Chhattisgarh growing notified crops",
            "age_range": "18+",
            "income_criteria": "No income cap",
        },
        {
            "id": "mmkvvy",
            "name": "Mukhyamantri Kanya Vivah (Jharkhand)",
            "hindi_name": "मुख्यमंत्री कन्या विवाह",
            "description": "₹30,000 financial assistance for the marriage of daughters from BPL families in Jharkhand.",
            "category": "women",
            "level": "state",
            "state": "Jharkhand",
            "ministry": "Jharkhand Social Welfare Dept.",
            "beneficiaries": "3 Lakh+ Families",
            "benefit": "₹30,000 one-time",
            "icon": "heart-handshake",
            "portal_url": "https://socialwelfare.jharkhand.gov.in",
            "tags": ["money"],
            "is_new": False,
            "eligibility": "BPL family with adult daughter getting married",
            "age_range": "18+ (bride)",
            "income_criteria": "BPL only",
        },
        {
            "id": "vatsalya",
            "name": "Mukhyamantri Vatsalya Yojana (Uttarakhand)",
            "hindi_name": "मुख्यमंत्री वात्सल्य योजना",
            "description": "Monthly ₹3,000 support and free education / healthcare for children orphaned by COVID or otherwise, up to age 21.",
            "category": "student",
            "level": "state",
            "state": "Uttarakhand",
            "ministry": "UK Women & Child Dev.",
            "beneficiaries": "6,000+ Children",
            "benefit": "₹3,000 / month",
            "icon": "heart-handshake",
            "portal_url": "https://socialwelfare.uk.gov.in",
            "tags": ["education", "money", "health"],
            "is_new": False,
            "eligibility": "Orphaned children resident in Uttarakhand",
            "age_range": "0 – 21",
            "income_criteria": "No income cap",
        },
        {
            "id": "griha_aadhar",
            "name": "Griha Aadhar (Goa)",
            "hindi_name": "गृह आधार",
            "description": "Monthly financial support (₹1,500 – ₹2,400) to homemakers in Goa to help meet rising cost of living.",
            "category": "women",
            "level": "state",
            "state": "Goa",
            "ministry": "Goa Government",
            "beneficiaries": "1.5 Lakh+ Women",
            "benefit": "Up to ₹2,400 / month",
            "icon": "heart-handshake",
            "portal_url": "https://goa.gov.in",
            "tags": ["money"],
            "is_new": False,
            "eligibility": "Married women homemakers resident in Goa for 15+ years",
            "age_range": "25+",
            "income_criteria": "Family income under ₹3 Lakh",
        },
        {
            "id": "ashirwad",
            "name": "Ashirwad Scheme (Punjab)",
            "hindi_name": "आशीर्वाद योजना",
            "description": "₹51,000 marriage assistance for daughters of SC / BC / EWS families in Punjab.",
            "category": "women",
            "level": "state",
            "state": "Punjab",
            "ministry": "Punjab SC / BC Welfare",
            "beneficiaries": "5 Lakh+ Beneficiaries",
            "benefit": "₹51,000 one-time",
            "icon": "heart-handshake",
            "portal_url": "https://punjab.gov.in",
            "tags": ["money"],
            "is_new": False,
            "eligibility": "SC / BC / EWS families in Punjab, daughter 18+",
            "age_range": "18+",
            "income_criteria": "Family income under ₹32,790 / year",
        },
        {
            "id": "ladli_beti",
            "name": "Ladli Beti Scheme (J&K)",
            "hindi_name": "लाडली बेटी योजना",
            "description": "₹1,000 monthly deposit for 14 years in the name of a girl child; final maturity payable at age 21 for education / marriage.",
            "category": "women",
            "level": "state",
            "state": "Jammu & Kashmir",
            "ministry": "J&K Social Welfare",
            "beneficiaries": "60,000+ Girls",
            "benefit": "Maturity ~ ₹6.5 Lakh",
            "icon": "heart-handshake",
            "portal_url": "https://jksocialwelfare.jk.gov.in",
            "tags": ["education", "money"],
            "is_new": False,
            "eligibility": "Girl child born to J&K resident family; annual income under ₹75,000",
            "age_range": "0 – 14",
            "income_criteria": "Family income under ₹75,000",
        },
    ]

    def _enrich_scheme(self, s: dict) -> Scheme:
        tags = s.get("tags", [])
        level = s.get("level", "central")
        cat = s.get("category", "all")
        is_new = s.get("is_new", False)

        # Standardized deadline status
        if level == "state":
            deadline_status = "varies_by_state"
            deadline_detail = "Application windows and cut-off dates vary — please check the state portal."
        elif "agriculture" in tags and cat == "farmer":
            deadline_status = "seasonal"
            deadline_detail = "Enrolment opens each Kharif (Jun–Jul) and Rabi (Oct–Dec) season."
        elif "education" in tags and cat == "student":
            deadline_status = "announced_annually"
            deadline_detail = "The application window is notified once every academic year on the portal."
        elif is_new:
            deadline_status = "ongoing"
            deadline_detail = "Applications accepted on a rolling basis — confirm current status on the portal."
        else:
            deadline_status = "ongoing"
            deadline_detail = "Open year-round — you can apply any time on the official portal."

        meta = DEADLINE_META[deadline_status]

        # Documents commonly required
        docs: list[str] = [
            "Aadhaar card",
            "Passport-size photograph",
            "Mobile number linked to Aadhaar",
            "Bank passbook or account details",
        ]
        if cat == "farmer" or "agriculture" in tags:
            docs.append("Land record (khasra / khatauni / 7-12 extract)")
        if cat == "student" or "education" in tags:
            docs.append("Latest mark sheet or bonafide certificate")
        if "money" in tags or "business" in tags or cat == "women":
            docs.append("Income certificate (if applicable)")
            docs.append("Caste certificate — SC / ST / OBC (if applicable)")
        if "housing" in tags:
            docs.append("Residence proof / ration card")
        if "health" in tags or "insurance" in tags:
            docs.append("SECC-2011 or ration card (for BPL benefits)")
        if "pension" in tags:
            docs.append("Age proof — birth or school leaving certificate")

        # Step-by-step application process (common man language)
        steps: list[str] = [
            f"Visit the official portal at {s.get('portal_url', '')}",
            "Register or log in using your Aadhaar-linked mobile number and OTP",
            "Fill in personal, address, and bank details exactly as they appear on your documents",
            "Upload clear scanned copies of the documents listed above (JPG / PDF, small size)",
            "Submit the application and note down the acknowledgement / reference number safely",
            "Track your status on the same portal or call the scheme helpline for help",
        ]

        # Source verification — official gov domains only
        url = s.get("portal_url", "")
        verified = (".gov.in" in url) or (".nic.in" in url)

        launch_year = LAUNCH_YEARS.get(s.get("id", ""), 2018)

        enriched: Scheme = {
            **s,
            "launch_year": launch_year,
            "deadline_status": deadline_status,
            "deadline_detail": deadline_detail,
            "deadline_label": meta["label"],
            "deadline_icon": meta["icon"],
            "deadline_class": meta["css"],
            "last_updated": "Reviewed this month",
            "documents": docs,
            "application_steps": steps,
            "verified_source": verified,
        }
        return enriched

    @rx.var
    def all_schemes(self) -> list[Scheme]:
        return [self._enrich_scheme(s) for s in self.schemes]

    @rx.var
    def total_schemes(self) -> int:
        return len(self.schemes)

    @rx.var
    def central_count(self) -> int:
        return len([s for s in self.schemes if s["level"] == "central"])

    @rx.var
    def state_count(self) -> int:
        return len([s for s in self.schemes if s["level"] == "state"])

    @rx.var
    def active_filter_count(self) -> int:
        n = 0
        if self.selected_category != "all":
            n += 1
        if self.selected_state != "all":
            n += 1
        if self.selected_need:
            n += 1
        if self.selected_level != "all":
            n += 1
        if self.selected_deadline != "all":
            n += 1
        if self.search_query.strip():
            n += 1
        return n

    @rx.var
    def filtered_schemes(self) -> list[Scheme]:
        result = self.all_schemes
        if self.selected_deadline != "all":
            result = [
                s
                for s in result
                if s["deadline_status"] == self.selected_deadline
            ]
        if self.selected_level != "all":
            result = [s for s in result if s["level"] == self.selected_level]
        if self.selected_category != "all":
            result = [
                s
                for s in result
                if s["category"] == self.selected_category
                or s["category"] == "all"
            ]
        if self.selected_state != "all":
            result = [
                s
                for s in result
                if s["state"] == self.selected_state
                or s["state"] == "All India"
            ]
        if self.selected_need:
            result = [s for s in result if self.selected_need in s["tags"]]
        if self.search_query.strip():
            q = self.search_query.lower()
            result = [
                s
                for s in result
                if q in s["name"].lower()
                or q in s["description"].lower()
                or q in s["hindi_name"].lower()
                or q in s["ministry"].lower()
                or any(q in t for t in s["tags"])
            ]
        if self.sort_by == "newest":
            result = sorted(result, key=lambda s: (not s["is_new"], s["name"]))
        elif self.sort_by == "name":
            result = sorted(result, key=lambda s: s["name"])
        return result

    @rx.var
    def central_schemes(self) -> list[Scheme]:
        return [s for s in self.filtered_schemes if s["level"] == "central"]

    @rx.var
    def state_schemes(self) -> list[Scheme]:
        return [s for s in self.filtered_schemes if s["level"] == "state"]

    @rx.var
    def shortlisted_schemes(self) -> list[Scheme]:
        return [s for s in self.all_schemes if s["id"] in self.shortlisted_ids]

    @rx.var
    def shortlist_count(self) -> int:
        return len(self.shortlisted_ids)

    @rx.event
    def set_search(self, q: str):
        self.search_query = q

    @rx.event
    def select_category(self, cat: str):
        self.selected_category = "all" if self.selected_category == cat else cat

    @rx.event
    def select_state(self, state: str):
        self.selected_state = "all" if self.selected_state == state else state

    @rx.event
    def select_need(self, need: str):
        self.selected_need = "" if self.selected_need == need else need

    @rx.event
    def set_level(self, level: str):
        self.selected_level = level

    @rx.event
    def set_sort(self, sort_by: str):
        self.sort_by = sort_by

    @rx.event
    def clear_all(self):
        self.search_query = ""
        self.selected_category = "all"
        self.selected_state = "all"
        self.selected_need = ""
        self.selected_level = "all"
        self.selected_deadline = "all"
        self.sort_by = "recommended"

    @rx.event
    def set_deadline_filter(self, key: str):
        self.selected_deadline = key

    @rx.event
    def toggle_expand(self, scheme_id: str):
        if scheme_id in self.expanded_ids:
            self.expanded_ids.remove(scheme_id)
        else:
            self.expanded_ids.append(scheme_id)

    @rx.event
    def toggle_admin(self):
        self.show_admin = not self.show_admin

    @rx.event
    def toggle_shortlist_drawer(self):
        self.show_shortlist = not self.show_shortlist

    @rx.event
    def toggle_shortlist(self, scheme_id: str):
        if scheme_id in self.shortlisted_ids:
            self.shortlisted_ids.remove(scheme_id)
        else:
            self.shortlisted_ids.append(scheme_id)

    @rx.event
    def clear_shortlist(self):
        self.shortlisted_ids = []

    @rx.event
    def set_admin_tab(self, tab: str):
        self.admin_tab = tab

    @rx.event
    def set_admin_search(self, q: str):
        self.admin_search = q

    @rx.event
    def set_admin_level_filter(self, level: str):
        self.admin_level_filter = level

    @rx.event
    def set_source_filter(self, key: str):
        self.source_filter = key

    @rx.event
    def set_deadline_review_filter(self, key: str):
        self.deadline_review_filter = key

    @rx.event
    def mark_scheme_verified(self, scheme_id: str):
        if scheme_id in self.verified_scheme_ids:
            self.verified_scheme_ids.remove(scheme_id)
            self._flash(
                f"Removed verification mark for {scheme_id} (local preview)."
            )
        else:
            self.verified_scheme_ids.append(scheme_id)
            if scheme_id in self.flagged_source_ids:
                self.flagged_source_ids.remove(scheme_id)
            self._flash(
                f"Marked {scheme_id} as freshly verified (local preview \u2014 not persisted)."
            )
            self.activity_log.insert(
                0,
                {
                    "id": f"a-{scheme_id}-vf",
                    "action": "Marked as verified",
                    "actor": "admin-preview",
                    "target": f"{scheme_id} \u2014 source & content re-checked",
                    "time": "Just now",
                    "icon": "badge-check",
                    "color": "text-green-700",
                    "bg": "bg-green-100 border-green-200",
                },
            )

    @rx.event
    def flag_source(self, scheme_id: str):
        if scheme_id in self.flagged_source_ids:
            self.flagged_source_ids.remove(scheme_id)
            self._flash(f"Cleared source flag for {scheme_id} (local preview).")
        else:
            self.flagged_source_ids.append(scheme_id)
            if scheme_id in self.verified_scheme_ids:
                self.verified_scheme_ids.remove(scheme_id)
            self._flash(
                f"Flagged {scheme_id} source for re-verification (local preview)."
            )
            self.activity_log.insert(
                0,
                {
                    "id": f"a-{scheme_id}-fl",
                    "action": "Flagged source",
                    "actor": "admin-preview",
                    "target": f"{scheme_id} \u2014 needs official portal re-check",
                    "time": "Just now",
                    "icon": "triangle-alert",
                    "color": "text-amber-700",
                    "bg": "bg-amber-100 border-amber-200",
                },
            )

    @rx.event
    def toggle_deadline_review(self, scheme_id: str):
        if scheme_id in self.deadline_review_ids:
            self.deadline_review_ids.remove(scheme_id)
            self._flash(
                f"Cleared deadline review flag for {scheme_id} (local preview)."
            )
        else:
            self.deadline_review_ids.append(scheme_id)
            self._flash(
                f"Marked {scheme_id} deadline for re-check (local preview)."
            )
            self.activity_log.insert(
                0,
                {
                    "id": f"a-{scheme_id}-dl",
                    "action": "Deadline review requested",
                    "actor": "admin-preview",
                    "target": f"{scheme_id} \u2014 confirm current cut-off",
                    "time": "Just now",
                    "icon": "calendar-clock",
                    "color": "text-orange-700",
                    "bg": "bg-orange-100 border-orange-200",
                },
            )

    def _flash(self, msg: str):
        self.admin_notice = msg

    @rx.event
    def dismiss_admin_notice(self):
        self.admin_notice = ""

    @rx.event
    def approve_pending(self, pid: str):
        for p in self.pending_updates:
            if p["id"] == pid:
                p["status"] = "approved"
                self._flash(
                    f"Approved update for {p['scheme_name']} (local preview — not persisted)."
                )
                self.activity_log.insert(
                    0,
                    {
                        "id": f"a-{p['id']}-ap",
                        "action": "Approved update",
                        "actor": "admin-preview",
                        "target": f"{p['scheme_name']} — {p['field'].lower()}",
                        "time": "Just now",
                        "icon": "check-circle-2",
                        "color": "text-green-700",
                        "bg": "bg-green-100 border-green-200",
                    },
                )
                break

    @rx.event
    def reject_pending(self, pid: str):
        for p in self.pending_updates:
            if p["id"] == pid:
                p["status"] = "rejected"
                self._flash(
                    f"Rejected update for {p['scheme_name']} (local preview — not persisted)."
                )
                self.activity_log.insert(
                    0,
                    {
                        "id": f"a-{p['id']}-rj",
                        "action": "Rejected update",
                        "actor": "admin-preview",
                        "target": f"{p['scheme_name']} — {p['field'].lower()}",
                        "time": "Just now",
                        "icon": "x-circle",
                        "color": "text-red-700",
                        "bg": "bg-red-100 border-red-200",
                    },
                )
                break

    @rx.event
    def approve_submission(self, sid: str):
        for r in self.review_queue:
            if r["id"] == sid:
                r["status"] = "approved"
                self._flash(
                    f"Approved submission: {r['scheme_name']} (local preview — not persisted)."
                )
                self.activity_log.insert(
                    0,
                    {
                        "id": f"a-{r['id']}-ap",
                        "action": "Approved submission",
                        "actor": "admin-preview",
                        "target": f"{r['scheme_name']} added to catalogue",
                        "time": "Just now",
                        "icon": "plus-circle",
                        "color": "text-green-700",
                        "bg": "bg-green-100 border-green-200",
                    },
                )
                break

    @rx.event
    def reject_submission(self, sid: str):
        for r in self.review_queue:
            if r["id"] == sid:
                r["status"] = "rejected"
                self._flash(
                    f"Rejected submission: {r['scheme_name']} (local preview — not persisted)."
                )
                self.activity_log.insert(
                    0,
                    {
                        "id": f"a-{r['id']}-rj",
                        "action": "Rejected submission",
                        "actor": "admin-preview",
                        "target": f"{r['scheme_name']} declined",
                        "time": "Just now",
                        "icon": "x-circle",
                        "color": "text-red-700",
                        "bg": "bg-red-100 border-red-200",
                    },
                )
                break

    @rx.var
    def pending_count(self) -> int:
        return len(
            [p for p in self.pending_updates if p["status"] == "pending"]
        )

    @rx.var
    def review_count(self) -> int:
        return len([r for r in self.review_queue if r["status"] == "pending"])

    @rx.var
    def new_schemes_count(self) -> int:
        return len([s for s in self.schemes if s["is_new"]])

    @rx.var
    def category_distribution(self) -> list[CategoryDistribution]:
        out: list[CategoryDistribution] = []
        for c in self.user_categories:
            count = len(
                [
                    s
                    for s in self.schemes
                    if s["category"] == c["key"] or s["category"] == "all"
                ]
            )
            out.append(
                {
                    "key": c["key"],
                    "label": c["label"],
                    "count": count,
                    "color": c["color"],
                    "bg": c["bg"],
                    "icon": c["icon"],
                }
            )
        return out

    @rx.var
    def state_distribution(self) -> list[dict[str, str | int]]:
        buckets: dict[str, int] = {}
        for s in self.schemes:
            if s["level"] == "state":
                buckets[s["state"]] = buckets.get(s["state"], 0) + 1
        items: list[dict[str, str | int]] = [
            {"name": k, "count": v} for k, v in buckets.items()
        ]
        items.sort(key=lambda x: -int(x["count"]))
        return items

    @rx.var
    def quality_issues(self) -> list[dict[str, str | int]]:
        issues: list[dict[str, str | int]] = []
        for s in self.schemes:
            score = 100
            problems: list[str] = []
            if len(s["description"]) < 80:
                score -= 20
                problems.append("short description")
            if not s["hindi_name"].strip():
                score -= 15
                problems.append("missing Hindi name")
            if not s["portal_url"].startswith("https://"):
                score -= 25
                problems.append("insecure portal link")
            if len(s["tags"]) < 2:
                score -= 10
                problems.append("few tags")
            if not s["eligibility"].strip():
                score -= 15
                problems.append("no eligibility text")
            if score < 100:
                issues.append(
                    {
                        "id": s["id"],
                        "name": s["name"],
                        "level": s["level"],
                        "score": score,
                        "problems": ", ".join(problems),
                    }
                )
        issues.sort(key=lambda x: int(x["score"]))
        return issues

    @rx.var
    def avg_quality_score(self) -> int:
        issues = self.quality_issues
        if not self.schemes:
            return 100
        total = 100 * len(self.schemes)
        for i in issues:
            total -= 100 - int(i["score"])
        return total // len(self.schemes)

    @rx.var
    def verified_count(self) -> int:
        return len(self.verified_scheme_ids)

    @rx.var
    def flagged_source_count(self) -> int:
        return len(self.flagged_source_ids)

    @rx.var
    def deadline_review_count(self) -> int:
        return len(self.deadline_review_ids)

    @rx.var
    def freshness_percent(self) -> int:
        if not self.schemes:
            return 0
        return (len(self.verified_scheme_ids) * 100) // len(self.schemes)

    @rx.var
    def deadline_status_summary(self) -> list[dict[str, str | int]]:
        buckets: dict[str, int] = {}
        for s in self.all_schemes:
            key = s["deadline_status"]
            buckets[key] = buckets.get(key, 0) + 1
        out: list[dict[str, str | int]] = []
        for opt in self.deadline_options:
            if opt["key"] == "all":
                continue
            meta = DEADLINE_META.get(opt["key"], {})
            out.append(
                {
                    "key": opt["key"],
                    "label": meta.get("label", opt["label"]),
                    "icon": meta.get("icon", opt["icon"]),
                    "count": buckets.get(opt["key"], 0),
                }
            )
        return out

    @rx.var
    def deadline_review_schemes(self) -> list[Scheme]:
        priority_statuses = {
            "not_announced",
            "varies_by_state",
            "seasonal",
            "fixed_date",
        }
        result: list[Scheme] = []
        for s in self.all_schemes:
            in_flag = s["id"] in self.deadline_review_ids
            in_priority = s["deadline_status"] in priority_statuses
            if self.deadline_review_filter == "flagged":
                if in_flag:
                    result.append(s)
            elif self.deadline_review_filter == "priority":
                if in_priority:
                    result.append(s)
            else:
                if in_flag or in_priority:
                    result.append(s)
        return result

    @rx.var
    def unverified_source_schemes(self) -> list[Scheme]:
        result: list[Scheme] = []
        for s in self.all_schemes:
            flagged = s["id"] in self.flagged_source_ids
            verified_now = s["id"] in self.verified_scheme_ids
            official = s["verified_source"]
            if self.source_filter == "flagged":
                if flagged:
                    result.append(s)
            elif self.source_filter == "unverified":
                if not official and not verified_now:
                    result.append(s)
            elif self.source_filter == "verified":
                if official or verified_now:
                    result.append(s)
            else:
                result.append(s)
        return result

    @rx.var
    def stale_schemes(self) -> list[Scheme]:
        # Schemes not yet re-verified this session and not officially sourced
        result: list[Scheme] = []
        for s in self.all_schemes:
            if s["id"] in self.verified_scheme_ids:
                continue
            if s["id"] in self.flagged_source_ids or not s["verified_source"]:
                result.append(s)
        return result[:8]

    @rx.var
    def admin_filtered_schemes(self) -> list[Scheme]:
        result = self.all_schemes
        if self.admin_level_filter != "all":
            result = [
                s for s in result if s["level"] == self.admin_level_filter
            ]
        if self.admin_search.strip():
            q = self.admin_search.lower()
            result = [
                s
                for s in result
                if q in s["name"].lower()
                or q in s["ministry"].lower()
                or q in s["state"].lower()
                or q in s["category"].lower()
            ]
        return result

    @rx.var
    def pending_updates_active(self) -> list[PendingUpdate]:
        return [p for p in self.pending_updates if p["status"] == "pending"]

    @rx.var
    def review_queue_active(self) -> list[ReviewSubmission]:
        return [r for r in self.review_queue if r["status"] == "pending"]
