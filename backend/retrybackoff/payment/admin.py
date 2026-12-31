from django.contrib import admin
from .models import Payment, IdempotencyRecord


@admin.register(Payment)
class PaymentAdmin(admin.ModelAdmin):

    list_display = (
        'id',
        'amount',
        'status',
        'transaction_id',
        'created_at',
    )

    list_filter = (
        'status',
        'created_at',
    )

    search_fields = (
        'transaction_id',
    )

    readonly_fields = (
        'created_at',
        'updated_at',
    )


@admin.register(IdempotencyRecord)
class IdempotencyRecordAdmin(admin.ModelAdmin):

    list_display = (
        'id',
        'key',
        'payment',
        'created_at',
    )

    search_fields = (
        'key',
    )

    readonly_fields = (
        'created_at',
    )