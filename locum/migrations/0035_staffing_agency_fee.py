from django.db import migrations, models


class Migration(migrations.Migration):
    dependencies = [('locum', '0034_staffing_event_receipt')]

    operations = [
        migrations.AddField(
            model_name='staffingposition',
            name='agency_fee',
            field=models.DecimalField(blank=True, decimal_places=2, max_digits=8, null=True),
        ),
    ]
