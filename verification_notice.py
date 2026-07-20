import reflex as rx
from india_government_schemes_aggregator_app.states.scheme_state import SchemeState


def verification_notice() -> rx.Component:
    return rx.el.section(
        rx.el.div(
            rx.el.div(
                rx.el.div(
                    rx.el.div(
                        rx.icon(
                            "shield-check", class_name="h-5 w-5 text-green-700"
                        ),
                        class_name="h-11 w-11 rounded-xl bg-green-50 border-2 border-green-200 flex items-center justify-center shrink-0",
                    ),
                    rx.el.div(
                        rx.el.p(
                            "Always verify on the official portal",
                            class_name="text-base font-bold text-gray-900",
                        ),
                        rx.el.p(
                            "govSchemes is a curated discovery catalogue of ",
                            rx.el.span(
                                SchemeState.total_schemes.to_string() + "+",
                                class_name="font-bold text-orange-700",
                            ),
                            " widely-used central and state schemes. India has ",
                            rx.el.span(
                                "4,700+ notified schemes across 28 states and 8 UTs",
                                class_name="font-semibold text-gray-800",
                            ),
                            " and no single public API lists them all — details, eligibility and deadlines change often. Please confirm on each scheme's official government portal before you apply.",
                            class_name="text-sm text-gray-700 font-medium leading-relaxed mt-1",
                        ),
                    ),
                    class_name="flex items-start gap-3 flex-1",
                ),
                rx.el.div(
                    rx.el.div(
                        rx.icon(
                            "landmark", class_name="h-4 w-4 text-green-700"
                        ),
                        rx.el.span(
                            "Official portals only",
                            class_name="text-xs font-bold text-green-800",
                        ),
                        class_name="flex items-center gap-1.5 px-3 py-1.5 rounded-full bg-white border border-green-200",
                    ),
                    rx.el.div(
                        rx.icon(
                            "refresh-cw", class_name="h-4 w-4 text-orange-700"
                        ),
                        rx.el.span(
                            "Reviewed monthly",
                            class_name="text-xs font-bold text-orange-800",
                        ),
                        class_name="flex items-center gap-1.5 px-3 py-1.5 rounded-full bg-white border border-orange-200",
                    ),
                    rx.el.div(
                        rx.icon("gift", class_name="h-4 w-4 text-blue-700"),
                        rx.el.span(
                            "Free • No login",
                            class_name="text-xs font-bold text-blue-800",
                        ),
                        class_name="flex items-center gap-1.5 px-3 py-1.5 rounded-full bg-white border border-blue-200",
                    ),
                    class_name="flex flex-wrap items-center gap-2",
                ),
                class_name="flex flex-col lg:flex-row lg:items-center gap-4 justify-between",
            ),
            class_name="max-w-7xl mx-auto p-5 sm:p-6 bg-gradient-to-r from-orange-50/70 via-white to-green-50/70 border-2 border-orange-200/70 rounded-2xl",
        ),
        class_name="max-w-7xl mx-auto px-4 sm:px-6 lg:px-8 py-6",
    )
