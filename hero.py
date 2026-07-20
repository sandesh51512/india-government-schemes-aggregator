import reflex as rx
from india_government_schemes_aggregator_app.states.scheme_state import SchemeState


def _stat(icon: str, value: str, label: str, color: str) -> rx.Component:
    return rx.el.div(
        rx.el.div(
            rx.icon(icon, class_name=f"h-6 w-6 {color}"),
            class_name="h-12 w-12 rounded-lg bg-white border border-gray-200 flex items-center justify-center",
        ),
        rx.el.div(
            rx.el.p(
                value,
                class_name="text-2xl font-bold text-gray-900 leading-tight",
            ),
            rx.el.p(label, class_name="text-sm text-gray-600 font-medium"),
        ),
        class_name="flex items-center gap-3",
    )


def hero() -> rx.Component:
    return rx.el.section(
        rx.el.div(
            rx.el.div(
                rx.el.div(
                    rx.icon("sparkles", class_name="h-4 w-4"),
                    rx.el.span(
                        "Official Government Schemes • Free Access",
                        class_name="",
                    ),
                    class_name="inline-flex items-center gap-2 px-3 py-1.5 rounded-full bg-orange-100 text-orange-800 border border-orange-200 text-xs font-bold uppercase tracking-wide",
                ),
                rx.el.h1(
                    "Every scheme you deserve, in one place.",
                    class_name="text-4xl sm:text-5xl font-bold text-gray-900 mt-4 leading-tight",
                ),
                rx.el.p(
                    "Discover Central and State government schemes made for farmers, students, women, business owners and senior citizens. Simple language. No login needed.",
                    class_name="text-lg text-gray-700 mt-3 font-medium max-w-2xl",
                ),
                rx.el.div(
                    rx.el.div(
                        rx.icon(
                            "search",
                            class_name="h-5 w-5 text-gray-500 shrink-0",
                        ),
                        rx.el.input(
                            placeholder="Search: e.g. Kisan, Ayushman, scholarship, awas...",
                            default_value=SchemeState.search_query,
                            on_change=SchemeState.set_search.debounce(300),
                            class_name="flex-1 bg-transparent outline-none text-base font-medium placeholder-gray-400 text-gray-900",
                        ),
                        rx.cond(
                            SchemeState.search_query != "",
                            rx.el.button(
                                rx.icon("x", class_name="h-4 w-4"),
                                on_click=SchemeState.clear_all,
                                class_name="h-8 w-8 rounded-lg hover:bg-gray-100 flex items-center justify-center text-gray-500",
                            ),
                            rx.fragment(),
                        ),
                        class_name="flex items-center gap-3 bg-white border-2 border-gray-300 rounded-xl px-4 py-3.5 focus-within:border-green-500 focus-within:ring-4 focus-within:ring-green-100 transition",
                    ),
                    class_name="mt-6 max-w-2xl",
                ),
                class_name="",
            ),
            rx.el.div(
                _stat(
                    "layers",
                    SchemeState.total_schemes.to_string() + "+",
                    "Total Schemes",
                    "text-orange-600",
                ),
                _stat(
                    "landmark",
                    SchemeState.central_count.to_string() + "+",
                    "Central Schemes",
                    "text-green-700",
                ),
                _stat(
                    "map",
                    SchemeState.state_count.to_string() + "+",
                    "State Schemes",
                    "text-blue-700",
                ),
                _stat("users", "50 Cr+", "Beneficiaries", "text-pink-700"),
                class_name="grid grid-cols-2 lg:grid-cols-4 gap-4 mt-8 pt-8 border-t border-gray-200",
            ),
            class_name="max-w-7xl mx-auto px-4 sm:px-6 lg:px-8 py-10",
        ),
        class_name="bg-gradient-to-b from-orange-50/60 via-white to-white border-b border-gray-200",
    )
