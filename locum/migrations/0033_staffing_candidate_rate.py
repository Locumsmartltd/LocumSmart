from django.db import migrations, models


class Migration(migrations.Migration):
    dependencies = [('locum', '0032_staffing_attendance_and_replacements')]

    operations = [
        migrations.AddField(
            model_name='staffingposition',
            name='candidate_rate',
            field=models.DecimalField(blank=True, decimal_places=2, max_digits=8, null=True),
        ),
    ]
