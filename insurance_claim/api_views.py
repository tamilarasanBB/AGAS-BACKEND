from .models import *
from .serializers import *
from rest_framework.views import APIView
from rest_framework.response import Response
from rest_framework import status
from rest_framework.permissions import IsAuthenticated
from rest_framework_simplejwt.authentication import JWTAuthentication
from mainapp.id_configure import *
from registration.serializers import *
from registration.models import *
from django.db import transaction
import random
import string
import uuid
from datetime import date
from decimal import Decimal, InvalidOperation
from django.template import Template, Context
from django.core.mail import EmailMultiAlternatives

def to_decimal_safe(value):
    """Convert value to Decimal safely, return None if invalid."""
    if value is None:
        return None
    try:
        return Decimal(str(value))
    except (InvalidOperation, ValueError, TypeError):
        return None


def generate_random_id(prefix, length=8):
    # Generate a random string of the specified length using letters and digits
    random_part = "".join(
        random.choices(string.ascii_uppercase + string.digits, k=length)
    )

    # Combine the prefix and random string
    random_id = prefix + random_part
    return random_id


# List + Create
class InsuranceCheckListMasterListCreateView(APIView):
    permission_classes = [IsAuthenticated]

    def get(self, request):
        branch = request.user.branch
        records = InsuranceCheckListMasterLive.objects.filter(
            is_deactivate=False, branch=branch
        )
        serializer = InsuranceCheckListMasterLiveSerializer(records, many=True)
        return Response(serializer.data)

    def post(self, request):
        data = request.data.copy()

        # primary key generate
        data["code"] = generate_random_id("ICL")

        # set branch from logged-in user
        print("000000000001", request.user.branch_id)
        data["branch"] = request.user.branch_id

        serializer = InsuranceCheckListMasterLiveSerializer(data=data)
        if serializer.is_valid():
            serializer.save()
            return Response(serializer.data, status=status.HTTP_201_CREATED)
        return Response(serializer.errors, status=status.HTTP_400_BAD_REQUEST)


# Retrieve, Update, Delete (soft-delete)
# class InsuranceCheckListMasterRetrieveUpdateDestroyView(APIView):
#     permission_classes = [IsAuthenticated]

#     def get_object(self, code):
#         try:
#             return InsuranceCheckListMasterLive.objects.get(code=code)
#         except InsuranceCheckListMasterLive.DoesNotExist:
#             return None

#     def get(self, request, code):
#         record = self.get_object(code)
#         if record:
#             serializer = InsuranceCheckListMasterLiveSerializer(record)
#             return Response(serializer.data)
#         return Response({"detail": "Not found."}, status=status.HTTP_404_NOT_FOUND)

#     def put(self, request, code):
#         record = self.get_object(code)
#         if not record:
#             return Response({"detail": "Not found."}, status=status.HTTP_404_NOT_FOUND)

#         data = request.data.copy()
#         # branch, code stay as-is (read-only), so no need to set

#         serializer = InsuranceCheckListMasterLiveSerializer(
#             record, data=data, partial=True
#         )
#         if serializer.is_valid():
#             serializer.save()
#             return Response(serializer.data)
#         return Response(serializer.errors, status=status.HTTP_400_BAD_REQUEST)

#     def delete(self, request, code):
#         record = self.get_object(code)
#         if not record:
#             return Response({"detail": "Not found."}, status=status.HTTP_404_NOT_FOUND)

#         # soft delete using is_deactivate
#         record.is_deactivate = True
#         record.save()
#         return Response(status=status.HTTP_204_NO_CONTENT)

# ✅ Import your common audit function
from Bbhimsv2_backend.utils import save_audit


class InsuranceCheckListMasterListCreateView(APIView):
    permission_classes = [IsAuthenticated]

    def get(self, request):
        branch = request.user.branch
        records = InsuranceCheckListMasterLive.objects.filter(
            is_deactivate=False, branch=branch
        )
        serializer = InsuranceCheckListMasterLiveSerializer(records, many=True)
        return Response(serializer.data)

    def post(self, request):
        data = request.data.copy()

        # primary key generate
        data["code"] = generate_random_id("ICL")

        # set branch
        data["branch"] = request.user.branch_id

        serializer = InsuranceCheckListMasterLiveSerializer(data=data)
        if serializer.is_valid():
            instance = serializer.save()

            # 🔥 AUDIT LOG for CREATE
            save_audit(
                request=request,
                action="CREATE",
                model_name="InsuranceCheckListMasterLive",
                object_id=instance.code,
                description=f"Insurance checklist created: {instance.code}",
                user=request.user,
            )

            return Response(serializer.data, status=status.HTTP_201_CREATED)

        return Response(serializer.errors, status=status.HTTP_400_BAD_REQUEST)


class InsuranceCheckListMasterRetrieveUpdateDestroyView(APIView):
    permission_classes = [IsAuthenticated]

    def get_object(self, code):
        try:
            return InsuranceCheckListMasterLive.objects.get(code=code)
        except InsuranceCheckListMasterLive.DoesNotExist:
            return None

    def get(self, request, code):
        record = self.get_object(code)
        if record:
            serializer = InsuranceCheckListMasterLiveSerializer(record)
            return Response(serializer.data)
        return Response({"detail": "Not found."}, status=status.HTTP_404_NOT_FOUND)

    def patch(self, request, code):
        if not request.user.is_admin:
            return Response(
                {"error": "Only admin can update."}, status=status.HTTP_403_FORBIDDEN
            )

        record = self.get_object(code)
        if record is None:
            return Response(
                {"error": "Record not found."}, status=status.HTTP_404_NOT_FOUND
            )

        serializer = WingMasterLiveSerializer(record, data=request.data, partial=True)
        if serializer.is_valid():
            instance = serializer.save()

            # 🔥 AUDIT: PATCH UPDATE
            save_audit(
                request=request,
                action="UPDATE",
                model_name="WingMasterLive",
                object_id=instance.code,
                description=f"Wing updated: {instance.wing_name}",
                user=request.user,
            )

            return Response(
                {"message": "Record updated successfully.", "data": serializer.data}
            )
        return Response(serializer.errors, status=status.HTTP_400_BAD_REQUEST)

    def delete(self, request, code):
        record = self.get_object(code)
        if record is None:
            return Response(
                {"error": "Record not found."}, status=status.HTTP_404_NOT_FOUND
            )

        record.is_deactivate = True
        record.save()

        #  AUDIT: DELETE
        save_audit(
            request=request,
            action="DELETE",
            model_name="WingMasterLive",
            object_id=record.code,
            description=f"Wing deactivated: {record}",
            user=request.user,
        )

        return Response(
            {"message": "Record deactivated successfully."}, status=status.HTTP_200_OK
        )


class OpdPendingChecklistListView(APIView):
    permission_classes = [IsAuthenticated]

    def get(self, request):
        branch = request.user.branch
        queryset = OpdBillingMainLive.objects.filter(
            checklist_status="pending",
            is_deactivate=False,
            branch=branch,  # remove this filter if you want all branches
        ).order_by(
            "-bill_date_time"
        )  # last bill first
        serializer = OpdBillingMainLiveViewSerializer(queryset, many=True)
        return Response(serializer.data)


# ASHWIN
class OpdChecklistDetailAPIView(APIView):
    permission_classes = [IsAuthenticated]

    def get(self, request, code):
        try:
            bill = OpdBillingMainLive.objects.get(code=code)
        except OpdBillingMainLive.DoesNotExist:
            return Response({"error": "Invalid Bill Code"}, status=404)

        # master items
        master_items = InsuranceCheckListMasterLive.objects.filter(
            is_deactivate=False, branch=bill.branch
        )

        master_ser = InsuranceCheckListMasterLiveSerializer(master_items, many=True)

        # parent (existing)
        parent = InsuranceChecklistParentLive.objects.filter(
            bill_no=bill, is_deactivate=False
        ).first()

        parent_data = (
            InsuranceChecklistParentLiveSerializer(parent).data if parent else None
        )

        # child checklist (existing)
        child_items = IPDInsuranceChecklistChildLive.objects.filter(
            checklist_no=parent.code if parent else None
        )

        child_ser = IPDInsuranceChecklistChildLiveSerializer(child_items, many=True)

        return Response(
            {
                "bill": OpdBillingMainLiveViewSerializer(bill).data,
                "master_items": master_ser.data,
                "parent": parent_data,
                "child_items": child_ser.data,
            }
        )


class OpdChecklistSaveAPIView(APIView):
    permission_classes = [IsAuthenticated]

    def post(self, request):
        bill_code = request.data.get("bill_code")
        claim_no = request.data.get("claim_no")
        batch_no = request.data.get("batch_no")
        child_list = request.data.get("child_list", [])

        try:
            bill = OpdBillingMainLive.objects.get(code=bill_code)
        except:
            return Response({"error": "Invalid bill code"}, status=400)

        # create/update parent
        parent, created = InsuranceChecklistParentLive.objects.update_or_create(
            bill_no=bill,
            defaults={
                "code": f"CHK-{bill.code}",
                "branch": bill.branch,
                "checklist_no": f"CHK-{bill.code}",
                "checklist_date": date.today(),
                "bill_datetime": bill.bill_date_time,
                "uhid": bill.uhid,
                "bill_amt": bill.payable_amount,
                "net_amt": bill.net_amount,
                "claim_no": claim_no,
                "batch_no": batch_no,
            },
        )

        # delete old child entries
        InsuranceChecklistChildLive.objects.filter(checklist_no=parent.code).delete()

        # recreate children
        for item in child_list:
            InsuranceChecklistChildLive.objects.create(
                code=str(uuid.uuid4()),
                branch=bill.branch,
                checklist_no=parent.code,
                checklist_date=date.today(),
                document_name=item.get("document_name"),
                prepare_status=item.get("prepare_status"),
            )

        # update OPD bill claim number
        bill.claim_no = claim_no
        bill.batch_no = batch_no
        bill.checklist_status = "prepared"
        bill.save()

        return Response({"message": "Checklist Saved Successfully"})


# Checklisted list
class OpdChecklistedBillsAPIView(APIView):
    permission_classes = [IsAuthenticated]

    def get(self, request):
        branch = request.user.branch
        bills = OpdBillingMainLive.objects.filter(
            checklist_status="prepared", is_deactivate=False, branch=branch
        ).order_by("-bill_date_time")
        ser = OpdBillingMainLiveViewSerializer(bills, many=True)
        return Response(ser.data)


# Acknowledge
class OpdAcknowledgeDetailAPIView(APIView):
    permission_classes = [IsAuthenticated]

    def get(self, request, bill_code):
        bill = OpdBillingMainLive.objects.get(code=bill_code)
        parent = InsuranceChecklistParentLive.objects.filter(bill_no=bill).first()
        return Response(
            {
                "bill": OpdBillingMainLiveViewSerializer(bill).data,
                "parent": (
                    InsuranceChecklistParentLiveSerializer(parent).data
                    if parent
                    else None
                ),
            }
        )

class OpdAcknowledgeSaveGGetAPIView(APIView):
    permission_classes = [IsAuthenticated]

    def post(self, request):
        print("\n---- Acknowledge Save API Called ----")

        # Read data
        bill_code = request.data.get("bill_code")
        ack_text = request.data.get("acknowledge")
        claim_amt = request.data.get("claim_amt")

        print("Request Data:", request.data)
        print("bill_code:", bill_code)
        print("acknowledge text:", ack_text)
        print("claim amount:", claim_amt)

        # 1. Fetch the bill
        print("Fetching bill from DB...")
        try:
            bill = OpdBillingMainLive.objects.get(code=bill_code)
            print("Bill Found:", bill)
        except OpdBillingMainLive.DoesNotExist:
            print("ERROR: Bill not found in DB!")
            return Response({"error": "Invalid bill_code"}, status=400)

        # 2. Update billing row
        print("Updating bill details...")
        if claim_amt:
            print(f"Setting claim amount to: {claim_amt}")
            bill.claim_amt = claim_amt

        bill.claim_status = "acknowledged"
        print("Setting claim_status = acknowledged")

        bill.save()
        print("Bill updated successfully.")

        # 3. Update parent checklist
        print("Fetching parent checklist...")
        parent = InsuranceChecklistParentLive.objects.filter(bill_no=bill).first()

        if parent:
            print("Parent checklist found:", parent)
            print("Existing claim_no:", parent.claim_no)
            print("Bill.claim_no:", bill.claim_no)

            parent.claim_no = bill.claim_no or parent.claim_no
            parent.save()
            print("Parent checklist updated.")
        else:
            print("No parent checklist found for this bill.")

        # 4. Create acknowledge record
        print("Creating acknowledge record...")
        try:
            record = Insurance_Claim_Acknowledge.objects.create(
                bill_no=bill.bill_no,
                bill_datetime=bill.bill_date_time,
                uhid=bill.uhid.uhid if bill.uhid else "",
                bill_amt=bill.payable_amount,
                net_amt=bill.net_amount,
                claim_amt=claim_amt,
                acknowledge=ack_text,
                status="acknowledged",
                created_by=request.user,
            )

            print("Acknowledge record created successfully:", record)

        except Exception as e:
            print("ERROR while creating acknowledge record:", str(e))
            return Response(
                {
                    "message": "Bill updated but failed to save acknowledge record",
                    "error": str(e),
                },
                status=201,
            )

        print("---- Acknowledge Save Completed Successfully ----\n")
        return Response({"message": "Acknowledgement saved successfully"}, status=201)

# Query
class OpdQueryDetailAPIView(APIView):
    permission_classes = [IsAuthenticated]

    def get(self, request, bill_code):
        print("===data===", bill_code)
        bill = OpdBillingMainLive.objects.get(code=bill_code)
        parent = InsuranceChecklistParentLive.objects.filter(bill_no=bill).first()
        return Response(
            {
                "bill": OpdBillingMainLiveViewSerializer(bill).data,
                "parent": (
                    InsuranceChecklistParentLiveSerializer(parent).data
                    if parent
                    else None
                ),
            }
        )


class OpdQueryGETSaveAPIView(APIView):
    permission_classes = [IsAuthenticated]

    def get(self, request):
        print("\n---- OpdQuerySaveAPIView called ----")
        data = request.data
        print("Request data:", data)

        bill_code = data.get("bill_code")
        claim_no = data.get("claim_no")
        batch_no = data.get("batch_no")
        question = data.get("question")
        answer = data.get("answer")

        if not bill_code:
            return Response(
                {"error": "bill_code is required"}, status=status.HTTP_400_BAD_REQUEST
            )

        # 1) fetch bill
        try:
            bill = OpdBillingMainLive.objects.get(code=bill_code)
            print("Bill found:", bill)
        except OpdBillingMainLive.DoesNotExist:
            print("Bill not found for code:", bill_code)
            return Response(
                {"error": "Invalid bill_code"}, status=status.HTTP_400_BAD_REQUEST
            )

        # 2) update bill fields
        try:
            if claim_no:
                bill.claim_no = claim_no
                print(f"Updated bill.claim_no -> {claim_no}")
            if batch_no:
                # depending on model field name: some bills store batch_no on parent - adjust if needed
                bill.batch_no = batch_no
                print(f"Updated bill.batch_no -> {batch_no}")

            bill.claim_status = "query_raised"
            bill.save()
            print("Bill saved with claim_status=query_raised")
        except Exception as e:
            print("Error updating bill:", str(e))
            return Response(
                {"error": "Failed to update bill", "details": str(e)},
                status=status.HTTP_500_INTERNAL_SERVER_ERROR,
            )

        # 3) update parent checklist (if exists)
        try:
            parent = InsuranceChecklistParentLive.objects.filter(bill_no=bill).first()
            if parent:
                updated = False
                if claim_no and (not parent.claim_no or parent.claim_no != claim_no):
                    parent.claim_no = claim_no
                    updated = True
                if batch_no and (
                    not getattr(parent, "batch_no", None) or parent.batch_no != batch_no
                ):
                    parent.batch_no = batch_no
                    updated = True
                if updated:
                    parent.save()
                    print("Parent checklist updated.")
                else:
                    print("Parent checklist present but nothing to update.")
            else:
                print("No parent checklist found for bill.")
        except Exception as e:
            print("Error updating parent checklist:", str(e))
            # continue — this should not block the main flow

        # 4) create InsuranceRaisingQueriesLive record
        try:
            irq = InsuranceRaisingQueriesLive.objects.create(
                code=str(uuid.uuid4()),
                branch=bill.branch,
                bill_no=bill,
                bill_datetime=bill.bill_date_time or date.today(),
                uhid=bill.uhid if bill.uhid else None,
                bill_amt=bill.payable_amount or 0.0,
                net_amt=bill.net_amount or 0.0,
                question=question or "",
                answer=answer or "",
            )
            print("InsuranceRaisingQueriesLive record created:", irq.code)
        except Exception as e:
            print("ERROR creating InsuranceRaisingQueriesLive:", str(e))
            # even if this fails, we already updated bill; return a 201 with message explaining partial success
            return Response(
                {
                    "message": "Bill updated but failed to save query record",
                    "error": str(e),
                },
                status=status.HTTP_201_CREATED,
            )

        print("---- Query Save Completed ----\n")
        return Response(
            {"message": "Query saved successfully"}, status=status.HTTP_201_CREATED
        )


# Documents
class OpdChecklistDocumentsAPIView(APIView):
    permission_classes = [IsAuthenticated]

    def get(self, request, bill_code):
        parent = InsuranceChecklistParentLive.objects.filter(
            bill_no__code=bill_code
        ).first()
        if parent:
            docs = InsuranceChecklistChildLive.objects.filter(checklist_no=parent.code)
        else:
            docs = InsuranceChecklistChildLive.objects.filter(
                checklist_no__icontains=bill_code
            )
        ser = InsuranceChecklistChildLiveSerializer(docs, many=True)
        return Response(ser.data)


# template
# class InsuranceMailTemplateListAPIView(APIView):
#     permission_classes = [IsAuthenticated]

#     def get(self, request):
#         templates = InsuranceMailTemplate.objects.filter(
#             is_active=True
#         ).order_by("template_name")

#         serializer = InsuranceMailTemplateSerializer(
#             templates, many=True
#         )

#         return Response({
#             "count": templates.count(),
#             "data": serializer.data
#         })
class InsuranceMailTemplateListAPIView(APIView):
    permission_classes = [IsAuthenticated]

    def get(self, request):
        qs = InsuranceMailTemplate.objects.filter(is_active=True)
        serializer = InsuranceMailTemplateSerializer(qs, many=True)
        return Response(serializer.data)
class InsuranceMailTemplateCreateAPIView(APIView):
    permission_classes = [IsAuthenticated]

    def post(self, request):
        serializer = InsuranceMailTemplateSerializer(data=request.data)
        if serializer.is_valid():
            serializer.save()
            return Response({"status": "success"}, status=201)
        return Response(serializer.errors, status=400)
class InsuranceMailTemplateDetailAPIView(APIView):
    permission_classes = [IsAuthenticated]

    def get(self, request, code):
        obj = InsuranceMailTemplate.objects.filter(code=code).first()
        serializer = InsuranceMailTemplateSerializer(obj)
        return Response(serializer.data)
class InsuranceMailTemplateSendAPIView(APIView):
    permission_classes = [IsAuthenticated]

    def post(self, request, code):
        obj = InsuranceMailTemplate.objects.get(code=code)

        to_email = request.data.get("to_email")
        context_data = request.data.get("context", {})

        subject = Template(obj.subject).render(Context(context_data))
        body = Template(obj.content).render(Context(context_data))

        mail = EmailMultiAlternatives(
            subject=subject,
            body=body,
            to=[to_email]
        )
        mail.attach_alternative(body, "text/html")
        mail.send()

        return Response({"status": "mail sent"})















# additional APIs for OPD Claim Processing still not using this 

class OpdQueryResolveAPIView(APIView):
    permission_classes = [IsAuthenticated]

    def post(self, request):
        print("\n---- Query Resolve API Called ----")
        bill_code = request.data.get("bill_code")
        query_code = request.data.get("query_code")
        answer = request.data.get("answer")

        print("Request Data:", request.data)
        if not bill_code or not answer:
            return Response({"error": "bill_code and answer required"}, status=400)

        try:
            bill = OpdBillingMainLive.objects.get(code=bill_code, is_deactivate=False)
        except OpdBillingMainLive.DoesNotExist:
            print("Bill not found:", bill_code)
            return Response({"error": "Invalid bill_code"}, status=400)

        with transaction.atomic():
            qs = InsuranceRaisingQueriesLive.objects.filter(bill_no=bill)
            if query_code:
                qs = qs.filter(code=query_code)
            updated = qs.update(answer=answer)
            bill.claim_status = "query_resolved"
            bill.save()

        print(f"Query resolved for bill {bill_code}, updated {updated} rows")
        return Response({"message": "Query resolved successfully", "updated": updated}, status=200)


class OpdClaimInProcessAPIView(APIView):
    permission_classes = [IsAuthenticated]

    def post(self, request):
        print("\n---- Claim In-Process API Called ----")
        bill_code = request.data.get("bill_code")
        print("Request Data:", request.data)
        if not bill_code:
            return Response({"error": "bill_code required"}, status=400)

        try:
            bill = OpdBillingMainLive.objects.get(code=bill_code, is_deactivate=False)
        except OpdBillingMainLive.DoesNotExist:
            print("Bill not found:", bill_code)
            return Response({"error": "Invalid bill_code"}, status=400)

        bill.claim_status = "in_process"
        bill.save()
        print(f"Bill {bill_code} set to in_process")
        return Response({"message": "Claim set to in_process"}, status=200)


class OpdClaimSettlementAPIView(APIView):
    permission_classes = [IsAuthenticated]

    def post(self, request):
        print("\n---- Settlement API Called ----")
        bill_code = request.data.get("bill_code")
        status_type = request.data.get("status")
        approved_amt_raw = request.data.get("approved_amt", 0)

        print("Request Data:", request.data)

        if not bill_code or not status_type:
            return Response({"error": "bill_code and status required"}, status=400)

        if status_type not in ("approved", "partial", "rejected"):
            return Response({"error": "Invalid status value"}, status=400)

        try:
            bill = OpdBillingMainLive.objects.get(code=bill_code, is_deactivate=False)
        except OpdBillingMainLive.DoesNotExist:
            print("Bill not found:", bill_code)
            return Response({"error": "Invalid bill_code"}, status=400)

        approved_amt = to_decimal_safe(approved_amt_raw)
        if approved_amt is None:
            return Response({"error": "approved_amt must be numeric"}, status=400)

        if status_type == "rejected" and approved_amt > 0:
            return Response({"error": "approved_amt must be 0 for rejected"}, status=400)

        # Optionally: ensure approved_amt <= claim_amt
        claim_amt_val = to_decimal_safe(getattr(bill, "claim_amt", None))
        if status_type in ("approved", "partial") and claim_amt_val is not None and approved_amt > claim_amt_val:
            return Response({"error": "approved_amt cannot exceed claim_amt"}, status=400)

        payment_code = None
        with transaction.atomic():
            if status_type == "approved":
                bill.claim_status = "approved"
            elif status_type == "partial":
                bill.claim_status = "partially_approved"
            else:
                bill.claim_status = "rejected"

            # update insurance paid field if present
            if hasattr(bill, "insurance_paid"):
                prev = getattr(bill, "insurance_paid") or 0
                bill.insurance_paid = prev + float(approved_amt)

            # update balance if you keep such fields (best-effort)
            try:
                if hasattr(bill, "total_amount") and hasattr(bill, "paid_by_patient"):
                    total_amt = float(getattr(bill, "total_amount") or 0)
                    patient_paid = float(getattr(bill, "paid_by_patient") or 0)
                    ins_paid = float(getattr(bill, "insurance_paid") or 0)
                    if hasattr(bill, "balance_amount"):
                        bill.balance_amount = total_amt - patient_paid - ins_paid
            except Exception:
                pass

            bill.save()

            if approved_amt > 0:
                payment_code = str(uuid.uuid4())
                InsurancePaymentDetailMainLive.objects.create(
                    code=payment_code,
                    branch=bill.branch,
                    receipt_no=f"INS-{bill.bill_no}-{payment_code[:8]}",
                    pay_type_id=getattr(bill, "pay_type_id", 1),
                    location_id_id=getattr(bill, "location_id_id", 1),
                    uhid=bill.uhid if getattr(bill, "uhid", None) else None,
                    admission_id=getattr(bill, "admission_id", None),
                    patient_type=getattr(bill, "patient_type", "OPD"),
                    total_payable_amt=float(getattr(bill, "claim_amt") or float(approved_amt)),
                    total_paid_amt=float(approved_amt),
                )

                InsurancePaymentBillDetailLive.objects.create(
                    code=str(uuid.uuid4()),
                    branch=bill.branch,
                    receipt_no=f"INS-{bill.bill_no}-{payment_code[:8]}",
                    bill_id=bill.bill_no,
                    claim_amount=float(getattr(bill, "claim_amt") or float(approved_amt)),
                    paid_amount=float(approved_amt),
                )

        print(f"Settlement completed for {bill_code}, payment_code={payment_code}")
        return Response({"message": "Settlement updated", "payment_code": payment_code}, status=200)


class OpdChecklistChildSaveAPIView(APIView):
    permission_classes = [IsAuthenticated]

    def post(self, request):
        print("\n---- Checklist Child Save API Called ----")
        checklist_no = request.data.get("checklist_no")
        document_name = request.data.get("document_name")
        prepare_status = request.data.get("prepare_status")

        print("Request Data:", request.data)

        if not checklist_no or not document_name:
            return Response({"error": "checklist_no and document_name required"}, status=400)

        with transaction.atomic():
            obj, created = InsuranceChecklistChildLive.objects.update_or_create(
                checklist_no=checklist_no,
                document_name=document_name,
                defaults={
                    "prepare_status": prepare_status,
                    "branch": request.user.branch,
                    "code": str(uuid.uuid4())
                }
            )

            parent = InsuranceChecklistParentLive.objects.filter(checklist_no=checklist_no).first()
            if parent:
                children = InsuranceChecklistChildLive.objects.filter(checklist_no=checklist_no, is_deactivate=False)
                if children.exists() and all((c.prepare_status or "").strip().lower() == "prepared" for c in children):
                    bill = parent.bill_no
                    if bill:
                        bill.checklist_status = "prepared"
                        bill.save()

        print(f"Checklist child saved (created={created}) for checklist {checklist_no}")
        return Response({"message": "Checklist saved", "created": created}, status=201)
    
    

