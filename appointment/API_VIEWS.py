from datetime import date, timedelta
from django.db.models import Count
from django.utils.timezone import now


def get_percentage_change(current, previous):
    if previous == 0:
        return 100 if current > 0 else 0
    return round(((current - previous) / previous) * 100, 2)


from rest_framework.views import APIView
from rest_framework.response import Response
from django.db.models import Count
from datetime import timedelta
from .models import BookedAppointmentsLive
from registration.models import PatientsRegistrationsAllInOneLive


class DashboardSummaryAPIView(APIView):
    def get(self, request):
        branch = request.user.branch
        today = now().date()
        first_day_current_month = today.replace(day=1)
        first_day_last_month = (first_day_current_month - timedelta(days=1)).replace(
            day=1
        )
        last_day_last_month = first_day_current_month - timedelta(days=1)

        # Offline Patients (appointments this month)
        offline_current = BookedAppointmentsLive.objects.filter(
            patient_status="offline",
            patient_appointment_date__gte=first_day_current_month,
            patient_appointment_date__lte=today,
            is_deactivate=False,
            branch=branch,
        ).count()

        offline_previous = BookedAppointmentsLive.objects.filter(
            patient_status="offline",
            patient_appointment_date__gte=first_day_last_month,
            patient_appointment_date__lte=last_day_last_month,
            is_deactivate=False,
            branch=branch,
        ).count()

        offline_change = get_percentage_change(offline_current, offline_previous)

        # Online Patients
        online_current = BookedAppointmentsLive.objects.filter(
            patient_status="online",
            patient_appointment_date__gte=first_day_current_month,
            patient_appointment_date__lte=today,
            is_deactivate=False,
            branch=branch,
        ).count()

        online_previous = BookedAppointmentsLive.objects.filter(
            patient_status="online",
            patient_appointment_date__gte=first_day_last_month,
            patient_appointment_date__lte=last_day_last_month,
            is_deactivate=False,
            branch=branch,
        ).count()

        online_change = get_percentage_change(online_current, online_previous)

        # Total Appointments
        appointments_current = BookedAppointmentsLive.objects.filter(
            patient_appointment_date__gte=first_day_current_month,
            patient_appointment_date__lte=today,
            is_deactivate=False,
            branch=branch,
        ).count()

        appointments_previous = BookedAppointmentsLive.objects.filter(
            patient_appointment_date__gte=first_day_last_month,
            patient_appointment_date__lte=last_day_last_month,
            is_deactivate=False,
            branch=branch,
        ).count()

        appointments_change = get_percentage_change(
            appointments_current, appointments_previous
        )

        # Total Patients (all time – not just appointments)
        patients_current = PatientsRegistrationsAllInOneLive.objects.filter(
            is_deactivate=False, branch=branch
        ).count()
        patients_previous = PatientsRegistrationsAllInOneLive.objects.filter(
            created_at__lt=first_day_current_month, is_deactivate=False, branch=branch
        ).count()

        patients_change = get_percentage_change(patients_current, patients_previous)
        all_list = BookedAppointmentsLive.objects.filter(
            is_deactivate=False, branch=branch
        ).values()
        data = {
            "all_appointments": list(all_list),
            "offline_patients": {
                "count": offline_current,
                "change_percent": (
                    f"+{offline_change}%"
                    if offline_change >= 0
                    else f"{offline_change}%"
                ),
            },
            "online_patients": {
                "count": online_current,
                "change_percent": (
                    f"+{online_change}%" if online_change >= 0 else f"{online_change}%"
                ),
            },
            "total_appointments": {
                "count": appointments_current,
                "change_percent": (
                    f"+{appointments_change}%"
                    if appointments_change >= 0
                    else f"{appointments_change}%"
                ),
            },
            "total_patients": {
                "count": patients_current,
                "change_percent": (
                    f"+{patients_change}%"
                    if patients_change >= 0
                    else f"{patients_change}%"
                ),
            },
        }
        return Response(data)


from master.models import *


from rest_framework.decorators import api_view
from rest_framework.response import Response
from django.db.models import Count
from datetime import date, timedelta


@api_view(["GET"])
def doctor_dashboard_api(request):
    branch = request.user.branch
    today = date.today()
    yesterday = today - timedelta(days=1)
    week_start = today - timedelta(days=today.weekday())  # Monday
    week_end = week_start + timedelta(days=6)
    month_start = today.replace(day=1)

    # Total doctors
    total_doctors = DoctorTableLive.objects.filter(
        is_deactivate=False, branch=branch
    ).count()
    last_month_doctors = DoctorTableLive.objects.filter(
        created_at__month=(today.month - 1 if today.month > 1 else 12),
        created_at__year=(today.year if today.month > 1 else today.year - 1),
        is_deactivate=False,
    ).count()
    doctor_increase_percent = round(
        (
            ((total_doctors - last_month_doctors) / last_month_doctors * 100)
            if last_month_doctors
            else 0
        ),
        2,
    )

    # Today's appointments
    todays_appointments = BookedAppointmentsLive.objects.filter(
        patient_appointment_date=today, is_deactivate=False, branch=branch
    ).count()
    yesterdays_appointments = BookedAppointmentsLive.objects.filter(
        patient_appointment_date=yesterday, is_deactivate=False, branch=branch
    ).count()
    yesterday_diff = todays_appointments - yesterdays_appointments

    # Weekly appointments
    weekly_appointments = BookedAppointmentsLive.objects.filter(
        patient_appointment_date__range=[week_start, week_end],
        is_deactivate=False,
        branch=branch,
    ).count()
    last_week_start = week_start - timedelta(days=7)
    last_week_end = week_end - timedelta(days=7)
    last_week_appointments = BookedAppointmentsLive.objects.filter(
        patient_appointment_date__range=[last_week_start, last_week_end],
        is_deactivate=False,
        branch=branch,
    ).count()
    weekly_change_percent = round(
        (
            (
                (weekly_appointments - last_week_appointments)
                / last_week_appointments
                * 100
            )
            if last_week_appointments
            else 0
        ),
        2,
    )

    # Monthly appointments
    last_month_start = (month_start - timedelta(days=1)).replace(day=1)
    last_month_end = month_start - timedelta(days=1)
    monthly_appointments = BookedAppointmentsLive.objects.filter(
        patient_appointment_date__gte=month_start, is_deactivate=False
    ).count()
    last_month_appointments = BookedAppointmentsLive.objects.filter(
        patient_appointment_date__range=[last_month_start, last_month_end],
        is_deactivate=False,
        branch=branch,
    ).count()
    monthly_change_percent = round(
        (
            (
                (monthly_appointments - last_month_appointments)
                / last_month_appointments
                * 100
            )
            if last_month_appointments
            else 0
        ),
        2,
    )

    # Department distribution
    department_distribution = (
        ClinicalDepartmentLive.objects.filter(is_deactivate=False, branch=branch)
        .annotate(total_doctors=Count("doctortablelive_doctor_department"))
        .values("clinical_department", "total_doctors")
    )

    # All appointments (simplified)
    all_appointments = BookedAppointmentsLive.objects.filter(
        is_deactivate=False, branch=branch
    ).values(
        "code",
        "first_name",
        "middle_name",
        "last_name",
        "patient_gender",
        "patient_appointment_date",
        "patient_age",
        "patient_mobile_number",
        "patient_email_id",
        "payment_type",
        "patient_status",
        "patient_schedule_date_and_time",
        "doctor_name_id",
    )

    response_data = {
        "total_doctors": total_doctors,
        "doctor_increase_percent": doctor_increase_percent,  # float
        "todays_appointments": todays_appointments,
        "yesterday_diff": yesterday_diff,
        "weekly_appointments": weekly_appointments,
        "weekly_change_percent": weekly_change_percent,  # float
        "monthly_appointments": monthly_appointments,
        "monthly_change_percent": monthly_change_percent,  # float
        "department_distribution": list(department_distribution),
        "all_appointments": list(all_appointments),
    }

    return Response(response_data)


@api_view(["GET"])
def top_doctors_by_appointments(request):
    # Count only successful (active) appointments
    doctor_stats = (
        BookedAppointmentsLive.objects.filter(
            is_deactivate=False,
        )  # successful only (adjust if offline also needed)
        .values("doctor_name")  # doctor foreign key
        .annotate(total_appointments=Count("code"))
        .order_by("-total_appointments")[:5]
    )

    # Prepare response with doctor details
    data = []
    for stat in doctor_stats:
        doctor = DoctorTableLive.objects.get(code=stat["doctor_name"])
        data.append(
            {
                "Doctor_ID": doctor.code,
                "Doctor_Name": doctor.doctor_name,
                "Department": doctor.doctor_department,
                "Specialization": (
                    doctor.cleanical_department.clinical_department
                    if doctor.cleanical_department
                    else None
                ),
                "Contact": doctor.doctor_phone_no,
                "Status": "Active" if not doctor.is_deactivate else "Inactive",
                "Total_Appointments": stat["total_appointments"],
            }
        )

    return Response(data)
