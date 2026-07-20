import reflex as rx
from india_government_schemes_aggregator_app.states.scheme_state import (
    SchemeState,
    PendingUpdate,
    ReviewSubmission,
    ActivityItem,
    CategoryDistribution,
    Scheme,
)


# ---------- deadlines tab ----------


def _deadline_summary_row(item: dict) -> rx.Component:
    return rx.el.div(
        rx.el.div(
            rx.icon(item["icon"].to(str), class_name="h-4 w-4 text-orange-700"),
            class_name="h-8 w-8 rounded-lg bg-orange-50 border border-orange-200 flex items-center justify-center shrink-0",
        ),
        rx.el.p(
            item["label"].to(str),
            class_name="text-sm font-bold text-gray-900 flex-1",
        ),
        rx.el.span(
            item["count"].to_string(),
            class_name="text-xs font-bold text-orange-800 px-2.5 py-1 rounded-full bg-orange-50 border border-orange-200",
        ),
        class_name="flex items-center gap-3 p-3 bg-white rounded-xl border-2 border-gray-200",
    )


def _deadline_review_card(s: Scheme) -> rx.Component:
    is_flagged = SchemeState.deadline_review_ids.contains(s["id"])
    is_central = s["level"] == "central"
    return rx.el.div(
        rx.el.div(
            rx.el.div(
                rx.icon(s["icon"], class_name="h-4 w-4 text-white"),
                class_name=rx.cond(
                    is_central,
                    "h-10 w-10 rounded-lg bg-gradient-to-br from-orange-500 to-orange-600 flex items-center justify-center shrink-0",
                    "h-10 w-10 rounded-lg bg-gradient-to-br from-green-600 to-green-700 flex items-center justify-center shrink-0",
                ),
            ),
            rx.el.div(
                rx.el.p(
                    s["name"], class_name="text-sm font-bold text-gray-900"
                ),
                rx.el.p(
                    s["ministry"],
                    class_name="text-xs text-gray-500 font-medium",
                ),
            ),
            rx.el.span(
                s["deadline_label"],
                class_name="ml-auto text-[10px] font-bold text-orange-800 px-2.5 py-1 rounded-full bg-orange-50 border border-orange-200 uppercase tracking-wider whitespace-nowrap",
            ),
            class_name="flex items-center gap-3",
        ),
        rx.el.p(
            s["deadline_detail"],
            class_name="text-xs text-gray-700 font-medium leading-relaxed mt-3 p-3 rounded-xl bg-orange-50/60 border border-orange-100",
        ),
        rx.el.div(
            rx.el.a(
                rx.icon("external-link", class_name="h-3.5 w-3.5"),
                "Open portal",
                href=s["portal_url"],
                target="_blank",
                rel="noopener noreferrer",
                class_name="inline-flex items-center gap-1.5 px-3 py-2 rounded-lg bg-white border-2 border-gray-200 hover:border-green-400 hover:bg-green-50 text-gray-800 text-xs font-bold",
            ),
            rx.cond(
                is_flagged,
                rx.el.button(
                    rx.icon("circle_check", class_name="h-3.5 w-3.5"),
                    "Cleared",
                    on_click=lambda: SchemeState.toggle_deadline_review(
                        s["id"]
                    ),
                    class_name="inline-flex items-center gap-1.5 px-3 py-2 rounded-lg bg-green-600 hover:bg-green-700 text-white text-xs font-bold",
                ),
                rx.el.button(
                    rx.icon("calendar-clock", class_name="h-3.5 w-3.5"),
                    "Mark for re-check",
                    on_click=lambda: SchemeState.toggle_deadline_review(
                        s["id"]
                    ),
                    class_name="inline-flex items-center gap-1.5 px-3 py-2 rounded-lg bg-orange-600 hover:bg-orange-700 text-white text-xs font-bold",
                ),
            ),
            rx.el.button(
                rx.icon("badge-check", class_name="h-3.5 w-3.5"),
                "Confirmed accurate",
                on_click=lambda: SchemeState.mark_scheme_verified(s["id"]),
                class_name="inline-flex items-center gap-1.5 px-3 py-2 rounded-lg bg-white border-2 border-green-200 hover:bg-green-50 text-green-800 text-xs font-bold",
            ),
            class_name="flex flex-wrap items-center gap-2 mt-3",
        ),
        class_name=rx.cond(
            is_flagged,
            "p-4 bg-white rounded-2xl border-2 border-orange-400 ring-2 ring-orange-100",
            "p-4 bg-white rounded-2xl border-2 border-gray-200",
        ),
    )


def _deadline_filter_pill(key: str, label: str, icon: str) -> rx.Component:
    is_active = SchemeState.deadline_review_filter == key
    return rx.el.button(
        rx.icon(icon, class_name="h-4 w-4"),
        rx.el.span(label, class_name="text-xs font-bold"),
        on_click=lambda: SchemeState.set_deadline_review_filter(key),
        class_name=rx.cond(
            is_active,
            "flex items-center gap-1.5 px-3 py-2 rounded-lg bg-orange-600 text-white",
            "flex items-center gap-1.5 px-3 py-2 rounded-lg bg-white border-2 border-gray-200 hover:border-orange-400 text-gray-800",
        ),
    )


def _deadlines_tab() -> rx.Component:
    return rx.el.div(
        _admin_toast(),
        rx.el.div(
            rx.el.div(
                rx.icon("calendar-days", class_name="h-5 w-5 text-orange-600"),
                rx.el.div(
                    rx.el.h3(
                        "Deadline review queue",
                        class_name="text-base font-bold text-gray-900",
                    ),
                    rx.el.p(
                        "Deadlines change often. Focus on state schemes, seasonal windows and any scheme with a fixed cut-off date.",
                        class_name="text-xs text-gray-600 font-medium mt-0.5",
                    ),
                ),
                class_name="flex items-start gap-3 mb-4",
            ),
            rx.el.div(
                rx.foreach(
                    SchemeState.deadline_status_summary, _deadline_summary_row
                ),
                class_name="grid grid-cols-1 sm:grid-cols-2 lg:grid-cols-3 gap-2",
            ),
            class_name="p-5 bg-white rounded-2xl border-2 border-gray-200",
        ),
        rx.el.div(
            rx.el.div(
                rx.el.p(
                    "Showing ",
                    rx.el.span(
                        SchemeState.deadline_review_schemes.length().to_string(),
                        class_name="font-bold text-gray-900",
                    ),
                    " schemes needing attention \u2014 use the filters below to narrow down.",
                    class_name="text-xs text-gray-600 font-medium",
                ),
                rx.el.div(
                    _deadline_filter_pill("all", "All to review", "list"),
                    _deadline_filter_pill(
                        "priority", "Priority statuses", "triangle-alert"
                    ),
                    _deadline_filter_pill(
                        "flagged", "Flagged for re-check", "flag"
                    ),
                    class_name="flex flex-wrap items-center gap-2",
                ),
                class_name="flex flex-col sm:flex-row sm:items-center sm:justify-between gap-3 mb-4",
            ),
            rx.cond(
                SchemeState.deadline_review_schemes.length() > 0,
                rx.el.div(
                    rx.foreach(
                        SchemeState.deadline_review_schemes,
                        _deadline_review_card,
                    ),
                    class_name="grid grid-cols-1 lg:grid-cols-2 gap-3",
                ),
                rx.el.div(
                    rx.el.div(
                        rx.icon(
                            "circle_check", class_name="h-8 w-8 text-green-700"
                        ),
                        class_name="h-16 w-16 rounded-2xl bg-green-50 border-2 border-green-200 flex items-center justify-center mx-auto",
                    ),
                    rx.el.p(
                        "Nothing flagged for deadline review.",
                        class_name="text-center text-sm text-gray-700 font-semibold mt-3",
                    ),
                    class_name="p-10 bg-white border-2 border-dashed border-gray-200 rounded-2xl",
                ),
            ),
            class_name="mt-4",
        ),
        class_name="",
    )


# ---------- sources tab ----------


def _source_filter_pill(
    key: str, label: str, icon: str, count: rx.Var
) -> rx.Component:
    is_active = SchemeState.source_filter == key
    return rx.el.button(
        rx.icon(icon, class_name="h-4 w-4"),
        rx.el.span(label, class_name="text-xs font-bold"),
        rx.el.span(
            count.to_string(),
            class_name=rx.cond(
                is_active,
                "ml-1 text-[11px] font-bold px-1.5 py-0.5 rounded-full bg-white text-green-700",
                "ml-1 text-[11px] font-bold px-1.5 py-0.5 rounded-full bg-orange-100 text-orange-800 border border-orange-200",
            ),
        ),
        on_click=lambda: SchemeState.set_source_filter(key),
        class_name=rx.cond(
            is_active,
            "flex items-center gap-1.5 px-3 py-2 rounded-lg bg-green-600 text-white",
            "flex items-center gap-1.5 px-3 py-2 rounded-lg bg-white border-2 border-gray-200 hover:border-green-400 text-gray-800",
        ),
    )


def _source_row(s: Scheme) -> rx.Component:
    is_flagged = SchemeState.flagged_source_ids.contains(s["id"])
    is_marked_verified = SchemeState.verified_scheme_ids.contains(s["id"])
    is_official = s["verified_source"]
    return rx.el.div(
        rx.el.div(
            rx.el.div(
                rx.icon(s["icon"], class_name="h-4 w-4 text-white"),
                class_name="h-10 w-10 rounded-lg bg-gradient-to-br from-green-600 to-green-700 flex items-center justify-center shrink-0",
            ),
            rx.el.div(
                rx.el.p(
                    s["name"],
                    class_name="text-sm font-bold text-gray-900",
                ),
                rx.el.a(
                    rx.icon("link", class_name="h-3 w-3"),
                    s["portal_url"],
                    href=s["portal_url"],
                    target="_blank",
                    rel="noopener noreferrer",
                    class_name="inline-flex items-center gap-1 text-xs font-semibold text-green-700 hover:text-green-800 break-all",
                ),
                class_name="min-w-0 flex-1",
            ),
            class_name="flex items-start gap-3 flex-1 min-w-0",
        ),
        rx.el.div(
            rx.cond(
                is_flagged,
                rx.el.span(
                    rx.icon("triangle-alert", class_name="h-3 w-3"),
                    "Flagged",
                    class_name="inline-flex items-center gap-1 text-[10px] font-bold px-2 py-1 rounded-full bg-red-50 text-red-800 border border-red-200 uppercase tracking-wider",
                ),
                rx.cond(
                    is_marked_verified,
                    rx.el.span(
                        rx.icon("badge-check", class_name="h-3 w-3"),
                        "Re-verified",
                        class_name="inline-flex items-center gap-1 text-[10px] font-bold px-2 py-1 rounded-full bg-green-50 text-green-800 border border-green-200 uppercase tracking-wider",
                    ),
                    rx.cond(
                        is_official,
                        rx.el.span(
                            rx.icon("landmark", class_name="h-3 w-3"),
                            ".gov.in source",
                            class_name="inline-flex items-center gap-1 text-[10px] font-bold px-2 py-1 rounded-full bg-green-50 text-green-800 border border-green-200 uppercase tracking-wider",
                        ),
                        rx.el.span(
                            rx.icon("shield-alert", class_name="h-3 w-3"),
                            "Unofficial link",
                            class_name="inline-flex items-center gap-1 text-[10px] font-bold px-2 py-1 rounded-full bg-amber-50 text-amber-800 border border-amber-200 uppercase tracking-wider",
                        ),
                    ),
                ),
            ),
            rx.el.div(
                rx.el.a(
                    rx.icon("external-link", class_name="h-3.5 w-3.5"),
                    href=s["portal_url"],
                    target="_blank",
                    rel="noopener noreferrer",
                    class_name="h-8 w-8 rounded-lg bg-white border-2 border-gray-200 hover:border-green-400 hover:bg-green-50 flex items-center justify-center text-gray-700",
                    title="Open portal",
                ),
                rx.el.button(
                    rx.icon("badge-check", class_name="h-3.5 w-3.5"),
                    on_click=lambda: SchemeState.mark_scheme_verified(s["id"]),
                    class_name=rx.cond(
                        is_marked_verified,
                        "h-8 w-8 rounded-lg bg-green-600 border-2 border-green-700 text-white flex items-center justify-center",
                        "h-8 w-8 rounded-lg bg-white border-2 border-gray-200 hover:border-green-400 hover:bg-green-50 flex items-center justify-center text-gray-700",
                    ),
                    title="Mark verified",
                ),
                rx.el.button(
                    rx.icon("flag", class_name="h-3.5 w-3.5"),
                    on_click=lambda: SchemeState.flag_source(s["id"]),
                    class_name=rx.cond(
                        is_flagged,
                        "h-8 w-8 rounded-lg bg-red-600 border-2 border-red-700 text-white flex items-center justify-center",
                        "h-8 w-8 rounded-lg bg-white border-2 border-gray-200 hover:border-red-400 hover:bg-red-50 flex items-center justify-center text-gray-700",
                    ),
                    title="Flag source for re-check",
                ),
                class_name="flex items-center gap-1.5",
            ),
            class_name="flex items-center gap-3 shrink-0",
        ),
        class_name=rx.cond(
            is_flagged,
            "flex flex-col sm:flex-row items-start sm:items-center justify-between gap-3 p-4 bg-white rounded-xl border-2 border-red-300 ring-2 ring-red-100",
            rx.cond(
                is_marked_verified,
                "flex flex-col sm:flex-row items-start sm:items-center justify-between gap-3 p-4 bg-white rounded-xl border-2 border-green-300 ring-2 ring-green-100",
                "flex flex-col sm:flex-row items-start sm:items-center justify-between gap-3 p-4 bg-white rounded-xl border-2 border-gray-200 hover:border-orange-300",
            ),
        ),
    )


def _sources_tab() -> rx.Component:
    return rx.el.div(
        _admin_toast(),
        rx.el.div(
            rx.el.div(
                rx.icon("shield-check", class_name="h-5 w-5 text-green-700"),
                rx.el.div(
                    rx.el.h3(
                        "Source verification controls",
                        class_name="text-base font-bold text-gray-900",
                    ),
                    rx.el.p(
                        "Only .gov.in / .nic.in domains are auto-recognised as official. Review the rest manually and mark them verified once cross-checked.",
                        class_name="text-xs text-gray-600 font-medium mt-0.5",
                    ),
                ),
                class_name="flex items-start gap-3",
            ),
            rx.el.div(
                _source_filter_pill(
                    "all", "All schemes", "list", SchemeState.total_schemes
                ),
                _source_filter_pill(
                    "unverified",
                    "Needs verification",
                    "shield-alert",
                    SchemeState.unverified_source_schemes.length(),
                ),
                _source_filter_pill(
                    "flagged",
                    "Flagged",
                    "flag",
                    SchemeState.flagged_source_count,
                ),
                _source_filter_pill(
                    "verified",
                    "Confirmed",
                    "badge-check",
                    SchemeState.verified_count,
                ),
                class_name="flex flex-wrap items-center gap-2 mt-4",
            ),
            class_name="p-5 bg-white rounded-2xl border-2 border-gray-200",
        ),
        rx.el.div(
            rx.cond(
                SchemeState.unverified_source_schemes.length() > 0,
                rx.el.div(
                    rx.foreach(
                        SchemeState.unverified_source_schemes, _source_row
                    ),
                    class_name="flex flex-col gap-2",
                ),
                rx.el.div(
                    rx.el.div(
                        rx.icon(
                            "circle_check", class_name="h-8 w-8 text-green-700"
                        ),
                        class_name="h-16 w-16 rounded-2xl bg-green-50 border-2 border-green-200 flex items-center justify-center mx-auto",
                    ),
                    rx.el.p(
                        "No schemes in this bucket.",
                        class_name="text-center text-sm text-gray-700 font-semibold mt-3",
                    ),
                    class_name="p-10 bg-white border-2 border-dashed border-gray-200 rounded-2xl",
                ),
            ),
            class_name="mt-4",
        ),
        class_name="",
    )


# ---------- small building blocks ----------


def _tab_button(
    key: str, label: str, icon: str, badge: rx.Var | None = None
) -> rx.Component:
    is_active = SchemeState.admin_tab == key
    badge_value = rx.cond(badge == None, 0, badge)
    return rx.el.button(
        rx.icon(icon, class_name="h-4 w-4"),
        rx.el.span(label, class_name="text-sm font-semibold"),
        rx.cond(
            badge != None,
            rx.el.span(
                badge_value.to_string(),
                class_name=rx.cond(
                    is_active,
                    "ml-1 text-[11px] font-bold px-1.5 py-0.5 rounded-full bg-white text-green-700",
                    "ml-1 text-[11px] font-bold px-1.5 py-0.5 rounded-full bg-orange-100 text-orange-700 border border-orange-200",
                ),
            ),
            rx.fragment(),
        ),
        on_click=lambda: SchemeState.set_admin_tab(key),
        class_name=rx.cond(
            is_active,
            "flex items-center gap-2 px-4 py-2.5 rounded-lg bg-green-600 text-white border-2 border-green-700 transition",
            "flex items-center gap-2 px-4 py-2.5 rounded-lg bg-white text-gray-800 border-2 border-gray-200 hover:border-orange-400 hover:bg-orange-50 transition",
        ),
    )


def _metric_card(
    label: str, value: rx.Var, icon: str, color: str, bg: str, sub: str
) -> rx.Component:
    return rx.el.div(
        rx.el.div(
            rx.el.div(
                rx.icon(icon, class_name=f"h-5 w-5 {color}"),
                class_name=f"h-11 w-11 rounded-xl {bg} border border-gray-200 flex items-center justify-center",
            ),
            rx.el.div(
                rx.el.p(
                    value.to_string(),
                    class_name="text-2xl font-bold text-gray-900 leading-tight",
                ),
                rx.el.p(
                    label,
                    class_name="text-xs font-bold text-gray-500 uppercase tracking-wider",
                ),
            ),
            class_name="flex items-center gap-3",
        ),
        rx.el.p(sub, class_name="text-xs text-gray-500 font-medium mt-3"),
        class_name="p-5 bg-white rounded-2xl border-2 border-gray-200",
    )


def _preview_banner() -> rx.Component:
    return rx.el.div(
        rx.el.div(
            rx.icon(
                "shield-alert", class_name="h-5 w-5 text-amber-700 shrink-0"
            ),
            rx.el.div(
                rx.el.p(
                    "Local admin preview \u2014 Google sign-in not yet enabled",
                    class_name="text-sm font-bold text-amber-900",
                ),
                rx.el.p(
                    "This admin console is a UI-only preview. Real Google OAuth (with allow-listed maintainer emails) will be wired up only after production OAuth credentials are configured \u2014 we do not use any simulated login here. Approve, reject, verify and flag actions below take effect only for the current browser session.",
                    class_name="text-xs text-amber-800 font-medium mt-0.5 leading-relaxed",
                ),
                rx.el.div(
                    rx.el.span(
                        rx.icon("lock", class_name="h-3 w-3"),
                        "No credentials stored",
                        class_name="inline-flex items-center gap-1 text-[11px] font-bold px-2 py-1 rounded-full bg-white text-amber-900 border border-amber-200",
                    ),
                    rx.el.span(
                        rx.icon("database", class_name="h-3 w-3"),
                        "No data persisted",
                        class_name="inline-flex items-center gap-1 text-[11px] font-bold px-2 py-1 rounded-full bg-white text-amber-900 border border-amber-200",
                    ),
                    rx.el.span(
                        rx.icon("users", class_name="h-3 w-3"),
                        "Session-only actions",
                        class_name="inline-flex items-center gap-1 text-[11px] font-bold px-2 py-1 rounded-full bg-white text-amber-900 border border-amber-200",
                    ),
                    class_name="flex flex-wrap items-center gap-1.5 mt-2",
                ),
            ),
            class_name="flex items-start gap-3",
        ),
        class_name="p-4 rounded-xl bg-amber-50 border-2 border-amber-200",
    )


def _admin_toast() -> rx.Component:
    return rx.cond(
        SchemeState.admin_notice != "",
        rx.el.div(
            rx.el.div(
                rx.icon("info", class_name="h-4 w-4 text-blue-700 shrink-0"),
                rx.el.p(
                    SchemeState.admin_notice,
                    class_name="text-sm font-semibold text-blue-900 flex-1",
                ),
                rx.el.button(
                    rx.icon("x", class_name="h-4 w-4"),
                    on_click=SchemeState.dismiss_admin_notice,
                    class_name="h-7 w-7 rounded-lg hover:bg-blue-100 flex items-center justify-center text-blue-700",
                ),
                class_name="flex items-center gap-2 p-3 rounded-xl bg-blue-50 border-2 border-blue-200",
            ),
            class_name="mb-4",
        ),
        rx.fragment(),
    )


# ---------- overview tab ----------


def _category_row(c: CategoryDistribution) -> rx.Component:
    pct = c["count"] * 100 / SchemeState.total_schemes
    return rx.el.div(
        rx.el.div(
            rx.el.div(
                rx.icon(c["icon"], class_name=f"h-4 w-4 {c['color']}"),
                class_name=f"h-8 w-8 rounded-lg {c['bg']} border border-gray-200 flex items-center justify-center",
            ),
            rx.el.p(c["label"], class_name="text-sm font-bold text-gray-900"),
            class_name="flex items-center gap-2 w-40 shrink-0",
        ),
        rx.el.div(
            rx.el.div(
                class_name="h-2.5 rounded-full bg-gradient-to-r from-orange-500 to-orange-600",
                style={"width": pct.to_string() + "%"},
            ),
            class_name="flex-1 h-2.5 rounded-full bg-gray-100",
        ),
        rx.el.p(
            c["count"].to_string(),
            class_name="text-sm font-bold text-gray-900 w-8 text-right",
        ),
        class_name="flex items-center gap-3",
    )


def _state_row(item: dict) -> rx.Component:
    return rx.el.div(
        rx.el.div(
            rx.icon("map-pin", class_name="h-4 w-4 text-green-700"),
            class_name="h-8 w-8 rounded-lg bg-green-50 border border-green-200 flex items-center justify-center",
        ),
        rx.el.p(
            item["name"].to(str),
            class_name="text-sm font-bold text-gray-900 flex-1",
        ),
        rx.el.span(
            item["count"].to_string() + " schemes",
            class_name="text-xs font-bold text-green-800 px-2.5 py-1 rounded-full bg-green-50 border border-green-200",
        ),
        class_name="flex items-center gap-3 p-3 bg-white rounded-xl border-2 border-gray-200",
    )


def _quality_row(item: dict) -> rx.Component:
    score = item["score"].to(int)
    return rx.el.div(
        rx.el.div(
            rx.el.p(
                item["name"].to(str),
                class_name="text-sm font-bold text-gray-900",
            ),
            rx.el.p(
                "Issues: " + item["problems"].to(str),
                class_name="text-xs text-gray-600 font-medium mt-0.5",
            ),
            class_name="flex-1 min-w-0",
        ),
        rx.el.span(
            score.to_string() + "%",
            class_name=rx.cond(
                score >= 80,
                "text-xs font-bold text-green-800 px-2.5 py-1 rounded-full bg-green-50 border border-green-200",
                rx.cond(
                    score >= 60,
                    "text-xs font-bold text-amber-800 px-2.5 py-1 rounded-full bg-amber-50 border border-amber-200",
                    "text-xs font-bold text-red-800 px-2.5 py-1 rounded-full bg-red-50 border border-red-200",
                ),
            ),
        ),
        class_name="flex items-center gap-3 p-3 bg-white rounded-xl border-2 border-gray-200",
    )


def _overview_tab() -> rx.Component:
    return rx.el.div(
        _preview_banner(),
        rx.el.div(
            _metric_card(
                "Total Schemes",
                SchemeState.total_schemes,
                "layers",
                "text-orange-600",
                "bg-orange-50",
                "Across central and state governments",
            ),
            _metric_card(
                "Central",
                SchemeState.central_count,
                "landmark",
                "text-green-700",
                "bg-green-50",
                "Nationwide reach",
            ),
            _metric_card(
                "State",
                SchemeState.state_count,
                "map",
                "text-blue-700",
                "bg-blue-50",
                "Region-specific benefits",
            ),
            _metric_card(
                "New this month",
                SchemeState.new_schemes_count,
                "sparkles",
                "text-pink-700",
                "bg-pink-50",
                "Marked as NEW in catalogue",
            ),
            _metric_card(
                "Pending updates",
                SchemeState.pending_count,
                "clock",
                "text-amber-700",
                "bg-amber-50",
                "Field edits waiting on review",
            ),
            _metric_card(
                "Review queue",
                SchemeState.review_count,
                "inbox",
                "text-indigo-700",
                "bg-indigo-50",
                "New schemes waiting to be published",
            ),
            _metric_card(
                "Content quality",
                SchemeState.avg_quality_score,
                "badge-check",
                "text-emerald-700",
                "bg-emerald-50",
                "Average content completeness",
            ),
            _metric_card(
                "States covered",
                SchemeState.states_list.length(),
                "flag",
                "text-purple-700",
                "bg-purple-50",
                "Regions with dedicated schemes",
            ),
            _metric_card(
                "Freshness score",
                SchemeState.freshness_percent.to_string() + "%",
                "refresh-cw",
                "text-teal-700",
                "bg-teal-50",
                "Schemes re-verified this session",
            ),
            _metric_card(
                "Flagged sources",
                SchemeState.flagged_source_count,
                "flag",
                "text-red-700",
                "bg-red-50",
                "Portals needing re-check",
            ),
            _metric_card(
                "Deadlines to re-check",
                SchemeState.deadline_review_schemes.length(),
                "calendar-clock",
                "text-orange-700",
                "bg-orange-50",
                "Priority + user-flagged deadlines",
            ),
            _metric_card(
                "Confirmed accurate",
                SchemeState.verified_count,
                "badge-check",
                "text-green-700",
                "bg-green-50",
                "Marked verified this session",
            ),
            class_name="grid grid-cols-1 sm:grid-cols-2 lg:grid-cols-4 gap-4 mt-5",
        ),
        rx.el.div(
            rx.el.div(
                rx.el.div(
                    rx.icon("users", class_name="h-5 w-5 text-orange-600"),
                    rx.el.h3(
                        "Category distribution",
                        class_name="text-base font-bold text-gray-900",
                    ),
                    class_name="flex items-center gap-2 mb-4",
                ),
                rx.el.div(
                    rx.foreach(
                        SchemeState.category_distribution, _category_row
                    ),
                    class_name="flex flex-col gap-3",
                ),
                class_name="p-5 bg-white rounded-2xl border-2 border-gray-200",
            ),
            rx.el.div(
                rx.el.div(
                    rx.icon("map", class_name="h-5 w-5 text-green-700"),
                    rx.el.h3(
                        "State distribution",
                        class_name="text-base font-bold text-gray-900",
                    ),
                    class_name="flex items-center gap-2 mb-4",
                ),
                rx.el.div(
                    rx.foreach(SchemeState.state_distribution, _state_row),
                    class_name="flex flex-col gap-2",
                ),
                class_name="p-5 bg-white rounded-2xl border-2 border-gray-200",
            ),
            class_name="grid grid-cols-1 lg:grid-cols-2 gap-4 mt-4",
        ),
        rx.el.div(
            rx.el.div(
                rx.icon("badge-alert", class_name="h-5 w-5 text-amber-700"),
                rx.el.h3(
                    "Content quality flags",
                    class_name="text-base font-bold text-gray-900",
                ),
                rx.el.span(
                    SchemeState.quality_issues.length().to_string()
                    + " to review",
                    class_name="ml-auto text-xs font-bold text-amber-800 px-2.5 py-1 rounded-full bg-amber-50 border border-amber-200",
                ),
                class_name="flex items-center gap-2 mb-4",
            ),
            rx.cond(
                SchemeState.quality_issues.length() > 0,
                rx.el.div(
                    rx.foreach(SchemeState.quality_issues, _quality_row),
                    class_name="flex flex-col gap-2 max-h-80 overflow-y-auto pr-1",
                ),
                rx.el.p(
                    "No quality issues detected. All scheme entries look complete.",
                    class_name="text-sm text-gray-600 font-medium",
                ),
            ),
            class_name="p-5 bg-white rounded-2xl border-2 border-gray-200 mt-4",
        ),
        rx.el.div(
            rx.el.div(
                rx.icon("refresh-cw", class_name="h-5 w-5 text-teal-700"),
                rx.el.div(
                    rx.el.h3(
                        "Catalogue freshness",
                        class_name="text-base font-bold text-gray-900",
                    ),
                    rx.el.p(
                        "Schemes still pending a manual re-check this session. Open each portal, then mark verified from the Sources tab.",
                        class_name="text-xs text-gray-600 font-medium mt-0.5",
                    ),
                ),
                rx.el.button(
                    "Open Sources tab",
                    on_click=lambda: SchemeState.set_admin_tab("sources"),
                    class_name="ml-auto px-3 py-2 rounded-lg bg-teal-600 hover:bg-teal-700 text-white text-xs font-bold",
                ),
                class_name="flex items-start gap-3 mb-4",
            ),
            rx.cond(
                SchemeState.stale_schemes.length() > 0,
                rx.el.div(
                    rx.foreach(
                        SchemeState.stale_schemes,
                        lambda s: rx.el.div(
                            rx.el.div(
                                rx.icon(
                                    s["icon"],
                                    class_name="h-4 w-4 text-teal-700",
                                ),
                                class_name="h-8 w-8 rounded-lg bg-teal-50 border border-teal-200 flex items-center justify-center shrink-0",
                            ),
                            rx.el.div(
                                rx.el.p(
                                    s["name"],
                                    class_name="text-sm font-bold text-gray-900",
                                ),
                                rx.el.p(
                                    s["last_updated"],
                                    class_name="text-xs text-gray-500 font-medium",
                                ),
                                class_name="flex-1 min-w-0",
                            ),
                            rx.el.button(
                                rx.icon(
                                    "badge-check", class_name="h-3.5 w-3.5"
                                ),
                                "Mark verified",
                                on_click=lambda: (
                                    SchemeState.mark_scheme_verified(s["id"])
                                ),
                                class_name="inline-flex items-center gap-1.5 px-3 py-1.5 rounded-lg bg-white border-2 border-teal-300 hover:bg-teal-50 text-teal-800 text-xs font-bold",
                            ),
                            class_name="flex items-center gap-3 p-3 bg-white rounded-xl border-2 border-gray-200",
                        ),
                    ),
                    class_name="flex flex-col gap-2",
                ),
                rx.el.p(
                    "Every catalogued source has been re-verified this session. Great work!",
                    class_name="text-sm text-gray-600 font-medium",
                ),
            ),
            class_name="p-5 bg-white rounded-2xl border-2 border-gray-200 mt-4",
        ),
        class_name="",
    )


# ---------- schemes tab ----------


def _scheme_row(s: Scheme) -> rx.Component:
    is_central = s["level"] == "central"
    return rx.el.tr(
        rx.el.td(
            rx.el.div(
                rx.el.div(
                    rx.icon(s["icon"], class_name="h-4 w-4 text-white"),
                    class_name=rx.cond(
                        is_central,
                        "h-9 w-9 rounded-lg bg-gradient-to-br from-orange-500 to-orange-600 flex items-center justify-center shrink-0",
                        "h-9 w-9 rounded-lg bg-gradient-to-br from-green-600 to-green-700 flex items-center justify-center shrink-0",
                    ),
                ),
                rx.el.div(
                    rx.el.p(
                        s["name"],
                        class_name="text-sm font-bold text-gray-900",
                    ),
                    rx.el.p(
                        s["ministry"],
                        class_name="text-xs text-gray-500 font-medium",
                    ),
                ),
                class_name="flex items-center gap-3",
            ),
            class_name="px-4 py-3",
        ),
        rx.el.td(
            rx.cond(
                is_central,
                rx.el.span(
                    "Central",
                    class_name="text-[10px] font-bold uppercase tracking-wider px-2 py-1 rounded-full bg-orange-100 text-orange-800 border border-orange-200",
                ),
                rx.el.span(
                    s["state"],
                    class_name="text-[10px] font-bold uppercase tracking-wider px-2 py-1 rounded-full bg-green-100 text-green-800 border border-green-200",
                ),
            ),
            class_name="px-4 py-3",
        ),
        rx.el.td(
            rx.el.span(
                s["category"],
                class_name="text-xs font-semibold text-gray-700 capitalize",
            ),
            class_name="px-4 py-3",
        ),
        rx.el.td(
            rx.el.span(
                s["benefit"],
                class_name="text-xs font-bold text-green-700",
            ),
            class_name="px-4 py-3",
        ),
        rx.el.td(
            rx.cond(
                s["is_new"],
                rx.el.span(
                    "NEW",
                    class_name="text-[10px] font-bold px-1.5 py-0.5 rounded bg-red-100 text-red-700 border border-red-200",
                ),
                rx.el.span(
                    "Live",
                    class_name="text-[10px] font-bold px-1.5 py-0.5 rounded bg-gray-100 text-gray-700 border border-gray-200",
                ),
            ),
            class_name="px-4 py-3",
        ),
        rx.el.td(
            rx.el.div(
                rx.el.a(
                    rx.icon("external-link", class_name="h-3.5 w-3.5"),
                    href=s["portal_url"],
                    target="_blank",
                    rel="noopener noreferrer",
                    class_name="h-8 w-8 rounded-lg bg-white border border-gray-200 hover:border-green-400 hover:bg-green-50 flex items-center justify-center text-gray-700",
                    title="Open portal",
                ),
                rx.el.button(
                    rx.icon("pencil", class_name="h-3.5 w-3.5"),
                    class_name="h-8 w-8 rounded-lg bg-white border border-gray-200 hover:border-orange-400 hover:bg-orange-50 flex items-center justify-center text-gray-700",
                    title="Edit (preview)",
                ),
                rx.el.button(
                    rx.icon("archive", class_name="h-3.5 w-3.5"),
                    class_name="h-8 w-8 rounded-lg bg-white border border-gray-200 hover:border-red-400 hover:bg-red-50 flex items-center justify-center text-gray-700",
                    title="Archive (preview)",
                ),
                class_name="flex items-center gap-1.5",
            ),
            class_name="px-4 py-3",
        ),
        class_name="border-t border-gray-200 hover:bg-orange-50/40 transition",
    )


def _schemes_tab() -> rx.Component:
    return rx.el.div(
        _admin_toast(),
        rx.el.div(
            rx.el.div(
                rx.icon("search", class_name="h-4 w-4 text-gray-500 shrink-0"),
                rx.el.input(
                    placeholder="Search by name, ministry, state or category…",
                    default_value=SchemeState.admin_search,
                    on_change=SchemeState.set_admin_search.debounce(300),
                    class_name="flex-1 bg-transparent outline-none text-sm font-medium placeholder-gray-400 text-gray-900",
                ),
                class_name="flex items-center gap-2 flex-1 bg-white border-2 border-gray-200 rounded-xl px-3 py-2.5 focus-within:border-green-500 focus-within:ring-4 focus-within:ring-green-100 transition",
            ),
            rx.el.div(
                rx.el.button(
                    "All",
                    on_click=lambda: SchemeState.set_admin_level_filter("all"),
                    class_name=rx.cond(
                        SchemeState.admin_level_filter == "all",
                        "px-3 py-2 rounded-lg bg-gray-900 text-white text-xs font-bold",
                        "px-3 py-2 rounded-lg bg-white border-2 border-gray-200 text-gray-700 text-xs font-bold hover:border-orange-400",
                    ),
                ),
                rx.el.button(
                    "Central",
                    on_click=lambda: SchemeState.set_admin_level_filter(
                        "central"
                    ),
                    class_name=rx.cond(
                        SchemeState.admin_level_filter == "central",
                        "px-3 py-2 rounded-lg bg-orange-600 text-white text-xs font-bold",
                        "px-3 py-2 rounded-lg bg-white border-2 border-gray-200 text-gray-700 text-xs font-bold hover:border-orange-400",
                    ),
                ),
                rx.el.button(
                    "State",
                    on_click=lambda: SchemeState.set_admin_level_filter(
                        "state"
                    ),
                    class_name=rx.cond(
                        SchemeState.admin_level_filter == "state",
                        "px-3 py-2 rounded-lg bg-green-600 text-white text-xs font-bold",
                        "px-3 py-2 rounded-lg bg-white border-2 border-gray-200 text-gray-700 text-xs font-bold hover:border-orange-400",
                    ),
                ),
                class_name="flex items-center gap-2",
            ),
            rx.el.button(
                rx.icon("plus", class_name="h-4 w-4"),
                "Add scheme",
                class_name="flex items-center gap-2 px-4 py-2.5 rounded-lg bg-green-600 hover:bg-green-700 text-white font-semibold text-sm",
            ),
            class_name="flex flex-col sm:flex-row items-stretch sm:items-center gap-3",
        ),
        rx.el.div(
            rx.el.div(
                rx.el.table(
                    rx.el.thead(
                        rx.el.tr(
                            rx.el.th(
                                rx.el.div(
                                    rx.icon("layers", class_name="h-3.5 w-3.5"),
                                    "Scheme",
                                    class_name="flex items-center gap-1.5",
                                ),
                                class_name="px-4 py-3 text-left text-[11px] font-bold text-gray-600 uppercase tracking-wider bg-gray-50 border-b border-gray-200",
                            ),
                            rx.el.th(
                                rx.el.div(
                                    rx.icon(
                                        "landmark", class_name="h-3.5 w-3.5"
                                    ),
                                    "Level",
                                    class_name="flex items-center gap-1.5",
                                ),
                                class_name="px-4 py-3 text-left text-[11px] font-bold text-gray-600 uppercase tracking-wider bg-gray-50 border-b border-gray-200",
                            ),
                            rx.el.th(
                                rx.el.div(
                                    rx.icon("users", class_name="h-3.5 w-3.5"),
                                    "Category",
                                    class_name="flex items-center gap-1.5",
                                ),
                                class_name="px-4 py-3 text-left text-[11px] font-bold text-gray-600 uppercase tracking-wider bg-gray-50 border-b border-gray-200",
                            ),
                            rx.el.th(
                                rx.el.div(
                                    rx.icon(
                                        "indian-rupee", class_name="h-3.5 w-3.5"
                                    ),
                                    "Benefit",
                                    class_name="flex items-center gap-1.5",
                                ),
                                class_name="px-4 py-3 text-left text-[11px] font-bold text-gray-600 uppercase tracking-wider bg-gray-50 border-b border-gray-200",
                            ),
                            rx.el.th(
                                "Status",
                                class_name="px-4 py-3 text-left text-[11px] font-bold text-gray-600 uppercase tracking-wider bg-gray-50 border-b border-gray-200",
                            ),
                            rx.el.th(
                                "Actions",
                                class_name="px-4 py-3 text-left text-[11px] font-bold text-gray-600 uppercase tracking-wider bg-gray-50 border-b border-gray-200",
                            ),
                        ),
                    ),
                    rx.el.tbody(
                        rx.foreach(
                            SchemeState.admin_filtered_schemes, _scheme_row
                        ),
                    ),
                    class_name="table-auto min-w-full bg-white",
                ),
                class_name="overflow-x-auto",
            ),
            rx.el.div(
                rx.el.p(
                    "Showing ",
                    rx.el.span(
                        SchemeState.admin_filtered_schemes.length().to_string(),
                        class_name="font-bold text-gray-900",
                    ),
                    " of ",
                    SchemeState.total_schemes.to_string(),
                    " schemes",
                    class_name="text-xs text-gray-600 font-medium",
                ),
                class_name="px-4 py-3 border-t border-gray-200 bg-gray-50",
            ),
            class_name="mt-4 bg-white rounded-2xl border-2 border-gray-200 overflow-hidden",
        ),
        class_name="",
    )


# ---------- pending updates tab ----------


def _pending_card(p: PendingUpdate) -> rx.Component:
    return rx.el.div(
        rx.el.div(
            rx.el.div(
                rx.el.div(
                    rx.icon("clock", class_name="h-4 w-4 text-amber-700"),
                    class_name="h-9 w-9 rounded-lg bg-amber-50 border border-amber-200 flex items-center justify-center shrink-0",
                ),
                rx.el.div(
                    rx.el.p(
                        p["scheme_name"],
                        class_name="text-sm font-bold text-gray-900",
                    ),
                    rx.el.p(
                        "Field: " + p["field"] + " • " + p["submitted_at"],
                        class_name="text-xs text-gray-500 font-medium",
                    ),
                ),
                class_name="flex items-center gap-3",
            ),
            rx.el.span(
                "Pending review",
                class_name="text-[10px] font-bold text-amber-800 px-2.5 py-1 rounded-full bg-amber-50 border border-amber-200 uppercase tracking-wider",
            ),
            class_name="flex items-start justify-between gap-3",
        ),
        rx.el.div(
            rx.el.div(
                rx.el.p(
                    "Current",
                    class_name="text-[10px] font-bold text-gray-500 uppercase tracking-wider mb-1",
                ),
                rx.el.p(
                    p["old_value"],
                    class_name="text-sm text-gray-800 font-semibold",
                ),
                class_name="flex-1 p-3 rounded-xl bg-gray-50 border border-gray-200",
            ),
            rx.icon(
                "arrow-right",
                class_name="h-5 w-5 text-gray-400 shrink-0 self-center",
            ),
            rx.el.div(
                rx.el.p(
                    "Proposed",
                    class_name="text-[10px] font-bold text-green-700 uppercase tracking-wider mb-1",
                ),
                rx.el.p(
                    p["new_value"],
                    class_name="text-sm text-green-900 font-semibold",
                ),
                class_name="flex-1 p-3 rounded-xl bg-green-50 border border-green-200",
            ),
            class_name="flex items-stretch gap-2 mt-3",
        ),
        rx.el.div(
            rx.icon(
                "message-square",
                class_name="h-3.5 w-3.5 text-gray-500 shrink-0 mt-0.5",
            ),
            rx.el.p(
                p["reason"],
                class_name="text-xs text-gray-700 font-medium leading-relaxed",
            ),
            class_name="flex items-start gap-2 mt-3 p-3 rounded-xl bg-white border border-gray-200",
        ),
        rx.el.div(
            rx.el.div(
                rx.icon("user", class_name="h-3 w-3 text-gray-500"),
                rx.el.span(
                    p["submitted_by"],
                    class_name="text-xs text-gray-600 font-semibold",
                ),
                class_name="flex items-center gap-1.5",
            ),
            rx.el.div(
                rx.el.button(
                    rx.icon("x", class_name="h-4 w-4"),
                    "Reject",
                    on_click=lambda: SchemeState.reject_pending(p["id"]),
                    class_name="flex items-center gap-1.5 px-3 py-2 rounded-lg bg-white border-2 border-red-200 hover:bg-red-50 text-red-700 text-xs font-bold transition",
                ),
                rx.el.button(
                    rx.icon("check", class_name="h-4 w-4"),
                    "Approve",
                    on_click=lambda: SchemeState.approve_pending(p["id"]),
                    class_name="flex items-center gap-1.5 px-3 py-2 rounded-lg bg-green-600 hover:bg-green-700 text-white text-xs font-bold transition",
                ),
                class_name="flex items-center gap-2",
            ),
            class_name="flex items-center justify-between mt-4 pt-4 border-t border-gray-200",
        ),
        class_name="p-5 bg-white rounded-2xl border-2 border-gray-200",
    )


def _pending_tab() -> rx.Component:
    return rx.el.div(
        _admin_toast(),
        rx.cond(
            SchemeState.pending_updates_active.length() > 0,
            rx.el.div(
                rx.foreach(SchemeState.pending_updates_active, _pending_card),
                class_name="grid grid-cols-1 lg:grid-cols-2 gap-4",
            ),
            rx.el.div(
                rx.el.div(
                    rx.icon(
                        "circle_check", class_name="h-8 w-8 text-green-700"
                    ),
                    class_name="h-16 w-16 rounded-2xl bg-green-50 border-2 border-green-200 flex items-center justify-center mx-auto",
                ),
                rx.el.p(
                    "All caught up!",
                    class_name="text-center text-lg font-bold text-gray-900 mt-4",
                ),
                rx.el.p(
                    "No pending updates to review right now.",
                    class_name="text-center text-sm text-gray-600 font-medium mt-1",
                ),
                class_name="p-10 bg-white border-2 border-dashed border-gray-200 rounded-2xl",
            ),
        ),
        class_name="",
    )


# ---------- review queue tab ----------


def _review_card(r: ReviewSubmission) -> rx.Component:
    is_central = r["level"] == "central"
    return rx.el.div(
        rx.el.div(
            rx.el.div(
                rx.el.div(
                    rx.icon("file-plus-2", class_name="h-4 w-4 text-white"),
                    class_name=rx.cond(
                        is_central,
                        "h-10 w-10 rounded-lg bg-gradient-to-br from-orange-500 to-orange-600 flex items-center justify-center shrink-0",
                        "h-10 w-10 rounded-lg bg-gradient-to-br from-green-600 to-green-700 flex items-center justify-center shrink-0",
                    ),
                ),
                rx.el.div(
                    rx.el.p(
                        r["scheme_name"],
                        class_name="text-sm font-bold text-gray-900",
                    ),
                    rx.el.p(
                        r["hindi_name"],
                        class_name="text-xs text-gray-500 font-medium",
                    ),
                ),
                class_name="flex items-center gap-3",
            ),
            rx.el.div(
                rx.cond(
                    is_central,
                    rx.el.span(
                        "Central",
                        class_name="text-[10px] font-bold uppercase tracking-wider px-2 py-1 rounded-full bg-orange-100 text-orange-800 border border-orange-200",
                    ),
                    rx.el.span(
                        r["state"],
                        class_name="text-[10px] font-bold uppercase tracking-wider px-2 py-1 rounded-full bg-green-100 text-green-800 border border-green-200",
                    ),
                ),
                rx.el.span(
                    r["category"],
                    class_name="text-[10px] font-bold uppercase tracking-wider px-2 py-1 rounded-full bg-gray-100 text-gray-800 border border-gray-200 capitalize",
                ),
                class_name="flex items-center gap-1.5 flex-wrap",
            ),
            class_name="flex items-start justify-between gap-3",
        ),
        rx.el.p(
            r["description"],
            class_name="text-sm text-gray-700 font-medium leading-relaxed mt-3",
        ),
        rx.el.a(
            rx.icon("link", class_name="h-3.5 w-3.5"),
            "Source: " + r["source_url"],
            href=r["source_url"],
            target="_blank",
            rel="noopener noreferrer",
            class_name="inline-flex items-center gap-1.5 mt-3 text-xs font-semibold text-green-700 hover:text-green-800",
        ),
        rx.el.div(
            rx.el.div(
                rx.icon("user", class_name="h-3 w-3 text-gray-500"),
                rx.el.span(
                    r["submitted_by"] + " • " + r["submitted_at"],
                    class_name="text-xs text-gray-600 font-semibold",
                ),
                class_name="flex items-center gap-1.5",
            ),
            rx.el.div(
                rx.el.button(
                    rx.icon("x", class_name="h-4 w-4"),
                    "Reject",
                    on_click=lambda: SchemeState.reject_submission(r["id"]),
                    class_name="flex items-center gap-1.5 px-3 py-2 rounded-lg bg-white border-2 border-red-200 hover:bg-red-50 text-red-700 text-xs font-bold transition",
                ),
                rx.el.button(
                    rx.icon("check", class_name="h-4 w-4"),
                    "Publish",
                    on_click=lambda: SchemeState.approve_submission(r["id"]),
                    class_name="flex items-center gap-1.5 px-3 py-2 rounded-lg bg-green-600 hover:bg-green-700 text-white text-xs font-bold transition",
                ),
                class_name="flex items-center gap-2",
            ),
            class_name="flex items-center justify-between mt-4 pt-4 border-t border-gray-200",
        ),
        class_name="p-5 bg-white rounded-2xl border-2 border-gray-200",
    )


def _review_tab() -> rx.Component:
    return rx.el.div(
        _admin_toast(),
        rx.cond(
            SchemeState.review_queue_active.length() > 0,
            rx.el.div(
                rx.foreach(SchemeState.review_queue_active, _review_card),
                class_name="grid grid-cols-1 lg:grid-cols-2 gap-4",
            ),
            rx.el.div(
                rx.el.div(
                    rx.icon("inbox", class_name="h-8 w-8 text-gray-500"),
                    class_name="h-16 w-16 rounded-2xl bg-gray-100 border-2 border-gray-200 flex items-center justify-center mx-auto",
                ),
                rx.el.p(
                    "Queue is empty",
                    class_name="text-center text-lg font-bold text-gray-900 mt-4",
                ),
                rx.el.p(
                    "No new scheme submissions waiting to be published.",
                    class_name="text-center text-sm text-gray-600 font-medium mt-1",
                ),
                class_name="p-10 bg-white border-2 border-dashed border-gray-200 rounded-2xl",
            ),
        ),
        class_name="",
    )


# ---------- activity tab ----------


def _activity_row(a: ActivityItem) -> rx.Component:
    return rx.el.div(
        rx.el.div(
            rx.icon(a["icon"], class_name="h-4 w-4 " + a["color"]),
            class_name="h-9 w-9 rounded-lg border flex items-center justify-center shrink-0 "
            + a["bg"],
        ),
        rx.el.div(
            rx.el.p(
                rx.el.span(a["action"], class_name="font-bold text-gray-900"),
                rx.el.span(" • ", class_name="text-gray-400 mx-1"),
                rx.el.span(
                    a["actor"], class_name="text-gray-700 font-semibold"
                ),
                class_name="text-sm",
            ),
            rx.el.p(
                a["target"],
                class_name="text-xs text-gray-600 font-medium mt-0.5",
            ),
            class_name="flex-1 min-w-0",
        ),
        rx.el.span(
            a["time"],
            class_name="text-[11px] font-semibold text-gray-500 whitespace-nowrap",
        ),
        class_name="flex items-start gap-3 p-3 bg-white rounded-xl border-2 border-gray-200",
    )


def _activity_tab() -> rx.Component:
    return rx.el.div(
        rx.el.div(
            rx.el.div(
                rx.icon("history", class_name="h-5 w-5 text-orange-600"),
                rx.el.h3(
                    "Recent activity",
                    class_name="text-base font-bold text-gray-900",
                ),
                rx.el.span(
                    SchemeState.activity_log.length().to_string() + " events",
                    class_name="ml-auto text-xs font-bold text-gray-700 px-2.5 py-1 rounded-full bg-gray-100 border border-gray-200",
                ),
                class_name="flex items-center gap-2 mb-4",
            ),
            rx.el.div(
                rx.foreach(SchemeState.activity_log, _activity_row),
                class_name="flex flex-col gap-2",
            ),
            class_name="p-5 bg-white rounded-2xl border-2 border-gray-200",
        ),
        class_name="",
    )


# ---------- main panel ----------


def _tab_bar() -> rx.Component:
    return rx.el.div(
        _tab_button("overview", "Overview", "layout-dashboard"),
        _tab_button("schemes", "Schemes", "layers", SchemeState.total_schemes),
        _tab_button(
            "deadlines",
            "Deadlines",
            "calendar-days",
            SchemeState.deadline_review_schemes.length(),
        ),
        _tab_button(
            "sources",
            "Sources",
            "shield-check",
            SchemeState.unverified_source_schemes.length(),
        ),
        _tab_button(
            "pending", "Pending updates", "clock", SchemeState.pending_count
        ),
        _tab_button(
            "review", "Review queue", "inbox", SchemeState.review_count
        ),
        _tab_button("activity", "Activity", "history"),
        class_name="flex flex-wrap items-center gap-2 p-3 bg-white rounded-2xl border-2 border-gray-200",
    )


def admin_panel() -> rx.Component:
    return rx.cond(
        SchemeState.show_admin,
        rx.el.div(
            rx.el.div(
                on_click=SchemeState.toggle_admin,
                class_name="fixed inset-0 bg-gray-900/60 z-50 backdrop-blur-sm",
            ),
            rx.el.div(
                # header
                rx.el.div(
                    rx.el.div(
                        rx.el.div(
                            rx.icon("shield", class_name="h-5 w-5 text-white"),
                            class_name="h-11 w-11 rounded-xl bg-gradient-to-br from-gray-800 to-gray-900 flex items-center justify-center",
                        ),
                        rx.el.div(
                            rx.el.div(
                                rx.el.h2(
                                    "govSchemes Admin",
                                    class_name="text-xl font-bold text-gray-900",
                                ),
                                rx.el.span(
                                    "LOCAL PREVIEW",
                                    class_name="text-[10px] font-bold px-1.5 py-0.5 bg-amber-100 text-amber-800 rounded border border-amber-200",
                                ),
                                class_name="flex items-center gap-2",
                            ),
                            rx.el.p(
                                "Google sign-in will be enabled once real OAuth credentials are configured.",
                                class_name="text-xs text-gray-500 font-medium",
                            ),
                        ),
                        class_name="flex items-center gap-3",
                    ),
                    rx.el.button(
                        rx.icon("x", class_name="h-5 w-5"),
                        on_click=SchemeState.toggle_admin,
                        class_name="h-10 w-10 rounded-lg hover:bg-gray-100 flex items-center justify-center text-gray-500",
                    ),
                    class_name="flex items-center justify-between p-5 border-b-2 border-gray-200 bg-white",
                ),
                # tabs
                rx.el.div(
                    _tab_bar(),
                    class_name="px-5 pt-5",
                ),
                # content
                rx.el.div(
                    rx.match(
                        SchemeState.admin_tab,
                        ("overview", _overview_tab()),
                        ("schemes", _schemes_tab()),
                        ("deadlines", _deadlines_tab()),
                        ("sources", _sources_tab()),
                        ("pending", _pending_tab()),
                        ("review", _review_tab()),
                        ("activity", _activity_tab()),
                        _overview_tab(),
                    ),
                    class_name="p-5 overflow-y-auto flex-1",
                ),
                class_name="fixed inset-y-0 right-0 w-full lg:w-[68rem] max-w-full bg-stone-50 border-l-2 border-gray-200 z-50 flex flex-col shadow-2xl",
            ),
        ),
        rx.fragment(),
    )
