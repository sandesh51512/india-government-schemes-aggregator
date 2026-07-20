import reflex as rx
from india_government_schemes_aggregator_app.states.scheme_state import SchemeState


def navbar() -> rx.Component:
    return rx.el.header(
        rx.el.div(
            rx.el.div(
                rx.el.div(
                    rx.el.div(
                        rx.icon("landmark", class_name="h-7 w-7 text-white"),
                        class_name="h-12 w-12 rounded-xl bg-gradient-to-br from-orange-500 to-orange-600 flex items-center justify-center shadow-sm",
                    ),
                    rx.el.div(
                        rx.el.div(
                            rx.el.span(
                                "gov",
                                class_name="text-2xl font-bold text-gray-900",
                            ),
                            rx.el.span(
                                "Schemes",
                                class_name="text-2xl font-bold text-green-700",
                            ),
                            rx.el.span(
                                "BETA",
                                class_name="ml-2 text-[10px] font-bold px-1.5 py-0.5 bg-orange-100 text-orange-700 rounded border border-orange-200 align-middle",
                            ),
                            class_name="flex items-center",
                        ),
                        rx.el.p(
                            "Find every government scheme meant for you",
                            class_name="text-sm text-gray-600 font-medium",
                        ),
                    ),
                    class_name="flex items-center gap-3",
                ),
                rx.el.div(
                    rx.el.a(
                        rx.icon("phone", class_name="h-4 w-4"),
                        rx.el.span(
                            "Helpline: 1800-11-1234",
                            class_name="hidden md:inline",
                        ),
                        href="tel:18001111234",
                        class_name="flex items-center gap-2 px-4 py-2.5 rounded-lg bg-green-50 border border-green-200 text-green-800 hover:bg-green-100 transition font-semibold text-sm",
                    ),
                    rx.el.button(
                        rx.icon("shield", class_name="h-4 w-4"),
                        rx.el.span("Admin", class_name="hidden md:inline"),
                        on_click=SchemeState.toggle_admin,
                        class_name="flex items-center gap-2 px-4 py-2.5 rounded-lg bg-white border border-gray-300 text-gray-700 hover:bg-gray-50 transition font-semibold text-sm",
                    ),
                    class_name="flex items-center gap-2",
                ),
                class_name="flex items-center justify-between",
            ),
            class_name="max-w-7xl mx-auto px-4 sm:px-6 lg:px-8 py-4",
        ),
        class_name="bg-white border-b-2 border-gray-200 sticky top-0 z-40",
    )
