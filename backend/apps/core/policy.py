# SPDX-License-Identifier: AGPL-3.0-only
"""Single validated policy source. Never accept policy overrides from public input."""
from pathlib import Path
import tomllib
import os
from apps.activity.contract import TYPES
from django.core.exceptions import ImproperlyConfigured

DEFAULT_PATH = Path(__file__).resolve().parents[2] / "config" / "modules"

def load_policy(path=DEFAULT_PATH):
    """Resolve module manifests against environment values and reject unsafe bounds."""
    try:
        source = Path(path)
        paths = sorted(source.glob('*.toml')) if source.is_dir() else [source]
        p = {}
        for filename in paths:
            with open(filename, 'rb') as stream:
                part = tomllib.load(stream)
            if p.keys() & part.keys():
                raise ValueError('Duplicate module policy section')
            p.update(part)
        expected = {
            "multi_shop": {"enabled":bool,"max_shops":int,"quote_minutes":int,"terms_version":str,"instructions":str},
            "grading_journey": {"enabled":bool,"fuzcake_delegation_enabled":bool,**{k:int for k in ("page_size","max_events","max_affected","lookback_days","text_max_length","detail_retention_days","cleanup_batch_size")}},
            "direct_messaging": {"enabled":bool,"uploads_enabled":bool,**{k:int for k in ('page_size', 'body_max_length', 'messages_per_hour', 'uploads_per_hour', 'max_attachments', 'max_live_bytes_mb', 'staging_hours', 'video_max_seconds', 'image_max_pixels', 'cleanup_batch_size', 'max_conversations')}},
            "seller_delivery": {"enabled":bool},
            "carrier_changes": {"enabled":bool,"page_size":int,"max_requests":int,"reason_max_length":int},
            "fuzcake_delivery": {"enabled":bool,**{k:int for k in ('page_size','max_requests','max_events','base_fee_vnd','additional_item_fee_vnd','max_fee_vnd')}},
            "notifications": {"enabled":bool},
            "marketplace_auctions": {"enabled":bool,**{k:int for k in ("page_size","batch_size","evidence_max_length","evidence_max_count","review_reason_max_length")}},
            "order_governance": {"enabled":bool,"held_transfer_enabled":bool,"page_size":int,"message_max_length":int,"max_cases_per_order":int,"max_events_per_order":int,"transfer_instructions":str},
            "payment_overview": {"enabled":bool,"max_snapshot_age_seconds":int,"max_sandbox_attempts":int},
            "cod_collections": {"enabled":bool,"native_posting_enabled":bool,**{k:int for k in ("page_size","max_events","message_max_length","lookback_days")}},
            "grading_return_batches": {"enabled":bool,**{k:int for k in ("page_size","max_events","closed_retention_days","message_max_length")}},
            "grading_listings": {"enabled":bool,"terms_version":str,"terms":str,**{k:int for k in ("max_requests_per_owner","max_requests_per_card","page_size","message_max_length","closed_retention_days","cleanup_batch_size")}},
            "warehouse": {"enabled":bool,**{k:str for k in ("terms_version","terms","daily_fee_vnd","daily_fee_usd","daily_fee_eur")},**{k:int for k in ("initial_days","free_days","max_extension_days","max_total_days","max_extensions","max_events","max_holdings_per_owner","max_cards","page_size","closed_retention_days","cleanup_batch_size","message_max_length","location_max_length")}},
            "manual_operations": {"enabled":bool},
            "version": str,
            "auction_simulation": {"enabled":bool,**{k:int for k in ("max_sessions_per_owner","max_participants","max_bids_per_session","max_bids_per_participant","max_guarantee_updates","retention_days","cleanup_batch_size","max_withdrawal_requests","max_withdrawals_per_user","withdrawal_text_max_length")}},
            "auction_previews": {"enabled":bool,**{k:int for k in ("page_size","scan_limit","max_follows","max_retained_follows","follows_per_window","window_seconds","unfollowed_retention_days","cleanup_batch_size")}},
            "auction_plans": {"enabled":bool,**{k:int for k in ("page_size","max_open","max_retained","max_events","text_max_length","max_schedule_days","max_duration_hours","closed_retention_days","cleanup_batch_size")}},
            "identity_images": {"uploads_enabled":bool,**{k:int for k in ("max_images","submission_max_bytes","image_input_max_bytes","image_max_pixels","image_max_side","image_max_bytes")}},
            "comment_blocking": {"enabled":bool,**{k:int for k in ("page_size","max_active","max_retained","blocks_per_window","window_seconds","withdrawn_retention_days","cleanup_batch_size")}},
            "grading_returns": {"enabled":bool,**{k:int for k in ("page_size","max_requests_per_submission","max_events","message_max_length","closed_retention_days","cleanup_batch_size")}},
            "identity_review": {"enabled":bool,**{k:int for k in ("page_size","max_submissions_per_user","max_updates","retention_days","cleanup_batch_size","message_max_length")}},
            "accounts": {"display_name": {"min_length": int, "max_length": int},
                         "username": {"min_length": int, "max_length": int, "presets": str},
                         "password": {"min_length": int, "max_length": int},
                         "registration": {k: bool for k in (
                             "email_enabled", "phone_enabled", "phone_required",
                             "email_verification_required", "phone_verification_required")}},
            "account_admin": {"enabled": bool, "default_page_size": int, "max_page_size": int, "search_max_length": int, "audit_retention_days": int},
            "comments": {"enabled": bool, "moderation_required": bool, "body_max_length": int, "posts_per_window": int, "window_seconds": int, "audit_retention_days": int},
            "moderation": {"enabled": bool, "certificate_reports_enabled":bool, "proposal_reports_enabled":bool, "details_max_length": int, "reports_per_window": int, "window_seconds": int, "retention_days": int},
            "auth": {"session_seconds": int, "remembered_session_seconds": int},
            "catalog": {"default_page_size": int, "max_page_size": int, "featured_enabled": bool, "featured_collection_slug": str},
            "stores": {"onboarding_retention_days":int,"onboarding_reviews_per_window":int,"onboarding_window_seconds":int,"status_updates_enabled":bool,"status_retention_days":int,"status_updates_per_window":int,"status_window_seconds":int,"name_max_length":int,"text_max_length":int,
                       "logo_uploads_enabled":bool,"logo_input_max_bytes":int,"logo_max_pixels":int,
                       "logo_max_side":int,"logo_max_bytes":int,"logo_alt_max_length":int},
            "products": {"name_max_length":int,"description_max_length":int,"max_tags":int,"tag_max_length":int,
                         "default_kind":str,"default_condition":str,"default_language":str,"seller_publication":str,
                         "track_inventory":bool,"warehouse_ids":str,"max_stock":int,"max_images":int,"image_max_bytes":int},
            "activity": {"statistics_enabled": bool, "statistics_allowed_roles": str,
                         "collection_enabled":bool,"collection_allowed_roles":str,"consent_version":str,
                         "retention_days":int,"request_max_bytes":int,"events_per_minute":int,
                         "duration_max_ms":int,"page_size":int,"types":{name:bool for name in TYPES}},
            "demo": {"count": int, "currency": str, "country": str,
                     "price_base": str, "price_step": str, "allow_seed": bool},
            "favorites": {"max_items": int, "product_id_max_length": int},
            "cart": {"max_lines": int, "max_quantity_per_line": int, "identifier_max_length": int},
            "buying_requests": {"enabled": bool, "moderation_enabled":bool, "moderation_retention_days":int, "title_max_length": int, "body_max_length": int, "max_open_posts": int, "posts_per_window": int, "window_seconds": int, "page_size": int},
            "demo_shipping": {"enabled": bool, **{k:int for k in ("page_size","max_shipments","max_events","carrier_max_length","tracking_max_length","location_max_length","message_max_length")}},
            "vnpay_sandbox": {"enabled":bool,"gateway_url":str,"return_url":str,**{k:int for k in ("expiry_minutes","max_attempts","max_amount","max_callback_bytes")}},
            "wallet_payments": {"enabled":bool,"auto_release_enabled":bool,"release_days":int,"max_amount_vnd":int,"page_size":int,"batch_size":int,"terms_version":str,"instructions":str},
            "product_reviews": {"enabled":bool,**{k:int for k in ("page_size","body_max_length","reply_max_length","max_events")}},
            "seller_reviews": {"enabled":bool,"body_max_length":int,"page_size":int,"max_updates":int},
            "order_cancellations": {"enabled":bool,"execution_enabled":bool,"seller_execution_enabled":bool,**{k:int for k in ("page_size","message_max_length","max_open_requests","max_requests_per_order","max_admin_updates","closed_retention_days","cleanup_batch_size")}},
            "seller_orders": {"enabled":bool,"page_size":int,"max_lines":int,"message_max_length":int},
            "reporting": {"enabled":bool,"max_days":int,"max_orders":int,"max_snapshot_age_hours":int,"time_zone":str},
            "phone_demo": {"enabled":bool,**{k:int for k in ("digits","code_seconds","proof_seconds","max_attempts","cooldown_seconds","requests_per_window","window_seconds","max_challenges_per_user","retention_days","cleanup_batch_size")}},
            "orders": {"delivery_enabled": bool, "receipt_enabled": bool, "max_shipments": int, "tracking_max_length": int, "cod_enabled": bool, "history_enabled": bool, "page_size": int, "max_order_lines": int, "terms_version": str, "cod_instructions": str},
            "checkout": {"enabled": bool, "email_max_length": int, "name_max_length": int, "max_delivery_options": int},
            "features": {k: bool for k in ("google_login", "facebook_login", "online_payments", "auctions", "grade_prediction")},
            "grading_results": {"enabled":bool,"manual_enabled":bool,**{k:int for k in ("max_cards","max_versions","text_max_length","grade_max_length","certificate_max_length","lookback_days")}},
            "grading_cases": {"enabled": bool, **{k: int for k in ("details_max_length", "message_max_length", "page_size", "max_open_cases", "cases_per_window", "messages_per_window", "max_updates", "window_seconds", "closed_retention_days", "max_followup_days")}},
            "grading_batches": {"enabled": bool, **{k: int for k in ("minimum_cards", "max_cards", "max_submissions", "page_size", "text_max_length", "lookback_days", "max_proofs", "proof_total_max_bytes", "image_input_max_bytes", "image_max_pixels", "image_max_side", "image_max_bytes")}},
            "grading_receipts": {"enabled": bool, **{k: int for k in ("max_cards", "max_images", "max_versions", "text_max_length", "receipt_lookback_days", "image_input_max_bytes", "image_max_pixels", "image_max_side", "image_max_bytes", "submission_max_bytes")}},
            "grading_submissions": {"enabled": bool, "terms_version": str, "intake_instructions": str, "responsibility_notice": str, "max_cards": int, "max_open_submissions": int, "submissions_per_window": int, "window_seconds": int, "page_size": int, "message_max_length": int},
            "grading_guide": {"enabled": bool, "text_max_length": int, "page_size": int, "max_compare": int, "max_cards": int, "max_validity_days": int, "currencies": str},
            "grading": {"retention_policy_approved": bool},
        }
        def resolve(value, schema):
            if isinstance(schema, dict):
                if not isinstance(value, dict) or value.keys() != schema.keys():
                    raise ValueError('Missing or unknown module configuration keys')
                return {key: resolve(value[key], rule) for key, rule in schema.items()}
            if not isinstance(value, str) or not value.startswith('POLICY_'):
                raise ValueError('Policy leaves must reference POLICY_ environment variables')
            if value not in os.environ:
                raise ValueError(f'{value}: environment variable is required')
            raw = os.environ[value]
            if schema is bool:
                if raw.lower() not in ('true', 'false'):
                    raise ValueError(f'{value}: expected true or false')
                return raw.lower() == 'true'
            return schema(raw)
        p = resolve(p, expected)
        multi=p['multi_shop']
        if not (2<=multi['max_shops']<=100 and 1<=multi['quote_minutes']<=60 and 1<=len(multi['instructions'].strip())<=4000):
            raise ValueError('multi_shop: invalid quote, shop or instruction bounds')
        import re
        if not re.fullmatch(r'(0|[1-9][0-9]*)\.(0|[1-9][0-9]*)\.(0|[1-9][0-9]*)',multi['terms_version']) or len(multi['terms_version'])>64:
            raise ValueError('multi_shop: terms_version requires three numbers')
        if multi['enabled'] and (not all(p[name]['enabled'] for name in ('checkout','seller_delivery','seller_orders','manual_operations','demo_shipping','order_governance')) or not p['orders']['history_enabled']):
            raise ValueError('multi_shop requires checkout, order history, seller delivery, seller orders, manual operations, shipments and governance')
        journey=p['grading_journey']
        if not (1<=journey['page_size']<=100 and 50<=journey['max_events']<=10000 and 1<=journey['max_affected']<=100 and 1<=journey['lookback_days']<=3650 and 100<=journey['text_max_length']<=4000 and 1<=journey['detail_retention_days']<=3650 and 1<=journey['cleanup_batch_size']<=500):
            raise ValueError('grading_journey: invalid limits')
        auction=p['marketplace_auctions']
        if not (1<=auction['page_size']<=50 and 1<=auction['batch_size']<=100 and 10<=auction['evidence_max_length']<=10000 and 1<=auction['evidence_max_count']<=100 and 10<=auction['review_reason_max_length']<=2000):
            raise ValueError('marketplace_auctions: invalid page, batch or evidence bounds')
        wallet=p['wallet_payments']
        import re
        if not (1<=wallet['release_days']<=30 and 1<=wallet['max_amount_vnd']<=999999999999999999 and 1<=wallet['page_size']<=100 and 1<=wallet['batch_size']<=100):
            raise ValueError('wallet_payments: invalid limits')
        if not re.fullmatch(r'(0|[1-9][0-9]*)\.(0|[1-9][0-9]*)\.(0|[1-9][0-9]*)',wallet['terms_version']) or len(wallet['terms_version'])>64:
            raise ValueError('wallet_payments: terms_version requires three numbers')
        if wallet['enabled'] and (not wallet['instructions'].strip() or len(wallet['instructions'])>4000 or not all(p[name]['enabled'] for name in ('checkout','order_governance','seller_orders')) or not p['orders']['history_enabled']):
            raise ValueError('wallet_payments requires purchase instructions, checkout, order history, governance and seller orders')
        feedback=p['product_reviews']
        if not (1<=feedback['page_size']<=100 and 1<=feedback['body_max_length']<=10000 and 1<=feedback['reply_max_length']<=10000 and 5<=feedback['max_events']<=1000):
            raise ValueError('product_reviews: invalid page, text or history limits')
        courier=p['fuzcake_delivery']
        if not (1<=courier['page_size']<=100 and 1<=courier['max_requests']<=100 and 5<=courier['max_events']<=1000
                and 0<=courier['base_fee_vnd']<=courier['max_fee_vnd']<=1000000000
                and 0<=courier['additional_item_fee_vnd']<=courier['max_fee_vnd']):
            raise ValueError('fuzcake_delivery: invalid page, history or fee limits')
        if courier['enabled'] and not all(p[name]['enabled'] for name in ('seller_delivery','seller_orders','manual_operations','demo_shipping')):
            raise ValueError('fuzcake_delivery requires seller delivery, seller orders, manual operations and the shipment ledger')
        changes = p['carrier_changes']
        if not (1 <= changes['page_size'] <= 100 and 1 <= changes['max_requests'] <= 100 and 10 <= changes['reason_max_length'] <= 3000):
            raise ValueError('carrier_changes: invalid page, request or reason limits')
        if changes['enabled'] and not all(p[name]['enabled'] for name in ('seller_delivery','seller_orders','manual_operations')):
            raise ValueError('carrier_changes requires seller delivery, seller orders and manual operations')
        governance=p['order_governance']
        if not (1<=governance['page_size']<=100 and 100<=governance['message_max_length']<=10000 and 1<=governance['max_cases_per_order']<=100 and 3*governance['max_cases_per_order']+10<=governance['max_events_per_order']<=1000 and 1<=len(governance['transfer_instructions'])<=3000):
            raise ValueError('order_governance: invalid bounds or transfer instructions')
        overview=p['payment_overview']
        if not (1<=overview['max_snapshot_age_seconds']<=86400 and 1<=overview['max_sandbox_attempts']<=100):
            raise ValueError('payment_overview: invalid observation age or sandbox scan bound')
        cod=p['cod_collections']
        if not (1<=cod['page_size']<=100 and 2<=cod['max_events']<=100 and 1<=cod['message_max_length']<=3000 and 1<=cod['lookback_days']<=3650):
            raise ValueError('cod_collections: invalid pagination, event, text or lookback bounds')
        simulation = p['auction_simulation']
        if any(simulation[k] > maximum for k, maximum in dict(max_sessions_per_owner=100, max_participants=200, max_bids_per_session=1000, max_bids_per_participant=200, max_guarantee_updates=100, retention_days=365, cleanup_batch_size=500, max_withdrawal_requests=100, max_withdrawals_per_user=20, withdrawal_text_max_length=2000).items()) or simulation['max_bids_per_participant'] > simulation['max_bids_per_session'] or simulation['max_withdrawals_per_user'] > simulation['max_withdrawal_requests']:
            raise ValueError('auction_simulation: unsupported count or retention bounds')
        previews = p['auction_previews']
        if any(previews[k] > maximum for k, maximum in dict(page_size=50, scan_limit=200, max_follows=1000, max_retained_follows=2000, follows_per_window=100, window_seconds=86400, unfollowed_retention_days=365, cleanup_batch_size=1000).items()) or previews['max_follows'] > previews['max_retained_follows'] or previews['scan_limit'] <= previews['page_size']:
            raise ValueError('auction_previews: unsupported pagination, follow or retention bounds')
        plans = p['auction_plans']
        if any(plans[k] > maximum for k, maximum in dict(page_size=100, max_open=100, max_retained=500, max_events=100, text_max_length=2000, max_schedule_days=365, max_duration_hours=720, closed_retention_days=365, cleanup_batch_size=1000).items()) or plans['max_open'] > plans['max_retained'] or plans['max_events'] < 4:
            raise ValueError('auction_plans: unsupported count, text or timing bounds')
        identity_images = p['identity_images']
        if any(identity_images[k] > maximum for k, maximum in dict(max_images=100, submission_max_bytes=16777216, image_input_max_bytes=1048576, image_max_pixels=16000000, image_max_side=1600, image_max_bytes=524288).items()) or identity_images['image_max_side'] < 64 or identity_images['image_max_bytes'] > identity_images['submission_max_bytes']:
            raise ValueError('identity_images: unsupported image, quantity or storage bounds')
        blocking = p['comment_blocking']
        if any(blocking[k] > maximum for k, maximum in dict(page_size=100, max_active=1000, max_retained=2000, blocks_per_window=100, window_seconds=86400, withdrawn_retention_days=365, cleanup_batch_size=1000).items()) or blocking['max_active'] > blocking['max_retained']:
            raise ValueError('comment_blocking: unsupported count, rate or retention bounds')
        returns = p['grading_returns']
        if any(returns[k] > maximum for k, maximum in dict(page_size=100, max_requests_per_submission=50, max_events=100, message_max_length=1000, closed_retention_days=365, cleanup_batch_size=1000).items()) or returns['max_events'] < 5:
            raise ValueError('grading_returns: unsupported limits')
        identity = p['identity_review']
        if any(identity[k] > maximum for k, maximum in dict(page_size=100, max_submissions_per_user=100, max_updates=100, retention_days=365, cleanup_batch_size=1000, message_max_length=1000).items()):
            raise ValueError('identity_review: unsupported pagination, retention or text bounds')
        def check(value, schema, name):
            if isinstance(schema, dict):
                if not isinstance(value, dict) or value.keys() != schema.keys():
                    raise ValueError(f"{name}: missing/unknown keys")
                for k, rule in schema.items():
                    check(value[k], rule, f"{name}.{k}")
            elif type(value) is not schema:
                raise ValueError(f"{name}: expected {schema.__name__}")
            elif schema is int and value <= 0 and name != "policy.warehouse.free_days":
                raise ValueError(f"{name}: must be positive")
        check(p, expected, "policy")
        direct=p['direct_messaging']
        limits=dict(page_size=100,body_max_length=10000,messages_per_hour=10000,uploads_per_hour=1000,max_attachments=10,max_live_bytes_mb=100000,staging_hours=168,video_max_seconds=3600,image_max_pixels=32000000,cleanup_batch_size=1000,max_conversations=10000)
        if any(direct[k]>v for k,v in limits.items()):raise ValueError('direct_messaging: unsupported text, upload, quota or retention limits')
        registration = p['accounts']['registration']
        if registration['email_verification_required'] and not registration['email_enabled']:
            raise ValueError('accounts.registration: email verification requires email registration to be enabled')
        for key, db_limit in (("display_name", 100), ("username", 30), ("password", 4096)):
            bounds = p["accounts"][key]
            if not 1 <= bounds["min_length"] <= bounds["max_length"] <= db_limit:
                raise ValueError(f"accounts.{key}: invalid bounds")
        if not 1 <= p["auth"]["session_seconds"] <= p["auth"]["remembered_session_seconds"] <= 1209600:
            raise ValueError("auth: session windows must be ordered and <= 14 days")
        if p["catalog"]["default_page_size"] > p["catalog"]["max_page_size"]:
            raise ValueError("catalog: invalid pagination bounds")
        import re
        shipping=p['demo_shipping']
        bounds=dict(page_size=100,max_shipments=25,max_events=200,carrier_max_length=100,tracking_max_length=255,location_max_length=200,message_max_length=1000)
        if any(shipping[k]>v for k,v in bounds.items()):raise ValueError('demo_shipping: invalid bounds')
        sandbox=p['vnpay_sandbox']
        if sandbox['gateway_url']!='https://sandbox.vnpayment.vn/paymentv2/vpcpay.html':raise ValueError('vnpay_sandbox: only the sandbox gateway is allowed')
        from urllib.parse import urlsplit
        callback=urlsplit(sandbox['return_url'])
        if (len(sandbox['return_url'])>255 or any(ord(c)<32 or ord(c)==127 for c in sandbox['return_url'])
            or callback.port is not None and not 1<=callback.port<=65535 or callback.scheme!='https' or not callback.hostname or callback.username or callback.password or callback.query or callback.fragment
            or callback.path!='/api/payments/vnpay-sandbox/return/' or (sandbox['enabled'] and callback.hostname=='example.invalid')):
            raise ValueError('vnpay_sandbox: configure an HTTPS return URL without credentials, query or fragment')
        if sandbox['expiry_minutes']>60 or sandbox['max_attempts']>20 or sandbox['max_amount']>9999999999 or not 1024<=sandbox['max_callback_bytes']<=16384:
            raise ValueError('vnpay_sandbox: invalid expiry, attempt, amount or callback bounds')
        reviews=p['seller_reviews']
        if reviews['body_max_length']>3000 or reviews['page_size']>100 or not 2<=reviews['max_updates']<=100:raise ValueError('seller_reviews: invalid bounds')
        cancellation=p['order_cancellations']
        bounds=dict(page_size=100,message_max_length=3000,max_open_requests=100,max_requests_per_order=20,max_admin_updates=100,closed_retention_days=365,cleanup_batch_size=1000)
        if any(cancellation[k]>maximum for k,maximum in bounds.items()):raise ValueError('order_cancellations: invalid bounds')
        seller=p['seller_orders']
        if seller['page_size']>100 or seller['max_lines']>100 or seller['message_max_length']>3000:raise ValueError('seller_orders: invalid bounds')
        reporting=p['reporting']
        if reporting['max_days']>366 or reporting['max_orders']>10000 or reporting['max_snapshot_age_hours']>8760 or reporting['time_zone'] not in ('UTC','Asia/Ho_Chi_Minh','Asia/Bangkok'):
            raise ValueError('reporting: invalid range, cohort, freshness or time zone bounds')
        phone=p['phone_demo']
        if (not 6<=phone['digits']<=8 or not 60<=phone['code_seconds']<=600 or phone['max_attempts']>10 or phone['cooldown_seconds']>3600
            or phone['requests_per_window']>50 or phone['window_seconds']>86400 or phone['max_challenges_per_user']>1000 or phone['retention_days']>7
            or phone['cleanup_batch_size']>1000 or not phone['code_seconds']<=phone['proof_seconds']<=phone['retention_days']*86400
            or phone['window_seconds']<phone['cooldown_seconds']):raise ValueError('phone_demo: invalid OTP, proof, rate or retention bounds')
        order = p['orders']
        if order['max_shipments'] > 100 or order['tracking_max_length'] > 1024:
            raise ValueError('orders: invalid shipment or tracking bounds')
        if order['page_size'] > 100 or order['max_order_lines'] > 100 or not re.fullmatch(r'[a-zA-Z0-9._-]{1,64}',order['terms_version']):
            raise ValueError('orders: invalid pagination, line bound or terms version')
        if len(order['cod_instructions']) > 3000 or (order['cod_enabled'] and (not order['cod_instructions'].strip() or not order['history_enabled'])):
            raise ValueError('orders: COD requires nonempty instructions and enabled private history')
        result=p['grading_results']
        limits=dict(max_cards=1000,max_versions=20,text_max_length=2000,grade_max_length=40,certificate_max_length=100,lookback_days=3650)
        if any(result[k]>maximum for k,maximum in limits.items()):raise ValueError('grading_results: invalid card, version, text or lookback bounds')
        case = p['grading_cases']
        limits = dict(details_max_length=5000, message_max_length=2000, page_size=100, max_open_cases=100,
                      cases_per_window=100, messages_per_window=100, max_updates=1000, window_seconds=86400,
                      closed_retention_days=3650, max_followup_days=90)
        if any(case[k] > maximum for k, maximum in limits.items()):
            raise ValueError('grading_cases: invalid text, rate, event, retention or follow-up bounds')
        returns = p['grading_return_batches']
        if returns['page_size'] > 100 or returns['max_events'] > 200 or returns['closed_retention_days'] > 3650 or returns['message_max_length'] > 3000:
            raise ValueError('grading_return_batches: invalid bounds')
        batch = p['grading_batches']
        limits = dict(minimum_cards=1000, max_cards=1000, max_submissions=100, page_size=100, text_max_length=3000,
                      lookback_days=365, max_proofs=25, proof_total_max_bytes=16777216, image_input_max_bytes=1048576,
                      image_max_pixels=16000000, image_max_side=1600, image_max_bytes=524288)
        if any(batch[k] > maximum for k, maximum in limits.items()) or batch['minimum_cards'] > batch['max_cards'] or batch['image_max_side'] < 64 or batch['image_max_bytes'] > batch['proof_total_max_bytes']:
            raise ValueError('grading_batches: invalid count, date, image or text bounds')
        receipt = p['grading_receipts']
        limits = dict(max_cards=100, max_images=250, max_versions=25, text_max_length=2000, receipt_lookback_days=365,
                      image_input_max_bytes=1048576, image_max_pixels=16000000, image_max_side=1600,
                      image_max_bytes=524288, submission_max_bytes=33554432)
        if any(receipt[k] > maximum for k, maximum in limits.items()) or receipt['image_max_side'] < 64 or receipt['image_max_bytes'] > receipt['submission_max_bytes']:
            raise ValueError('grading_receipts: image, text, date or quantity bounds exceed supported limits')
        intake = p['grading_submissions']
        if intake['max_cards'] > 100 or intake['max_open_submissions'] > 100 or intake['submissions_per_window'] > 100 or intake['window_seconds'] > 86400 or intake['page_size'] > 100 or intake['message_max_length'] > 2000:
            raise ValueError('grading_submissions: quantity, rate, pagination or text exceeds supported bounds')
        import re
        if not re.fullmatch(r'[a-zA-Z0-9._-]{1,64}', intake['terms_version']):
            raise ValueError('grading_submissions: invalid terms version')
        for key in ('intake_instructions', 'responsibility_notice'):
            if len(intake[key]) > 3000 or (intake['enabled'] and not intake[key].strip()):
                raise ValueError('grading_submissions: enabling requires bounded intake and responsibility instructions')
        guide = p['grading_guide']
        if guide['text_max_length'] > 3000 or guide['page_size'] > 100 or not 2 <= guide['max_compare'] <= 10 or guide['max_cards'] > 1000 or guide['max_validity_days'] > 365:
            raise ValueError('grading_guide: text, comparison, quantity or validity exceeds supported bounds')
        from apps.grading.contract import CURRENCY_SCALES
        units = guide['currencies'].split(',')
        if not units or len(units) != len(set(units)) or set(units) - set(CURRENCY_SCALES):
            raise ValueError('grading_guide: currencies must be a unique subset of VND,USD,EUR')
        buying = p['buying_requests']
        if buying['moderation_retention_days'] > 3650 or buying['title_max_length'] > 180 or buying['body_max_length'] > 5000 or buying['max_open_posts'] > 100 or buying['posts_per_window'] > 100 or buying['window_seconds'] > 86400 or buying['page_size'] > 100:
            raise ValueError('buying_requests: text, rate or pagination bounds exceed supported limits')
        comments = p['comments']
        moderation = p['moderation']
        if moderation['details_max_length'] > 5000 or moderation['reports_per_window'] > 100 or moderation['window_seconds'] > 86400 or moderation['retention_days'] > 3650:
            raise ValueError('moderation: details, rate or retention bounds exceed supported limits')
        if comments['body_max_length'] > 5000 or comments['posts_per_window'] > 100 or comments['window_seconds'] > 86400 or comments['audit_retention_days'] > 3650:
            raise ValueError('comments: body, rate or retention bounds exceed supported limits')
        admin = p['account_admin']
        if not 1 <= admin['default_page_size'] <= admin['max_page_size'] <= 100 or admin['search_max_length'] > 255:
            raise ValueError('account_admin: invalid pagination/search bounds')
        if admin['audit_retention_days'] > 3650:
            raise ValueError('account_admin: audit retention must be between 1 and 3650 days')
        import re
        if not re.fullmatch(r'[a-z0-9][a-z0-9-]{0,99}', p['catalog']['featured_collection_slug']):
            raise ValueError('catalog: featured collection slug must be lowercase ASCII, at most 100 characters')
        from decimal import Decimal, InvalidOperation
        try:
            prices = [Decimal(p['demo'][key]) for key in ('price_base', 'price_step')]
            if any(not value.is_finite() or value < 0 for value in prices):
                raise ValueError('demo: prices must be finite and nonnegative')
        except InvalidOperation as error:
            raise ValueError('demo: invalid decimal price') from error
        if p['demo']['count'] > 10000 or len(p['demo']['currency']) != 3 or len(p['demo']['country']) != 2:
            raise ValueError('demo: invalid count, currency or country')
        if p['cart']['identifier_max_length'] > 255:
            raise ValueError('cart: identifiers must fit database storage')
        if p['checkout']['email_max_length'] > 254 or p['checkout']['name_max_length'] > 150 or p['checkout']['max_delivery_options'] > 100:
            raise ValueError('checkout: contact or delivery option bounds exceed supported limits')
        if p['favorites']['product_id_max_length'] > 255:
            raise ValueError('favorites: product IDs must fit database storage')
        from apps.catalog.presets import KINDS, CONDITIONS, LANGUAGES
        for key, allowed in (('default_kind',KINDS),('default_condition',CONDITIONS),('default_language',LANGUAGES),('seller_publication',('APPROVAL_REQUIRED','DIRECT'))):
            if p['products'][key] not in allowed:
                raise ValueError('products: unknown preset for ' + key)
        if p['stores']['name_max_length'] > 150:
            raise ValueError('stores: name exceeds storage limit')
        store = p['stores']
        if store['onboarding_retention_days'] > 3650 or store['onboarding_reviews_per_window'] > 1000 or store['onboarding_window_seconds'] > 86400:
            raise ValueError('stores: invalid onboarding history or reviewer budget bounds')
        if store['status_retention_days'] > 3650 or store['status_updates_per_window'] > 1000 or store['status_window_seconds'] > 86400:
            raise ValueError('stores: invalid status retention or rate bounds')
        if store['logo_input_max_bytes'] > 5242880 or store['logo_max_pixels'] > 16000000 or not 16 <= store['logo_max_side'] <= 1024 or store['logo_max_bytes'] > 1048576 or store['logo_alt_max_length'] > 180:
            raise ValueError('stores: logo byte, pixel, side or alt bounds exceed supported limits')
        if p['products']['name_max_length'] > 250 or p['catalog']['max_page_size'] > 100:
            raise ValueError('products: name or pagination exceeds storage/upstream limits')
        roles = [role.strip() for role in p['activity']['statistics_allowed_roles'].split(',') if role.strip()]
        roles += [role.strip() for role in p['activity']['collection_allowed_roles'].split(',') if role.strip()]
        if set(roles) - {'CUSTOMER', 'SELLER', 'ADMIN'}:
            raise ValueError('activity: allowed roles must be CUSTOMER, SELLER or ADMIN')
        activity = p['activity']
        if activity['retention_days'] > 365 or not 512 <= activity['request_max_bytes'] <= 8192 or activity['events_per_minute'] > 600 or not 1000 <= activity['duration_max_ms'] <= 60000 or activity['page_size'] > 100:
            raise ValueError('activity: invalid retention, payload, rate, duration or pagination bounds')
        if not re.fullmatch(r'[a-zA-Z0-9._-]{1,64}', activity['consent_version']):
            raise ValueError('activity: invalid consent version')
        listings=p['grading_listings']
        if any(listings[k]>v for k,v in dict(max_requests_per_owner=1000,max_requests_per_card=50,page_size=100,message_max_length=1000,closed_retention_days=3650,cleanup_batch_size=1000).items()) or listings['max_requests_per_card']>listings['max_requests_per_owner']:
            raise ValueError('grading_listings: unsupported request, text or retention bounds')
        if not re.fullmatch(r'[a-zA-Z0-9._-]{1,64}',listings['terms_version']) or not listings['terms'].strip() or len(listings['terms'])>2000:
            raise ValueError('grading_listings: nonempty bounded terms and a valid version are required')
        storage=p['warehouse']
        bounds=dict(initial_days=365,max_extension_days=365,max_total_days=3650,max_extensions=20,max_events=500,max_holdings_per_owner=100,max_cards=1000,page_size=100,closed_retention_days=3650,cleanup_batch_size=1000,message_max_length=1000,location_max_length=200)
        if (any(storage[k]>maximum for k,maximum in bounds.items()) or not 0<=storage['free_days']<=storage['initial_days']<=storage['max_total_days'] or storage['max_events']<10 or storage['max_extension_days']>storage['max_total_days']):
            raise ValueError('warehouse: invalid duration, count or retention bounds')
        if not re.fullmatch(r'[a-zA-Z0-9._-]{1,64}',storage['terms_version']) or not storage['terms'].strip() or len(storage['terms'])>2000:
            raise ValueError('warehouse: valid terms version and bounded nonempty terms are required')
        for currency,scale in [('vnd',0),('usd',2),('eur',2)]:
            raw=storage['daily_fee_'+currency]
            if not re.fullmatch(r'[0-9]{1,7}(?:\.[0-9]{1,2})?',raw):raise ValueError('warehouse: invalid daily fee')
            fee=Decimal(raw)
            if fee>1000000 or fee!=fee.quantize(Decimal(1).scaleb(-scale)):raise ValueError('warehouse: unsupported daily fee or currency scale')
        from apps.accounts.presets import validate_presets
        validate_presets(p['accounts']['username']['presets'])
        if p['accounts']['registration']['phone_required'] and not p['accounts']['registration']['phone_enabled']:
            raise ValueError('Required phone registration must be enabled')
        return p
    except (OSError, ValueError, TypeError, KeyError) as e:
        raise ImproperlyConfigured(f"Invalid policy: {e}") from e
