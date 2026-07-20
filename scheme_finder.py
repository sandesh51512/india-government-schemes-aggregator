import reflex as rx
from india_government_schemes_aggregator_app.states.scheme_state import SchemeState


def _level_pill(key: str, label: str, icon: str) -> rx.Component:
    is_active = SchemeState.selected_level == key
    return rx.el.button(
        rx.icon(icon, class_name="h-4 w-4"),
        rx.el.span(label, class_name="text-sm font-semibold"),
        on_click=lambda: SchemeState.set_level(key),
        class_name=rx.cond(
            is_active,
            "flex items-center gap-2 px-4 py-2.5 rounded-lg border-2 bg-green-600 text-white border-green-700 transition",
            "flex items-center gap-2 px-4 py-2.5 rounded-lg border-2 bg-white text-gray-800 border-gray-300 hover:border-orange-400 hover:bg-orange-50 transition",
        ),
    )


def _deadline_pill(opt: rx.Var) -> rx.Component:
    is_active = SchemeState.selected_deadline == opt["key"]
    return rx.el.button(
        rx.icon(opt["icon"], class_name="h-4 w-4"),
        rx.el.span(opt["label"], class_name="text-sm font-semibold"),
        on_click=lambda: SchemeState.set_deadline_filter(opt["key"]),
        class_name=rx.cond(
            is_active,
            "flex items-center gap-2 px-4 py-2.5 rounded-lg border-2 bg-orange-600 text-white border-orange-700 transition",
            "flex items-center gap-2 px-4 py-2.5 rounded-lg border-2 bg-white text-gray-800 border-gray-300 hover:border-orange-400 hover:bg-orange-50 transition",
        ),
    )


def _sort_pill(key: str, label: str) -> rx.Component:
    is_active = SchemeState.sort_by == key
    return rx.el.button(
        label,
        on_click=lambda: SchemeState.set_sort(key),
        class_name=rx.cond(
            is_active,
            "px-3 py-2 rounded-md bg-gray-900 text-white text-xs font-bold transition",
            "px-3 py-2 rounded-md bg-white text-gray-700 border border-gray-200 hover:border-orange-400 text-xs font-bold transition",
        ),
    )


def _active_chip(label: str, on_clear) -> rx.Component:
    return rx.el.button(
        rx.el.span(label, class_name="text-xs font-semibold text-gray-800"),
        rx.icon("x", class_name="h-3 w-3 text-gray-600"),
        on_click=on_clear,
        class_name="flex items-center gap-1.5 px-2.5 py-1 rounded-full bg-white border border-gray-300 hover:border-red-400 hover:bg-red-50 transition",
    )


def scheme_finder() -> rx.Component:
    return rx.el.section(
        rx.el.div(
            rx.el.div(
                rx.el.div(
                    rx.el.div(
                        rx.icon("filter", class_name="h-5 w-5 text-orange-600"),
                        class_name="h-10 w-10 rounded-lg bg-orange-100 border border-orange-200 flex items-center justify-center",
                    ),
                    rx.el.div(
                        rx.el.h2(
                            "Scheme Finder",
                            class_name="text-2xl font-bold text-gray-900",
                        ),
                        rx.el.p(
                            "Refine your search — showing ",
                            rx.el.span(
                                SchemeState.filtered_schemes.length().to_string(),
                                class_name="font-bold text-green-700",
                            ),
                            " of ",
                            SchemeState.total_schemes.to_string(),
                            " schemes",
                            class_name="text-gray-600 font-medium",
                        ),
                    ),
                    class_name="flex items-center gap-3",
                ),
                rx.el.div(
                    rx.el.button(
                        rx.icon("bookmark", class_name="h-4 w-4"),
                        rx.el.span("Shortlist", class_name="hidden sm:inline"),
                        rx.el.span(
                            SchemeState.shortlist_count.to_string(),
                            class_name="ml-1 text-[11px] font-bold px-1.5 py-0.5 rounded-full bg-orange-500 text-white",
                        ),
                        on_click=SchemeState.toggle_shortlist_drawer,
                        class_name="flex items-center gap-2 px-4 py-2.5 rounded-lg bg-white border-2 border-orange-300 text-orange-800 hover:bg-orange-50 font-semibold text-sm",
                    ),
                    rx.cond(
                        SchemeState.active_filter_count > 0,
                        rx.el.button(
                            rx.icon("rotate-ccw", class_name="h-4 w-4"),
                            rx.el.span(
                                "Reset all", class_name="hidden sm:inline"
                            ),
                            on_click=SchemeState.clear_all,
                            class_name="flex items-center gap-2 px-4 py-2.5 rounded-lg bg-gray-900 text-white hover:bg-gray-800 font-semibold text-sm",
                        ),
                        rx.fragment(),
                    ),
                    class_name="flex items-center gap-2",
                ),
                class_name="flex items-center justify-between mb-5 flex-wrap gap-3",
            ),
            rx.el.div(
                rx.el.div(
                    rx.icon(
                        "search", class_name="h-5 w-5 text-gray-500 shrink-0"
                    ),
                    rx.el.input(
                        placeholder="Type a scheme name, keyword or ministry — e.g. solar, awas, scholarship",
                        default_value=SchemeState.search_query,
                        on_change=SchemeState.set_search.debounce(300),
                        class_name="flex-1 bg-transparent outline-none text-base font-medium placeholder-gray-400 text-gray-900",
                    ),
                    rx.cond(
                        SchemeState.search_query != "",
                        rx.el.button(
                            rx.icon("x", class_name="h-4 w-4"),
                            on_click=lambda: SchemeState.set_search(""),
                            class_name="h-8 w-8 rounded-lg hover:bg-gray-100 flex items-center justify-center text-gray-500",
                        ),
                        rx.fragment(),
                    ),
                    class_name="flex items-center gap-3 bg-white border-2 border-gray-300 rounded-xl px-4 py-3 focus-within:border-green-500 focus-within:ring-4 focus-within:ring-green-100 transition",
                ),
                class_name="mb-5",
            ),
            rx.el.div(
                rx.el.div(
                    rx.el.p(
                        "Scheme Level",
                        class_name="text-[11px] font-bold text-gray-500 uppercase tracking-wider mb-2",
                    ),
                    rx.el.div(
                        _level_pill("all", "All", "layers"),
                        _level_pill("central", "Central", "landmark"),
                        _level_pill("state", "State", "map"),
                        class_name="flex flex-wrap gap-2",
                    ),
                ),
                rx.el.div(
                    rx.el.p(
                        "Sort by",
                        class_name="text-[11px] font-bold text-gray-500 uppercase tracking-wider mb-2",
                    ),
                    rx.el.div(
                        _sort_pill("recommended", "Recommended"),
                        _sort_pill("newest", "Newest first"),
                        _sort_pill("name", "A – Z"),
                        class_name="flex flex-wrap gap-2",
                    ),
                ),
                class_name="grid grid-cols-1 md:grid-cols-2 gap-5",
            ),
            rx.el.div(
                rx.el.div(
                    rx.el.p(
                        "Deadline status",
                        class_name="text-[11px] font-bold text-gray-500 uppercase tracking-wider",
                    ),
                    rx.el.p(
                        "We use standard labels — exact dates change and must be confirmed on the official portal.",
                        class_name="text-[11px] text-gray-500 font-medium",
                    ),
                    class_name="mb-2",
                ),
                rx.el.div(
                    rx.foreach(SchemeState.deadline_options, _deadline_pill),
                    class_name="flex flex-wrap gap-2",
                ),
                class_name="mt-5",
            ),
            rx.cond(
                SchemeState.active_filter_count > 0,
                rx.el.div(
                    rx.el.p(
                        "Active filters:",
                        class_name="text-xs font-bold text-gray-600 uppercase tracking-wider",
                    ),
                    rx.el.div(
                        rx.cond(
                            SchemeState.search_query != "",
                            _active_chip(
                                f'"{SchemeState.search_query}"',
                                lambda: SchemeState.set_search(""),
                            ),
                            rx.fragment(),
                        ),
                        rx.cond(
                            SchemeState.selected_category != "all",
                            _active_chip(
                                SchemeState.selected_category,
                                lambda: SchemeState.select_category(
                                    SchemeState.selected_category
                                ),
                            ),
                            rx.fragment(),
                        ),
                        rx.cond(
                            SchemeState.selected_state != "all",
                            _active_chip(
                                SchemeState.selected_state,
                                lambda: SchemeState.select_state(
                                    SchemeState.selected_state
                                ),
                            ),
                            rx.fragment(),
                        ),
                        rx.cond(
                            SchemeState.selected_need != "",
                            _active_chip(
                                SchemeState.selected_need,
                                lambda: SchemeState.select_need(
                                    SchemeState.selected_need
                                ),
                            ),
                            rx.fragment(),
                        ),
                        rx.cond(
                            SchemeState.selected_level != "all",
                            _active_chip(
                                SchemeState.selected_level,
                                lambda: SchemeState.set_level("all"),
                            ),
                            rx.fragment(),
                        ),
                        rx.cond(
                            SchemeState.selected_deadline != "all",
                            _active_chip(
                                SchemeState.selected_deadline,
                                lambda: SchemeState.set_deadline_filter("all"),
                            ),
                            rx.fragment(),
                        ),
                        class_name="flex flex-wrap items-center gap-2",
                    ),
                    class_name="mt-5 pt-5 border-t border-gray-200 flex flex-wrap items-center gap-3",
                ),
                rx.fragment(),
            ),
            class_name="max-w-7xl mx-auto p-6 sm:p-8 bg-white rounded-3xl border-2 border-gray-200",
        ),
        class_name="max-w-7xl mx-auto px-4 sm:px-6 lg:px-8 py-10",
    )
