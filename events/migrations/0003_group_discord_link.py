from django.db import migrations, models


class Migration(migrations.Migration):

    dependencies = [
        ('events', '0002_event_rsvp_close_date'),
    ]

    operations = [
        migrations.AddField(
            model_name='group',
            name='discord_link',
            field=models.URLField(blank=True, help_text="Invite link to the group's Discord server", null=True),
        ),
    ]
