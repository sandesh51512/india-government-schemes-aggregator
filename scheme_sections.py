import reflex as rx
from india_government_schemes_aggregator_app.states.scheme_state import SchemeState
from india_government_schemes_aggregator_app.components.scheme_card import scheme_card


def _section_header(
    icon: str, icon_bg: str, title: str, subtitle: str, count: rx.Var
) -> rx.Component:
    return rx.el.div(
        rx.el.div(
            rx.el.div(
                rx.icon(icon, class_name="h-6 w-6 text-white"),
                class_name=f"h-12 w-12 rounded-xl {icon_bg} flex items-center justify-center shadow-sm",
            ),
            rx.el.div(
                rx.el.h2(title, class_name="text-2xl font-bold text-gray-900"),
                rx.el.p(subtitle, class_name="text-gray-600 font-medium"),
            ),
            class_name="flex items-center gap-4",
        ),
        rx.el.div(
            rx.el.span(
                count.to_string(), class_name="text-lg font-bold text-gray-900"
            ),
            rx.el.span(
                " schemes",
                class_name="text-sm font-semibold text-gray-600 ml-1",
            ),
            class_name="px-4 py-2 rounded-full bg-white border-2 border-gray-200",
        ),
        class_name="flex items-center justify-between mb-6",
    )


def _empty_state(msg: str) -> rx.Component:
    return rx.el.div(
        rx.el.div(
            rx.icon("search-x", class_name="h-8 w-8 text-orange-600"),
            class_name="h-16 w-16 rounded-2xl bg-orange-50 border-2 border-orange-100 flex items-center justify-center mx-auto",
        ),
        rx.el.p(
            msg,
            class_name="text-gray-900 font-bold text-lg mt-4 text-center",
        ),
        rx.el.p(
            "Try removing a filter or resetting all to see more schemes.",
            class_name="text-gray-600 font-medium text-sm mt-1 text-center max-w-md mx-auto",
        ),
        rx.el.button(
            rx.icon("rotate-ccw", class_name="h-4 w-4"),
            "Reset all filters",
            on_click=SchemeState.clear_all,
            class_name="mt-5 mx-auto flex items-center gap-2 px-5 py-2.5 rounded-lg bg-gray-900 text-white hover:bg-gray-800 font-semibold text-sm",
        ),
        class_name="p-10 bg-white border-2 border-dashed border-gray-200 rounded-2xl",
    )


def central_section() -> rx.Component:
    return rx.el.section(
        rx.el.div(
            _section_header(
                "landmark",
                "bg-gradient-to-br from-orange-500 to-orange-600",
                "Central Government Schemes",
                "Available for all Indian citizens",
                SchemeState.central_schemes.length(),
            ),
            rx.cond(
                SchemeState.central_schemes.length() > 0,
                rx.el.div(
                    rx.foreach(SchemeState.central_schemes, scheme_card),
                    class_name="grid grid-cols-1 md:grid-cols-2 lg:grid-cols-3 gap-5",
                ),
                _empty_state("No central schemes match your filters"),
            ),
            class_name="max-w-7xl mx-auto px-4 sm:px-6 lg:px-8 py-10",
        ),
        class_name="",
    )


def state_section() -> rx.Component:
    return rx.el.section(
        rx.el.div(
            _section_header(
                "map",
                "bg-gradient-to-br from-green-600 to-green-700",
                "State Government Schemes",
                "Special schemes from your state",
                SchemeState.state_schemes.length(),
            ),
            rx.cond(
                SchemeState.state_schemes.length() > 0,
                rx.el.div(
                    rx.foreach(SchemeState.state_schemes, scheme_card),
                    class_name="grid grid-cols-1 md:grid-cols-2 lg:grid-cols-3 gap-5",
                ),
                _empty_state("No state schemes match your filters"),
            ),
            class_name="max-w-7xl mx-auto px-4 sm:px-6 lg:px-8 py-10",
        ),
        class_name="",
    )
