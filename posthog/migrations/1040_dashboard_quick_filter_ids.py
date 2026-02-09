# Generated manually

from django.db import migrations, models


class Migration(migrations.Migration):
    dependencies = [
        ("posthog", "1039_subscription_dashboard_export_insights"),
    ]

    operations = [
        migrations.AddField(
            model_name="dashboard",
            name="quick_filter_ids",
            field=models.JSONField(blank=True, default=list, null=True),
        ),
    ]
