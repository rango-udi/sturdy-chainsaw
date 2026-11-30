# SPDX-License-Identifier: AGPL-3.0-only
from django.db import migrations, models
import django.db.models.deletion


class Migration(migrations.Migration):
    dependencies = [('accounts', '0010_default_address')]

    operations = [
        migrations.CreateModel(
            name='SocialIdentity',
            fields=[
                ('id', models.BigAutoField(auto_created=True, primary_key=True, serialize=False, verbose_name='ID')),
                ('provider', models.CharField(choices=[('GOOGLE', 'Google'), ('FACEBOOK', 'Facebook')], max_length=16)),
                ('subject', models.CharField(max_length=255)),
                ('created_at', models.DateTimeField(auto_now_add=True)),
                ('user', models.ForeignKey(on_delete=django.db.models.deletion.CASCADE, related_name='social_identities', to='accounts.user')),
            ],
        ),
        migrations.AddConstraint(
            model_name='socialidentity',
            constraint=models.UniqueConstraint(fields=('provider', 'subject'), name='social_identity_provider_subject_unique'),
        ),
        migrations.AddIndex(
            model_name='socialidentity',
            index=models.Index(fields=['user', 'provider'], name='social_identity_user_provider'),
        ),
    ]