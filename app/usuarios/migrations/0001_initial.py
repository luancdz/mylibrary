from django.db import migrations, models


class Migration(migrations.Migration):

    initial = True

    dependencies = [
    ]

    operations = [
        migrations.CreateModel(
            name='Usuario',
            fields=[
                ('id', models.BigAutoField(auto_created=True, primary_key=True, serialize=False, verbose_name='ID')),
                ('nome', models.CharField(max_length=150)),
                ('identificacao', models.CharField(max_length=50, unique=True)),
                ('contato', models.CharField(max_length=100)),
            ],
            options={
                'ordering': ['nome'],
            },
        ),
    ]
