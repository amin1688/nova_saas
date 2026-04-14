app_name = "nova_saas"
app_title = "NOVA SaaS"
app_publisher = "NOVA"
app_description = "Customer tenancy and subscription utilities for NOVA ERP"
app_email = "admin@example.com"
app_license = "GPL-3.0-or-later"

scheduler_events = {
    "daily": [
        "nova_saas.tasks.daily.check_customer_expiry"
    ]
}
