from .models import *
from registration.models import *
from appointment.models import *
from appointment.serializers import *
from .serializers import *
from rest_framework.views import APIView
from rest_framework.response import Response
from rest_framework import status
from rest_framework.permissions import IsAuthenticated
from laboratory.serializers import *
import pandas as pd
from io import BytesIO
from django.http import HttpResponse
import pandas as pd
from django.db import transaction
import csv


class ServiceCategoryUploadView(APIView):
    def post(self, request):
        try:
            file = request.FILES.get('file')
            print("--------------------", file, request.user)

            if not file:
                return Response({'error': 'No file uploaded'}, status=status.HTTP_400_BAD_REQUEST)

            # Get file extension
            file_name = file.name.lower()
            print("Uploaded File:", file_name)

            # Read CSV or Excel
            if file_name.endswith('.csv'):
                df = pd.read_csv(file)
            elif file_name.endswith('.xls') or file_name.endswith('.xlsx'):
                df = pd.read_excel(file)
            else:
                return Response({'error': 'Invalid file type. Only CSV, XLS, XLSX allowed.'},
                                status=status.HTTP_400_BAD_REQUEST)

            # Normalize column names
            df.columns = [col.strip().lower().replace(" ", "_") for col in df.columns]

            required_columns = ['service_category', 'description']
            missing = [col for col in required_columns if col not in df.columns]

            if missing:
                return Response({
                    'error': f"File must contain columns: {required_columns}, missing: {missing}"
                })

            created_count = 0
            updated_count = 0

            with transaction.atomic():
                for _, row in df.iterrows():
                    service_category = str(row.get('service_category', '')).strip()
                    description = str(row.get('description', '')).strip()

                    print("ROW:", row.to_dict())

                    if not service_category:
                        continue  # Skip blank rows

                    obj, created = ServiceCategoryLive.objects.get_or_create(
                        service_category=service_category,
                        defaults={
                            'code': generate_random_id('ABC'),
                            'description': description,
                            'created_by': request.user,
                            'updated_by': request.user
                        }
                    )

                    if created:
                        created_count += 1
                    else:
                        # Update existing record
                        obj.description = description
                        obj.updated_by = request.user
                        obj.save()
                        updated_count += 1

            return Response({
                'message': 'Upload completed successfully',
                'file_name': file_name,
                'created': created_count,
                'updated': updated_count
            }, status=status.HTTP_200_OK)

        except Exception as e:
            print("----------ERROR----------", str(e))
            return Response({'error': str(e)}, status=status.HTTP_500_INTERNAL_SERVER_ERROR)


class ServiceDepartmentUploadView(APIView):
    def post(self, request):
        try:
            file = request.FILES.get('file')
            print("Uploaded File:", file, request.user)

            if not file:
                return Response({'error': 'No file uploaded'}, status=status.HTTP_400_BAD_REQUEST)

            # Detect file type
            file_name = file.name.lower()
            if file_name.endswith('.csv'):
                df = pd.read_csv(file)
            elif file_name.endswith('.xls') or file_name.endswith('.xlsx'):
                df = pd.read_excel(file)
            else:
                return Response({'error': 'Invalid file type. Only CSV, XLS, XLSX allowed.'},
                                status=status.HTTP_400_BAD_REQUEST)

            # Normalize columns
            df.columns = [col.strip().lower().replace(" ", "_") for col in df.columns]
            print("Normalized Columns:", df.columns.tolist())

            # Required columns
            required_columns = ['service_department', 'description']
            missing = [col for col in required_columns if col not in df.columns]

            if missing:
                return Response({
                    'error': f"File must contain columns: {required_columns}, missing: {missing}"
                }, status=status.HTTP_400_BAD_REQUEST)

            created_count = 0
            updated_count = 0

            with transaction.atomic():
                for _, row in df.iterrows():
                    print("ROW:", row.to_dict())

                    service_department = str(row.get('service_department', '')).strip()
                    description = str(row.get('description', '')).strip()

                    if not service_department:
                        continue  # Skip blank

                    obj, created = ServiceDepartmentLive.objects.get_or_create(
                        service_department=service_department,
                        defaults={
                            'code': generate_random_id('ABC'),
                            'description': description,
                            'created_by': request.user,
                            'updated_by': request.user
                        }
                    )

                    if created:
                        created_count += 1
                    else:
                        obj.description = description
                        obj.updated_by = request.user
                        obj.save()
                        updated_count += 1

            return Response({
                'message': "Upload completed successfully",
                'file_name': file_name,
                'created': created_count,
                'updated': updated_count
            }, status=status.HTTP_200_OK)

        except Exception as e:
            print("ERROR:", str(e))
            return Response({'error': str(e)}, status=status.HTTP_500_INTERNAL_SERVER_ERROR)

class ServiceSubdepartmentUploadView(APIView):
    def post(self, request):
        try:
            file = request.FILES.get('file')
            print("Uploaded File:", file, request.user)

            if not file:
                return Response({'error': 'No file uploaded'}, status=status.HTTP_400_BAD_REQUEST)

            # detect file type and read
            file_name = file.name.lower()
            if file_name.endswith('.csv'):
                df = pd.read_csv(file)
            elif file_name.endswith('.xls') or file_name.endswith('.xlsx'):
                df = pd.read_excel(file)
            else:
                return Response({'error': 'Invalid file type. Only CSV, XLS, XLSX allowed.'},
                                status=status.HTTP_400_BAD_REQUEST)

            # normalize columns
            df.columns = [col.strip().lower().replace(" ", "_") for col in df.columns]
            print("Normalized Columns:", df.columns.tolist())

            # required columns
            required_columns = ['service_department', 'service_sub_department', 'description']
            missing = [col for col in required_columns if col not in df.columns]
            if missing:
                return Response({'error': f"File must contain columns: {required_columns}, missing: {missing}"},
                                status=status.HTTP_400_BAD_REQUEST)

            created_count = 0
            updated_count = 0
            errors = []

            with transaction.atomic():
                for idx, row in df.iterrows():
                    # Convert to python values safely
                    row_dict = row.to_dict()
                    print("ROW:", row_dict)

                    service_department_name = str(row.get('service_department', '')).strip()
                    service_sub_department_name = str(row.get('service_sub_department', '')).strip()
                    description = str(row.get('description', '')).strip() if pd.notna(row.get('description')) else ""

                    # skip blank rows
                    if not service_department_name or not service_sub_department_name:
                        print(f"Skipping row {idx}: empty service_department or service_sub_department")
                        continue

                    # Try to find existing department (case-insensitive)
                    service_department_obj = ServiceDepartmentLive.objects.filter(
                        service_department__iexact=service_department_name
                    ).first()

                    # If department not found -> create it automatically
                    if not service_department_obj:
                        try:
                            service_department_obj = ServiceDepartmentLive.objects.create(
                                service_department=service_department_name,
                                code=generate_random_id('ABC'),
                                description="(Auto-created from sub-department upload)",
                                created_by=request.user,
                                updated_by=request.user
                            )
                            print(f"Auto-created ServiceDepartment: {service_department_name}")
                        except Exception as ex:
                            # collect error and continue with next row
                            err_msg = f"Row {idx}: failed to create/find department '{service_department_name}': {str(ex)}"
                            print(err_msg)
                            errors.append(err_msg)
                            continue

                    # Find existing sub-department (case-insensitive within that department)
                    existing = ServiceSubDepartmentLive.objects.filter(
                        service_sub_department__iexact=service_sub_department_name,
                        service_department=service_department_obj
                    ).first()

                    if existing:
                        # update existing
                        existing.description = description
                        existing.updated_by = request.user
                        # ensure relation is correct
                        existing.service_department = service_department_obj
                        # set branch if available
                        if hasattr(request.user, 'branch'):
                            existing.branch = request.user.branch
                        existing.save()
                        updated_count += 1
                    else:
                        # create new
                        try:
                            ServiceSubDepartmentLive.objects.create(
                                service_sub_department=service_sub_department_name,
                                service_department=service_department_obj,
                                code=generate_random_id('SUB'),
                                description=description,
                                created_by=request.user,
                                updated_by=request.user,
                                branch=(request.user.branch if hasattr(request.user, 'branch') else None)
                            )
                            created_count += 1
                        except Exception as ex:
                            err_msg = f"Row {idx}: failed to create sub-department '{service_sub_department_name}': {str(ex)}"
                            print(err_msg)
                            errors.append(err_msg)
                            continue

            response_payload = {
                'message': 'Upload completed',
                'file_name': file_name,
                'created': created_count,
                'updated': updated_count,
            }
            if errors:
                response_payload['errors'] = errors

            return Response(response_payload, status=status.HTTP_200_OK)

        except Exception as e:
            print("ERROR:", str(e))
            return Response({'error': str(e)}, status=status.HTTP_500_INTERNAL_SERVER_ERROR)

class ServiceMasterUploadView(APIView):
    def post(self, request):
        try:
            file = request.FILES.get('file')

            if not file:
                return Response({'error': 'No file uploaded'}, status=status.HTTP_400_BAD_REQUEST)

            # ------------------------------
            #     Detect CSV / XLS / XLSX
            # ------------------------------
            file_name = file.name.lower()
            if file_name.endswith('.csv'):
                df = pd.read_csv(file)
            elif file_name.endswith('.xls') or file_name.endswith('.xlsx'):
                df = pd.read_excel(file)
            else:
                return Response({
                    'error': 'Invalid file type. Only CSV, XLS, XLSX are supported.'
                }, status=status.HTTP_400_BAD_REQUEST)

            # Normalize headers
            df.columns = [col.strip().lower().replace(" ", "_") for col in df.columns]

            # Required columns
            required_columns = ['code', 'service_name', 'charges']
            missing = [c for c in required_columns if c not in df.columns]
            if missing:
                return Response({'error': f"Missing columns: {missing}"}, status=status.HTTP_400_BAD_REQUEST)

            created_count = 0
            updated_count = 0
            errors = []

            # ------------------------------
            #     Main Processing Block
            # ------------------------------
            with transaction.atomic():
                for index, row in df.iterrows():
                    try:
                        code = str(row.get('code', '')).strip()
                        service_name = str(row.get('service_name', '')).strip()
                        charges = float(row.get('charges', 0)) if pd.notna(row.get('charges')) else 0

                        if not code:
                            errors.append(f"Row {index+1}: Code is required")
                            continue

                        if not service_name:
                            errors.append(f"Row {index+1}: Service Name is required")
                            continue

                        # ------------------------------
                        #  Fetch Related Objects Safely
                        # ------------------------------
                        def get_obj(model, field, value, row_num):
                            if not value:
                                return None
                            obj = model.objects.filter(**{f"{field}__iexact": value}).first()
                            if not obj:
                                errors.append(f"Row {row_num}: {model.__name__} '{value}' not found")
                            return obj

                        service_category_obj = get_obj(
                            ServiceCategoryLive, 'service_category',
                            str(row.get('service_category', '')).strip(), index+1
                        )

                        service_sub_category_obj = get_obj(
                            ServiceSubCategoryLive, 'service_sub_category',
                            str(row.get('service_sub_category', '')).strip(), index+1
                        )

                        service_department_obj = get_obj(
                            ServiceDepartmentLive, 'service_department',
                            str(row.get('service_department', '')).strip(), index+1
                        )

                        service_sub_department_obj = get_obj(
                            ServiceSubDepartmentLive, 'service_sub_department',
                            str(row.get('service_sub_department', '')).strip(), index+1
                        )

                        # If any related obj is missing, skip record
                        if any([
                            str(row.get('service_category', '')).strip() and not service_category_obj,
                            str(row.get('service_sub_category', '')).strip() and not service_sub_category_obj,
                            str(row.get('service_department', '')).strip() and not service_department_obj,
                            str(row.get('service_sub_department', '')).strip() and not service_sub_department_obj
                        ]):
                            continue

                        # ------------------------------
                        #         Prepare defaults
                        # ------------------------------
                        defaults = {
                            'service_name': service_name,
                            'service_category': service_category_obj,
                            'service_sub_category': service_sub_category_obj,
                            'service_department': service_department_obj,
                            'service_sub_department': service_sub_department_obj,
                            'charges': charges,
                            'updated_by': request.user,
                            'branch': getattr(request.user, 'branch', None),
                        }

                        # ------------------------------
                        #   Create or Update Record
                        # ------------------------------
                        obj, created = ServiceMasterLive.objects.get_or_create(
                            code=code,
                            defaults={'created_by': request.user, **defaults}
                        )

                        if created:
                            created_count += 1
                        else:
                            for k, v in defaults.items():
                                setattr(obj, k, v)
                            obj.save()
                            updated_count += 1

                    except Exception as e:
                        errors.append(f"Row {index+1}: {str(e)}")
                        continue

            # ------------------------------
            #          Final Response
            # ------------------------------
            final_message = "Upload completed successfully"
            if errors:
                final_message = f"Upload completed with {len(errors)} errors"

            return Response({
                'message': final_message,
                'created': created_count,
                'updated': updated_count,
                'total_errors': len(errors),
                'errors': errors[:50]  # Show only first 50 errors
            }, status=status.HTTP_200_OK)

        except Exception as e:
            return Response({'error': str(e)}, status=status.HTTP_500_INTERNAL_SERVER_ERROR)

class ServiceSubCategoryUploadView(APIView):
    def post(self, request):
        try:
            print("==== Inside ServiceSubCategory POST ====")
            file = request.FILES.get('file')

            if not file:
                return Response({'error': 'No file uploaded'}, status=status.HTTP_400_BAD_REQUEST)

            file_name = file.name.lower()

            # ---- Read CSV or Excel ----
            if file_name.endswith(".csv"):
                df = pd.read_csv(file)
            elif file_name.endswith(".xlsx") or file_name.endswith(".xls"):
                df = pd.read_excel(file)
            else:
                return Response({'error': 'Only CSV, XLS, XLSX allowed'}, status=status.HTTP_400_BAD_REQUEST)

            # ---- Normalize Columns ----
            df.columns = [str(col).strip().lower().replace(" ", "_") for col in df.columns]

            required = ['service_category', 'service_sub_category', 'description']
            missing = [col for col in required if col not in df.columns]

            if missing:
                return Response({'error': f"Missing columns: {missing}"}, status=status.HTTP_400_BAD_REQUEST)

            created_count = 0
            updated_count = 0

            with transaction.atomic():
                for _, row in df.iterrows():

                    cat = "" if pd.isna(row['service_category']) else str(row['service_category']).strip()
                    subcat = "" if pd.isna(row['service_sub_category']) else str(row['service_sub_category']).strip()
                    desc = "" if pd.isna(row['description']) else str(row['description']).strip()

                    # Skip Blank Lines
                    if not cat and not subcat:
                        continue

                    # ---- Category must exist ----
                    try:
                        category_obj = ServiceCategoryLive.objects.get(service_category__iexact=cat)
                    except ServiceCategoryLive.DoesNotExist:
                        return Response(
                            {'error': f"Category '{cat}' not found. Upload Service Category first."},
                            status=status.HTTP_400_BAD_REQUEST
                        )

                    # ---- Create or update subcategory ----
                    obj = ServiceSubCategoryLive.objects.filter(
                        service_category=category_obj,
                        service_sub_category__iexact=subcat
                    ).first()

                    if obj:
                        # Update
                        obj.description = desc
                        obj.updated_by = request.user
                        obj.save()
                        updated_count += 1
                    else:
                        # Create
                        ServiceSubCategoryLive.objects.create(
                            service_category=category_obj,
                            service_sub_category=subcat,
                            description=desc,
                            code=generate_random_id("SUB"),
                            created_by=request.user,
                            updated_by=request.user,
                            branch=getattr(request.user, "branch", None)
                        )
                        created_count += 1

            return Response({
                'message': 'Upload completed successfully',
                'created': created_count,
                'updated': updated_count,
                'file': file_name
            })

        except Exception as e:
            return Response({'error': str(e)}, status=status.HTTP_500_INTERNAL_SERVER_ERROR)

class ServiceSubCategoryTemplate(APIView):

    def get(self, request):
        file_name = "service_sub_category_template.csv"

        # CSV headers
        response = HttpResponse(
            content_type='text/csv',
            headers={'Content-Disposition': f'attachment; filename="{file_name}"'},
        )

        writer = csv.writer(response)

        # REQUIRED COLUMNS FOR UPLOAD
        writer.writerow(["service_category", "service_sub_category", "description"])

        # Fetch dynamic data
        subcategories = ServiceSubCategoryLive.objects.select_related("service_category").order_by("code")

        for item in subcategories:
            writer.writerow([
                item.service_category.service_category if item.service_category else "",
                item.service_sub_category,
                item.description if item.description else ""
            ])

        return response

class ServiceCategoryTemplate(APIView):

    def get(self, request):
        file_name = "service_category_template.csv"

        # CSV response headers
        response = HttpResponse(
            content_type='text/csv',
            headers={'Content-Disposition': f'attachment; filename="{file_name}"'},
        )

        writer = csv.writer(response)

        # REQUIRED UPLOAD COLUMNS
        writer.writerow(["service_category", "description"])

        # Fetch dynamic data
        items = ServiceCategoryLive.objects.all().order_by("code")

        for item in items:
            writer.writerow([
                item.service_category,
                item.description if item.description else ""
            ])

        return response

class ServiceDepartmentExportTemplate(APIView):
    def get(self, request):
        file_name = "service_department_template.csv"
        response = HttpResponse(content_type='text/csv')
        response['Content-Disposition'] = f'attachment; filename="{file_name}"'

        writer = csv.writer(response)
        writer.writerow(["service_department", "description"])

        for item in ServiceDepartmentLive.objects.all():
            writer.writerow([
                item.service_department,
                item.description or ""
            ])

        return response
class ServiceSubDepartmentExportTemplate(APIView):
    def get(self, request):
        file_name = "service_sub_department_template.csv"
        response = HttpResponse(content_type='text/csv')
        response['Content-Disposition'] = f'attachment; filename="{file_name}"'

        writer = csv.writer(response)
        writer.writerow(["service_department", "service_sub_department", "description"])

        for item in ServiceSubDepartmentLive.objects.all():
            writer.writerow([
                item.service_department.service_department if item.service_department else "",
                item.service_sub_department,
                item.description or ""
            ])

        return response
class ServiceMasterExportTemplate(APIView):
    def get(self, request):
        file_name = "service_master_template.csv"
        response = HttpResponse(content_type='text/csv')
        response['Content-Disposition'] = f'attachment; filename="{file_name}"'

        writer = csv.writer(response)
        writer.writerow([
            "code", "service_name", "charges",
            "service_category", "service_sub_category",
            "service_department", "service_sub_department"
        ])

        for item in ServiceMasterLive.objects.all():
            writer.writerow([
                item.code,
                item.service_name,
                item.charges,
                item.service_category.service_category if item.service_category else "",
                item.service_sub_category.service_sub_category if item.service_sub_category else "",
                item.service_department.service_department if item.service_department else "",
                item.service_sub_department.service_sub_department if item.service_sub_department else ""
            ])

        return response
