import reflex as rx


def footer() -> rx.Component:
    return rx.el.footer(
        rx.el.div(
            rx.el.div(
                rx.el.div(
                    rx.el.div(
                        rx.icon("landmark", class_name="h-5 w-5 text-white"),
                        class_name="h-10 w-10 rounded-lg bg-gradient-to-br from-orange-500 to-orange-600 flex items-center justify-center",
                    ),
                    rx.el.div(
                        rx.el.p(
                            rx.el.span(
                                "gov", class_name="font-bold text-gray-900"
                            ),
                            rx.el.span(
                                "Schemes", class_name="font-bold text-green-700"
                            ),
                            class_name="text-lg",
                        ),
                        rx.el.p(
                            "Made for the citizens of India",
                            class_name="text-xs text-gray-600 font-medium",
                        ),
                    ),
                    class_name="flex items-center gap-3",
                ),
                rx.el.div(
                    rx.el.a(
                        "About",
                        href="#",
                        class_name="text-sm font-semibold text-gray-700 hover:text-orange-700",
                    ),
                    rx.el.a(
                        "Privacy",
                        href="#",
                        class_name="text-sm font-semibold text-gray-700 hover:text-orange-700",
                    ),
                    rx.el.a(
                        "Contact",
                        href="#",
                        class_name="text-sm font-semibold text-gray-700 hover:text-orange-700",
                    ),
                    rx.el.a(
                        "Feedback",
                        href="#",
                        class_name="text-sm font-semibold text-gray-700 hover:text-orange-700",
                    ),
                    class_name="flex items-center gap-6",
                ),
                class_name="flex flex-col sm:flex-row items-center justify-between gap-4",
            ),
            rx.el.div(
                rx.el.p(
                    "govSchemes is an independent scheme-discovery portal. Always verify eligibility on the official government portal linked with each scheme.",
                    class_name="text-xs text-gray-600 font-medium text-center",
                ),
                rx.el.p(
                    "Created by Sandesh Patil",
                    class_name="text-xs text-gray-500 font-semibold text-center mt-3",
                ),
                class_name="mt-6 pt-6 border-t border-gray-200",
            ),
            class_name="max-w-7xl mx-auto px-4 sm:px-6 lg:px-8 py-8",
        ),
        class_name="bg-white border-t-2 border-gray-200 mt-8",
    )
