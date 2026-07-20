import reflex as rx
from india_government_schemes_aggregator_app.states.scheme_state import SchemeState, Scheme


def _shortlist_row(scheme: Scheme) -> rx.Component:
    is_central = scheme["level"] == "central"
    return rx.el.div(
        rx.el.div(
            rx.icon(scheme["icon"], class_name="h-5 w-5 text-white"),
            class_name=rx.cond(
                is_central,
                "h-10 w-10 rounded-lg bg-gradient-to-br from-orange-500 to-orange-600 flex items-center justify-center shrink-0",
                "h-10 w-10 rounded-lg bg-gradient-to-br from-green-600 to-green-700 flex items-center justify-center shrink-0",
            ),
        ),
        rx.el.div(
            rx.el.p(
                scheme["name"],
                class_name="text-sm font-bold text-gray-900 leading-snug",
            ),
            rx.el.p(
                scheme["benefit"],
                class_name="text-xs text-green-700 font-semibold mt-0.5",
            ),
            rx.el.div(
                rx.el.a(
                    rx.icon("external-link", class_name="h-3 w-3"),
                    "Open portal",
                    href=scheme["portal_url"],
                    target="_blank",
                    rel="noopener noreferrer",
                    class_name="inline-flex items-center gap-1 text-[11px] font-bold text-green-700 hover:text-green-800",
                ),
                rx.el.button(
                    rx.icon("trash-2", class_name="h-3 w-3"),
                    "Remove",
                    on_click=lambda: SchemeState.toggle_shortlist(scheme["id"]),
                    class_name="inline-flex items-center gap-1 text-[11px] font-bold text-red-600 hover:text-red-700",
                ),
                class_name="flex items-center gap-3 mt-1.5",
            ),
            class_name="flex-1 min-w-0",
        ),
        class_name="flex items-start gap-3 p-3 bg-white rounded-xl border-2 border-gray-200",
    )


def shortlist_drawer() -> rx.Component:
    return rx.cond(
        SchemeState.show_shortlist,
        rx.el.div(
            rx.el.div(
                on_click=SchemeState.toggle_shortlist_drawer,
                class_name="fixed inset-0 bg-gray-900/50 z-50",
            ),
            rx.el.div(
                rx.el.div(
                    rx.el.div(
                        rx.el.div(
                            rx.icon(
                                "bookmark-check",
                                class_name="h-5 w-5 text-white",
                            ),
                            class_name="h-10 w-10 rounded-lg bg-gradient-to-br from-orange-500 to-orange-600 flex items-center justify-center",
                        ),
                        rx.el.div(
                            rx.el.h2(
                                "Your Shortlist",
                                class_name="text-xl font-bold text-gray-900",
                            ),
                            rx.el.p(
                                SchemeState.shortlist_count.to_string()
                                + " saved schemes",
                                class_name="text-xs text-gray-500 font-medium",
                            ),
                        ),
                        class_name="flex items-center gap-3",
                    ),
                    rx.el.button(
                        rx.icon("x", class_name="h-5 w-5"),
                        on_click=SchemeState.toggle_shortlist_drawer,
                        class_name="h-10 w-10 rounded-lg hover:bg-gray-100 flex items-center justify-center text-gray-500",
                    ),
                    class_name="flex items-center justify-between p-5 border-b border-gray-200",
                ),
                rx.cond(
                    SchemeState.shortlist_count > 0,
                    rx.el.div(
                        rx.el.div(
                            rx.foreach(
                                SchemeState.shortlisted_schemes, _shortlist_row
                            ),
                            class_name="flex flex-col gap-3",
                        ),
                        rx.el.button(
                            rx.icon("trash-2", class_name="h-4 w-4"),
                            "Clear all",
                            on_click=SchemeState.clear_shortlist,
                            class_name="flex items-center justify-center gap-2 mt-5 w-full px-4 py-3 bg-white border-2 border-red-200 text-red-700 hover:bg-red-50 rounded-lg font-semibold text-sm",
                        ),
                        class_name="p-5 overflow-y-auto",
                    ),
                    rx.el.div(
                        rx.el.div(
                            rx.icon(
                                "bookmark-plus",
                                class_name="h-8 w-8 text-orange-600",
                            ),
                            class_name="h-16 w-16 rounded-2xl bg-orange-50 border-2 border-orange-100 flex items-center justify-center mx-auto",
                        ),
                        rx.el.p(
                            "No schemes saved yet",
                            class_name="text-center text-lg font-bold text-gray-900 mt-4",
                        ),
                        rx.el.p(
                            "Tap the bookmark icon on any scheme card to save it here for later.",
                            class_name="text-center text-sm text-gray-600 font-medium mt-1 max-w-xs mx-auto",
                        ),
                        rx.el.button(
                            "Browse schemes",
                            on_click=SchemeState.toggle_shortlist_drawer,
                            class_name="mt-5 mx-auto block px-5 py-2.5 rounded-lg bg-green-600 hover:bg-green-700 text-white font-semibold text-sm",
                        ),
                        class_name="p-10",
                    ),
                ),
                class_name="fixed right-0 top-0 bottom-0 w-full sm:w-[26rem] bg-stone-50 border-l-2 border-gray-200 z-50 flex flex-col",
            ),
        ),
        rx.fragment(),
    )
