import random
from Procurement.models import *
from django.db.models import Sum
from django.db import transaction
from django.utils import timezone
from Procurement.serializers import *
from datetime import datetime
def generate_custom_id(prefix=None):
    print('prefix ', prefix)
    if prefix is not None:
        return str(str(prefix) + '-' + str(random.randint(1111, 9999)))
    else:
        return str('NA' + '-' + str(random.randint(1111, 9999)))
    
def calculate_po_amounts(po_id):
    print("+++++calculate_po_amounts",po_id)
    po_ = PurchaseOrder.objects.filter(id = po_id).last()
    items = PurchaseOrderItem.objects.filter(purchase_order_id = po_.id)
    # Calculate subtotal (sum of all line_totals)
    subtotal = items.aggregate(
        total=Sum('line_total')
    )['total'] or 0.0
    
    # If you want to calculate PO-level discount and tax separately:
    # Assuming po.discount and po.tax are percentages of subtotal
    discount_amount = (po_.discount / 100) * subtotal
    tax_amount = (po_.tax / 100) * (subtotal - discount_amount)
    
    # Total amount = subtotal - discount + tax + shipping
    total_amount = subtotal - discount_amount + tax_amount + po_.shipping_charges
    
    # Update the po_ fields
    po_.subtotal = subtotal
    po_.total_amount = total_amount
    po_.save()
    return True

#====== when received stock on the time craete invoice=============


def calculate_line_total(quantity, price, discount_percent=0, tax_percent=0):
    """Calculate line total for purchase order items or GRN items"""
    subtotal = quantity * price
    discount_amount = (discount_percent / 100) * subtotal
    total_after_discount = subtotal - discount_amount
    tax_amount = (tax_percent / 100) * total_after_discount
    return total_after_discount + tax_amount

def calculate_grn_totals(grn_items, other_charges=0):
    """Calculate GRN totals from items"""
    subtotal = sum(item['line_total'] for item in grn_items)
    tax_amount = sum((item['tax_percent'] / 100) * (item['received_quantity'] * item['price']) for item in grn_items)
    total_amount = subtotal + other_charges
    return {
        'subtotal': subtotal,
        'tax_amount': tax_amount,
        'total_amount': total_amount
    }


def update_po_status(po_id):
    """Update PO status based on received quantities"""
    try:
        po = PurchaseOrder.objects.get(id=po_id)
        po_items = PurchaseOrderItem.objects.filter(purchase_order_id=po.id)

        total_ordered = sum(item.quantity for item in po_items)
        total_received = sum(item.receive_qty for item in po_items)
        
    
        if total_received >= total_ordered:
            po.status = 'received'  # Fully received
        elif total_received < total_ordered:
            po.status = 'partial'   # Partially received
        else:
            po.status = 'approved'  # Default
        
        po.save()
        return po.status
    except PurchaseOrder.DoesNotExist:
        return None

def update_po_item_received_qty(po_item_id, received_qty):
    """Update PO item pending receive quantity"""
    try:
        print("++++++++++++++++++++++++++++++=zbcb")
        po_item = PurchaseOrderItem.objects.get(id=po_item_id)
        print('nbxcnxaxascdss',received_qty)
        print('nbxcnadsadaa123443xaxascdss',po_item.pending_receive)
        po_item.pending_receive -= int(received_qty)
        po_item.receive_qty += received_qty
        po_item.save()
        print("++++++++++++++++++++++++++++++=zcxazxsabcb")
        
        # Update received status
        if po_item.pending_receive == 0:
            po_item.received_status = 'received'
        elif po_item.pending_receive < po_item.quantity:
            po_item.received_status = 'partial'
        else:
            po_item.received_status = 'draft'
            
        po_item.save()
        return True

    except PurchaseOrderItem.DoesNotExist:
        return False

def update_paidamount_invoice(invoice_id,paidamount):
    invoice = PurchaseInvoice.objects.get(id = invoice_id)
    invoice.paid_amount += float(paidamount)
    invoice.balance_amount -= float(paidamount)
    invoice.save()

    return True

def calculate_stockrequest_amounts(sr_id):
    sr_ = StockRequest.objects.filter(id = sr_id).last()
    items = StockRequestItem.objects.filter(stockrequest_id = sr_.id)
    # Calculate subtotal (sum of all line_totals)
    subtotal = items.aggregate(
        total=Sum('line_total')
    )['total'] or 0.0
    
    # If you want to calculate sr-level discount and tax separately:
    # Assuming sr.discount and sr.tax are percentages of subtotal
    discount_amount = (sr_.discount / 100) * subtotal
    tax_amount = (sr_.tax / 100) * (subtotal - discount_amount)
    
    # Total amount = subtotal - discount + tax + shipping
    total_amount = subtotal - discount_amount + tax_amount + sr_.shipping_charges
    
    # Update the sr_ fields
    sr_.subtotal = subtotal
    sr_.total_amount = total_amount
    sr_.save()
    return True

def create_stocktransfer_items(stocktransfer_id):
    record = DirectTransferTemp.objects.all()
    st = StockTransfer.objects.filter(id = stocktransfer_id).last()
    total_amt = 0.0
    for data in record:
        StockTransferItems.objects.create(
            transferid_id = stocktransfer_id,
            item_name_id = data.item_name.id,  # or link to ItemMaster if you already have
            batch_number_id = data.batch_number.id,
            expiry_date = data.batch_number.expiry_date,
            transfer_quantity = data.transfer_quantity,
            price = data.price,
            line_total = data.line_total,
        )
        total_amt += float(data.line_total)
        data.delete()
    st.total_amount = total_amt
    st.save()

    return True

def create_salestem_items(salesitemtemp_id):
    record = PharmacySaleItemsTemp.objects.all()
    ps = PharmacySaleMain.objects.filter(id = salesitemtemp_id).last()
    total_amt = 0.0
    for data in record:
        PharmacySaleItems.objects.create(
            sales_id = salesitemtemp_id,
            types = data.types,
            sale_quantity = data.sale_quantity,
            unit_price = data.unit_price,
            total_price = data.total_price,
        )
        total_amt += float(data.total_price)
        data.delete()
    ps.subtotal = total_amt  
    ps.total_amt = total_amt
    ps.save()

    return True

def update_stocktransferparent_status(transfer_id):
    requests = StockRequest.objects.filter(id = transfer_id).last()
    requested_item = StockRequestItem.objects.filter(stockrequest_id = transfer_id)
    if requested_item.filter(received_status = 'received').count() == requested_item.count():
        requests.status = 'received'
    else:
        requests.status = 'partial'
    requests.save()
    print("+++++++++++++++++++")
    return True

def calculate_stocktransfer_linetotal(added_items, transfer_id):
    records = StockTransferItems.objects.filter(id=added_items).last()
    transfer = StockTransfer.objects.filter(id=transfer_id).last()
    requested_item = StockRequestItem.objects.filter(id=records.requested_item.id).last()
    
    records.price = records.batch_number.unit_price
    line_amt = int(records.transfer_quantity) * float(records.batch_number.unit_price)
    records.line_total = line_amt
    records.save()
    
    transfer.total_amount += line_amt
    transfer.subtotal += line_amt
    transfer.save()

    # FIXED: Calculate pending_receive correctly
    requested_item.receive_qty += int(records.transfer_quantity)
    requested_item.pending_receive = max(0, requested_item.quantity - requested_item.receive_qty)
    requested_item.save()
    
    if requested_item.receive_qty >= requested_item.quantity:
        requested_item.received_status = "received"
    else:
        requested_item.received_status = "partial"
    requested_item.save()

    # FIXED: Ensure inventory quantities never go below 0
    inventary = Inventory.objects.filter(id=records.batch_number.id).last()
    
    # Calculate new values ensuring they don't go below 0
    new_issued_quantity = inventary.issued_quantity - int(records.transfer_quantity)
    new_balance_quantity = inventary.balance_quantity - int(records.transfer_quantity)
    
    # Set to 0 if they become negative
    inventary.issued_quantity = max(0, new_issued_quantity)
    inventary.balance_quantity = max(0, new_balance_quantity)
    
    inventary.save()

    overall = OverallInventory.objects.filter(item_name_id=records.item_name.id).last()
    
    # FIXED: Ensure overall inventory quantities never go below 0
    new_total_issued = overall.total_issued - int(records.transfer_quantity)
    new_total_balance = overall.total_balance - int(records.transfer_quantity)
    
    overall.total_issued = max(0, new_total_issued)
    overall.total_balance = max(0, new_total_balance)
    
    overall.save()
    
    update_stocktransferparent_status(records.requested_item.stockrequest.id)

    return True


def calculate_stockreturn_linetotal(added_items, return_id):
    records = StockReturnItem.objects.filter(id=added_items).last()
    returns = StockReturn.objects.filter(id=return_id).last()

    records.unit_price = records.inventory.unit_price
    line_amt = int(records.return_quantity) * float(records.inventory.unit_price)
    records.total_price = line_amt
    records.save()
    
    returns.total_amount += line_amt
    returns.save() 

    # FIXED: Ensure inventory quantities never go below 0
    inventary = Inventory.objects.filter(id=records.inventory.id).last()
    
    # Calculate new values ensuring they don't go below 0
    new_issued_quantity = inventary.issued_quantity - int(records.return_quantity)
    new_balance_quantity = inventary.balance_quantity - int(records.return_quantity)
    
    # Set to 0 if they become negative
    inventary.issued_quantity = max(0, new_issued_quantity)
    inventary.balance_quantity = max(0, new_balance_quantity)
    
    inventary.save()

    overall = OverallInventory.objects.filter(item_name_id=records.item_name.id).last()
    
    # FIXED: Ensure overall inventory quantities never go below 0
    new_total_issued = overall.total_issued - int(records.return_quantity)
    new_total_balance = overall.total_balance - int(records.return_quantity)
    
    overall.total_issued = max(0, new_total_issued)
    overall.total_balance = max(0, new_total_balance)
    
    overall.save()


    return True

def create_salesinvoice(pharmacysale_id): # pharmacysale main id
    main = PharmacySaleMain.objects.filter(id = pharmacysale_id).last()
    aa = SalesInvoice.objects.create(
        current_store_id = 1,
        invoice_number = generate_custom_id('SINV'), # e.g., INV2025-001
        sales_id = main.id,
        invoice_date = datetime.today().date(),
        due_date = datetime.today().date(),
        subtotal = main.subtotal,
        discount_amount = main.discount,
        tax_amount = main.tax,
        total_amount = main.total_amt,
        balance_amount = main.total_amt,
        status = 'unpaid',
    )

    print("++++++++++++++++++",aa)

    return aa.id

def update_paymentstatus(payment_id):
    records = SalesPayment.objects.filter(id = payment_id).last()
    invoice = SalesInvoice.objects.filter(id = records.invoice.id).last()
    invoice.paid_amount += records.amount_paid
    invoice.balance_amount -= records.amount_paid
    invoice.save()

    if invoice.paid_amount >= invoice.total_amount:
        invoice.status = 'paid'
    else:
        invoice.status = 'partial'
    invoice.save()
    print("nxnaannavhgshjnhj")
    return True


def create_stockreturn_items(stockreturn_id):
    record = ReturnItemTemp.objects.all()
    st = StockReturn.objects.filter(id = stockreturn_id).last()
    total_amt = 0.0
    for data in record:
        added = StockReturnItem.objects.create(

            stock_return_id = st.id,
            item_name_id = data.item_name.id,
            inventory_id = data.batch_number.id,
            return_quantity = data.return_quantity,
            unit_price = data.price,
            total_price = data.line_total,
        )
        total_amt += float(data.line_total)
        calculate_stockreturn_linetotal(added.id,st.id)
        data.delete()

    st.total_amount = total_amt
    st.save()
    

    return True