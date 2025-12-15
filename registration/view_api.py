from rest_framework.views import APIView
from rest_framework.response import Response
from rest_framework import status
from rest_framework.permissions import IsAuthenticated
from rest_framework.views import APIView
from mainapp.id_configure import *
from registration.script import *
from .api_serializers import *
from django.shortcuts import render, get_object_or_404
from rest_framework_simplejwt.tokens import AccessToken
from datetime import timedelta
from django.utils import timezone
from .serializers import *
from .models import *
from master.models import *
from master.serializers import *
from django.db import transaction


class DialysisPatientListView(APIView):
    permission_classes = [IsAuthenticated]

    def get(self, request):
        # Filter only patients with visit_type = 'Dialysis' and not deactivated
        branch = request.user.branch
        records = PatientVisitMainsLive.objects.filter(
            visit_type__visit_type__iexact="Dialysis",
            is_deactivate=False,
            branch=branch,
        )
        print("===dialysisrecords==", records)
        serializer = PatientVisitMainsLiveSerializers(records, many=True)
        return Response(serializer.data)


class PatientVisitMainsLiveListCreateView(APIView):
    permission_classes = [IsAuthenticated]

    def get(self, request):
        records = PatientVisitMainsLive.objects.all()
        serializer = PatientVisitMainsLiveSerializer(records, many=True)
        return Response(serializer.data)

    def post(self, request):
        print("===request .user", request.user)
        data = request.data.copy()

        # Get hospital info from frontend/session (sent via request.data)
        hospital_name = request.data.get("hospital_name")
        hospital_address = request.data.get("hospital_address")
        visit_date = request.data.get("visit_date")

        # # Set into data to pass to serializer
        # data['hospital_name'] = hospital_name
        # data['hospital_address'] = hospital_address
        # data['triage_date'] = visit_date

        clinical_dept = request.data.get("clinical_department")
        visit_type = request.data.get("visit_type")
        print("=clinical_dept=", clinical_dept)
        obj = ClinicalDepartmentLive.objects.filter(
            clinical_department=clinical_dept
        ).first()
        print("===obj==", obj)
        if obj is not None:
            data["clinical_department"] = obj.pk
        else:
            data["code"] = generate_random_id("ABC")
            data["branch"] = request.user.branch.id  # PF = Patient Feedback
            data["clinical_department"] = clinical_dept
            serializer = ClinicalDepartmentLiveSerializer(data=data)
            if serializer.is_valid():
                obj = serializer.save()
                data["clinical_department"] = obj.pk
            else:
                data["clinical_department"] = None

        obj = VisitTypeMasterLive.objects.filter(visit_type=visit_type).first()
        print("===obj==", obj)
        if obj is not None:
            data["visit_type"] = obj.pk
        else:
            data["code"] = generate_random_id("ABC")
            data["branch"] = request.user.branch.id  # PF = Patient Feedback
            data["visit_type"] = visit_type
            data["description"] = visit_type
            serializer = VisitTypeMasterLiveSerializer(data=data)
            if serializer.is_valid():
                obj = serializer.save()
                data["visit_type"] = obj.pk
            else:
                data["visit_type"] = None
            # obj=ClinicalDepartmentLive.objects.create(
            #     code=generate_random_id('ABC'),
            #     branch=request.user.branch,
            #     clinical_department=clinical_dept,
            #     desc
            # )

        data["code"] = generate_random_id("ABC")
        data["branch"] = request.user.branch.id  # PF = Patient Feedback
        data["visit_id"] = generate_random_id("VI")
        print("===data==", data)
        patient_id = PatientsRegistrationsAllInOneLive.objects.filter(
            patient_id=request.user.id
        ).last()
        data["uhid"] = patient_id.pk
        serializer = PatientVisitMainsLiveFilterSerializer(data=data)
        if serializer.is_valid():
            visit_id = serializer.save()  # still required if model requires user
            data = {
                "branch": request.user.branch.id,
                "visit_id": visit_id.pk,
                "uhid": visit_id.uhid.pk,
                "hospital_name": hospital_name,
                "hospital_address": hospital_address,
                "triage_date": visit_date,
            }
            print("==data=", data)
            serializer = TriageSerializer(data=data)
            if serializer.is_valid():
                serializer.save()

                return Response(serializer.data, status=status.HTTP_201_CREATED)
            print("==serializer.errors=", serializer.errors)
            return Response(serializer.errors, status=status.HTTP_400_BAD_REQUEST)
        return Response(serializer.errors, status=status.HTTP_400_BAD_REQUEST)


class PatientVisitMainsLiveRetrieveUpdateDeleteView(APIView):
    permission_classes = [IsAuthenticated]

    def get_object(self, pk):
        try:
            return PatientVisitMainsLive.objects.get(pk=pk)
        except PatientVisitMainsLive.DoesNotExist:
            return None

    def get(self, request, pk):
        record = self.get_object(pk)
        if record:
            serializer = PatientVisitMainsLiveSerializer(record)
            return Response(serializer.data)
        return Response(status=status.HTTP_404_NOT_FOUND)

    def put(self, request, pk):
        record = self.get_object(pk)
        if record:
            serializer = PatientVisitMainsLiveSerializer(
                record, data=request.data, partial=True
            )
            if serializer.is_valid():
                serializer.save()
                return Response(serializer.data)
            return Response(serializer.errors, status=status.HTTP_400_BAD_REQUEST)
        return Response(status=status.HTTP_404_NOT_FOUND)

    def delete(self, request, pk):
        record = self.get_object(pk)
        if record:
            record.delete()
            return Response(status=status.HTTP_204_NO_CONTENT)
        return Response(status=status.HTTP_404_NOT_FOUND)


# class TriageListCreateView(APIView):
#     permission_classes = [IsAuthenticated]

#     def get(self, request):
#         records = Triage.objects.all()
#         serializer = TriageViewSerializer(records, many=True)
#         return Response(serializer.data)

#     def post(self, request):
#         serializer = TriageSerializer(data=request.data)
#         if serializer.is_valid():
#             serializer.save(user=request.user)  # still required if model requires user
#             return Response(serializer.data, status=status.HTTP_201_CREATED)
#         return Response(serializer.errors, status=status.HTTP_400_BAD_REQUEST)


def get_or_create_service(branch, service_name, amount, user):
    """
    Check if service already exists in ServiceChargeMasterLive
    by service_service name. If not, create a new one.
    """
    # First check ServiceMasterLive (main service name table)
    service_master, _ = ServiceMasterLive.objects.get_or_create(
        service_name=service_name,
        defaults={"code": generate_random_id("SM"), "created_by": user},
    )

    # Now check ServiceChargeMasterLive
    service_charge = ServiceChargeMasterLive.objects.filter(
        branch_id=branch, service_service=service_master, inactive=False, ipd_opd="OPD"
    ).last()

    if not service_charge:
        service_charge = ServiceChargeMasterLive.objects.create(
            code=generate_random_id("SCM"),
            branch_id=branch,
            service_service=service_master,
            service_charge=amount,
            applicable_date=timezone.now().date(),
            ipd_opd="OPD",
            desc=service_name,
            created_by=user,
        )
    return service_charge


class TriageListCreateView(APIView):
    permission_classes = [IsAuthenticated]

    def get(self, request):
        records = Triage.objects.all()
        serializer = TriageSerializer(records, many=True)
        return Response(serializer.data)

    def post(self, request):
        branch = request.user.branch.id
        uhid = request.data.get("uhid")
        doctor = request.data.get("doctor")

        if not uhid or not branch:
            return Response(
                {"error": "uhid and branch are required"},
                status=status.HTTP_400_BAD_REQUEST,
            )

        # 1. Create Visit
        visit = PatientVisitMainsLive.objects.create(
            code=generate_random_id("ABC"),
            uhid_id=uhid,
            doctor_id=doctor,
            branch_id=branch,
            visit_id=generate_random_id("VI"),
            clinical_department_id=None,  # required field
            created_by=request.user,
        )

        # 2. Create Triage
        triage_data = request.data.copy()
        triage_data["visit_id"] = visit.code
        triage_data["triage_id"] = generate_random_id("TRI")
        triage_data["branch"] = branch
        triage_data["uhid"] = uhid

        triage_serializer = TriageSerializer(data=triage_data)
        if not triage_serializer.is_valid():
            return Response(
                triage_serializer.errors, status=status.HTTP_400_BAD_REQUEST
            )
        triage = triage_serializer.save()

        # 3. Doctor fees
        doctor_obj = DoctorTableLive.objects.filter(code=doctor).last()
        doctor_fees = doctor_obj.doctor_fee if doctor_obj else 0
        doctor_name = doctor_obj.doctor_name if doctor_obj else "Doctor"

        # Base triage charge
        triage_charge = 100

        # 4. Create Main Bill
        bill = OpdBillingMainLive.objects.create(
            code=generate_random_id("BL"),
            bill_no=generate_random_id("BL"),
            uhid_id=uhid,
            branch_id=branch,
            visit_no_id=visit.code,
            service_charge=0,
            quantity=0,
            payable_amount=0,
            net_amount=0,
            outstanding_amount=0,
            payment_status="pending",
            created_by=request.user,
        )

        # --- Helper function to get or create service ---
        def get_or_create_service(service_name, amount):
            service_master, _ = ServiceMasterLive.objects.get_or_create(
                service_name=service_name,
                defaults={
                    "code": generate_random_id("SM"),
                    "service_category": None,
                    "service_sub_category": None,
                    "service_department": None,
                    "service_sub_department": None,
                    "service_title": service_name,
                    "service_short_name": service_name[:10],
                    "ipd": False,
                    "opd": True,
                    "nursing_charges": False,
                    "consent": False,
                    "inactive": False,
                    "unit": 1,
                    "due_not_allowed": False,
                    "is_procedure": False,
                    "editable_serv_charge": True,
                    "tally_ledger": False,
                    "preventing_health_check_up": False,
                    "discount": False,
                    "outsource": False,
                    "emergency": False,
                },
            )
            service_charge = ServiceChargeMasterLive.objects.filter(
                branch_id=branch,
                service_service=service_master,
                ipd_opd="OPD",
                inactive=False,
            ).last()
            if not service_charge:
                service_charge = ServiceChargeMasterLive.objects.create(
                    code=generate_random_id("SCM"),
                    branch_id=branch,
                    service_service=service_master,
                    service_charge=amount,
                    applicable_date=timezone.now().date(),
                    ipd_opd="OPD",
                    desc=service_name,
                    location=LocationMasterLive.objects.filter(branch=branch).first(),
                )
            return service_charge

        # 5. Add Doctor Fees Sub Bill with doctor name
        if doctor_fees > 0:
            doctor_service_name = f"{doctor_name} Fees"
            doctor_service = get_or_create_service(doctor_service_name, doctor_fees)
            OpdBillingSubLive.objects.create(
                code=generate_random_id("BS"),
                branch_id=branch,
                bill_no=bill,
                service_name=doctor_service,
                service_charge=doctor_fees,
                quantity=1,
                discount=0,
                payable_amount=doctor_fees,
                net_amount=doctor_fees,
                paid_amount=0,
                outstanding_amount=doctor_fees,
                created_by=request.user,
            )

        # 6. Add Triage Charge Sub Bill
        triage_service = get_or_create_service("Triage Charges", triage_charge)
        OpdBillingSubLive.objects.create(
            code=generate_random_id("BS"),
            branch_id=branch,
            bill_no=bill,
            service_name=triage_service,
            service_charge=triage_charge,
            quantity=1,
            discount=0,
            payable_amount=triage_charge,
            net_amount=triage_charge,
            paid_amount=0,
            outstanding_amount=triage_charge,
            created_by=request.user,
        )

        # 7. Update Main Bill totals
        totals = OpdBillingSubLive.objects.filter(bill_no=bill).aggregate(
            total_service=models.Sum("service_charge"),
            total_discount=models.Sum("discount"),
            total_net=models.Sum("net_amount"),
        )
        bill.service_charge = totals["total_service"] or 0
        bill.discount = totals["total_discount"] or 0
        bill.net_amount = totals["total_net"] or 0
        bill.outstanding_amount = bill.net_amount
        bill.payable_amount = bill.net_amount
        bill.quantity = OpdBillingSubLive.objects.filter(bill_no=bill).count()
        bill.save()

        bill_serializer = OpdBillingSerializer(bill)

        return Response(
            {
                "visit": PatientVisitMainsLiveSerializer(visit).data,
                "triage": triage_serializer.data,
                "bill": bill_serializer.data,
            },
            status=status.HTTP_201_CREATED,
        )


class TriageRetrieveUpdateDeleteView(APIView):
    permission_classes = [IsAuthenticated]

    def get_object(self, pk):
        try:
            return Triage.objects.get(pk=pk)
        except Triage.DoesNotExist:
            return None

    def get(self, request, pk):
        record = self.get_object(pk)
        if record:
            serializer = TriageSerializer(record)
            return Response(serializer.data)
        return Response(status=status.HTTP_404_NOT_FOUND)

    def put(self, request, pk):
        record = self.get_object(pk)
        print("===request.data===", request.data)
        data = request.data.copy()
        data["payment_status"] = "Data Filled"
        if record:
            serializer = TriageSerializer(record, data=data, partial=True)
            if serializer.is_valid():
                data = serializer.save()
                # change=PatientVisitMainsLive.objects.get(pk=data.visit_id)
                # change.visit_status='assigned'
                # change.save()
                return Response(serializer.data)
            return Response(serializer.errors, status=status.HTTP_400_BAD_REQUEST)
        return Response(status=status.HTTP_404_NOT_FOUND)

    def delete(self, request, pk):
        record = self.get_object(pk)
        if record:
            record.delete()
            return Response(status=status.HTTP_204_NO_CONTENT)
        return Response(status=status.HTTP_404_NOT_FOUND)


class VisitTypeMasterLiveListView(APIView):

    permission_classes = [IsAuthenticated]

    def get(self, request):
        queryset = VisitTypeMasterLive.objects.all()
        serializer = VisitTypeMasterLiveSerializer(queryset, many=True)
        return Response(serializer.data)


class TriageRetrieveUpdateView(APIView):
    permission_classes = [IsAuthenticated]

    def get_object(self, pk):
        try:
            return Triage.objects.get(pk=pk)
        except Triage.DoesNotExist:
            return None

    def get(self, request, pk):
        record = self.get_object(pk)
        if record:
            print("===record==", record)
            print("===record==", record.visit_id)
            print("===record==", record.visit_id.code)
            visit_id = PatientVisitMainsLive.objects.get(pk=record.visit_id.code)
            print("===visit_id==", visit_id)
            visit_id.payment_status = "paid"
            visit_id.save()
            record.payment_status = "paid"
            record.save()
            return Response(status=status.HTTP_200_OK)
        return Response(status=status.HTTP_404_NOT_FOUND)


# triage updated code mani

# mani
# class TriageCreateAPIView(APIView):
#     permission_classes = [IsAuthenticated]

#     def post(self, request):
#         print('===TriageCreateAPIView===',request.data)
#         print('===request.user.branch.id',request.user.branch.id)
#         print('===request.user.branch.id',request.user)
#         uhid_value = request.data.get('uhid')
#         if uhid_value:
#             try:
#                 request.data['uhid'] = PatientsRegistrationsAllInOneLive.objects.filter(code=uhid_value).last()
#             except PatientsRegistrationsAllInOneLive.DoesNotExist:
#                 return Response({"uhid": "Invalid UHID"}, status=400)
#         serializer = TriageCreateSerializer(data=request.data)
#         if serializer.is_valid():
#             triage = serializer.save(
#                 created_by=request.user,
#                 approval_status='pending',
#                 branch_id=request.user.branch.id,
#                 triage_id=generate_random_id("TRI")
#             )
#             return Response({
#                 "triage": {
#                     "triage_id": triage.triage_id,
#                     "status": triage.approval_status,
#                     "token_no": triage.token_no
#                 }
#             }, status=status.HTTP_201_CREATED)
#         else:
#             return Response(serializer.errors, status=status.HTTP_400_BAD_REQUEST)


class TriageCreateAPIView(APIView):
    permission_classes = [IsAuthenticated]

    def post(self, request):
        serializer = TriageCreateSerializer(data=request.data)
        if serializer.is_valid():
            triage = serializer.save(
                created_by=request.user,
                approval_status="pending",
                # branch_id=request.user.branch.id,
                triage_id=generate_random_id("TRI"),
            )
            return Response(
                {
                    "triage": {
                        "triage_id": triage.triage_id,
                        "status": triage.approval_status,
                        "token_no": triage.token_no,
                    }
                },
                status=status.HTTP_201_CREATED,
            )
        else:
            return Response(serializer.errors, status=status.HTTP_400_BAD_REQUEST)


from rest_framework import generics


class TriageListAPIView(generics.ListAPIView):
    # authentication_classes = [JWTAuthentication]
    permission_classes = [IsAuthenticated]

    serializer_class = TriageSerializer1

    def get_queryset(self):
        branch=self.request.user.branch
        # Return only pending triage records
        return Triage.objects.filter(approval_status="pending",branch=branch).order_by(
            "-triage_date", "-id"
        )


class TriageDashboardAPIView(APIView):
    
    def get(self, request):
        # Stats
        total_completed = Triage.objects.filter(approval_status="approved").count()
        pending_approval = Triage.objects.filter(approval_status="pending").count()
        critical_cases = Triage.objects.filter(
            gcs_score__lte=8
        ).count()

        # Bar Chart
        triage_chart = {
            "labels": ["Completed", "Pending Approval", "In Progress", "Not Started"],
            "data": [
                total_completed,
                pending_approval,
                Triage.objects.filter(payment_status="assigned").count(),
                Triage.objects.filter(payment_status="pending").count()
            ]
        }

        # Pie chart
        priority_chart = {
            "labels": ["Critical", "High", "Medium", "Low"],
            "data": [
                Triage.objects.filter(gcs_score__lte=4).count(),
                Triage.objects.filter(gcs_score__range=(5, 8)).count(),
                Triage.objects.filter(gcs_score__range=(9, 12)).count(),
                Triage.objects.filter(gcs_score__gte=13).count()
            ]
        }

        # Recent activities
        recent_data = []
        triages = Triage.objects.order_by("-id")[:5]

        for t in triages:
            recent_data.append({
                "name": str(t.uhid) if t.uhid else "Unknown",
                "symptom": t.symptoms,
                "priority": "Critical" if t.gcs_score and t.gcs_score < 8 else "Normal",
                "time": str(t.screening_time),
            })

        return Response({
            "stats": {
                "completed": total_completed,
                "pending": pending_approval,
                "critical": critical_cases
            },
            "triage_chart": triage_chart,
            "priority_chart": priority_chart,
            "activities": recent_data
        })




# working
# class TriageApproveAPIView(APIView):
#     permission_classes = [IsAuthenticated]

#     def post(self, request, triage_id):
#         triage = get_object_or_404(Triage, triage_id=triage_id)
#         if triage.approval_status != 'pending':
#             return Response({"error": "Already approved/rejected"}, status=400)
#         doctor_id = request.data.get('doctor_id')
#         triage.approval_status = 'approved'
#         triage.triage_type = request.data.get('triage_type')  # OP / IP / ER
#         triage_fee = request.data.get('triage_fee', 0)
#         if triage.triage_type == 'er':
#             triage.triage_fee = triage_fee or 0
#             triage.is_fee_applicable = True

#         triage.approved_by = request.user
#         triage.save()

#         # Visit create
#         visit = PatientVisitMainsLive.objects.create(
#             uhid=triage.uhid,
#             doctor_id=doctor_id,
#             branch_id=triage.branch,
#             visit_id=generate_random_id("VI"),
#             created_by=request.user
#         )
#         triage.visit_id = visit
#         triage.save()

#         # Billing create if fee applicable
#         if triage.is_fee_applicable and triage.triage_fee > 0:
#             bill = OpdBillingMainLive.objects.create(
#                 uhid=triage.uhid,
#                 branch=triage.branch,
#                 visit_no_id=visit.visit_id,
#                 payment_status='pending',
#                 created_by=request.user
#             )
#             OpdBillingSubLive.objects.create(
#                 bill_no=bill,
#                 branch=triage.branch,
#                 service_name=f"Triage ({triage.triage_type.upper()})",
#                 service_charge=triage.triage_fee,
#                 quantity=1,
#                 net_amount=triage.triage_fee,
#                 created_by=request.user
#             )
#             bill.service_charge = triage.triage_fee
#             bill.net_amount = triage.triage_fee
#             bill.outstanding_amount = triage.triage_fee
#             bill.payable_amount = triage.triage_fee
#             bill.save()
#             triage.bill_id = bill.id
#             triage.save()

#         return Response({
#             "triage": TriageSerializer(triage).data,
#             "visit_id": visit.visit_id
#         })

# class TriageApproveAPIView(APIView):
#     permission_classes = [IsAuthenticated]

#     def post(self, request, pk):
#         branch=request.user.branch.id
#         triage = get_object_or_404(Triage, pk=pk)
#         if triage.approval_status != 'pending':
#             return Response({"error": "Already approved/rejected"}, status=400)

#         doctor_id = request.data.get('doctor_id')
#         triage_type = request.data.get('triage_type')
#         triage_fee = float(request.data.get('triage_fee', 0))

#         # Update triage
#         triage.approval_status = 'approved'
#         triage.triage_type = triage_type
#         if triage_type == 'er' and triage_fee > 0:
#             triage.triage_fee = triage_fee
#             triage.is_fee_applicable = True
#         triage.approved_by = request.user
#         triage.save()

#         # Create Patient Visit
#         visit = PatientVisitMainsLive.objects.create(
#             code=generate_random_id("ABC"),
#             uhid_id=triage.uhid,
#             doctor_id=doctor_id,
#             branch_id=branch,
#             visit_id=generate_random_id("VI"),
#             created_by=request.user
#         )
#         triage.visit_id = visit
#         triage.save()

#         # Create OPD Billing if any fees
#         bill = None
#         if triage.is_fee_applicable or (doctor_id and DoctorTableLive.objects.filter(code=doctor_id).exists()):
#             bill = OpdBillingMainLive.objects.create(
#                 code=generate_random_id("BL")
#                 uhid=triage.uhid,
#                 branch_id=branch,
#                 visit_no_id=visit.visit_id,
#                 payment_status='pending',
#                 created_by=request.user,
#             )

#         total_amount = 0

#         # 1️⃣ Triage Fee Service
#         if triage.is_fee_applicable and triage.triage_fee > 0:
#             # Ensure Triage Service exists
#             triage_service, created = ServiceMasterLive.objects.get_or_create(
#                 service_title=f"Triage ({triage.triage_type.upper()})",
#                 defaults={
#                     'code': f"TRIAGE-{triage.triage_type.upper()}",
#                     'branch': branch,
#                     'charges': triage.triage_fee,
#                     'opd': True,
#                     'ipd': False,
#                     'is_procedure': False,
#                 }
#             )
#             # Add to billing
#             OpdBillingSubLive.objects.create(
#                 bill_no=bill,
#                 branch_id=branch,
#                 service_name=triage_service,
#                 service_charge=triage.triage_fee,
#                 quantity=1,
#                 net_amount=triage.triage_fee,
#                 created_by=request.user
#             )
#             total_amount += triage.triage_fee

#         # 2️⃣ Doctor Fee Service
#         if doctor_id:
#             doctor = DoctorTableLive.objects.get(code=doctor_id)
#             if doctor.doctor_fee and doctor.doctor_fee > 0:
#                 # Ensure Doctor Service exists
#                 doctor_service, created = ServiceMasterLive.objects.get_or_create(
#                     service_title=f"Doctor Fee ({doctor.doctor_name})",
#                     defaults={
#                         'code': f"DOCTOR-{doctor.code}",
#                         'branch': branch,
#                         'charges': doctor.doctor_fee,
#                         'opd': True,
#                         'ipd': False,
#                         'is_procedure': True,
#                     }
#                 )
#                 # Add to billing
#                 OpdBillingSubLive.objects.create(
#                     bill_no=bill,
#                     branch_id=branch,
#                     service_name=doctor_service,
#                     service_charge=doctor.doctor_fee,
#                     quantity=1,
#                     net_amount=doctor.doctor_fee,
#                     created_by=request.user
#                 )
#                 total_amount += doctor.doctor_fee

#         # Update Billing totals
#         if bill:
#             bill.service_charge = total_amount
#             bill.net_amount = total_amount
#             bill.outstanding_amount = total_amount
#             bill.payable_amount = total_amount
#             bill.save()
#             triage.bill_id = bill.id
#             triage.save()

#         return Response({
#             "triage": TriageSerializer(triage).data,
#             "visit_id": visit.visit_id,
#             "bill_id": bill.id if bill else None
#         })

from django.db.models import Sum


class TriageApproveAPIView(APIView):
    permission_classes = [IsAuthenticated]

    def get_object(self, code):
        try:
            return PatientVisitMainsLive.objects.filter(uhid=code).first()
        except PatientVisitMainsLive.DoesNotExist:
            return None

    def get(self, request, pk):
        record = self.get_object(pk)
        if record:
            print("the record us ", record)
            if record.visit_status == "open":
                print("Visit already open")
                serializer = PatientVisitMainsLiveSerializer(record)
                return Response(serializer.data)
        return Response(status=status.HTTP_404_NOT_FOUND)

    def post(self, request, pk):
        try:
            print("===== Triage Approval Start =====", pk)

            # ---- BRANCH FROM USER ----
            branch = request.user.branch.id
            print("User Branch:", branch)

            # ---- GET TRIAGE ----
            triage = get_object_or_404(Triage, pk=pk)
            print("Triage fetched:", triage.id, "Status:", triage.approval_status)
            code = triage.uhid.code
            record = self.get_object(code)

            # If there is already an open visit, return OLD ONE and exit
            if record:
                print("Existing visit record: ", record)
                if record.visit_status == "open":
                    print("Visit already open - returning existing visit")
                    serializer = PatientVisitMainsLiveSerializer(record)
                    return Response(serializer.data)

            if triage.approval_status != "pending":
                print("Triage already processed")
                return Response({"error": "Already approved/rejected"}, status=400)

            # ---- READ FIELDS FROM REQUEST (NO TRIAGE TYPE / FEE NOW) ----
            doctor_id = request.data.get("doctor_id")
            visit_type = request.data.get("visit_type")
            clinical_department = request.data.get("clinical_department")
            insurance = request.data.get("insurance")
            billing_group = request.data.get("billing_group")  # drives tariff/service

            print("===== REQUEST DATA =====")
            print("Doctor ID:", doctor_id)
            print("Visit Type:", visit_type)
            print("Clinical Department:", clinical_department)
            print("Insurance:", insurance)
            print("Billing Group:", billing_group)
            print("UHID:", triage.uhid.code)

            # ---- BASIC VALIDATION ----
            if not doctor_id:
                return Response({"error": "Doctor is required"}, status=400)

            if not visit_type or not clinical_department or not billing_group:
                return Response(
                    {
                        "error": "Visit Type, Clinical Department and Billing Group are required"
                    },
                    status=400,
                )

            # ---- DOCTOR OBJECT (optional) ----
            doctor_obj = None
            if doctor_id:
                doctor_obj = DoctorTableLive.objects.filter(code=doctor_id).first()
                print("Doctor Object:", doctor_obj)

            # =====================================================
            #   EVERYTHING BELOW IS ALL-OR-NOTHING (ATOMIC)
            # =====================================================
            with transaction.atomic():

                # =====================================================
                #        CREATE PATIENT VISIT USING SERIALIZER
                # =====================================================
                visit_data = {
                    "uhid": triage.uhid.code,  # serializer expects uhid
                    "doctor": doctor_id,  # doctor code
                    "visit_type": visit_type,  # visit type code
                    "clinical_department": clinical_department,  # department code
                    "insurance_name": insurance,  # insurance code (optional)
                    "billing_group": billing_group,  # billing group code
                }

                # Auto-generate code & visit_id & branch
                visit_data["code"] = generate_random_id("VIC")
                visit_data["visit_id"] = generate_random_id("VID")
                visit_data["branch"] = branch

                print("Visit payload to serializer:", visit_data)

                visit_serializer = PatientVisitMainsLiveFilterSerializer(
                    data=visit_data
                )
                if visit_serializer.is_valid():
                    visit = visit_serializer.save(created_by=request.user)
                    print("Patient Visit created:", visit.code)
                else:
                    print("VISIT CREATION ERRORS:", visit_serializer.errors)
                    # rollback happens automatically because of transaction.atomic
                    return Response(
                        {"error": visit_serializer.errors},
                        status=status.HTTP_400_BAD_REQUEST,
                    )

                # =====================================================
                #  BILLING GROUP -> TARIFF_NAME -> SERVICECHARGE
                #  SAVE ONLY INTO OPD TEMP BILL TABLE
                # =====================================================

                # 1️⃣ Get Billing Group → Tariff link
                billing_group_link = (
                    BillingGroupTariffLinkLive.objects.filter(
                        billing_group_name=billing_group
                    )
                    .select_related("tariff")
                    .first()
                )

                if not billing_group_link:
                    return Response(
                        {"error": "Invalid billing group or tariff not mapped"},
                        status=400,
                    )

                # 2️⃣ Get tariff from FK `tariff_name`
                tariff_obj = billing_group_link.tariff
                if not tariff_obj:
                    return Response(
                        {"error": "No tariff found for selected billing group"},
                        status=400,
                    )

                print("Tariff fetched:", tariff_obj)

                # 3️⃣ Get ServiceChargeMaster for this tariff_name
                # service_charge = ServiceChargeMasterLive.objects.filter(
                #     tariff_name=tariff_obj,
                #     service_service__service_sub_department="triage",
                # ).select_related("service_service").first()

                service_name_qs = ServiceMasterLive.objects.filter(
                    service_sub_department__service_sub_department="Triage"
                )

                print("Service Name QS:", service_name_qs)
                print("Service Name QS:", service_name_qs.first().code)
                print("Looking for ServiceCharge with Tariff:", tariff_obj)

                service_charge = ServiceChargeMasterLive.objects.filter(
                    tariff_name=tariff_obj,
                    service_service__code=service_name_qs.first().code,
                )
                print("Service Charge QS:", service_charge)

                service_charge_obj = service_charge.first()
                if not service_charge:
                    return Response(
                        {
                            "error": "No service mapped in service charge for this tariff"
                        },
                        status=400,
                    )

                service = service_charge_obj.service_service  # For info / display
                amount = service_charge_obj.service_charge  # numeric amount

                print("Service Found:", service)
                print("Amount:", amount)

                # 4️⃣ Create TEMP BILLING ROW (OpdBillingTemperLive)
                temp_bill = OpdBillingTemperLive.objects.create(
                    code=generate_random_id("TMP"),
                    branch_id=branch,
                    uhid=triage.uhid,
                    visit_no=visit,
                    temp_bill_no=None,  # or generate if needed
                    service_name=service_charge_obj,  # FK -> ServiceChargeMasterLive
                    service_charge=amount,
                    quantity=1,
                    discount=0,
                    net_ammount=amount,
                    total_amount=amount,
                    receive_amount=0,
                    created_by=request.user,
                )
                print("Temp billing row created:", temp_bill.code)

                # =====================================================
                #   NOW APPROVE TRIAGE & LINK VISIT (ONLY AFTER TEMP OK)
                # =====================================================
                triage.approval_status = "approved"
                triage.approved_by = request.user
                triage.visit_id = visit
                triage.save()
                print("Triage updated, apaproved and linked to Visit:", visit.code)

            # If we reach here, transaction committed successfully
            print("===== Triage Approval Completed (TEMP BILL ONLY) =====")
            return Response(
                {
                    "triage": TriageSerializer(triage).data,
                    "visit": PatientVisitMainsLiveSerializer(visit).data,
                    "temp_bill": {
                        "code": temp_bill.code,
                        "service": str(service),
                        "amount": amount,
                    },
                },
                status=status.HTTP_201_CREATED,
            )

        except Exception as e:
            import traceback

            print("===== ERROR =====")
            print(traceback.format_exc())
            return Response({"error": str(e)}, status=500)


# class TriageVisitUpdateView(APIView):
#     permission_classes = [IsAuthenticated]

#     def get_object(self, pk):
#         try:
#             return Triage.objects.get(pk=pk)
#         except Triage.DoesNotExist:
#             return None

#     def put(self, request, pk):
#         data=request.data.copy()

#         record = self.get_object(pk)
#         if record:
#             visit_id=PatientVisitMainsLive.objects.get(pk=record.visit_id.code)
#             visit_id.doctor_id = data.get('doctor_code')
#             visit_id.description = data.get('description')
#             visit_id.save()
#             record.payment_status = 'assigned'
#             record.save()
#             return Response(status=status.HTTP_200_OK)
#         return Response(status=status.HTTP_404_NOT_FOUND)


class TriageVisitUpdateView(APIView):
    # permission_classes = [IsAuthenticated]

    def get_object(self, pk):
        try:
            return Triage.objects.get(pk=pk)
        except Triage.DoesNotExist:
            return None

    def put(self, request, pk):
        try:
            data = request.data.copy()
            record = self.get_object(pk)

            if not record:
                return Response(status=status.HTTP_404_NOT_FOUND)

            visit_id = PatientVisitMainsLive.objects.get(pk=record.visit_id.code)
            visit_id.doctor_id = data.get("doctor_code")
            visit_id.description = data.get("description")
            visit_id.save()

            # ✅ Get doctor email from your doctor table
            doctor_code = data.get("doctor_code")
            print("===doctor_code==", doctor_code)
            doctor = DoctorTableLive.objects.get(code=doctor_code)
            doctor_email = doctor.doctor_email_address

            # ✅ Create Google Meet
            summary = f"Consultation with Dr. {doctor.doctor_name}"
            description = visit_id.description or ""
            start_time = datetime.now() + timedelta(minutes=5)
            end_time = start_time + timedelta(minutes=30)
            print("===start_time==", start_time)
            print("===end_time==", end_time)
            print("===doctor_email==", doctor_email)
            print("===summary==", summary)
            print("===description==", description)
            # Ensure start_time and end_time are timezone-aware
            try:
                meet_link = create_google_meet_event(summary, description)
                print("===meet_link==", meet_link)
            except Exception as e:
                print("❌ Error creating Google Meet:", str(e))
                return Response(
                    {"error": f"Could not create Meet: {str(e)}"},
                    status=status.HTTP_500_INTERNAL_SERVER_ERROR,
                )

            # ✅ Save Meet link
            record.meet_link = meet_link
            record.payment_status = "assigned"
            record.save()

            return Response({"meet_link": meet_link}, status=status.HTTP_200_OK)
        except Exception as e:
            print("❌ Error in TriageVisitUpdateView:", str(e))
            return Response(
                {"error": str(e)}, status=status.HTTP_500_INTERNAL_SERVER_ERROR
            )


from master.models import *
from django.db import transaction

# old good code
# class OpdBillingTempAPIView(APIView):
#     """
#     OPD Billing TEMP:
#     - GET:  list temp rows for visit
#     - POST: create / update temp rows for given services (NO bulk deactivation)
#     """

#     def get(self, request):
#         if not request.user.is_authenticated:
#             return Response({"status": False, "message": "User not authenticated"}, status=401)

#         visit_id = request.query_params.get("visit_id")
#         if not visit_id:
#             return Response({"status": False, "message": "visit_id is required"}, status=400)

#         qs = OpdBillingTemperLive.objects.filter(
#             visit_no__visit_id=visit_id,
#             is_deactivate=False,
#             branch=request.user.branch
#         )

#         services = []
#         for obj in qs:
#             s = obj.service_name          # ServiceChargeMasterLive
#             sm = s.service_service        # ServiceMasterLive

#             services.append({
#                 "temp_code": obj.code,
#                 "service_id": s.code,
#                 "service_name": getattr(sm, "service_name", str(sm)),
#                 "service_code": getattr(sm, "code", ""),
#                 "charge": obj.service_charge,
#                 "tariff_name": getattr(getattr(s, "tariff_name", None), "name", ""),
#                 "tariff_id": getattr(getattr(s, "tariff_name", None), "code", ""),
#                 "ipd_opd": getattr(s, "ipd_opd", ""),
#                 "insurance_claim_type": "percentage",
#                 "insurance_claim_value": getattr(s, "insurance_claimable_percent", 0) or 0,
#                 "quantity": obj.quantity,
#                 "discount": obj.discount,
#                 "order_id": obj.order_id,
#                 "requisition_id": obj.requisition_id,
#             })

#         return Response({
#             "status": True,
#             "visit_id": visit_id,
#             "services": services,
#         }, status=200)

#     def post(self, request):
#         if not request.user.is_authenticated:
#             return Response({"status": False, "message": "User not authenticated"}, status=401)

#         try:
#             with transaction.atomic():
#                 billing_data = request.data
#                 visit_id = billing_data.get('visit_id')
#                 services = billing_data.get('services', [])

#                 if not visit_id:
#                     return Response({"status": False, "message": "visit_id is required"}, status=400)

#                 branch = get_object_or_404(Branch, id=request.user.branch.id)
#                 visit = get_object_or_404(PatientVisitMainsLive, visit_id=visit_id)
#                 uhid = visit.uhid

#                 billling = BillingGroupTariffLinkLive.objects.filter(
#                     billing_group_name=visit.billing_group
#                 ).last()
#                 print("billling", billling)

#                 temp_bill_no = billing_data.get("temp_bill_no") or generate_random_id("TBL")


#                 created_or_updated = []

#                 for service in services:
#                     temp_code = service.get('temp_code')     # may be null for new items
#                     service_code = service.get('service_code')
#                     qty = int(service.get('quantity', 1))
#                     charge = float(service.get('charge', 0))
#                     discount = float(service.get('discount', 0.0))

#                     total_amount = charge * qty
#                     net_amount = total_amount - discount

#                     temp_obj = None
#                     service_obj = None

#                     # 1️⃣ temp_code
#                     if temp_code:
#                         try:
#                             temp_obj = OpdBillingTemperLive.objects.get(
#                                 code=temp_code,
#                                 visit_no=visit,
#                                 branch=branch,
#                                 is_deactivate=False
#                             )
#                             service_obj = temp_obj.service_name

#                             temp_obj.service_charge = charge
#                             temp_obj.quantity = qty
#                             temp_obj.discount = discount
#                             temp_obj.total_amount = total_amount
#                             temp_obj.net_ammount = net_amount
#                             temp_obj.save(update_fields=[
#                                 "service_charge", "quantity", "discount",
#                                 "total_amount", "net_ammount", "updated_at"
#                             ])
#                         except OpdBillingTemperLive.DoesNotExist:
#                             temp_obj = None

#                     # 2️⃣ temp_code
#                     if temp_obj is None:
#                         service_obj = get_object_or_404(
#                             ServiceChargeMasterLive,
#                             service_service__code=service_code,
#                             tariff_name=billling.tariff
#                         )
#                         print("service_obj", service_obj)

#                         is_test = ServiceTestLive.objects.filter(
#                             test_name=service_obj.service_service,
#                             is_deactivate=False
#                         ).exists()

#                         order_id = generate_random_id("ORD") if is_test else None
#                         requisition_id = generate_random_id("REQ") if is_test else None

#                         temp_obj = OpdBillingTemperLive.objects.create(
#                             code=generate_random_id("OPT"),
#                             branch=branch,
#                             uhid=uhid,
#                             visit_no=visit,
#                             temp_bill_no=temp_bill_no,
#                             service_name=service_obj,
#                             service_charge=charge,
#                             quantity=qty,
#                             discount=discount,
#                             net_ammount=net_amount,
#                             total_amount=total_amount,
#                             receive_amount=0.0,
#                             bill_status="Open",
#                             order_id=order_id,
#                             requisition_id=requisition_id,
#                             created_by=request.user,
#                         )

#                     sm = service_obj.service_service

#                     created_or_updated.append({
#                         "temp_code": temp_obj.code,
#                         "service_id": service_obj.code,
#                         "service_name": sm.service_name,
#                         "service_code": sm.code,
#                         "charge": temp_obj.service_charge,
#                         "quantity": temp_obj.quantity,
#                         "discount": temp_obj.discount,
#                         "net_amount": temp_obj.net_ammount,
#                         "total_amount": temp_obj.total_amount,
#                         "order_id": temp_obj.order_id,
#                         "requisition_id": temp_obj.requisition_id,
#                     })

#                 return Response({
#                     "status": True,
#                     "message": "Temp billing saved successfully",
#                     "temp_bill_no": temp_bill_no,
#                     "services": created_or_updated
#                 }, status=status.HTTP_200_OK)

#         except Exception as e:
#             print("❌ Error in OpdBillingTempAPIView POST:", str(e))
#             return Response({"status": False, "message": str(e)}, status=status.HTTP_400_BAD_REQUEST)


class OpdBillingTempAPIView(APIView):
    """
    OPD Billing TEMP:
    - GET:  list temp rows for visit
    - POST: create / update temp rows for given services
            One temp_bill_no per visit:
              * If visit already has temp rows -> reuse same temp_bill_no
              * If no temp rows for visit -> create new temp_bill_no
    """

    def get(self, request):
        if not request.user.is_authenticated:
            return Response(
                {"status": False, "message": "User not authenticated"}, status=401
            )

        visit_id = request.query_params.get("visit_id")
        if not visit_id:
            return Response(
                {"status": False, "message": "visit_id is required"}, status=400
            )

        qs = OpdBillingTemperLive.objects.filter(
            visit_no__visit_id=visit_id, is_deactivate=False, branch=request.user.branch
        ).select_related("service_name__service_service", "service_name__tariff_name")

        services = []
        temp_bill_no = None

        for obj in qs:
            s = obj.service_name  # ServiceChargeMasterLive
            sm = s.service_service  # ServiceMasterLive

            if temp_bill_no is None:
                temp_bill_no = obj.temp_bill_no

            services.append(
                {
                    "temp_code": obj.code,
                    "service_id": s.code,
                    "service_name": getattr(sm, "service_name", str(sm)),
                    "service_code": getattr(sm, "code", ""),
                    "charge": obj.service_charge,
                    "tariff_name": getattr(getattr(s, "tariff_name", None), "name", ""),
                    "tariff_id": getattr(getattr(s, "tariff_name", None), "code", ""),
                    "ipd_opd": getattr(s, "ipd_opd", ""),
                    "insurance_claim_type": "percentage",
                    "insurance_claim_value": getattr(
                        s, "insurance_claimable_percent", 0
                    )
                    or 0,
                    "quantity": obj.quantity,
                    "discount": obj.discount,
                    "order_id": obj.order_id,
                    "requisition_id": obj.requisition_id,
                }
            )

        return Response(
            {
                "status": True,
                "visit_id": visit_id,
                "temp_bill_no": temp_bill_no,
                "services": services,
            },
            status=200,
        )

    def post(self, request):
        if not request.user.is_authenticated:
            return Response(
                {"status": False, "message": "User not authenticated"}, status=401
            )

        try:
            with transaction.atomic():
                billing_data = request.data
                visit_id = billing_data.get("visit_id")
                services = billing_data.get("services", [])

                if not visit_id:
                    return Response(
                        {"status": False, "message": "visit_id is required"}, status=400
                    )

                branch = get_object_or_404(Branch, id=request.user.branch.id)
                visit = get_object_or_404(PatientVisitMainsLive, visit_id=visit_id)
                uhid = visit.uhid

                # Billing group → tariff resolve
                billling = BillingGroupTariffLinkLive.objects.filter(
                    billing_group_name=visit.billing_group
                ).last()
                print("billling", billling)

                # 🔴 IMPORTANT:
                # One temp_bill_no per visit:
                # Check if there is already any temp row for this visit+branch
                existing_temp = (
                    OpdBillingTemperLive.objects.filter(
                        visit_no=visit, branch=branch, is_deactivate=False
                    )
                    .order_by("created_at")
                    .first()
                )

                if existing_temp and existing_temp.temp_bill_no:
                    temp_bill_no = existing_temp.temp_bill_no
                else:
                    # No existing temp rows → create a new bill no
                    temp_bill_no = generate_random_id("TBL")

                created_or_updated = []

                for service in services:
                    temp_code = service.get("temp_code")  # may be null for new items
                    service_code = service.get("service_code")
                    qty = int(service.get("quantity", 1))
                    charge = float(service.get("charge", 0))
                    discount = float(service.get("discount", 0.0))

                    total_amount = charge * qty
                    net_amount = total_amount - discount

                    temp_obj = None
                    service_obj = None

                    # 1️⃣ Update existing temp row if temp_code present
                    if temp_code:
                        try:
                            temp_obj = OpdBillingTemperLive.objects.get(
                                code=temp_code,
                                visit_no=visit,
                                branch=branch,
                                is_deactivate=False,
                            )
                            service_obj = temp_obj.service_name

                            temp_obj.service_charge = charge
                            temp_obj.quantity = qty
                            temp_obj.discount = discount
                            temp_obj.total_amount = total_amount
                            temp_obj.net_ammount = net_amount
                            temp_obj.save(
                                update_fields=[
                                    "service_charge",
                                    "quantity",
                                    "discount",
                                    "total_amount",
                                    "net_ammount",
                                    "updated_at",
                                ]
                            )
                        except OpdBillingTemperLive.DoesNotExist:
                            temp_obj = None  # fall back to create below

                    # 2️⃣ No temp_code (new row) → create under same temp_bill_no
                    if temp_obj is None:
                        service_obj = get_object_or_404(
                            ServiceChargeMasterLive,
                            service_service__code=service_code,
                            tariff_name=billling.tariff,
                        )
                        print("service_obj", service_obj)

                        is_test = ServiceTestLive.objects.filter(
                            test_name=service_obj.service_service, is_deactivate=False
                        ).exists()

                        order_id = generate_random_id("ORD") if is_test else None
                        requisition_id = generate_random_id("REQ") if is_test else None

                        temp_obj = OpdBillingTemperLive.objects.create(
                            code=generate_random_id("OPT"),
                            branch=branch,
                            uhid=uhid,
                            visit_no=visit,
                            temp_bill_no=temp_bill_no,
                            service_name=service_obj,
                            service_charge=charge,
                            quantity=qty,
                            discount=discount,
                            net_ammount=net_amount,
                            total_amount=total_amount,
                            receive_amount=0.0,
                            bill_status="Open",
                            order_id=order_id,
                            requisition_id=requisition_id,
                            created_by=request.user,
                        )

                    sm = service_obj.service_service

                    created_or_updated.append(
                        {
                            "temp_code": temp_obj.code,
                            "service_id": service_obj.code,
                            "service_name": sm.service_name,
                            "service_code": sm.code,
                            "charge": temp_obj.service_charge,
                            "quantity": temp_obj.quantity,
                            "discount": temp_obj.discount,
                            "net_amount": temp_obj.net_ammount,
                            "total_amount": temp_obj.total_amount,
                            "order_id": temp_obj.order_id,
                            "requisition_id": temp_obj.requisition_id,
                        }
                    )

                return Response(
                    {
                        "status": True,
                        "message": "Temp billing saved successfully",
                        "temp_bill_no": temp_bill_no,
                        "services": created_or_updated,
                    },
                    status=status.HTTP_200_OK,
                )

        except Exception as e:
            print("❌ Error in OpdBillingTempAPIView POST:", str(e))
            return Response(
                {"status": False, "message": str(e)}, status=status.HTTP_400_BAD_REQUEST
            )


class OpdBillingTempDetailAPIView(APIView):
    """
    DELETE: single OpdBillingTemperLive row (hard delete from table)
    """

    def delete(self, request, code):
        if not request.user.is_authenticated:
            return Response(
                {"status": False, "message": "User not authenticated"},
                status=status.HTTP_401_UNAUTHORIZED,
            )

        qs = OpdBillingTemperLive.objects.filter(
            code=code,
            branch=request.user.branch,
        )

        if not qs.exists():

            return Response(
                {"status": True, "message": "Already deleted or not found"},
                status=status.HTTP_200_OK,
            )

        # 🔥 Hard delete from DB
        qs.delete()

        return Response(
            {
                "status": True,
                "message": "Temp service deleted (hard delete)",
                "code": code,
            },
            status=status.HTTP_200_OK,
        )


def del_maa(request):
    a = OpdBillingTemperLive.objects.all().delete()
    return HttpResponse("done")


class GetTriageByVisit(APIView):
    def get(self, request, visit_id):
        try:
            # Visit இருக்கும் என check
            try:
                visit = PatientVisitMainsLive.objects.filter(code=visit_id).last()
            except PatientVisitMainsLive.DoesNotExist:
                return Response(
                    {"status": False, "message": "Invalid visit ID"},
                    status=status.HTTP_404_NOT_FOUND,
                )

            triage = Triage.objects.filter(visit_id=visit).first()

            if not triage:
                return Response(
                    {"status": False, "message": "No triage data found for this visit"},
                    status=status.HTTP_200_OK,
                )

            # Response data
            data = {
                "triage_id": triage.triage_id,
                "triage_date": triage.triage_date,
                "token_no": triage.token_no,
                "systolic_bp": triage.systolic_bp,
                "diastolic_bp": triage.diastolic_bp,
                "heart_rate": triage.heart_rate,
                "respiratory_rate": triage.respiratory_rate,
                "temperature": triage.temperature,
                "spo2": triage.spo2,
                "weight": triage.weight,
                "height": triage.height,
                "bmi": triage.bmi,
                "blood_sugar": triage.blood_sugar,
                "urine_output": triage.urine_output,
                "gcs_score": triage.gcs_score,
                "avpu_scale": triage.avpu_scale,
                "payment_status": triage.payment_status,
                "comments": triage.comments,
                "symptoms": triage.symptoms,
                "approval_status": triage.approval_status,
                "meet_link": triage.meet_link,
                "triage_type": triage.triage_type,
                "triage_fee": triage.triage_fee,
            }

            return Response(
                {"status": True, "message": "Triage data found", "data": data},
                status=status.HTTP_200_OK,
            )

        except Exception as e:
            return Response(
                {"status": False, "message": str(e)},
                status=status.HTTP_500_INTERNAL_SERVER_ERROR,
            )
