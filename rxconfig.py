import reflex as rx

config = rx.Config(
    app_name="india_government_schemes_aggregator_app",
    plugins=[rx.plugins.SitemapPlugin(), rx.plugins.TailwindV4Plugin()],
)
