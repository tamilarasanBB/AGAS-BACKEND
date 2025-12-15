# HealNile360-BE/Bbhimsv2_backend/utils.py
from django.apps import apps
from django.db import transaction
from django.utils import timezone


def save_audit(
    request=None, *, action, model_name, object_id, description=None, user=None
):
    """
    Generic function to save an audit log anywhere in your code.
    Usage:
        save_audit(
            request=request,
            action="CREATE",
            model_name="PatientsRegistrationsAllInOneLive",
            object_id=patient_instance.code,
            description=f"New patient created with UHID {patient_instance.uhid}",
            user=request.user
        )
    """
    try:
        AuditLog = apps.get_model(
            "mainapp", "AuditLog"
        )  # <- use your actual app label here

        # Determine actor
        actor = user or (request.user if request and hasattr(request, "user") else None)
        print("audit log calling--->")
        branch = getattr(request.user, "branch", None) if request else None

        # IP address
        ip_address = None
        if request:
            x_forwarded_for = request.META.get("HTTP_X_FORWARDED_FOR")
            ip_address = (
                x_forwarded_for.split(",")[0].strip()
                if x_forwarded_for
                else request.META.get("REMOTE_ADDR")
            )

        # Build audit data
        audit_data = {
            "branch": branch,
            "user": actor,
            "action": action,
            "model_name": model_name,
            "object_id": str(object_id),
            "description": description,
            "ip_address": ip_address,
            "created_by": actor,
            "updated_by": actor,
        }

        # Save after transaction commit
        def _create_audit():
            AuditLog.objects.create(**audit_data)

        transaction.on_commit(_create_audit)

    except Exception as e:
        # Just log the error; don't break main flow
        print(f"❌ Audit creation failed: {e}")
