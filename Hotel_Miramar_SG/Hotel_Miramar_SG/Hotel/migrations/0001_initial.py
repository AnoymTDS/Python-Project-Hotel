# myapp/migrations/0001_initial.py
from django.db import migrations, models

import django.db.models.deletion

class Migration(migrations.Migration):

    initial = True

    dependencies = [
        # Specify any dependencies if there are any, usually it might look like ('other_app', '0001_initial'),
    ]

    operations = [
        migrations.CreateModel(
            name='Room',
            fields=[
                ('id', models.AutoField(auto_created=True, primary_key=True, serialize=False, verbose_name='ID')),
                ('free_wifi', models.BooleanField(default=True)),
                ('electric_kettle', models.BooleanField(default=True)),
                ('room_safe', models.BooleanField(default=True)),
                ('hair_dryer', models.BooleanField(default=True)),
                ('tv_with_mirror_casting', models.BooleanField(default=True)),
                ('rain_shower', models.BooleanField(default=True)),
                ('work_desk', models.BooleanField(default=True)),
                ('is_booked', models.BooleanField(default=False)),
                ('bath_robe_slippers', models.BooleanField(default=True)),
            ],
        ),
    
        migrations.CreateModel(
            name='Standard_room',
            fields=[
                ('room_ptr', models.OneToOneField(auto_created=True, on_delete=models.CASCADE, parent_link=True, primary_key=True, serialize=False, to='myapp.Room')),
                ('bed_type', models.CharField(default='2 twin or 1 king', max_length=255)),
                ('breakfast', models.BooleanField(default=False)),
                ('room_information', models.TextField(default="With our Standard Room, you will have everything you need for a comfortable stay and a good night’s sleep. Enjoy the large bed, in-room coffee and tea facilities, and free Wi-Fi. Other services include a magnifying mirror and a hairdryer. Choose between double or twin beds.")),
                ('max_occupancy', models.CharField(default='2 adults and 1 child(0-11)', max_length=255)),
                ('lounge_access', models.BooleanField(default=False)),
                ('size_of_room', models.CharField(default='29m²', max_length=255)),
            ],
        ),
    
        migrations.CreateModel(
            name='Executive_suite',
            fields=[
                ('room_ptr', models.OneToOneField(auto_created=True, on_delete=django.db.models.deletion.CASCADE, parent_link=True, primary_key=True, serialize=False, to='Hotel.room')),
                ('bed_type', models.CharField(default='1 or 2 king', max_length=255)),
                ('breakfast', models.BooleanField(default=True)),
                ('room_information', models.TextField(default='Our Executive Room allows guests to relax in a large lounge area with natural light, enjoy an extensive selection of drinks from the minibar, and browse a range of daily newspapers and magazines. Free Wi-Fi, a coffee machine, and delicious snacks ensure a comfortable stay.')),
                ('max_occupancy', models.CharField(default='2 adults 1-2 children(0-11)', max_length=255)),
                ('lounge_access', models.BooleanField(default=True)),
                ('size_of_room', models.CharField(default='42m²', max_length=255)),
                ('lagoon_view', models.BooleanField(default=True)),
                ('Balcony', models.BooleanField(default=True)),
                ('living_room', models.BooleanField(default=True)),
            ],
            bases=('Hotel.room',),
        ),
        migrations.CreateModel(
            name='Family_room',
            fields=[
                ('room_ptr', models.OneToOneField(auto_created=True, on_delete=django.db.models.deletion.CASCADE, parent_link=True, primary_key=True, serialize=False, to='Hotel.room')),
                ('bed_type', models.CharField(default='2 king', max_length=255)),
                ('breakfast', models.BooleanField(default=False)),
                ('room_information', models.TextField(default='When traveling with friends or family, book multiple rooms together for optimal space and convenience. Enjoy your privacy while being conveniently close to the rest of your group, along with all the amenities of our Standard Rooms.')),
                ('max_occupancy', models.CharField(default='2 adults and 1-3 children(0-11)', max_length=255)),
                ('lounge_access', models.BooleanField(default=False)),
                ('size_of_room', models.CharField(default='32m²', max_length=255)),
            ],
            bases=('Hotel.room',),
        ),
        migrations.CreateModel(
            name='Premium_room',
            fields=[
                ('room_ptr', models.OneToOneField(auto_created=True, on_delete=django.db.models.deletion.CASCADE, parent_link=True, primary_key=True, serialize=False, to='Hotel.room')),
                ('bed_type', models.CharField(default='2 twin or 1 king', max_length=255)),
                ('breakfast', models.BooleanField(default=False)),
                ('room_information', models.TextField(default='Our Premium Rooms are ideal if you enjoy spacious surroundings. They include the same amenities as the Superior Rooms, while also offering more space for extra comfort.')),
                ('max_occupancy', models.CharField(default='2 adults', max_length=255)),
                ('lounge_access', models.BooleanField(default=True)),
                ('size_of_room', models.CharField(default='32m²', max_length=255)),
                ('lagoon_view', models.BooleanField(default=True)),
                ('city_view', models.BooleanField(default=False)),
            ],
            bases=('Hotel.room',),
        ),
        migrations.CreateModel(
            name='Presidential_suite',
            fields=[
                ('room_ptr', models.OneToOneField(auto_created=True, on_delete=django.db.models.deletion.CASCADE, parent_link=True, primary_key=True, serialize=False, to='Hotel.room')),
                ('bed_type', models.CharField(default='2 king', max_length=255)),
                ('breakfast', models.BooleanField(default=True)),
                ('room_information', models.TextField(default='The expansive Presidential Suite boasts a separate living area and two bedrooms, ideal for families and friends. Enjoy a hot drink from the coffee machine, while unwinding in your bathrobe and slippers after a day of sightseeing. Link your phone or laptop to the TV to watch films from your personal collection.')),
                ('max_occupancy', models.CharField(default='2 adults 1-3 children(0-11)', max_length=255)),
                ('lounge_access', models.BooleanField(default=True)),
                ('size_of_room', models.CharField(default='100m²', max_length=255)),
                ('lagoon_view', models.BooleanField(default=True)),
                ('living_room', models.BooleanField(default=True)),
            ],
            bases=('Hotel.room',),
        ),
        migrations.CreateModel(
            name='Standard_room',
            fields=[
                ('room_ptr', models.OneToOneField(auto_created=True, on_delete=django.db.models.deletion.CASCADE, parent_link=True, primary_key=True, serialize=False, to='Hotel.room')),
                ('bed_type', models.CharField(default='2 twin or 1 king', max_length=255)),
                ('breakfast', models.BooleanField(default=False)),
                ('room_information', models.TextField(default='With our Standard Room, you will have everything you need for a comfortable stay and a good night’s sleep. Enjoy the large bed, in-room coffee and tea facilities, and free Wi-Fi. Other services include a magnifying mirror and a hairdryer. Choose between double or twin beds.')),
                ('max_occupancy', models.CharField(default='2 adults and 1 child(0-11)', max_length=255)),
                ('lounge_access', models.BooleanField(default=False)),
                ('size_of_room', models.CharField(default='29m²', max_length=255)),
            ],
            bases=('Hotel.room',),
        ),
        migrations.CreateModel(
            name='Standard_suite',
            fields=[
                ('room_ptr', models.OneToOneField(auto_created=True, on_delete=django.db.models.deletion.CASCADE, parent_link=True, primary_key=True, serialize=False, to='Hotel.room')),
                ('bed_type', models.CharField(default='1 or 2 king', max_length=255)),
                ('breakfast', models.BooleanField(default=False)),
                ('room_information', models.TextField(default='Our Executive Room allows guests to relax in a large lounge area with natural light, enjoy an extensive selection of drinks from the minibar, and browse a range of daily newspapers and magazines. Free Wi-Fi, a coffee machine, and delicious snacks ensure a comfortable stay.')),
                ('max_occupancy', models.CharField(default='2 adults 1 child(0-11)', max_length=255)),
                ('lounge_access', models.BooleanField(default=True)),
                ('size_of_room', models.CharField(default='42m²', max_length=255)),
                ('lagoon_view', models.BooleanField(default=True)),
                ('living_room', models.BooleanField(default=True)),
            ],
            bases=('Hotel.room',),
        ),
        migrations.CreateModel(
            name='Superior_room',
            fields=[
                ('room_ptr', models.OneToOneField(auto_created=True, on_delete=django.db.models.deletion.CASCADE, parent_link=True, primary_key=True, serialize=False, to='Hotel.room')),
                ('bed_type', models.CharField(default='2 twin or 1 king', max_length=255)),
                ('breakfast', models.BooleanField(default=False)),
                ('room_information', models.TextField(default='For extra space, book one of our Superior Rooms. With the in-room espresso machine, there’s no reason to wait for your first cup of coffee. Everything you need is already in the room. Whether you prefer twin, queen, or king beds, we guarantee an exceptional level of comfort.')),
                ('max_occupancy', models.CharField(default='2 adults and 1 child(0-11)', max_length=255)),
                ('lounge_access', models.BooleanField(default=False)),
                ('size_of_room', models.CharField(default='72m²', max_length=255)),
            ],
            bases=('Hotel.room',),
        ),
    ]
