from django.db import migrations


class Migration(migrations.Migration):

    dependencies = [
        ('events', '0001_initial'),
    ]

    operations = [
        migrations.SeparateDatabaseAndState(
            state_operations=[],
            database_operations=[
                migrations.RunSQL(
                    sql='ALTER TABLE events_event ADD COLUMN IF NOT EXISTS rsvp_close_date date NULL;',
                    reverse_sql='ALTER TABLE events_event DROP COLUMN IF EXISTS rsvp_close_date;',
                ),
            ],
        ),
    ]
