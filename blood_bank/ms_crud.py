from django.core.exceptions import ValidationError
from django.apps import apps
from .models import *
from .serializers import *
from mainapp.middleware import get_current_request
from mainapp.scripts import *
from mainapp.serializers import *
from django.contrib.auth.hashers import make_password
from mainapp.ms_crud import *
from datetime import datetime

APP_NAME = __name__.split(".")[0]


# add foreign key import model.


def create_bloodcomponentsdayschoices(days_choices, blood_group_description):
    """
    Creates a BloodComponentsDaysChoices instance with the provided data.
        Args:
        days_choices, blood_group_description: Keyword arguments for BloodComponentsDaysChoices fields.

    Returns:
        dict: Success or error message.
        APP_NAME = __name__.split('.')[0]

    """
    try:
        request = get_current_request()
        if not request.user.is_authenticated:
            return error("Login required")

        branch_id = request.user.branch.id

        data = {
            "days_choices": days_choices,
            "blood_group_description": blood_group_description,
        }
        data["code"] = generate_random_id("ABC")

        data["branch"] = branch_id
        data_create = data.copy()
        data_create["code"] = generate_random_id("ABC")
        data_create["temp_record_type"] = "create"
        # Initialize the serializer with the data
        serializer_temp = BloodComponentsDaysChoicesTempSerializer(data=data_create)
        serializer_live = BloodComponentsDaysChoicesLiveSerializer(data=data)

        # Validate and save the serializer data
        if serializer_live.is_valid() and serializer_temp.is_valid():
            temp_instance = serializer_temp.save()
            type = temp_instance.temp_record_type

            model_name = "BloodComponentsDaysChoices"
            record_id = temp_instance.pk
            # Call auditing and authorization functions if needed
            is_audit = model_audit(request, APP_NAME, model_name, record_id)
            is_authorization = self_authorization(
                request, APP_NAME, model_name, record_id, type
            )

            user_ids_resp = get_next_user_from_work_flow(
                request, model_name, temp_instance=record_id, type=type
            )
            if user_ids_resp is None:
                return success(f"Successfully created {temp_instance} Temp ")

        else:
            errors = {
                "temp_errors": serializer_temp.errors,
                "live_errors": serializer_live.errors,
            }
            return error(f"Error: {errors}")
    except ValidationError as e:
        return error(f"Validation Error: {e}")
    except Exception as e:
        return error(f"An error occurred: {e}")


def update_bloodcomponentsdayschoices_temp(
    code, type, days_choices=None, blood_group_description=None
):
    """
    Updates a BloodComponentsDaysChoices instance with the provided data.

    Args:
        bloodcomponentsdayschoices_id (int): ID of the BloodComponentsDaysChoices to update.
        days_choices=None, blood_group_description=None: Keyword arguments for BloodComponentsDaysChoices fields to update.

    Returns:
        dict: Success or error message.
    """
    try:
        # Get the current request
        request = get_current_request()

        # Check if the user is authenticated
        if not request.user.is_authenticated:
            return error("Login required")

        branch_id = request.user.branch.id

        if is_have_permission(request, APP_NAME, "BloodComponentsDaysChoices", code):

            existing_instance = BloodComponentsDaysChoicesTemp.objects.filter(
                code=code
            ).first()

            if existing_instance:
                data = {
                    "days_choices": days_choices,
                    "blood_group_description": blood_group_description,
                }
                data["code"] = code

                data["branch"] = branch_id
                data["temp_record_type"] = type
                # Initialize the serializer with the data
                serializer_temp = BloodComponentsDaysChoicesTempSerializer(
                    existing_instance, data=data
                )

                # Validate and save the serializer data
                if serializer_temp.is_valid():
                    temp_instance = serializer_temp.save()
                    type = temp_instance.temp_record_type

                    model_name = "BloodComponentsDaysChoices"
                    record_id = temp_instance.pk
                    # Call auditing and authorization functions if needed
                    is_audit = model_audit(request, APP_NAME, model_name, record_id)
                    # Call auditing and authorization functions if needed
                    is_authorization = self_authorization(
                        request, APP_NAME, model_name, record_id, type
                    )

                    user_ids_resp = get_next_user_from_work_flow(
                        request, model_name, temp_instance=record_id, type=type
                    )

                    return success(f"Successfully updated {temp_instance} Temp ")

                else:
                    errors = {"temp_errors": serializer_temp.errors}
                    return error(f"Error: {errors}")
            else:
                data = {
                    "days_choices": days_choices,
                    "blood_group_description": blood_group_description,
                }
                data["code"] = code

                data["branch"] = branch_id
                data["temp_record_type"] = type
                # Initialize the serializer with the data
                serializer_temp = BloodComponentsDaysChoicesTempSerializer(data=data)

                # Validate and save the serializer data
                if serializer_temp.is_valid():
                    temp_instance = serializer_temp.save()
                    type = temp_instance.temp_record_type

                    model_name = "BloodComponentsDaysChoices"
                    record_id = temp_instance.pk
                    # Call auditing and authorization functions if needed
                    is_audit = model_audit(request, APP_NAME, model_name, record_id)
                    # Call auditing and authorization functions if needed
                    is_authorization = self_authorization(
                        request, APP_NAME, model_name, record_id, type
                    )

                    user_ids_resp = get_next_user_from_work_flow(
                        request, model_name, temp_instance=record_id, type=type
                    )

                    return success(f"Successfully updated {temp_instance} Temp ")

                else:
                    errors = {"temp_errors": serializer_temp.errors}
                    return error(f"Error: {errors}")
                # return error('No instance found with the provided code to update')

        else:
            return error("you have no permission to update the record")

    except BloodComponentsDaysChoicesTemp.DoesNotExist:
        return error("Instance does not exist")
    except ValidationError as e:
        return error(f"Validation Error: {e}")
    except Exception as e:
        return error(f"An error occurred: {e}")


def view_bloodcomponentsdayschoices(bloodcomponentsdayschoices_id=None):
    """
    Retrieves and serializes a BloodComponentsDaysChoices instance by its ID or all instances if ID is None.

    Args:
        BloodComponentsDaysChoices_id (int, optional): ID of the BloodComponentsDaysChoices to retrieve.

    Returns:
        dict: A success response with the serialized data if found,
              or an error response if an exception occurs.
    """

    try:
        request = get_current_request()
        if not request.user.is_authenticated:
            return error("Login required")

        branch_id = request.user.branch.id

        if bloodcomponentsdayschoices_id is not None:
            record = BloodComponentsDaysChoicesTemp.objects.get(
                pk=bloodcomponentsdayschoices_id, branch_id=branch_id
            )
            serializer = BloodComponentsDaysChoicesTempSerializer(record).data
        else:
            obj = BloodComponentsDaysChoicesLive.objects.filter(
                is_deactivate=False, branch_id=branch_id
            )
            mapping = WorkflowMapping.objects.filter(
                branch_id=branch_id,
                table_name__model_name__exact="BloodComponentsDaysChoices",
            )
            work_flow = WorkflowMappingSerializer(mapping, many=True).data
            obj_pa = get_temp_record(
                request, APP_NAME, "BloodComponentsDaysChoices"
            ).filter(~Q(temp_status="unauthorized_sent"))
            obj_wait_auth = get_record_for_authorize(
                str(request.user.pk),
                str(request.user.branch.pk),
                "BloodComponentsDaysChoices",
            )
            live_data = BloodComponentsDaysChoicesLiveSerializer(obj, many=True).data
            temp_data = BloodComponentsDaysChoicesTempSerializer(obj_pa, many=True).data
            auth_request = AuthorizeRequestSerializer(obj_wait_auth, many=True).data
            serializer = {
                "obj": live_data,
                "obj_pa": temp_data,
                "auth_request": auth_request,
                "work_flow": work_flow,
            }
        return success(serializer)

    except Exception as e:
        return error(f"An error occurred: {e}")


def view_bloodcomponentsdayschoices_single(code):
    """
    Retrieves and serializes a NoSeriesLinesA instance by its ID or all instances if ID is None.

    Args:
        NoSeriesLinesA_id (int, optional): ID of the NoSeriesLinesA to retrieve.

    Returns:
        dict: A success response with the serialized data if found,
              or an error response if an exception occurs.
    """

    try:
        request = get_current_request()
        if not request.user.is_authenticated:
            return error("Login required")

        branch_id = request.user.branch.id

        record = BloodComponentsDaysChoicesLive.objects.get(
            pk=code, branch_id=branch_id
        )
        serializer = BloodComponentsDaysChoicesLiveSerializer(record).data

        return success(serializer)

    except Exception as e:
        return error(f"An error occurred: {e}")


def pa_bloodcomponentsdayschoices(bloodcomponentsdayschoices_id, model_name):
    """
    Retrieves and serializes a NoSeriesLinesA instance by its ID or all instances if ID is None.

    Args:
        NoSeriesLinesA_id (int, optional): ID of the NoSeriesLinesA to retrieve.

    Returns:
        dict: A success response with the serialized data if found,
              or an error response if an exception occurs.
    """

    try:
        request = get_current_request()
        if not request.user.is_authenticated:
            return error("Login required")

        branch_id = request.user.branch.id

        record = BloodComponentsDaysChoicesTemp.objects.get(
            pk=bloodcomponentsdayschoices_id, branch_id=branch_id
        )
        serializer = BloodComponentsDaysChoicesTempSerializer(record).data

        type = record.temp_record_type
        get_table_name = ModelRegistration.objects.filter(
            model_name=model_name, branch_id=branch_id
        ).first()
        serializers = ModelRegistrationSerializer(get_table_name).data

        workflow_mapping = WorkflowMapping.objects.get(
            table_name=get_table_name, workflow_type=type, branch_id=branch_id
        )
        serializers_data = WorkflowMappingSerializer(workflow_mapping).data

        data = {
            "bloodcomponentsdayschoices": serializer,
            "table_data": serializers,
            "workflow_data": serializers_data,
        }
        return success(data)

    except Exception as e:
        return error(f"An error occurred: {e}")


def delete_bloodcomponentsdayschoices(bloodcomponentsdayschoices_id, model_name):
    """
    Deletes a BloodComponentsDaysChoices instance with the given ID.

    Args:
        bloodcomponentsdayschoices_id (int): ID of the BloodComponentsDaysChoices to delete.

    Returns:
        dict: A success response if deletion is successful,
              or an error response if an exception occurs.
    """

    try:
        request = get_current_request()
        if not request.user.is_authenticated:
            return error("Login required")

        branch_id = request.user.branch.id

        if is_have_permission(
            request,
            APP_NAME,
            "BloodComponentsDaysChoices",
            bloodcomponentsdayschoices_id,
        ):
            type = "delete"

            is_authorization = self_authorization_for_delete(
                request, APP_NAME, model_name, bloodcomponentsdayschoices_id, type
            )
            user_ids_resp = get_next_user_from_work_flow(
                request,
                model_name,
                temp_instance=bloodcomponentsdayschoices_id,
                type=type,
            )

            sent_auth = WorkflowMapping.objects.get(
                table_name__model_name__iexact=model_name,
                workflow_type=type,
                branch_id=branch_id,
            )

            record = BloodComponentsDaysChoicesLive.objects.get(
                pk=bloodcomponentsdayschoices_id, branch_id=branch_id
            )
            serializer = BloodComponentsDaysChoicesLiveSerializer(record).data

            get_table_name = ModelRegistration.objects.get(
                model_name=model_name, branch_id=branch_id
            )
            serializers = ModelRegistrationSerializer(get_table_name).data

            workflow_mapping = WorkflowMapping.objects.get(
                table_name=get_table_name, workflow_type=type, branch_id=branch_id
            )
            serializers_data = WorkflowMappingSerializer(workflow_mapping).data

            if (
                user_ids_resp is not None
                and sent_auth.send_to_authorized == "False"
                and sent_auth.same_user_authorized == "False"
            ):

                obj = delete_record(
                    request,
                    APP_NAME,
                    "BloodComponentsDaysChoices",
                    bloodcomponentsdayschoices_id,
                )
                return success("Successfully deleted")

            else:
                data = {
                    "BloodComponentsDaysChoices": serializer,
                    "table_data": serializers,
                    "workflow_data": serializers_data,
                }
                return success(data)
        else:
            return error("you have no permission to delete the record")

    except BloodComponentsDaysChoicesLive.DoesNotExist:
        return error("Instance does not exist")
    except Exception as e:
        return error(f"An error occurred: {e}")


def view_bloodcomponentsdayschoices_tempdata(bloodcomponentsdayschoices_id):

    try:
        request = get_current_request()
        if not request.user.is_authenticated:
            return error("Login required")

        branch_id = request.user.branch.id

        record = BloodComponentsDaysChoicesTemp.objects.get(
            code=bloodcomponentsdayschoices_id, branch_id=branch_id
        )
        serializer = BloodComponentsDaysChoicesTempSerializer(record).data

        return success(serializer)

    except Exception as e:
        return error(f"An error occurred: {e}")


def view_bloodcomponentsdayschoices_live(bloodcomponentsdayschoices_id):

    try:
        request = get_current_request()
        if not request.user.is_authenticated:
            return error("Login required")

        branch_id = request.user.branch.id

        record = BloodComponentsDaysChoicesLive.objects.get(
            code=bloodcomponentsdayschoices_id, branch_id=branch_id
        )
        serializer = BloodComponentsDaysChoicesLiveSerializer(record).data

        return success(serializer)

    except Exception as e:
        return error(f"An error occurred: {e}")


def authorize_request_data_BloodComponentsDaysChoices(table_name, approval_user_id, pk):

    try:
        request = get_current_request()
        if not request.user.is_authenticated:
            return error("Login required")

        branch_id = request.user.branch.id

        get_instance = BloodComponentsDaysChoicesTemp.objects.get(
            pk=pk, branch_id=branch_id
        )
        work_flow_type = get_instance.temp_record_type
        req = authorize_request(
            request, table_name, pk, request.user.pk, approval_user_id, work_flow_type
        )
        if req:
            get_instance.temp_status = "unauthorized_sent"
            get_instance.save()

        return success(req)

    except BloodComponentsDaysChoicesTemp.DoesNotExist:
        return error("Instance does not exist")
    except Exception as e:
        return error(f"An error occurred: {e}")


def authorize_request_data_delete_BloodComponentsDaysChoices(
    table_name, approval_user_id, pk
):

    try:
        request = get_current_request()
        if not request.user.is_authenticated:
            return error("Login required")

        branch_id = request.user.branch.id

        get_instance = BloodComponentsDaysChoicesLive.objects.get(
            pk=pk, branch_id=branch_id
        )

        req = authorize_request(
            request, table_name, pk, request.user.pk, approval_user_id, type="delete"
        )
        if req:
            get_instance.temp_status = "unauthorized_sent"
            get_instance.save()
        return success(req)

    except BloodComponentsDaysChoicesTemp.DoesNotExist:
        return error("Instance does not exist")
    except Exception as e:
        return error(f"An error occurred: {e}")


# add foreign key import model.


def create_donortypemaster(donor_type, donor_type_description):
    """
    Creates a DonorTypeMaster instance with the provided data.
        Args:
        donor_type, donor_type_description: Keyword arguments for DonorTypeMaster fields.

    Returns:
        dict: Success or error message.
        APP_NAME = __name__.split('.')[0]

    """
    try:
        request = get_current_request()
        if not request.user.is_authenticated:
            return error("Login required")

        branch_id = request.user.branch.id

        data = {
            "donor_type": donor_type,
            "donor_type_description": donor_type_description,
        }
        data["code"] = generate_random_id("ABC")

        data["branch"] = branch_id
        data_create = data.copy()
        data_create["code"] = generate_random_id("ABC")
        data_create["temp_record_type"] = "create"
        # Initialize the serializer with the data
        serializer_temp = DonorTypeMasterTempSerializer(data=data_create)
        serializer_live = DonorTypeMasterLiveSerializer(data=data)

        # Validate and save the serializer data
        if serializer_live.is_valid() and serializer_temp.is_valid():
            temp_instance = serializer_temp.save()
            type = temp_instance.temp_record_type

            model_name = "DonorTypeMaster"
            record_id = temp_instance.pk
            # Call auditing and authorization functions if needed
            is_audit = model_audit(request, APP_NAME, model_name, record_id)
            is_authorization = self_authorization(
                request, APP_NAME, model_name, record_id, type
            )

            user_ids_resp = get_next_user_from_work_flow(
                request, model_name, temp_instance=record_id, type=type
            )
            if user_ids_resp is None:
                return success(f"Successfully created {temp_instance} Temp ")

        else:
            errors = {
                "temp_errors": serializer_temp.errors,
                "live_errors": serializer_live.errors,
            }
            return error(f"Error: {errors}")
    except ValidationError as e:
        return error(f"Validation Error: {e}")
    except Exception as e:
        return error(f"An error occurred: {e}")


def update_donortypemaster_temp(
    code, type, donor_type=None, donor_type_description=None
):
    """
    Updates a DonorTypeMaster instance with the provided data.

    Args:
        donortypemaster_id (int): ID of the DonorTypeMaster to update.
        donor_type=None, donor_type_description=None: Keyword arguments for DonorTypeMaster fields to update.

    Returns:
        dict: Success or error message.
    """
    try:
        # Get the current request
        request = get_current_request()

        # Check if the user is authenticated
        if not request.user.is_authenticated:
            return error("Login required")

        branch_id = request.user.branch.id

        if is_have_permission(request, APP_NAME, "DonorTypeMaster", code):

            existing_instance = DonorTypeMasterTemp.objects.filter(code=code).first()

            if existing_instance:
                data = {
                    "donor_type": donor_type,
                    "donor_type_description": donor_type_description,
                }
                data["code"] = code

                data["branch"] = branch_id
                data["temp_record_type"] = type
                # Initialize the serializer with the data
                serializer_temp = DonorTypeMasterTempSerializer(
                    existing_instance, data=data
                )

                # Validate and save the serializer data
                if serializer_temp.is_valid():
                    temp_instance = serializer_temp.save()
                    type = temp_instance.temp_record_type

                    model_name = "DonorTypeMaster"
                    record_id = temp_instance.pk
                    # Call auditing and authorization functions if needed
                    is_audit = model_audit(request, APP_NAME, model_name, record_id)
                    # Call auditing and authorization functions if needed
                    is_authorization = self_authorization(
                        request, APP_NAME, model_name, record_id, type
                    )

                    user_ids_resp = get_next_user_from_work_flow(
                        request, model_name, temp_instance=record_id, type=type
                    )

                    return success(f"Successfully updated {temp_instance} Temp ")

                else:
                    errors = {"temp_errors": serializer_temp.errors}
                    return error(f"Error: {errors}")
            else:
                data = {
                    "donor_type": donor_type,
                    "donor_type_description": donor_type_description,
                }
                data["code"] = code

                data["branch"] = branch_id
                data["temp_record_type"] = type
                # Initialize the serializer with the data
                serializer_temp = DonorTypeMasterTempSerializer(data=data)

                # Validate and save the serializer data
                if serializer_temp.is_valid():
                    temp_instance = serializer_temp.save()
                    type = temp_instance.temp_record_type

                    model_name = "DonorTypeMaster"
                    record_id = temp_instance.pk
                    # Call auditing and authorization functions if needed
                    is_audit = model_audit(request, APP_NAME, model_name, record_id)
                    # Call auditing and authorization functions if needed
                    is_authorization = self_authorization(
                        request, APP_NAME, model_name, record_id, type
                    )

                    user_ids_resp = get_next_user_from_work_flow(
                        request, model_name, temp_instance=record_id, type=type
                    )

                    return success(f"Successfully updated {temp_instance} Temp ")

                else:
                    errors = {"temp_errors": serializer_temp.errors}
                    return error(f"Error: {errors}")
                # return error('No instance found with the provided code to update')

        else:
            return error("you have no permission to update the record")

    except DonorTypeMasterTemp.DoesNotExist:
        return error("Instance does not exist")
    except ValidationError as e:
        return error(f"Validation Error: {e}")
    except Exception as e:
        return error(f"An error occurred: {e}")


def view_donortypemaster(donortypemaster_id=None):
    """
    Retrieves and serializes a DonorTypeMaster instance by its ID or all instances if ID is None.

    Args:
        DonorTypeMaster_id (int, optional): ID of the DonorTypeMaster to retrieve.

    Returns:
        dict: A success response with the serialized data if found,
              or an error response if an exception occurs.
    """

    try:
        request = get_current_request()
        if not request.user.is_authenticated:
            return error("Login required")

        branch_id = request.user.branch.id

        if donortypemaster_id is not None:
            record = DonorTypeMasterTemp.objects.get(
                pk=donortypemaster_id, branch_id=branch_id
            )
            serializer = DonorTypeMasterTempSerializer(record).data
        else:
            obj = DonorTypeMasterLive.objects.filter(
                is_deactivate=False, branch_id=branch_id
            )
            mapping = WorkflowMapping.objects.filter(
                branch_id=branch_id, table_name__model_name__exact="DonorTypeMaster"
            )
            work_flow = WorkflowMappingSerializer(mapping, many=True).data
            obj_pa = get_temp_record(request, APP_NAME, "DonorTypeMaster").filter(
                ~Q(temp_status="unauthorized_sent")
            )
            obj_wait_auth = get_record_for_authorize(
                str(request.user.pk), str(request.user.branch.pk), "DonorTypeMaster"
            )
            live_data = DonorTypeMasterLiveSerializer(obj, many=True).data
            temp_data = DonorTypeMasterTempSerializer(obj_pa, many=True).data
            auth_request = AuthorizeRequestSerializer(obj_wait_auth, many=True).data
            serializer = {
                "obj": live_data,
                "obj_pa": temp_data,
                "auth_request": auth_request,
                "work_flow": work_flow,
            }
        return success(serializer)

    except Exception as e:
        return error(f"An error occurred: {e}")


def view_donortypemaster_single(code):
    """
    Retrieves and serializes a NoSeriesLinesA instance by its ID or all instances if ID is None.

    Args:
        NoSeriesLinesA_id (int, optional): ID of the NoSeriesLinesA to retrieve.

    Returns:
        dict: A success response with the serialized data if found,
              or an error response if an exception occurs.
    """

    try:
        request = get_current_request()
        if not request.user.is_authenticated:
            return error("Login required")

        branch_id = request.user.branch.id

        record = DonorTypeMasterLive.objects.get(pk=code, branch_id=branch_id)
        serializer = DonorTypeMasterLiveSerializer(record).data

        return success(serializer)

    except Exception as e:
        return error(f"An error occurred: {e}")


def pa_donortypemaster(donortypemaster_id, model_name):
    """
    Retrieves and serializes a NoSeriesLinesA instance by its ID or all instances if ID is None.

    Args:
        NoSeriesLinesA_id (int, optional): ID of the NoSeriesLinesA to retrieve.

    Returns:
        dict: A success response with the serialized data if found,
              or an error response if an exception occurs.
    """

    try:
        request = get_current_request()
        if not request.user.is_authenticated:
            return error("Login required")

        branch_id = request.user.branch.id

        record = DonorTypeMasterTemp.objects.get(
            pk=donortypemaster_id, branch_id=branch_id
        )
        serializer = DonorTypeMasterTempSerializer(record).data

        type = record.temp_record_type
        get_table_name = ModelRegistration.objects.filter(
            model_name=model_name, branch_id=branch_id
        ).first()
        serializers = ModelRegistrationSerializer(get_table_name).data

        workflow_mapping = WorkflowMapping.objects.get(
            table_name=get_table_name, workflow_type=type, branch_id=branch_id
        )
        serializers_data = WorkflowMappingSerializer(workflow_mapping).data

        data = {
            "donortypemaster": serializer,
            "table_data": serializers,
            "workflow_data": serializers_data,
        }
        return success(data)

    except Exception as e:
        return error(f"An error occurred: {e}")


def delete_donortypemaster(donortypemaster_id, model_name):
    """
    Deletes a DonorTypeMaster instance with the given ID.

    Args:
        donortypemaster_id (int): ID of the DonorTypeMaster to delete.

    Returns:
        dict: A success response if deletion is successful,
              or an error response if an exception occurs.
    """

    try:
        request = get_current_request()
        if not request.user.is_authenticated:
            return error("Login required")

        branch_id = request.user.branch.id

        if is_have_permission(request, APP_NAME, "DonorTypeMaster", donortypemaster_id):
            type = "delete"

            is_authorization = self_authorization_for_delete(
                request, APP_NAME, model_name, donortypemaster_id, type
            )
            user_ids_resp = get_next_user_from_work_flow(
                request, model_name, temp_instance=donortypemaster_id, type=type
            )

            sent_auth = WorkflowMapping.objects.get(
                table_name__model_name__iexact=model_name,
                workflow_type=type,
                branch_id=branch_id,
            )

            record = DonorTypeMasterLive.objects.get(
                pk=donortypemaster_id, branch_id=branch_id
            )
            serializer = DonorTypeMasterLiveSerializer(record).data

            get_table_name = ModelRegistration.objects.get(
                model_name=model_name, branch_id=branch_id
            )
            serializers = ModelRegistrationSerializer(get_table_name).data

            workflow_mapping = WorkflowMapping.objects.get(
                table_name=get_table_name, workflow_type=type, branch_id=branch_id
            )
            serializers_data = WorkflowMappingSerializer(workflow_mapping).data

            if (
                user_ids_resp is not None
                and sent_auth.send_to_authorized == "False"
                and sent_auth.same_user_authorized == "False"
            ):

                obj = delete_record(
                    request, APP_NAME, "DonorTypeMaster", donortypemaster_id
                )
                return success("Successfully deleted")

            else:
                data = {
                    "DonorTypeMaster": serializer,
                    "table_data": serializers,
                    "workflow_data": serializers_data,
                }
                return success(data)
        else:
            return error("you have no permission to delete the record")

    except DonorTypeMasterLive.DoesNotExist:
        return error("Instance does not exist")
    except Exception as e:
        return error(f"An error occurred: {e}")


def view_donortypemaster_tempdata(donortypemaster_id):

    try:
        request = get_current_request()
        if not request.user.is_authenticated:
            return error("Login required")

        branch_id = request.user.branch.id

        record = DonorTypeMasterTemp.objects.get(
            code=donortypemaster_id, branch_id=branch_id
        )
        serializer = DonorTypeMasterTempSerializer(record).data

        return success(serializer)

    except Exception as e:
        return error(f"An error occurred: {e}")


def view_donortypemaster_live(donortypemaster_id):

    try:
        request = get_current_request()
        if not request.user.is_authenticated:
            return error("Login required")

        branch_id = request.user.branch.id

        record = DonorTypeMasterLive.objects.get(
            code=donortypemaster_id, branch_id=branch_id
        )
        serializer = DonorTypeMasterLiveSerializer(record).data

        return success(serializer)

    except Exception as e:
        return error(f"An error occurred: {e}")


def authorize_request_data_DonorTypeMaster(table_name, approval_user_id, pk):

    try:
        request = get_current_request()
        if not request.user.is_authenticated:
            return error("Login required")

        branch_id = request.user.branch.id

        get_instance = DonorTypeMasterTemp.objects.get(pk=pk, branch_id=branch_id)
        work_flow_type = get_instance.temp_record_type
        req = authorize_request(
            request, table_name, pk, request.user.pk, approval_user_id, work_flow_type
        )
        if req:
            get_instance.temp_status = "unauthorized_sent"
            get_instance.save()

        return success(req)

    except DonorTypeMasterTemp.DoesNotExist:
        return error("Instance does not exist")
    except Exception as e:
        return error(f"An error occurred: {e}")


def authorize_request_data_delete_DonorTypeMaster(table_name, approval_user_id, pk):

    try:
        request = get_current_request()
        if not request.user.is_authenticated:
            return error("Login required")

        branch_id = request.user.branch.id

        get_instance = DonorTypeMasterLive.objects.get(pk=pk, branch_id=branch_id)

        req = authorize_request(
            request, table_name, pk, request.user.pk, approval_user_id, type="delete"
        )
        if req:
            get_instance.temp_status = "unauthorized_sent"
            get_instance.save()
        return success(req)

    except DonorTypeMasterTemp.DoesNotExist:
        return error("Instance does not exist")
    except Exception as e:
        return error(f"An error occurred: {e}")


from master.models import *


def create_bloodcomponent(component_id, blood_group, expiry_date, component_unit):
    """
    Creates a BloodComponent instance with the provided data.
        Args:
        component_id, blood_group, expiry_date, component_unit: Keyword arguments for BloodComponent fields.

    Returns:
        dict: Success or error message.
        APP_NAME = __name__.split('.')[0]

    """
    try:
        request = get_current_request()
        if not request.user.is_authenticated:
            return error("Login required")

        branch_id = request.user.branch.id

        data = {
            "component_id": component_id,
            "blood_group": blood_group,
            "expiry_date": expiry_date,
            "component_unit": component_unit,
        }
        data["code"] = generate_random_id("ABC")

        data["branch"] = branch_id
        data_create = data.copy()
        data_create["code"] = generate_random_id("ABC")
        data_create["temp_record_type"] = "create"
        # Initialize the serializer with the data
        serializer_temp = BloodComponentTempSerializer(data=data_create)
        serializer_live = BloodComponentLiveSerializer(data=data)

        # Validate and save the serializer data
        if serializer_live.is_valid() and serializer_temp.is_valid():
            temp_instance = serializer_temp.save()
            type = temp_instance.temp_record_type

            model_name = "BloodComponent"
            record_id = temp_instance.pk
            # Call auditing and authorization functions if needed
            is_audit = model_audit(request, APP_NAME, model_name, record_id)
            is_authorization = self_authorization(
                request, APP_NAME, model_name, record_id, type
            )

            user_ids_resp = get_next_user_from_work_flow(
                request, model_name, temp_instance=record_id, type=type
            )
            if user_ids_resp is None:
                return success(f"Successfully created {temp_instance} Temp ")

        else:
            errors = {
                "temp_errors": serializer_temp.errors,
                "live_errors": serializer_live.errors,
            }
            return error(f"Error: {errors}")
    except ValidationError as e:
        return error(f"Validation Error: {e}")
    except Exception as e:
        return error(f"An error occurred: {e}")


def update_bloodcomponent_temp(
    code,
    type,
    component_id=None,
    blood_group=None,
    expiry_date=None,
    component_unit=None,
):
    """
    Updates a BloodComponent instance with the provided data.

    Args:
        bloodcomponent_id (int): ID of the BloodComponent to update.
        component_id=None, blood_group=None, expiry_date=None, component_unit=None: Keyword arguments for BloodComponent fields to update.

    Returns:
        dict: Success or error message.
    """
    try:
        # Get the current request
        request = get_current_request()

        # Check if the user is authenticated
        if not request.user.is_authenticated:
            return error("Login required")

        branch_id = request.user.branch.id

        if is_have_permission(request, APP_NAME, "BloodComponent", code):

            existing_instance = BloodComponentTemp.objects.filter(code=code).first()

            if existing_instance:
                data = {
                    "component_id": component_id,
                    "blood_group": blood_group,
                    "expiry_date": expiry_date,
                    "component_unit": component_unit,
                }
                data["code"] = code

                data["branch"] = branch_id
                data["temp_record_type"] = type
                # Initialize the serializer with the data
                serializer_temp = BloodComponentTempSerializer(
                    existing_instance, data=data
                )

                # Validate and save the serializer data
                if serializer_temp.is_valid():
                    temp_instance = serializer_temp.save()
                    type = temp_instance.temp_record_type

                    model_name = "BloodComponent"
                    record_id = temp_instance.pk
                    # Call auditing and authorization functions if needed
                    is_audit = model_audit(request, APP_NAME, model_name, record_id)
                    # Call auditing and authorization functions if needed
                    is_authorization = self_authorization(
                        request, APP_NAME, model_name, record_id, type
                    )

                    user_ids_resp = get_next_user_from_work_flow(
                        request, model_name, temp_instance=record_id, type=type
                    )

                    return success(f"Successfully updated {temp_instance} Temp ")

                else:
                    errors = {"temp_errors": serializer_temp.errors}
                    return error(f"Error: {errors}")
            else:
                data = {
                    "component_id": component_id,
                    "blood_group": blood_group,
                    "expiry_date": expiry_date,
                    "component_unit": component_unit,
                }
                data["code"] = code

                data["branch"] = branch_id
                data["temp_record_type"] = type
                # Initialize the serializer with the data
                serializer_temp = BloodComponentTempSerializer(data=data)

                # Validate and save the serializer data
                if serializer_temp.is_valid():
                    temp_instance = serializer_temp.save()
                    type = temp_instance.temp_record_type

                    model_name = "BloodComponent"
                    record_id = temp_instance.pk
                    # Call auditing and authorization functions if needed
                    is_audit = model_audit(request, APP_NAME, model_name, record_id)
                    # Call auditing and authorization functions if needed
                    is_authorization = self_authorization(
                        request, APP_NAME, model_name, record_id, type
                    )

                    user_ids_resp = get_next_user_from_work_flow(
                        request, model_name, temp_instance=record_id, type=type
                    )

                    return success(f"Successfully updated {temp_instance} Temp ")

                else:
                    errors = {"temp_errors": serializer_temp.errors}
                    return error(f"Error: {errors}")
                # return error('No instance found with the provided code to update')

        else:
            return error("you have no permission to update the record")

    except BloodComponentTemp.DoesNotExist:
        return error("Instance does not exist")
    except ValidationError as e:
        return error(f"Validation Error: {e}")
    except Exception as e:
        return error(f"An error occurred: {e}")


def view_bloodcomponent(bloodcomponent_id=None):
    """
    Retrieves and serializes a BloodComponent instance by its ID or all instances if ID is None.

    Args:
        BloodComponent_id (int, optional): ID of the BloodComponent to retrieve.

    Returns:
        dict: A success response with the serialized data if found,
              or an error response if an exception occurs.
    """

    try:
        request = get_current_request()
        if not request.user.is_authenticated:
            return error("Login required")

        branch_id = request.user.branch.id

        if bloodcomponent_id is not None:
            record = BloodComponentTemp.objects.get(
                pk=bloodcomponent_id, branch_id=branch_id
            )
            serializer = BloodComponentTempSerializer(record).data
        else:
            obj = BloodComponentLive.objects.filter(
                is_deactivate=False, branch_id=branch_id
            )
            mapping = WorkflowMapping.objects.filter(
                branch_id=branch_id, table_name__model_name__exact="BloodComponent"
            )
            work_flow = WorkflowMappingSerializer(mapping, many=True).data
            obj_pa = get_temp_record(request, APP_NAME, "BloodComponent").filter(
                ~Q(temp_status="unauthorized_sent")
            )
            obj_wait_auth = get_record_for_authorize(
                str(request.user.pk), str(request.user.branch.pk), "BloodComponent"
            )
            live_data = BloodComponentLiveSerializer(obj, many=True).data
            temp_data = BloodComponentTempSerializer(obj_pa, many=True).data
            auth_request = AuthorizeRequestSerializer(obj_wait_auth, many=True).data
            serializer = {
                "obj": live_data,
                "obj_pa": temp_data,
                "auth_request": auth_request,
                "work_flow": work_flow,
            }
        return success(serializer)

    except Exception as e:
        return error(f"An error occurred: {e}")


def view_bloodcomponent_single(code):
    """
    Retrieves and serializes a NoSeriesLinesA instance by its ID or all instances if ID is None.

    Args:
        NoSeriesLinesA_id (int, optional): ID of the NoSeriesLinesA to retrieve.

    Returns:
        dict: A success response with the serialized data if found,
              or an error response if an exception occurs.
    """

    try:
        request = get_current_request()
        if not request.user.is_authenticated:
            return error("Login required")

        branch_id = request.user.branch.id

        record = BloodComponentLive.objects.get(pk=code, branch_id=branch_id)
        serializer = BloodComponentLiveSerializer(record).data

        return success(serializer)

    except Exception as e:
        return error(f"An error occurred: {e}")


def pa_bloodcomponent(bloodcomponent_id, model_name):
    """
    Retrieves and serializes a NoSeriesLinesA instance by its ID or all instances if ID is None.

    Args:
        NoSeriesLinesA_id (int, optional): ID of the NoSeriesLinesA to retrieve.

    Returns:
        dict: A success response with the serialized data if found,
              or an error response if an exception occurs.
    """

    try:
        request = get_current_request()
        if not request.user.is_authenticated:
            return error("Login required")

        branch_id = request.user.branch.id

        record = BloodComponentTemp.objects.get(
            pk=bloodcomponent_id, branch_id=branch_id
        )
        serializer = BloodComponentTempSerializer(record).data

        type = record.temp_record_type
        get_table_name = ModelRegistration.objects.filter(
            model_name=model_name, branch_id=branch_id
        ).first()
        serializers = ModelRegistrationSerializer(get_table_name).data

        workflow_mapping = WorkflowMapping.objects.get(
            table_name=get_table_name, workflow_type=type, branch_id=branch_id
        )
        serializers_data = WorkflowMappingSerializer(workflow_mapping).data

        data = {
            "bloodcomponent": serializer,
            "table_data": serializers,
            "workflow_data": serializers_data,
        }
        return success(data)

    except Exception as e:
        return error(f"An error occurred: {e}")


def delete_bloodcomponent(bloodcomponent_id, model_name):
    """
    Deletes a BloodComponent instance with the given ID.

    Args:
        bloodcomponent_id (int): ID of the BloodComponent to delete.

    Returns:
        dict: A success response if deletion is successful,
              or an error response if an exception occurs.
    """

    try:
        request = get_current_request()
        if not request.user.is_authenticated:
            return error("Login required")

        branch_id = request.user.branch.id

        if is_have_permission(request, APP_NAME, "BloodComponent", bloodcomponent_id):
            type = "delete"

            is_authorization = self_authorization_for_delete(
                request, APP_NAME, model_name, bloodcomponent_id, type
            )
            user_ids_resp = get_next_user_from_work_flow(
                request, model_name, temp_instance=bloodcomponent_id, type=type
            )

            sent_auth = WorkflowMapping.objects.get(
                table_name__model_name__iexact=model_name,
                workflow_type=type,
                branch_id=branch_id,
            )

            record = BloodComponentLive.objects.get(
                pk=bloodcomponent_id, branch_id=branch_id
            )
            serializer = BloodComponentLiveSerializer(record).data

            get_table_name = ModelRegistration.objects.get(
                model_name=model_name, branch_id=branch_id
            )
            serializers = ModelRegistrationSerializer(get_table_name).data

            workflow_mapping = WorkflowMapping.objects.get(
                table_name=get_table_name, workflow_type=type, branch_id=branch_id
            )
            serializers_data = WorkflowMappingSerializer(workflow_mapping).data

            if (
                user_ids_resp is not None
                and sent_auth.send_to_authorized == "False"
                and sent_auth.same_user_authorized == "False"
            ):

                obj = delete_record(
                    request, APP_NAME, "BloodComponent", bloodcomponent_id
                )
                return success("Successfully deleted")

            else:
                data = {
                    "BloodComponent": serializer,
                    "table_data": serializers,
                    "workflow_data": serializers_data,
                }
                return success(data)
        else:
            return error("you have no permission to delete the record")

    except BloodComponentLive.DoesNotExist:
        return error("Instance does not exist")
    except Exception as e:
        return error(f"An error occurred: {e}")


def view_bloodcomponent_tempdata(bloodcomponent_id):

    try:
        request = get_current_request()
        if not request.user.is_authenticated:
            return error("Login required")

        branch_id = request.user.branch.id

        record = BloodComponentTemp.objects.get(
            code=bloodcomponent_id, branch_id=branch_id
        )
        serializer = BloodComponentTempSerializer(record).data

        return success(serializer)

    except Exception as e:
        return error(f"An error occurred: {e}")


def view_bloodcomponent_live(bloodcomponent_id):

    try:
        request = get_current_request()
        if not request.user.is_authenticated:
            return error("Login required")

        branch_id = request.user.branch.id

        record = BloodComponentLive.objects.get(
            code=bloodcomponent_id, branch_id=branch_id
        )
        serializer = BloodComponentLiveSerializer(record).data

        return success(serializer)

    except Exception as e:
        return error(f"An error occurred: {e}")


def authorize_request_data_BloodComponent(table_name, approval_user_id, pk):

    try:
        request = get_current_request()
        if not request.user.is_authenticated:
            return error("Login required")

        branch_id = request.user.branch.id

        get_instance = BloodComponentTemp.objects.get(pk=pk, branch_id=branch_id)
        work_flow_type = get_instance.temp_record_type
        req = authorize_request(
            request, table_name, pk, request.user.pk, approval_user_id, work_flow_type
        )
        if req:
            get_instance.temp_status = "unauthorized_sent"
            get_instance.save()

        return success(req)

    except BloodComponentTemp.DoesNotExist:
        return error("Instance does not exist")
    except Exception as e:
        return error(f"An error occurred: {e}")


def authorize_request_data_delete_BloodComponent(table_name, approval_user_id, pk):

    try:
        request = get_current_request()
        if not request.user.is_authenticated:
            return error("Login required")

        branch_id = request.user.branch.id

        get_instance = BloodComponentLive.objects.get(pk=pk, branch_id=branch_id)

        req = authorize_request(
            request, table_name, pk, request.user.pk, approval_user_id, type="delete"
        )
        if req:
            get_instance.temp_status = "unauthorized_sent"
            get_instance.save()
        return success(req)

    except BloodComponentTemp.DoesNotExist:
        return error("Instance does not exist")
    except Exception as e:
        return error(f"An error occurred: {e}")


from blood_bank.models import *


def create_bloodcomponentsmaster(
    blood_component_name, expiry_days, year, blood_components_description
):
    """
    Creates a BloodComponentsMaster instance with the provided data.
        Args:
        blood_component_name, expiry_days, year, blood_components_description: Keyword arguments for BloodComponentsMaster fields.

    Returns:
        dict: Success or error message.
        APP_NAME = __name__.split('.')[0]

    """
    try:
        request = get_current_request()
        if not request.user.is_authenticated:
            return error("Login required")

        branch_id = request.user.branch.id

        data = {
            "blood_component_name": blood_component_name,
            "expiry_days": expiry_days,
            "year": year,
            "blood_components_description": blood_components_description,
        }
        data["code"] = generate_random_id("ABC")

        data["branch"] = branch_id
        data_create = data.copy()
        data_create["code"] = generate_random_id("ABC")
        data_create["temp_record_type"] = "create"
        # Initialize the serializer with the data
        serializer_temp = BloodComponentsMasterTempSerializer(data=data_create)
        serializer_live = BloodComponentsMasterLiveSerializer(data=data)

        # Validate and save the serializer data
        if serializer_live.is_valid() and serializer_temp.is_valid():
            temp_instance = serializer_temp.save()
            type = temp_instance.temp_record_type

            model_name = "BloodComponentsMaster"
            record_id = temp_instance.pk
            # Call auditing and authorization functions if needed
            is_audit = model_audit(request, APP_NAME, model_name, record_id)
            is_authorization = self_authorization(
                request, APP_NAME, model_name, record_id, type
            )

            user_ids_resp = get_next_user_from_work_flow(
                request, model_name, temp_instance=record_id, type=type
            )
            if user_ids_resp is None:
                return success(f"Successfully created {temp_instance} Temp ")

        else:
            errors = {
                "temp_errors": serializer_temp.errors,
                "live_errors": serializer_live.errors,
            }
            return error(f"Error: {errors}")
    except ValidationError as e:
        return error(f"Validation Error: {e}")
    except Exception as e:
        return error(f"An error occurred: {e}")


def update_bloodcomponentsmaster_temp(
    code,
    type,
    blood_component_name=None,
    expiry_days=None,
    year=None,
    blood_components_description=None,
):
    """
    Updates a BloodComponentsMaster instance with the provided data.

    Args:
        bloodcomponentsmaster_id (int): ID of the BloodComponentsMaster to update.
        blood_component_name=None, expiry_days=None, year=None, blood_components_description=None: Keyword arguments for BloodComponentsMaster fields to update.

    Returns:
        dict: Success or error message.
    """
    try:
        # Get the current request
        request = get_current_request()

        # Check if the user is authenticated
        if not request.user.is_authenticated:
            return error("Login required")

        branch_id = request.user.branch.id

        if is_have_permission(request, APP_NAME, "BloodComponentsMaster", code):

            existing_instance = BloodComponentsMasterTemp.objects.filter(
                code=code
            ).first()

            if existing_instance:
                data = {
                    "blood_component_name": blood_component_name,
                    "expiry_days": expiry_days,
                    "year": year,
                    "blood_components_description": blood_components_description,
                }
                data["code"] = code

                data["branch"] = branch_id
                data["temp_record_type"] = type
                # Initialize the serializer with the data
                serializer_temp = BloodComponentsMasterTempSerializer(
                    existing_instance, data=data
                )

                # Validate and save the serializer data
                if serializer_temp.is_valid():
                    temp_instance = serializer_temp.save()
                    type = temp_instance.temp_record_type

                    model_name = "BloodComponentsMaster"
                    record_id = temp_instance.pk
                    # Call auditing and authorization functions if needed
                    is_audit = model_audit(request, APP_NAME, model_name, record_id)
                    # Call auditing and authorization functions if needed
                    is_authorization = self_authorization(
                        request, APP_NAME, model_name, record_id, type
                    )

                    user_ids_resp = get_next_user_from_work_flow(
                        request, model_name, temp_instance=record_id, type=type
                    )

                    return success(f"Successfully updated {temp_instance} Temp ")

                else:
                    errors = {"temp_errors": serializer_temp.errors}
                    return error(f"Error: {errors}")
            else:
                data = {
                    "blood_component_name": blood_component_name,
                    "expiry_days": expiry_days,
                    "year": year,
                    "blood_components_description": blood_components_description,
                }
                data["code"] = code

                data["branch"] = branch_id
                data["temp_record_type"] = type
                # Initialize the serializer with the data
                serializer_temp = BloodComponentsMasterTempSerializer(data=data)

                # Validate and save the serializer data
                if serializer_temp.is_valid():
                    temp_instance = serializer_temp.save()
                    type = temp_instance.temp_record_type

                    model_name = "BloodComponentsMaster"
                    record_id = temp_instance.pk
                    # Call auditing and authorization functions if needed
                    is_audit = model_audit(request, APP_NAME, model_name, record_id)
                    # Call auditing and authorization functions if needed
                    is_authorization = self_authorization(
                        request, APP_NAME, model_name, record_id, type
                    )

                    user_ids_resp = get_next_user_from_work_flow(
                        request, model_name, temp_instance=record_id, type=type
                    )

                    return success(f"Successfully updated {temp_instance} Temp ")

                else:
                    errors = {"temp_errors": serializer_temp.errors}
                    return error(f"Error: {errors}")
                # return error('No instance found with the provided code to update')

        else:
            return error("you have no permission to update the record")

    except BloodComponentsMasterTemp.DoesNotExist:
        return error("Instance does not exist")
    except ValidationError as e:
        return error(f"Validation Error: {e}")
    except Exception as e:
        return error(f"An error occurred: {e}")


def view_bloodcomponentsmaster(bloodcomponentsmaster_id=None):
    """
    Retrieves and serializes a BloodComponentsMaster instance by its ID or all instances if ID is None.

    Args:
        BloodComponentsMaster_id (int, optional): ID of the BloodComponentsMaster to retrieve.

    Returns:
        dict: A success response with the serialized data if found,
              or an error response if an exception occurs.
    """

    try:
        request = get_current_request()
        if not request.user.is_authenticated:
            return error("Login required")

        branch_id = request.user.branch.id

        if bloodcomponentsmaster_id is not None:
            record = BloodComponentsMasterTemp.objects.get(
                pk=bloodcomponentsmaster_id, branch_id=branch_id
            )
            serializer = BloodComponentsMasterTempSerializer(record).data
        else:
            obj = BloodComponentsMasterLive.objects.filter(
                is_deactivate=False, branch_id=branch_id
            )
            mapping = WorkflowMapping.objects.filter(
                branch_id=branch_id,
                table_name__model_name__exact="BloodComponentsMaster",
            )
            work_flow = WorkflowMappingSerializer(mapping, many=True).data
            obj_pa = get_temp_record(request, APP_NAME, "BloodComponentsMaster").filter(
                ~Q(temp_status="unauthorized_sent")
            )
            obj_wait_auth = get_record_for_authorize(
                str(request.user.pk),
                str(request.user.branch.pk),
                "BloodComponentsMaster",
            )
            live_data = BloodComponentsMasterLiveSerializer(obj, many=True).data
            temp_data = BloodComponentsMasterTempSerializer(obj_pa, many=True).data
            auth_request = AuthorizeRequestSerializer(obj_wait_auth, many=True).data
            serializer = {
                "obj": live_data,
                "obj_pa": temp_data,
                "auth_request": auth_request,
                "work_flow": work_flow,
            }
        return success(serializer)

    except Exception as e:
        return error(f"An error occurred: {e}")


def view_bloodcomponentsmaster_single(code):
    """
    Retrieves and serializes a NoSeriesLinesA instance by its ID or all instances if ID is None.

    Args:
        NoSeriesLinesA_id (int, optional): ID of the NoSeriesLinesA to retrieve.

    Returns:
        dict: A success response with the serialized data if found,
              or an error response if an exception occurs.
    """

    try:
        request = get_current_request()
        if not request.user.is_authenticated:
            return error("Login required")

        branch_id = request.user.branch.id

        record = BloodComponentsMasterLive.objects.get(pk=code, branch_id=branch_id)
        serializer = BloodComponentsMasterLiveSerializer(record).data

        return success(serializer)

    except Exception as e:
        return error(f"An error occurred: {e}")


def pa_bloodcomponentsmaster(bloodcomponentsmaster_id, model_name):
    """
    Retrieves and serializes a NoSeriesLinesA instance by its ID or all instances if ID is None.

    Args:
        NoSeriesLinesA_id (int, optional): ID of the NoSeriesLinesA to retrieve.

    Returns:
        dict: A success response with the serialized data if found,
              or an error response if an exception occurs.
    """

    try:
        request = get_current_request()
        if not request.user.is_authenticated:
            return error("Login required")

        branch_id = request.user.branch.id

        record = BloodComponentsMasterTemp.objects.get(
            pk=bloodcomponentsmaster_id, branch_id=branch_id
        )
        serializer = BloodComponentsMasterTempSerializer(record).data

        type = record.temp_record_type
        get_table_name = ModelRegistration.objects.filter(
            model_name=model_name, branch_id=branch_id
        ).first()
        serializers = ModelRegistrationSerializer(get_table_name).data

        workflow_mapping = WorkflowMapping.objects.get(
            table_name=get_table_name, workflow_type=type, branch_id=branch_id
        )
        serializers_data = WorkflowMappingSerializer(workflow_mapping).data

        data = {
            "bloodcomponentsmaster": serializer,
            "table_data": serializers,
            "workflow_data": serializers_data,
        }
        return success(data)

    except Exception as e:
        return error(f"An error occurred: {e}")


def delete_bloodcomponentsmaster(bloodcomponentsmaster_id, model_name):
    """
    Deletes a BloodComponentsMaster instance with the given ID.

    Args:
        bloodcomponentsmaster_id (int): ID of the BloodComponentsMaster to delete.

    Returns:
        dict: A success response if deletion is successful,
              or an error response if an exception occurs.
    """

    try:
        request = get_current_request()
        if not request.user.is_authenticated:
            return error("Login required")

        branch_id = request.user.branch.id

        if is_have_permission(
            request, APP_NAME, "BloodComponentsMaster", bloodcomponentsmaster_id
        ):
            type = "delete"

            is_authorization = self_authorization_for_delete(
                request, APP_NAME, model_name, bloodcomponentsmaster_id, type
            )
            user_ids_resp = get_next_user_from_work_flow(
                request, model_name, temp_instance=bloodcomponentsmaster_id, type=type
            )

            sent_auth = WorkflowMapping.objects.get(
                table_name__model_name__iexact=model_name,
                workflow_type=type,
                branch_id=branch_id,
            )

            record = BloodComponentsMasterLive.objects.get(
                pk=bloodcomponentsmaster_id, branch_id=branch_id
            )
            serializer = BloodComponentsMasterLiveSerializer(record).data

            get_table_name = ModelRegistration.objects.get(
                model_name=model_name, branch_id=branch_id
            )
            serializers = ModelRegistrationSerializer(get_table_name).data

            workflow_mapping = WorkflowMapping.objects.get(
                table_name=get_table_name, workflow_type=type, branch_id=branch_id
            )
            serializers_data = WorkflowMappingSerializer(workflow_mapping).data

            if (
                user_ids_resp is not None
                and sent_auth.send_to_authorized == "False"
                and sent_auth.same_user_authorized == "False"
            ):

                obj = delete_record(
                    request, APP_NAME, "BloodComponentsMaster", bloodcomponentsmaster_id
                )
                return success("Successfully deleted")

            else:
                data = {
                    "BloodComponentsMaster": serializer,
                    "table_data": serializers,
                    "workflow_data": serializers_data,
                }
                return success(data)
        else:
            return error("you have no permission to delete the record")

    except BloodComponentsMasterLive.DoesNotExist:
        return error("Instance does not exist")
    except Exception as e:
        return error(f"An error occurred: {e}")


def view_bloodcomponentsmaster_tempdata(bloodcomponentsmaster_id):

    try:
        request = get_current_request()
        if not request.user.is_authenticated:
            return error("Login required")

        branch_id = request.user.branch.id

        record = BloodComponentsMasterTemp.objects.get(
            code=bloodcomponentsmaster_id, branch_id=branch_id
        )
        serializer = BloodComponentsMasterTempSerializer(record).data

        return success(serializer)

    except Exception as e:
        return error(f"An error occurred: {e}")


def view_bloodcomponentsmaster_live(bloodcomponentsmaster_id):

    try:
        request = get_current_request()
        if not request.user.is_authenticated:
            return error("Login required")

        branch_id = request.user.branch.id

        record = BloodComponentsMasterLive.objects.get(
            code=bloodcomponentsmaster_id, branch_id=branch_id
        )
        serializer = BloodComponentsMasterLiveSerializer(record).data

        return success(serializer)

    except Exception as e:
        return error(f"An error occurred: {e}")


def authorize_request_data_BloodComponentsMaster(table_name, approval_user_id, pk):

    try:
        request = get_current_request()
        if not request.user.is_authenticated:
            return error("Login required")

        branch_id = request.user.branch.id

        get_instance = BloodComponentsMasterTemp.objects.get(pk=pk, branch_id=branch_id)
        work_flow_type = get_instance.temp_record_type
        req = authorize_request(
            request, table_name, pk, request.user.pk, approval_user_id, work_flow_type
        )
        if req:
            get_instance.temp_status = "unauthorized_sent"
            get_instance.save()

        return success(req)

    except BloodComponentsMasterTemp.DoesNotExist:
        return error("Instance does not exist")
    except Exception as e:
        return error(f"An error occurred: {e}")


def authorize_request_data_delete_BloodComponentsMaster(
    table_name, approval_user_id, pk
):

    try:
        request = get_current_request()
        if not request.user.is_authenticated:
            return error("Login required")

        branch_id = request.user.branch.id

        get_instance = BloodComponentsMasterLive.objects.get(pk=pk, branch_id=branch_id)

        req = authorize_request(
            request, table_name, pk, request.user.pk, approval_user_id, type="delete"
        )
        if req:
            get_instance.temp_status = "unauthorized_sent"
            get_instance.save()
        return success(req)

    except BloodComponentsMasterTemp.DoesNotExist:
        return error("Instance does not exist")
    except Exception as e:
        return error(f"An error occurred: {e}")


from blood_bank.models import *
from master.models import *


def create_componentseparationparent(
    separation_id, component_id, blood_group, expiry_date, request_component_unit
):
    """
    Creates a ComponentSeparationParent instance with the provided data.
        Args:
        separation_id, component_id, blood_group, expiry_date, request_component_unit: Keyword arguments for ComponentSeparationParent fields.

    Returns:
        dict: Success or error message.
        APP_NAME = __name__.split('.')[0]

    """
    try:
        request = get_current_request()
        if not request.user.is_authenticated:
            return error("Login required")

        branch_id = request.user.branch.id

        data = {
            "separation_id": separation_id,
            "component_id": component_id,
            "blood_group": blood_group,
            "expiry_date": expiry_date,
            "request_component_unit": request_component_unit,
        }
        data["code"] = generate_random_id("ABC")

        data["branch"] = branch_id
        data_create = data.copy()
        data_create["code"] = generate_random_id("ABC")
        data_create["temp_record_type"] = "create"
        # Initialize the serializer with the data
        serializer_temp = ComponentSeparationParentTempSerializer(data=data_create)
        serializer_live = ComponentSeparationParentLiveSerializer(data=data)

        # Validate and save the serializer data
        if serializer_live.is_valid() and serializer_temp.is_valid():
            temp_instance = serializer_temp.save()
            type = temp_instance.temp_record_type

            model_name = "ComponentSeparationParent"
            record_id = temp_instance.pk
            # Call auditing and authorization functions if needed
            is_audit = model_audit(request, APP_NAME, model_name, record_id)
            is_authorization = self_authorization(
                request, APP_NAME, model_name, record_id, type
            )

            user_ids_resp = get_next_user_from_work_flow(
                request, model_name, temp_instance=record_id, type=type
            )
            if user_ids_resp is None:
                return success(f"Successfully created {temp_instance} Temp ")

        else:
            errors = {
                "temp_errors": serializer_temp.errors,
                "live_errors": serializer_live.errors,
            }
            return error(f"Error: {errors}")
    except ValidationError as e:
        return error(f"Validation Error: {e}")
    except Exception as e:
        return error(f"An error occurred: {e}")


def update_componentseparationparent_temp(
    code,
    type,
    separation_id=None,
    component_id=None,
    blood_group=None,
    expiry_date=None,
    request_component_unit=None,
):
    """
    Updates a ComponentSeparationParent instance with the provided data.

    Args:
        componentseparationparent_id (int): ID of the ComponentSeparationParent to update.
        separation_id=None, component_id=None, blood_group=None, expiry_date=None, request_component_unit=None: Keyword arguments for ComponentSeparationParent fields to update.

    Returns:
        dict: Success or error message.
    """
    try:
        # Get the current request
        request = get_current_request()

        # Check if the user is authenticated
        if not request.user.is_authenticated:
            return error("Login required")

        branch_id = request.user.branch.id

        if is_have_permission(request, APP_NAME, "ComponentSeparationParent", code):

            existing_instance = ComponentSeparationParentTemp.objects.filter(
                code=code
            ).first()

            if existing_instance:
                data = {
                    "separation_id": separation_id,
                    "component_id": component_id,
                    "blood_group": blood_group,
                    "expiry_date": expiry_date,
                    "request_component_unit": request_component_unit,
                }
                data["code"] = code

                data["branch"] = branch_id
                data["temp_record_type"] = type
                # Initialize the serializer with the data
                serializer_temp = ComponentSeparationParentTempSerializer(
                    existing_instance, data=data
                )

                # Validate and save the serializer data
                if serializer_temp.is_valid():
                    temp_instance = serializer_temp.save()
                    type = temp_instance.temp_record_type

                    model_name = "ComponentSeparationParent"
                    record_id = temp_instance.pk
                    # Call auditing and authorization functions if needed
                    is_audit = model_audit(request, APP_NAME, model_name, record_id)
                    # Call auditing and authorization functions if needed
                    is_authorization = self_authorization(
                        request, APP_NAME, model_name, record_id, type
                    )

                    user_ids_resp = get_next_user_from_work_flow(
                        request, model_name, temp_instance=record_id, type=type
                    )

                    return success(f"Successfully updated {temp_instance} Temp ")

                else:
                    errors = {"temp_errors": serializer_temp.errors}
                    return error(f"Error: {errors}")
            else:
                data = {
                    "separation_id": separation_id,
                    "component_id": component_id,
                    "blood_group": blood_group,
                    "expiry_date": expiry_date,
                    "request_component_unit": request_component_unit,
                }
                data["code"] = code

                data["branch"] = branch_id
                data["temp_record_type"] = type
                # Initialize the serializer with the data
                serializer_temp = ComponentSeparationParentTempSerializer(data=data)

                # Validate and save the serializer data
                if serializer_temp.is_valid():
                    temp_instance = serializer_temp.save()
                    type = temp_instance.temp_record_type

                    model_name = "ComponentSeparationParent"
                    record_id = temp_instance.pk
                    # Call auditing and authorization functions if needed
                    is_audit = model_audit(request, APP_NAME, model_name, record_id)
                    # Call auditing and authorization functions if needed
                    is_authorization = self_authorization(
                        request, APP_NAME, model_name, record_id, type
                    )

                    user_ids_resp = get_next_user_from_work_flow(
                        request, model_name, temp_instance=record_id, type=type
                    )

                    return success(f"Successfully updated {temp_instance} Temp ")

                else:
                    errors = {"temp_errors": serializer_temp.errors}
                    return error(f"Error: {errors}")
                # return error('No instance found with the provided code to update')

        else:
            return error("you have no permission to update the record")

    except ComponentSeparationParentTemp.DoesNotExist:
        return error("Instance does not exist")
    except ValidationError as e:
        return error(f"Validation Error: {e}")
    except Exception as e:
        return error(f"An error occurred: {e}")


def view_componentseparationparent(componentseparationparent_id=None):
    """
    Retrieves and serializes a ComponentSeparationParent instance by its ID or all instances if ID is None.

    Args:
        ComponentSeparationParent_id (int, optional): ID of the ComponentSeparationParent to retrieve.

    Returns:
        dict: A success response with the serialized data if found,
              or an error response if an exception occurs.
    """

    try:
        request = get_current_request()
        if not request.user.is_authenticated:
            return error("Login required")

        branch_id = request.user.branch.id

        if componentseparationparent_id is not None:
            record = ComponentSeparationParentTemp.objects.get(
                pk=componentseparationparent_id, branch_id=branch_id
            )
            serializer = ComponentSeparationParentTempSerializer(record).data
        else:
            obj = ComponentSeparationParentLive.objects.filter(
                is_deactivate=False, branch_id=branch_id
            )
            mapping = WorkflowMapping.objects.filter(
                branch_id=branch_id,
                table_name__model_name__exact="ComponentSeparationParent",
            )
            work_flow = WorkflowMappingSerializer(mapping, many=True).data
            obj_pa = get_temp_record(
                request, APP_NAME, "ComponentSeparationParent"
            ).filter(~Q(temp_status="unauthorized_sent"))
            obj_wait_auth = get_record_for_authorize(
                str(request.user.pk),
                str(request.user.branch.pk),
                "ComponentSeparationParent",
            )
            live_data = ComponentSeparationParentLiveSerializer(obj, many=True).data
            temp_data = ComponentSeparationParentTempSerializer(obj_pa, many=True).data
            auth_request = AuthorizeRequestSerializer(obj_wait_auth, many=True).data
            serializer = {
                "obj": live_data,
                "obj_pa": temp_data,
                "auth_request": auth_request,
                "work_flow": work_flow,
            }
        return success(serializer)

    except Exception as e:
        return error(f"An error occurred: {e}")


def view_componentseparationparent_single(code):
    """
    Retrieves and serializes a NoSeriesLinesA instance by its ID or all instances if ID is None.

    Args:
        NoSeriesLinesA_id (int, optional): ID of the NoSeriesLinesA to retrieve.

    Returns:
        dict: A success response with the serialized data if found,
              or an error response if an exception occurs.
    """

    try:
        request = get_current_request()
        if not request.user.is_authenticated:
            return error("Login required")

        branch_id = request.user.branch.id

        record = ComponentSeparationParentLive.objects.get(pk=code, branch_id=branch_id)
        serializer = ComponentSeparationParentLiveSerializer(record).data

        return success(serializer)

    except Exception as e:
        return error(f"An error occurred: {e}")


def pa_componentseparationparent(componentseparationparent_id, model_name):
    """
    Retrieves and serializes a NoSeriesLinesA instance by its ID or all instances if ID is None.

    Args:
        NoSeriesLinesA_id (int, optional): ID of the NoSeriesLinesA to retrieve.

    Returns:
        dict: A success response with the serialized data if found,
              or an error response if an exception occurs.
    """

    try:
        request = get_current_request()
        if not request.user.is_authenticated:
            return error("Login required")

        branch_id = request.user.branch.id

        record = ComponentSeparationParentTemp.objects.get(
            pk=componentseparationparent_id, branch_id=branch_id
        )
        serializer = ComponentSeparationParentTempSerializer(record).data

        type = record.temp_record_type
        get_table_name = ModelRegistration.objects.filter(
            model_name=model_name, branch_id=branch_id
        ).first()
        serializers = ModelRegistrationSerializer(get_table_name).data

        workflow_mapping = WorkflowMapping.objects.get(
            table_name=get_table_name, workflow_type=type, branch_id=branch_id
        )
        serializers_data = WorkflowMappingSerializer(workflow_mapping).data

        data = {
            "componentseparationparent": serializer,
            "table_data": serializers,
            "workflow_data": serializers_data,
        }
        return success(data)

    except Exception as e:
        return error(f"An error occurred: {e}")


def delete_componentseparationparent(componentseparationparent_id, model_name):
    """
    Deletes a ComponentSeparationParent instance with the given ID.

    Args:
        componentseparationparent_id (int): ID of the ComponentSeparationParent to delete.

    Returns:
        dict: A success response if deletion is successful,
              or an error response if an exception occurs.
    """

    try:
        request = get_current_request()
        if not request.user.is_authenticated:
            return error("Login required")

        branch_id = request.user.branch.id

        if is_have_permission(
            request, APP_NAME, "ComponentSeparationParent", componentseparationparent_id
        ):
            type = "delete"

            is_authorization = self_authorization_for_delete(
                request, APP_NAME, model_name, componentseparationparent_id, type
            )
            user_ids_resp = get_next_user_from_work_flow(
                request,
                model_name,
                temp_instance=componentseparationparent_id,
                type=type,
            )

            sent_auth = WorkflowMapping.objects.get(
                table_name__model_name__iexact=model_name,
                workflow_type=type,
                branch_id=branch_id,
            )

            record = ComponentSeparationParentLive.objects.get(
                pk=componentseparationparent_id, branch_id=branch_id
            )
            serializer = ComponentSeparationParentLiveSerializer(record).data

            get_table_name = ModelRegistration.objects.get(
                model_name=model_name, branch_id=branch_id
            )
            serializers = ModelRegistrationSerializer(get_table_name).data

            workflow_mapping = WorkflowMapping.objects.get(
                table_name=get_table_name, workflow_type=type, branch_id=branch_id
            )
            serializers_data = WorkflowMappingSerializer(workflow_mapping).data

            if (
                user_ids_resp is not None
                and sent_auth.send_to_authorized == "False"
                and sent_auth.same_user_authorized == "False"
            ):

                obj = delete_record(
                    request,
                    APP_NAME,
                    "ComponentSeparationParent",
                    componentseparationparent_id,
                )
                return success("Successfully deleted")

            else:
                data = {
                    "ComponentSeparationParent": serializer,
                    "table_data": serializers,
                    "workflow_data": serializers_data,
                }
                return success(data)
        else:
            return error("you have no permission to delete the record")

    except ComponentSeparationParentLive.DoesNotExist:
        return error("Instance does not exist")
    except Exception as e:
        return error(f"An error occurred: {e}")


def view_componentseparationparent_tempdata(componentseparationparent_id):

    try:
        request = get_current_request()
        if not request.user.is_authenticated:
            return error("Login required")

        branch_id = request.user.branch.id

        record = ComponentSeparationParentTemp.objects.get(
            code=componentseparationparent_id, branch_id=branch_id
        )
        serializer = ComponentSeparationParentTempSerializer(record).data

        return success(serializer)

    except Exception as e:
        return error(f"An error occurred: {e}")


def view_componentseparationparent_live(componentseparationparent_id):

    try:
        request = get_current_request()
        if not request.user.is_authenticated:
            return error("Login required")

        branch_id = request.user.branch.id

        record = ComponentSeparationParentLive.objects.get(
            code=componentseparationparent_id, branch_id=branch_id
        )
        serializer = ComponentSeparationParentLiveSerializer(record).data

        return success(serializer)

    except Exception as e:
        return error(f"An error occurred: {e}")


def authorize_request_data_ComponentSeparationParent(table_name, approval_user_id, pk):

    try:
        request = get_current_request()
        if not request.user.is_authenticated:
            return error("Login required")

        branch_id = request.user.branch.id

        get_instance = ComponentSeparationParentTemp.objects.get(
            pk=pk, branch_id=branch_id
        )
        work_flow_type = get_instance.temp_record_type
        req = authorize_request(
            request, table_name, pk, request.user.pk, approval_user_id, work_flow_type
        )
        if req:
            get_instance.temp_status = "unauthorized_sent"
            get_instance.save()

        return success(req)

    except ComponentSeparationParentTemp.DoesNotExist:
        return error("Instance does not exist")
    except Exception as e:
        return error(f"An error occurred: {e}")


def authorize_request_data_delete_ComponentSeparationParent(
    table_name, approval_user_id, pk
):

    try:
        request = get_current_request()
        if not request.user.is_authenticated:
            return error("Login required")

        branch_id = request.user.branch.id

        get_instance = ComponentSeparationParentLive.objects.get(
            pk=pk, branch_id=branch_id
        )

        req = authorize_request(
            request, table_name, pk, request.user.pk, approval_user_id, type="delete"
        )
        if req:
            get_instance.temp_status = "unauthorized_sent"
            get_instance.save()
        return success(req)

    except ComponentSeparationParentTemp.DoesNotExist:
        return error("Instance does not exist")
    except Exception as e:
        return error(f"An error occurred: {e}")


from blood_bank.models import *


def create_componentseparationchild(
    separation_id, blood_components, component_unit, expiry_date, available_stock
):
    """
    Creates a ComponentSeparationChild instance with the provided data.
        Args:
        separation_id, blood_components, component_unit, expiry_date, available_stock: Keyword arguments for ComponentSeparationChild fields.

    Returns:
        dict: Success or error message.
        APP_NAME = __name__.split('.')[0]

    """
    try:
        request = get_current_request()
        if not request.user.is_authenticated:
            return error("Login required")

        branch_id = request.user.branch.id

        data = {
            "separation_id": separation_id,
            "blood_components": blood_components,
            "component_unit": component_unit,
            "expiry_date": expiry_date,
            "available_stock": available_stock,
        }
        data["code"] = generate_random_id("ABC")

        data["branch"] = branch_id
        data_create = data.copy()
        data_create["code"] = generate_random_id("ABC")
        data_create["temp_record_type"] = "create"
        # Initialize the serializer with the data
        serializer_temp = ComponentSeparationChildTempSerializer(data=data_create)
        serializer_live = ComponentSeparationChildLiveSerializer(data=data)

        # Validate and save the serializer data
        if serializer_live.is_valid() and serializer_temp.is_valid():
            temp_instance = serializer_temp.save()
            type = temp_instance.temp_record_type

            model_name = "ComponentSeparationChild"
            record_id = temp_instance.pk
            # Call auditing and authorization functions if needed
            is_audit = model_audit(request, APP_NAME, model_name, record_id)
            is_authorization = self_authorization(
                request, APP_NAME, model_name, record_id, type
            )

            user_ids_resp = get_next_user_from_work_flow(
                request, model_name, temp_instance=record_id, type=type
            )
            if user_ids_resp is None:
                return success(f"Successfully created {temp_instance} Temp ")

        else:
            errors = {
                "temp_errors": serializer_temp.errors,
                "live_errors": serializer_live.errors,
            }
            return error(f"Error: {errors}")
    except ValidationError as e:
        return error(f"Validation Error: {e}")
    except Exception as e:
        return error(f"An error occurred: {e}")


def update_componentseparationchild_temp(
    code,
    type,
    separation_id=None,
    blood_components=None,
    component_unit=None,
    expiry_date=None,
    available_stock=None,
):
    """
    Updates a ComponentSeparationChild instance with the provided data.

    Args:
        componentseparationchild_id (int): ID of the ComponentSeparationChild to update.
        separation_id=None, blood_components=None, component_unit=None, expiry_date=None, available_stock=None: Keyword arguments for ComponentSeparationChild fields to update.

    Returns:
        dict: Success or error message.
    """
    try:
        # Get the current request
        request = get_current_request()

        # Check if the user is authenticated
        if not request.user.is_authenticated:
            return error("Login required")

        branch_id = request.user.branch.id

        if is_have_permission(request, APP_NAME, "ComponentSeparationChild", code):

            existing_instance = ComponentSeparationChildTemp.objects.filter(
                code=code
            ).first()

            if existing_instance:
                data = {
                    "separation_id": separation_id,
                    "blood_components": blood_components,
                    "component_unit": component_unit,
                    "expiry_date": expiry_date,
                    "available_stock": available_stock,
                }
                data["code"] = code

                data["branch"] = branch_id
                data["temp_record_type"] = type
                # Initialize the serializer with the data
                serializer_temp = ComponentSeparationChildTempSerializer(
                    existing_instance, data=data
                )

                # Validate and save the serializer data
                if serializer_temp.is_valid():
                    temp_instance = serializer_temp.save()
                    type = temp_instance.temp_record_type

                    model_name = "ComponentSeparationChild"
                    record_id = temp_instance.pk
                    # Call auditing and authorization functions if needed
                    is_audit = model_audit(request, APP_NAME, model_name, record_id)
                    # Call auditing and authorization functions if needed
                    is_authorization = self_authorization(
                        request, APP_NAME, model_name, record_id, type
                    )

                    user_ids_resp = get_next_user_from_work_flow(
                        request, model_name, temp_instance=record_id, type=type
                    )

                    return success(f"Successfully updated {temp_instance} Temp ")

                else:
                    errors = {"temp_errors": serializer_temp.errors}
                    return error(f"Error: {errors}")
            else:
                data = {
                    "separation_id": separation_id,
                    "blood_components": blood_components,
                    "component_unit": component_unit,
                    "expiry_date": expiry_date,
                    "available_stock": available_stock,
                }
                data["code"] = code

                data["branch"] = branch_id
                data["temp_record_type"] = type
                # Initialize the serializer with the data
                serializer_temp = ComponentSeparationChildTempSerializer(data=data)

                # Validate and save the serializer data
                if serializer_temp.is_valid():
                    temp_instance = serializer_temp.save()
                    type = temp_instance.temp_record_type

                    model_name = "ComponentSeparationChild"
                    record_id = temp_instance.pk
                    # Call auditing and authorization functions if needed
                    is_audit = model_audit(request, APP_NAME, model_name, record_id)
                    # Call auditing and authorization functions if needed
                    is_authorization = self_authorization(
                        request, APP_NAME, model_name, record_id, type
                    )

                    user_ids_resp = get_next_user_from_work_flow(
                        request, model_name, temp_instance=record_id, type=type
                    )

                    return success(f"Successfully updated {temp_instance} Temp ")

                else:
                    errors = {"temp_errors": serializer_temp.errors}
                    return error(f"Error: {errors}")
                # return error('No instance found with the provided code to update')

        else:
            return error("you have no permission to update the record")

    except ComponentSeparationChildTemp.DoesNotExist:
        return error("Instance does not exist")
    except ValidationError as e:
        return error(f"Validation Error: {e}")
    except Exception as e:
        return error(f"An error occurred: {e}")


def view_componentseparationchild(componentseparationchild_id=None):
    """
    Retrieves and serializes a ComponentSeparationChild instance by its ID or all instances if ID is None.

    Args:
        ComponentSeparationChild_id (int, optional): ID of the ComponentSeparationChild to retrieve.

    Returns:
        dict: A success response with the serialized data if found,
              or an error response if an exception occurs.
    """

    try:
        request = get_current_request()
        if not request.user.is_authenticated:
            return error("Login required")

        branch_id = request.user.branch.id

        if componentseparationchild_id is not None:
            record = ComponentSeparationChildTemp.objects.get(
                pk=componentseparationchild_id, branch_id=branch_id
            )
            serializer = ComponentSeparationChildTempSerializer(record).data
        else:
            obj = ComponentSeparationChildLive.objects.filter(
                is_deactivate=False, branch_id=branch_id
            )
            mapping = WorkflowMapping.objects.filter(
                branch_id=branch_id,
                table_name__model_name__exact="ComponentSeparationChild",
            )
            work_flow = WorkflowMappingSerializer(mapping, many=True).data
            obj_pa = get_temp_record(
                request, APP_NAME, "ComponentSeparationChild"
            ).filter(~Q(temp_status="unauthorized_sent"))
            obj_wait_auth = get_record_for_authorize(
                str(request.user.pk),
                str(request.user.branch.pk),
                "ComponentSeparationChild",
            )
            live_data = ComponentSeparationChildLiveSerializer(obj, many=True).data
            temp_data = ComponentSeparationChildTempSerializer(obj_pa, many=True).data
            auth_request = AuthorizeRequestSerializer(obj_wait_auth, many=True).data
            serializer = {
                "obj": live_data,
                "obj_pa": temp_data,
                "auth_request": auth_request,
                "work_flow": work_flow,
            }
        return success(serializer)

    except Exception as e:
        return error(f"An error occurred: {e}")


def view_componentseparationchild_single(code):
    """
    Retrieves and serializes a NoSeriesLinesA instance by its ID or all instances if ID is None.

    Args:
        NoSeriesLinesA_id (int, optional): ID of the NoSeriesLinesA to retrieve.

    Returns:
        dict: A success response with the serialized data if found,
              or an error response if an exception occurs.
    """

    try:
        request = get_current_request()
        if not request.user.is_authenticated:
            return error("Login required")

        branch_id = request.user.branch.id

        record = ComponentSeparationChildLive.objects.get(pk=code, branch_id=branch_id)
        serializer = ComponentSeparationChildLiveSerializer(record).data

        return success(serializer)

    except Exception as e:
        return error(f"An error occurred: {e}")


def pa_componentseparationchild(componentseparationchild_id, model_name):
    """
    Retrieves and serializes a NoSeriesLinesA instance by its ID or all instances if ID is None.

    Args:
        NoSeriesLinesA_id (int, optional): ID of the NoSeriesLinesA to retrieve.

    Returns:
        dict: A success response with the serialized data if found,
              or an error response if an exception occurs.
    """

    try:
        request = get_current_request()
        if not request.user.is_authenticated:
            return error("Login required")

        branch_id = request.user.branch.id

        record = ComponentSeparationChildTemp.objects.get(
            pk=componentseparationchild_id, branch_id=branch_id
        )
        serializer = ComponentSeparationChildTempSerializer(record).data

        type = record.temp_record_type
        get_table_name = ModelRegistration.objects.filter(
            model_name=model_name, branch_id=branch_id
        ).first()
        serializers = ModelRegistrationSerializer(get_table_name).data

        workflow_mapping = WorkflowMapping.objects.get(
            table_name=get_table_name, workflow_type=type, branch_id=branch_id
        )
        serializers_data = WorkflowMappingSerializer(workflow_mapping).data

        data = {
            "componentseparationchild": serializer,
            "table_data": serializers,
            "workflow_data": serializers_data,
        }
        return success(data)

    except Exception as e:
        return error(f"An error occurred: {e}")


def delete_componentseparationchild(componentseparationchild_id, model_name):
    """
    Deletes a ComponentSeparationChild instance with the given ID.

    Args:
        componentseparationchild_id (int): ID of the ComponentSeparationChild to delete.

    Returns:
        dict: A success response if deletion is successful,
              or an error response if an exception occurs.
    """

    try:
        request = get_current_request()
        if not request.user.is_authenticated:
            return error("Login required")

        branch_id = request.user.branch.id

        if is_have_permission(
            request, APP_NAME, "ComponentSeparationChild", componentseparationchild_id
        ):
            type = "delete"

            is_authorization = self_authorization_for_delete(
                request, APP_NAME, model_name, componentseparationchild_id, type
            )
            user_ids_resp = get_next_user_from_work_flow(
                request,
                model_name,
                temp_instance=componentseparationchild_id,
                type=type,
            )

            sent_auth = WorkflowMapping.objects.get(
                table_name__model_name__iexact=model_name,
                workflow_type=type,
                branch_id=branch_id,
            )

            record = ComponentSeparationChildLive.objects.get(
                pk=componentseparationchild_id, branch_id=branch_id
            )
            serializer = ComponentSeparationChildLiveSerializer(record).data

            get_table_name = ModelRegistration.objects.get(
                model_name=model_name, branch_id=branch_id
            )
            serializers = ModelRegistrationSerializer(get_table_name).data

            workflow_mapping = WorkflowMapping.objects.get(
                table_name=get_table_name, workflow_type=type, branch_id=branch_id
            )
            serializers_data = WorkflowMappingSerializer(workflow_mapping).data

            if (
                user_ids_resp is not None
                and sent_auth.send_to_authorized == "False"
                and sent_auth.same_user_authorized == "False"
            ):

                obj = delete_record(
                    request,
                    APP_NAME,
                    "ComponentSeparationChild",
                    componentseparationchild_id,
                )
                return success("Successfully deleted")

            else:
                data = {
                    "ComponentSeparationChild": serializer,
                    "table_data": serializers,
                    "workflow_data": serializers_data,
                }
                return success(data)
        else:
            return error("you have no permission to delete the record")

    except ComponentSeparationChildLive.DoesNotExist:
        return error("Instance does not exist")
    except Exception as e:
        return error(f"An error occurred: {e}")


def view_componentseparationchild_tempdata(componentseparationchild_id):

    try:
        request = get_current_request()
        if not request.user.is_authenticated:
            return error("Login required")

        branch_id = request.user.branch.id

        record = ComponentSeparationChildTemp.objects.get(
            code=componentseparationchild_id, branch_id=branch_id
        )
        serializer = ComponentSeparationChildTempSerializer(record).data

        return success(serializer)

    except Exception as e:
        return error(f"An error occurred: {e}")


def view_componentseparationchild_live(componentseparationchild_id):

    try:
        request = get_current_request()
        if not request.user.is_authenticated:
            return error("Login required")

        branch_id = request.user.branch.id

        record = ComponentSeparationChildLive.objects.get(
            code=componentseparationchild_id, branch_id=branch_id
        )
        serializer = ComponentSeparationChildLiveSerializer(record).data

        return success(serializer)

    except Exception as e:
        return error(f"An error occurred: {e}")


def authorize_request_data_ComponentSeparationChild(table_name, approval_user_id, pk):

    try:
        request = get_current_request()
        if not request.user.is_authenticated:
            return error("Login required")

        branch_id = request.user.branch.id

        get_instance = ComponentSeparationChildTemp.objects.get(
            pk=pk, branch_id=branch_id
        )
        work_flow_type = get_instance.temp_record_type
        req = authorize_request(
            request, table_name, pk, request.user.pk, approval_user_id, work_flow_type
        )
        if req:
            get_instance.temp_status = "unauthorized_sent"
            get_instance.save()

        return success(req)

    except ComponentSeparationChildTemp.DoesNotExist:
        return error("Instance does not exist")
    except Exception as e:
        return error(f"An error occurred: {e}")


def authorize_request_data_delete_ComponentSeparationChild(
    table_name, approval_user_id, pk
):

    try:
        request = get_current_request()
        if not request.user.is_authenticated:
            return error("Login required")

        branch_id = request.user.branch.id

        get_instance = ComponentSeparationChildLive.objects.get(
            pk=pk, branch_id=branch_id
        )

        req = authorize_request(
            request, table_name, pk, request.user.pk, approval_user_id, type="delete"
        )
        if req:
            get_instance.temp_status = "unauthorized_sent"
            get_instance.save()
        return success(req)

    except ComponentSeparationChildTemp.DoesNotExist:
        return error("Instance does not exist")
    except Exception as e:
        return error(f"An error occurred: {e}")


from master.models import *
from blood_bank.models import *


def create_componenttemp(
    blood_group, expiry_date, request_component_unit, blood_components, component_unit
):
    """
    Creates a ComponentTemp instance with the provided data.
        Args:
        blood_group, expiry_date, request_component_unit, blood_components, component_unit: Keyword arguments for ComponentTemp fields.

    Returns:
        dict: Success or error message.
        APP_NAME = __name__.split('.')[0]

    """
    try:
        request = get_current_request()
        if not request.user.is_authenticated:
            return error("Login required")

        branch_id = request.user.branch.id

        data = {
            "blood_group": blood_group,
            "expiry_date": expiry_date,
            "request_component_unit": request_component_unit,
            "blood_components": blood_components,
            "component_unit": component_unit,
        }
        data["code"] = generate_random_id("ABC")

        data["branch"] = branch_id
        data_create = data.copy()
        data_create["code"] = generate_random_id("ABC")
        data_create["temp_record_type"] = "create"
        # Initialize the serializer with the data
        serializer_temp = ComponentTempTempSerializer(data=data_create)
        serializer_live = ComponentTempLiveSerializer(data=data)

        # Validate and save the serializer data
        if serializer_live.is_valid() and serializer_temp.is_valid():
            temp_instance = serializer_temp.save()
            type = temp_instance.temp_record_type

            model_name = "ComponentTemp"
            record_id = temp_instance.pk
            # Call auditing and authorization functions if needed
            is_audit = model_audit(request, APP_NAME, model_name, record_id)
            is_authorization = self_authorization(
                request, APP_NAME, model_name, record_id, type
            )

            user_ids_resp = get_next_user_from_work_flow(
                request, model_name, temp_instance=record_id, type=type
            )
            if user_ids_resp is None:
                return success(f"Successfully created {temp_instance} Temp ")

        else:
            errors = {
                "temp_errors": serializer_temp.errors,
                "live_errors": serializer_live.errors,
            }
            return error(f"Error: {errors}")
    except ValidationError as e:
        return error(f"Validation Error: {e}")
    except Exception as e:
        return error(f"An error occurred: {e}")


def update_componenttemp_temp(
    code,
    type,
    blood_group=None,
    expiry_date=None,
    request_component_unit=None,
    blood_components=None,
    component_unit=None,
):
    """
    Updates a ComponentTemp instance with the provided data.

    Args:
        componenttemp_id (int): ID of the ComponentTemp to update.
        blood_group=None, expiry_date=None, request_component_unit=None, blood_components=None, component_unit=None: Keyword arguments for ComponentTemp fields to update.

    Returns:
        dict: Success or error message.
    """
    try:
        # Get the current request
        request = get_current_request()

        # Check if the user is authenticated
        if not request.user.is_authenticated:
            return error("Login required")

        branch_id = request.user.branch.id

        if is_have_permission(request, APP_NAME, "ComponentTemp", code):

            existing_instance = ComponentTempTemp.objects.filter(code=code).first()

            if existing_instance:
                data = {
                    "blood_group": blood_group,
                    "expiry_date": expiry_date,
                    "request_component_unit": request_component_unit,
                    "blood_components": blood_components,
                    "component_unit": component_unit,
                }
                data["code"] = code

                data["branch"] = branch_id
                data["temp_record_type"] = type
                # Initialize the serializer with the data
                serializer_temp = ComponentTempTempSerializer(
                    existing_instance, data=data
                )

                # Validate and save the serializer data
                if serializer_temp.is_valid():
                    temp_instance = serializer_temp.save()
                    type = temp_instance.temp_record_type

                    model_name = "ComponentTemp"
                    record_id = temp_instance.pk
                    # Call auditing and authorization functions if needed
                    is_audit = model_audit(request, APP_NAME, model_name, record_id)
                    # Call auditing and authorization functions if needed
                    is_authorization = self_authorization(
                        request, APP_NAME, model_name, record_id, type
                    )

                    user_ids_resp = get_next_user_from_work_flow(
                        request, model_name, temp_instance=record_id, type=type
                    )

                    return success(f"Successfully updated {temp_instance} Temp ")

                else:
                    errors = {"temp_errors": serializer_temp.errors}
                    return error(f"Error: {errors}")
            else:
                data = {
                    "blood_group": blood_group,
                    "expiry_date": expiry_date,
                    "request_component_unit": request_component_unit,
                    "blood_components": blood_components,
                    "component_unit": component_unit,
                }
                data["code"] = code

                data["branch"] = branch_id
                data["temp_record_type"] = type
                # Initialize the serializer with the data
                serializer_temp = ComponentTempTempSerializer(data=data)

                # Validate and save the serializer data
                if serializer_temp.is_valid():
                    temp_instance = serializer_temp.save()
                    type = temp_instance.temp_record_type

                    model_name = "ComponentTemp"
                    record_id = temp_instance.pk
                    # Call auditing and authorization functions if needed
                    is_audit = model_audit(request, APP_NAME, model_name, record_id)
                    # Call auditing and authorization functions if needed
                    is_authorization = self_authorization(
                        request, APP_NAME, model_name, record_id, type
                    )

                    user_ids_resp = get_next_user_from_work_flow(
                        request, model_name, temp_instance=record_id, type=type
                    )

                    return success(f"Successfully updated {temp_instance} Temp ")

                else:
                    errors = {"temp_errors": serializer_temp.errors}
                    return error(f"Error: {errors}")
                # return error('No instance found with the provided code to update')

        else:
            return error("you have no permission to update the record")

    except ComponentTempTemp.DoesNotExist:
        return error("Instance does not exist")
    except ValidationError as e:
        return error(f"Validation Error: {e}")
    except Exception as e:
        return error(f"An error occurred: {e}")


def view_componenttemp(componenttemp_id=None):
    """
    Retrieves and serializes a ComponentTemp instance by its ID or all instances if ID is None.

    Args:
        ComponentTemp_id (int, optional): ID of the ComponentTemp to retrieve.

    Returns:
        dict: A success response with the serialized data if found,
              or an error response if an exception occurs.
    """

    try:
        request = get_current_request()
        if not request.user.is_authenticated:
            return error("Login required")

        branch_id = request.user.branch.id

        if componenttemp_id is not None:
            record = ComponentTempTemp.objects.get(
                pk=componenttemp_id, branch_id=branch_id
            )
            serializer = ComponentTempTempSerializer(record).data
        else:
            obj = ComponentTempLive.objects.filter(
                is_deactivate=False, branch_id=branch_id
            )
            mapping = WorkflowMapping.objects.filter(
                branch_id=branch_id, table_name__model_name__exact="ComponentTemp"
            )
            work_flow = WorkflowMappingSerializer(mapping, many=True).data
            obj_pa = get_temp_record(request, APP_NAME, "ComponentTemp").filter(
                ~Q(temp_status="unauthorized_sent")
            )
            obj_wait_auth = get_record_for_authorize(
                str(request.user.pk), str(request.user.branch.pk), "ComponentTemp"
            )
            live_data = ComponentTempLiveSerializer(obj, many=True).data
            temp_data = ComponentTempTempSerializer(obj_pa, many=True).data
            auth_request = AuthorizeRequestSerializer(obj_wait_auth, many=True).data
            serializer = {
                "obj": live_data,
                "obj_pa": temp_data,
                "auth_request": auth_request,
                "work_flow": work_flow,
            }
        return success(serializer)

    except Exception as e:
        return error(f"An error occurred: {e}")


def view_componenttemp_single(code):
    """
    Retrieves and serializes a NoSeriesLinesA instance by its ID or all instances if ID is None.

    Args:
        NoSeriesLinesA_id (int, optional): ID of the NoSeriesLinesA to retrieve.

    Returns:
        dict: A success response with the serialized data if found,
              or an error response if an exception occurs.
    """

    try:
        request = get_current_request()
        if not request.user.is_authenticated:
            return error("Login required")

        branch_id = request.user.branch.id

        record = ComponentTempLive.objects.get(pk=code, branch_id=branch_id)
        serializer = ComponentTempLiveSerializer(record).data

        return success(serializer)

    except Exception as e:
        return error(f"An error occurred: {e}")


def pa_componenttemp(componenttemp_id, model_name):
    """
    Retrieves and serializes a NoSeriesLinesA instance by its ID or all instances if ID is None.

    Args:
        NoSeriesLinesA_id (int, optional): ID of the NoSeriesLinesA to retrieve.

    Returns:
        dict: A success response with the serialized data if found,
              or an error response if an exception occurs.
    """

    try:
        request = get_current_request()
        if not request.user.is_authenticated:
            return error("Login required")

        branch_id = request.user.branch.id

        record = ComponentTempTemp.objects.get(pk=componenttemp_id, branch_id=branch_id)
        serializer = ComponentTempTempSerializer(record).data

        type = record.temp_record_type
        get_table_name = ModelRegistration.objects.filter(
            model_name=model_name, branch_id=branch_id
        ).first()
        serializers = ModelRegistrationSerializer(get_table_name).data

        workflow_mapping = WorkflowMapping.objects.get(
            table_name=get_table_name, workflow_type=type, branch_id=branch_id
        )
        serializers_data = WorkflowMappingSerializer(workflow_mapping).data

        data = {
            "componenttemp": serializer,
            "table_data": serializers,
            "workflow_data": serializers_data,
        }
        return success(data)

    except Exception as e:
        return error(f"An error occurred: {e}")


def delete_componenttemp(componenttemp_id, model_name):
    """
    Deletes a ComponentTemp instance with the given ID.

    Args:
        componenttemp_id (int): ID of the ComponentTemp to delete.

    Returns:
        dict: A success response if deletion is successful,
              or an error response if an exception occurs.
    """

    try:
        request = get_current_request()
        if not request.user.is_authenticated:
            return error("Login required")

        branch_id = request.user.branch.id

        if is_have_permission(request, APP_NAME, "ComponentTemp", componenttemp_id):
            type = "delete"

            is_authorization = self_authorization_for_delete(
                request, APP_NAME, model_name, componenttemp_id, type
            )
            user_ids_resp = get_next_user_from_work_flow(
                request, model_name, temp_instance=componenttemp_id, type=type
            )

            sent_auth = WorkflowMapping.objects.get(
                table_name__model_name__iexact=model_name,
                workflow_type=type,
                branch_id=branch_id,
            )

            record = ComponentTempLive.objects.get(
                pk=componenttemp_id, branch_id=branch_id
            )
            serializer = ComponentTempLiveSerializer(record).data

            get_table_name = ModelRegistration.objects.get(
                model_name=model_name, branch_id=branch_id
            )
            serializers = ModelRegistrationSerializer(get_table_name).data

            workflow_mapping = WorkflowMapping.objects.get(
                table_name=get_table_name, workflow_type=type, branch_id=branch_id
            )
            serializers_data = WorkflowMappingSerializer(workflow_mapping).data

            if (
                user_ids_resp is not None
                and sent_auth.send_to_authorized == "False"
                and sent_auth.same_user_authorized == "False"
            ):

                obj = delete_record(
                    request, APP_NAME, "ComponentTemp", componenttemp_id
                )
                return success("Successfully deleted")

            else:
                data = {
                    "ComponentTemp": serializer,
                    "table_data": serializers,
                    "workflow_data": serializers_data,
                }
                return success(data)
        else:
            return error("you have no permission to delete the record")

    except ComponentTempLive.DoesNotExist:
        return error("Instance does not exist")
    except Exception as e:
        return error(f"An error occurred: {e}")


def view_componenttemp_tempdata(componenttemp_id):

    try:
        request = get_current_request()
        if not request.user.is_authenticated:
            return error("Login required")

        branch_id = request.user.branch.id

        record = ComponentTempTemp.objects.get(
            code=componenttemp_id, branch_id=branch_id
        )
        serializer = ComponentTempTempSerializer(record).data

        return success(serializer)

    except Exception as e:
        return error(f"An error occurred: {e}")


def view_componenttemp_live(componenttemp_id):

    try:
        request = get_current_request()
        if not request.user.is_authenticated:
            return error("Login required")

        branch_id = request.user.branch.id

        record = ComponentTempLive.objects.get(
            code=componenttemp_id, branch_id=branch_id
        )
        serializer = ComponentTempLiveSerializer(record).data

        return success(serializer)

    except Exception as e:
        return error(f"An error occurred: {e}")


def authorize_request_data_ComponentTemp(table_name, approval_user_id, pk):

    try:
        request = get_current_request()
        if not request.user.is_authenticated:
            return error("Login required")

        branch_id = request.user.branch.id

        get_instance = ComponentTempTemp.objects.get(pk=pk, branch_id=branch_id)
        work_flow_type = get_instance.temp_record_type
        req = authorize_request(
            request, table_name, pk, request.user.pk, approval_user_id, work_flow_type
        )
        if req:
            get_instance.temp_status = "unauthorized_sent"
            get_instance.save()

        return success(req)

    except ComponentTempTemp.DoesNotExist:
        return error("Instance does not exist")
    except Exception as e:
        return error(f"An error occurred: {e}")


def authorize_request_data_delete_ComponentTemp(table_name, approval_user_id, pk):

    try:
        request = get_current_request()
        if not request.user.is_authenticated:
            return error("Login required")

        branch_id = request.user.branch.id

        get_instance = ComponentTempLive.objects.get(pk=pk, branch_id=branch_id)

        req = authorize_request(
            request, table_name, pk, request.user.pk, approval_user_id, type="delete"
        )
        if req:
            get_instance.temp_status = "unauthorized_sent"
            get_instance.save()
        return success(req)

    except ComponentTempTemp.DoesNotExist:
        return error("Instance does not exist")
    except Exception as e:
        return error(f"An error occurred: {e}")


from master.models import *


def create_donorregistrations(
    title,
    first_name,
    middle_name,
    last_name,
    age,
    dob,
    gender,
    patient_profile,
    blood_group,
    marital_status,
    father_or_husband_name,
    mother_name,
    mobile_number,
    address,
    referred_by,
    city,
    state,
    country,
    pin_code,
    aadhar_card,
    pan_card,
    next_of_kin,
    next_of_kin_mob_no,
    alternate_contact_number,
    nationality,
    email,
):
    """
    Creates a DonorRegistrations instance with the provided data.
        Args:
        title, first_name, middle_name, last_name, age, dob, gender, patient_profile, blood_group, marital_status, father_or_husband_name, mother_name, mobile_number, address, referred_by, city, state, country, pin_code, aadhar_card, pan_card, next_of_kin, next_of_kin_mob_no, alternate_contact_number, nationality, email: Keyword arguments for DonorRegistrations fields.

    Returns:
        dict: Success or error message.
        APP_NAME = __name__.split('.')[0]

    """
    try:
        request = get_current_request()
        if not request.user.is_authenticated:
            return error("Login required")

        branch_id = request.user.branch.id

        data = {
            "title": title,
            "first_name": first_name,
            "middle_name": middle_name,
            "last_name": last_name,
            "age": age,
            "dob": dob,
            "gender": gender,
            "patient_profile": patient_profile,
            "blood_group": blood_group,
            "marital_status": marital_status,
            "father_or_husband_name": father_or_husband_name,
            "mother_name": mother_name,
            "mobile_number": mobile_number,
            "address": address,
            "referred_by": referred_by,
            "city": city,
            "state": state,
            "country": country,
            "pin_code": pin_code,
            "aadhar_card": aadhar_card,
            "pan_card": pan_card,
            "next_of_kin": next_of_kin,
            "next_of_kin_mob_no": next_of_kin_mob_no,
            "alternate_contact_number": alternate_contact_number,
            "nationality": nationality,
            "email": email,
        }
        data["code"] = generate_random_id("ABC")

        data["branch"] = branch_id
        data_create = data.copy()
        data_create["code"] = generate_random_id("ABC")
        data_create["temp_record_type"] = "create"
        # Initialize the serializer with the data
        serializer_temp = DonorRegistrationsTempSerializer(data=data_create)
        serializer_live = DonorRegistrationsLiveSerializer(data=data)

        # Validate and save the serializer data
        print("serializer_live.is_valid()", serializer_live.is_valid())
        print("serializer_temp.is_valid()", serializer_temp.is_valid())

        if serializer_live.is_valid() and serializer_temp.is_valid():
            temp_instance = serializer_temp.save()
            type = temp_instance.temp_record_type

            model_name = "DonorRegistrations"
            record_id = temp_instance.pk
            # Call auditing and authorization functions if needed
            is_audit = model_audit(request, APP_NAME, model_name, record_id)
            is_authorization = self_authorization(
                request, APP_NAME, model_name, record_id, type
            )

            user_ids_resp = get_next_user_from_work_flow(
                request, model_name, temp_instance=record_id, type=type
            )
            if user_ids_resp is None:
                return success(f"Successfully created {temp_instance} Temp ")

        else:
            errors = {
                "temp_errors": serializer_temp.errors,
                "live_errors": serializer_live.errors,
            }
            return error(f"Error: {errors}")
    except ValidationError as e:
        return error(f"Validation Error: {e}")
    except Exception as e:
        return error(f"An error occurred: {e}")


def update_donorregistrations_temp(
    code,
    type,
    title=None,
    first_name=None,
    middle_name=None,
    last_name=None,
    age=None,
    dob=None,
    gender=None,
    patient_profile=None,
    blood_group=None,
    marital_status=None,
    father_or_husband_name=None,
    mother_name=None,
    mobile_number=None,
    address=None,
    referred_by=None,
    city=None,
    state=None,
    country=None,
    pin_code=None,
    aadhar_card=None,
    pan_card=None,
    next_of_kin=None,
    next_of_kin_mob_no=None,
    alternate_contact_number=None,
    nationality=None,
    email=None,
):
    """
    Updates a DonorRegistrations instance with the provided data.

    Args:
        donorregistrations_id (int): ID of the DonorRegistrations to update.
        title=None, first_name=None, middle_name=None, last_name=None, age=None, dob=None, gender=None, patient_profile=None, blood_group=None, marital_status=None, father_or_husband_name=None, mother_name=None, mobile_number=None, address=None, referred_by=None, city=None, state=None, country=None, pin_code=None, aadhar_card=None, pan_card=None, next_of_kin=None, next_of_kin_mob_no=None, alternate_contact_number=None, nationality=None, email=None: Keyword arguments for DonorRegistrations fields to update.

    Returns:
        dict: Success or error message.
    """
    try:
        # Get the current request
        request = get_current_request()

        # Check if the user is authenticated
        if not request.user.is_authenticated:
            return error("Login required")

        branch_id = request.user.branch.id

        if is_have_permission(request, APP_NAME, "DonorRegistrations", code):

            existing_instance = DonorRegistrationsTemp.objects.filter(code=code).first()

            if existing_instance:
                data = {
                    "title": title,
                    "first_name": first_name,
                    "middle_name": middle_name,
                    "last_name": last_name,
                    "age": age,
                    "dob": dob,
                    "gender": gender,
                    "patient_profile": patient_profile,
                    "blood_group": blood_group,
                    "marital_status": marital_status,
                    "father_or_husband_name": father_or_husband_name,
                    "mother_name": mother_name,
                    "mobile_number": mobile_number,
                    "address": address,
                    "referred_by": referred_by,
                    "city": city,
                    "state": state,
                    "country": country,
                    "pin_code": pin_code,
                    "aadhar_card": aadhar_card,
                    "pan_card": pan_card,
                    "next_of_kin": next_of_kin,
                    "next_of_kin_mob_no": next_of_kin_mob_no,
                    "alternate_contact_number": alternate_contact_number,
                    "nationality": nationality,
                    "email": email,
                }
                data["code"] = code

                data["branch"] = branch_id
                data["temp_record_type"] = type
                # Initialize the serializer with the data
                serializer_temp = DonorRegistrationsTempSerializer(
                    existing_instance, data=data
                )

                # Validate and save the serializer data
                if serializer_temp.is_valid():
                    temp_instance = serializer_temp.save()
                    type = temp_instance.temp_record_type

                    model_name = "DonorRegistrations"
                    record_id = temp_instance.pk
                    # Call auditing and authorization functions if needed
                    is_audit = model_audit(request, APP_NAME, model_name, record_id)
                    # Call auditing and authorization functions if needed
                    is_authorization = self_authorization(
                        request, APP_NAME, model_name, record_id, type
                    )

                    user_ids_resp = get_next_user_from_work_flow(
                        request, model_name, temp_instance=record_id, type=type
                    )

                    return success(f"Successfully updated {temp_instance} Temp ")

                else:
                    errors = {"temp_errors": serializer_temp.errors}
                    return error(f"Error: {errors}")
            else:
                data = {
                    "title": title,
                    "first_name": first_name,
                    "middle_name": middle_name,
                    "last_name": last_name,
                    "age": age,
                    "dob": dob,
                    "gender": gender,
                    "patient_profile": patient_profile,
                    "blood_group": blood_group,
                    "marital_status": marital_status,
                    "father_or_husband_name": father_or_husband_name,
                    "mother_name": mother_name,
                    "mobile_number": mobile_number,
                    "address": address,
                    "referred_by": referred_by,
                    "city": city,
                    "state": state,
                    "country": country,
                    "pin_code": pin_code,
                    "aadhar_card": aadhar_card,
                    "pan_card": pan_card,
                    "next_of_kin": next_of_kin,
                    "next_of_kin_mob_no": next_of_kin_mob_no,
                    "alternate_contact_number": alternate_contact_number,
                    "nationality": nationality,
                    "email": email,
                }
                data["code"] = code

                data["branch"] = branch_id
                data["temp_record_type"] = type
                # Initialize the serializer with the data
                serializer_temp = DonorRegistrationsTempSerializer(data=data)

                # Validate and save the serializer data
                if serializer_temp.is_valid():
                    temp_instance = serializer_temp.save()
                    type = temp_instance.temp_record_type

                    model_name = "DonorRegistrations"
                    record_id = temp_instance.pk
                    # Call auditing and authorization functions if needed
                    is_audit = model_audit(request, APP_NAME, model_name, record_id)
                    # Call auditing and authorization functions if needed
                    is_authorization = self_authorization(
                        request, APP_NAME, model_name, record_id, type
                    )

                    user_ids_resp = get_next_user_from_work_flow(
                        request, model_name, temp_instance=record_id, type=type
                    )

                    return success(f"Successfully updated {temp_instance} Temp ")

                else:
                    errors = {"temp_errors": serializer_temp.errors}
                    return error(f"Error: {errors}")
                # return error('No instance found with the provided code to update')

        else:
            return error("you have no permission to update the record")

    except DonorRegistrationsTemp.DoesNotExist:
        return error("Instance does not exist")
    except ValidationError as e:
        return error(f"Validation Error: {e}")
    except Exception as e:
        return error(f"An error occurred: {e}")


def view_donorregistrations(donorregistrations_id=None, bloodstack=None):
    """
    Retrieves and serializes a DonorRegistrations instance by its ID or all instances if ID is None.

    Args:
        DonorRegistrations_id (int, optional): ID of the DonorRegistrations to retrieve.

    Returns:
        dict: A success response with the serialized data if found,
              or an error response if an exception occurs.
    """

    try:
        request = get_current_request()
        if not request.user.is_authenticated:
            return error("Login required")

        branch_id = request.user.branch.id

        if donorregistrations_id is not None:
            record = DonorRegistrationsTemp.objects.get(
                pk=donorregistrations_id, branch_id=branch_id
            )
            serializer = DonorRegistrationsTempSerializer(record).data
        elif bloodstack == True:
            obj = DonorRegistrationsLive.objects.filter(
                is_deactivate=False, branch_id=branch_id
            )
            serializer = DonorRegistrationsLiveViewSerializer(obj, many=True).data
        else:
            obj = DonorRegistrationsLive.objects.filter(
                is_deactivate=False, branch_id=branch_id
            )
            mapping = WorkflowMapping.objects.filter(
                branch_id=branch_id, table_name__model_name__exact="DonorRegistrations"
            )
            work_flow = WorkflowMappingSerializer(mapping, many=True).data
            obj_pa = get_temp_record(request, APP_NAME, "DonorRegistrations").filter(
                ~Q(temp_status="unauthorized_sent")
            )
            obj_wait_auth = get_record_for_authorize(
                str(request.user.pk), str(request.user.branch.pk), "DonorRegistrations"
            )
            live_data = DonorRegistrationsLiveSerializer(obj, many=True).data
            temp_data = DonorRegistrationsTempSerializer(obj_pa, many=True).data
            auth_request = AuthorizeRequestSerializer(obj_wait_auth, many=True).data
            serializer = {
                "obj": live_data,
                "obj_pa": temp_data,
                "auth_request": auth_request,
                "work_flow": work_flow,
            }
        return success(serializer)

    except Exception as e:
        return error(f"An error occurred: {e}")


def view_donorregistrations_single(code):
    """
    Retrieves and serializes a NoSeriesLinesA instance by its ID or all instances if ID is None.

    Args:
        NoSeriesLinesA_id (int, optional): ID of the NoSeriesLinesA to retrieve.

    Returns:
        dict: A success response with the serialized data if found,
              or an error response if an exception occurs.
    """

    try:
        request = get_current_request()
        if not request.user.is_authenticated:
            return error("Login required")

        branch_id = request.user.branch.id

        record = DonorRegistrationsLive.objects.get(pk=code, branch_id=branch_id)
        serializer = DonorRegistrationsLiveSerializer(record).data

        return success(serializer)

    except Exception as e:
        return error(f"An error occurred: {e}")


def pa_donorregistrations(donorregistrations_id, model_name):
    """
    Retrieves and serializes a NoSeriesLinesA instance by its ID or all instances if ID is None.

    Args:
        NoSeriesLinesA_id (int, optional): ID of the NoSeriesLinesA to retrieve.

    Returns:
        dict: A success response with the serialized data if found,
              or an error response if an exception occurs.
    """

    try:
        request = get_current_request()
        if not request.user.is_authenticated:
            return error("Login required")

        branch_id = request.user.branch.id

        record = DonorRegistrationsTemp.objects.get(
            pk=donorregistrations_id, branch_id=branch_id
        )
        serializer = DonorRegistrationsTempSerializer(record).data

        type = record.temp_record_type
        get_table_name = ModelRegistration.objects.filter(
            model_name=model_name, branch_id=branch_id
        ).first()
        serializers = ModelRegistrationSerializer(get_table_name).data

        workflow_mapping = WorkflowMapping.objects.get(
            table_name=get_table_name, workflow_type=type, branch_id=branch_id
        )
        serializers_data = WorkflowMappingSerializer(workflow_mapping).data

        data = {
            "donorregistrations": serializer,
            "table_data": serializers,
            "workflow_data": serializers_data,
        }
        return success(data)

    except Exception as e:
        return error(f"An error occurred: {e}")


def delete_donorregistrations(donorregistrations_id, model_name):
    """
    Deletes a DonorRegistrations instance with the given ID.

    Args:
        donorregistrations_id (int): ID of the DonorRegistrations to delete.

    Returns:
        dict: A success response if deletion is successful,
              or an error response if an exception occurs.
    """

    try:
        request = get_current_request()
        if not request.user.is_authenticated:
            return error("Login required")

        branch_id = request.user.branch.id

        if is_have_permission(
            request, APP_NAME, "DonorRegistrations", donorregistrations_id
        ):
            type = "delete"

            is_authorization = self_authorization_for_delete(
                request, APP_NAME, model_name, donorregistrations_id, type
            )
            user_ids_resp = get_next_user_from_work_flow(
                request, model_name, temp_instance=donorregistrations_id, type=type
            )

            sent_auth = WorkflowMapping.objects.get(
                table_name__model_name__iexact=model_name,
                workflow_type=type,
                branch_id=branch_id,
            )

            record = DonorRegistrationsLive.objects.get(
                pk=donorregistrations_id, branch_id=branch_id
            )
            serializer = DonorRegistrationsLiveSerializer(record).data

            get_table_name = ModelRegistration.objects.get(
                model_name=model_name, branch_id=branch_id
            )
            serializers = ModelRegistrationSerializer(get_table_name).data

            workflow_mapping = WorkflowMapping.objects.get(
                table_name=get_table_name, workflow_type=type, branch_id=branch_id
            )
            serializers_data = WorkflowMappingSerializer(workflow_mapping).data

            if (
                user_ids_resp is not None
                and sent_auth.send_to_authorized == "False"
                and sent_auth.same_user_authorized == "False"
            ):

                obj = delete_record(
                    request, APP_NAME, "DonorRegistrations", donorregistrations_id
                )
                return success("Successfully deleted")

            else:
                data = {
                    "DonorRegistrations": serializer,
                    "table_data": serializers,
                    "workflow_data": serializers_data,
                }
                return success(data)
        else:
            return error("you have no permission to delete the record")

    except DonorRegistrationsLive.DoesNotExist:
        return error("Instance does not exist")
    except Exception as e:
        return error(f"An error occurred: {e}")


def view_donorregistrations_tempdata(donorregistrations_id):

    try:
        request = get_current_request()
        if not request.user.is_authenticated:
            return error("Login required")

        branch_id = request.user.branch.id

        record = DonorRegistrationsTemp.objects.get(
            code=donorregistrations_id, branch_id=branch_id
        )
        serializer = DonorRegistrationsTempSerializer(record).data

        return success(serializer)

    except Exception as e:
        return error(f"An error occurred: {e}")


def view_donorregistrations_live(donorregistrations_id):

    try:
        request = get_current_request()
        if not request.user.is_authenticated:
            return error("Login required")

        branch_id = request.user.branch.id

        record = DonorRegistrationsLive.objects.get(
            code=donorregistrations_id, branch_id=branch_id
        )
        serializer = DonorRegistrationsLiveSerializer(record).data

        return success(serializer)

    except Exception as e:
        return error(f"An error occurred: {e}")


def authorize_request_data_DonorRegistrations(table_name, approval_user_id, pk):

    try:
        request = get_current_request()
        if not request.user.is_authenticated:
            return error("Login required")

        branch_id = request.user.branch.id

        get_instance = DonorRegistrationsTemp.objects.get(pk=pk, branch_id=branch_id)
        work_flow_type = get_instance.temp_record_type
        req = authorize_request(
            request, table_name, pk, request.user.pk, approval_user_id, work_flow_type
        )
        if req:
            get_instance.temp_status = "unauthorized_sent"
            get_instance.save()

        return success(req)

    except DonorRegistrationsTemp.DoesNotExist:
        return error("Instance does not exist")
    except Exception as e:
        return error(f"An error occurred: {e}")


def authorize_request_data_delete_DonorRegistrations(table_name, approval_user_id, pk):

    try:
        request = get_current_request()
        if not request.user.is_authenticated:
            return error("Login required")

        branch_id = request.user.branch.id

        get_instance = DonorRegistrationsLive.objects.get(pk=pk, branch_id=branch_id)

        req = authorize_request(
            request, table_name, pk, request.user.pk, approval_user_id, type="delete"
        )
        if req:
            get_instance.temp_status = "unauthorized_sent"
            get_instance.save()
        return success(req)

    except DonorRegistrationsTemp.DoesNotExist:
        return error("Instance does not exist")
    except Exception as e:
        return error(f"An error occurred: {e}")


from blood_bank.models import *


def create_donorvisit(date, donor_id, donor_type):
    """
    Creates a DonorVisit instance with the provided data.
        Args:
        donor_visit_id, date, donor_id, donor_type: Keyword arguments for DonorVisit fields.

    Returns:
        dict: Success or error message.
        APP_NAME = __name__.split('.')[0]

    """
    try:
        request = get_current_request()
        if not request.user.is_authenticated:
            return error("Login required")
        print(
            "==============",
        )
        branch_id = request.user.branch.id
        print("hiiiiiiiiiiiiiiiiiiiiiiiiii", donor_id, donor_type, date)
        data = {
            "donor_visit_id": generate_random_id("ABC"),
            "date": date,
            "donor_id": donor_id,
            "donor_type": donor_type,
        }
        data["code"] = generate_random_id("ABC")

        data["branch"] = branch_id
        data_create = data.copy()
        data_create["code"] = generate_random_id("ABC")
        data_create["temp_record_type"] = "create"
        # Initialize the serializer with the data
        serializer_temp = DonorVisitTempSerializer(data=data_create)
        serializer_live = DonorVisitLiveSerializer(data=data)

        # Validate and save the serializer data
        print("serializer_live.is_valid()", serializer_live.is_valid())
        print("serializer_temp.is_valid()", serializer_temp.is_valid())
        if serializer_live.is_valid() and serializer_temp.is_valid():
            temp_instance = serializer_temp.save()
            type = temp_instance.temp_record_type

            model_name = "DonorVisit"
            record_id = temp_instance.pk
            # Call auditing and authorization functions if needed
            is_audit = model_audit(request, APP_NAME, model_name, record_id)
            is_authorization = self_authorization(
                request, APP_NAME, model_name, record_id, type
            )

            user_ids_resp = get_next_user_from_work_flow(
                request, model_name, temp_instance=record_id, type=type
            )
            if user_ids_resp is None:
                return success(temp_instance)
                print("seccess", temp_instance)

        else:
            errors = {
                "temp_errors": serializer_temp.errors,
                "live_errors": serializer_live.errors,
            }
            return error(f"Error: {errors}")
    except ValidationError as e:
        return error(f"Validation Error: {e}")
    except Exception as e:
        return error(f"An error occurred: {e}")


def update_donorvisit_temp(
    code, type, donor_visit_id=None, date=None, donor_id=None, donor_type=None
):
    """
    Updates a DonorVisit instance with the provided data.

    Args:
        donorvisit_id (int): ID of the DonorVisit to update.
        donor_visit_id=None, date=None, donor_id=None, donor_type=None: Keyword arguments for DonorVisit fields to update.

    Returns:
        dict: Success or error message.
    """
    try:
        # Get the current request
        request = get_current_request()

        # Check if the user is authenticated
        if not request.user.is_authenticated:
            return error("Login required")

        branch_id = request.user.branch.id

        if is_have_permission(request, APP_NAME, "DonorVisit", code):

            existing_instance = DonorVisitTemp.objects.filter(code=code).first()

            if existing_instance:
                data = {
                    "donor_visit_id": donor_visit_id,
                    "date": date,
                    "donor_id": donor_id,
                    "donor_type": donor_type,
                }
                data["code"] = code

                data["branch"] = branch_id
                data["temp_record_type"] = type
                # Initialize the serializer with the data
                serializer_temp = DonorVisitTempSerializer(existing_instance, data=data)

                # Validate and save the serializer data
                if serializer_temp.is_valid():
                    temp_instance = serializer_temp.save()
                    type = temp_instance.temp_record_type

                    model_name = "DonorVisit"
                    record_id = temp_instance.pk
                    # Call auditing and authorization functions if needed
                    is_audit = model_audit(request, APP_NAME, model_name, record_id)
                    # Call auditing and authorization functions if needed
                    is_authorization = self_authorization(
                        request, APP_NAME, model_name, record_id, type
                    )

                    user_ids_resp = get_next_user_from_work_flow(
                        request, model_name, temp_instance=record_id, type=type
                    )

                    return success(f"Successfully updated {temp_instance} Temp ")

                else:
                    errors = {"temp_errors": serializer_temp.errors}
                    return error(f"Error: {errors}")
            else:
                data = {
                    "donor_visit_id": donor_visit_id,
                    "date": date,
                    "donor_id": donor_id,
                    "donor_type": donor_type,
                }
                data["code"] = code

                data["branch"] = branch_id
                data["temp_record_type"] = type
                # Initialize the serializer with the data
                serializer_temp = DonorVisitTempSerializer(data=data)

                # Validate and save the serializer data
                if serializer_temp.is_valid():
                    temp_instance = serializer_temp.save()
                    type = temp_instance.temp_record_type

                    model_name = "DonorVisit"
                    record_id = temp_instance.pk
                    # Call auditing and authorization functions if needed
                    is_audit = model_audit(request, APP_NAME, model_name, record_id)
                    # Call auditing and authorization functions if needed
                    is_authorization = self_authorization(
                        request, APP_NAME, model_name, record_id, type
                    )

                    user_ids_resp = get_next_user_from_work_flow(
                        request, model_name, temp_instance=record_id, type=type
                    )

                    return success(f"Successfully updated {temp_instance} Temp ")

                else:
                    errors = {"temp_errors": serializer_temp.errors}
                    return error(f"Error: {errors}")
                # return error('No instance found with the provided code to update')

        else:
            return error("you have no permission to update the record")

    except DonorVisitTemp.DoesNotExist:
        return error("Instance does not exist")
    except ValidationError as e:
        return error(f"Validation Error: {e}")
    except Exception as e:
        return error(f"An error occurred: {e}")


def view_donorvisit(
    donorvisit_id=None,
    palenlet=None,
    whole=None,
):
    """
    Retrieves and serializes a DonorVisit instance by its ID or all instances if ID is None.

    Args:
        DonorVisit_id (int, optional): ID of the DonorVisit to retrieve.

    Returns:
        dict: A success response with the serialized data if found,
              or an error response if an exception occurs.
    """

    try:
        request = get_current_request()
        if not request.user.is_authenticated:
            return error("Login required")

        branch_id = request.user.branch.id

        if donorvisit_id is not None:
            record = DonorVisitTemp.objects.get(pk=donorvisit_id, branch_id=branch_id)
            serializer = DonorVisitTempSerializer(record).data
        elif palenlet == True:
            plate_pending_accepted_list = DonorVisitLive.objects.filter(
                screen_status="accepted",
                is_deactivate=False,
                branch_id=branch_id,
                donor_type="ABCHU6O0RO8",
            )
            serializer = DonorVisitLiveViewSerializer(
                plate_pending_accepted_list, many=True
            ).data
        elif whole == True:
            whole_pending_accepted_list = DonorVisitLive.objects.filter(
                screen_status="accepted",
                is_deactivate=False,
                branch_id=branch_id,
                donor_type="ABC631831C0",
            )
            serializer = DonorVisitLiveViewSerializer(
                whole_pending_accepted_list, many=True
            ).data
        else:
            obj = DonorVisitLive.objects.filter(
                is_deactivate=False, branch_id=branch_id
            )
            pending_donor_list = DonorVisitLive.objects.filter(
                screen_status="pending", is_deactivate=False, branch_id=branch_id
            )
            approve_donor_list = DonorVisitLive.objects.filter(
                screen_status="accepted", is_deactivate=False, branch_id=branch_id
            )
            wait_result_list = DonorVisitLive.objects.filter(
                screen_status="collected", is_deactivate=False, branch_id=branch_id
            )
            reject_donor_list = DonorVisitLive.objects.filter(
                screen_status="rejected", is_deactivate=False, branch_id=branch_id
            )

            result_entry = DonorVisitLive.objects.filter(
                screen_status="result_entered", is_deactivate=False, branch_id=branch_id
            )

            mapping = WorkflowMapping.objects.filter(
                branch_id=branch_id, table_name__model_name__exact="DonorVisit"
            )
            work_flow = WorkflowMappingSerializer(mapping, many=True).data
            obj_pa = get_temp_record(request, APP_NAME, "DonorVisit").filter(
                ~Q(temp_status="unauthorized_sent")
            )
            obj_wait_auth = get_record_for_authorize(
                str(request.user.pk), str(request.user.branch.pk), "DonorVisit"
            )
            live_data = DonorVisitLiveSerializer(obj, many=True).data
            pending_donor = DonorVisitLiveViewSerializer(
                pending_donor_list, many=True
            ).data
            approve_donor = DonorVisitLiveViewSerializer(
                approve_donor_list, many=True
            ).data
            wait_result = DonorVisitLiveViewSerializer(wait_result_list, many=True).data
            reject_donor = DonorVisitLiveViewSerializer(
                reject_donor_list, many=True
            ).data

            result_entry = DonorVisitLiveViewSerializer(result_entry, many=True).data

            temp_data = DonorVisitTempSerializer(obj_pa, many=True).data
            auth_request = AuthorizeRequestSerializer(obj_wait_auth, many=True).data
            serializer = {
                "obj": live_data,
                "pending_donor": pending_donor,
                "approve_donor": approve_donor,
                "wait_result": wait_result,
                "reject_donor": reject_donor,
                "result_entry": result_entry,
                "obj_pa": temp_data,
                "auth_request": auth_request,
                "work_flow": work_flow,
            }
        return success(serializer)

    except Exception as e:
        return error(f"An error occurred: {e}")


def view_donorvisit_single(code, donor=None):
    """
    Retrieves and serializes a NoSeriesLinesA instance by its ID or all instances if ID is None.

    Args:
        NoSeriesLinesA_id (int, optional): ID of the NoSeriesLinesA to retrieve.

    Returns:
        dict: A success response with the serialized data if found,
              or an error response if an exception occurs.
    """

    try:
        request = get_current_request()
        if not request.user.is_authenticated:
            return error("Login required")

        branch_id = request.user.branch.id

        if donor == True:
            record = DonorVisitLive.objects.get(pk=code, branch_id=branch_id)
            serializer = DonorVisitLiveViewSerializer(record).data
        else:
            record = DonorVisitLive.objects.get(pk=code, branch_id=branch_id)
            serializer = DonorVisitLiveSerializer(record).data

        return success(serializer)

    except Exception as e:
        return error(f"An error occurred: {e}")


def pa_donorvisit(donorvisit_id, model_name):
    """
    Retrieves and serializes a NoSeriesLinesA instance by its ID or all instances if ID is None.

    Args:
        NoSeriesLinesA_id (int, optional): ID of the NoSeriesLinesA to retrieve.

    Returns:
        dict: A success response with the serialized data if found,
              or an error response if an exception occurs.
    """

    try:
        request = get_current_request()
        if not request.user.is_authenticated:
            return error("Login required")

        branch_id = request.user.branch.id

        record = DonorVisitTemp.objects.get(pk=donorvisit_id, branch_id=branch_id)
        serializer = DonorVisitTempSerializer(record).data

        type = record.temp_record_type
        get_table_name = ModelRegistration.objects.filter(
            model_name=model_name, branch_id=branch_id
        ).first()
        serializers = ModelRegistrationSerializer(get_table_name).data

        workflow_mapping = WorkflowMapping.objects.get(
            table_name=get_table_name, workflow_type=type, branch_id=branch_id
        )
        serializers_data = WorkflowMappingSerializer(workflow_mapping).data

        data = {
            "donorvisit": serializer,
            "table_data": serializers,
            "workflow_data": serializers_data,
        }
        return success(data)

    except Exception as e:
        return error(f"An error occurred: {e}")


def delete_donorvisit(donorvisit_id, model_name):
    """
    Deletes a DonorVisit instance with the given ID.

    Args:
        donorvisit_id (int): ID of the DonorVisit to delete.

    Returns:
        dict: A success response if deletion is successful,
              or an error response if an exception occurs.
    """

    try:
        request = get_current_request()
        if not request.user.is_authenticated:
            return error("Login required")

        branch_id = request.user.branch.id

        if is_have_permission(request, APP_NAME, "DonorVisit", donorvisit_id):
            type = "delete"

            is_authorization = self_authorization_for_delete(
                request, APP_NAME, model_name, donorvisit_id, type
            )
            user_ids_resp = get_next_user_from_work_flow(
                request, model_name, temp_instance=donorvisit_id, type=type
            )

            sent_auth = WorkflowMapping.objects.get(
                table_name__model_name__iexact=model_name,
                workflow_type=type,
                branch_id=branch_id,
            )

            record = DonorVisitLive.objects.get(pk=donorvisit_id, branch_id=branch_id)
            serializer = DonorVisitLiveSerializer(record).data

            get_table_name = ModelRegistration.objects.get(
                model_name=model_name, branch_id=branch_id
            )
            serializers = ModelRegistrationSerializer(get_table_name).data

            workflow_mapping = WorkflowMapping.objects.get(
                table_name=get_table_name, workflow_type=type, branch_id=branch_id
            )
            serializers_data = WorkflowMappingSerializer(workflow_mapping).data

            if (
                user_ids_resp is not None
                and sent_auth.send_to_authorized == "False"
                and sent_auth.same_user_authorized == "False"
            ):

                obj = delete_record(request, APP_NAME, "DonorVisit", donorvisit_id)
                return success("Successfully deleted")

            else:
                data = {
                    "DonorVisit": serializer,
                    "table_data": serializers,
                    "workflow_data": serializers_data,
                }
                return success(data)
        else:
            return error("you have no permission to delete the record")

    except DonorVisitLive.DoesNotExist:
        return error("Instance does not exist")
    except Exception as e:
        return error(f"An error occurred: {e}")


def view_donorvisit_tempdata(donorvisit_id):

    try:
        request = get_current_request()
        if not request.user.is_authenticated:
            return error("Login required")

        branch_id = request.user.branch.id

        record = DonorVisitTemp.objects.get(code=donorvisit_id, branch_id=branch_id)
        serializer = DonorVisitTempSerializer(record).data

        return success(serializer)

    except Exception as e:
        return error(f"An error occurred: {e}")


def view_donorvisit_live(donorvisit_id):

    try:
        request = get_current_request()
        if not request.user.is_authenticated:
            return error("Login required")

        branch_id = request.user.branch.id

        record = DonorVisitLive.objects.get(code=donorvisit_id, branch_id=branch_id)
        serializer = DonorVisitLiveSerializer(record).data

        return success(serializer)

    except Exception as e:
        return error(f"An error occurred: {e}")


def authorize_request_data_DonorVisit(table_name, approval_user_id, pk):

    try:
        request = get_current_request()
        if not request.user.is_authenticated:
            return error("Login required")

        branch_id = request.user.branch.id

        get_instance = DonorVisitTemp.objects.get(pk=pk, branch_id=branch_id)
        work_flow_type = get_instance.temp_record_type
        req = authorize_request(
            request, table_name, pk, request.user.pk, approval_user_id, work_flow_type
        )
        if req:
            get_instance.temp_status = "unauthorized_sent"
            get_instance.save()

        return success(req)

    except DonorVisitTemp.DoesNotExist:
        return error("Instance does not exist")
    except Exception as e:
        return error(f"An error occurred: {e}")


def authorize_request_data_delete_DonorVisit(table_name, approval_user_id, pk):

    try:
        request = get_current_request()
        if not request.user.is_authenticated:
            return error("Login required")

        branch_id = request.user.branch.id

        get_instance = DonorVisitLive.objects.get(pk=pk, branch_id=branch_id)

        req = authorize_request(
            request, table_name, pk, request.user.pk, approval_user_id, type="delete"
        )
        if req:
            get_instance.temp_status = "unauthorized_sent"
            get_instance.save()
        return success(req)

    except DonorVisitTemp.DoesNotExist:
        return error("Instance does not exist")
    except Exception as e:
        return error(f"An error occurred: {e}")


from registration.models import *
from master.models import *
from blood_bank.models import *


def create_externalbloodrequest(
    uhid,
    request1,
    blood_components,
    unit_of_blood,
    previous_trans,
    hospital_name,
    doctor_in_charge,
    hospital_mob_no,
    purpose,
    received_blood_unit=None,
):
    """
    Creates a ExternalBloodRequest instance with the provided data.
        Args:
        request_id, uhid, blood_group, request, blood_components, unit_of_blood, previous_trans, hospital_name, doctor_in_charge, hospital_mob_no, purpose, received_blood_unit: Keyword arguments for ExternalBloodRequest fields.

    Returns:
        dict: Success or error message.
        APP_NAME = __name__.split('.')[0]

    """
    try:

        request = get_current_request()
        if not request.user.is_authenticated:
            return error("Login required")

        branch_id = request.user.branch.id
        record2 = PatientsRegistrationsAllInOneLive.objects.filter(
            uhid=uhid, branch_id=branch_id
        ).last()

        data = {
            "request_id": generate_random_id("ABC"),
            "uhid": record2.code,
            "blood_group": record2.blood_group.code,
            "request": request1,
            "blood_components": blood_components,
            "unit_of_blood": unit_of_blood,
            "previous_trans": previous_trans,
            "hospital_name": hospital_name,
            "doctor_in_charge": doctor_in_charge,
            "hospital_mob_no": hospital_mob_no,
            "purpose": purpose,
            "request_date": dt.now(),
            "received_blood_unit": received_blood_unit,
        }
        data["code"] = generate_random_id("ABC")

        data["branch"] = branch_id
        data_create = data.copy()
        data_create["code"] = generate_random_id("ABC")
        data_create["temp_record_type"] = "create"
        # Initialize the serializer with the data
        serializer_temp = ExternalBloodRequestTempSerializer(data=data_create)
        serializer_live = ExternalBloodRequestLiveSerializer(data=data)

        # Validate and save the serializer data
        print("serializer_live.is_valid()", serializer_live.is_valid())
        print("serializer_temp.is_valid()", serializer_temp.is_valid())
        if serializer_live.is_valid() and serializer_temp.is_valid():
            temp_instance = serializer_temp.save()
            type = temp_instance.temp_record_type

            model_name = "ExternalBloodRequest"
            record_id = temp_instance.pk
            # Call auditing and authorization functions if needed
            is_audit = model_audit(request, APP_NAME, model_name, record_id)
            is_authorization = self_authorization(
                request, APP_NAME, model_name, record_id, type
            )

            user_ids_resp = get_next_user_from_work_flow(
                request, model_name, temp_instance=record_id, type=type
            )
            if user_ids_resp is None:
                return success(f"Successfully created {temp_instance} Temp ")

        else:
            errors = {
                "temp_errors": serializer_temp.errors,
                "live_errors": serializer_live.errors,
            }
            return error(f"Error: {errors}")
    except ValidationError as e:
        return error(f"Validation Error: {e}")
    except Exception as e:
        return error(f"An error occurred: {e}")


def update_externalbloodrequest_temp(
    code,
    type,
    request_id=None,
    uhid=None,
    blood_group=None,
    request=None,
    blood_components=None,
    unit_of_blood=None,
    previous_trans=None,
    hospital_name=None,
    doctor_in_charge=None,
    hospital_mob_no=None,
    purpose=None,
    received_blood_unit=None,
):
    """
    Updates a ExternalBloodRequest instance with the provided data.

    Args:
        externalbloodrequest_id (int): ID of the ExternalBloodRequest to update.
        request_id=None, uhid=None, blood_group=None, request=None, blood_components=None, unit_of_blood=None, previous_trans=None, hospital_name=None, doctor_in_charge=None, hospital_mob_no=None, purpose=None, received_blood_unit=None: Keyword arguments for ExternalBloodRequest fields to update.

    Returns:
        dict: Success or error message.
    """
    try:
        # Get the current request
        request = get_current_request()

        # Check if the user is authenticated
        if not request.user.is_authenticated:
            return error("Login required")

        branch_id = request.user.branch.id

        if is_have_permission(request, APP_NAME, "ExternalBloodRequest", code):

            existing_instance = ExternalBloodRequestTemp.objects.filter(
                code=code
            ).first()

            if existing_instance:
                data = {
                    "request_id": request_id,
                    "uhid": uhid,
                    "blood_group": blood_group,
                    "request": request,
                    "blood_components": blood_components,
                    "unit_of_blood": unit_of_blood,
                    "previous_trans": previous_trans,
                    "hospital_name": hospital_name,
                    "doctor_in_charge": doctor_in_charge,
                    "hospital_mob_no": hospital_mob_no,
                    "purpose": purpose,
                    "received_blood_unit": received_blood_unit,
                }
                data["code"] = code

                data["branch"] = branch_id
                data["temp_record_type"] = type
                # Initialize the serializer with the data
                serializer_temp = ExternalBloodRequestTempSerializer(
                    existing_instance, data=data
                )

                # Validate and save the serializer data
                if serializer_temp.is_valid():
                    temp_instance = serializer_temp.save()
                    type = temp_instance.temp_record_type

                    model_name = "ExternalBloodRequest"
                    record_id = temp_instance.pk
                    # Call auditing and authorization functions if needed
                    is_audit = model_audit(request, APP_NAME, model_name, record_id)
                    # Call auditing and authorization functions if needed
                    is_authorization = self_authorization(
                        request, APP_NAME, model_name, record_id, type
                    )

                    user_ids_resp = get_next_user_from_work_flow(
                        request, model_name, temp_instance=record_id, type=type
                    )

                    return success(f"Successfully updated {temp_instance} Temp ")

                else:
                    errors = {"temp_errors": serializer_temp.errors}
                    return error(f"Error: {errors}")
            else:
                data = {
                    "request_id": request_id,
                    "uhid": uhid,
                    "blood_group": blood_group,
                    "request": request,
                    "blood_components": blood_components,
                    "unit_of_blood": unit_of_blood,
                    "previous_trans": previous_trans,
                    "hospital_name": hospital_name,
                    "doctor_in_charge": doctor_in_charge,
                    "hospital_mob_no": hospital_mob_no,
                    "purpose": purpose,
                    "received_blood_unit": received_blood_unit,
                }
                data["code"] = code

                data["branch"] = branch_id
                data["temp_record_type"] = type
                # Initialize the serializer with the data
                serializer_temp = ExternalBloodRequestTempSerializer(data=data)

                # Validate and save the serializer data
                if serializer_temp.is_valid():
                    temp_instance = serializer_temp.save()
                    type = temp_instance.temp_record_type

                    model_name = "ExternalBloodRequest"
                    record_id = temp_instance.pk
                    # Call auditing and authorization functions if needed
                    is_audit = model_audit(request, APP_NAME, model_name, record_id)
                    # Call auditing and authorization functions if needed
                    is_authorization = self_authorization(
                        request, APP_NAME, model_name, record_id, type
                    )

                    user_ids_resp = get_next_user_from_work_flow(
                        request, model_name, temp_instance=record_id, type=type
                    )

                    return success(f"Successfully updated {temp_instance} Temp ")

                else:
                    errors = {"temp_errors": serializer_temp.errors}
                    return error(f"Error: {errors}")
                # return error('No instance found with the provided code to update')

        else:
            return error("you have no permission to update the record")

    except ExternalBloodRequestTemp.DoesNotExist:
        return error("Instance does not exist")
    except ValidationError as e:
        return error(f"Validation Error: {e}")
    except Exception as e:
        return error(f"An error occurred: {e}")


def view_externalbloodrequest(externalbloodrequest_id=None, pending=True):
    """
    Retrieves and serializes a ExternalBloodRequest instance by its ID or all instances if ID is None.

    Args:
        ExternalBloodRequest_id (int, optional): ID of the ExternalBloodRequest to retrieve.

    Returns:
        dict: A success response with the serialized data if found,
              or an error response if an exception occurs.
    """

    try:
        request = get_current_request()
        if not request.user.is_authenticated:
            return error("Login required")

        branch_id = request.user.branch.id

        if externalbloodrequest_id is not None:
            record = ExternalBloodRequestTemp.objects.get(
                pk=externalbloodrequest_id, branch_id=branch_id
            )
            serializer = ExternalBloodRequestTempSerializer(record).data
        elif pending == True:
            record = ExternalBloodRequestLive.objects.filter(
                issue_status="pending", branch_id=branch_id
            )
            serializer = ExternalBloodRequestLiveViewSerializer(record, many=True).data
        else:
            obj = ExternalBloodRequestLive.objects.filter(
                is_deactivate=False, branch_id=branch_id
            )
            mapping = WorkflowMapping.objects.filter(
                branch_id=branch_id,
                table_name__model_name__exact="ExternalBloodRequest",
            )
            work_flow = WorkflowMappingSerializer(mapping, many=True).data
            obj_pa = get_temp_record(request, APP_NAME, "ExternalBloodRequest").filter(
                ~Q(temp_status="unauthorized_sent")
            )
            obj_wait_auth = get_record_for_authorize(
                str(request.user.pk),
                str(request.user.branch.pk),
                "ExternalBloodRequest",
            )
            live_data = ExternalBloodRequestLiveSerializer(obj, many=True).data
            temp_data = ExternalBloodRequestTempSerializer(obj_pa, many=True).data
            auth_request = AuthorizeRequestSerializer(obj_wait_auth, many=True).data
            serializer = {
                "obj": live_data,
                "obj_pa": temp_data,
                "auth_request": auth_request,
                "work_flow": work_flow,
            }
        return success(serializer)

    except Exception as e:
        return error(f"An error occurred: {e}")


def view_externalbloodrequest_single(code):
    """
    Retrieves and serializes a NoSeriesLinesA instance by its ID or all instances if ID is None.

    Args:
        NoSeriesLinesA_id (int, optional): ID of the NoSeriesLinesA to retrieve.

    Returns:
        dict: A success response with the serialized data if found,
              or an error response if an exception occurs.
    """

    try:
        request = get_current_request()
        if not request.user.is_authenticated:
            return error("Login required")

        branch_id = request.user.branch.id

        record = ExternalBloodRequestLive.objects.get(pk=code, branch_id=branch_id)
        serializer = ExternalBloodRequestLiveSerializer(record).data

        return success(serializer)

    except Exception as e:
        return error(f"An error occurred: {e}")


def pa_externalbloodrequest(externalbloodrequest_id, model_name):
    """
    Retrieves and serializes a NoSeriesLinesA instance by its ID or all instances if ID is None.

    Args:
        NoSeriesLinesA_id (int, optional): ID of the NoSeriesLinesA to retrieve.

    Returns:
        dict: A success response with the serialized data if found,
              or an error response if an exception occurs.
    """

    try:
        request = get_current_request()
        if not request.user.is_authenticated:
            return error("Login required")

        branch_id = request.user.branch.id

        record = ExternalBloodRequestTemp.objects.get(
            pk=externalbloodrequest_id, branch_id=branch_id
        )
        serializer = ExternalBloodRequestTempSerializer(record).data

        type = record.temp_record_type
        get_table_name = ModelRegistration.objects.filter(
            model_name=model_name, branch_id=branch_id
        ).first()
        serializers = ModelRegistrationSerializer(get_table_name).data

        workflow_mapping = WorkflowMapping.objects.get(
            table_name=get_table_name, workflow_type=type, branch_id=branch_id
        )
        serializers_data = WorkflowMappingSerializer(workflow_mapping).data

        data = {
            "externalbloodrequest": serializer,
            "table_data": serializers,
            "workflow_data": serializers_data,
        }
        return success(data)

    except Exception as e:
        return error(f"An error occurred: {e}")


def delete_externalbloodrequest(externalbloodrequest_id, model_name):
    """
    Deletes a ExternalBloodRequest instance with the given ID.

    Args:
        externalbloodrequest_id (int): ID of the ExternalBloodRequest to delete.

    Returns:
        dict: A success response if deletion is successful,
              or an error response if an exception occurs.
    """

    try:
        request = get_current_request()
        if not request.user.is_authenticated:
            return error("Login required")

        branch_id = request.user.branch.id

        if is_have_permission(
            request, APP_NAME, "ExternalBloodRequest", externalbloodrequest_id
        ):
            type = "delete"

            is_authorization = self_authorization_for_delete(
                request, APP_NAME, model_name, externalbloodrequest_id, type
            )
            user_ids_resp = get_next_user_from_work_flow(
                request, model_name, temp_instance=externalbloodrequest_id, type=type
            )

            sent_auth = WorkflowMapping.objects.get(
                table_name__model_name__iexact=model_name,
                workflow_type=type,
                branch_id=branch_id,
            )

            record = ExternalBloodRequestLive.objects.get(
                pk=externalbloodrequest_id, branch_id=branch_id
            )
            serializer = ExternalBloodRequestLiveSerializer(record).data

            get_table_name = ModelRegistration.objects.get(
                model_name=model_name, branch_id=branch_id
            )
            serializers = ModelRegistrationSerializer(get_table_name).data

            workflow_mapping = WorkflowMapping.objects.get(
                table_name=get_table_name, workflow_type=type, branch_id=branch_id
            )
            serializers_data = WorkflowMappingSerializer(workflow_mapping).data

            if (
                user_ids_resp is not None
                and sent_auth.send_to_authorized == "False"
                and sent_auth.same_user_authorized == "False"
            ):

                obj = delete_record(
                    request, APP_NAME, "ExternalBloodRequest", externalbloodrequest_id
                )
                return success("Successfully deleted")

            else:
                data = {
                    "ExternalBloodRequest": serializer,
                    "table_data": serializers,
                    "workflow_data": serializers_data,
                }
                return success(data)
        else:
            return error("you have no permission to delete the record")

    except ExternalBloodRequestLive.DoesNotExist:
        return error("Instance does not exist")
    except Exception as e:
        return error(f"An error occurred: {e}")


def view_externalbloodrequest_tempdata(externalbloodrequest_id):

    try:
        request = get_current_request()
        if not request.user.is_authenticated:
            return error("Login required")

        branch_id = request.user.branch.id

        record = ExternalBloodRequestTemp.objects.get(
            code=externalbloodrequest_id, branch_id=branch_id
        )
        serializer = ExternalBloodRequestTempSerializer(record).data

        return success(serializer)

    except Exception as e:
        return error(f"An error occurred: {e}")


def view_externalbloodrequest_live(externalbloodrequest_id):

    try:
        request = get_current_request()
        if not request.user.is_authenticated:
            return error("Login required")

        branch_id = request.user.branch.id

        record = ExternalBloodRequestLive.objects.get(
            code=externalbloodrequest_id, branch_id=branch_id
        )
        serializer = ExternalBloodRequestLiveSerializer(record).data

        return success(serializer)

    except Exception as e:
        return error(f"An error occurred: {e}")


def authorize_request_data_ExternalBloodRequest(table_name, approval_user_id, pk):

    try:
        request = get_current_request()
        if not request.user.is_authenticated:
            return error("Login required")

        branch_id = request.user.branch.id

        get_instance = ExternalBloodRequestTemp.objects.get(pk=pk, branch_id=branch_id)
        work_flow_type = get_instance.temp_record_type
        req = authorize_request(
            request, table_name, pk, request.user.pk, approval_user_id, work_flow_type
        )
        if req:
            get_instance.temp_status = "unauthorized_sent"
            get_instance.save()

        return success(req)

    except ExternalBloodRequestTemp.DoesNotExist:
        return error("Instance does not exist")
    except Exception as e:
        return error(f"An error occurred: {e}")


def authorize_request_data_delete_ExternalBloodRequest(
    table_name, approval_user_id, pk
):

    try:
        request = get_current_request()
        if not request.user.is_authenticated:
            return error("Login required")

        branch_id = request.user.branch.id

        get_instance = ExternalBloodRequestLive.objects.get(pk=pk, branch_id=branch_id)

        req = authorize_request(
            request, table_name, pk, request.user.pk, approval_user_id, type="delete"
        )
        if req:
            get_instance.temp_status = "unauthorized_sent"
            get_instance.save()
        return success(req)

    except ExternalBloodRequestTemp.DoesNotExist:
        return error("Instance does not exist")
    except Exception as e:
        return error(f"An error occurred: {e}")


from blood_bank.models import *
from master.models import *


def create_blooddiscard(
    discard_id,
    donor_visit_id,
    donor_id,
    blood_group,
    blood_components,
    discard_unit,
    discard_type,
    expiry_date,
    reason,
):
    """
    Creates a BloodDiscard instance with the provided data.
        Args:
        discard_id, donor_visit_id, donor_id, blood_group, blood_components, discard_unit, discard_type, expiry_date, reason: Keyword arguments for BloodDiscard fields.

    Returns:
        dict: Success or error message.
        APP_NAME = __name__.split('.')[0]

    """
    try:
        request = get_current_request()
        if not request.user.is_authenticated:
            return error("Login required")

        branch_id = request.user.branch.id

        data = {
            "discard_id": discard_id,
            "donor_visit_id": donor_visit_id,
            "donor_id": donor_id,
            "blood_group": blood_group,
            "blood_components": blood_components,
            "discard_unit": discard_unit,
            "discard_type": discard_type,
            "expiry_date": expiry_date,
            "reason": reason,
        }
        data["code"] = generate_random_id("ABC")

        data["branch"] = branch_id
        data_create = data.copy()
        data_create["code"] = generate_random_id("ABC")
        data_create["temp_record_type"] = "create"
        # Initialize the serializer with the data
        serializer_temp = BloodDiscardTempSerializer(data=data_create)
        serializer_live = BloodDiscardLiveSerializer(data=data)

        # Validate and save the serializer data
        if serializer_live.is_valid() and serializer_temp.is_valid():
            temp_instance = serializer_temp.save()
            type = temp_instance.temp_record_type

            model_name = "BloodDiscard"
            record_id = temp_instance.pk
            # Call auditing and authorization functions if needed
            is_audit = model_audit(request, APP_NAME, model_name, record_id)
            is_authorization = self_authorization(
                request, APP_NAME, model_name, record_id, type
            )

            user_ids_resp = get_next_user_from_work_flow(
                request, model_name, temp_instance=record_id, type=type
            )
            if user_ids_resp is None:
                return success(f"Successfully created {temp_instance} Temp ")

        else:
            errors = {
                "temp_errors": serializer_temp.errors,
                "live_errors": serializer_live.errors,
            }
            return error(f"Error: {errors}")
    except ValidationError as e:
        return error(f"Validation Error: {e}")
    except Exception as e:
        return error(f"An error occurred: {e}")


def update_blooddiscard_temp(
    code,
    type,
    discard_id=None,
    donor_visit_id=None,
    donor_id=None,
    blood_group=None,
    blood_components=None,
    discard_unit=None,
    discard_type=None,
    expiry_date=None,
    reason=None,
):
    """
    Updates a BloodDiscard instance with the provided data.

    Args:
        blooddiscard_id (int): ID of the BloodDiscard to update.
        discard_id=None, donor_visit_id=None, donor_id=None, blood_group=None, blood_components=None, discard_unit=None, discard_type=None, expiry_date=None, reason=None: Keyword arguments for BloodDiscard fields to update.

    Returns:
        dict: Success or error message.
    """
    try:
        # Get the current request
        request = get_current_request()

        # Check if the user is authenticated
        if not request.user.is_authenticated:
            return error("Login required")

        branch_id = request.user.branch.id

        if is_have_permission(request, APP_NAME, "BloodDiscard", code):

            existing_instance = BloodDiscardTemp.objects.filter(code=code).first()

            if existing_instance:
                data = {
                    "discard_id": discard_id,
                    "donor_visit_id": donor_visit_id,
                    "donor_id": donor_id,
                    "blood_group": blood_group,
                    "blood_components": blood_components,
                    "discard_unit": discard_unit,
                    "discard_type": discard_type,
                    "expiry_date": expiry_date,
                    "reason": reason,
                }
                data["code"] = code

                data["branch"] = branch_id
                data["temp_record_type"] = type
                # Initialize the serializer with the data
                serializer_temp = BloodDiscardTempSerializer(
                    existing_instance, data=data
                )

                # Validate and save the serializer data
                if serializer_temp.is_valid():
                    temp_instance = serializer_temp.save()
                    type = temp_instance.temp_record_type

                    model_name = "BloodDiscard"
                    record_id = temp_instance.pk
                    # Call auditing and authorization functions if needed
                    is_audit = model_audit(request, APP_NAME, model_name, record_id)
                    # Call auditing and authorization functions if needed
                    is_authorization = self_authorization(
                        request, APP_NAME, model_name, record_id, type
                    )

                    user_ids_resp = get_next_user_from_work_flow(
                        request, model_name, temp_instance=record_id, type=type
                    )

                    return success(f"Successfully updated {temp_instance} Temp ")

                else:
                    errors = {"temp_errors": serializer_temp.errors}
                    return error(f"Error: {errors}")
            else:
                data = {
                    "discard_id": discard_id,
                    "donor_visit_id": donor_visit_id,
                    "donor_id": donor_id,
                    "blood_group": blood_group,
                    "blood_components": blood_components,
                    "discard_unit": discard_unit,
                    "discard_type": discard_type,
                    "expiry_date": expiry_date,
                    "reason": reason,
                }
                data["code"] = code

                data["branch"] = branch_id
                data["temp_record_type"] = type
                # Initialize the serializer with the data
                serializer_temp = BloodDiscardTempSerializer(data=data)

                # Validate and save the serializer data
                if serializer_temp.is_valid():
                    temp_instance = serializer_temp.save()
                    type = temp_instance.temp_record_type

                    model_name = "BloodDiscard"
                    record_id = temp_instance.pk
                    # Call auditing and authorization functions if needed
                    is_audit = model_audit(request, APP_NAME, model_name, record_id)
                    # Call auditing and authorization functions if needed
                    is_authorization = self_authorization(
                        request, APP_NAME, model_name, record_id, type
                    )

                    user_ids_resp = get_next_user_from_work_flow(
                        request, model_name, temp_instance=record_id, type=type
                    )

                    return success(f"Successfully updated {temp_instance} Temp ")

                else:
                    errors = {"temp_errors": serializer_temp.errors}
                    return error(f"Error: {errors}")
                # return error('No instance found with the provided code to update')

        else:
            return error("you have no permission to update the record")

    except BloodDiscardTemp.DoesNotExist:
        return error("Instance does not exist")
    except ValidationError as e:
        return error(f"Validation Error: {e}")
    except Exception as e:
        return error(f"An error occurred: {e}")


def view_blooddiscard(blooddiscard_id=None):
    """
    Retrieves and serializes a BloodDiscard instance by its ID or all instances if ID is None.

    Args:
        BloodDiscard_id (int, optional): ID of the BloodDiscard to retrieve.

    Returns:
        dict: A success response with the serialized data if found,
              or an error response if an exception occurs.
    """

    try:
        request = get_current_request()
        if not request.user.is_authenticated:
            return error("Login required")

        branch_id = request.user.branch.id

        if blooddiscard_id is not None:
            record = BloodDiscardTemp.objects.get(
                pk=blooddiscard_id, branch_id=branch_id
            )
            serializer = BloodDiscardTempSerializer(record).data
        else:
            obj = BloodDiscardLive.objects.filter(
                is_deactivate=False, branch_id=branch_id
            )
            mapping = WorkflowMapping.objects.filter(
                branch_id=branch_id, table_name__model_name__exact="BloodDiscard"
            )
            work_flow = WorkflowMappingSerializer(mapping, many=True).data
            obj_pa = get_temp_record(request, APP_NAME, "BloodDiscard").filter(
                ~Q(temp_status="unauthorized_sent")
            )
            obj_wait_auth = get_record_for_authorize(
                str(request.user.pk), str(request.user.branch.pk), "BloodDiscard"
            )
            live_data = BloodDiscardLiveSerializer(obj, many=True).data
            temp_data = BloodDiscardTempSerializer(obj_pa, many=True).data
            auth_request = AuthorizeRequestSerializer(obj_wait_auth, many=True).data
            serializer = {
                "obj": live_data,
                "obj_pa": temp_data,
                "auth_request": auth_request,
                "work_flow": work_flow,
            }
        return success(serializer)

    except Exception as e:
        return error(f"An error occurred: {e}")


def view_blooddiscard_single(code):
    """
    Retrieves and serializes a NoSeriesLinesA instance by its ID or all instances if ID is None.

    Args:
        NoSeriesLinesA_id (int, optional): ID of the NoSeriesLinesA to retrieve.

    Returns:
        dict: A success response with the serialized data if found,
              or an error response if an exception occurs.
    """

    try:
        request = get_current_request()
        if not request.user.is_authenticated:
            return error("Login required")

        branch_id = request.user.branch.id

        record = BloodDiscardLive.objects.get(pk=code, branch_id=branch_id)
        serializer = BloodDiscardLiveSerializer(record).data

        return success(serializer)

    except Exception as e:
        return error(f"An error occurred: {e}")


def pa_blooddiscard(blooddiscard_id, model_name):
    """
    Retrieves and serializes a NoSeriesLinesA instance by its ID or all instances if ID is None.

    Args:
        NoSeriesLinesA_id (int, optional): ID of the NoSeriesLinesA to retrieve.

    Returns:
        dict: A success response with the serialized data if found,
              or an error response if an exception occurs.
    """

    try:
        request = get_current_request()
        if not request.user.is_authenticated:
            return error("Login required")

        branch_id = request.user.branch.id

        record = BloodDiscardTemp.objects.get(pk=blooddiscard_id, branch_id=branch_id)
        serializer = BloodDiscardTempSerializer(record).data

        type = record.temp_record_type
        get_table_name = ModelRegistration.objects.filter(
            model_name=model_name, branch_id=branch_id
        ).first()
        serializers = ModelRegistrationSerializer(get_table_name).data

        workflow_mapping = WorkflowMapping.objects.get(
            table_name=get_table_name, workflow_type=type, branch_id=branch_id
        )
        serializers_data = WorkflowMappingSerializer(workflow_mapping).data

        data = {
            "blooddiscard": serializer,
            "table_data": serializers,
            "workflow_data": serializers_data,
        }
        return success(data)

    except Exception as e:
        return error(f"An error occurred: {e}")


def delete_blooddiscard(blooddiscard_id, model_name):
    """
    Deletes a BloodDiscard instance with the given ID.

    Args:
        blooddiscard_id (int): ID of the BloodDiscard to delete.

    Returns:
        dict: A success response if deletion is successful,
              or an error response if an exception occurs.
    """

    try:
        request = get_current_request()
        if not request.user.is_authenticated:
            return error("Login required")

        branch_id = request.user.branch.id

        if is_have_permission(request, APP_NAME, "BloodDiscard", blooddiscard_id):
            type = "delete"

            is_authorization = self_authorization_for_delete(
                request, APP_NAME, model_name, blooddiscard_id, type
            )
            user_ids_resp = get_next_user_from_work_flow(
                request, model_name, temp_instance=blooddiscard_id, type=type
            )

            sent_auth = WorkflowMapping.objects.get(
                table_name__model_name__iexact=model_name,
                workflow_type=type,
                branch_id=branch_id,
            )

            record = BloodDiscardLive.objects.get(
                pk=blooddiscard_id, branch_id=branch_id
            )
            serializer = BloodDiscardLiveSerializer(record).data

            get_table_name = ModelRegistration.objects.get(
                model_name=model_name, branch_id=branch_id
            )
            serializers = ModelRegistrationSerializer(get_table_name).data

            workflow_mapping = WorkflowMapping.objects.get(
                table_name=get_table_name, workflow_type=type, branch_id=branch_id
            )
            serializers_data = WorkflowMappingSerializer(workflow_mapping).data

            if (
                user_ids_resp is not None
                and sent_auth.send_to_authorized == "False"
                and sent_auth.same_user_authorized == "False"
            ):

                obj = delete_record(request, APP_NAME, "BloodDiscard", blooddiscard_id)
                return success("Successfully deleted")

            else:
                data = {
                    "BloodDiscard": serializer,
                    "table_data": serializers,
                    "workflow_data": serializers_data,
                }
                return success(data)
        else:
            return error("you have no permission to delete the record")

    except BloodDiscardLive.DoesNotExist:
        return error("Instance does not exist")
    except Exception as e:
        return error(f"An error occurred: {e}")


def view_blooddiscard_tempdata(blooddiscard_id):

    try:
        request = get_current_request()
        if not request.user.is_authenticated:
            return error("Login required")

        branch_id = request.user.branch.id

        record = BloodDiscardTemp.objects.get(code=blooddiscard_id, branch_id=branch_id)
        serializer = BloodDiscardTempSerializer(record).data

        return success(serializer)

    except Exception as e:
        return error(f"An error occurred: {e}")


def view_blooddiscard_live(blooddiscard_id):

    try:
        request = get_current_request()
        if not request.user.is_authenticated:
            return error("Login required")

        branch_id = request.user.branch.id

        record = BloodDiscardLive.objects.get(code=blooddiscard_id, branch_id=branch_id)
        serializer = BloodDiscardLiveSerializer(record).data

        return success(serializer)

    except Exception as e:
        return error(f"An error occurred: {e}")


def authorize_request_data_BloodDiscard(table_name, approval_user_id, pk):

    try:
        request = get_current_request()
        if not request.user.is_authenticated:
            return error("Login required")

        branch_id = request.user.branch.id

        get_instance = BloodDiscardTemp.objects.get(pk=pk, branch_id=branch_id)
        work_flow_type = get_instance.temp_record_type
        req = authorize_request(
            request, table_name, pk, request.user.pk, approval_user_id, work_flow_type
        )
        if req:
            get_instance.temp_status = "unauthorized_sent"
            get_instance.save()

        return success(req)

    except BloodDiscardTemp.DoesNotExist:
        return error("Instance does not exist")
    except Exception as e:
        return error(f"An error occurred: {e}")


def authorize_request_data_delete_BloodDiscard(table_name, approval_user_id, pk):

    try:
        request = get_current_request()
        if not request.user.is_authenticated:
            return error("Login required")

        branch_id = request.user.branch.id

        get_instance = BloodDiscardLive.objects.get(pk=pk, branch_id=branch_id)

        req = authorize_request(
            request, table_name, pk, request.user.pk, approval_user_id, type="delete"
        )
        if req:
            get_instance.temp_status = "unauthorized_sent"
            get_instance.save()
        return success(req)

    except BloodDiscardTemp.DoesNotExist:
        return error("Instance does not exist")
    except Exception as e:
        return error(f"An error occurred: {e}")


from blood_bank.models import *
from master.models import *


def create_bloodstock(
    collect_id,
    datetime,
    donor_visit_id,
    donor_id,
    blood_group,
    blood_unit,
    available_stock,
    expiry_date,
):
    """
    Creates a BloodStock instance with the provided data.
        Args:
        collect_id, donor_visit_id, donor_id, blood_group, blood_unit, available_stock, expiry_date: Keyword arguments for BloodStock fields.

    Returns:
        dict: Success or error message.
        APP_NAME = __name__.split('.')[0]

    """
    try:
        print("codesssssssssssss1", collect_id)
        request = get_current_request()
        if not request.user.is_authenticated:
            return error("Login required")

        branch_id = request.user.branch.id

        data = {
            "collect_id": collect_id,
            "donor_visit_id": donor_visit_id,
            "donor_id": donor_id,
            "datetime": datetime,
            "blood_group": blood_group,
            "blood_unit": blood_unit,
            "available_stock": available_stock,
            "expiry_date": expiry_date,
        }
        data["code"] = generate_random_id("ABC")

        data["branch"] = branch_id
        data_create = data.copy()
        data_create["code"] = generate_random_id("ABC")
        data_create["temp_record_type"] = "create"
        # Initialize the serializer with the data
        serializer_temp = BloodStockTempSerializer(data=data_create)
        serializer_live = BloodStockLiveSerializer(data=data)

        # Validate and save the serializer data
        print("serializer_live1", serializer_live.is_valid())
        print("serializer_temp1", serializer_temp.is_valid())
        if serializer_live.is_valid() and serializer_temp.is_valid():
            temp_instance = serializer_temp.save()
            type = temp_instance.temp_record_type

            model_name = "BloodStock"
            record_id = temp_instance.pk
            # Call auditing and authorization functions if needed
            is_audit = model_audit(request, APP_NAME, model_name, record_id)
            is_authorization = self_authorization(
                request, APP_NAME, model_name, record_id, type
            )

            user_ids_resp = get_next_user_from_work_flow(
                request, model_name, temp_instance=record_id, type=type
            )
            if user_ids_resp is None:
                return success(f"Successfully created {temp_instance} Temp ")

        else:
            errors = {
                "temp_errors": serializer_temp.errors,
                "live_errors": serializer_live.errors,
            }
            return error(f"Error: {errors}")
    except ValidationError as e:
        return error(f"Validation Error: {e}")
    except Exception as e:
        return error(f"An error occurred: {e}")


def update_bloodstock_temp(
    code,
    type,
    collect_id=None,
    donor_visit_id=None,
    donor_id=None,
    blood_group=None,
    blood_unit=None,
    available_stock=None,
    expiry_date=None,
):
    """
    Updates a BloodStock instance with the provided data.

    Args:
        bloodstock_id (int): ID of the BloodStock to update.
        collect_id=None, donor_visit_id=None, donor_id=None, blood_group=None, blood_unit=None, available_stock=None, expiry_date=None: Keyword arguments for BloodStock fields to update.

    Returns:
        dict: Success or error message.
    """
    try:
        # Get the current request
        request = get_current_request()

        # Check if the user is authenticated
        if not request.user.is_authenticated:
            return error("Login required")

        branch_id = request.user.branch.id

        if is_have_permission(request, APP_NAME, "BloodStock", code):

            existing_instance = BloodStockTemp.objects.filter(code=code).first()

            if existing_instance:
                data = {
                    "collect_id": collect_id,
                    "donor_visit_id": donor_visit_id,
                    "donor_id": donor_id,
                    "blood_group": blood_group,
                    "blood_unit": blood_unit,
                    "available_stock": available_stock,
                    "expiry_date": expiry_date,
                }
                data["code"] = code

                data["branch"] = branch_id
                data["temp_record_type"] = type
                # Initialize the serializer with the data
                serializer_temp = BloodStockTempSerializer(existing_instance, data=data)

                # Validate and save the serializer data
                if serializer_temp.is_valid():
                    temp_instance = serializer_temp.save()
                    type = temp_instance.temp_record_type

                    model_name = "BloodStock"
                    record_id = temp_instance.pk
                    # Call auditing and authorization functions if needed
                    is_audit = model_audit(request, APP_NAME, model_name, record_id)
                    # Call auditing and authorization functions if needed
                    is_authorization = self_authorization(
                        request, APP_NAME, model_name, record_id, type
                    )

                    user_ids_resp = get_next_user_from_work_flow(
                        request, model_name, temp_instance=record_id, type=type
                    )

                    return success(f"Successfully updated {temp_instance} Temp ")

                else:
                    errors = {"temp_errors": serializer_temp.errors}
                    return error(f"Error: {errors}")
            else:
                data = {
                    "collect_id": collect_id,
                    "donor_visit_id": donor_visit_id,
                    "donor_id": donor_id,
                    "blood_group": blood_group,
                    "blood_unit": blood_unit,
                    "available_stock": available_stock,
                    "expiry_date": expiry_date,
                }
                data["code"] = code

                data["branch"] = branch_id
                data["temp_record_type"] = type
                # Initialize the serializer with the data
                serializer_temp = BloodStockTempSerializer(data=data)

                # Validate and save the serializer data
                if serializer_temp.is_valid():
                    temp_instance = serializer_temp.save()
                    type = temp_instance.temp_record_type

                    model_name = "BloodStock"
                    record_id = temp_instance.pk
                    # Call auditing and authorization functions if needed
                    is_audit = model_audit(request, APP_NAME, model_name, record_id)
                    # Call auditing and authorization functions if needed
                    is_authorization = self_authorization(
                        request, APP_NAME, model_name, record_id, type
                    )

                    user_ids_resp = get_next_user_from_work_flow(
                        request, model_name, temp_instance=record_id, type=type
                    )

                    return success(f"Successfully updated {temp_instance} Temp ")

                else:
                    errors = {"temp_errors": serializer_temp.errors}
                    return error(f"Error: {errors}")
                # return error('No instance found with the provided code to update')

        else:
            return error("you have no permission to update the record")

    except BloodStockTemp.DoesNotExist:
        return error("Instance does not exist")
    except ValidationError as e:
        return error(f"Validation Error: {e}")
    except Exception as e:
        return error(f"An error occurred: {e}")


def view_bloodstock(bloodstock_id=None):
    """
    Retrieves and serializes a BloodStock instance by its ID or all instances if ID is None.

    Args:
        BloodStock_id (int, optional): ID of the BloodStock to retrieve.

    Returns:
        dict: A success response with the serialized data if found,
              or an error response if an exception occurs.
    """

    try:
        request = get_current_request()
        if not request.user.is_authenticated:
            return error("Login required")

        branch_id = request.user.branch.id

        if bloodstock_id is not None:
            record = BloodStockTemp.objects.get(pk=bloodstock_id, branch_id=branch_id)
            serializer = BloodStockTempSerializer(record).data
        else:
            obj = BloodStockLive.objects.filter(
                is_deactivate=False, branch_id=branch_id
            )
            mapping = WorkflowMapping.objects.filter(
                branch_id=branch_id, table_name__model_name__exact="BloodStock"
            )
            work_flow = WorkflowMappingSerializer(mapping, many=True).data
            obj_pa = get_temp_record(request, APP_NAME, "BloodStock").filter(
                ~Q(temp_status="unauthorized_sent")
            )
            obj_wait_auth = get_record_for_authorize(
                str(request.user.pk), str(request.user.branch.pk), "BloodStock"
            )
            live_data = BloodStockLiveSerializer(obj, many=True).data
            temp_data = BloodStockTempSerializer(obj_pa, many=True).data
            auth_request = AuthorizeRequestSerializer(obj_wait_auth, many=True).data
            serializer = {
                "obj": live_data,
                "obj_pa": temp_data,
                "auth_request": auth_request,
                "work_flow": work_flow,
            }
        return success(serializer)

    except Exception as e:
        return error(f"An error occurred: {e}")


def view_bloodstock_single(code):
    """
    Retrieves and serializes a NoSeriesLinesA instance by its ID or all instances if ID is None.

    Args:
        NoSeriesLinesA_id (int, optional): ID of the NoSeriesLinesA to retrieve.

    Returns:
        dict: A success response with the serialized data if found,
              or an error response if an exception occurs.
    """

    try:
        request = get_current_request()
        if not request.user.is_authenticated:
            return error("Login required")

        branch_id = request.user.branch.id

        record = BloodStockLive.objects.get(pk=code, branch_id=branch_id)
        serializer = BloodStockLiveSerializer(record).data

        return success(serializer)

    except Exception as e:
        return error(f"An error occurred: {e}")


def pa_bloodstock(bloodstock_id, model_name):
    """
    Retrieves and serializes a NoSeriesLinesA instance by its ID or all instances if ID is None.

    Args:
        NoSeriesLinesA_id (int, optional): ID of the NoSeriesLinesA to retrieve.

    Returns:
        dict: A success response with the serialized data if found,
              or an error response if an exception occurs.
    """

    try:
        request = get_current_request()
        if not request.user.is_authenticated:
            return error("Login required")

        branch_id = request.user.branch.id

        record = BloodStockTemp.objects.get(pk=bloodstock_id, branch_id=branch_id)
        serializer = BloodStockTempSerializer(record).data

        type = record.temp_record_type
        get_table_name = ModelRegistration.objects.filter(
            model_name=model_name, branch_id=branch_id
        ).first()
        serializers = ModelRegistrationSerializer(get_table_name).data

        workflow_mapping = WorkflowMapping.objects.get(
            table_name=get_table_name, workflow_type=type, branch_id=branch_id
        )
        serializers_data = WorkflowMappingSerializer(workflow_mapping).data

        data = {
            "bloodstock": serializer,
            "table_data": serializers,
            "workflow_data": serializers_data,
        }
        return success(data)

    except Exception as e:
        return error(f"An error occurred: {e}")


def delete_bloodstock(bloodstock_id, model_name):
    """
    Deletes a BloodStock instance with the given ID.

    Args:
        bloodstock_id (int): ID of the BloodStock to delete.

    Returns:
        dict: A success response if deletion is successful,
              or an error response if an exception occurs.
    """

    try:
        request = get_current_request()
        if not request.user.is_authenticated:
            return error("Login required")

        branch_id = request.user.branch.id

        if is_have_permission(request, APP_NAME, "BloodStock", bloodstock_id):
            type = "delete"

            is_authorization = self_authorization_for_delete(
                request, APP_NAME, model_name, bloodstock_id, type
            )
            user_ids_resp = get_next_user_from_work_flow(
                request, model_name, temp_instance=bloodstock_id, type=type
            )

            sent_auth = WorkflowMapping.objects.get(
                table_name__model_name__iexact=model_name,
                workflow_type=type,
                branch_id=branch_id,
            )

            record = BloodStockLive.objects.get(pk=bloodstock_id, branch_id=branch_id)
            serializer = BloodStockLiveSerializer(record).data

            get_table_name = ModelRegistration.objects.get(
                model_name=model_name, branch_id=branch_id
            )
            serializers = ModelRegistrationSerializer(get_table_name).data

            workflow_mapping = WorkflowMapping.objects.get(
                table_name=get_table_name, workflow_type=type, branch_id=branch_id
            )
            serializers_data = WorkflowMappingSerializer(workflow_mapping).data

            if (
                user_ids_resp is not None
                and sent_auth.send_to_authorized == "False"
                and sent_auth.same_user_authorized == "False"
            ):

                obj = delete_record(request, APP_NAME, "BloodStock", bloodstock_id)
                return success("Successfully deleted")

            else:
                data = {
                    "BloodStock": serializer,
                    "table_data": serializers,
                    "workflow_data": serializers_data,
                }
                return success(data)
        else:
            return error("you have no permission to delete the record")

    except BloodStockLive.DoesNotExist:
        return error("Instance does not exist")
    except Exception as e:
        return error(f"An error occurred: {e}")


def view_bloodstock_tempdata(bloodstock_id):

    try:
        request = get_current_request()
        if not request.user.is_authenticated:
            return error("Login required")

        branch_id = request.user.branch.id

        record = BloodStockTemp.objects.get(code=bloodstock_id, branch_id=branch_id)
        serializer = BloodStockTempSerializer(record).data

        return success(serializer)

    except Exception as e:
        return error(f"An error occurred: {e}")


def view_bloodstock_live(bloodstock_id):

    try:
        request = get_current_request()
        if not request.user.is_authenticated:
            return error("Login required")

        branch_id = request.user.branch.id

        record = BloodStockLive.objects.get(code=bloodstock_id, branch_id=branch_id)
        serializer = BloodStockLiveSerializer(record).data

        return success(serializer)

    except Exception as e:
        return error(f"An error occurred: {e}")


def authorize_request_data_BloodStock(table_name, approval_user_id, pk):

    try:
        request = get_current_request()
        if not request.user.is_authenticated:
            return error("Login required")

        branch_id = request.user.branch.id

        get_instance = BloodStockTemp.objects.get(pk=pk, branch_id=branch_id)
        work_flow_type = get_instance.temp_record_type
        req = authorize_request(
            request, table_name, pk, request.user.pk, approval_user_id, work_flow_type
        )
        if req:
            get_instance.temp_status = "unauthorized_sent"
            get_instance.save()

        return success(req)

    except BloodStockTemp.DoesNotExist:
        return error("Instance does not exist")
    except Exception as e:
        return error(f"An error occurred: {e}")


def authorize_request_data_delete_BloodStock(table_name, approval_user_id, pk):

    try:
        request = get_current_request()
        if not request.user.is_authenticated:
            return error("Login required")

        branch_id = request.user.branch.id

        get_instance = BloodStockLive.objects.get(pk=pk, branch_id=branch_id)

        req = authorize_request(
            request, table_name, pk, request.user.pk, approval_user_id, type="delete"
        )
        if req:
            get_instance.temp_status = "unauthorized_sent"
            get_instance.save()
        return success(req)

    except BloodStockTemp.DoesNotExist:
        return error("Instance does not exist")
    except Exception as e:
        return error(f"An error occurred: {e}")


from blood_bank.models import *
from master.models import *
from datetime import datetime as dt, timedelta


def create_collectbloodentry(donor_visit_id, donor_id, blood_unit):
    try:
        request = get_current_request()
        if not request.user.is_authenticated:
            return error("Login required")

        branch_id = request.user.branch.id
        codes = generate_random_id("ABC")
        print("codesssssssssssss", codes)

        donor = DonorRegistrationsLive.objects.filter(
            branch_id=branch_id, code=donor_id
        ).last()
        print("bloodgroupppp", donor.blood_group.code)
        blood_group = donor.blood_group.code
        print("blood_group================", blood_group)
        datetime = dt.now()
        print("datetime================", datetime)
        current_date = dt.now().date()
        print("date================", current_date)

        stock = BloodStockLive.objects.filter(
            branch_id=branch_id, blood_group=blood_group, datetime=current_date
        ).last()
        print("STOCK================", stock)
        if stock:
            available_stock = stock.available_stock + int(blood_unit)
            print("available_stock================", available_stock)
        else:
            available_stock = blood_unit
            print("available_stock_UN================", available_stock)
        expiry_date = current_date + timedelta(days=35)
        print("expiry_date================", expiry_date)

        data = {
            "collect_id": codes,
            "donor_visit_id": donor_visit_id,
            "donor_id": donor_id,
            "datetime": datetime,
            "blood_group": blood_group,
            "blood_unit": blood_unit,
            "expiry_date": expiry_date,
        }
        data["code"] = generate_random_id("ABC")

        data["branch"] = branch_id
        data_create = data.copy()
        data_create["code"] = generate_random_id("ABC")
        data_create["temp_record_type"] = "create"
        # Initialize the serializer with the data
        serializer_temp = CollectBloodEntryTempSerializer(data=data_create)
        serializer_live = CollectBloodEntryLiveSerializer(data=data)

        # Validate and save the serializer data
        print("serializer_live", serializer_live.is_valid())
        print("serializer_temp", serializer_temp.is_valid())
        if serializer_live.is_valid() and serializer_temp.is_valid():
            temp_instance = serializer_temp.save()
            type = temp_instance.temp_record_type

            model_name = "CollectBloodEntry"
            record_id = temp_instance.pk
            # Call auditing and authorization functions if needed
            is_audit = model_audit(request, APP_NAME, model_name, record_id)
            is_authorization = self_authorization(
                request, APP_NAME, model_name, record_id, type
            )

            user_ids_resp = get_next_user_from_work_flow(
                request, model_name, temp_instance=record_id, type=type
            )
            if user_ids_resp is None:
                bloodstack = create_bloodstock(
                    collect_id=codes,
                    datetime=datetime,
                    donor_visit_id=donor_visit_id,
                    donor_id=donor_id,
                    blood_group=blood_group,
                    blood_unit=blood_unit,
                    available_stock=available_stock,
                    expiry_date=expiry_date,
                )
                print("bloodstack", bloodstack)
                if bloodstack:
                    blood_donate_detail = DonorVisitLive.objects.filter(
                        branch_id=branch_id, donor_id=donor_id, code=donor_visit_id
                    ).last()
                    blood_donate_detail.screen_status = "donated"
                    blood_donate_detail.save()
                return success(f"Successfully created {temp_instance} Temp ")

        else:
            errors = {
                "temp_errors": serializer_temp.errors,
                "live_errors": serializer_live.errors,
            }
            return error(f"Error: {errors}")
    except ValidationError as e:
        return error(f"Validation Error: {e}")
    except Exception as e:
        return error(f"An error occurred: {e}")


def update_collectbloodentry_temp(
    code,
    type,
    collect_id=None,
    donor_visit_id=None,
    donor_id=None,
    blood_group=None,
    blood_unit=None,
    expiry_date=None,
):
    """
    Updates a CollectBloodEntry instance with the provided data.

    Args:
        collectbloodentry_id (int): ID of the CollectBloodEntry to update.
        collect_id=None, donor_visit_id=None, donor_id=None, blood_group=None, blood_unit=None, expiry_date=None: Keyword arguments for CollectBloodEntry fields to update.

    Returns:
        dict: Success or error message.
    """
    try:
        # Get the current request
        request = get_current_request()

        # Check if the user is authenticated
        if not request.user.is_authenticated:
            return error("Login required")

        branch_id = request.user.branch.id

        if is_have_permission(request, APP_NAME, "CollectBloodEntry", code):

            existing_instance = CollectBloodEntryTemp.objects.filter(code=code).first()

            if existing_instance:
                data = {
                    "collect_id": collect_id,
                    "donor_visit_id": donor_visit_id,
                    "donor_id": donor_id,
                    "blood_group": blood_group,
                    "blood_unit": blood_unit,
                    "expiry_date": expiry_date,
                }
                data["code"] = code

                data["branch"] = branch_id
                data["temp_record_type"] = type
                # Initialize the serializer with the data
                serializer_temp = CollectBloodEntryTempSerializer(
                    existing_instance, data=data
                )

                # Validate and save the serializer data
                if serializer_temp.is_valid():
                    temp_instance = serializer_temp.save()
                    type = temp_instance.temp_record_type

                    model_name = "CollectBloodEntry"
                    record_id = temp_instance.pk
                    # Call auditing and authorization functions if needed
                    is_audit = model_audit(request, APP_NAME, model_name, record_id)
                    # Call auditing and authorization functions if needed
                    is_authorization = self_authorization(
                        request, APP_NAME, model_name, record_id, type
                    )

                    user_ids_resp = get_next_user_from_work_flow(
                        request, model_name, temp_instance=record_id, type=type
                    )

                    return success(f"Successfully updated {temp_instance} Temp ")

                else:
                    errors = {"temp_errors": serializer_temp.errors}
                    return error(f"Error: {errors}")
            else:
                data = {
                    "collect_id": collect_id,
                    "donor_visit_id": donor_visit_id,
                    "donor_id": donor_id,
                    "blood_group": blood_group,
                    "blood_unit": blood_unit,
                    "expiry_date": expiry_date,
                }
                data["code"] = code

                data["branch"] = branch_id
                data["temp_record_type"] = type
                # Initialize the serializer with the data
                serializer_temp = CollectBloodEntryTempSerializer(data=data)

                # Validate and save the serializer data
                if serializer_temp.is_valid():
                    temp_instance = serializer_temp.save()
                    type = temp_instance.temp_record_type

                    model_name = "CollectBloodEntry"
                    record_id = temp_instance.pk
                    # Call auditing and authorization functions if needed
                    is_audit = model_audit(request, APP_NAME, model_name, record_id)
                    # Call auditing and authorization functions if needed
                    is_authorization = self_authorization(
                        request, APP_NAME, model_name, record_id, type
                    )

                    user_ids_resp = get_next_user_from_work_flow(
                        request, model_name, temp_instance=record_id, type=type
                    )

                    return success(f"Successfully updated {temp_instance} Temp ")

                else:
                    errors = {"temp_errors": serializer_temp.errors}
                    return error(f"Error: {errors}")
                # return error('No instance found with the provided code to update')

        else:
            return error("you have no permission to update the record")

    except CollectBloodEntryTemp.DoesNotExist:
        return error("Instance does not exist")
    except ValidationError as e:
        return error(f"Validation Error: {e}")
    except Exception as e:
        return error(f"An error occurred: {e}")


def view_collectbloodentry(collectbloodentry_id=None):
    """
    Retrieves and serializes a CollectBloodEntry instance by its ID or all instances if ID is None.

    Args:
        CollectBloodEntry_id (int, optional): ID of the CollectBloodEntry to retrieve.

    Returns:
        dict: A success response with the serialized data if found,
              or an error response if an exception occurs.
    """

    try:
        request = get_current_request()
        if not request.user.is_authenticated:
            return error("Login required")

        branch_id = request.user.branch.id

        if collectbloodentry_id is not None:
            record = CollectBloodEntryTemp.objects.get(
                pk=collectbloodentry_id, branch_id=branch_id
            )
            serializer = CollectBloodEntryTempSerializer(record).data
        else:
            obj = CollectBloodEntryLive.objects.filter(
                is_deactivate=False, branch_id=branch_id
            )
            mapping = WorkflowMapping.objects.filter(
                branch_id=branch_id, table_name__model_name__exact="CollectBloodEntry"
            )
            work_flow = WorkflowMappingSerializer(mapping, many=True).data
            obj_pa = get_temp_record(request, APP_NAME, "CollectBloodEntry").filter(
                ~Q(temp_status="unauthorized_sent")
            )
            obj_wait_auth = get_record_for_authorize(
                str(request.user.pk), str(request.user.branch.pk), "CollectBloodEntry"
            )
            live_data = CollectBloodEntryLiveSerializer(obj, many=True).data
            temp_data = CollectBloodEntryTempSerializer(obj_pa, many=True).data
            auth_request = AuthorizeRequestSerializer(obj_wait_auth, many=True).data
            serializer = {
                "obj": live_data,
                "obj_pa": temp_data,
                "auth_request": auth_request,
                "work_flow": work_flow,
            }
        return success(serializer)

    except Exception as e:
        return error(f"An error occurred: {e}")


def view_collectbloodentry_single(code):
    """
    Retrieves and serializes a NoSeriesLinesA instance by its ID or all instances if ID is None.

    Args:
        NoSeriesLinesA_id (int, optional): ID of the NoSeriesLinesA to retrieve.

    Returns:
        dict: A success response with the serialized data if found,
              or an error response if an exception occurs.
    """

    try:
        request = get_current_request()
        if not request.user.is_authenticated:
            return error("Login required")

        branch_id = request.user.branch.id

        record = CollectBloodEntryLive.objects.get(pk=code, branch_id=branch_id)
        serializer = CollectBloodEntryLiveSerializer(record).data

        return success(serializer)

    except Exception as e:
        return error(f"An error occurred: {e}")


def pa_collectbloodentry(collectbloodentry_id, model_name):
    """
    Retrieves and serializes a NoSeriesLinesA instance by its ID or all instances if ID is None.

    Args:
        NoSeriesLinesA_id (int, optional): ID of the NoSeriesLinesA to retrieve.

    Returns:
        dict: A success response with the serialized data if found,
              or an error response if an exception occurs.
    """

    try:
        request = get_current_request()
        if not request.user.is_authenticated:
            return error("Login required")

        branch_id = request.user.branch.id

        record = CollectBloodEntryTemp.objects.get(
            pk=collectbloodentry_id, branch_id=branch_id
        )
        serializer = CollectBloodEntryTempSerializer(record).data

        type = record.temp_record_type
        get_table_name = ModelRegistration.objects.filter(
            model_name=model_name, branch_id=branch_id
        ).first()
        serializers = ModelRegistrationSerializer(get_table_name).data

        workflow_mapping = WorkflowMapping.objects.get(
            table_name=get_table_name, workflow_type=type, branch_id=branch_id
        )
        serializers_data = WorkflowMappingSerializer(workflow_mapping).data

        data = {
            "collectbloodentry": serializer,
            "table_data": serializers,
            "workflow_data": serializers_data,
        }
        return success(data)

    except Exception as e:
        return error(f"An error occurred: {e}")


def delete_collectbloodentry(collectbloodentry_id, model_name):
    """
    Deletes a CollectBloodEntry instance with the given ID.

    Args:
        collectbloodentry_id (int): ID of the CollectBloodEntry to delete.

    Returns:
        dict: A success response if deletion is successful,
              or an error response if an exception occurs.
    """

    try:
        request = get_current_request()
        if not request.user.is_authenticated:
            return error("Login required")

        branch_id = request.user.branch.id

        if is_have_permission(
            request, APP_NAME, "CollectBloodEntry", collectbloodentry_id
        ):
            type = "delete"

            is_authorization = self_authorization_for_delete(
                request, APP_NAME, model_name, collectbloodentry_id, type
            )
            user_ids_resp = get_next_user_from_work_flow(
                request, model_name, temp_instance=collectbloodentry_id, type=type
            )

            sent_auth = WorkflowMapping.objects.get(
                table_name__model_name__iexact=model_name,
                workflow_type=type,
                branch_id=branch_id,
            )

            record = CollectBloodEntryLive.objects.get(
                pk=collectbloodentry_id, branch_id=branch_id
            )
            serializer = CollectBloodEntryLiveSerializer(record).data

            get_table_name = ModelRegistration.objects.get(
                model_name=model_name, branch_id=branch_id
            )
            serializers = ModelRegistrationSerializer(get_table_name).data

            workflow_mapping = WorkflowMapping.objects.get(
                table_name=get_table_name, workflow_type=type, branch_id=branch_id
            )
            serializers_data = WorkflowMappingSerializer(workflow_mapping).data

            if (
                user_ids_resp is not None
                and sent_auth.send_to_authorized == "False"
                and sent_auth.same_user_authorized == "False"
            ):

                obj = delete_record(
                    request, APP_NAME, "CollectBloodEntry", collectbloodentry_id
                )
                return success("Successfully deleted")

            else:
                data = {
                    "CollectBloodEntry": serializer,
                    "table_data": serializers,
                    "workflow_data": serializers_data,
                }
                return success(data)
        else:
            return error("you have no permission to delete the record")

    except CollectBloodEntryLive.DoesNotExist:
        return error("Instance does not exist")
    except Exception as e:
        return error(f"An error occurred: {e}")


def view_collectbloodentry_tempdata(collectbloodentry_id):

    try:
        request = get_current_request()
        if not request.user.is_authenticated:
            return error("Login required")

        branch_id = request.user.branch.id

        record = CollectBloodEntryTemp.objects.get(
            code=collectbloodentry_id, branch_id=branch_id
        )
        serializer = CollectBloodEntryTempSerializer(record).data

        return success(serializer)

    except Exception as e:
        return error(f"An error occurred: {e}")


def view_collectbloodentry_live(collectbloodentry_id):

    try:
        request = get_current_request()
        if not request.user.is_authenticated:
            return error("Login required")

        branch_id = request.user.branch.id

        record = CollectBloodEntryLive.objects.get(
            code=collectbloodentry_id, branch_id=branch_id
        )
        serializer = CollectBloodEntryLiveSerializer(record).data

        return success(serializer)

    except Exception as e:
        return error(f"An error occurred: {e}")


def authorize_request_data_CollectBloodEntry(table_name, approval_user_id, pk):

    try:
        request = get_current_request()
        if not request.user.is_authenticated:
            return error("Login required")

        branch_id = request.user.branch.id

        get_instance = CollectBloodEntryTemp.objects.get(pk=pk, branch_id=branch_id)
        work_flow_type = get_instance.temp_record_type
        req = authorize_request(
            request, table_name, pk, request.user.pk, approval_user_id, work_flow_type
        )
        if req:
            get_instance.temp_status = "unauthorized_sent"
            get_instance.save()

        return success(req)

    except CollectBloodEntryTemp.DoesNotExist:
        return error("Instance does not exist")
    except Exception as e:
        return error(f"An error occurred: {e}")


def authorize_request_data_delete_CollectBloodEntry(table_name, approval_user_id, pk):

    try:
        request = get_current_request()
        if not request.user.is_authenticated:
            return error("Login required")

        branch_id = request.user.branch.id

        get_instance = CollectBloodEntryLive.objects.get(pk=pk, branch_id=branch_id)

        req = authorize_request(
            request, table_name, pk, request.user.pk, approval_user_id, type="delete"
        )
        if req:
            get_instance.temp_status = "unauthorized_sent"
            get_instance.save()
        return success(req)

    except CollectBloodEntryTemp.DoesNotExist:
        return error("Instance does not exist")
    except Exception as e:
        return error(f"An error occurred: {e}")


from blood_bank.models import *
from master.models import *


def create_collectplateletentry(
    collect_id, donor_visit_id, donor_id, blood_group, platelet_unit, expiry_date
):
    """
    Creates a CollectPlateletEntry instance with the provided data.
        Args:
        collect_id, donor_visit_id, donor_id, blood_group, platelet_unit, expiry_date: Keyword arguments for CollectPlateletEntry fields.

    Returns:
        dict: Success or error message.
        APP_NAME = __name__.split('.')[0]

    """
    try:
        request = get_current_request()
        if not request.user.is_authenticated:
            return error("Login required")

        branch_id = request.user.branch.id

        data = {
            "collect_id": collect_id,
            "donor_visit_id": donor_visit_id,
            "donor_id": donor_id,
            "blood_group": blood_group,
            "platelet_unit": platelet_unit,
            "expiry_date": expiry_date,
        }
        data["code"] = generate_random_id("ABC")

        data["branch"] = branch_id
        data_create = data.copy()
        data_create["code"] = generate_random_id("ABC")
        data_create["temp_record_type"] = "create"
        # Initialize the serializer with the data
        serializer_temp = CollectPlateletEntryTempSerializer(data=data_create)
        serializer_live = CollectPlateletEntryLiveSerializer(data=data)

        # Validate and save the serializer data
        if serializer_live.is_valid() and serializer_temp.is_valid():
            temp_instance = serializer_temp.save()
            type = temp_instance.temp_record_type

            model_name = "CollectPlateletEntry"
            record_id = temp_instance.pk
            # Call auditing and authorization functions if needed
            is_audit = model_audit(request, APP_NAME, model_name, record_id)
            is_authorization = self_authorization(
                request, APP_NAME, model_name, record_id, type
            )

            user_ids_resp = get_next_user_from_work_flow(
                request, model_name, temp_instance=record_id, type=type
            )
            if user_ids_resp is None:
                return success(f"Successfully created {temp_instance} Temp ")

        else:
            errors = {
                "temp_errors": serializer_temp.errors,
                "live_errors": serializer_live.errors,
            }
            return error(f"Error: {errors}")
    except ValidationError as e:
        return error(f"Validation Error: {e}")
    except Exception as e:
        return error(f"An error occurred: {e}")


def update_collectplateletentry_temp(
    code,
    type,
    collect_id=None,
    donor_visit_id=None,
    donor_id=None,
    blood_group=None,
    platelet_unit=None,
    expiry_date=None,
):
    """
    Updates a CollectPlateletEntry instance with the provided data.

    Args:
        collectplateletentry_id (int): ID of the CollectPlateletEntry to update.
        collect_id=None, donor_visit_id=None, donor_id=None, blood_group=None, platelet_unit=None, expiry_date=None: Keyword arguments for CollectPlateletEntry fields to update.

    Returns:
        dict: Success or error message.
    """
    try:
        # Get the current request
        request = get_current_request()

        # Check if the user is authenticated
        if not request.user.is_authenticated:
            return error("Login required")

        branch_id = request.user.branch.id

        if is_have_permission(request, APP_NAME, "CollectPlateletEntry", code):

            existing_instance = CollectPlateletEntryTemp.objects.filter(
                code=code
            ).first()

            if existing_instance:
                data = {
                    "collect_id": collect_id,
                    "donor_visit_id": donor_visit_id,
                    "donor_id": donor_id,
                    "blood_group": blood_group,
                    "platelet_unit": platelet_unit,
                    "expiry_date": expiry_date,
                }
                data["code"] = code

                data["branch"] = branch_id
                data["temp_record_type"] = type
                # Initialize the serializer with the data
                serializer_temp = CollectPlateletEntryTempSerializer(
                    existing_instance, data=data
                )

                # Validate and save the serializer data
                if serializer_temp.is_valid():
                    temp_instance = serializer_temp.save()
                    type = temp_instance.temp_record_type

                    model_name = "CollectPlateletEntry"
                    record_id = temp_instance.pk
                    # Call auditing and authorization functions if needed
                    is_audit = model_audit(request, APP_NAME, model_name, record_id)
                    # Call auditing and authorization functions if needed
                    is_authorization = self_authorization(
                        request, APP_NAME, model_name, record_id, type
                    )

                    user_ids_resp = get_next_user_from_work_flow(
                        request, model_name, temp_instance=record_id, type=type
                    )

                    return success(f"Successfully updated {temp_instance} Temp ")

                else:
                    errors = {"temp_errors": serializer_temp.errors}
                    return error(f"Error: {errors}")
            else:
                data = {
                    "collect_id": collect_id,
                    "donor_visit_id": donor_visit_id,
                    "donor_id": donor_id,
                    "blood_group": blood_group,
                    "platelet_unit": platelet_unit,
                    "expiry_date": expiry_date,
                }
                data["code"] = code

                data["branch"] = branch_id
                data["temp_record_type"] = type
                # Initialize the serializer with the data
                serializer_temp = CollectPlateletEntryTempSerializer(data=data)

                # Validate and save the serializer data
                if serializer_temp.is_valid():
                    temp_instance = serializer_temp.save()
                    type = temp_instance.temp_record_type

                    model_name = "CollectPlateletEntry"
                    record_id = temp_instance.pk
                    # Call auditing and authorization functions if needed
                    is_audit = model_audit(request, APP_NAME, model_name, record_id)
                    # Call auditing and authorization functions if needed
                    is_authorization = self_authorization(
                        request, APP_NAME, model_name, record_id, type
                    )

                    user_ids_resp = get_next_user_from_work_flow(
                        request, model_name, temp_instance=record_id, type=type
                    )

                    return success(f"Successfully updated {temp_instance} Temp ")

                else:
                    errors = {"temp_errors": serializer_temp.errors}
                    return error(f"Error: {errors}")
                # return error('No instance found with the provided code to update')

        else:
            return error("you have no permission to update the record")

    except CollectPlateletEntryTemp.DoesNotExist:
        return error("Instance does not exist")
    except ValidationError as e:
        return error(f"Validation Error: {e}")
    except Exception as e:
        return error(f"An error occurred: {e}")


def view_collectplateletentry(collectplateletentry_id=None):
    """
    Retrieves and serializes a CollectPlateletEntry instance by its ID or all instances if ID is None.

    Args:
        CollectPlateletEntry_id (int, optional): ID of the CollectPlateletEntry to retrieve.

    Returns:
        dict: A success response with the serialized data if found,
              or an error response if an exception occurs.
    """

    try:
        request = get_current_request()
        if not request.user.is_authenticated:
            return error("Login required")

        branch_id = request.user.branch.id

        if collectplateletentry_id is not None:
            record = CollectPlateletEntryTemp.objects.get(
                pk=collectplateletentry_id, branch_id=branch_id
            )
            serializer = CollectPlateletEntryTempSerializer(record).data
        else:
            obj = CollectPlateletEntryLive.objects.filter(
                is_deactivate=False, branch_id=branch_id
            )
            mapping = WorkflowMapping.objects.filter(
                branch_id=branch_id,
                table_name__model_name__exact="CollectPlateletEntry",
            )
            work_flow = WorkflowMappingSerializer(mapping, many=True).data
            obj_pa = get_temp_record(request, APP_NAME, "CollectPlateletEntry").filter(
                ~Q(temp_status="unauthorized_sent")
            )
            obj_wait_auth = get_record_for_authorize(
                str(request.user.pk),
                str(request.user.branch.pk),
                "CollectPlateletEntry",
            )
            live_data = CollectPlateletEntryLiveSerializer(obj, many=True).data
            temp_data = CollectPlateletEntryTempSerializer(obj_pa, many=True).data
            auth_request = AuthorizeRequestSerializer(obj_wait_auth, many=True).data
            serializer = {
                "obj": live_data,
                "obj_pa": temp_data,
                "auth_request": auth_request,
                "work_flow": work_flow,
            }
        return success(serializer)

    except Exception as e:
        return error(f"An error occurred: {e}")


def view_collectplateletentry_single(code):
    """
    Retrieves and serializes a NoSeriesLinesA instance by its ID or all instances if ID is None.

    Args:
        NoSeriesLinesA_id (int, optional): ID of the NoSeriesLinesA to retrieve.

    Returns:
        dict: A success response with the serialized data if found,
              or an error response if an exception occurs.
    """

    try:
        request = get_current_request()
        if not request.user.is_authenticated:
            return error("Login required")

        branch_id = request.user.branch.id

        record = CollectPlateletEntryLive.objects.get(pk=code, branch_id=branch_id)
        serializer = CollectPlateletEntryLiveSerializer(record).data

        return success(serializer)

    except Exception as e:
        return error(f"An error occurred: {e}")


def pa_collectplateletentry(collectplateletentry_id, model_name):
    """
    Retrieves and serializes a NoSeriesLinesA instance by its ID or all instances if ID is None.

    Args:
        NoSeriesLinesA_id (int, optional): ID of the NoSeriesLinesA to retrieve.

    Returns:
        dict: A success response with the serialized data if found,
              or an error response if an exception occurs.
    """

    try:
        request = get_current_request()
        if not request.user.is_authenticated:
            return error("Login required")

        branch_id = request.user.branch.id

        record = CollectPlateletEntryTemp.objects.get(
            pk=collectplateletentry_id, branch_id=branch_id
        )
        serializer = CollectPlateletEntryTempSerializer(record).data

        type = record.temp_record_type
        get_table_name = ModelRegistration.objects.filter(
            model_name=model_name, branch_id=branch_id
        ).first()
        serializers = ModelRegistrationSerializer(get_table_name).data

        workflow_mapping = WorkflowMapping.objects.get(
            table_name=get_table_name, workflow_type=type, branch_id=branch_id
        )
        serializers_data = WorkflowMappingSerializer(workflow_mapping).data

        data = {
            "collectplateletentry": serializer,
            "table_data": serializers,
            "workflow_data": serializers_data,
        }
        return success(data)

    except Exception as e:
        return error(f"An error occurred: {e}")


def delete_collectplateletentry(collectplateletentry_id, model_name):
    """
    Deletes a CollectPlateletEntry instance with the given ID.

    Args:
        collectplateletentry_id (int): ID of the CollectPlateletEntry to delete.

    Returns:
        dict: A success response if deletion is successful,
              or an error response if an exception occurs.
    """

    try:
        request = get_current_request()
        if not request.user.is_authenticated:
            return error("Login required")

        branch_id = request.user.branch.id

        if is_have_permission(
            request, APP_NAME, "CollectPlateletEntry", collectplateletentry_id
        ):
            type = "delete"

            is_authorization = self_authorization_for_delete(
                request, APP_NAME, model_name, collectplateletentry_id, type
            )
            user_ids_resp = get_next_user_from_work_flow(
                request, model_name, temp_instance=collectplateletentry_id, type=type
            )

            sent_auth = WorkflowMapping.objects.get(
                table_name__model_name__iexact=model_name,
                workflow_type=type,
                branch_id=branch_id,
            )

            record = CollectPlateletEntryLive.objects.get(
                pk=collectplateletentry_id, branch_id=branch_id
            )
            serializer = CollectPlateletEntryLiveSerializer(record).data

            get_table_name = ModelRegistration.objects.get(
                model_name=model_name, branch_id=branch_id
            )
            serializers = ModelRegistrationSerializer(get_table_name).data

            workflow_mapping = WorkflowMapping.objects.get(
                table_name=get_table_name, workflow_type=type, branch_id=branch_id
            )
            serializers_data = WorkflowMappingSerializer(workflow_mapping).data

            if (
                user_ids_resp is not None
                and sent_auth.send_to_authorized == "False"
                and sent_auth.same_user_authorized == "False"
            ):

                obj = delete_record(
                    request, APP_NAME, "CollectPlateletEntry", collectplateletentry_id
                )
                return success("Successfully deleted")

            else:
                data = {
                    "CollectPlateletEntry": serializer,
                    "table_data": serializers,
                    "workflow_data": serializers_data,
                }
                return success(data)
        else:
            return error("you have no permission to delete the record")

    except CollectPlateletEntryLive.DoesNotExist:
        return error("Instance does not exist")
    except Exception as e:
        return error(f"An error occurred: {e}")


def view_collectplateletentry_tempdata(collectplateletentry_id):

    try:
        request = get_current_request()
        if not request.user.is_authenticated:
            return error("Login required")

        branch_id = request.user.branch.id

        record = CollectPlateletEntryTemp.objects.get(
            code=collectplateletentry_id, branch_id=branch_id
        )
        serializer = CollectPlateletEntryTempSerializer(record).data

        return success(serializer)

    except Exception as e:
        return error(f"An error occurred: {e}")


def view_collectplateletentry_live(collectplateletentry_id):

    try:
        request = get_current_request()
        if not request.user.is_authenticated:
            return error("Login required")

        branch_id = request.user.branch.id

        record = CollectPlateletEntryLive.objects.get(
            code=collectplateletentry_id, branch_id=branch_id
        )
        serializer = CollectPlateletEntryLiveSerializer(record).data

        return success(serializer)

    except Exception as e:
        return error(f"An error occurred: {e}")


def authorize_request_data_CollectPlateletEntry(table_name, approval_user_id, pk):

    try:
        request = get_current_request()
        if not request.user.is_authenticated:
            return error("Login required")

        branch_id = request.user.branch.id

        get_instance = CollectPlateletEntryTemp.objects.get(pk=pk, branch_id=branch_id)
        work_flow_type = get_instance.temp_record_type
        req = authorize_request(
            request, table_name, pk, request.user.pk, approval_user_id, work_flow_type
        )
        if req:
            get_instance.temp_status = "unauthorized_sent"
            get_instance.save()

        return success(req)

    except CollectPlateletEntryTemp.DoesNotExist:
        return error("Instance does not exist")
    except Exception as e:
        return error(f"An error occurred: {e}")


def authorize_request_data_delete_CollectPlateletEntry(
    table_name, approval_user_id, pk
):

    try:
        request = get_current_request()
        if not request.user.is_authenticated:
            return error("Login required")

        branch_id = request.user.branch.id

        get_instance = CollectPlateletEntryLive.objects.get(pk=pk, branch_id=branch_id)

        req = authorize_request(
            request, table_name, pk, request.user.pk, approval_user_id, type="delete"
        )
        if req:
            get_instance.temp_status = "unauthorized_sent"
            get_instance.save()
        return success(req)

    except CollectPlateletEntryTemp.DoesNotExist:
        return error("Instance does not exist")
    except Exception as e:
        return error(f"An error occurred: {e}")


from blood_bank.models import *
from master.models import *


def create_componentsstock(
    collect_id,
    separation_id,
    donor_visit_id,
    donor_id,
    blood_group,
    blood_components,
    component_unit,
    available_stock,
    expiry_date,
):
    """
    Creates a ComponentsStock instance with the provided data.
        Args:
        collect_id, separation_id, donor_visit_id, donor_id, blood_group, blood_components, component_unit, available_stock, expiry_date: Keyword arguments for ComponentsStock fields.

    Returns:
        dict: Success or error message.
        APP_NAME = __name__.split('.')[0]

    """
    try:
        request = get_current_request()
        if not request.user.is_authenticated:
            return error("Login required")

        branch_id = request.user.branch.id

        data = {
            "collect_id": collect_id,
            "separation_id": separation_id,
            "donor_visit_id": donor_visit_id,
            "donor_id": donor_id,
            "blood_group": blood_group,
            "blood_components": blood_components,
            "component_unit": component_unit,
            "available_stock": available_stock,
            "expiry_date": expiry_date,
        }
        data["code"] = generate_random_id("ABC")

        data["branch"] = branch_id
        data_create = data.copy()
        data_create["code"] = generate_random_id("ABC")
        data_create["temp_record_type"] = "create"
        # Initialize the serializer with the data
        serializer_temp = ComponentsStockTempSerializer(data=data_create)
        serializer_live = ComponentsStockLiveSerializer(data=data)

        # Validate and save the serializer data
        if serializer_live.is_valid() and serializer_temp.is_valid():
            temp_instance = serializer_temp.save()
            type = temp_instance.temp_record_type

            model_name = "ComponentsStock"
            record_id = temp_instance.pk
            # Call auditing and authorization functions if needed
            is_audit = model_audit(request, APP_NAME, model_name, record_id)
            is_authorization = self_authorization(
                request, APP_NAME, model_name, record_id, type
            )

            user_ids_resp = get_next_user_from_work_flow(
                request, model_name, temp_instance=record_id, type=type
            )
            if user_ids_resp is None:
                return success(f"Successfully created {temp_instance} Temp ")

        else:
            errors = {
                "temp_errors": serializer_temp.errors,
                "live_errors": serializer_live.errors,
            }
            return error(f"Error: {errors}")
    except ValidationError as e:
        return error(f"Validation Error: {e}")
    except Exception as e:
        return error(f"An error occurred: {e}")


def update_componentsstock_temp(
    code,
    type,
    collect_id=None,
    separation_id=None,
    donor_visit_id=None,
    donor_id=None,
    blood_group=None,
    blood_components=None,
    component_unit=None,
    available_stock=None,
    expiry_date=None,
):
    """
    Updates a ComponentsStock instance with the provided data.

    Args:
        componentsstock_id (int): ID of the ComponentsStock to update.
        collect_id=None, separation_id=None, donor_visit_id=None, donor_id=None, blood_group=None, blood_components=None, component_unit=None, available_stock=None, expiry_date=None: Keyword arguments for ComponentsStock fields to update.

    Returns:
        dict: Success or error message.
    """
    try:
        # Get the current request
        request = get_current_request()

        # Check if the user is authenticated
        if not request.user.is_authenticated:
            return error("Login required")

        branch_id = request.user.branch.id

        if is_have_permission(request, APP_NAME, "ComponentsStock", code):

            existing_instance = ComponentsStockTemp.objects.filter(code=code).first()

            if existing_instance:
                data = {
                    "collect_id": collect_id,
                    "separation_id": separation_id,
                    "donor_visit_id": donor_visit_id,
                    "donor_id": donor_id,
                    "blood_group": blood_group,
                    "blood_components": blood_components,
                    "component_unit": component_unit,
                    "available_stock": available_stock,
                    "expiry_date": expiry_date,
                }
                data["code"] = code

                data["branch"] = branch_id
                data["temp_record_type"] = type
                # Initialize the serializer with the data
                serializer_temp = ComponentsStockTempSerializer(
                    existing_instance, data=data
                )

                # Validate and save the serializer data
                if serializer_temp.is_valid():
                    temp_instance = serializer_temp.save()
                    type = temp_instance.temp_record_type

                    model_name = "ComponentsStock"
                    record_id = temp_instance.pk
                    # Call auditing and authorization functions if needed
                    is_audit = model_audit(request, APP_NAME, model_name, record_id)
                    # Call auditing and authorization functions if needed
                    is_authorization = self_authorization(
                        request, APP_NAME, model_name, record_id, type
                    )

                    user_ids_resp = get_next_user_from_work_flow(
                        request, model_name, temp_instance=record_id, type=type
                    )

                    return success(f"Successfully updated {temp_instance} Temp ")

                else:
                    errors = {"temp_errors": serializer_temp.errors}
                    return error(f"Error: {errors}")
            else:
                data = {
                    "collect_id": collect_id,
                    "separation_id": separation_id,
                    "donor_visit_id": donor_visit_id,
                    "donor_id": donor_id,
                    "blood_group": blood_group,
                    "blood_components": blood_components,
                    "component_unit": component_unit,
                    "available_stock": available_stock,
                    "expiry_date": expiry_date,
                }
                data["code"] = code

                data["branch"] = branch_id
                data["temp_record_type"] = type
                # Initialize the serializer with the data
                serializer_temp = ComponentsStockTempSerializer(data=data)

                # Validate and save the serializer data
                if serializer_temp.is_valid():
                    temp_instance = serializer_temp.save()
                    type = temp_instance.temp_record_type

                    model_name = "ComponentsStock"
                    record_id = temp_instance.pk
                    # Call auditing and authorization functions if needed
                    is_audit = model_audit(request, APP_NAME, model_name, record_id)
                    # Call auditing and authorization functions if needed
                    is_authorization = self_authorization(
                        request, APP_NAME, model_name, record_id, type
                    )

                    user_ids_resp = get_next_user_from_work_flow(
                        request, model_name, temp_instance=record_id, type=type
                    )

                    return success(f"Successfully updated {temp_instance} Temp ")

                else:
                    errors = {"temp_errors": serializer_temp.errors}
                    return error(f"Error: {errors}")
                # return error('No instance found with the provided code to update')

        else:
            return error("you have no permission to update the record")

    except ComponentsStockTemp.DoesNotExist:
        return error("Instance does not exist")
    except ValidationError as e:
        return error(f"Validation Error: {e}")
    except Exception as e:
        return error(f"An error occurred: {e}")


def view_componentsstock(componentsstock_id=None):
    """
    Retrieves and serializes a ComponentsStock instance by its ID or all instances if ID is None.

    Args:
        ComponentsStock_id (int, optional): ID of the ComponentsStock to retrieve.

    Returns:
        dict: A success response with the serialized data if found,
              or an error response if an exception occurs.
    """

    try:
        request = get_current_request()
        if not request.user.is_authenticated:
            return error("Login required")

        branch_id = request.user.branch.id

        if componentsstock_id is not None:
            record = ComponentsStockTemp.objects.get(
                pk=componentsstock_id, branch_id=branch_id
            )
            serializer = ComponentsStockTempSerializer(record).data
        else:
            obj = ComponentsStockLive.objects.filter(
                is_deactivate=False, branch_id=branch_id
            )
            mapping = WorkflowMapping.objects.filter(
                branch_id=branch_id, table_name__model_name__exact="ComponentsStock"
            )
            work_flow = WorkflowMappingSerializer(mapping, many=True).data
            obj_pa = get_temp_record(request, APP_NAME, "ComponentsStock").filter(
                ~Q(temp_status="unauthorized_sent")
            )
            obj_wait_auth = get_record_for_authorize(
                str(request.user.pk), str(request.user.branch.pk), "ComponentsStock"
            )
            live_data = ComponentsStockLiveSerializer(obj, many=True).data
            temp_data = ComponentsStockTempSerializer(obj_pa, many=True).data
            auth_request = AuthorizeRequestSerializer(obj_wait_auth, many=True).data
            serializer = {
                "obj": live_data,
                "obj_pa": temp_data,
                "auth_request": auth_request,
                "work_flow": work_flow,
            }
        return success(serializer)

    except Exception as e:
        return error(f"An error occurred: {e}")


def view_componentsstock_single(code):
    """
    Retrieves and serializes a NoSeriesLinesA instance by its ID or all instances if ID is None.

    Args:
        NoSeriesLinesA_id (int, optional): ID of the NoSeriesLinesA to retrieve.

    Returns:
        dict: A success response with the serialized data if found,
              or an error response if an exception occurs.
    """

    try:
        request = get_current_request()
        if not request.user.is_authenticated:
            return error("Login required")

        branch_id = request.user.branch.id

        record = ComponentsStockLive.objects.get(pk=code, branch_id=branch_id)
        serializer = ComponentsStockLiveSerializer(record).data

        return success(serializer)

    except Exception as e:
        return error(f"An error occurred: {e}")


def pa_componentsstock(componentsstock_id, model_name):
    """
    Retrieves and serializes a NoSeriesLinesA instance by its ID or all instances if ID is None.

    Args:
        NoSeriesLinesA_id (int, optional): ID of the NoSeriesLinesA to retrieve.

    Returns:
        dict: A success response with the serialized data if found,
              or an error response if an exception occurs.
    """

    try:
        request = get_current_request()
        if not request.user.is_authenticated:
            return error("Login required")

        branch_id = request.user.branch.id

        record = ComponentsStockTemp.objects.get(
            pk=componentsstock_id, branch_id=branch_id
        )
        serializer = ComponentsStockTempSerializer(record).data

        type = record.temp_record_type
        get_table_name = ModelRegistration.objects.filter(
            model_name=model_name, branch_id=branch_id
        ).first()
        serializers = ModelRegistrationSerializer(get_table_name).data

        workflow_mapping = WorkflowMapping.objects.get(
            table_name=get_table_name, workflow_type=type, branch_id=branch_id
        )
        serializers_data = WorkflowMappingSerializer(workflow_mapping).data

        data = {
            "componentsstock": serializer,
            "table_data": serializers,
            "workflow_data": serializers_data,
        }
        return success(data)

    except Exception as e:
        return error(f"An error occurred: {e}")


def delete_componentsstock(componentsstock_id, model_name):
    """
    Deletes a ComponentsStock instance with the given ID.

    Args:
        componentsstock_id (int): ID of the ComponentsStock to delete.

    Returns:
        dict: A success response if deletion is successful,
              or an error response if an exception occurs.
    """

    try:
        request = get_current_request()
        if not request.user.is_authenticated:
            return error("Login required")

        branch_id = request.user.branch.id

        if is_have_permission(request, APP_NAME, "ComponentsStock", componentsstock_id):
            type = "delete"

            is_authorization = self_authorization_for_delete(
                request, APP_NAME, model_name, componentsstock_id, type
            )
            user_ids_resp = get_next_user_from_work_flow(
                request, model_name, temp_instance=componentsstock_id, type=type
            )

            sent_auth = WorkflowMapping.objects.get(
                table_name__model_name__iexact=model_name,
                workflow_type=type,
                branch_id=branch_id,
            )

            record = ComponentsStockLive.objects.get(
                pk=componentsstock_id, branch_id=branch_id
            )
            serializer = ComponentsStockLiveSerializer(record).data

            get_table_name = ModelRegistration.objects.get(
                model_name=model_name, branch_id=branch_id
            )
            serializers = ModelRegistrationSerializer(get_table_name).data

            workflow_mapping = WorkflowMapping.objects.get(
                table_name=get_table_name, workflow_type=type, branch_id=branch_id
            )
            serializers_data = WorkflowMappingSerializer(workflow_mapping).data

            if (
                user_ids_resp is not None
                and sent_auth.send_to_authorized == "False"
                and sent_auth.same_user_authorized == "False"
            ):

                obj = delete_record(
                    request, APP_NAME, "ComponentsStock", componentsstock_id
                )
                return success("Successfully deleted")

            else:
                data = {
                    "ComponentsStock": serializer,
                    "table_data": serializers,
                    "workflow_data": serializers_data,
                }
                return success(data)
        else:
            return error("you have no permission to delete the record")

    except ComponentsStockLive.DoesNotExist:
        return error("Instance does not exist")
    except Exception as e:
        return error(f"An error occurred: {e}")


def view_componentsstock_tempdata(componentsstock_id):

    try:
        request = get_current_request()
        if not request.user.is_authenticated:
            return error("Login required")

        branch_id = request.user.branch.id

        record = ComponentsStockTemp.objects.get(
            code=componentsstock_id, branch_id=branch_id
        )
        serializer = ComponentsStockTempSerializer(record).data

        return success(serializer)

    except Exception as e:
        return error(f"An error occurred: {e}")


def view_componentsstock_live(componentsstock_id):

    try:
        request = get_current_request()
        if not request.user.is_authenticated:
            return error("Login required")

        branch_id = request.user.branch.id

        record = ComponentsStockLive.objects.get(
            code=componentsstock_id, branch_id=branch_id
        )
        serializer = ComponentsStockLiveSerializer(record).data

        return success(serializer)

    except Exception as e:
        return error(f"An error occurred: {e}")


def authorize_request_data_ComponentsStock(table_name, approval_user_id, pk):

    try:
        request = get_current_request()
        if not request.user.is_authenticated:
            return error("Login required")

        branch_id = request.user.branch.id

        get_instance = ComponentsStockTemp.objects.get(pk=pk, branch_id=branch_id)
        work_flow_type = get_instance.temp_record_type
        req = authorize_request(
            request, table_name, pk, request.user.pk, approval_user_id, work_flow_type
        )
        if req:
            get_instance.temp_status = "unauthorized_sent"
            get_instance.save()

        return success(req)

    except ComponentsStockTemp.DoesNotExist:
        return error("Instance does not exist")
    except Exception as e:
        return error(f"An error occurred: {e}")


def authorize_request_data_delete_ComponentsStock(table_name, approval_user_id, pk):

    try:
        request = get_current_request()
        if not request.user.is_authenticated:
            return error("Login required")

        branch_id = request.user.branch.id

        get_instance = ComponentsStockLive.objects.get(pk=pk, branch_id=branch_id)

        req = authorize_request(
            request, table_name, pk, request.user.pk, approval_user_id, type="delete"
        )
        if req:
            get_instance.temp_status = "unauthorized_sent"
            get_instance.save()
        return success(req)

    except ComponentsStockTemp.DoesNotExist:
        return error("Instance does not exist")
    except Exception as e:
        return error(f"An error occurred: {e}")


from blood_bank.models import *
import datetime


def create_donorresultdetail(
    donor_id,
    date,
    weight,
    pulse,
    hb,
    blood_pressure,
    temperature,
    donate_previous,
    last_time_donate_date,
    had_anything,
    donor_type,
    blood_service=None,
    service_result=None,
    blood_sample=None,
):
    """
    Creates a DonorResultDetail instance with the provided data.
        Args:
        result_id, donor_visit_id, date, donor_id, weight, pulse, hb, blood_pressure, temperature, donate_previous, last_time_donate_date, had_anything, blood_service, service_result, blood_sample: Keyword arguments for DonorResultDetail fields.

    Returns:
        dict: Success or error message.
        APP_NAME = __name__.split('.')[0]

    """
    try:
        request = get_current_request()
        if not request.user.is_authenticated:
            return error("Login required")

        branch_id = request.user.branch.id
        print(
            "hiiiiiiiiiiiiiiiiiiiiiiiiii33",
            donor_id,
            weight,
            pulse,
            hb,
            blood_pressure,
            temperature,
            donate_previous,
            last_time_donate_date,
            had_anything,
            donor_type,
            date,
        )

        # record = PatientsRegistrationsAllInOneLive.objects.get(uhid=uhid,branch_id=branch_id)
        # record1 = PatientVisitMainsLive.objects.get(visit_id=visit_id,branch_id=branch_id)

        doner_visit = create_donorvisit(date, donor_id, donor_type)
        print("doner_visit", doner_visit)
        print("doner_visit----------", doner_visit["data"])
        print("doner_visit----------status", doner_visit["status_code"])

        if doner_visit["status_code"] == 0:
            data = {
                "result_id": generate_random_id("ABC"),
                "donor_visit_id": doner_visit["data"],
                "date": date,
                "donor_id": donor_id,
                "weight": weight,
                "pulse": pulse,
                "hb": hb,
                "blood_pressure": blood_pressure,
                "temperature": temperature,
                "donate_previous": donate_previous,
                "last_time_donate_date": last_time_donate_date,
                "had_anything": had_anything,
                "blood_service": blood_service,
                "service_result": service_result,
                "blood_sample": blood_sample,
            }
            data["code"] = generate_random_id("ABC")

            data["branch"] = branch_id
            data_create = data.copy()
            data_create["code"] = generate_random_id("ABC")
            data_create["temp_record_type"] = "create"
            # Initialize the serializer with the data
            serializer_temp = DonorResultDetailTempSerializer(data=data_create)
            serializer_live = DonorResultDetailLiveSerializer(data=data)

            # Validate and save the serializer data
            if serializer_live.is_valid() and serializer_temp.is_valid():
                temp_instance = serializer_temp.save()
                type = temp_instance.temp_record_type

                model_name = "DonorResultDetail"
                record_id = temp_instance.pk
                # Call auditing and authorization functions if needed
                is_audit = model_audit(request, APP_NAME, model_name, record_id)
                is_authorization = self_authorization(
                    request, APP_NAME, model_name, record_id, type
                )

                user_ids_resp = get_next_user_from_work_flow(
                    request, model_name, temp_instance=record_id, type=type
                )
                if user_ids_resp is None:
                    return success(f"Successfully created {temp_instance} Temp ")

            else:
                errors = {
                    "temp_errors": serializer_temp.errors,
                    "live_errors": serializer_live.errors,
                }
                return error(f"Error: {errors}")
    except ValidationError as e:
        return error(f"Validation Error: {e}")
    except Exception as e:
        return error(f"An error occurred: {e}")


def update_donorresultdetail_temp(
    code,
    type,
    result_id=None,
    donor_visit_id=None,
    date=None,
    donor_id=None,
    weight=None,
    pulse=None,
    hb=None,
    blood_pressure=None,
    temperature=None,
    donate_previous=None,
    last_time_donate_date=None,
    had_anything=None,
    blood_service=None,
    service_result=None,
    blood_sample=None,
):
    """
    Updates a DonorResultDetail instance with the provided data.

    Args:
        donorresultdetail_id (int): ID of the DonorResultDetail to update.
        result_id=None, donor_visit_id=None, date=None, donor_id=None, weight=None, pulse=None, hb=None, blood_pressure=None, temperature=None, donate_previous=None, last_time_donate_date=None, had_anything=None, blood_service=None, service_result=None, blood_sample=None: Keyword arguments for DonorResultDetail fields to update.

    Returns:
        dict: Success or error message.
    """
    try:
        # Get the current request
        request = get_current_request()

        # Check if the user is authenticated
        if not request.user.is_authenticated:
            return error("Login required")

        branch_id = request.user.branch.id

        if is_have_permission(request, APP_NAME, "DonorResultDetail", code):

            existing_instance = DonorResultDetailTemp.objects.filter(code=code).first()

            if existing_instance:
                data = {
                    "result_id": result_id,
                    "donor_visit_id": donor_visit_id,
                    "date": date,
                    "donor_id": donor_id,
                    "weight": weight,
                    "pulse": pulse,
                    "hb": hb,
                    "blood_pressure": blood_pressure,
                    "temperature": temperature,
                    "donate_previous": donate_previous,
                    "last_time_donate_date": last_time_donate_date,
                    "had_anything": had_anything,
                    "blood_service": blood_service,
                    "service_result": service_result,
                    "blood_sample": blood_sample,
                }
                data["code"] = code

                data["branch"] = branch_id
                data["temp_record_type"] = type
                # Initialize the serializer with the data
                serializer_temp = DonorResultDetailTempSerializer(
                    existing_instance, data=data
                )

                # Validate and save the serializer data
                if serializer_temp.is_valid():
                    temp_instance = serializer_temp.save()
                    type = temp_instance.temp_record_type

                    model_name = "DonorResultDetail"
                    record_id = temp_instance.pk
                    # Call auditing and authorization functions if needed
                    is_audit = model_audit(request, APP_NAME, model_name, record_id)
                    # Call auditing and authorization functions if needed
                    is_authorization = self_authorization(
                        request, APP_NAME, model_name, record_id, type
                    )

                    user_ids_resp = get_next_user_from_work_flow(
                        request, model_name, temp_instance=record_id, type=type
                    )

                    return success(f"Successfully updated {temp_instance} Temp ")

                else:
                    errors = {"temp_errors": serializer_temp.errors}
                    return error(f"Error: {errors}")
            else:
                data = {
                    "result_id": result_id,
                    "donor_visit_id": donor_visit_id,
                    "date": date,
                    "donor_id": donor_id,
                    "weight": weight,
                    "pulse": pulse,
                    "hb": hb,
                    "blood_pressure": blood_pressure,
                    "temperature": temperature,
                    "donate_previous": donate_previous,
                    "last_time_donate_date": last_time_donate_date,
                    "had_anything": had_anything,
                    "blood_service": blood_service,
                    "service_result": service_result,
                    "blood_sample": blood_sample,
                }
                data["code"] = code

                data["branch"] = branch_id
                data["temp_record_type"] = type
                # Initialize the serializer with the data
                serializer_temp = DonorResultDetailTempSerializer(data=data)

                # Validate and save the serializer data
                if serializer_temp.is_valid():
                    temp_instance = serializer_temp.save()
                    type = temp_instance.temp_record_type

                    model_name = "DonorResultDetail"
                    record_id = temp_instance.pk
                    # Call auditing and authorization functions if needed
                    is_audit = model_audit(request, APP_NAME, model_name, record_id)
                    # Call auditing and authorization functions if needed
                    is_authorization = self_authorization(
                        request, APP_NAME, model_name, record_id, type
                    )

                    user_ids_resp = get_next_user_from_work_flow(
                        request, model_name, temp_instance=record_id, type=type
                    )

                    return success(f"Successfully updated {temp_instance} Temp ")

                else:
                    errors = {"temp_errors": serializer_temp.errors}
                    return error(f"Error: {errors}")
                # return error('No instance found with the provided code to update')

        else:
            return error("you have no permission to update the record")

    except DonorResultDetailTemp.DoesNotExist:
        return error("Instance does not exist")
    except ValidationError as e:
        return error(f"Validation Error: {e}")
    except Exception as e:
        return error(f"An error occurred: {e}")


def view_donorresultdetail(donorresultdetail_id=None):
    """
    Retrieves and serializes a DonorResultDetail instance by its ID or all instances if ID is None.

    Args:
        DonorResultDetail_id (int, optional): ID of the DonorResultDetail to retrieve.

    Returns:
        dict: A success response with the serialized data if found,
              or an error response if an exception occurs.
    """

    try:
        request = get_current_request()
        if not request.user.is_authenticated:
            return error("Login required")

        branch_id = request.user.branch.id

        if donorresultdetail_id is not None:
            record = DonorResultDetailTemp.objects.get(
                pk=donorresultdetail_id, branch_id=branch_id
            )
            serializer = DonorResultDetailTempSerializer(record).data
        else:
            obj = DonorResultDetailLive.objects.filter(
                is_deactivate=False, branch_id=branch_id
            )
            mapping = WorkflowMapping.objects.filter(
                branch_id=branch_id, table_name__model_name__exact="DonorResultDetail"
            )
            work_flow = WorkflowMappingSerializer(mapping, many=True).data
            obj_pa = get_temp_record(request, APP_NAME, "DonorResultDetail").filter(
                ~Q(temp_status="unauthorized_sent")
            )
            obj_wait_auth = get_record_for_authorize(
                str(request.user.pk), str(request.user.branch.pk), "DonorResultDetail"
            )
            live_data = DonorResultDetailLiveSerializer(obj, many=True).data
            temp_data = DonorResultDetailTempSerializer(obj_pa, many=True).data
            auth_request = AuthorizeRequestSerializer(obj_wait_auth, many=True).data
            serializer = {
                "obj": live_data,
                "obj_pa": temp_data,
                "auth_request": auth_request,
                "work_flow": work_flow,
            }
        return success(serializer)

    except Exception as e:
        return error(f"An error occurred: {e}")


def view_donorresultdetail_single(code=None, donor_id=None, visit_id=None):
    """
    Retrieves and serializes a NoSeriesLinesA instance by its ID or all instances if ID is None.

    Args:
        NoSeriesLinesA_id (int, optional): ID of the NoSeriesLinesA to retrieve.

    Returns:
        dict: A success response with the serialized data if found,
              or an error response if an exception occurs.
    """

    try:
        request = get_current_request()
        if not request.user.is_authenticated:
            return error("Login required")

        branch_id = request.user.branch.id

        if donor_id is not None and visit_id is not None:
            record = DonorResultDetailLive.objects.filter(
                donor_id=donor_id, donor_visit_id=visit_id, branch_id=branch_id
            ).last()
            serializer = DonorResultDetailLiveSerializer(record).data
        else:
            record = DonorResultDetailLive.objects.get(pk=code, branch_id=branch_id)
            serializer = DonorResultDetailLiveSerializer(record).data

        return success(serializer)

    except Exception as e:
        return error(f"An error occurred: {e}")


def pa_donorresultdetail(donorresultdetail_id, model_name):
    """
    Retrieves and serializes a NoSeriesLinesA instance by its ID or all instances if ID is None.

    Args:
        NoSeriesLinesA_id (int, optional): ID of the NoSeriesLinesA to retrieve.

    Returns:
        dict: A success response with the serialized data if found,
              or an error response if an exception occurs.
    """

    try:
        request = get_current_request()
        if not request.user.is_authenticated:
            return error("Login required")

        branch_id = request.user.branch.id

        record = DonorResultDetailTemp.objects.get(
            pk=donorresultdetail_id, branch_id=branch_id
        )
        serializer = DonorResultDetailTempSerializer(record).data

        type = record.temp_record_type
        get_table_name = ModelRegistration.objects.filter(
            model_name=model_name, branch_id=branch_id
        ).first()
        serializers = ModelRegistrationSerializer(get_table_name).data

        workflow_mapping = WorkflowMapping.objects.get(
            table_name=get_table_name, workflow_type=type, branch_id=branch_id
        )
        serializers_data = WorkflowMappingSerializer(workflow_mapping).data

        data = {
            "donorresultdetail": serializer,
            "table_data": serializers,
            "workflow_data": serializers_data,
        }
        return success(data)

    except Exception as e:
        return error(f"An error occurred: {e}")


def delete_donorresultdetail(donorresultdetail_id, model_name):
    """
    Deletes a DonorResultDetail instance with the given ID.

    Args:
        donorresultdetail_id (int): ID of the DonorResultDetail to delete.

    Returns:
        dict: A success response if deletion is successful,
              or an error response if an exception occurs.
    """

    try:
        request = get_current_request()
        if not request.user.is_authenticated:
            return error("Login required")

        branch_id = request.user.branch.id

        if is_have_permission(
            request, APP_NAME, "DonorResultDetail", donorresultdetail_id
        ):
            type = "delete"

            is_authorization = self_authorization_for_delete(
                request, APP_NAME, model_name, donorresultdetail_id, type
            )
            user_ids_resp = get_next_user_from_work_flow(
                request, model_name, temp_instance=donorresultdetail_id, type=type
            )

            sent_auth = WorkflowMapping.objects.get(
                table_name__model_name__iexact=model_name,
                workflow_type=type,
                branch_id=branch_id,
            )

            record = DonorResultDetailLive.objects.get(
                pk=donorresultdetail_id, branch_id=branch_id
            )
            serializer = DonorResultDetailLiveSerializer(record).data

            get_table_name = ModelRegistration.objects.get(
                model_name=model_name, branch_id=branch_id
            )
            serializers = ModelRegistrationSerializer(get_table_name).data

            workflow_mapping = WorkflowMapping.objects.get(
                table_name=get_table_name, workflow_type=type, branch_id=branch_id
            )
            serializers_data = WorkflowMappingSerializer(workflow_mapping).data

            if (
                user_ids_resp is not None
                and sent_auth.send_to_authorized == "False"
                and sent_auth.same_user_authorized == "False"
            ):

                obj = delete_record(
                    request, APP_NAME, "DonorResultDetail", donorresultdetail_id
                )
                return success("Successfully deleted")

            else:
                data = {
                    "DonorResultDetail": serializer,
                    "table_data": serializers,
                    "workflow_data": serializers_data,
                }
                return success(data)
        else:
            return error("you have no permission to delete the record")

    except DonorResultDetailLive.DoesNotExist:
        return error("Instance does not exist")
    except Exception as e:
        return error(f"An error occurred: {e}")


def view_donorresultdetail_tempdata(donorresultdetail_id):

    try:
        request = get_current_request()
        if not request.user.is_authenticated:
            return error("Login required")

        branch_id = request.user.branch.id

        record = DonorResultDetailTemp.objects.get(
            code=donorresultdetail_id, branch_id=branch_id
        )
        serializer = DonorResultDetailTempSerializer(record).data

        return success(serializer)

    except Exception as e:
        return error(f"An error occurred: {e}")


def view_donorresultdetail_live(donorresultdetail_id):

    try:
        request = get_current_request()
        if not request.user.is_authenticated:
            return error("Login required")

        branch_id = request.user.branch.id

        record = DonorResultDetailLive.objects.get(
            code=donorresultdetail_id, branch_id=branch_id
        )
        serializer = DonorResultDetailLiveSerializer(record).data

        return success(serializer)

    except Exception as e:
        return error(f"An error occurred: {e}")


def authorize_request_data_DonorResultDetail(table_name, approval_user_id, pk):

    try:
        request = get_current_request()
        if not request.user.is_authenticated:
            return error("Login required")

        branch_id = request.user.branch.id

        get_instance = DonorResultDetailTemp.objects.get(pk=pk, branch_id=branch_id)
        work_flow_type = get_instance.temp_record_type
        req = authorize_request(
            request, table_name, pk, request.user.pk, approval_user_id, work_flow_type
        )
        if req:
            get_instance.temp_status = "unauthorized_sent"
            get_instance.save()

        return success(req)

    except DonorResultDetailTemp.DoesNotExist:
        return error("Instance does not exist")
    except Exception as e:
        return error(f"An error occurred: {e}")


def authorize_request_data_delete_DonorResultDetail(table_name, approval_user_id, pk):

    try:
        request = get_current_request()
        if not request.user.is_authenticated:
            return error("Login required")

        branch_id = request.user.branch.id

        get_instance = DonorResultDetailLive.objects.get(pk=pk, branch_id=branch_id)

        req = authorize_request(
            request, table_name, pk, request.user.pk, approval_user_id, type="delete"
        )
        if req:
            get_instance.temp_status = "unauthorized_sent"
            get_instance.save()
        return success(req)

    except DonorResultDetailTemp.DoesNotExist:
        return error("Instance does not exist")
    except Exception as e:
        return error(f"An error occurred: {e}")


from registration.models import *
from in_patient.models import *
from master.models import *
from blood_bank.models import *


def create_bloodrequestward(
    request_id,
    uhid,
    admission_id,
    blood_group,
    blood_unit,
    received_blood_unit,
    purpose,
    request,
    blood_components,
):
    """
    Creates a BloodRequestWard instance with the provided data.
        Args:
        request_id, uhid, admission_id, blood_group, blood_unit, received_blood_unit, purpose, request, blood_components: Keyword arguments for BloodRequestWard fields.

    Returns:
        dict: Success or error message.
        APP_NAME = __name__.split('.')[0]

    """
    try:
        request = get_current_request()
        if not request.user.is_authenticated:
            return error("Login required")

        branch_id = request.user.branch.id

        data = {
            "request_id": request_id,
            "uhid": uhid,
            "admission_id": admission_id,
            "blood_group": blood_group,
            "blood_unit": blood_unit,
            "received_blood_unit": received_blood_unit,
            "purpose": purpose,
            "request": request,
            "blood_components": blood_components,
        }
        data["code"] = generate_random_id("ABC")

        data["branch"] = branch_id
        data_create = data.copy()
        data_create["code"] = generate_random_id("ABC")
        data_create["temp_record_type"] = "create"
        # Initialize the serializer with the data
        serializer_temp = BloodRequestWardTempSerializer(data=data_create)
        serializer_live = BloodRequestWardLiveSerializer(data=data)

        # Validate and save the serializer data
        if serializer_live.is_valid() and serializer_temp.is_valid():
            temp_instance = serializer_temp.save()
            type = temp_instance.temp_record_type

            model_name = "BloodRequestWard"
            record_id = temp_instance.pk
            # Call auditing and authorization functions if needed
            is_audit = model_audit(request, APP_NAME, model_name, record_id)
            is_authorization = self_authorization(
                request, APP_NAME, model_name, record_id, type
            )

            user_ids_resp = get_next_user_from_work_flow(
                request, model_name, temp_instance=record_id, type=type
            )
            if user_ids_resp is None:
                return success(f"Successfully created {temp_instance} Temp ")

        else:
            errors = {
                "temp_errors": serializer_temp.errors,
                "live_errors": serializer_live.errors,
            }
            return error(f"Error: {errors}")
    except ValidationError as e:
        return error(f"Validation Error: {e}")
    except Exception as e:
        return error(f"An error occurred: {e}")


def update_bloodrequestward_temp(
    code,
    type,
    request_id=None,
    uhid=None,
    admission_id=None,
    blood_group=None,
    blood_unit=None,
    received_blood_unit=None,
    purpose=None,
    request=None,
    blood_components=None,
):
    """
    Updates a BloodRequestWard instance with the provided data.

    Args:
        bloodrequestward_id (int): ID of the BloodRequestWard to update.
        request_id=None, uhid=None, admission_id=None, blood_group=None, blood_unit=None, received_blood_unit=None, purpose=None, request=None, blood_components=None: Keyword arguments for BloodRequestWard fields to update.

    Returns:
        dict: Success or error message.
    """
    try:
        # Get the current request
        request = get_current_request()

        # Check if the user is authenticated
        if not request.user.is_authenticated:
            return error("Login required")

        branch_id = request.user.branch.id

        if is_have_permission(request, APP_NAME, "BloodRequestWard", code):

            existing_instance = BloodRequestWardTemp.objects.filter(code=code).first()

            if existing_instance:
                data = {
                    "request_id": request_id,
                    "uhid": uhid,
                    "admission_id": admission_id,
                    "blood_group": blood_group,
                    "blood_unit": blood_unit,
                    "received_blood_unit": received_blood_unit,
                    "purpose": purpose,
                    "request": request,
                    "blood_components": blood_components,
                }
                data["code"] = code

                data["branch"] = branch_id
                data["temp_record_type"] = type
                # Initialize the serializer with the data
                serializer_temp = BloodRequestWardTempSerializer(
                    existing_instance, data=data
                )

                # Validate and save the serializer data
                if serializer_temp.is_valid():
                    temp_instance = serializer_temp.save()
                    type = temp_instance.temp_record_type

                    model_name = "BloodRequestWard"
                    record_id = temp_instance.pk
                    # Call auditing and authorization functions if needed
                    is_audit = model_audit(request, APP_NAME, model_name, record_id)
                    # Call auditing and authorization functions if needed
                    is_authorization = self_authorization(
                        request, APP_NAME, model_name, record_id, type
                    )

                    user_ids_resp = get_next_user_from_work_flow(
                        request, model_name, temp_instance=record_id, type=type
                    )

                    return success(f"Successfully updated {temp_instance} Temp ")

                else:
                    errors = {"temp_errors": serializer_temp.errors}
                    return error(f"Error: {errors}")
            else:
                data = {
                    "request_id": request_id,
                    "uhid": uhid,
                    "admission_id": admission_id,
                    "blood_group": blood_group,
                    "blood_unit": blood_unit,
                    "received_blood_unit": received_blood_unit,
                    "purpose": purpose,
                    "request": request,
                    "blood_components": blood_components,
                }
                data["code"] = code

                data["branch"] = branch_id
                data["temp_record_type"] = type
                # Initialize the serializer with the data
                serializer_temp = BloodRequestWardTempSerializer(data=data)

                # Validate and save the serializer data
                if serializer_temp.is_valid():
                    temp_instance = serializer_temp.save()
                    type = temp_instance.temp_record_type

                    model_name = "BloodRequestWard"
                    record_id = temp_instance.pk
                    # Call auditing and authorization functions if needed
                    is_audit = model_audit(request, APP_NAME, model_name, record_id)
                    # Call auditing and authorization functions if needed
                    is_authorization = self_authorization(
                        request, APP_NAME, model_name, record_id, type
                    )

                    user_ids_resp = get_next_user_from_work_flow(
                        request, model_name, temp_instance=record_id, type=type
                    )

                    return success(f"Successfully updated {temp_instance} Temp ")

                else:
                    errors = {"temp_errors": serializer_temp.errors}
                    return error(f"Error: {errors}")
                # return error('No instance found with the provided code to update')

        else:
            return error("you have no permission to update the record")

    except BloodRequestWardTemp.DoesNotExist:
        return error("Instance does not exist")
    except ValidationError as e:
        return error(f"Validation Error: {e}")
    except Exception as e:
        return error(f"An error occurred: {e}")


def view_bloodrequestward(bloodrequestward_id=None, pending=None):
    """
    Retrieves and serializes a BloodRequestWard instance by its ID or all instances if ID is None.

    Args:
        BloodRequestWard_id (int, optional): ID of the BloodRequestWard to retrieve.

    Returns:
        dict: A success response with the serialized data if found,
              or an error response if an exception occurs.
    """

    try:
        request = get_current_request()
        if not request.user.is_authenticated:
            return error("Login required")

        branch_id = request.user.branch.id

        if bloodrequestward_id is not None:
            record = BloodRequestWardTemp.objects.get(
                pk=bloodrequestward_id, branch_id=branch_id
            )
            serializer = BloodRequestWardTempSerializer(record).data
        elif pending == True:
            record = BloodRequestWardLive.objects.filter(
                pk=bloodrequestward_id, branch_id=branch_id
            )
            serializer = BloodRequestWardLiveSerializer(record).data
        else:
            obj = BloodRequestWardLive.objects.filter(
                is_deactivate=False, branch_id=branch_id
            )
            mapping = WorkflowMapping.objects.filter(
                branch_id=branch_id, table_name__model_name__exact="BloodRequestWard"
            )
            work_flow = WorkflowMappingSerializer(mapping, many=True).data
            obj_pa = get_temp_record(request, APP_NAME, "BloodRequestWard").filter(
                ~Q(temp_status="unauthorized_sent")
            )
            obj_wait_auth = get_record_for_authorize(
                str(request.user.pk), str(request.user.branch.pk), "BloodRequestWard"
            )
            live_data = BloodRequestWardLiveSerializer(obj, many=True).data
            temp_data = BloodRequestWardTempSerializer(obj_pa, many=True).data
            auth_request = AuthorizeRequestSerializer(obj_wait_auth, many=True).data
            serializer = {
                "obj": live_data,
                "obj_pa": temp_data,
                "auth_request": auth_request,
                "work_flow": work_flow,
            }
        return success(serializer)

    except Exception as e:
        return error(f"An error occurred: {e}")


def view_bloodrequestward_single(code):
    """
    Retrieves and serializes a NoSeriesLinesA instance by its ID or all instances if ID is None.

    Args:
        NoSeriesLinesA_id (int, optional): ID of the NoSeriesLinesA to retrieve.

    Returns:
        dict: A success response with the serialized data if found,
              or an error response if an exception occurs.
    """

    try:
        request = get_current_request()
        if not request.user.is_authenticated:
            return error("Login required")

        branch_id = request.user.branch.id

        record = BloodRequestWardLive.objects.get(pk=code, branch_id=branch_id)
        serializer = BloodRequestWardLiveSerializer(record).data

        return success(serializer)

    except Exception as e:
        return error(f"An error occurred: {e}")


def pa_bloodrequestward(bloodrequestward_id, model_name):
    """
    Retrieves and serializes a NoSeriesLinesA instance by its ID or all instances if ID is None.

    Args:
        NoSeriesLinesA_id (int, optional): ID of the NoSeriesLinesA to retrieve.

    Returns:
        dict: A success response with the serialized data if found,
              or an error response if an exception occurs.
    """

    try:
        request = get_current_request()
        if not request.user.is_authenticated:
            return error("Login required")

        branch_id = request.user.branch.id

        record = BloodRequestWardTemp.objects.get(
            pk=bloodrequestward_id, branch_id=branch_id
        )
        serializer = BloodRequestWardTempSerializer(record).data

        type = record.temp_record_type
        get_table_name = ModelRegistration.objects.filter(
            model_name=model_name, branch_id=branch_id
        ).first()
        serializers = ModelRegistrationSerializer(get_table_name).data

        workflow_mapping = WorkflowMapping.objects.get(
            table_name=get_table_name, workflow_type=type, branch_id=branch_id
        )
        serializers_data = WorkflowMappingSerializer(workflow_mapping).data

        data = {
            "bloodrequestward": serializer,
            "table_data": serializers,
            "workflow_data": serializers_data,
        }
        return success(data)

    except Exception as e:
        return error(f"An error occurred: {e}")


def delete_bloodrequestward(bloodrequestward_id, model_name):
    """
    Deletes a BloodRequestWard instance with the given ID.

    Args:
        bloodrequestward_id (int): ID of the BloodRequestWard to delete.

    Returns:
        dict: A success response if deletion is successful,
              or an error response if an exception occurs.
    """

    try:
        request = get_current_request()
        if not request.user.is_authenticated:
            return error("Login required")

        branch_id = request.user.branch.id

        if is_have_permission(
            request, APP_NAME, "BloodRequestWard", bloodrequestward_id
        ):
            type = "delete"

            is_authorization = self_authorization_for_delete(
                request, APP_NAME, model_name, bloodrequestward_id, type
            )
            user_ids_resp = get_next_user_from_work_flow(
                request, model_name, temp_instance=bloodrequestward_id, type=type
            )

            sent_auth = WorkflowMapping.objects.get(
                table_name__model_name__iexact=model_name,
                workflow_type=type,
                branch_id=branch_id,
            )

            record = BloodRequestWardLive.objects.get(
                pk=bloodrequestward_id, branch_id=branch_id
            )
            serializer = BloodRequestWardLiveSerializer(record).data

            get_table_name = ModelRegistration.objects.get(
                model_name=model_name, branch_id=branch_id
            )
            serializers = ModelRegistrationSerializer(get_table_name).data

            workflow_mapping = WorkflowMapping.objects.get(
                table_name=get_table_name, workflow_type=type, branch_id=branch_id
            )
            serializers_data = WorkflowMappingSerializer(workflow_mapping).data

            if (
                user_ids_resp is not None
                and sent_auth.send_to_authorized == "False"
                and sent_auth.same_user_authorized == "False"
            ):

                obj = delete_record(
                    request, APP_NAME, "BloodRequestWard", bloodrequestward_id
                )
                return success("Successfully deleted")

            else:
                data = {
                    "BloodRequestWard": serializer,
                    "table_data": serializers,
                    "workflow_data": serializers_data,
                }
                return success(data)
        else:
            return error("you have no permission to delete the record")

    except BloodRequestWardLive.DoesNotExist:
        return error("Instance does not exist")
    except Exception as e:
        return error(f"An error occurred: {e}")


def view_bloodrequestward_tempdata(bloodrequestward_id):

    try:
        request = get_current_request()
        if not request.user.is_authenticated:
            return error("Login required")

        branch_id = request.user.branch.id

        record = BloodRequestWardTemp.objects.get(
            code=bloodrequestward_id, branch_id=branch_id
        )
        serializer = BloodRequestWardTempSerializer(record).data

        return success(serializer)

    except Exception as e:
        return error(f"An error occurred: {e}")


def view_bloodrequestward_live(bloodrequestward_id):

    try:
        request = get_current_request()
        if not request.user.is_authenticated:
            return error("Login required")

        branch_id = request.user.branch.id

        record = BloodRequestWardLive.objects.get(
            code=bloodrequestward_id, branch_id=branch_id
        )
        serializer = BloodRequestWardLiveSerializer(record).data

        return success(serializer)

    except Exception as e:
        return error(f"An error occurred: {e}")


def authorize_request_data_BloodRequestWard(table_name, approval_user_id, pk):

    try:
        request = get_current_request()
        if not request.user.is_authenticated:
            return error("Login required")

        branch_id = request.user.branch.id

        get_instance = BloodRequestWardTemp.objects.get(pk=pk, branch_id=branch_id)
        work_flow_type = get_instance.temp_record_type
        req = authorize_request(
            request, table_name, pk, request.user.pk, approval_user_id, work_flow_type
        )
        if req:
            get_instance.temp_status = "unauthorized_sent"
            get_instance.save()

        return success(req)

    except BloodRequestWardTemp.DoesNotExist:
        return error("Instance does not exist")
    except Exception as e:
        return error(f"An error occurred: {e}")


def authorize_request_data_delete_BloodRequestWard(table_name, approval_user_id, pk):

    try:
        request = get_current_request()
        if not request.user.is_authenticated:
            return error("Login required")

        branch_id = request.user.branch.id

        get_instance = BloodRequestWardLive.objects.get(pk=pk, branch_id=branch_id)

        req = authorize_request(
            request, table_name, pk, request.user.pk, approval_user_id, type="delete"
        )
        if req:
            get_instance.temp_status = "unauthorized_sent"
            get_instance.save()
        return success(req)

    except BloodRequestWardTemp.DoesNotExist:
        return error("Instance does not exist")
    except Exception as e:
        return error(f"An error occurred: {e}")


from blood_bank.models import *
from master.models import *


def create_externalbloodissue(
    issue_id,
    request_id,
    blood_group,
    issued_blood_unit,
    request_blood_unit,
    blood_components,
):
    """
    Creates a ExternalBloodIssue instance with the provided data.
        Args:
        issue_id, request_id, blood_group, issued_blood_unit, request_blood_unit, blood_components: Keyword arguments for ExternalBloodIssue fields.

    Returns:
        dict: Success or error message.
        APP_NAME = __name__.split('.')[0]

    """
    try:
        request = get_current_request()
        if not request.user.is_authenticated:
            return error("Login required")

        branch_id = request.user.branch.id

        data = {
            "issue_id": issue_id,
            "request_id": request_id,
            "blood_group": blood_group,
            "issued_blood_unit": issued_blood_unit,
            "request_blood_unit": request_blood_unit,
            "blood_components": blood_components,
        }
        data["code"] = generate_random_id("ABC")

        data["branch"] = branch_id
        data_create = data.copy()
        data_create["code"] = generate_random_id("ABC")
        data_create["temp_record_type"] = "create"
        # Initialize the serializer with the data
        serializer_temp = ExternalBloodIssueTempSerializer(data=data_create)
        serializer_live = ExternalBloodIssueLiveSerializer(data=data)

        # Validate and save the serializer data
        if serializer_live.is_valid() and serializer_temp.is_valid():
            temp_instance = serializer_temp.save()
            type = temp_instance.temp_record_type

            model_name = "ExternalBloodIssue"
            record_id = temp_instance.pk
            # Call auditing and authorization functions if needed
            is_audit = model_audit(request, APP_NAME, model_name, record_id)
            is_authorization = self_authorization(
                request, APP_NAME, model_name, record_id, type
            )

            user_ids_resp = get_next_user_from_work_flow(
                request, model_name, temp_instance=record_id, type=type
            )
            if user_ids_resp is None:
                return success(f"Successfully created {temp_instance} Temp ")

        else:
            errors = {
                "temp_errors": serializer_temp.errors,
                "live_errors": serializer_live.errors,
            }
            return error(f"Error: {errors}")
    except ValidationError as e:
        return error(f"Validation Error: {e}")
    except Exception as e:
        return error(f"An error occurred: {e}")


def update_externalbloodissue_temp(
    code,
    type,
    issue_id=None,
    request_id=None,
    blood_group=None,
    issued_blood_unit=None,
    request_blood_unit=None,
    blood_components=None,
):
    """
    Updates a ExternalBloodIssue instance with the provided data.

    Args:
        externalbloodissue_id (int): ID of the ExternalBloodIssue to update.
        issue_id=None, request_id=None, blood_group=None, issued_blood_unit=None, request_blood_unit=None, blood_components=None: Keyword arguments for ExternalBloodIssue fields to update.

    Returns:
        dict: Success or error message.
    """
    try:
        # Get the current request
        request = get_current_request()

        # Check if the user is authenticated
        if not request.user.is_authenticated:
            return error("Login required")

        branch_id = request.user.branch.id

        if is_have_permission(request, APP_NAME, "ExternalBloodIssue", code):

            existing_instance = ExternalBloodIssueTemp.objects.filter(code=code).first()

            if existing_instance:
                data = {
                    "issue_id": issue_id,
                    "request_id": request_id,
                    "blood_group": blood_group,
                    "issued_blood_unit": issued_blood_unit,
                    "request_blood_unit": request_blood_unit,
                    "blood_components": blood_components,
                }
                data["code"] = code

                data["branch"] = branch_id
                data["temp_record_type"] = type
                # Initialize the serializer with the data
                serializer_temp = ExternalBloodIssueTempSerializer(
                    existing_instance, data=data
                )

                # Validate and save the serializer data
                if serializer_temp.is_valid():
                    temp_instance = serializer_temp.save()
                    type = temp_instance.temp_record_type

                    model_name = "ExternalBloodIssue"
                    record_id = temp_instance.pk
                    # Call auditing and authorization functions if needed
                    is_audit = model_audit(request, APP_NAME, model_name, record_id)
                    # Call auditing and authorization functions if needed
                    is_authorization = self_authorization(
                        request, APP_NAME, model_name, record_id, type
                    )

                    user_ids_resp = get_next_user_from_work_flow(
                        request, model_name, temp_instance=record_id, type=type
                    )

                    return success(f"Successfully updated {temp_instance} Temp ")

                else:
                    errors = {"temp_errors": serializer_temp.errors}
                    return error(f"Error: {errors}")
            else:
                data = {
                    "issue_id": issue_id,
                    "request_id": request_id,
                    "blood_group": blood_group,
                    "issued_blood_unit": issued_blood_unit,
                    "request_blood_unit": request_blood_unit,
                    "blood_components": blood_components,
                }
                data["code"] = code

                data["branch"] = branch_id
                data["temp_record_type"] = type
                # Initialize the serializer with the data
                serializer_temp = ExternalBloodIssueTempSerializer(data=data)

                # Validate and save the serializer data
                if serializer_temp.is_valid():
                    temp_instance = serializer_temp.save()
                    type = temp_instance.temp_record_type

                    model_name = "ExternalBloodIssue"
                    record_id = temp_instance.pk
                    # Call auditing and authorization functions if needed
                    is_audit = model_audit(request, APP_NAME, model_name, record_id)
                    # Call auditing and authorization functions if needed
                    is_authorization = self_authorization(
                        request, APP_NAME, model_name, record_id, type
                    )

                    user_ids_resp = get_next_user_from_work_flow(
                        request, model_name, temp_instance=record_id, type=type
                    )

                    return success(f"Successfully updated {temp_instance} Temp ")

                else:
                    errors = {"temp_errors": serializer_temp.errors}
                    return error(f"Error: {errors}")
                # return error('No instance found with the provided code to update')

        else:
            return error("you have no permission to update the record")

    except ExternalBloodIssueTemp.DoesNotExist:
        return error("Instance does not exist")
    except ValidationError as e:
        return error(f"Validation Error: {e}")
    except Exception as e:
        return error(f"An error occurred: {e}")


def view_externalbloodissue(externalbloodissue_id=None):
    """
    Retrieves and serializes a ExternalBloodIssue instance by its ID or all instances if ID is None.

    Args:
        ExternalBloodIssue_id (int, optional): ID of the ExternalBloodIssue to retrieve.

    Returns:
        dict: A success response with the serialized data if found,
              or an error response if an exception occurs.
    """

    try:
        request = get_current_request()
        if not request.user.is_authenticated:
            return error("Login required")

        branch_id = request.user.branch.id

        if externalbloodissue_id is not None:
            record = ExternalBloodIssueTemp.objects.get(
                pk=externalbloodissue_id, branch_id=branch_id
            )
            serializer = ExternalBloodIssueTempSerializer(record).data
        else:
            obj = ExternalBloodIssueLive.objects.filter(
                is_deactivate=False, branch_id=branch_id
            )
            mapping = WorkflowMapping.objects.filter(
                branch_id=branch_id, table_name__model_name__exact="ExternalBloodIssue"
            )
            work_flow = WorkflowMappingSerializer(mapping, many=True).data
            obj_pa = get_temp_record(request, APP_NAME, "ExternalBloodIssue").filter(
                ~Q(temp_status="unauthorized_sent")
            )
            obj_wait_auth = get_record_for_authorize(
                str(request.user.pk), str(request.user.branch.pk), "ExternalBloodIssue"
            )
            live_data = ExternalBloodIssueLiveSerializer(obj, many=True).data
            temp_data = ExternalBloodIssueTempSerializer(obj_pa, many=True).data
            auth_request = AuthorizeRequestSerializer(obj_wait_auth, many=True).data
            serializer = {
                "obj": live_data,
                "obj_pa": temp_data,
                "auth_request": auth_request,
                "work_flow": work_flow,
            }
        return success(serializer)

    except Exception as e:
        return error(f"An error occurred: {e}")


def view_externalbloodissue_single(code):
    """
    Retrieves and serializes a NoSeriesLinesA instance by its ID or all instances if ID is None.

    Args:
        NoSeriesLinesA_id (int, optional): ID of the NoSeriesLinesA to retrieve.

    Returns:
        dict: A success response with the serialized data if found,
              or an error response if an exception occurs.
    """

    try:
        request = get_current_request()
        if not request.user.is_authenticated:
            return error("Login required")

        branch_id = request.user.branch.id

        record = ExternalBloodIssueLive.objects.get(pk=code, branch_id=branch_id)
        serializer = ExternalBloodIssueLiveSerializer(record).data

        return success(serializer)

    except Exception as e:
        return error(f"An error occurred: {e}")


def pa_externalbloodissue(externalbloodissue_id, model_name):
    """
    Retrieves and serializes a NoSeriesLinesA instance by its ID or all instances if ID is None.

    Args:
        NoSeriesLinesA_id (int, optional): ID of the NoSeriesLinesA to retrieve.

    Returns:
        dict: A success response with the serialized data if found,
              or an error response if an exception occurs.
    """

    try:
        request = get_current_request()
        if not request.user.is_authenticated:
            return error("Login required")

        branch_id = request.user.branch.id

        record = ExternalBloodIssueTemp.objects.get(
            pk=externalbloodissue_id, branch_id=branch_id
        )
        serializer = ExternalBloodIssueTempSerializer(record).data

        type = record.temp_record_type
        get_table_name = ModelRegistration.objects.filter(
            model_name=model_name, branch_id=branch_id
        ).first()
        serializers = ModelRegistrationSerializer(get_table_name).data

        workflow_mapping = WorkflowMapping.objects.get(
            table_name=get_table_name, workflow_type=type, branch_id=branch_id
        )
        serializers_data = WorkflowMappingSerializer(workflow_mapping).data

        data = {
            "externalbloodissue": serializer,
            "table_data": serializers,
            "workflow_data": serializers_data,
        }
        return success(data)

    except Exception as e:
        return error(f"An error occurred: {e}")


def delete_externalbloodissue(externalbloodissue_id, model_name):
    """
    Deletes a ExternalBloodIssue instance with the given ID.

    Args:
        externalbloodissue_id (int): ID of the ExternalBloodIssue to delete.

    Returns:
        dict: A success response if deletion is successful,
              or an error response if an exception occurs.
    """

    try:
        request = get_current_request()
        if not request.user.is_authenticated:
            return error("Login required")

        branch_id = request.user.branch.id

        if is_have_permission(
            request, APP_NAME, "ExternalBloodIssue", externalbloodissue_id
        ):
            type = "delete"

            is_authorization = self_authorization_for_delete(
                request, APP_NAME, model_name, externalbloodissue_id, type
            )
            user_ids_resp = get_next_user_from_work_flow(
                request, model_name, temp_instance=externalbloodissue_id, type=type
            )

            sent_auth = WorkflowMapping.objects.get(
                table_name__model_name__iexact=model_name,
                workflow_type=type,
                branch_id=branch_id,
            )

            record = ExternalBloodIssueLive.objects.get(
                pk=externalbloodissue_id, branch_id=branch_id
            )
            serializer = ExternalBloodIssueLiveSerializer(record).data

            get_table_name = ModelRegistration.objects.get(
                model_name=model_name, branch_id=branch_id
            )
            serializers = ModelRegistrationSerializer(get_table_name).data

            workflow_mapping = WorkflowMapping.objects.get(
                table_name=get_table_name, workflow_type=type, branch_id=branch_id
            )
            serializers_data = WorkflowMappingSerializer(workflow_mapping).data

            if (
                user_ids_resp is not None
                and sent_auth.send_to_authorized == "False"
                and sent_auth.same_user_authorized == "False"
            ):

                obj = delete_record(
                    request, APP_NAME, "ExternalBloodIssue", externalbloodissue_id
                )
                return success("Successfully deleted")

            else:
                data = {
                    "ExternalBloodIssue": serializer,
                    "table_data": serializers,
                    "workflow_data": serializers_data,
                }
                return success(data)
        else:
            return error("you have no permission to delete the record")

    except ExternalBloodIssueLive.DoesNotExist:
        return error("Instance does not exist")
    except Exception as e:
        return error(f"An error occurred: {e}")


def view_externalbloodissue_tempdata(externalbloodissue_id):

    try:
        request = get_current_request()
        if not request.user.is_authenticated:
            return error("Login required")

        branch_id = request.user.branch.id

        record = ExternalBloodIssueTemp.objects.get(
            code=externalbloodissue_id, branch_id=branch_id
        )
        serializer = ExternalBloodIssueTempSerializer(record).data

        return success(serializer)

    except Exception as e:
        return error(f"An error occurred: {e}")


def view_externalbloodissue_live(externalbloodissue_id):

    try:
        request = get_current_request()
        if not request.user.is_authenticated:
            return error("Login required")

        branch_id = request.user.branch.id

        record = ExternalBloodIssueLive.objects.get(
            code=externalbloodissue_id, branch_id=branch_id
        )
        serializer = ExternalBloodIssueLiveSerializer(record).data

        return success(serializer)

    except Exception as e:
        return error(f"An error occurred: {e}")


def authorize_request_data_ExternalBloodIssue(table_name, approval_user_id, pk):

    try:
        request = get_current_request()
        if not request.user.is_authenticated:
            return error("Login required")

        branch_id = request.user.branch.id

        get_instance = ExternalBloodIssueTemp.objects.get(pk=pk, branch_id=branch_id)
        work_flow_type = get_instance.temp_record_type
        req = authorize_request(
            request, table_name, pk, request.user.pk, approval_user_id, work_flow_type
        )
        if req:
            get_instance.temp_status = "unauthorized_sent"
            get_instance.save()

        return success(req)

    except ExternalBloodIssueTemp.DoesNotExist:
        return error("Instance does not exist")
    except Exception as e:
        return error(f"An error occurred: {e}")


def authorize_request_data_delete_ExternalBloodIssue(table_name, approval_user_id, pk):

    try:
        request = get_current_request()
        if not request.user.is_authenticated:
            return error("Login required")

        branch_id = request.user.branch.id

        get_instance = ExternalBloodIssueLive.objects.get(pk=pk, branch_id=branch_id)

        req = authorize_request(
            request, table_name, pk, request.user.pk, approval_user_id, type="delete"
        )
        if req:
            get_instance.temp_status = "unauthorized_sent"
            get_instance.save()
        return success(req)

    except ExternalBloodIssueTemp.DoesNotExist:
        return error("Instance does not exist")
    except Exception as e:
        return error(f"An error occurred: {e}")


from blood_bank.models import *
from master.models import *


def create_bloodissuemain(
    issue_id,
    enter_request_id,
    inter_request_id,
    blood_group,
    issued_blood_unit,
    request_blood_unit,
    blood_components,
    issue_type,
):
    """
    Creates a BloodIssueMain instance with the provided data.
        Args:
        issue_id, enter_request_id, inter_request_id, blood_group, issued_blood_unit, request_blood_unit, blood_components, issue_type: Keyword arguments for BloodIssueMain fields.

    Returns:
        dict: Success or error message.
        APP_NAME = __name__.split('.')[0]

    """
    try:
        request = get_current_request()
        if not request.user.is_authenticated:
            return error("Login required")

        branch_id = request.user.branch.id

        data = {
            "issue_id": issue_id,
            "enter_request_id": enter_request_id,
            "inter_request_id": inter_request_id,
            "blood_group": blood_group,
            "issued_blood_unit": issued_blood_unit,
            "request_blood_unit": request_blood_unit,
            "blood_components": blood_components,
            "issue_type": issue_type,
        }
        data["code"] = generate_random_id("ABC")

        data["branch"] = branch_id
        data_create = data.copy()
        data_create["code"] = generate_random_id("ABC")
        data_create["temp_record_type"] = "create"
        # Initialize the serializer with the data
        serializer_temp = BloodIssueMainTempSerializer(data=data_create)
        serializer_live = BloodIssueMainLiveSerializer(data=data)

        # Validate and save the serializer data
        if serializer_live.is_valid() and serializer_temp.is_valid():
            temp_instance = serializer_temp.save()
            type = temp_instance.temp_record_type

            model_name = "BloodIssueMain"
            record_id = temp_instance.pk
            # Call auditing and authorization functions if needed
            is_audit = model_audit(request, APP_NAME, model_name, record_id)
            is_authorization = self_authorization(
                request, APP_NAME, model_name, record_id, type
            )

            user_ids_resp = get_next_user_from_work_flow(
                request, model_name, temp_instance=record_id, type=type
            )
            if user_ids_resp is None:
                return success(f"Successfully created {temp_instance} Temp ")

        else:
            errors = {
                "temp_errors": serializer_temp.errors,
                "live_errors": serializer_live.errors,
            }
            return error(f"Error: {errors}")
    except ValidationError as e:
        return error(f"Validation Error: {e}")
    except Exception as e:
        return error(f"An error occurred: {e}")


def update_bloodissuemain_temp(
    code,
    type,
    issue_id=None,
    enter_request_id=None,
    inter_request_id=None,
    blood_group=None,
    issued_blood_unit=None,
    request_blood_unit=None,
    blood_components=None,
    issue_type=None,
):
    """
    Updates a BloodIssueMain instance with the provided data.

    Args:
        bloodissuemain_id (int): ID of the BloodIssueMain to update.
        issue_id=None, enter_request_id=None, inter_request_id=None, blood_group=None, issued_blood_unit=None, request_blood_unit=None, blood_components=None, issue_type=None: Keyword arguments for BloodIssueMain fields to update.

    Returns:
        dict: Success or error message.
    """
    try:
        # Get the current request
        request = get_current_request()

        # Check if the user is authenticated
        if not request.user.is_authenticated:
            return error("Login required")

        branch_id = request.user.branch.id

        if is_have_permission(request, APP_NAME, "BloodIssueMain", code):

            existing_instance = BloodIssueMainTemp.objects.filter(code=code).first()

            if existing_instance:
                data = {
                    "issue_id": issue_id,
                    "enter_request_id": enter_request_id,
                    "inter_request_id": inter_request_id,
                    "blood_group": blood_group,
                    "issued_blood_unit": issued_blood_unit,
                    "request_blood_unit": request_blood_unit,
                    "blood_components": blood_components,
                    "issue_type": issue_type,
                }
                data["code"] = code

                data["branch"] = branch_id
                data["temp_record_type"] = type
                # Initialize the serializer with the data
                serializer_temp = BloodIssueMainTempSerializer(
                    existing_instance, data=data
                )

                # Validate and save the serializer data
                if serializer_temp.is_valid():
                    temp_instance = serializer_temp.save()
                    type = temp_instance.temp_record_type

                    model_name = "BloodIssueMain"
                    record_id = temp_instance.pk
                    # Call auditing and authorization functions if needed
                    is_audit = model_audit(request, APP_NAME, model_name, record_id)
                    # Call auditing and authorization functions if needed
                    is_authorization = self_authorization(
                        request, APP_NAME, model_name, record_id, type
                    )

                    user_ids_resp = get_next_user_from_work_flow(
                        request, model_name, temp_instance=record_id, type=type
                    )

                    return success(f"Successfully updated {temp_instance} Temp ")

                else:
                    errors = {"temp_errors": serializer_temp.errors}
                    return error(f"Error: {errors}")
            else:
                data = {
                    "issue_id": issue_id,
                    "enter_request_id": enter_request_id,
                    "inter_request_id": inter_request_id,
                    "blood_group": blood_group,
                    "issued_blood_unit": issued_blood_unit,
                    "request_blood_unit": request_blood_unit,
                    "blood_components": blood_components,
                    "issue_type": issue_type,
                }
                data["code"] = code

                data["branch"] = branch_id
                data["temp_record_type"] = type
                # Initialize the serializer with the data
                serializer_temp = BloodIssueMainTempSerializer(data=data)

                # Validate and save the serializer data
                if serializer_temp.is_valid():
                    temp_instance = serializer_temp.save()
                    type = temp_instance.temp_record_type

                    model_name = "BloodIssueMain"
                    record_id = temp_instance.pk
                    # Call auditing and authorization functions if needed
                    is_audit = model_audit(request, APP_NAME, model_name, record_id)
                    # Call auditing and authorization functions if needed
                    is_authorization = self_authorization(
                        request, APP_NAME, model_name, record_id, type
                    )

                    user_ids_resp = get_next_user_from_work_flow(
                        request, model_name, temp_instance=record_id, type=type
                    )

                    return success(f"Successfully updated {temp_instance} Temp ")

                else:
                    errors = {"temp_errors": serializer_temp.errors}
                    return error(f"Error: {errors}")
                # return error('No instance found with the provided code to update')

        else:
            return error("you have no permission to update the record")

    except BloodIssueMainTemp.DoesNotExist:
        return error("Instance does not exist")
    except ValidationError as e:
        return error(f"Validation Error: {e}")
    except Exception as e:
        return error(f"An error occurred: {e}")


def view_bloodissuemain(bloodissuemain_id=None):
    """
    Retrieves and serializes a BloodIssueMain instance by its ID or all instances if ID is None.

    Args:
        BloodIssueMain_id (int, optional): ID of the BloodIssueMain to retrieve.

    Returns:
        dict: A success response with the serialized data if found,
              or an error response if an exception occurs.
    """

    try:
        request = get_current_request()
        if not request.user.is_authenticated:
            return error("Login required")

        branch_id = request.user.branch.id

        if bloodissuemain_id is not None:
            record = BloodIssueMainTemp.objects.get(
                pk=bloodissuemain_id, branch_id=branch_id
            )
            serializer = BloodIssueMainTempSerializer(record).data
        else:
            obj = BloodIssueMainLive.objects.filter(
                is_deactivate=False, branch_id=branch_id
            )
            mapping = WorkflowMapping.objects.filter(
                branch_id=branch_id, table_name__model_name__exact="BloodIssueMain"
            )
            work_flow = WorkflowMappingSerializer(mapping, many=True).data
            obj_pa = get_temp_record(request, APP_NAME, "BloodIssueMain").filter(
                ~Q(temp_status="unauthorized_sent")
            )
            obj_wait_auth = get_record_for_authorize(
                str(request.user.pk), str(request.user.branch.pk), "BloodIssueMain"
            )
            live_data = BloodIssueMainLiveSerializer(obj, many=True).data
            temp_data = BloodIssueMainTempSerializer(obj_pa, many=True).data
            auth_request = AuthorizeRequestSerializer(obj_wait_auth, many=True).data
            serializer = {
                "obj": live_data,
                "obj_pa": temp_data,
                "auth_request": auth_request,
                "work_flow": work_flow,
            }
        return success(serializer)

    except Exception as e:
        return error(f"An error occurred: {e}")


def view_bloodissuemain_single(code):
    """
    Retrieves and serializes a NoSeriesLinesA instance by its ID or all instances if ID is None.

    Args:
        NoSeriesLinesA_id (int, optional): ID of the NoSeriesLinesA to retrieve.

    Returns:
        dict: A success response with the serialized data if found,
              or an error response if an exception occurs.
    """

    try:
        request = get_current_request()
        if not request.user.is_authenticated:
            return error("Login required")

        branch_id = request.user.branch.id

        record = BloodIssueMainLive.objects.get(pk=code, branch_id=branch_id)
        serializer = BloodIssueMainLiveSerializer(record).data

        return success(serializer)

    except Exception as e:
        return error(f"An error occurred: {e}")


def pa_bloodissuemain(bloodissuemain_id, model_name):
    """
    Retrieves and serializes a NoSeriesLinesA instance by its ID or all instances if ID is None.

    Args:
        NoSeriesLinesA_id (int, optional): ID of the NoSeriesLinesA to retrieve.

    Returns:
        dict: A success response with the serialized data if found,
              or an error response if an exception occurs.
    """

    try:
        request = get_current_request()
        if not request.user.is_authenticated:
            return error("Login required")

        branch_id = request.user.branch.id

        record = BloodIssueMainTemp.objects.get(
            pk=bloodissuemain_id, branch_id=branch_id
        )
        serializer = BloodIssueMainTempSerializer(record).data

        type = record.temp_record_type
        get_table_name = ModelRegistration.objects.filter(
            model_name=model_name, branch_id=branch_id
        ).first()
        serializers = ModelRegistrationSerializer(get_table_name).data

        workflow_mapping = WorkflowMapping.objects.get(
            table_name=get_table_name, workflow_type=type, branch_id=branch_id
        )
        serializers_data = WorkflowMappingSerializer(workflow_mapping).data

        data = {
            "bloodissuemain": serializer,
            "table_data": serializers,
            "workflow_data": serializers_data,
        }
        return success(data)

    except Exception as e:
        return error(f"An error occurred: {e}")


def delete_bloodissuemain(bloodissuemain_id, model_name):
    """
    Deletes a BloodIssueMain instance with the given ID.

    Args:
        bloodissuemain_id (int): ID of the BloodIssueMain to delete.

    Returns:
        dict: A success response if deletion is successful,
              or an error response if an exception occurs.
    """

    try:
        request = get_current_request()
        if not request.user.is_authenticated:
            return error("Login required")

        branch_id = request.user.branch.id

        if is_have_permission(request, APP_NAME, "BloodIssueMain", bloodissuemain_id):
            type = "delete"

            is_authorization = self_authorization_for_delete(
                request, APP_NAME, model_name, bloodissuemain_id, type
            )
            user_ids_resp = get_next_user_from_work_flow(
                request, model_name, temp_instance=bloodissuemain_id, type=type
            )

            sent_auth = WorkflowMapping.objects.get(
                table_name__model_name__iexact=model_name,
                workflow_type=type,
                branch_id=branch_id,
            )

            record = BloodIssueMainLive.objects.get(
                pk=bloodissuemain_id, branch_id=branch_id
            )
            serializer = BloodIssueMainLiveSerializer(record).data

            get_table_name = ModelRegistration.objects.get(
                model_name=model_name, branch_id=branch_id
            )
            serializers = ModelRegistrationSerializer(get_table_name).data

            workflow_mapping = WorkflowMapping.objects.get(
                table_name=get_table_name, workflow_type=type, branch_id=branch_id
            )
            serializers_data = WorkflowMappingSerializer(workflow_mapping).data

            if (
                user_ids_resp is not None
                and sent_auth.send_to_authorized == "False"
                and sent_auth.same_user_authorized == "False"
            ):

                obj = delete_record(
                    request, APP_NAME, "BloodIssueMain", bloodissuemain_id
                )
                return success("Successfully deleted")

            else:
                data = {
                    "BloodIssueMain": serializer,
                    "table_data": serializers,
                    "workflow_data": serializers_data,
                }
                return success(data)
        else:
            return error("you have no permission to delete the record")

    except BloodIssueMainLive.DoesNotExist:
        return error("Instance does not exist")
    except Exception as e:
        return error(f"An error occurred: {e}")


def view_bloodissuemain_tempdata(bloodissuemain_id):

    try:
        request = get_current_request()
        if not request.user.is_authenticated:
            return error("Login required")

        branch_id = request.user.branch.id

        record = BloodIssueMainTemp.objects.get(
            code=bloodissuemain_id, branch_id=branch_id
        )
        serializer = BloodIssueMainTempSerializer(record).data

        return success(serializer)

    except Exception as e:
        return error(f"An error occurred: {e}")


def view_bloodissuemain_live(bloodissuemain_id):

    try:
        request = get_current_request()
        if not request.user.is_authenticated:
            return error("Login required")

        branch_id = request.user.branch.id

        record = BloodIssueMainLive.objects.get(
            code=bloodissuemain_id, branch_id=branch_id
        )
        serializer = BloodIssueMainLiveSerializer(record).data

        return success(serializer)

    except Exception as e:
        return error(f"An error occurred: {e}")


def authorize_request_data_BloodIssueMain(table_name, approval_user_id, pk):

    try:
        request = get_current_request()
        if not request.user.is_authenticated:
            return error("Login required")

        branch_id = request.user.branch.id

        get_instance = BloodIssueMainTemp.objects.get(pk=pk, branch_id=branch_id)
        work_flow_type = get_instance.temp_record_type
        req = authorize_request(
            request, table_name, pk, request.user.pk, approval_user_id, work_flow_type
        )
        if req:
            get_instance.temp_status = "unauthorized_sent"
            get_instance.save()

        return success(req)

    except BloodIssueMainTemp.DoesNotExist:
        return error("Instance does not exist")
    except Exception as e:
        return error(f"An error occurred: {e}")


def authorize_request_data_delete_BloodIssueMain(table_name, approval_user_id, pk):

    try:
        request = get_current_request()
        if not request.user.is_authenticated:
            return error("Login required")

        branch_id = request.user.branch.id

        get_instance = BloodIssueMainLive.objects.get(pk=pk, branch_id=branch_id)

        req = authorize_request(
            request, table_name, pk, request.user.pk, approval_user_id, type="delete"
        )
        if req:
            get_instance.temp_status = "unauthorized_sent"
            get_instance.save()
        return success(req)

    except BloodIssueMainTemp.DoesNotExist:
        return error("Instance does not exist")
    except Exception as e:
        return error(f"An error occurred: {e}")


from blood_bank.models import *
from master.models import *


def create_internalbloodissue(
    issue_id,
    request_id,
    blood_group,
    issued_blood_unit,
    request_blood_unit,
    blood_components,
):
    """
    Creates a InternalBloodIssue instance with the provided data.
        Args:
        issue_id, request_id, blood_group, issued_blood_unit, request_blood_unit, blood_components: Keyword arguments for InternalBloodIssue fields.

    Returns:
        dict: Success or error message.
        APP_NAME = __name__.split('.')[0]

    """
    try:
        request = get_current_request()
        if not request.user.is_authenticated:
            return error("Login required")

        branch_id = request.user.branch.id

        data = {
            "issue_id": issue_id,
            "request_id": request_id,
            "blood_group": blood_group,
            "issued_blood_unit": issued_blood_unit,
            "request_blood_unit": request_blood_unit,
            "blood_components": blood_components,
        }
        data["code"] = generate_random_id("ABC")

        data["branch"] = branch_id
        data_create = data.copy()
        data_create["code"] = generate_random_id("ABC")
        data_create["temp_record_type"] = "create"
        # Initialize the serializer with the data
        serializer_temp = InternalBloodIssueTempSerializer(data=data_create)
        serializer_live = InternalBloodIssueLiveSerializer(data=data)

        # Validate and save the serializer data
        if serializer_live.is_valid() and serializer_temp.is_valid():
            temp_instance = serializer_temp.save()
            type = temp_instance.temp_record_type

            model_name = "InternalBloodIssue"
            record_id = temp_instance.pk
            # Call auditing and authorization functions if needed
            is_audit = model_audit(request, APP_NAME, model_name, record_id)
            is_authorization = self_authorization(
                request, APP_NAME, model_name, record_id, type
            )

            user_ids_resp = get_next_user_from_work_flow(
                request, model_name, temp_instance=record_id, type=type
            )
            if user_ids_resp is None:
                return success(f"Successfully created {temp_instance} Temp ")

        else:
            errors = {
                "temp_errors": serializer_temp.errors,
                "live_errors": serializer_live.errors,
            }
            return error(f"Error: {errors}")
    except ValidationError as e:
        return error(f"Validation Error: {e}")
    except Exception as e:
        return error(f"An error occurred: {e}")


def update_internalbloodissue_temp(
    code,
    type,
    issue_id=None,
    request_id=None,
    blood_group=None,
    issued_blood_unit=None,
    request_blood_unit=None,
    blood_components=None,
):
    """
    Updates a InternalBloodIssue instance with the provided data.

    Args:
        internalbloodissue_id (int): ID of the InternalBloodIssue to update.
        issue_id=None, request_id=None, blood_group=None, issued_blood_unit=None, request_blood_unit=None, blood_components=None: Keyword arguments for InternalBloodIssue fields to update.

    Returns:
        dict: Success or error message.
    """
    try:
        # Get the current request
        request = get_current_request()

        # Check if the user is authenticated
        if not request.user.is_authenticated:
            return error("Login required")

        branch_id = request.user.branch.id

        if is_have_permission(request, APP_NAME, "InternalBloodIssue", code):

            existing_instance = InternalBloodIssueTemp.objects.filter(code=code).first()

            if existing_instance:
                data = {
                    "issue_id": issue_id,
                    "request_id": request_id,
                    "blood_group": blood_group,
                    "issued_blood_unit": issued_blood_unit,
                    "request_blood_unit": request_blood_unit,
                    "blood_components": blood_components,
                }
                data["code"] = code

                data["branch"] = branch_id
                data["temp_record_type"] = type
                # Initialize the serializer with the data
                serializer_temp = InternalBloodIssueTempSerializer(
                    existing_instance, data=data
                )

                # Validate and save the serializer data
                if serializer_temp.is_valid():
                    temp_instance = serializer_temp.save()
                    type = temp_instance.temp_record_type

                    model_name = "InternalBloodIssue"
                    record_id = temp_instance.pk
                    # Call auditing and authorization functions if needed
                    is_audit = model_audit(request, APP_NAME, model_name, record_id)
                    # Call auditing and authorization functions if needed
                    is_authorization = self_authorization(
                        request, APP_NAME, model_name, record_id, type
                    )

                    user_ids_resp = get_next_user_from_work_flow(
                        request, model_name, temp_instance=record_id, type=type
                    )

                    return success(f"Successfully updated {temp_instance} Temp ")

                else:
                    errors = {"temp_errors": serializer_temp.errors}
                    return error(f"Error: {errors}")
            else:
                data = {
                    "issue_id": issue_id,
                    "request_id": request_id,
                    "blood_group": blood_group,
                    "issued_blood_unit": issued_blood_unit,
                    "request_blood_unit": request_blood_unit,
                    "blood_components": blood_components,
                }
                data["code"] = code

                data["branch"] = branch_id
                data["temp_record_type"] = type
                # Initialize the serializer with the data
                serializer_temp = InternalBloodIssueTempSerializer(data=data)

                # Validate and save the serializer data
                if serializer_temp.is_valid():
                    temp_instance = serializer_temp.save()
                    type = temp_instance.temp_record_type

                    model_name = "InternalBloodIssue"
                    record_id = temp_instance.pk
                    # Call auditing and authorization functions if needed
                    is_audit = model_audit(request, APP_NAME, model_name, record_id)
                    # Call auditing and authorization functions if needed
                    is_authorization = self_authorization(
                        request, APP_NAME, model_name, record_id, type
                    )

                    user_ids_resp = get_next_user_from_work_flow(
                        request, model_name, temp_instance=record_id, type=type
                    )

                    return success(f"Successfully updated {temp_instance} Temp ")

                else:
                    errors = {"temp_errors": serializer_temp.errors}
                    return error(f"Error: {errors}")
                # return error('No instance found with the provided code to update')

        else:
            return error("you have no permission to update the record")

    except InternalBloodIssueTemp.DoesNotExist:
        return error("Instance does not exist")
    except ValidationError as e:
        return error(f"Validation Error: {e}")
    except Exception as e:
        return error(f"An error occurred: {e}")


def view_internalbloodissue(internalbloodissue_id=None):
    """
    Retrieves and serializes a InternalBloodIssue instance by its ID or all instances if ID is None.

    Args:
        InternalBloodIssue_id (int, optional): ID of the InternalBloodIssue to retrieve.

    Returns:
        dict: A success response with the serialized data if found,
              or an error response if an exception occurs.
    """

    try:
        request = get_current_request()
        if not request.user.is_authenticated:
            return error("Login required")

        branch_id = request.user.branch.id

        if internalbloodissue_id is not None:
            record = InternalBloodIssueTemp.objects.get(
                pk=internalbloodissue_id, branch_id=branch_id
            )
            serializer = InternalBloodIssueTempSerializer(record).data
        else:
            obj = InternalBloodIssueLive.objects.filter(
                is_deactivate=False, branch_id=branch_id
            )
            mapping = WorkflowMapping.objects.filter(
                branch_id=branch_id, table_name__model_name__exact="InternalBloodIssue"
            )
            work_flow = WorkflowMappingSerializer(mapping, many=True).data
            obj_pa = get_temp_record(request, APP_NAME, "InternalBloodIssue").filter(
                ~Q(temp_status="unauthorized_sent")
            )
            obj_wait_auth = get_record_for_authorize(
                str(request.user.pk), str(request.user.branch.pk), "InternalBloodIssue"
            )
            live_data = InternalBloodIssueLiveSerializer(obj, many=True).data
            temp_data = InternalBloodIssueTempSerializer(obj_pa, many=True).data
            auth_request = AuthorizeRequestSerializer(obj_wait_auth, many=True).data
            serializer = {
                "obj": live_data,
                "obj_pa": temp_data,
                "auth_request": auth_request,
                "work_flow": work_flow,
            }
        return success(serializer)

    except Exception as e:
        return error(f"An error occurred: {e}")


def view_internalbloodissue_single(code):
    """
    Retrieves and serializes a NoSeriesLinesA instance by its ID or all instances if ID is None.

    Args:
        NoSeriesLinesA_id (int, optional): ID of the NoSeriesLinesA to retrieve.

    Returns:
        dict: A success response with the serialized data if found,
              or an error response if an exception occurs.
    """

    try:
        request = get_current_request()
        if not request.user.is_authenticated:
            return error("Login required")

        branch_id = request.user.branch.id

        record = InternalBloodIssueLive.objects.get(pk=code, branch_id=branch_id)
        serializer = InternalBloodIssueLiveSerializer(record).data

        return success(serializer)

    except Exception as e:
        return error(f"An error occurred: {e}")


def pa_internalbloodissue(internalbloodissue_id, model_name):
    """
    Retrieves and serializes a NoSeriesLinesA instance by its ID or all instances if ID is None.

    Args:
        NoSeriesLinesA_id (int, optional): ID of the NoSeriesLinesA to retrieve.

    Returns:
        dict: A success response with the serialized data if found,
              or an error response if an exception occurs.
    """

    try:
        request = get_current_request()
        if not request.user.is_authenticated:
            return error("Login required")

        branch_id = request.user.branch.id

        record = InternalBloodIssueTemp.objects.get(
            pk=internalbloodissue_id, branch_id=branch_id
        )
        serializer = InternalBloodIssueTempSerializer(record).data

        type = record.temp_record_type
        get_table_name = ModelRegistration.objects.filter(
            model_name=model_name, branch_id=branch_id
        ).first()
        serializers = ModelRegistrationSerializer(get_table_name).data

        workflow_mapping = WorkflowMapping.objects.get(
            table_name=get_table_name, workflow_type=type, branch_id=branch_id
        )
        serializers_data = WorkflowMappingSerializer(workflow_mapping).data

        data = {
            "internalbloodissue": serializer,
            "table_data": serializers,
            "workflow_data": serializers_data,
        }
        return success(data)

    except Exception as e:
        return error(f"An error occurred: {e}")


def delete_internalbloodissue(internalbloodissue_id, model_name):
    """
    Deletes a InternalBloodIssue instance with the given ID.

    Args:
        internalbloodissue_id (int): ID of the InternalBloodIssue to delete.

    Returns:
        dict: A success response if deletion is successful,
              or an error response if an exception occurs.
    """

    try:
        request = get_current_request()
        if not request.user.is_authenticated:
            return error("Login required")

        branch_id = request.user.branch.id

        if is_have_permission(
            request, APP_NAME, "InternalBloodIssue", internalbloodissue_id
        ):
            type = "delete"

            is_authorization = self_authorization_for_delete(
                request, APP_NAME, model_name, internalbloodissue_id, type
            )
            user_ids_resp = get_next_user_from_work_flow(
                request, model_name, temp_instance=internalbloodissue_id, type=type
            )

            sent_auth = WorkflowMapping.objects.get(
                table_name__model_name__iexact=model_name,
                workflow_type=type,
                branch_id=branch_id,
            )

            record = InternalBloodIssueLive.objects.get(
                pk=internalbloodissue_id, branch_id=branch_id
            )
            serializer = InternalBloodIssueLiveSerializer(record).data

            get_table_name = ModelRegistration.objects.get(
                model_name=model_name, branch_id=branch_id
            )
            serializers = ModelRegistrationSerializer(get_table_name).data

            workflow_mapping = WorkflowMapping.objects.get(
                table_name=get_table_name, workflow_type=type, branch_id=branch_id
            )
            serializers_data = WorkflowMappingSerializer(workflow_mapping).data

            if (
                user_ids_resp is not None
                and sent_auth.send_to_authorized == "False"
                and sent_auth.same_user_authorized == "False"
            ):

                obj = delete_record(
                    request, APP_NAME, "InternalBloodIssue", internalbloodissue_id
                )
                return success("Successfully deleted")

            else:
                data = {
                    "InternalBloodIssue": serializer,
                    "table_data": serializers,
                    "workflow_data": serializers_data,
                }
                return success(data)
        else:
            return error("you have no permission to delete the record")

    except InternalBloodIssueLive.DoesNotExist:
        return error("Instance does not exist")
    except Exception as e:
        return error(f"An error occurred: {e}")


def view_internalbloodissue_tempdata(internalbloodissue_id):

    try:
        request = get_current_request()
        if not request.user.is_authenticated:
            return error("Login required")

        branch_id = request.user.branch.id

        record = InternalBloodIssueTemp.objects.get(
            code=internalbloodissue_id, branch_id=branch_id
        )
        serializer = InternalBloodIssueTempSerializer(record).data

        return success(serializer)

    except Exception as e:
        return error(f"An error occurred: {e}")


def view_internalbloodissue_live(internalbloodissue_id):

    try:
        request = get_current_request()
        if not request.user.is_authenticated:
            return error("Login required")

        branch_id = request.user.branch.id

        record = InternalBloodIssueLive.objects.get(
            code=internalbloodissue_id, branch_id=branch_id
        )
        serializer = InternalBloodIssueLiveSerializer(record).data

        return success(serializer)

    except Exception as e:
        return error(f"An error occurred: {e}")


def authorize_request_data_InternalBloodIssue(table_name, approval_user_id, pk):

    try:
        request = get_current_request()
        if not request.user.is_authenticated:
            return error("Login required")

        branch_id = request.user.branch.id

        get_instance = InternalBloodIssueTemp.objects.get(pk=pk, branch_id=branch_id)
        work_flow_type = get_instance.temp_record_type
        req = authorize_request(
            request, table_name, pk, request.user.pk, approval_user_id, work_flow_type
        )
        if req:
            get_instance.temp_status = "unauthorized_sent"
            get_instance.save()

        return success(req)

    except InternalBloodIssueTemp.DoesNotExist:
        return error("Instance does not exist")
    except Exception as e:
        return error(f"An error occurred: {e}")


def authorize_request_data_delete_InternalBloodIssue(table_name, approval_user_id, pk):

    try:
        request = get_current_request()
        if not request.user.is_authenticated:
            return error("Login required")

        branch_id = request.user.branch.id

        get_instance = InternalBloodIssueLive.objects.get(pk=pk, branch_id=branch_id)

        req = authorize_request(
            request, table_name, pk, request.user.pk, approval_user_id, type="delete"
        )
        if req:
            get_instance.temp_status = "unauthorized_sent"
            get_instance.save()
        return success(req)

    except InternalBloodIssueTemp.DoesNotExist:
        return error("Instance does not exist")
    except Exception as e:
        return error(f"An error occurred: {e}")


# add foreign key import model.


def create_bloodservicemaster(service_name, blood_service_description):
    """
    Creates a BloodServiceMaster instance with the provided data.
        Args:
        service_name, blood_service_description: Keyword arguments for BloodServiceMaster fields.

    Returns:
        dict: Success or error message.
        APP_NAME = __name__.split('.')[0]

    """
    try:
        request = get_current_request()
        if not request.user.is_authenticated:
            return error("Login required")

        branch_id = request.user.branch.id

        data = {
            "service_name": service_name,
            "blood_service_description": blood_service_description,
        }
        data["code"] = generate_random_id("ABC")

        data["branch"] = branch_id
        data_create = data.copy()
        data_create["code"] = generate_random_id("ABC")
        data_create["temp_record_type"] = "create"
        # Initialize the serializer with the data
        serializer_temp = BloodServiceMasterTempSerializer(data=data_create)
        serializer_live = BloodServiceMasterLiveSerializer(data=data)

        # Validate and save the serializer data
        if serializer_live.is_valid() and serializer_temp.is_valid():
            temp_instance = serializer_temp.save()
            type = temp_instance.temp_record_type

            model_name = "BloodServiceMaster"
            record_id = temp_instance.pk
            # Call auditing and authorization functions if needed
            is_audit = model_audit(request, APP_NAME, model_name, record_id)
            is_authorization = self_authorization(
                request, APP_NAME, model_name, record_id, type
            )

            user_ids_resp = get_next_user_from_work_flow(
                request, model_name, temp_instance=record_id, type=type
            )
            if user_ids_resp is None:
                return success(f"Successfully created {temp_instance} Temp ")

        else:
            errors = {
                "temp_errors": serializer_temp.errors,
                "live_errors": serializer_live.errors,
            }
            return error(f"Error: {errors}")
    except ValidationError as e:
        return error(f"Validation Error: {e}")
    except Exception as e:
        return error(f"An error occurred: {e}")


def update_bloodservicemaster_temp(
    code, type, service_name=None, blood_service_description=None
):
    """
    Updates a BloodServiceMaster instance with the provided data.

    Args:
        bloodservicemaster_id (int): ID of the BloodServiceMaster to update.
        service_name=None, blood_service_description=None: Keyword arguments for BloodServiceMaster fields to update.

    Returns:
        dict: Success or error message.
    """
    try:
        # Get the current request
        request = get_current_request()

        # Check if the user is authenticated
        if not request.user.is_authenticated:
            return error("Login required")

        branch_id = request.user.branch.id

        if is_have_permission(request, APP_NAME, "BloodServiceMaster", code):

            existing_instance = BloodServiceMasterTemp.objects.filter(code=code).first()

            if existing_instance:
                data = {
                    "service_name": service_name,
                    "blood_service_description": blood_service_description,
                }
                data["code"] = code

                data["branch"] = branch_id
                data["temp_record_type"] = type
                # Initialize the serializer with the data
                serializer_temp = BloodServiceMasterTempSerializer(
                    existing_instance, data=data
                )

                # Validate and save the serializer data
                if serializer_temp.is_valid():
                    temp_instance = serializer_temp.save()
                    type = temp_instance.temp_record_type

                    model_name = "BloodServiceMaster"
                    record_id = temp_instance.pk
                    # Call auditing and authorization functions if needed
                    is_audit = model_audit(request, APP_NAME, model_name, record_id)
                    # Call auditing and authorization functions if needed
                    is_authorization = self_authorization(
                        request, APP_NAME, model_name, record_id, type
                    )

                    user_ids_resp = get_next_user_from_work_flow(
                        request, model_name, temp_instance=record_id, type=type
                    )

                    return success(f"Successfully updated {temp_instance} Temp ")

                else:
                    errors = {"temp_errors": serializer_temp.errors}
                    return error(f"Error: {errors}")
            else:
                data = {
                    "service_name": service_name,
                    "blood_service_description": blood_service_description,
                }
                data["code"] = code

                data["branch"] = branch_id
                data["temp_record_type"] = type
                # Initialize the serializer with the data
                serializer_temp = BloodServiceMasterTempSerializer(data=data)

                # Validate and save the serializer data
                if serializer_temp.is_valid():
                    temp_instance = serializer_temp.save()
                    type = temp_instance.temp_record_type

                    model_name = "BloodServiceMaster"
                    record_id = temp_instance.pk
                    # Call auditing and authorization functions if needed
                    is_audit = model_audit(request, APP_NAME, model_name, record_id)
                    # Call auditing and authorization functions if needed
                    is_authorization = self_authorization(
                        request, APP_NAME, model_name, record_id, type
                    )

                    user_ids_resp = get_next_user_from_work_flow(
                        request, model_name, temp_instance=record_id, type=type
                    )

                    return success(f"Successfully updated {temp_instance} Temp ")

                else:
                    errors = {"temp_errors": serializer_temp.errors}
                    return error(f"Error: {errors}")
                # return error('No instance found with the provided code to update')

        else:
            return error("you have no permission to update the record")

    except BloodServiceMasterTemp.DoesNotExist:
        return error("Instance does not exist")
    except ValidationError as e:
        return error(f"Validation Error: {e}")
    except Exception as e:
        return error(f"An error occurred: {e}")


def view_bloodservicemaster(bloodservicemaster_id=None):
    """
    Retrieves and serializes a BloodServiceMaster instance by its ID or all instances if ID is None.

    Args:
        BloodServiceMaster_id (int, optional): ID of the BloodServiceMaster to retrieve.

    Returns:
        dict: A success response with the serialized data if found,
              or an error response if an exception occurs.
    """

    try:
        request = get_current_request()
        if not request.user.is_authenticated:
            return error("Login required")

        branch_id = request.user.branch.id

        if bloodservicemaster_id is not None:
            record = BloodServiceMasterTemp.objects.get(
                pk=bloodservicemaster_id, branch_id=branch_id
            )
            serializer = BloodServiceMasterTempSerializer(record).data
        else:
            obj = BloodServiceMasterLive.objects.filter(
                is_deactivate=False, branch_id=branch_id
            )
            mapping = WorkflowMapping.objects.filter(
                branch_id=branch_id, table_name__model_name__exact="BloodServiceMaster"
            )
            work_flow = WorkflowMappingSerializer(mapping, many=True).data
            obj_pa = get_temp_record(request, APP_NAME, "BloodServiceMaster").filter(
                ~Q(temp_status="unauthorized_sent")
            )
            obj_wait_auth = get_record_for_authorize(
                str(request.user.pk), str(request.user.branch.pk), "BloodServiceMaster"
            )
            live_data = BloodServiceMasterLiveSerializer(obj, many=True).data
            temp_data = BloodServiceMasterTempSerializer(obj_pa, many=True).data
            auth_request = AuthorizeRequestSerializer(obj_wait_auth, many=True).data
            serializer = {
                "obj": live_data,
                "obj_pa": temp_data,
                "auth_request": auth_request,
                "work_flow": work_flow,
            }
        return success(serializer)

    except Exception as e:
        return error(f"An error occurred: {e}")


def view_bloodservicemaster_single(code):
    """
    Retrieves and serializes a NoSeriesLinesA instance by its ID or all instances if ID is None.

    Args:
        NoSeriesLinesA_id (int, optional): ID of the NoSeriesLinesA to retrieve.

    Returns:
        dict: A success response with the serialized data if found,
              or an error response if an exception occurs.
    """

    try:
        request = get_current_request()
        if not request.user.is_authenticated:
            return error("Login required")

        branch_id = request.user.branch.id

        record = BloodServiceMasterLive.objects.get(pk=code, branch_id=branch_id)
        serializer = BloodServiceMasterLiveSerializer(record).data

        return success(serializer)

    except Exception as e:
        return error(f"An error occurred: {e}")


def pa_bloodservicemaster(bloodservicemaster_id, model_name):
    """
    Retrieves and serializes a NoSeriesLinesA instance by its ID or all instances if ID is None.

    Args:
        NoSeriesLinesA_id (int, optional): ID of the NoSeriesLinesA to retrieve.

    Returns:
        dict: A success response with the serialized data if found,
              or an error response if an exception occurs.
    """

    try:
        request = get_current_request()
        if not request.user.is_authenticated:
            return error("Login required")

        branch_id = request.user.branch.id

        record = BloodServiceMasterTemp.objects.get(
            pk=bloodservicemaster_id, branch_id=branch_id
        )
        serializer = BloodServiceMasterTempSerializer(record).data

        type = record.temp_record_type
        get_table_name = ModelRegistration.objects.filter(
            model_name=model_name, branch_id=branch_id
        ).first()
        serializers = ModelRegistrationSerializer(get_table_name).data

        workflow_mapping = WorkflowMapping.objects.get(
            table_name=get_table_name, workflow_type=type, branch_id=branch_id
        )
        serializers_data = WorkflowMappingSerializer(workflow_mapping).data

        data = {
            "bloodservicemaster": serializer,
            "table_data": serializers,
            "workflow_data": serializers_data,
        }
        return success(data)

    except Exception as e:
        return error(f"An error occurred: {e}")


def delete_bloodservicemaster(bloodservicemaster_id, model_name):
    """
    Deletes a BloodServiceMaster instance with the given ID.

    Args:
        bloodservicemaster_id (int): ID of the BloodServiceMaster to delete.

    Returns:
        dict: A success response if deletion is successful,
              or an error response if an exception occurs.
    """

    try:
        request = get_current_request()
        if not request.user.is_authenticated:
            return error("Login required")

        branch_id = request.user.branch.id

        if is_have_permission(
            request, APP_NAME, "BloodServiceMaster", bloodservicemaster_id
        ):
            type = "delete"

            is_authorization = self_authorization_for_delete(
                request, APP_NAME, model_name, bloodservicemaster_id, type
            )
            user_ids_resp = get_next_user_from_work_flow(
                request, model_name, temp_instance=bloodservicemaster_id, type=type
            )

            sent_auth = WorkflowMapping.objects.get(
                table_name__model_name__iexact=model_name,
                workflow_type=type,
                branch_id=branch_id,
            )

            record = BloodServiceMasterLive.objects.get(
                pk=bloodservicemaster_id, branch_id=branch_id
            )
            serializer = BloodServiceMasterLiveSerializer(record).data

            get_table_name = ModelRegistration.objects.get(
                model_name=model_name, branch_id=branch_id
            )
            serializers = ModelRegistrationSerializer(get_table_name).data

            workflow_mapping = WorkflowMapping.objects.get(
                table_name=get_table_name, workflow_type=type, branch_id=branch_id
            )
            serializers_data = WorkflowMappingSerializer(workflow_mapping).data

            if (
                user_ids_resp is not None
                and sent_auth.send_to_authorized == "False"
                and sent_auth.same_user_authorized == "False"
            ):

                obj = delete_record(
                    request, APP_NAME, "BloodServiceMaster", bloodservicemaster_id
                )
                return success("Successfully deleted")

            else:
                data = {
                    "BloodServiceMaster": serializer,
                    "table_data": serializers,
                    "workflow_data": serializers_data,
                }
                return success(data)
        else:
            return error("you have no permission to delete the record")

    except BloodServiceMasterLive.DoesNotExist:
        return error("Instance does not exist")
    except Exception as e:
        return error(f"An error occurred: {e}")


def view_bloodservicemaster_tempdata(bloodservicemaster_id):

    try:
        request = get_current_request()
        if not request.user.is_authenticated:
            return error("Login required")

        branch_id = request.user.branch.id

        record = BloodServiceMasterTemp.objects.get(
            code=bloodservicemaster_id, branch_id=branch_id
        )
        serializer = BloodServiceMasterTempSerializer(record).data

        return success(serializer)

    except Exception as e:
        return error(f"An error occurred: {e}")


def view_bloodservicemaster_live(bloodservicemaster_id):

    try:
        request = get_current_request()
        if not request.user.is_authenticated:
            return error("Login required")

        branch_id = request.user.branch.id

        record = BloodServiceMasterLive.objects.get(
            code=bloodservicemaster_id, branch_id=branch_id
        )
        serializer = BloodServiceMasterLiveSerializer(record).data

        return success(serializer)

    except Exception as e:
        return error(f"An error occurred: {e}")


def authorize_request_data_BloodServiceMaster(table_name, approval_user_id, pk):

    try:
        request = get_current_request()
        if not request.user.is_authenticated:
            return error("Login required")

        branch_id = request.user.branch.id

        get_instance = BloodServiceMasterTemp.objects.get(pk=pk, branch_id=branch_id)
        work_flow_type = get_instance.temp_record_type
        req = authorize_request(
            request, table_name, pk, request.user.pk, approval_user_id, work_flow_type
        )
        if req:
            get_instance.temp_status = "unauthorized_sent"
            get_instance.save()

        return success(req)

    except BloodServiceMasterTemp.DoesNotExist:
        return error("Instance does not exist")
    except Exception as e:
        return error(f"An error occurred: {e}")


def authorize_request_data_delete_BloodServiceMaster(table_name, approval_user_id, pk):

    try:
        request = get_current_request()
        if not request.user.is_authenticated:
            return error("Login required")

        branch_id = request.user.branch.id

        get_instance = BloodServiceMasterLive.objects.get(pk=pk, branch_id=branch_id)

        req = authorize_request(
            request, table_name, pk, request.user.pk, approval_user_id, type="delete"
        )
        if req:
            get_instance.temp_status = "unauthorized_sent"
            get_instance.save()
        return success(req)

    except BloodServiceMasterTemp.DoesNotExist:
        return error("Instance does not exist")
    except Exception as e:
        return error(f"An error occurred: {e}")


def donor_status_change(
    donor_id,
    visit_id,
    result=None,
    test_result=None,
    test_id=None,
    blood1=None,
    blood_sample=None,
    accept=None,
    reject=None,
):
    try:
        request = get_current_request()
        if not request.user.is_authenticated:
            return error("Login required")
        print(
            "==============",
        )
        branch_id = request.user.branch.id
        if blood1 == True:
            donor_detail = DonorVisitLive.objects.filter(
                screen_status="pending", code=visit_id, branch_id=branch_id
            ).last()
            donor_detail.screen_status = "collected"
            donor_detail.save()

            sample_blood = DonorResultDetailLive.objects.filter(
                donor_visit_id=visit_id, donor_id=donor_id, branch_id=branch_id
            ).last()
            sample_blood.blood_sample = blood_sample
            sample_blood.save()
            return success("Successfully blood sample updated")
        elif result == True:
            donor_detail = DonorVisitLive.objects.filter(
                screen_status="collected", code=visit_id, branch_id=branch_id
            ).first()
            sample_collect = DonorResultDetailLive.objects.filter(
                donor_id=donor_id, donor_visit_id=visit_id
            ).last()
            print("test_id==========", test_id)
            print("test_result==========", test_result)
            sample_collect.blood_service = test_id
            sample_collect.service_result = test_result
            sample_collect.save()
            donor_detail.screen_status = "result_entered"
            donor_detail.save()
            return success("Successfully result_entered status updated")
        elif accept == True:
            visit_detail = DonorVisitLive.objects.filter(
                screen_status="result_entered", code=visit_id, branch_id=branch_id
            ).first()
            result_detail = DonorResultDetailLive.objects.filter(
                donor_id=donor_id, donor_visit_id=visit_id, branch_id=branch_id
            ).last()
            result_detail.result_status = "accepted"
            result_detail.save()
            visit_detail.screen_status = "accepted"
            visit_detail.result_status = "accepted"
            visit_detail.save()
            return success("Successfully Accepted status updated")
        elif reject == True:
            visit_detail = DonorVisitLive.objects.filter(
                screen_status="result_entered", code=visit_id, branch_id=branch_id
            ).first()
            result_detail = DonorResultDetailLive.objects.filter(
                donor_id=donor_id, donor_visit_id=visit_id, branch_id=branch_id
            ).last()
            result_detail.result_status = "rejected"
            result_detail.save()
            visit_detail.screen_status = "rejected"
            visit_detail.result_status = "rejected"
            visit_detail.save()
            return success("Successfully rejected status updated")

    except Exception as e:
        return error(f"An error occurred: {e}")


# def enter_result(request):
#     try:
#         donor_detail = DonorVisit.objects.filter(screen_status='collected',id=visit_id).first()
#         sample_collect = DonorResultDetail.objects.filter(donor_id_id=donor_id,donor_visit_id_id=visit_id).last()
#         if request.POST.get('result') == 'result':
#             service_name=BloodServiceMaster.objects.all()
#             test_result=[]
#             test_id=[]
#             for data in service_name:
#                 test_result.append(request.POST.get('test'+ str(data.id)))
#                 test_id.append(data.id)
#             print("test_id==========",test_id)
#             print("test_result==========",test_result)

#             sample_collect.blood_service = test_id
#             sample_collect.service_result = test_result
#             sample_collect.save()
#             donor_detail.screen_status ='result_entered'
#             donor_detail.save()

#         if request.POST.get('accept') == 'accept':
#             sample_collect.hiv_test = request.POST.get('hiv')
#             sample_collect.hepatitis_test = request.POST.get('hepatitis')
#             sample_collect.malaria_test = request.POST.get('malaria')
#             sample_collect.venereal_test = request.POST.get('venereal')
#             sample_collect.result_status = 'accepted'
#             sample_collect.save()
#             donor_detail.screen_status ='accepted'
#             donor_detail.result_status ='accepted'
#             donor_detail.save()
#         if request.POST.get('reject') == 'reject':
#             sample_collect.hiv_test = request.POST.get('hiv')
#             sample_collect.hepatitis_test = request.POST.get('hepatitis')
#             sample_collect.malaria_test = request.POST.get('malaria')
#             sample_collect.venereal_test = request.POST.get('venereal')
#             sample_collect.result_status = 'rejected'
#             sample_collect.save()
#             donor_detail.screen_status ='rejected'
#             donor_detail.result_status ='rejected'
#             donor_detail.save()
#         return HttpResponseRedirect('/doctor_validation')
#     except Exception as error:
#            return render(request,'error.html',{'error':error})


def blood_stock():
    try:
        request = get_current_request()
        if not request.user.is_authenticated:
            return error("Login required")

        branch_id = request.user.branch.id

        record = BloodMasterLive.objects.filter(
            branch_id=branch_id, is_deactivate=False
        )
        serializer = BloodMasterLiveSerializer(record, many=True).data
        for data in record:
            stock = BloodStockLive.objects.filter(
                blood_group=data.code, is_deactivate=False, branch_id=branch_id
            )
            print("objjjjjjj===========,", stock)
            if stock:
                if stock.blood_group.blood_group == "O+":
                    stock_opos = BloodStockLive.objects.filter(
                        blood_group=data.code
                    ).last()
                    print("stock_opos===========,", stock_opos)
                if stock.blood_group.blood_group == "O-":
                    stock_oneg = BloodStockLive.objects.filter(
                        blood_group=data.code
                    ).last()
                    print("stock_oneg===========,", stock_oneg)
                if stock.blood_group.blood_group == "A+":
                    stock_apos = BloodStockLive.objects.filter(
                        blood_group=data.code
                    ).last()
                    print("stock_apos===========,", stock_apos)
                if stock.blood_group.blood_group == "A-":
                    stock_aneg = BloodStockLive.objects.filter(
                        blood_group=data.code
                    ).last()
                    print("stock_aneg===========,", stock_aneg)
                if stock.blood_group.blood_group == "B+":
                    stock_bpos = BloodStockLive.objects.filter(
                        blood_group=data.code
                    ).last()
                    print("stock_bpos===========,", stock_bpos)
                if stock.blood_group.blood_group == "B-":
                    stock_bneg = BloodStockLive.objects.filter(
                        blood_group=data.code
                    ).last()
                    print("stock_bneg===========,", stock_bneg)
                if stock.blood_group.blood_group == "AB+":
                    stock_abpos = BloodStockLive.objects.filter(
                        blood_group=data.code
                    ).last()
                    print("stock_abpos===========,", stock_abpos)
                if stock.blood_group.blood_group == "AB-":
                    stock_abneg = BloodStockLive.objects.filter(
                        blood_group=data.code
                    ).last()
                    print("stock_abneg===========,", stock_abneg)

                serializer = BloodStockLiveSerializer(stock, many=True).data

        return success(serializer)

    except Exception as e:
        return error(f"An error occurred: {e}")
