import reflex as rx
from india_government_schemes_aggregator_app.states.scheme_state import SchemeState, StateInfo


def _state_tile(state: StateInfo) -> rx.Component:
    is_selected = SchemeState.selected_state == state["name"]
    return rx.el.button(
        rx.el.div(
            rx.el.div(class_name=f"h-2 w-2 rounded-full {state['flag_color']}"),
            rx.el.div(
                rx.el.p(
                    state["name"], class_name="text-sm font-bold text-gray-900"
                ),
                rx.el.p(
                    state["hindi"],
                    class_name="text-xs text-gray-500 font-medium",
                ),
                class_name="text-left",
            ),
            class_name="flex items-center gap-2.5",
        ),
        rx.el.div(
            rx.el.span(
                state["scheme_count"].to_string(),
                class_name="font-bold text-orange-700",
            ),
            class_name="text-xs px-2 py-1 rounded-md bg-orange-50 border border-orange-200",
        ),
        on_click=lambda: SchemeState.select_state(state["name"]),
        class_name=rx.cond(
            is_selected,
            "flex items-center justify-between gap-3 p-3.5 bg-white rounded-xl border-2 border-green-500 ring-2 ring-green-100 hover:shadow-sm transition cursor-pointer",
            "flex items-center justify-between gap-3 p-3.5 bg-white rounded-xl border-2 border-gray-200 hover:border-orange-400 hover:shadow-sm transition cursor-pointer",
        ),
    )


def states_grid() -> rx.Component:
    return rx.el.section(
        rx.el.div(
            rx.el.div(
                rx.el.div(
                    rx.el.div(
                        rx.icon("map-pin", class_name="h-5 w-5 text-green-700"),
                        class_name="h-10 w-10 rounded-lg bg-green-100 border border-green-200 flex items-center justify-center",
                    ),
                    rx.el.div(
                        rx.el.h2(
                            "Browse by State",
                            class_name="text-2xl font-bold text-gray-900",
                        ),
                        rx.el.p(
                            "Choose your state to see local schemes",
                            class_name="text-gray-600 font-medium",
                        ),
                    ),
                    class_name="flex items-center gap-3",
                ),
                rx.cond(
                    SchemeState.selected_state != "all",
                    rx.el.div(
                        rx.el.span(
                            "Filtering: ",
                            class_name="text-sm text-gray-600 font-medium",
                        ),
                        rx.el.span(
                            SchemeState.selected_state,
                            class_name="text-sm font-bold text-green-700",
                        ),
                        class_name="hidden sm:flex items-center gap-1 px-3 py-2 rounded-lg bg-green-50 border border-green-200",
                    ),
                    rx.fragment(),
                ),
                class_name="flex items-center justify-between mb-6",
            ),
            rx.el.div(
                rx.foreach(SchemeState.states_list, _state_tile),
                class_name="grid grid-cols-2 sm:grid-cols-3 lg:grid-cols-4 gap-3",
            ),
            class_name="max-w-7xl mx-auto px-4 sm:px-6 lg:px-8 py-10",
        ),
        class_name="",
    )
