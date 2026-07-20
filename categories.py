import reflex as rx
from india_government_schemes_aggregator_app.states.scheme_state import SchemeState, UserCategory


def _category_card(cat: UserCategory) -> rx.Component:
    is_selected = SchemeState.selected_category == cat["key"]
    return rx.el.button(
        rx.el.div(
            rx.el.div(
                rx.icon(cat["icon"], class_name=f"h-8 w-8 {cat['color']}"),
                class_name=f"h-16 w-16 rounded-2xl {cat['bg']} border-2 {cat['border']} flex items-center justify-center",
            ),
            rx.cond(
                is_selected,
                rx.el.div(
                    rx.icon("check", class_name="h-4 w-4 text-white"),
                    class_name="absolute -top-1 -right-1 h-6 w-6 rounded-full bg-green-600 border-2 border-white flex items-center justify-center",
                ),
                rx.fragment(),
            ),
            class_name="relative",
        ),
        rx.el.div(
            rx.el.p(
                cat["label"],
                class_name="text-base font-bold text-gray-900 mt-4",
            ),
            rx.el.p(
                cat["hindi_label"],
                class_name="text-sm text-gray-600 font-medium",
            ),
            rx.el.div(
                rx.el.span(cat["count"].to_string(), class_name="font-bold"),
                rx.el.span(" schemes", class_name=""),
                class_name=f"mt-2 inline-flex items-center gap-1 text-xs font-semibold px-2.5 py-1 rounded-full {cat['bg']} {cat['color']} border {cat['border']}",
            ),
        ),
        on_click=lambda: SchemeState.select_category(cat["key"]),
        class_name=rx.cond(
            is_selected,
            "flex flex-col items-center text-center p-5 bg-white rounded-2xl border-2 border-green-500 ring-4 ring-green-100 hover:shadow-sm transition cursor-pointer",
            "flex flex-col items-center text-center p-5 bg-white rounded-2xl border-2 border-gray-200 hover:border-orange-400 hover:shadow-sm transition cursor-pointer",
        ),
    )


def categories_section() -> rx.Component:
    return rx.el.section(
        rx.el.div(
            rx.el.div(
                rx.el.div(
                    rx.el.h2(
                        "Who are you?",
                        class_name="text-2xl font-bold text-gray-900",
                    ),
                    rx.el.p(
                        "Tap your category to see schemes made for you",
                        class_name="text-gray-600 font-medium mt-1",
                    ),
                ),
                rx.cond(
                    SchemeState.selected_category != "all",
                    rx.el.button(
                        rx.icon("rotate-ccw", class_name="h-4 w-4"),
                        "Show all",
                        on_click=lambda: SchemeState.select_category(
                            SchemeState.selected_category
                        ),
                        class_name="flex items-center gap-2 px-4 py-2 rounded-lg bg-white border border-gray-300 text-gray-700 hover:bg-gray-50 text-sm font-semibold",
                    ),
                    rx.fragment(),
                ),
                class_name="flex items-end justify-between mb-6",
            ),
            rx.el.div(
                rx.foreach(SchemeState.user_categories, _category_card),
                class_name="grid grid-cols-2 sm:grid-cols-3 lg:grid-cols-5 gap-4",
            ),
            class_name="max-w-7xl mx-auto px-4 sm:px-6 lg:px-8 py-10",
        ),
        class_name="",
    )
