from django.views.decorators.csrf import csrf_exempt
from django.http import JsonResponse
from django.views.decorators.http import require_POST
import json
from core.models import Order
import logging
import os
from django.conf import settings
from datetime import datetime


logger = logging.getLogger(__name__)

@csrf_exempt
@require_POST
def tilda_webhook(request):
    if request.method != "POST":
        return JsonResponse({'status': 'error', 'message': 'Only POST allowed'}, status=405)

    try:
        data = json.loads(request.body.decode('utf-8'))
        order_data = data.get('payment', {})
        order = Order.objects.create(
            external_order_id=order_data.get('orderid'),
            delivery_method=order_data.get('delivery', ''),
            customer_name=order_data.get('delivery_fio', ''),
            phone=data.get('Phone'),
            full_response=data
        )
        return JsonResponse({'status': 'ok'})

    except Exception as e:
        logger.exception("Error processing Tilda webhook")
    return JsonResponse({'status': 'error'})
