from django.db import migrations, models


class Migration(migrations.Migration):
    initial = True

    dependencies = []

    operations = [
        migrations.CreateModel(
            name="Course",
            fields=[
                ("id", models.BigAutoField(auto_created=True, primary_key=True, serialize=False, verbose_name="ID")),
                ("title", models.CharField(max_length=120)),
                ("category", models.CharField(choices=[("programming", "Programming"), ("language", "Natural language")], max_length=20)),
                ("subject", models.CharField(max_length=60)),
                ("description", models.TextField()),
                ("outline", models.TextField(blank=True, help_text="Add one lesson or topic per line.")),
                ("created_at", models.DateTimeField(auto_now_add=True)),
            ],
            options={"ordering": ["-created_at", "title"]},
        ),
    ]
