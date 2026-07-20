import reflex as rx
from india_government_schemes_aggregator_app.states.scheme_state import Scheme, SchemeState


def scheme_card(scheme: Scheme) -> rx.Component:
    is_central = scheme["level"] == "central"
    is_saved = SchemeState.shortlisted_ids.contains(scheme["id"])
    return rx.el.article(
        rx.el.div(
            rx.el.div(
                rx.el.div(
                    rx.icon(scheme["icon"], class_name="h-6 w-6 text-white"),
                    class_name=rx.cond(
                        is_central,
                        "h-12 w-12 rounded-xl bg-gradient-to-br from-orange-500 to-orange-600 flex items-center justify-center shrink-0",
                        "h-12 w-12 rounded-xl bg-gradient-to-br from-green-600 to-green-700 flex items-center justify-center shrink-0",
                    ),
                ),
                rx.el.div(
                    rx.cond(
                        is_central,
                        rx.el.span(
                            rx.icon("landmark", class_name="h-3 w-3"),
                            "Central",
                            class_name="inline-flex items-center gap-1 text-[10px] font-bold uppercase tracking-wider px-2 py-0.5 rounded-full bg-orange-100 text-orange-800 border border-orange-200",
                        ),
                        rx.el.span(
                            rx.icon("map-pin", class_name="h-3 w-3"),
                            scheme["state"],
                            class_name="inline-flex items-center gap-1 text-[10px] font-bold uppercase tracking-wider px-2 py-0.5 rounded-full bg-green-100 text-green-800 border border-green-200",
                        ),
                    ),
                    rx.cond(
                        scheme["is_new"],
                        rx.el.span(
                            "NEW",
                            class_name="ml-1 text-[10px] font-bold px-1.5 py-0.5 rounded bg-red-100 text-red-700 border border-red-200",
                        ),
                        rx.fragment(),
                    ),
                    rx.el.span(
                        rx.icon(scheme["deadline_icon"], class_name="h-3 w-3"),
                        scheme["deadline_label"],
                        class_name=scheme["deadline_class"],
                    ),
                    rx.el.button(
                        rx.cond(
                            is_saved,
                            rx.icon(
                                "bookmark-check",
                                class_name="h-4 w-4 text-orange-600 fill-orange-500",
                            ),
                            rx.icon(
                                "bookmark", class_name="h-4 w-4 text-gray-500"
                            ),
                        ),
                        on_click=lambda: SchemeState.toggle_shortlist(
                            scheme["id"]
                        ),
                        class_name=rx.cond(
                            is_saved,
                            "ml-1 h-8 w-8 rounded-lg bg-orange-50 border border-orange-200 hover:bg-orange-100 flex items-center justify-center transition",
                            "ml-1 h-8 w-8 rounded-lg bg-white border border-gray-200 hover:border-orange-300 hover:bg-orange-50 flex items-center justify-center transition",
                        ),
                        title="Save to shortlist",
                    ),
                    class_name="flex items-center gap-1 flex-wrap justify-end",
                ),
                class_name="flex items-start justify-between gap-3",
            ),
            rx.el.h3(
                scheme["name"],
                class_name="text-lg font-bold text-gray-900 mt-4 leading-snug",
            ),
            rx.el.p(
                scheme["hindi_name"],
                class_name="text-sm text-gray-500 font-medium",
            ),
            rx.el.p(
                scheme["description"],
                class_name="text-sm text-gray-700 font-medium mt-3 leading-relaxed",
            ),
            rx.el.div(
                rx.el.div(
                    rx.el.p(
                        "Benefit",
                        class_name="text-[10px] font-bold text-gray-500 uppercase tracking-wider",
                    ),
                    rx.el.p(
                        scheme["benefit"],
                        class_name="text-sm font-bold text-green-700",
                    ),
                ),
                rx.el.div(
                    rx.el.p(
                        "Beneficiaries",
                        class_name="text-[10px] font-bold text-gray-500 uppercase tracking-wider",
                    ),
                    rx.el.p(
                        scheme["beneficiaries"],
                        class_name="text-sm font-bold text-gray-900",
                    ),
                ),
                class_name="grid grid-cols-2 gap-3 mt-4 p-3 rounded-xl bg-gray-50 border border-gray-100",
            ),
            rx.el.div(
                rx.el.div(
                    rx.icon(
                        "badge-check",
                        class_name="h-4 w-4 text-green-700 shrink-0 mt-0.5",
                    ),
                    rx.el.div(
                        rx.el.p(
                            "Who can apply",
                            class_name="text-[10px] font-bold text-gray-500 uppercase tracking-wider",
                        ),
                        rx.el.p(
                            scheme["eligibility"],
                            class_name="text-xs text-gray-800 font-semibold leading-snug",
                        ),
                    ),
                    class_name="flex items-start gap-2",
                ),
                rx.el.div(
                    rx.el.span(
                        rx.icon("calendar", class_name="h-3 w-3"),
                        rx.el.span("Age: ", class_name="text-gray-500"),
                        scheme["age_range"],
                        class_name="inline-flex items-center gap-1 text-[11px] font-semibold text-gray-700 px-2 py-1 rounded-md bg-white border border-gray-200",
                    ),
                    rx.el.span(
                        rx.icon("indian-rupee", class_name="h-3 w-3"),
                        scheme["income_criteria"],
                        class_name="inline-flex items-center gap-1 text-[11px] font-semibold text-gray-700 px-2 py-1 rounded-md bg-white border border-gray-200",
                    ),
                    class_name="flex flex-wrap gap-1.5 mt-2",
                ),
                class_name="mt-3 p-3 rounded-xl bg-green-50/60 border border-green-100",
            ),
            rx.el.div(
                rx.icon("building-2", class_name="h-3.5 w-3.5 text-gray-500"),
                rx.el.span(
                    scheme["ministry"],
                    class_name="text-xs text-gray-600 font-medium",
                ),
                class_name="flex items-center gap-1.5 mt-3",
            ),
            rx.el.div(
                rx.icon(
                    "info",
                    class_name="h-3.5 w-3.5 text-gray-500 shrink-0 mt-0.5",
                ),
                rx.el.p(
                    scheme["deadline_detail"],
                    class_name="text-xs text-gray-700 font-medium leading-snug",
                ),
                class_name="flex items-start gap-1.5 mt-2",
            ),
            rx.el.div(
                rx.el.span(
                    rx.icon("rocket", class_name="h-3 w-3 text-gray-500"),
                    rx.el.span("Launched ", class_name="text-gray-500"),
                    rx.el.span(
                        scheme["launch_year"].to_string(),
                        class_name="text-gray-900 font-bold",
                    ),
                    class_name="inline-flex items-center gap-1 text-[11px] font-semibold px-2 py-0.5 rounded-full bg-white border border-gray-200",
                ),
                rx.el.span(
                    rx.icon("refresh-cw", class_name="h-3 w-3 text-gray-500"),
                    rx.el.span(
                        scheme["last_updated"],
                        class_name="text-gray-800 font-semibold",
                    ),
                    class_name="inline-flex items-center gap-1 text-[11px] px-2 py-0.5 rounded-full bg-white border border-gray-200",
                ),
                rx.cond(
                    scheme["verified_source"],
                    rx.el.span(
                        rx.icon(
                            "badge-check", class_name="h-3 w-3 text-green-700"
                        ),
                        rx.el.span(
                            "Official .gov.in source",
                            class_name="text-green-800 font-bold",
                        ),
                        class_name="inline-flex items-center gap-1 text-[11px] px-2 py-0.5 rounded-full bg-green-50 border border-green-200",
                    ),
                    rx.el.span(
                        rx.icon(
                            "shield-alert", class_name="h-3 w-3 text-amber-700"
                        ),
                        rx.el.span(
                            "Verify on official portal",
                            class_name="text-amber-800 font-bold",
                        ),
                        class_name="inline-flex items-center gap-1 text-[11px] px-2 py-0.5 rounded-full bg-amber-50 border border-amber-200",
                    ),
                ),
                class_name="flex flex-wrap items-center gap-1.5 mt-3 pt-3 border-t border-gray-100",
            ),
            rx.el.button(
                rx.cond(
                    SchemeState.expanded_ids.contains(scheme["id"]),
                    rx.el.span(
                        rx.icon("chevron-up", class_name="h-4 w-4"),
                        "Hide how to apply",
                        class_name="inline-flex items-center gap-1.5",
                    ),
                    rx.el.span(
                        rx.icon("chevron-down", class_name="h-4 w-4"),
                        "How to apply & documents",
                        class_name="inline-flex items-center gap-1.5",
                    ),
                ),
                on_click=lambda: SchemeState.toggle_expand(scheme["id"]),
                class_name="mt-3 w-full flex items-center justify-center gap-1.5 px-3 py-2.5 rounded-xl bg-orange-50 border-2 border-orange-200 hover:bg-orange-100 text-orange-800 text-xs font-bold transition",
            ),
            rx.cond(
                SchemeState.expanded_ids.contains(scheme["id"]),
                rx.el.div(
                    rx.el.div(
                        rx.el.div(
                            rx.icon(
                                "file-text",
                                class_name="h-4 w-4 text-orange-700",
                            ),
                            rx.el.p(
                                "Documents needed",
                                class_name="text-xs font-bold text-gray-900",
                            ),
                            class_name="flex items-center gap-1.5 mb-2",
                        ),
                        rx.el.ul(
                            rx.foreach(
                                scheme["documents"],
                                lambda d: rx.el.li(
                                    rx.icon(
                                        "check",
                                        class_name="h-3 w-3 text-green-700 shrink-0 mt-0.5",
                                    ),
                                    rx.el.span(
                                        d,
                                        class_name="text-xs text-gray-800 font-medium leading-snug",
                                    ),
                                    class_name="flex items-start gap-1.5",
                                ),
                            ),
                            class_name="flex flex-col gap-1.5",
                        ),
                        class_name="p-3 rounded-xl bg-white border border-orange-100 mb-3",
                    ),
                    rx.el.div(
                        rx.el.div(
                            rx.icon(
                                "list-checks",
                                class_name="h-4 w-4 text-green-700",
                            ),
                            rx.el.p(
                                "How to apply — step by step",
                                class_name="text-xs font-bold text-gray-900",
                            ),
                            class_name="flex items-center gap-1.5 mb-2",
                        ),
                        rx.el.ol(
                            rx.foreach(
                                scheme["application_steps"],
                                lambda step, idx: rx.el.li(
                                    rx.el.span(
                                        (idx + 1).to_string(),
                                        class_name="shrink-0 h-5 w-5 rounded-full bg-green-600 text-white text-[10px] font-bold flex items-center justify-center mt-0.5",
                                    ),
                                    rx.el.span(
                                        step,
                                        class_name="text-xs text-gray-800 font-medium leading-snug",
                                    ),
                                    class_name="flex items-start gap-2",
                                ),
                            ),
                            class_name="flex flex-col gap-2",
                        ),
                        class_name="p-3 rounded-xl bg-white border border-green-100",
                    ),
                    rx.el.div(
                        rx.icon(
                            "shield-check",
                            class_name="h-3.5 w-3.5 text-green-700 shrink-0 mt-0.5",
                        ),
                        rx.el.p(
                            "Always confirm eligibility, benefit and deadline on the official portal before you apply.",
                            class_name="text-[11px] text-gray-700 font-semibold leading-snug",
                        ),
                        class_name="flex items-start gap-1.5 mt-3",
                    ),
                    class_name="mt-3 p-3 rounded-xl bg-orange-50/60 border border-orange-100",
                ),
                rx.fragment(),
            ),
            class_name="p-5",
        ),
        rx.el.a(
            rx.icon("external-link", class_name="h-4 w-4"),
            rx.el.span("Visit Official Portal", class_name=""),
            rx.icon("arrow-right", class_name="h-4 w-4 ml-auto"),
            href=scheme["portal_url"],
            target="_blank",
            rel="noopener noreferrer",
            class_name="flex items-center gap-2 w-full px-5 py-3.5 bg-gradient-to-r from-green-600 to-green-700 hover:from-green-700 hover:to-green-800 text-white font-bold text-sm border-t-2 border-green-800/20 transition",
        ),
        class_name=rx.cond(
            is_saved,
            "bg-white rounded-2xl border-2 border-orange-400 ring-2 ring-orange-100 hover:shadow-lg transition overflow-hidden flex flex-col",
            "bg-white rounded-2xl border-2 border-gray-200 hover:border-orange-400 hover:shadow-lg transition overflow-hidden flex flex-col",
        ),
    )
