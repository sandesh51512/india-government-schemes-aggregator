import reflex as rx
from india_government_schemes_aggregator_app.states.scheme_state import SchemeState, QuickNeed


def _need_pill(need: QuickNeed) -> rx.Component:
    is_selected = SchemeState.selected_need == need["key"]
    return rx.el.button(
        rx.icon(need["icon"], class_name="h-5 w-5"),
        rx.el.span(need["label"], class_name="font-semibold text-sm"),
        on_click=lambda: SchemeState.select_need(need["key"]),
        class_name=rx.cond(
            is_selected,
            "flex items-center gap-2 px-4 py-3 rounded-xl border-2 bg-green-600 text-white border-green-700 transition",
            need["class_name"],
        ),
    )


def needs_section() -> rx.Component:
    return rx.el.section(
        rx.el.div(
            rx.el.div(
                rx.el.div(
                    rx.el.div(
                        rx.icon(
                            "compass", class_name="h-5 w-5 text-orange-600"
                        ),
                        class_name="h-10 w-10 rounded-lg bg-orange-100 border border-orange-200 flex items-center justify-center",
                    ),
                    rx.el.div(
                        rx.el.h2(
                            "What do you need help with?",
                            class_name="text-2xl font-bold text-gray-900",
                        ),
                        rx.el.p(
                            "Pick a topic — we'll show you relevant schemes",
                            class_name="text-gray-600 font-medium",
                        ),
                    ),
                    class_name="flex items-center gap-3",
                ),
                class_name="mb-6",
            ),
            rx.el.div(
                rx.foreach(SchemeState.quick_needs, _need_pill),
                class_name="flex flex-wrap gap-3",
            ),
            class_name="max-w-7xl mx-auto px-4 sm:px-6 lg:px-8 py-10 bg-orange-50/40 rounded-3xl border border-orange-100",
        ),
        class_name="max-w-7xl mx-auto px-4 sm:px-6 lg:px-8",
    )
