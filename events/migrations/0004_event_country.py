from django.db import migrations, models


class Migration(migrations.Migration):

    dependencies = [
        ('events', '0003_group_discord_link'),
    ]

    operations = [
        migrations.AlterField(
            model_name='event',
            name='city',
            field=models.CharField(blank=True, max_length=100, null=True),
        ),
        migrations.AlterField(
            model_name='event',
            name='state',
            field=models.CharField(
                blank=True,
                help_text='State, province, or region, when the country has one.',
                max_length=100,
                null=True,
            ),
        ),
        migrations.AddField(
            model_name='event',
            name='country',
            field=models.CharField(blank=True, max_length=100, null=True),
        ),
    ]
