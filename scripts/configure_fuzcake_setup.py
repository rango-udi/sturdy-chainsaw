# SPDX-License-Identifier: AGPL-3.0-only
"""Apply the explicitly requested fuzcake profile, preserving private bindings."""
import os
from pathlib import Path
from configure_builtin_setup import workflow_updates
from env_files import read_env, write_lines, literal_value


def configure_fuzcake(root):
    if os.environ.get('FUZCAKE_SETUP_ACK') != 'CREATE_FUZCAKE_DATA':
        raise ValueError('Fuzcake setup requires explicit acknowledgement.')
    # Parse both complete inputs before planning one atomic runtime replacement.
    # A missing/duplicate/malformed profile must not enable only half a workflow.
    source = read_env(root/'.env.fuzcake')
    path = root/'.env'
    current = read_env(path)
    lines = path.read_text().splitlines()
    values = workflow_updates(current)
    for suffix in ('ENABLED',):
        key='POLICY_MULTI_SHOP_'+suffix
        if key in source:
            value=literal_value(source[key]).lower()
            if value not in ('true','false'):raise ValueError(f'{key} must be true or false.')
            values[key]=value
    for suffix,minimum,maximum in (('MAX_SHOPS',2,100),('QUOTE_MINUTES',1,60)):
        key='POLICY_MULTI_SHOP_'+suffix
        if key in source:
            try:value=int(literal_value(source[key]))
            except ValueError:raise ValueError(f'{key} must be an integer.') from None
            if not minimum<=value<=maximum:raise ValueError(f'{key} must be between {minimum} and {maximum}.')
            values[key]=str(value)
    for suffix in ('TERMS_VERSION','INSTRUCTIONS'):
        key='POLICY_MULTI_SHOP_'+suffix
        if key in source:
            value=literal_value(source[key])
            if suffix=='TERMS_VERSION':
                from versioning import parse_version
                parse_version(value)
                if len(value)>64:raise ValueError('Multi-shop terms version is too long.')
            elif not 1<=len(value.strip())<=4000:raise ValueError('Provide multi-shop purchase instructions.')
            values[key]=value
    for suffix in ('ENABLED','FUZCAKE_DELEGATION_ENABLED'):
        key='POLICY_GRADING_JOURNEY_'+suffix
        if key in source:
            value=literal_value(source[key]).lower()
            if value not in ('true','false'):raise ValueError(f'{key} must be true or false.')
            values[key]=value
    for suffix,minimum,maximum in (('PAGE_SIZE',1,100),('MAX_EVENTS',50,10000),('MAX_AFFECTED',1,100),('LOOKBACK_DAYS',1,3650),('TEXT_MAX_LENGTH',100,4000),('DETAIL_RETENTION_DAYS',1,3650),('CLEANUP_BATCH_SIZE',1,500)):
        key='POLICY_GRADING_JOURNEY_'+suffix
        if key in source:
            try:value=int(literal_value(source[key]))
            except ValueError:raise ValueError(f'{key} must be an integer.') from None
            if not minimum<=value<=maximum:raise ValueError(f'{key} must be between {minimum} and {maximum}.')
            values[key]=str(value)
    for suffix in ('ENABLED','UPLOADS_ENABLED'):
        key='POLICY_DIRECT_MESSAGING_'+suffix
        if key in source:
            value=literal_value(source[key]).lower()
            if value not in ('true','false'):raise ValueError(f'{key} must be true or false.')
            values[key]=value
    for suffix,maximum in (('PAGE_SIZE',100),('BODY_MAX_LENGTH',10000),('MESSAGES_PER_HOUR',10000),('UPLOADS_PER_HOUR',1000),('MAX_ATTACHMENTS',10),('MAX_LIVE_BYTES_MB',100000),('STAGING_HOURS',168),('VIDEO_MAX_SECONDS',3600),('IMAGE_MAX_PIXELS',32000000),('CLEANUP_BATCH_SIZE',1000),('MAX_CONVERSATIONS',10000)):
        key='POLICY_DIRECT_MESSAGING_'+suffix
        if key in source:
            try:value=int(literal_value(source[key]))
            except ValueError:raise ValueError(f'{key} must be an integer.') from None
            if not 1<=value<=maximum:raise ValueError(f'{key} must be between 1 and {maximum}.')
            values[key]=str(value)
    for suffix in ('ENABLED','AUTO_RELEASE_ENABLED'):
        key='POLICY_WALLET_PAYMENTS_'+suffix
        value=literal_value(source.get(key,'true')).lower()
        if value not in ('true','false'):raise ValueError(f'{key} must be true or false.')
        values[key]=value
    for suffix in ('TERMS_VERSION','INSTRUCTIONS'):
        key='POLICY_WALLET_PAYMENTS_'+suffix
        if key in source:
            value=literal_value(source[key])
            if suffix=='TERMS_VERSION':
                from versioning import parse_version
                parse_version(value)
                if len(value)>64:raise ValueError('Wallet terms version is too long.')
            elif not value.strip() or len(value)>4000:raise ValueError('Provide wallet payment instructions of at most 4000 characters.')
            values[key]=value
    for suffix,minimum,maximum in (('RELEASE_DAYS',1,30),('MAX_AMOUNT_VND',1,999999999999999999),('PAGE_SIZE',1,100),('BATCH_SIZE',1,100)):
        key='POLICY_WALLET_PAYMENTS_'+suffix
        if key in source:
            try:number=int(literal_value(source[key]))
            except ValueError:raise ValueError(f'{key} must be an integer.') from None
            if not minimum<=number<=maximum:raise ValueError(f'{key} must be between {minimum} and {maximum}.')
            values[key]=str(number)
    if 'POLICY_PRODUCT_REVIEWS_ENABLED' in source:
        flag=literal_value(source['POLICY_PRODUCT_REVIEWS_ENABLED']).lower()
        if flag not in ('true','false'):raise ValueError('POLICY_PRODUCT_REVIEWS_ENABLED must be true or false.')
        values['POLICY_PRODUCT_REVIEWS_ENABLED']=flag
    for suffix,minimum,maximum in (('PAGE_SIZE',1,100),('BODY_MAX_LENGTH',1,10000),('REPLY_MAX_LENGTH',1,10000),('MAX_EVENTS',5,1000)):
        key='POLICY_PRODUCT_REVIEWS_'+suffix
        if key in source:
            try:number=int(literal_value(source[key]))
            except ValueError:raise ValueError(f'{key} must be an integer.') from None
            if not minimum<=number<=maximum:raise ValueError(f'{key} must be between {minimum} and {maximum}.')
            values[key]=str(number)
    if 'POLICY_FUZCAKE_DELIVERY_ENABLED' in source:
        flag=literal_value(source['POLICY_FUZCAKE_DELIVERY_ENABLED']).lower()
        if flag not in ('true','false'):raise ValueError('POLICY_FUZCAKE_DELIVERY_ENABLED must be true or false.')
        values['POLICY_FUZCAKE_DELIVERY_ENABLED']=flag
    for key,minimum,maximum in (
        ('POLICY_FUZCAKE_DELIVERY_PAGE_SIZE',1,100),('POLICY_FUZCAKE_DELIVERY_MAX_REQUESTS',1,100),
        ('POLICY_FUZCAKE_DELIVERY_MAX_EVENTS',5,1000),('POLICY_FUZCAKE_DELIVERY_BASE_FEE_VND',0,1000000000),
        ('POLICY_FUZCAKE_DELIVERY_ADDITIONAL_ITEM_FEE_VND',0,1000000000),('POLICY_FUZCAKE_DELIVERY_MAX_FEE_VND',0,1000000000),
    ):
        if key in source:
            try:number=int(literal_value(source[key]))
            except ValueError:raise ValueError(f'{key} must be an integer.') from None
            if not minimum<=number<=maximum:raise ValueError(f'{key} must be between {minimum} and {maximum}.')
            values[key]=str(number)
    maximum=int(literal_value(values.get('POLICY_FUZCAKE_DELIVERY_MAX_FEE_VND',current.get('POLICY_FUZCAKE_DELIVERY_MAX_FEE_VND','1000000'))))
    if any(int(literal_value(values.get(key,current.get(key,default))))>maximum for key,default in (
        ('POLICY_FUZCAKE_DELIVERY_BASE_FEE_VND','20000'),('POLICY_FUZCAKE_DELIVERY_ADDITIONAL_ITEM_FEE_VND','1000'))):
        raise ValueError('Fuzcake delivery base and item fees must not exceed the configured maximum.')
    if 'POLICY_CARRIER_CHANGES_ENABLED' in source:
        flag = literal_value(source['POLICY_CARRIER_CHANGES_ENABLED']).lower()
        if flag not in ('true','false'):
            raise ValueError('POLICY_CARRIER_CHANGES_ENABLED must be true or false.')
        values['POLICY_CARRIER_CHANGES_ENABLED'] = flag
    for key,minimum,maximum in (
        ('FUZCAKE_WALLET_STATEMENT_PAGE_SIZE',1,100),
        ('POLICY_CARRIER_CHANGES_PAGE_SIZE',1,100),
        ('POLICY_CARRIER_CHANGES_MAX_REQUESTS',1,100),
        ('POLICY_CARRIER_CHANGES_REASON_MAX_LENGTH',10,3000),
    ):
        if key in source:
            try:number=int(literal_value(source[key]))
            except ValueError:raise ValueError(f'{key} must be an integer.') from None
            if not minimum<=number<=maximum:raise ValueError(f'{key} must be between {minimum} and {maximum}.')
            values[key]=str(number)
    values.update({key:literal_value(source[key]) for key in ('FUZCAKE_WALLET_TOPUP_ENABLED','FUZCAKE_WALLET_TOPUP_MAX_AMOUNT','FUZCAKE_WALLET_TOPUPS_PER_HOUR','MARKETPLACE_AUCTION_MAX_DAYS','PLATFORM_NAME','DEFAULT_LOW_STOCK_THRESHOLD','PRODUCT_REVIEW_WINDOW_DAYS','MEDIA_MAX_FILE_SIZE_MB','MESSAGE_MEDIA_RETENTION_DAYS','COMMUNITY_POSTS_PER_HOUR','COMMUNITY_COMMENTS_PER_HOUR') if key in source})
    values['FUZCAKE_ENABLED'] = 'true'
    for key in ('CATALOG_SEARCH_PRICE_DIGITS','CATALOG_SEARCH_PRICE_DECIMALS'):
        if key in source:values[key] = literal_value(source[key])
    values['POLICY_ACCOUNTS_REGISTRATION_EMAIL_ENABLED'] = 'true'
    values['POLICY_MARKETPLACE_AUCTIONS_ENABLED'] = 'true'
    # Update in place so later runs do not move already-filled required text.
    remaining = dict(values)
    for index, line in enumerate(lines):
        key = line.split('=', 1)[0].strip()
        if key in remaining:
            lines[index] = key + '=' + remaining.pop(key)
    write_lines(path, lines + [key+'='+value for key,value in remaining.items()])


if __name__ == '__main__':
    configure_fuzcake(Path('/workspace'))
    print('Fuzcake settings applied. No accounts, payments or product transactions were created by this configuration step.')
