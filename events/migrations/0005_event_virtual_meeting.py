from django.db import migrations, models


class Migration(migrations.Migration):

    dependencies = [
        ('events', '0004_event_country'),
    ]

    operations = [
        migrations.AddField(
            model_name='event',
            name='is_virtual',
            field=models.BooleanField(default=False, help_text='This event has an online meeting.'),
        ),
        migrations.AddField(
            model_name='event',
            name='meeting_link',
            field=models.URLField(blank=True, help_text='Link attendees use to join the online meeting.', max_length=500, null=True),
        ),
        migrations.AddField(
            model_name='event',
            name='meeting_place',
            field=models.CharField(blank=True, default='', help_text='Where the online meeting is held, such as Zoom or a Discord channel.', max_length=200),
        ),
    ]
