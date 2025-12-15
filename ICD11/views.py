from django.shortcuts import render

# Create your views here.
import pandas as pd

from django.db import transaction
from django.db.models import Q
from rest_framework import viewsets, status, filters, mixins
from rest_framework import viewsets, status
from rest_framework.decorators import action
from rest_framework.response import Response
from rest_framework.permissions import IsAuthenticated  # adjust as you like
from rest_framework import viewsets, filters
from rest_framework.pagination import PageNumberPagination
from .models import *
from .serializers import *
from rest_framework.views import APIView
from django.shortcuts import get_object_or_404


class ICD11Pagination(PageNumberPagination):
    """
    Simple page-number pagination:
    /icd11/icd11/?page=1&page_size=50
    """
    page_size = 50
    page_size_query_param = 'page_size'
    max_page_size = 200


class ICD11ViewSet(
    mixins.CreateModelMixin,          # <-- POST /icd11/icd11/ (manual create)
    viewsets.ReadOnlyModelViewSet,    # <-- GET list + retrieve
):
    """
    ICD-11 API:

    - GET  /icd11/icd11/           -> list (paginated + search)
    - POST /icd11/icd11/           -> manual create one ICD11 record
    - GET  /icd11/icd11/{id}/      -> retrieve single row
    - POST /icd11/icd11/import/    -> WHO Excel import / update
    """


    queryset = ICD11.objects.only(
        "id",
        "code",
        "title",
        "foundation_uri",
        "browser_link",
        "dataset_version",
    ).order_by("code", "title")

    serializer_class = ICD11Serializer
    permission_classes = [IsAuthenticated]

    # pagination + search
    pagination_class = ICD11Pagination
    filter_backends = [filters.SearchFilter]
    search_fields = ["code", "title"]   # /?search=heart மாதிரி

    # --------- Manual create ல is_code_usable auto-set பண்ணணும் ---------
    def perform_create(self, serializer):

        code = serializer.validated_data.get("code")
        is_leaf = serializer.validated_data.get("is_leaf")

        is_usable = bool(is_leaf) and code not in (None, "", "_NOCODEASSIGNED")

        serializer.save(is_code_usable=is_usable)

    # --------- WHO Excel import API (bulk update_or_create) ---------
    @action(detail=False, methods=["post"], url_path="import")
    def import_icd11(self, request, *args, **kwargs):
        """
        POST /icd11/icd11/import/
        Body: multipart/form-data (file, optional dataset_version)
        """
        serializer = ICD11ImportSerializer(data=request.data)
        serializer.is_valid(raise_exception=True)

        excel_file = serializer.validated_data["file"]
        dataset_version = serializer.validated_data.get("dataset_version") or None

        try:
            df = pd.read_excel(excel_file)
        except Exception as e:
            return Response({"detail": f"Unable to read Excel file: {e}"}, status=400)

        created = 0
        updated = 0
        skipped_rows = []

        def clean_value(v):
            import pandas as _pd
            return None if _pd.isna(v) or str(v).strip() == "" else v

        with transaction.atomic():
            for index, row in df.iterrows():
                foundation_uri = clean_value(row.get("Foundation URI"))
                linearization_uri = clean_value(row.get("Linearization (release) URI"))

                # இரண்டு URI-யும் இல்லனா – skip
                if not foundation_uri and not linearization_uri:
                    skipped_rows.append({
                        "row": int(index) + 1,
                        "reason": "Missing foundation_uri and linearization_uri"
                    })
                    continue

                # unique lookup
                if foundation_uri:
                    lookup = {"foundation_uri": foundation_uri}
                else:
                    lookup = {"linearization_uri": linearization_uri}

                code_val = clean_value(row.get("Code"))
                raw_is_leaf = clean_value(row.get("isLeaf"))
                is_leaf_val = bool(raw_is_leaf) if raw_is_leaf is not None else False

                is_usable = is_leaf_val and code_val not in (None, "", "_NOCODEASSIGNED")

                defaults = {
                    "foundation_uri": foundation_uri,
                    "linearization_uri": linearization_uri,
                    "code": code_val,
                    "block_id": clean_value(row.get("BlockId")),
                    "title": clean_value(row.get("Title")),
                    "class_kind": clean_value(row.get("ClassKind")),
                    "depth_in_kind": clean_value(row.get("DepthInKind")),
                    "is_residual": bool(clean_value(row.get("IsResidual"))) if clean_value(row.get("IsResidual")) is not None else None,
                    "primary_location": bool(clean_value(row.get("PrimaryLocation"))) if clean_value(row.get("PrimaryLocation")) is not None else None,
                    "chapter_no": clean_value(row.get("ChapterNo")),
                    "browser_link": clean_value(row.get("BrowserLink")),
                    "is_leaf": is_leaf_val,
                    "no_of_non_residual_children": clean_value(row.get("noOfNonResidualChildren")),
                    "primary_tabulation": clean_value(row.get("Primary tabulation")),
                    "grouping1": clean_value(row.get("Grouping1")),
                    "grouping2": clean_value(row.get("Grouping2")),
                    "grouping3": clean_value(row.get("Grouping3")),
                    "grouping4": clean_value(row.get("Grouping4")),
                    "grouping5": clean_value(row.get("Grouping5")),
                    "dataset_version": dataset_version,
                    "is_code_usable": is_usable,
                }

                obj, is_created = ICD11.objects.update_or_create(
                    **lookup,
                    defaults=defaults,
                )

                if is_created:
                    created += 1
                else:
                    updated += 1

        return Response(
            {
                "message": "ICD-11 import completed.",
                "summary": {
                    "created": created,
                    "updated": updated,
                    "skipped": len(skipped_rows),
                },
                "skipped_rows": skipped_rows,
                "dataset_version": dataset_version,
            },
            status=200
        )
from Bbhimsv2_backend.utils import save_audit

class ICD11HospitalConfigAPI(APIView):
    """
    GET  /icd11/icd11/<icd11_id>/hospital-config/
    POST /icd11/icd11/<icd11_id>/hospital-config/
    """
    permission_classes = [IsAuthenticated]

    def get_icd11(self, icd11_id):
        return get_object_or_404(ICD11, pk=icd11_id)

    def get(self, request, icd11_id):
        icd11_obj = self.get_icd11(icd11_id)
        branch = getattr(request.user, "branch", None)

        config = ICD11HospitalConfig.objects.filter(
            icd11=icd11_obj,
            branch=branch,
        ).first()

        if config:
            serializer = ICD11HospitalConfigSerializer(config)
            data = serializer.data
            data["exists"] = True
            return Response(data, status=status.HTTP_200_OK)

        # If no config => return defaults + ICD11 data
        data = {
            "id": None,
            "icd11": ICD11Serializer(icd11_obj).data,
            "branch": branch.id if branch else None,
            "branch_name": getattr(branch, "name", None),

            "emergency_allowed": True,
            "validity_status": "ACTIVE",
            "severity_level": "NA",
            "is_communicable": False,
            "quarantine_required": False,
            "gender_restriction": "ANY",
            "age_group": "ALL",
            "default_route": "OPD",
            "clinical_notes_template": "",
            "display_order": None,
            "is_favourite": False,
            "disease_group": None,
            "alert_level": "NONE",
            "alert_message": "",
            "analytics_tag": "",
            "custom_tag_1": "",
            "custom_tag_2": "",
            "exists": False,
        }
        return Response(data, status=status.HTTP_200_OK)

    def post(self, request, icd11_id):
        icd11_obj = self.get_icd11(icd11_id)
        branch = getattr(request.user, "branch", None)

        config = ICD11HospitalConfig.objects.filter(
            icd11=icd11_obj,
            branch=branch,
        ).first()

        data = request.data.copy()
        data["icd11_id"] = icd11_obj.pk  # serializer-ku

        serializer = ICD11HospitalConfigSerializer(
            instance=config,    # None => create, else update
            data=data,
            partial=True,
        )
        serializer.is_valid(raise_exception=True)

        if config:
            obj = serializer.save(
                branch=branch,
                updated_by=request.user,
            )
            #  Audit log for update
            save_audit(
                request=request,
                action="UPDATE",
                model_name="ICD11HospitalConfig",
                object_id=obj.id,
                description=f"ICD11 hospital config updated for ICD11 ID {icd11_obj.id}",
                user=request.user
            )
        else:
            obj = serializer.save(
                branch=branch,
                created_by=request.user,
                updated_by=request.user,
            )
            # 🔥 Audit log for create
            save_audit(
                request=request,
                action="CREATE",
                model_name="ICD11HospitalConfig",
                object_id=obj.id,
                description=f"ICD11 hospital config created for ICD11 ID {icd11_obj.id}",
                user=request.user
            )

        res_data = ICD11HospitalConfigSerializer(obj).data
        res_data["exists"] = True
        return Response(res_data, status=status.HTTP_200_OK)

    
    
class ICD11HospitalConfigListAPI(APIView):
    """
    GET /icd11/hospital-config/list/
    GET /icd11/hospital-config/list/?favourite=true
    """

    permission_classes = [IsAuthenticated]

    def get(self, request):
        branch = getattr(request.user, "branch", None)

        qs = ICD11HospitalConfig.objects.all()

        # Branch filter (if you want branch-based)
        if branch is not None:
            qs = qs.filter(branch=branch)
        else:
            qs = qs.filter(branch__isnull=True)

        favourite_param = request.query_params.get("favourite")
        if favourite_param and favourite_param.lower() in ["true", "1", "yes"]:
            qs = qs.filter(is_favourite=True)

        qs = qs.select_related("icd11").order_by("display_order", "icd11__code")

        serializer = ICD11HospitalConfigListSerializer(qs, many=True)
        return Response(serializer.data, status=status.HTTP_200_OK)
    
    
class ICD11LabMapAPI(APIView):
    """
    GET  /icd11/icd11/<icd11_id>/lab-map/
         -> list existing mappings for that ICD
    POST /icd11/icd11/<icd11_id>/lab-map/
         -> create OR update a mapping
            body:
              {
                "id": optional (for edit),
                "lab_test": "<ServiceTestLive.code>",
                "priority": "High/Medium/Low/''",
                "is_mandatory": true/false
              }
    """
    permission_classes = [IsAuthenticated]

    def get_icd11(self, icd11_id):
        return get_object_or_404(ICD11, pk=icd11_id)

    def get(self, request, icd11_id):
        icd11_obj = self.get_icd11(icd11_id)
        mappings = ICD11LabMap.objects.filter(icd11=icd11_obj).select_related("lab_test")
        serializer = ICD11LabMapSerializer(mappings, many=True)
        return Response(serializer.data, status=status.HTTP_200_OK)

    def post(self, request, icd11_id):
        print('2')
        icd11_obj = self.get_icd11(icd11_id)
        data = request.data.copy()
        map_id = data.get("id") or data.get("map_id")

        if map_id:
            map_obj = get_object_or_404(ICD11LabMap, pk=map_id, icd11=icd11_obj)
            serializer = ICD11LabMapSerializer(map_obj, data=data, partial=True)
        else:
            serializer = ICD11LabMapSerializer(data=data)

        serializer.is_valid(raise_exception=True)
        obj = serializer.save(icd11=icd11_obj)
        return Response(ICD11LabMapSerializer(obj).data, status=status.HTTP_200_OK)

class ICD11LabMapDetailAPI(APIView):
    """
    GET    /icd11/icd11/<icd11_id>/lab-map/<map_id>/
           -> get single mapping details
    DELETE /icd11/icd11/<icd11_id>/lab-map/<map_id>/
           -> delete mapping
    PUT/PATCH (optional) -> update mapping
    """
    permission_classes = [IsAuthenticated]

    def get_object(self, icd11_id, map_id):
        return get_object_or_404(ICD11LabMap, pk=map_id, icd11_id=icd11_id)

    def get(self, request, icd11_id, map_id):
        obj = self.get_object(icd11_id, map_id)
        serializer = ICD11LabMapSerializer(obj)
        return Response(serializer.data, status=status.HTTP_200_OK)

    def delete(self, request, icd11_id, map_id):
        obj = self.get_object(icd11_id, map_id)
        obj.delete()
        return Response(status=status.HTTP_204_NO_CONTENT)

    def patch(self, request, icd11_id, map_id):
        obj = self.get_object(icd11_id, map_id)
        serializer = ICD11LabMapSerializer(obj, data=request.data, partial=True)
        serializer.is_valid(raise_exception=True)
        obj = serializer.save()
        return Response(ICD11LabMapSerializer(obj).data, status=status.HTTP_200_OK)


class ServiceTestLiveListAPI(APIView):
    """
    GET /icd11/service-tests/?search=cbc&exclude_icd11=123
      -> returns up to 100 lab tests for dropdown
         excluding already mapped to that ICD
    """
    permission_classes = [IsAuthenticated]

    def get(self, request):
        search = request.GET.get("search", "").strip()
        exclude_icd11 = request.GET.get("exclude_icd11")

        qs = ServiceTestLive.objects.filter(is_deactivate=False)

        # exclude already mapped labs for this ICD
        if exclude_icd11:
            mapped_codes = ICD11LabMap.objects.filter(
                icd11_id=exclude_icd11
            ).values_list("lab_test_id", flat=True)
            qs = qs.exclude(code__in=mapped_codes)

        if search:
            qs = qs.filter(
                Q(code__icontains=search)
                | Q(test_name__service_name__icontains=search)
                | Q(test_name__service_title__icontains=search)
            )

        qs = qs.order_by("code")[:100]
        serializer = ServiceTestLiveListSerializer(qs, many=True)
        return Response(serializer.data, status=status.HTTP_200_OK)
    
from django.db.models import Q, Count
class ServiceTestMapListAPI(APIView):
    """
    GET /icd11/service-test-maps/?search=cbc
      -> all service tests (lab tests) with count of ICD-11 mappings
         {
           "code": "...",
           "name": "...",
           "icd_count": 3
         }
    """
    permission_classes = [IsAuthenticated]

    def get(self, request):
        search = request.GET.get("search", "").strip()

        qs = ServiceTestLive.objects.filter(is_deactivate=False)

        if search:
            qs = qs.filter(
                Q(code__icontains=search)
                | Q(test_name__service_name__icontains=search)
                | Q(test_name__service_title__icontains=search)
            )

        # Count how many ICD-11 mappings each test has
        qs = qs.annotate(icd_count=Count("icd11labmap"))  # adjust related_name if different

        data = []
        for obj in qs.order_by("code")[:200]:
            data.append(
                {
                    "code": obj.code,
                    "name": getattr(obj, "display_name", None)
                    or getattr(obj.test_name, "service_name", "")
                    or getattr(obj.test_name, "service_title", ""),
                    "icd_count": obj.icd_count,
                }
            )

        return Response(data, status=status.HTTP_200_OK)
    
    
class ServiceTestICD11MapAPI(APIView):
    """
    GET /icd11/service-test-maps/<lab_code>/
      -> returns that lab test + list of ICD-11 configs

      {
        "lab_test": {
          "code": "...",
          "name": "..."
        },
        "icd11_mappings": [
          {
            "id": 31424,
            "code": "XA00.00",
            "title": "...",
            "dataset_version": "2024-01"
          },
          ...
        ]
      }
    """
    permission_classes = [IsAuthenticated]

    def get(self, request, lab_code):
        test_obj = get_object_or_404(
            ServiceTestLive,
            code=lab_code,
            is_deactivate=False,
        )

        mappings = (
            ICD11LabMap.objects
            .filter(lab_test=test_obj)
            .select_related("icd11")
        )

        icd_list = []
        for m in mappings:
            icd = m.icd11
            icd_list.append(
                {
                    "id": icd.id,
                    "code": icd.code,
                    "title": icd.title,
                    "dataset_version": icd.dataset_version,
                }
            )

        data = {
            "lab_test": {
                "code": test_obj.code,
                "name": getattr(test_obj, "display_name", None)
                or getattr(test_obj.test_name, "service_name", "")
                or getattr(test_obj.test_name, "service_title", ""),
            },
            "icd11_mappings": icd_list,
        }
        return Response(data, status=status.HTTP_200_OK)
    
    
class ICD11ServiceMapAPI(APIView):
    """
    GET  /icd11/icd11/<icd11_id>/service-map/
         -> list existing mappings for that ICD

    POST /icd11/icd11/<icd11_id>/service-map/
         -> create OR update a mapping
            body:
              {
                "id": optional (for edit),
                "service": "<ServiceMasterLive.code>",
                "role": "CONSULT/PROC/RAD/OTHER",
                "is_recommended": true/false,
                "notes": "optional"
              }
    """
    permission_classes = [IsAuthenticated]

    def get_icd11(self, icd11_id):
        return get_object_or_404(ICD11, pk=icd11_id)

    def get(self, request, icd11_id):
        icd11_obj = self.get_icd11(icd11_id)
        mappings = (
            ICD11ServiceMap.objects
            .filter(icd11=icd11_obj)
            .select_related("service")
        )
        serializer = ICD11ServiceMapSerializer(mappings, many=True)
        return Response(serializer.data, status=status.HTTP_200_OK)

    def post(self, request, icd11_id):
        print('3')
        icd11_obj = self.get_icd11(icd11_id)
        data = request.data.copy()
        map_id = data.get("id") or data.get("map_id")

        # service is primary key code
        service_code = data.get("service")
        if not service_code:
            return Response(
                {"detail": "service code is required."},
                status=status.HTTP_400_BAD_REQUEST,
            )

        service_obj = get_object_or_404(ServiceMasterLive, code=service_code, is_deactivate=False)
        data["service"] = service_obj.code  # pk

        if map_id:
            map_obj = get_object_or_404(ICD11ServiceMap, pk=map_id, icd11=icd11_obj)
            serializer = ICD11ServiceMapSerializer(map_obj, data=data, partial=True)
        else:
            serializer = ICD11ServiceMapSerializer(data=data)

        serializer.is_valid(raise_exception=True)
        obj = serializer.save(icd11=icd11_obj, service=service_obj)
        return Response(ICD11ServiceMapSerializer(obj).data, status=status.HTTP_200_OK)
    
    
class ICD11ServiceMapDetailAPI(APIView):
    """
    GET    /icd11/icd11/<icd11_id>/service-map/<map_id>/
    DELETE /icd11/icd11/<icd11_id>/service-map/<map_id>/
    PATCH  /icd11/icd11/<icd11_id>/service-map/<map_id>/
    """
    permission_classes = [IsAuthenticated]

    def get_object(self, icd11_id, map_id):
        return get_object_or_404(ICD11ServiceMap, pk=map_id, icd11_id=icd11_id)

    def get(self, request, icd11_id, map_id):
        obj = self.get_object(icd11_id, map_id)
        serializer = ICD11ServiceMapSerializer(obj)
        return Response(serializer.data, status=status.HTTP_200_OK)

    def delete(self, request, icd11_id, map_id):
        obj = self.get_object(icd11_id, map_id)
        obj.delete()
        return Response(status=status.HTTP_204_NO_CONTENT)

    def patch(self, request, icd11_id, map_id):
        obj = self.get_object(icd11_id, map_id)
        data = request.data.copy()
        service_code = data.get("service")
        if service_code:
            service_obj = get_object_or_404(ServiceMasterLive, code=service_code, is_deactivate=False)
            data["service"] = service_obj.code
        serializer = ICD11ServiceMapSerializer(obj, data=data, partial=True)
        serializer.is_valid(raise_exception=True)
        obj = serializer.save()
        return Response(ICD11ServiceMapSerializer(obj).data, status=status.HTTP_200_OK)
    
    
class ServiceMasterLiveListAPI(APIView):
    """
    GET /icd11/services/?search=consult&exclude_icd11=123
      -> returns services for dropdown, excluding already mapped to that ICD
    """
    permission_classes = [IsAuthenticated]

    def get(self, request):
        search = request.GET.get("search", "").strip()
        exclude_icd11 = request.GET.get("exclude_icd11")

        qs = ServiceMasterLive.objects.filter(is_deactivate=False)
        print("pppppppppp",len(qs))
        if exclude_icd11:
            mapped_codes = ICD11ServiceMap.objects.filter(
                icd11_id=exclude_icd11
            ).values_list("service_id", flat=True)
            qs = qs.exclude(code__in=mapped_codes)
            print("pppppppppp____if",len(qs))

        if search:
            qs = qs.filter(
                Q(code__icontains=search)
                | Q(service_name__icontains=search)
                | Q(service_title__icontains=search)
            )

        qs = qs.order_by("code")[:100]
        serializer = ServiceMasterLiveListSerializer(qs, many=True)
        return Response(serializer.data, status=status.HTTP_200_OK)
    
    
    
class ServiceICDMapListAPI(APIView):
   
    permission_classes = [IsAuthenticated]

    def get(self, request):
        branch=request.user.branch
        search = request.GET.get("search", "").strip()

        qs = ServiceMasterLive.objects.filter(is_deactivate=False,branch=branch)

        if search:
            qs = qs.filter(
                Q(code__icontains=search)
                | Q(service_name__icontains=search)
                | Q(service_title__icontains=search)
            )

        
        qs = qs.annotate(icd_count=Count("icd11servicemap"))

        data = []
        for obj in qs.order_by("code"):
            display_name = (
                obj.service_name
                or obj.service_title
                or str(obj.code)
            )
            data.append(
                {
                    "code": obj.code,
                    "name": display_name,
                    "icd_count": obj.icd_count,
                }
            )

        return Response(data, status=status.HTTP_200_OK)
    
    
class ServiceICDMapDetailAPI(APIView):
  
    permission_classes = [IsAuthenticated]

    def get(self, request, service_code):
        service_obj = get_object_or_404(
            ServiceMasterLive,
            code=service_code,
            is_deactivate=False,
        )

        mappings = (
            ICD11ServiceMap.objects
            .filter(service=service_obj)
            .select_related("icd11")
        )

        icd_list = []
        for m in mappings:
            icd = m.icd11
            icd_list.append(
                {
                    "id": icd.id,
                    "code": icd.code,
                    "title": icd.title,
                    "dataset_version": icd.dataset_version,
                }
            )

        data = {
            "service": {
                "code": service_obj.code,
                "name": service_obj.service_name
                        or service_obj.service_title
                        or str(service_obj.code),
            },
            "icd11_mappings": icd_list,
        }

        return Response(data, status=status.HTTP_200_OK)
    
    
class ICD11DiagnosisListView(APIView):
    permission_classes = [IsAuthenticated]

    def get(self, request):
        queryset = ICD11.objects.filter(is_code_usable=True)

        search = request.query_params.get("search")
        if search:
            queryset = queryset.filter(
                Q(code__icontains=search) |
                Q(title__icontains=search)
            )

        try:
            limit = int(request.query_params.get("limit", 20))
        except ValueError:
            limit = 20

        queryset = queryset.order_by("code")[:limit]
        serializer = ICD11DiagnosisSerializer(queryset, many=True)
        return Response(serializer.data, status=status.HTTP_200_OK)
    
from registration.models import *

class VisitICD11BillSetView(APIView):
    permission_classes = [IsAuthenticated]

    def get(self, request):
        visit_id = request.query_params.get("visit_id")
        if not visit_id:
            return Response({"error": "visit_id is required"}, status=status.HTTP_400_BAD_REQUEST)

        visit = get_object_or_404(PatientVisitMainsLive, visit_id=visit_id, is_deactivate=False)

        # 1. Visit Diagnosis with ICD11
  # adjust import
        diagnoses = VisitDiagnosis.objects.filter(
            visit=visit,
            is_active=True,
            is_deactivate=False,
            icd_code__isnull=False
        ).select_related("icd_code")

        if not diagnoses.exists():
            return Response({
                "visit_id": visit_id,
                "has_diagnosis": False,
                "diagnoses": []
            }, status=status.HTTP_200_OK)

        # 2. Tariffs for this visit (billing group)
        billing_group = visit.billing_group
        tariff_ids = []
        if billing_group:
            links = BillingGroupTariffLinkLive.objects.filter(
                billing_group_name=billing_group,
                is_deactivate=False
            )
            tariff_ids = [l.tariff_id for l in links]

        # 3. Existing temp billing (for “already added” info)
        temp_qs = OpdBillingTemperLive.objects.filter(
            visit_no=visit,
            is_deactivate=False
        ).select_related("service_name__service_service")

        temp_map = {}  # key = service_master_code
        for t in temp_qs:
            sm = t.service_name.service_service  # ServiceMasterLive
            if not sm:
                continue
            temp_map[sm.code] = {
                "temp_code": t.code,
                "quantity": t.quantity,
                "discount": t.discount,
                "net_amount": t.net_ammount,
                "total_amount": t.total_amount,
            }

        # 4. For each ICD11 diagnosis – configs + mapped lab/services
        out = []
        for diag in diagnoses:
            icd = diag.icd_code

            # Hospital Config – prefer branch-specific, else global
            cfg_qs = ICD11HospitalConfig.objects.filter(icd11=icd)
            if visit.branch:
                cfg_qs = cfg_qs.filter(Q(branch=visit.branch) | Q(branch__isnull=True))
            config = cfg_qs.order_by("-branch__id").first()

            config_data = None
            if config:
                config_data = {
                    "emergency_allowed": config.emergency_allowed,
                    "validity_status": config.validity_status,
                    "severity_level": config.severity_level,
                    "is_communicable": config.is_communicable,
                    "quarantine_required": config.quarantine_required,
                    "gender_restriction": config.gender_restriction,
                    "age_group": config.age_group,
                    "default_route": config.default_route,
                    "disease_group": config.disease_group,
                    "alert_level": config.alert_level,
                    "alert_message": config.alert_message,
                    "is_favourite": config.is_favourite,
                }

            # Lab tests mapped
            lab_maps = ICD11LabMap.objects.filter(icd11=icd).select_related("lab_test__test_name")
            lab_items = []
            for lm in lab_maps:
                sm = lm.lab_test.test_name  # ServiceMasterLive
                if not sm:
                    continue

                # Price for this Service under visit tariffs
                sc = ServiceChargeMasterLive.objects.filter(
                    service_service=sm,
                    is_deactivate=False,
                )
                if tariff_ids:
                    sc = sc.filter(tariff_name_id__in=tariff_ids)
                sc = sc.order_by("applicable_date").first()

                price = sc.service_charge if sc else None
                service_charge_code = sc.code if sc else None
                tariff_code = sc.tariff_name.code if (sc and sc.tariff_name) else None
                tariff_name = sc.tariff_name.tariff_name if (sc and sc.tariff_name) else None

                key = sm.code
                already = temp_map.get(key)

                lab_items.append({
                    "map_id": lm.id,
                    "icd_id": icd.id,
                    "icd_code": icd.code,
                    "service_master_code": sm.code,
                    "service_name": sm.service_name or sm.service_title or sm.code,
                    "is_mandatory": lm.is_mandatory,
                    "service_charge_code": service_charge_code,
                    "price": price,
                    "tariff_code": tariff_code,
                    "tariff_name": tariff_name,
                    "already_in_temp": bool(already),
                    "existing_temp": already,
                })

            # Services mapped (CONSULT/PROC/RAD)
            svc_maps = ICD11ServiceMap.objects.filter(icd11=icd).select_related("service")
            svc_items = []
            for smp in svc_maps:
                sm = smp.service  # ServiceMasterLive

                sc = ServiceChargeMasterLive.objects.filter(
                    service_service=sm,
                    is_deactivate=False,
                )
                if tariff_ids:
                    sc = sc.filter(tariff_name_id__in=tariff_ids)
                sc = sc.order_by("applicable_date").first()

                price = sc.service_charge if sc else None
                service_charge_code = sc.code if sc else None
                tariff_code = sc.tariff_name.code if (sc and sc.tariff_name) else None
                tariff_name = sc.tariff_name.tariff_name if (sc and sc.tariff_name) else None

                key = sm.code
                already = temp_map.get(key)

                svc_items.append({
                    "map_id": smp.id,
                    "icd_id": icd.id,
                    "icd_code": icd.code,
                    "service_master_code": sm.code,
                    "service_name": sm.service_name or sm.service_title or sm.code,
                    "role": smp.role,
                    "is_recommended": smp.is_recommended,
                    "notes": smp.notes,
                    "service_charge_code": service_charge_code,
                    "price": price,
                    "tariff_code": tariff_code,
                    "tariff_name": tariff_name,
                    "already_in_temp": bool(already),
                    "existing_temp": already,
                })

            out.append({
                "visit_diagnosis_id": diag.id,
                "priority": diag.priority,
                "diagnosis_type": diag.diagnosis_type,
                "diagnosis_name": diag.diagnosis_name,
                "icd_id": icd.id,
                "icd_code": icd.code,
                "icd_title": icd.title,
                "config": config_data,
                "lab_tests": lab_items,
                "services": svc_items,
            })
        print("oooooooooo1",out)
        return Response({
            "visit_id": visit_id,
            "has_diagnosis": True,
            "diagnoses": out,
        }, status=status.HTTP_200_OK)
        
        
class OpdTempBillListAPIView(APIView):
    """
    GET: List temp OPD bills (grouped by visit + temp_bill_no)
    Optional filters:
        - visit_id
        - uhid
    """
    permission_classes = [IsAuthenticated]

    def get(self, request):
        visit_id = request.query_params.get("visit_id")
        uhid = request.query_params.get("uhid")

        qs = OpdBillingTemperLive.objects.filter(
            is_deactivate=False,
        ).select_related(
            "uhid",
            "visit_no__clinical_department",
            "visit_no__insurance_name",
        ).order_by("visit_no__visit_id", "temp_bill_no", "created_at")

        # optional filter by branch
        user_branch = getattr(request.user, "branch", None)
        if user_branch:
            qs = qs.filter(branch=user_branch)

        if visit_id:
            qs = qs.filter(visit_no__visit_id=visit_id)

        if uhid:
            qs = qs.filter(uhid__uhid=uhid)

        bills_map = {} 
        for obj in qs:
            if not obj.temp_bill_no:
                continue

            visit = obj.visit_no
            patient = obj.uhid
            key = (visit.visit_id if visit else None, obj.temp_bill_no)

            if key not in bills_map:
                department = None
                if visit and visit.clinical_department:
                    department = getattr(visit.clinical_department, "department_name", None) or str(visit.clinical_department)

                insurance = None
                if visit and visit.insurance_name:
                    insurance = getattr(visit.insurance_name, "corporate_name", None) or str(visit.insurance_name)

                patient_name = ""
                if patient:
                    first = patient.first_name or ""
                    last = patient.last_name or ""
                    patient_name = (first + " " + last).strip()

                bills_map[key] = {
                    "uhid": patient.uhid if patient else "",
                    "patient_name": patient_name,
                    "visit_id": visit.visit_id if visit else "",
                    "temp_bill_no": obj.temp_bill_no,
                    "department": department,
                    "insurance": insurance or "Self pay",
                    "bill_date": obj.created_at.date().isoformat() if obj.created_at else None,
                    "bill_status": obj.bill_status,
                }

        return Response(list(bills_map.values()), status=status.HTTP_200_OK)