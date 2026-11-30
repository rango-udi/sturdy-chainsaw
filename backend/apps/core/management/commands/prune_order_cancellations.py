# SPDX-License-Identifier: AGPL-3.0-only
"""Delete one bounded batch of expired terminal inquiries, preserving orders, entitlements and active work."""
from datetime import timedelta
from django.conf import settings
from django.core.management.base import BaseCommand
from django.db import transaction
from django.utils import timezone
from apps.commerce.models import OrderCancellationRequest, OrderCancellationEvent


class Command(BaseCommand):
    help='Remove a bounded batch of expired closed order cancellation inquiries and their local audit.'

    @transaction.atomic
    def handle(self,*args,**options):
        policy=settings.POLICY['order_cancellations']
        cutoff=timezone.now()-timedelta(days=policy['closed_retention_days'])
        # The held-funds exclusion adds a nullable join. PostgreSQL cannot lock
        # its nullable side; this command locks only the inquiries it may purge.
        ids=list(OrderCancellationRequest.objects.select_for_update(of=('self',)).filter(closed_at__lt=cutoff,
            status__in=['COMPLETED','REJECTED','WITHDRAWN']).exclude(placement__held_fund_allocations__status__in=['HELD','RELEASE_READY','REFUND_READY']).order_by('id').values_list('pk',flat=True)[:policy['cleanup_batch_size']])
        OrderCancellationEvent.objects.filter(request_id__in=ids).delete()
        count=OrderCancellationRequest.objects.filter(pk__in=ids).delete()[0]
        self.stdout.write(f'Expired cancellation inquiries removed: {count}.')
