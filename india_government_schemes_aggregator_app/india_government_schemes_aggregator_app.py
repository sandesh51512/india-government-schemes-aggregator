import reflex as rx
from india_government_schemes_aggregator_app.components.navbar import navbar
from india_government_schemes_aggregator_app.components.hero import hero
from india_government_schemes_aggregator_app.components.categories import categories_section
from india_government_schemes_aggregator_app.components.needs import needs_section
from india_government_schemes_aggregator_app.components.states_grid import states_grid
from india_government_schemes_aggregator_app.components.scheme_sections import central_section, state_section
from india_government_schemes_aggregator_app.components.scheme_finder import scheme_finder
from india_government_schemes_aggregator_app.components.verification_notice import verification_notice
from india_government_schemes_aggregator_app.components.shortlist_drawer import shortlist_drawer
from india_government_schemes_aggregator_app.components.admin_panel import admin_panel
from india_government_schemes_aggregator_app.components.footer import footer
from india_government_schemes_aggregator_app.states.scheme_state import SchemeState


def index() -> rx.Component:
    return rx.el.main(
        navbar(),
        hero(),
        verification_notice(),
        categories_section(),
        needs_section(),
        scheme_finder(),
        central_section(),
        states_grid(),
        state_section(),
        rx.el.button(
            rx.icon("bookmark", class_name="h-5 w-5"),
            rx.el.span(
                SchemeState.shortlist_count.to_string(),
                class_name="absolute -top-1 -right-1 h-5 w-5 rounded-full bg-red-500 text-white text-[10px] font-bold flex items-center justify-center border-2 border-white",
            ),
            on_click=SchemeState.toggle_shortlist_drawer,
            class_name="fixed bottom-6 right-6 z-30 h-14 w-14 rounded-full bg-gradient-to-br from-orange-500 to-orange-600 hover:from-orange-600 hover:to-orange-700 text-white shadow-lg flex items-center justify-center transition",
        ),
        footer(),
        admin_panel(),
        shortlist_drawer(),
        class_name="font-['Inter'] min-h-screen bg-stone-50 text-gray-900",
    )


app = rx.App(
    theme=rx.theme(appearance="light"),
    head_components=[
        rx.el.link(rel="preconnect", href="https://fonts.googleapis.com"),
        rx.el.link(
            rel="preconnect", href="https://fonts.gstatic.com", cross_origin=""
        ),
        rx.el.link(
            href="https://fonts.googleapis.com/css2?family=Inter:wght@400;500;600;700;800&display=swap",
            rel="stylesheet",
        ),
    ],
)
app.add_page(index, route="/")
