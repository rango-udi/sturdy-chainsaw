# SPDX-License-Identifier: AGPL-3.0-only
"""Apply explicit fuzcake wallet choices without resetting private deployment values."""
import os
from pathlib import Path
import tempfile
import unittest
from unittest.mock import patch
from configure_fuzcake_setup import configure_fuzcake
from env_files import read_env


class FuzcakeConfigurationTests(unittest.TestCase):
    def test_multi_shop_profile_preserves_runtime_and_rejects_partial_invalid_write(self):
        with tempfile.TemporaryDirectory() as directory:
            root=Path(directory);runtime=root/'.env';profile=root/'.env.fuzcake'
            runtime.write_text('DJANGO_SECRET_KEY=preserved-private-binding\nPOLICY_MULTI_SHOP_QUOTE_MINUTES=7\n')
            profile.write_text('POLICY_MULTI_SHOP_ENABLED=true\nPOLICY_MULTI_SHOP_MAX_SHOPS=12\n')
            with patch.dict(os.environ,{'FUZCAKE_SETUP_ACK':'CREATE_FUZCAKE_DATA'}):configure_fuzcake(root)
            values=read_env(runtime)
            self.assertEqual(values['POLICY_MULTI_SHOP_ENABLED'],'true')
            self.assertEqual(values['POLICY_MULTI_SHOP_QUOTE_MINUTES'],'7')
            self.assertEqual(values['DJANGO_SECRET_KEY'],'preserved-private-binding')
            before=runtime.read_bytes()
            for suffix,value in [('ENABLED','yes'),('MAX_SHOPS','1'),('QUOTE_MINUTES','61'),('TERMS_VERSION','v11'),('INSTRUCTIONS','""')]:
                profile.write_text('POLICY_MULTI_SHOP_'+suffix+'='+value+'\n')
                with patch.dict(os.environ,{'FUZCAKE_SETUP_ACK':'CREATE_FUZCAKE_DATA'}),self.assertRaises(ValueError):configure_fuzcake(root)
                self.assertEqual(runtime.read_bytes(),before)

    def test_private_message_profile_overrides_and_invalid_input_are_atomic(self):
        with tempfile.TemporaryDirectory() as directory:
            root=Path(directory);runtime=root/'.env';profile=root/'.env.fuzcake'
            runtime.write_text('DJANGO_SECRET_KEY=preserved-private-binding\nPOLICY_DIRECT_MESSAGING_BODY_MAX_LENGTH=4000\n')
            profile.write_text('POLICY_DIRECT_MESSAGING_ENABLED=false\nPOLICY_DIRECT_MESSAGING_UPLOADS_ENABLED=false\nPOLICY_DIRECT_MESSAGING_PAGE_SIZE=7\nPOLICY_DIRECT_MESSAGING_VIDEO_MAX_SECONDS=120\n')
            with patch.dict(os.environ,{'FUZCAKE_SETUP_ACK':'CREATE_FUZCAKE_DATA'}):configure_fuzcake(root)
            values=read_env(runtime)
            self.assertEqual(values['POLICY_DIRECT_MESSAGING_ENABLED'],'false')
            self.assertEqual(values['POLICY_DIRECT_MESSAGING_UPLOADS_ENABLED'],'false')
            self.assertEqual(values['POLICY_DIRECT_MESSAGING_PAGE_SIZE'],'7')
            self.assertEqual(values['POLICY_DIRECT_MESSAGING_VIDEO_MAX_SECONDS'],'120')
            self.assertEqual(values['POLICY_DIRECT_MESSAGING_BODY_MAX_LENGTH'],'4000')
            self.assertEqual(values['DJANGO_SECRET_KEY'],'preserved-private-binding')
            before=runtime.read_bytes()
            for suffix,value in (('ENABLED','wrong'),('UPLOADS_ENABLED','wrong'),('MAX_ATTACHMENTS','11'),('STAGING_HOURS','169'),('VIDEO_MAX_SECONDS','0'),('IMAGE_MAX_PIXELS','many')):
                profile.write_text('POLICY_DIRECT_MESSAGING_'+suffix+'='+value+'\n')
                with patch.dict(os.environ,{'FUZCAKE_SETUP_ACK':'CREATE_FUZCAKE_DATA'}),self.assertRaises(ValueError):configure_fuzcake(root)
                self.assertEqual(runtime.read_bytes(),before)

    def test_order_credit_profile_terms_flags_and_limits_are_atomic(self):
        with tempfile.TemporaryDirectory() as directory:
            root=Path(directory);runtime=root/'.env';profile=root/'.env.fuzcake'
            runtime.write_text('DJANGO_SECRET_KEY=preserved-private-binding\nPOLICY_WALLET_PAYMENTS_MAX_AMOUNT_VND=80000000\n')
            profile.write_text('POLICY_WALLET_PAYMENTS_ENABLED=false\nPOLICY_WALLET_PAYMENTS_AUTO_RELEASE_ENABLED=false\nPOLICY_WALLET_PAYMENTS_RELEASE_DAYS=9\nPOLICY_WALLET_PAYMENTS_PAGE_SIZE=8\nPOLICY_WALLET_PAYMENTS_BATCH_SIZE=11\nPOLICY_WALLET_PAYMENTS_TERMS_VERSION=5.0.1\nPOLICY_WALLET_PAYMENTS_INSTRUCTIONS="Read the nine-day settlement terms."\n')
            with patch.dict(os.environ,{'FUZCAKE_SETUP_ACK':'CREATE_FUZCAKE_DATA'}):configure_fuzcake(root)
            values=read_env(runtime)
            for suffix,expected in (('ENABLED','false'),('AUTO_RELEASE_ENABLED','false'),('RELEASE_DAYS','9'),
                    ('MAX_AMOUNT_VND','80000000'),('PAGE_SIZE','8'),('BATCH_SIZE','11'),('TERMS_VERSION','5.0.1')):
                self.assertEqual(values['POLICY_WALLET_PAYMENTS_'+suffix],expected)
            self.assertEqual(values['DJANGO_SECRET_KEY'],'preserved-private-binding')
            self.assertEqual(values['POLICY_WALLET_PAYMENTS_INSTRUCTIONS'],'Read the nine-day settlement terms.')
            before=runtime.read_bytes()
            for invalid in ('ENABLED=invalid','AUTO_RELEASE_ENABLED=invalid','RELEASE_DAYS=0','RELEASE_DAYS=31',
                    'MAX_AMOUNT_VND=0','MAX_AMOUNT_VND=1000000000000000000','PAGE_SIZE=101','BATCH_SIZE=wrong',
                    'TERMS_VERSION=5.0','INSTRUCTIONS=""','INSTRUCTIONS='+('x'*4001)):
                profile.write_text('POLICY_WALLET_PAYMENTS_'+invalid+'\n')
                with patch.dict(os.environ,{'FUZCAKE_SETUP_ACK':'CREATE_FUZCAKE_DATA'}),self.assertRaises(ValueError):configure_fuzcake(root)
                self.assertEqual(runtime.read_bytes(),before)
            profile.write_text('')
            with patch.dict(os.environ,{'FUZCAKE_SETUP_ACK':'CREATE_FUZCAKE_DATA'}):configure_fuzcake(root)
            values=read_env(runtime)
            self.assertEqual(values['POLICY_WALLET_PAYMENTS_ENABLED'],'true')
            self.assertEqual(values['POLICY_WALLET_PAYMENTS_AUTO_RELEASE_ENABLED'],'true')
            self.assertEqual(values['POLICY_WALLET_PAYMENTS_RELEASE_DAYS'],'9')

    def test_product_review_profile_switch_limits_and_atomic_failure(self):
        with tempfile.TemporaryDirectory() as directory:
            root=Path(directory);runtime=root/'.env';profile=root/'.env.fuzcake'
            runtime.write_text('DJANGO_SECRET_KEY=preserved\nPOLICY_PRODUCT_REVIEWS_BODY_MAX_LENGTH=4000\n')
            profile.write_text('POLICY_PRODUCT_REVIEWS_ENABLED=false\nPOLICY_PRODUCT_REVIEWS_PAGE_SIZE=8\nPOLICY_PRODUCT_REVIEWS_MAX_EVENTS=40\nPOLICY_PRODUCT_REVIEWS_REPLY_MAX_LENGTH=2000\n')
            with patch.dict(os.environ,{'FUZCAKE_SETUP_ACK':'CREATE_FUZCAKE_DATA'}):configure_fuzcake(root)
            values=read_env(runtime)
            self.assertEqual(values['POLICY_PRODUCT_REVIEWS_ENABLED'],'false')
            self.assertEqual(values['POLICY_PRODUCT_REVIEWS_BODY_MAX_LENGTH'],'4000')
            self.assertEqual(values['POLICY_PRODUCT_REVIEWS_REPLY_MAX_LENGTH'],'2000')
            self.assertEqual(values['POLICY_PRODUCT_REVIEWS_PAGE_SIZE'],'8')
            self.assertEqual(values['DJANGO_SECRET_KEY'],'preserved')
            before=runtime.read_bytes()
            for invalid in ('ENABLED=invalid','PAGE_SIZE=101','MAX_EVENTS=4','BODY_MAX_LENGTH=0','REPLY_MAX_LENGTH=wrong'):
                profile.write_text('POLICY_PRODUCT_REVIEWS_'+invalid+'\n')
                with patch.dict(os.environ,{'FUZCAKE_SETUP_ACK':'CREATE_FUZCAKE_DATA'}),self.assertRaises(ValueError):configure_fuzcake(root)
                self.assertEqual(runtime.read_bytes(),before)

    def test_courier_profile_switch_tariff_and_invalid_values_are_atomic(self):
        with tempfile.TemporaryDirectory() as directory:
            root=Path(directory);runtime=root/'.env';profile=root/'.env.fuzcake'
            runtime.write_text('DJANGO_SECRET_KEY=preserved\nPOLICY_FUZCAKE_DELIVERY_MAX_FEE_VND="1000000"\n')
            profile.write_text('POLICY_FUZCAKE_DELIVERY_ENABLED=false\nPOLICY_FUZCAKE_DELIVERY_BASE_FEE_VND=30000\nPOLICY_FUZCAKE_DELIVERY_ADDITIONAL_ITEM_FEE_VND=2000\nPOLICY_FUZCAKE_DELIVERY_MAX_EVENTS=30\nPOLICY_FUZCAKE_DELIVERY_PAGE_SIZE=10\nPOLICY_FUZCAKE_DELIVERY_MAX_REQUESTS=5\n')
            with patch.dict(os.environ,{'FUZCAKE_SETUP_ACK':'CREATE_FUZCAKE_DATA'}):configure_fuzcake(root)
            values=read_env(runtime)
            self.assertEqual(values['POLICY_FUZCAKE_DELIVERY_ENABLED'],'false')
            self.assertEqual(values['POLICY_FUZCAKE_DELIVERY_BASE_FEE_VND'],'30000')
            self.assertEqual(values['POLICY_FUZCAKE_DELIVERY_ADDITIONAL_ITEM_FEE_VND'],'2000')
            self.assertEqual(values['DJANGO_SECRET_KEY'],'preserved')
            before=runtime.read_bytes()
            for invalid in ('ENABLED=invalid','PAGE_SIZE=0','MAX_REQUESTS=101','MAX_EVENTS=4','BASE_FEE_VND=-1',
                    'ADDITIONAL_ITEM_FEE_VND=wrong','MAX_FEE_VND=29999'):
                profile.write_text('POLICY_FUZCAKE_DELIVERY_'+invalid+'\n')
                with patch.dict(os.environ,{'FUZCAKE_SETUP_ACK':'CREATE_FUZCAKE_DATA'}),self.assertRaises(ValueError):configure_fuzcake(root)
                self.assertEqual(runtime.read_bytes(),before)

    def test_carrier_limits_profile_overrides_and_invalid_bounds_preserve_runtime(self):
        with tempfile.TemporaryDirectory() as directory:
            root=Path(directory);runtime=root/'.env'
            runtime.write_text('POLICY_CARRIER_CHANGES_PAGE_SIZE=12\nDJANGO_SECRET_KEY=preserved\n')
            profile=root/'.env.fuzcake';profile.write_text('POLICY_CARRIER_CHANGES_PAGE_SIZE=8\nPOLICY_CARRIER_CHANGES_MAX_REQUESTS=30\nPOLICY_CARRIER_CHANGES_REASON_MAX_LENGTH=700\n')
            with patch.dict(os.environ,{'FUZCAKE_SETUP_ACK':'CREATE_FUZCAKE_DATA'}):configure_fuzcake(root)
            values=read_env(runtime)
            self.assertEqual([values[key] for key in ('POLICY_CARRIER_CHANGES_PAGE_SIZE','POLICY_CARRIER_CHANGES_MAX_REQUESTS','POLICY_CARRIER_CHANGES_REASON_MAX_LENGTH')],['8','30','700'])
            before=runtime.read_bytes()
            for invalid in ('POLICY_CARRIER_CHANGES_PAGE_SIZE=0\n','POLICY_CARRIER_CHANGES_MAX_REQUESTS=101\n','POLICY_CARRIER_CHANGES_REASON_MAX_LENGTH=9\n','POLICY_CARRIER_CHANGES_PAGE_SIZE=wrong\n'):
                profile.write_text(invalid)
                with patch.dict(os.environ,{'FUZCAKE_SETUP_ACK':'CREATE_FUZCAKE_DATA'}),self.assertRaises(ValueError):configure_fuzcake(root)
                self.assertEqual(runtime.read_bytes(),before)

    def test_carrier_changes_profile_switch_and_invalid_value_are_atomic(self):
        for flag in ('true','false','invalid'):
            with self.subTest(flag=flag),tempfile.TemporaryDirectory() as directory:
                root=Path(directory);runtime=root/'.env';runtime.write_text('FUZCAKE_ENABLED=false\nDJANGO_SECRET_KEY=preserved\n')
                (root/'.env.fuzcake').write_text('POLICY_CARRIER_CHANGES_ENABLED='+flag+'\n')
                with patch.dict(os.environ,{'FUZCAKE_SETUP_ACK':'CREATE_FUZCAKE_DATA'}):
                    if flag=='invalid':
                        before=runtime.read_bytes()
                        with self.assertRaises(ValueError):configure_fuzcake(root)
                        self.assertEqual(runtime.read_bytes(),before)
                    else:
                        configure_fuzcake(root)
                        values=read_env(runtime)
                        self.assertEqual(values['POLICY_CARRIER_CHANGES_ENABLED'],flag)
                        self.assertEqual(values['DJANGO_SECRET_KEY'],'preserved')

    def test_wallet_profile_applies_explicit_switch_and_bounds_and_preserves_secrets(self):
        with tempfile.TemporaryDirectory() as directory:
            root=Path(directory)
            (root/'.env').write_text('DJANGO_SECRET_KEY=preserved-private-binding\nFUZCAKE_WALLET_TOPUP_ENABLED=false\nFUZCAKE_WALLET_TOPUP_MAX_AMOUNT=25000000\nPOLICY_ACCOUNTS_REGISTRATION_EMAIL_ENABLED=false\nPOLICY_ACCOUNTS_REGISTRATION_EMAIL_VERIFICATION_REQUIRED=true\n')
            (root/'.env.fuzcake').write_text('FUZCAKE_WALLET_TOPUP_ENABLED=true\nFUZCAKE_WALLET_TOPUP_MAX_AMOUNT=40000000\nFUZCAKE_WALLET_TOPUPS_PER_HOUR=12\nCATALOG_SEARCH_PRICE_DIGITS=24\nCATALOG_SEARCH_PRICE_DECIMALS=4\n')
            with patch.dict(os.environ, {'FUZCAKE_SETUP_ACK':'CREATE_FUZCAKE_DATA'}):
                configure_fuzcake(root)
            values=read_env(root/'.env')
            self.assertEqual(values['FUZCAKE_WALLET_TOPUP_ENABLED'], 'true')
            self.assertEqual(values['FUZCAKE_WALLET_TOPUP_MAX_AMOUNT'], '40000000')
            self.assertEqual(values['FUZCAKE_WALLET_TOPUPS_PER_HOUR'], '12')
            self.assertEqual(values['DJANGO_SECRET_KEY'], 'preserved-private-binding')
            self.assertEqual(values['FUZCAKE_ENABLED'], 'true')
            self.assertEqual(values['POLICY_ACCOUNTS_REGISTRATION_EMAIL_ENABLED'], 'true')
            self.assertEqual(values['POLICY_ACCOUNTS_REGISTRATION_EMAIL_VERIFICATION_REQUIRED'], 'true')
            self.assertEqual(values['CATALOG_SEARCH_PRICE_DIGITS'],'24')
            self.assertEqual(values['CATALOG_SEARCH_PRICE_DECIMALS'],'4')

            first=(root/'.env').read_bytes()
            with patch.dict(os.environ, {'FUZCAKE_SETUP_ACK':'CREATE_FUZCAKE_DATA'}):
                configure_fuzcake(root)
            self.assertEqual((root/'.env').read_bytes(), first)

    def test_gradesubmit_flags_and_limits_are_explicit_atomic_and_preserve_existing_values(self):
        with tempfile.TemporaryDirectory() as directory:
            root=Path(directory);runtime=root/'.env';profile=root/'.env.fuzcake'
            runtime.write_text('DJANGO_SECRET_KEY=preserved\nPOLICY_GRADING_JOURNEY_MAX_EVENTS=700\n')
            profile.write_text('POLICY_GRADING_JOURNEY_ENABLED=true\nPOLICY_GRADING_JOURNEY_FUZCAKE_DELEGATION_ENABLED=false\nPOLICY_GRADING_JOURNEY_PAGE_SIZE=15\n')
            with patch.dict(os.environ, {'FUZCAKE_SETUP_ACK':'CREATE_FUZCAKE_DATA'}):configure_fuzcake(root)
            values=read_env(runtime)
            self.assertEqual(values['POLICY_GRADING_JOURNEY_ENABLED'],'true')
            self.assertEqual(values['POLICY_GRADING_JOURNEY_FUZCAKE_DELEGATION_ENABLED'],'false')
            self.assertEqual(values['POLICY_GRADING_JOURNEY_PAGE_SIZE'],'15')
            self.assertEqual(values['POLICY_GRADING_JOURNEY_MAX_EVENTS'],'700')
            before=runtime.read_bytes()
            for suffix,value in (('ENABLED','invalid'),('FUZCAKE_DELEGATION_ENABLED','invalid'),('PAGE_SIZE','101'),('MAX_EVENTS','49'),('DETAIL_RETENTION_DAYS','0'),('CLEANUP_BATCH_SIZE','501')):
                profile.write_text('POLICY_GRADING_JOURNEY_'+suffix+'='+value+'\n')
                with patch.dict(os.environ, {'FUZCAKE_SETUP_ACK':'CREATE_FUZCAKE_DATA'}),self.assertRaises(ValueError):configure_fuzcake(root)
                self.assertEqual(runtime.read_bytes(),before)
            self.assertEqual(read_env(runtime)['DJANGO_SECRET_KEY'],'preserved')

    def test_wallet_statement_page_bound_is_optional_validated_and_atomic(self):
        with tempfile.TemporaryDirectory() as directory:
            root=Path(directory)
            runtime=root/'.env';profile=root/'.env.fuzcake'
            for value in ('0','101','invalid'):
                runtime.write_text('DJANGO_SECRET_KEY=preserved\nFUZCAKE_WALLET_STATEMENT_PAGE_SIZE=25\n')
                profile.write_text('FUZCAKE_WALLET_STATEMENT_PAGE_SIZE='+value+'\n')
                before=runtime.read_bytes()
                with patch.dict(os.environ, {'FUZCAKE_SETUP_ACK':'CREATE_FUZCAKE_DATA'}), self.assertRaises(ValueError):
                    configure_fuzcake(root)
                self.assertEqual(runtime.read_bytes(),before)
            profile.write_text('FUZCAKE_WALLET_STATEMENT_PAGE_SIZE=10\n')
            with patch.dict(os.environ, {'FUZCAKE_SETUP_ACK':'CREATE_FUZCAKE_DATA'}):configure_fuzcake(root)
            self.assertEqual(read_env(runtime)['FUZCAKE_WALLET_STATEMENT_PAGE_SIZE'],'10')
            profile.write_text('')
            with patch.dict(os.environ, {'FUZCAKE_SETUP_ACK':'CREATE_FUZCAKE_DATA'}):configure_fuzcake(root)
            self.assertEqual(read_env(runtime)['FUZCAKE_WALLET_STATEMENT_PAGE_SIZE'],'10')

    def test_missing_ack_leaves_configuration_untouched(self):
        with tempfile.TemporaryDirectory() as directory:
            root=Path(directory);path=root/'.env';path.write_text('FUZCAKE_ENABLED=false\n')
            original=path.read_bytes()
            with patch.dict(os.environ, {'FUZCAKE_SETUP_ACK':''}), self.assertRaises(ValueError):
                configure_fuzcake(root)
            self.assertEqual(path.read_bytes(), original)

    def test_invalid_profile_cannot_partially_enable_runtime_workflows(self):
        for profile in (None, 'BROKEN_LINE\n', 'PLATFORM_NAME=One\nPLATFORM_NAME=Two\n'):
            with self.subTest(profile=profile), tempfile.TemporaryDirectory() as directory:
                root=Path(directory);path=root/'.env'
                path.write_text('# Keep operator formatting and private values\nDJANGO_SECRET_KEY=keep-this\nPOLICY_WAREHOUSE_ENABLED=false\nFUZCAKE_ENABLED=false\n')
                path.chmod(0o600)
                if profile is not None:(root/'.env.fuzcake').write_text(profile)
                original=path.read_bytes()
                with patch.dict(os.environ, {'FUZCAKE_SETUP_ACK':'CREATE_FUZCAKE_DATA'}):
                    with self.assertRaises((ValueError,FileNotFoundError)):configure_fuzcake(root)
                self.assertEqual(path.read_bytes(),original)
                self.assertEqual(path.stat().st_mode & 0o777,0o600)

    def test_all_fuzcake_changes_commit_with_one_atomic_replacement(self):
        with tempfile.TemporaryDirectory() as directory:
            root=Path(directory);path=root/'.env'
            path.write_text('DJANGO_SECRET_KEY=keep-this\nPOLICY_WAREHOUSE_ENABLED=false\nFUZCAKE_ENABLED=false\n')
            (root/'.env.fuzcake').write_text('PLATFORM_NAME=Orchard Market\n')
            with patch.dict(os.environ, {'FUZCAKE_SETUP_ACK':'CREATE_FUZCAKE_DATA'}), patch('env_files.os.replace',wraps=os.replace) as writer:
                configure_fuzcake(root)
            writer.assert_called_once()
            values=read_env(path)
            self.assertEqual(values['POLICY_WAREHOUSE_ENABLED'],'true')
            self.assertEqual(values['FUZCAKE_ENABLED'],'true')
            self.assertEqual(values['PLATFORM_NAME'],'Orchard Market')

    def test_failed_atomic_replace_keeps_previous_runtime(self):
        with tempfile.TemporaryDirectory() as directory:
            root=Path(directory);path=root/'.env'
            path.write_text('POLICY_WAREHOUSE_ENABLED=false\nFUZCAKE_ENABLED=false\n')
            (root/'.env.fuzcake').write_text('PLATFORM_NAME=Orchard Market\n')
            original=path.read_bytes()
            with patch.dict(os.environ, {'FUZCAKE_SETUP_ACK':'CREATE_FUZCAKE_DATA'}), patch('env_files.os.replace',side_effect=OSError('Simulated filesystem failure')):
                with self.assertRaises(OSError):configure_fuzcake(root)
            self.assertEqual(path.read_bytes(),original)
            self.assertEqual(sorted(p.name for p in root.iterdir()),['.env','.env.fuzcake'])
