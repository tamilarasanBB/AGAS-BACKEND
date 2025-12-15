from django.http import JsonResponse
from django.views.decorators.csrf import csrf_exempt
from django.utils.crypto import get_random_string

from mainapp.scripts import *
from registration.api_serializers import *
from hr.serializers import *
from .models import User
from django.contrib.auth.hashers import make_password
import json
from user_management.models import *
from .serializers import *
from rest_framework_simplejwt.tokens import RefreshToken
from django.contrib.auth import authenticate
import random
from rest_framework.views import APIView
from rest_framework.response import Response
from rest_framework import status
from .models import Company
from hr.models import *
from .serializers import CompanySerializer
from django.shortcuts import get_object_or_404
from rest_framework.permissions import IsAuthenticated

from rest_framework import status
from django.http import JsonResponse
from django.views.decorators.csrf import csrf_exempt
from django.utils.decorators import method_decorator
import uuid
import qrcode
from io import BytesIO
from django.core.files.base import ContentFile

from rest_framework.generics import ListAPIView
from rest_framework_simplejwt.authentication import JWTAuthentication


# Simulate OTP store
# OTP_STORAGE = {}



# def generate_otp():
#     return str(random.randint(100000, 999999))

# @csrf_exempt
# def patient_register(request):
#     if request.method == 'POST':
#         data = json.loads(request.body)
#         email = data.get("email_or_mobile_no")
#         phone = data.get("phone")
#         password = data.get("create_password")
#         first_name = data.get("first_name")
#         last_name = data.get("last_name")
#         branch_id = data.get("branch_id") or 1
    

#         if User.objects.filter(email=email).exists():
#             return JsonResponse({"status": "error", "message": "Email already exists"})


#         hashed_password = make_password(password)

#         user = User.objects.create(
#             email=email,
#             first_name=first_name,
#             last_name=last_name,
#             username=email,                  # Use email as username
#             phone_number=phone,
#             password=hashed_password,
#             user_id=phone,
#             roles_id=1,  # Assuming a default role ID
#             branch_id=branch_id,  # Assuming branch_id is passed in the request
#             is_active=False  # inactive until OTP verified
#         )

#         # Generate and save OTP
#         otp = generate_otp()
#         OTP_STORAGE[user_id] = otp
#         print(f"[OTP Sent] {otp}")  # Replace this with actual SMS API call

#         return JsonResponse({"status": "success", "message": "Patient registered successfully", "patient_id": patient_id})
#     return JsonResponse({"status": "error", "message": "Invalid request method"})

# @csrf_exempt
# def otp_verification(request):
#     if request.method == 'POST':
#         data = json.loads(request.body)
#         patient_id = data.get("patient_id")
#         otp = data.get("otp")

#         if patient_id not in OTP_STORAGE:
#             return JsonResponse({"status": "error", "message": "Invalid Username"})

#         if OTP_STORAGE[patient_id] == otp:
#             user = User.objects.filter(patiend_id=patient_id).first()
#             if user:
#                 user.is_active = True
#                 user.save()
#                 del OTP_STORAGE[patient_id]
#                 return JsonResponse({"status": "success", "message": "OTP verify successfully", "patient_id": patient_id})
#         return JsonResponse({"status": "error", "message": "Invalid OTP"})
#     return JsonResponse({"status": "error", "message": "Invalid request method"})

# @csrf_exempt
# def resend_otp(request):
#     if request.method == 'POST':
#         data = json.loads(request.body)
#         patient_id = data.get("patient_id")

#         user = User.objects.filter(patiend_id=patient_id).first()
#         if not user:
#             return JsonResponse({"status": "error", "message": "Invalid Username"})

#         otp = generate_otp()
#         OTP_STORAGE[patient_id] = otp
#         print(f"[Resend SMS OTP] {otp}")  # Replace with SMS API

#         return JsonResponse({"status": "success", "message": "OTP Re-sent successfully", "patient_id": patient_id})
#     return JsonResponse({"status": "error", "message": "Invalid request method"})

# @csrf_exempt
# def resend_otp_call(request):
#     if request.method == 'POST':
#         data = json.loads(request.body)
#         patient_id = data.get("patient_id")

#         user = User.objects.filter(patiend_id=patient_id).first()
#         if not user:
#             return JsonResponse({"status": "error", "message": "Invalid Username"})

#         otp = generate_otp()
#         OTP_STORAGE[patient_id] = otp
#         print(f"[Resend Call OTP] {otp}")  # Replace with voice call API

#         return JsonResponse({"status": "success", "message": "OTP Re-sent successfully", "patient_id": patient_id})
#     return JsonResponse({"status": "error", "message": "Invalid request method"})


# OTP in-memory store: key = patient_id, value = OTP
OTP_STORAGE = {}

def generate_patient_id():
    return 'P' + get_random_string(6, allowed_chars='0123456789')

def generate_otp():
    return '123456'  # You can change to: str(random.randint(100000, 999999))

@csrf_exempt
def patient_register(request):
    if request.method == 'POST':
        data = json.loads(request.body)
        # data = request.data  --- alternative ,request.data automatically parses JSON, form-data,
        email = data.get("email_or_mobile_no")
        phone = data.get("phone")
        password = data.get("create_password")
        first_name = data.get("first_name", "")
        last_name = data.get("last_name", "")
        role = data.get("role", "")
        branch_id = data.get("branch_id") or 1
        

        if User.objects.filter(email=email).exists():
            return JsonResponse({"status": "error", "message": "Email already exists"})

        print("psssssssssssss",password)
        hashed_password = make_password(password)
        print("pssssssssssssshashed_password",hashed_password)
        print("roleeeeee",role)
        

        if role == "doctor":
            role=Role.objects.filter(name=role).first()
            user = User.objects.create(
                email=email,
                first_name=first_name,
                last_name=last_name,
                phone_number=phone,
                password=hashed_password,
                user_id=phone,
                roles_id=role.id,  # Assuming 2 is the role ID for doctors
                branch_id=branch_id,
                is_active=True,
                is_staff=True  # Set staff flag for doctors
            )

            data_set={
                "user": user.id,
                "doctor_email_address": email,
                "doctor_name": first_name,
                "doctor_phone_no": phone,
                'code': generate_random_id('DOC'),
                # 'uhid': generate_random_id('UHID'),
            }

            doctor_serializer = DoctorTableCreateSerializer(data=data_set)
            print('===doctor_serializer===',doctor_serializer.is_valid())
            if doctor_serializer.is_valid():
                doctor_serializer.save()
                # Generate QR code
                # qr_url = patient.uhid
                # frontend_url='http://127.0.0.1:9001/'
                # qr = qrcode.make(f'{frontend_url}{qr_url}')
                # buffer = BytesIO()
                # qr.save(buffer, format='PNG')
                # file_name = f"patient_{patient.code}_qr.png"
                # patient.qr_image.save(file_name, ContentFile(buffer.getvalue()), save=True)
            else:
                print('===error==',doctor_serializer.errors)
        elif role == "admin":
            if role :
                role=Role.objects.filter(name=role).first()
            else:
                role=1
            user = User.objects.create(
                email=email,
                first_name=first_name,
                last_name=last_name,
                phone_number=phone,
                password=hashed_password,
                user_id=phone,
                roles_id=role.id,  # Assuming 3 is the role ID for staff
                branch_id=branch_id,
                is_active=True,
                is_admin=True  # Set admin flag
            )
        else:
            role=Role.objects.filter(name=role).first()
            user = User.objects.create(
                email=email,
                first_name=first_name,
                last_name=last_name,
                phone_number=phone,
                password=hashed_password,
                user_id=phone,
                # username=email,  # Use email as username
                roles_id=role.id,  # Default role
                branch_id=branch_id,
                is_active=True
            )
            data_set={
                "email": email,
                "first_name": first_name,
                "last_name": last_name,
                "patient_phone": phone,
                "patient_id_id": user.id,
                'code': generate_patient_id(),
                'uhid': generate_random_id('UHID'),
            }

            patient_serializer = PatientsLiveCreateSerializer(data=data_set)
            if patient_serializer.is_valid():
                patient=patient_serializer.save()
                # Generate QR code
                qr_url = patient.uhid
                frontend_url='http://127.0.0.1:9001/'
                qr = qrcode.make(f'{frontend_url}{qr_url}')
                buffer = BytesIO()
                qr.save(buffer, format='PNG')
                file_name = f"patient_{patient.code}_qr.png"
                patient.qr_image.save(file_name, ContentFile(buffer.getvalue()), save=True)

            else:
                print('=patient_serializer=',patient_serializer.errors)
        # Save OTP

        return JsonResponse({"status": "success", "message": "Patient registered successfully"})
    return JsonResponse({"status": "error", "message": "Invalid request method"})



def get_tokens_for_user(user):
    refresh = RefreshToken.for_user(user)
    print('===refresh===',refresh)
    return {
        'refresh': str(refresh),
        'access': str(refresh.access_token),
    }
    
   
@csrf_exempt
def login_with_jwt(request):
    if request.method == "POST":
        try:
            data = json.loads(request.body)
            username = data.get("username")
            password = data.get("password")
      
            if not username or not password:
                return JsonResponse({
                    "status": "error",
                    "message": "Username and Password are required"
                }, status=400)

            # user validation in django build in function
            user = authenticate(request, email=username, password=password) 
            print('userkajksa',user)
            if user is not None:
                tokens = get_tokens_for_user(user)
                # Save tokens in Django session
                request.session['access_token'] = tokens['access']
                request.session['refresh_token'] = tokens['refresh']
                
                if user.store:  
                    print('dkkaka')
                    
                    store_info = user.store.id
                    
                else:
                    store_info = None
                    
                if user.is_superuser == True:
                    all_data=Function.objects.all()
                    data=PermissionSerializer(all_data,many=True).data

                else:
                    if user.roles is not None:
                        data_get=Role.objects.get(id=user.roles.id)
                        permissions=data_get.permissions.all()
                        data=PermissionSerializer(permissions,many=True).data
                    else:
                        data=[]

                
                request.session.save()  # Explicitly save the session
                name=user.first_name if user.first_name else None + user.last_name if user.last_name else None
                return JsonResponse({
                    "status": "success",
                    "message": "Login successfully",
                    "access_token": tokens['access'],
                    "refresh_token": tokens['refresh'],
                    "role": user.roles.name if user.roles else "No Role Assigned",
                    "name": name if name else "No name",
                    "store": store_info,
                    "phone_no": user.phone_number if user.phone_number else "No Number",
                    "permission":data,
                    'is_superuser':user.is_superuser,
                }, status=200)

            else:
                return JsonResponse({
                    "status": "error",
                    "message": "Invalid Username/Password"
                }, status=401)

        except json.JSONDecodeError:
            return JsonResponse({
                "status": "error",
                "message": "Invalid JSON format"
            }, status=400)
    else:
        return JsonResponse({
            "status": "error",
            "message": "Only POST method is allowed"
        }, status=405)



# Create and List Companies
class CompanyListCreateAPIView(APIView):
    print("okkkkk")
    permission_classes = [IsAuthenticated]

    def get(self, request):
        companies = Company.objects.all()
        serializer = CompanySerializer(companies, many=True)
        print("companies1111",companies)
        print("serializer",serializer.data)
        return Response(serializer.data)
    

    def post(self, request):
        try:
            serializer = CompanySerializer(data=request.data)
            print("=================",serializer)
            if serializer.is_valid():
                serializer.save(created_by=request.user, update_by=request.user)
                return Response(serializer.data, status=status.HTTP_201_CREATED)
            elif not serializer.is_valid():
                print("Serializer Errors:", serializer.errors)
                return Response(serializer.errors, status=400)
            return Response(serializer.errors, status=status.HTTP_400_BAD_REQUEST)
        except Exception as e:
            print("Error creating company:", str(e))
            return Response({"error": "An error occurred while creating the company."}, status=status.HTTP_500_INTERNAL_SERVER_ERROR)



# Retrieve, Update, Delete a specific Company
class CompanyRetrieveUpdateDeleteAPIView(APIView):
    permission_classes = [IsAuthenticated]

    def get_object(self, pk):
        return get_object_or_404(Company, pk=pk)

    def get(self, request, pk):
        company = self.get_object(pk)
        serializer = CompanySerializer(company)
        return Response(serializer.data)

    def put(self, request, pk):
        company = self.get_object(pk)
        serializer = CompanySerializer(company, data=request.data)
        if serializer.is_valid():
            serializer.save(update_by=request.user)
            return Response(serializer.data)
        return Response(serializer.errors, status=status.HTTP_400_BAD_REQUEST)

    def delete(self, request, pk):
        company = self.get_object(pk)
        company.delete()
        return Response(status=status.HTTP_204_NO_CONTENT)



# class BranchListByCompanyAPIView(APIView):
#     permission_classes = [IsAuthenticated]
#     def get(self, request, company_id):
#         branches = Branch.objects.filter(company_id=company_id)
#         print("branches-----------",branches)
#         serializer = BranchSerializer(branches, many=True)
#         return Response(serializer.data, status=status.HTTP_200_OK)
    

# import qrcode
# from io import BytesIO
# from django.core.files.base import ContentFile
# import uuid
# @csrf_exempt
# def branch_api_create(request):
#     if request.method == 'POST':
#         data = json.loads(request.body)
#         # Generate unique token for branch
#         token = str(uuid.uuid4())
#         # Create branch instance
#         company_id = data.get('company')
#         branch = Branch.objects.create(
#             company_id=company_id,
#             name=data.get('name'),
#             address=data.get('address'),
#             phone_number=data.get('phone_number'),
#             manager_name=data.get('manager_name'),
#             country=data.get('country'),
#             state=data.get('state'),
#             city=data.get('city'),
#             local_currency=data.get('local_currency'),
#             description=data.get('description'),
#             multiple_visit=data.get('multiple_visit', False),
#             email_otp_verification=data.get('email_otp_verification', False),
#             lab_report_send_email=data.get('lab_report_send_email', False),
#             qr_token=token,
#         )

#         # Generate QR code with scan URL
#         qr_url = f"https://onlineconsultationbe.pythonanywhere.com/user_management/branch/scan/{token}/"  # change domain
#         qr = qrcode.make(qr_url)
#         buffer = BytesIO()
#         qr.save(buffer, format='PNG')
#         file_name = f"branch_{branch.id}_qr.png"
#         branch.qr_image.save(file_name, ContentFile(buffer.getvalue()), save=True)

#         return JsonResponse({'status': 'success', 'branch_id': branch.id, 'qr_url': qr_url})
#     return JsonResponse({'error': 'Invalid request'}, status=400)



@method_decorator(csrf_exempt, name='dispatch')
class BranchListCreateAPIView(APIView):
    permission_classes = [IsAuthenticated]

    def get(self, request, company_id):
        """
        Get all branches for a given company.
        """
        branches = Branch.objects.filter(company_id=company_id)
        serializer = BranchSerializer(branches, many=True)
        return Response(serializer.data, status=status.HTTP_200_OK)

    def post(self, request, company_id):
        """
        Create a branch under a given company, generate QR token & QR image.
        """
        try:
            data = json.loads(request.body)
        except json.JSONDecodeError:
            return JsonResponse({'error': 'Invalid JSON'}, status=400)

        # Generate unique token
        token = str(uuid.uuid4())

        # Create branch
        branch = Branch.objects.create(
            company_id=company_id,
            name=data.get('name'),
            address=data.get('address'),
            phone_number=data.get('phone_number'),
            manager_name=data.get('manager_name'),
            country=data.get('country'),
            state=data.get('state'),
            city=data.get('city'),
            local_currency=data.get('local_currency'),
            description=data.get('description'),
            multiple_visit=data.get('multiple_visit', False),
            email_otp_verification=data.get('email_otp_verification', False),
            lab_report_send_email=data.get('lab_report_send_email', False),
            qr_token=token,
        )

        # Generate QR code
        qr_url = token
        qr = qrcode.make(qr_url)
        buffer = BytesIO()
        qr.save(buffer, format='PNG')
        file_name = f"branch_{branch.id}_qr.png"
        branch.qr_image.save(file_name, ContentFile(buffer.getvalue()), save=True)

        return JsonResponse({
            'status': 'success',
            'branch_id': branch.id,
            'qr_url': qr_url
        })


@csrf_exempt
def scan_qr_branch(request,token):
    try:
        branch = Branch.objects.get(qr_token=token)
        request.session['branch']=branch.pk
        # Serialize the branch object
        serializer = BranchSerializer(branch)
        print("branchhhhhhhhhif",branch)
        # Return the serialized data
        return JsonResponse(serializer.data)

    except Branch.DoesNotExist:
        return JsonResponse({'error': 'Invalid QR'}, status=404)
    


# class BranchListAPI(ListAPIView):
#     queryset = Branch.objects.all()
#     serializer_class = BranchSerializer
#     permission_classes = [IsAuthenticated]
#     authentication_classes = [JWTAuthentication]
from rest_framework.permissions import AllowAny

class BranchListAPI(ListAPIView):
    queryset = Branch.objects.all()
    serializer_class = BranchSerializer
    permission_classes = [AllowAny]  # 👈 This allows access without token
    authentication_classes = [] 

# chandru

#Create and List Roles
class RoleListCreateAPIView(APIView):
    permission_classes = [IsAuthenticated]

    def get(self, request):
        roles = Role.objects.all().order_by("-id")
        print("roleskfakjlja",roles)
        serializer = RoleSerializer(roles, many=True)
        return Response(serializer.data)

    def post(self, request):
        print("kddkkj",request.data)
        data= request.data.copy()
        data['created_by'] = request.user.id 
        serializer = RoleSerializer(data=data)
        if serializer.is_valid():
            serializer.save()
            return Response(serializer.data, status=status.HTTP_201_CREATED)
        print("- errors:", serializer.errors)
        return Response(serializer.errors, status=status.HTTP_400_BAD_REQUEST)
    
    
class RoleRetrieveUpdateDestroyView(APIView):
    permission_classes = [IsAuthenticated] 

    def get_object(self, pk):
        try:
            return Role.objects.get(pk=pk)
        except Role.DoesNotExist:
            return None

    def get(self, request, pk):
        role = self.get_object(pk)
        if not role:
            return Response({'detail': 'Not found.'}, status=status.HTTP_404_NOT_FOUND)
        serializer = RoleSerializer(role)
        return Response(serializer.data)
    
    def put(self, request, pk):
        
        role = self.get_object(pk)
        if not role:
            return Response({'detail': 'Not found.'}, status=status.HTTP_404_NOT_FOUND)
        
        # Ensure 'functions' are properly mapped to 'permissions'
        request_data = request.data.copy()
        print('==data==',request_data)
        request_data['permissions'] = list(map(int, request_data.get('functions', [])))
        
        serializer = RoleGETSerializer(role, data=request_data)
        
        is_valid = serializer.is_valid()
        
        if is_valid:
            serializer.save()
            return Response(serializer.data)
        
        print('- errors:', serializer.errors)
        return Response(serializer.errors, status=status.HTTP_400_BAD_REQUEST)


    def delete(self, request, pk):
        role = self.get_object(pk)
        if role:
            role.delete()
            return Response(status=status.HTTP_204_NO_CONTENT)
        return Response(status=status.HTTP_404_NOT_FOUND)
    
    
def load_function_names_from_config_api(config_path = os.path.join(os.path.dirname(__file__), '../config/function_config.json')):
    with open(config_path, 'r') as config_file:
        config = json.load(config_file)
        return config.get('functions', [])

class FunctionSetupAPI(APIView):
    # permission_classes = [IsAuthenticated]

    def get(self, request):
        try:
            function_names = load_function_names_from_config_api()

            existing_functions = set(Function.objects.values_list('function_name', flat=True))

            new_functions = []
            created_count = 0

            for function_name in function_names:
                if function_name not in existing_functions:
                    function = Function.objects.create(function_name=function_name)
                    function.function_id = simple_unique_id_generation("FUN", function.id)
                    function.created_by = request.user
                    function.save()
                    new_functions.append(function.function_name)
                    created_count += 1

            # Fetch all functions from the database
            functions_list = [
            {'id': fid, 'function_name': fname} 
            for fid, fname in Function.objects.values_list('id', 'function_name')
            ]
            return Response({
                'status': 'success',
                'created': created_count,
                'existing': len(function_names) - created_count,
                'functions': functions_list  # Return all function names
            }, status=status.HTTP_201_CREATED if created_count > 0 else status.HTTP_200_OK)

        except Exception as e:
            print("Error:", str(e))  # Debugging
            return Response({
                'status': 'error',
                'message': str(e)
            }, status=status.HTTP_400_BAD_REQUEST)
            
            
class GetRolePermissionAPI(APIView):
    """
    API to get permissions assigned to a specific role.
    """

    # permission_classes = [IsAuthenticated]

    def get(self, request, pk):
        try:
            user_obj = get_object_or_404(Role, pk=pk)

            permission_records = user_obj.permissions.all()

            serializers = FunctionSerializer(permission_records, many=True)

            return Response({'success': True, 'data': serializers.data}, status=status.HTTP_200_OK)

        except Exception as e:
            print("Error:", str(e))  # Debugging
            return Response({'success': False, 'error': str(e)}, status=status.HTTP_500_INTERNAL_SERVER_ERROR)


# Retrieve, Update, Delete a specific Role
class RoleRetrieveUpdateDestroyAPIView(APIView):
    permission_classes = [IsAuthenticated]

    def get_object(self, pk):
        return get_object_or_404(Role, pk=pk)

    def get(self, request, pk):
        role = self.get_object(pk)
        serializer = RoleSerializer(role)
        return Response(serializer.data)

    def put(self, request, pk):
        role = self.get_object(pk)
        serializer = RoleSerializer(role, data=request.data)
        if serializer.is_valid():
            serializer.save(update_by=request.user)
            return Response(serializer.data)
        return Response(serializer.errors, status=status.HTTP_400_BAD_REQUEST)

    def delete(self, request, pk):
        role = self.get_object(pk)
        role.delete()
        return Response(status=status.HTTP_204_NO_CONTENT)
    
class CreateEmployeesDetail(APIView):
    permission_classes = [IsAuthenticated]
    print('the back is comming in the create employee')

    def get(self, request):
        branch=request.user.branch
        employee = EmployeeDetailLive.objects.filter(is_deactivate=False,branch=branch)
        print('the get function is running', employee)
        serializer = EmployeeDetailLiveSerializer(employee, many=True)
        print('the serializer data is ', serializer.data)
        user=User.objects.all()
        print('the user function is working ',user)
        user_serializer=UserSerializer(user,many=True)
        print('the user_serializer data is ', user_serializer.data)
        return Response({
        'employees': serializer.data,
        'users': user_serializer.data
        })

    def post(self, request):
        print("wkkkkkkkkkkkkkkkkkkkkkkkkk",request.method)
        data = request.data.copy()
        print('lkkkkkkkkkkkkkkkkkkkp',data)
        gender_value = data.get("gender")
        gender_code = gender_value.upper() if gender_value else None
        print('ryhhhhh',gender_code)  # e.g. "GEN001"
        gender_obj = GenderMasterLive.objects.filter(code=gender_code).first()
        gender_obj=(gender_obj.gender).lower()
        print('ryhhhhhhhhhhhhhhhhhhhhhhhhh',gender_obj)
        password = data.get('password')
        hashed_password = make_password(password)  # e.g. "GEN001"
        # Extract user data
        user_data = {
            'first_name': data.get('first_name'),
            'last_name': data.get('last_name'),
            # 'username': data.get('username'),
            'branch': data.get('branch'),
            'password': hashed_password,
            'email': data.get('email'),
            'mobile': data.get('mobile_no') or data.get('mobile'),
            "gender": gender_obj if gender_obj else None,
            'dob': data.get('dob'),
            'roles': data.get('role'),
            'store': data.get('store'),
            'is_staff':True
        }
        print('the user data is ', user_data)
        
        # Extract employee data
        employee_data = {
            'first_name': data.get('first_name'),
            'last_name': data.get('last_name'),
            'address': data.get('address'),
            'email_id': data.get('email'),
            'dob': data.get('dob'),
            'mobile_no': data.get('mobile_no') or data.get('mobile'),
            "gender":gender_code ,
            'qualification': data.get('qualification'),
            'specialization': data.get('specialization'),
            'experience': data.get('experience'),
            'emergency_contact': data.get('emergency_contact'),
            'shift_id': data.get('shift_id'),
            'department_id': data.get('department_id'),
            'assigned_ward': data.get('assigned_ward'),
            'reporting_doctor': data.get('reporting_doctor'),
            'status': data.get('status'),
            'code': data.get('code'),
            'employee_id': data.get('employee_id'),
            'joining_date': data.get('joining_date'),
            'attendance_status': data.get('attendance_status'),
            'branch': data.get('branch'),
            'date': data.get('date') 

        }
        print('the employee data is ', employee_data)

        user_serializer = UserSerializer1(data=user_data)

        if user_serializer.is_valid():
            print('the user_serializer is valid', user_serializer.validated_data)
            user = user_serializer.save()
            print('User registered successfully')

            # Add user ID to employee data
            employee_data['user'] = user.id
            
            serializer = EmployeeDetailLiveSerializer(data=employee_data)
            if serializer.is_valid():
                print('the serializer for staff is valid', serializer.validated_data)
                serializer.save(created_by=request.user, updated_by=request.user)
                return Response(serializer.data, status=status.HTTP_201_CREATED)
            else:
                print('Employee serializer errors:', serializer.errors)
                user.delete()
                return Response(serializer.errors, status=status.HTTP_400_BAD_REQUEST)
        else:
            print('User serializer errors:', user_serializer.errors)
            return Response(user_serializer.errors, status=status.HTTP_400_BAD_REQUEST)

class CreateLabTestType(APIView):
    permission_classes = [IsAuthenticated]
    def get(self, request):
        branch=request.user.branch
        lab_types = LabTypeCreate.objects.filter(is_deactivate=False,branch=branch)
        serializer = LabTypeCreateSerializer(lab_types, many=True)
        
        return Response(serializer.data, status=status.HTTP_200_OK)

    def post(self, request):
        data= request.data.copy()
        data['created_by'] = request.user.id 
        data['branch'] = request.user.branch.id
        serializer = LabTypeCreateSerializer(data=data)
        if serializer.is_valid():
            serializer.save()
            return Response(serializer.data, status=status.HTTP_201_CREATED)
        print("------check-------",serializer.errors)
        return Response(serializer.errors, status=status.HTTP_400_BAD_REQUEST)
    
    
    

class CreateTest(APIView):
    permission_classes = [IsAuthenticated]

    def get(self, request):
        tests = TestCreate.objects.all()
        serializer = TestCreateSerializer(tests, many=True)
        return Response(serializer.data, status=status.HTTP_200_OK)

    def post(self, request):
        print('teh requested data is ',request.data)
        serializer = TestCreateAPISerializer(data=request.data)
        print('the serializer is ',serializer.is_valid())
        if serializer.is_valid():
            serializer.save()
            return Response(serializer.data, status=status.HTTP_201_CREATED)
        print("------check-------",serializer.errors)
        return Response(serializer.errors, status=status.HTTP_400_BAD_REQUEST)
    
    
    

class LabTypeCreateListCreateView(APIView):
    def get(self, request):
        records = LabTypeCreate.objects.all()
        serializer = LabTypeCreateSerializer(records, many=True)
        return Response(serializer.data)

    def post(self, request):
        data= request.data.copy()
        print("datallllll",data)
        data['created_by'] = request.user.id  # Assuming you want to set the user
        serializer = LabTypeCreateAPISerializer(data=data)
        if serializer.is_valid():
            serializer.save()
            return Response(serializer.data, status=status.HTTP_201_CREATED)
        print("------check-------",serializer.errors)
        return Response(serializer.errors, status=status.HTTP_400_BAD_REQUEST)

class LabTypeCreateRetrieveUpdateDestroyView(APIView):
    def get_object(self, pk):
        try:
            return LabTypeCreate.objects.get(pk=pk)
        except LabTypeCreate.DoesNotExist:
            return None

    def get(self, request, pk):
        records = self.get_object(pk)
        if records:
            serializer = LabTypeCreateAPISerializer(records)
            return Response(serializer.data)
        return Response(status=status.HTTP_404_NOT_FOUND)

    def put(self, request, pk):
        records = self.get_object(pk)
        if records:
            data= request.data.copy()
            data['updated_by'] = request.user.id  # Assuming you want to set the user
            serializer = LabTypeCreateAPISerializer(records, data=request.data)
            if serializer.is_valid():
                serializer.save()
                return Response(serializer.data)
            return Response(serializer.errors, status=status.HTTP_400_BAD_REQUEST)
        return Response(status=status.HTTP_404_NOT_FOUND)

    def delete(self, request, pk):
        records = self.get_object(pk)
        if records:
            records.delete()
            return Response(status=status.HTTP_204_NO_CONTENT)
        return Response(status=status.HTTP_404_NOT_FOUND)
class TestCreateListCreateView(APIView):
    def get(self, request):
        records = TestCreate.objects.all()
        serializer = TestCreateSerializer(records, many=True)
        return Response(serializer.data)

    def post(self, request):
        data= request.data.copy()
        data['created_by'] = request.user.id  # Assuming you want to set the user
        serializer = TestCreateAPISerializer(data=data)
        if serializer.is_valid():
            serializer.save()
            return Response(serializer.data, status=status.HTTP_201_CREATED)
        return Response(serializer.errors, status=status.HTTP_400_BAD_REQUEST)

class TestCreateRetrieveUpdateDestroyView(APIView):
    def get_object(self, pk):
        try:
            return TestCreate.objects.get(pk=pk)
        except TestCreate.DoesNotExist:
            return None

    def get(self, request, pk):
        records = self.get_object(pk)
        if records:
            serializer = TestCreateAPISerializer(records)
            return Response(serializer.data)
        return Response(status=status.HTTP_404_NOT_FOUND)

    def put(self, request, pk):
        records = self.get_object(pk)
        if records:
            data= request.data.copy()
            data['updated_by'] = request.user.id  # Assuming you want to set the user
            serializer = TestCreateAPISerializer(records, data=request.data)
            if serializer.is_valid():
                serializer.save()
                return Response(serializer.data)
            return Response(serializer.errors, status=status.HTTP_400_BAD_REQUEST)
        return Response(status=status.HTTP_404_NOT_FOUND)

    def delete(self, request, pk):
        records = self.get_object(pk)
        if records:
            records.delete()
            return Response(status=status.HTTP_204_NO_CONTENT)
        return Response(status=status.HTTP_404_NOT_FOUND)


#==================================================================================================================

class UpdateUserBranchAPI(APIView):
    permission_classes = [IsAuthenticated]

    def put(self, request):
        user = request.user
        branch_id = request.data.get("branch")

        if not branch_id:
            return Response({"message": "branch ID is required"}, status=400)

        try:
            branch = Branch.objects.get(id=branch_id)
        except Branch.DoesNotExist:
            return Response({"message": "Branch not found"}, status=404)

        user.branch = branch
        user.save()

        return Response(
            {"message": "Branch updated successfully", "branch_id": branch.id},
            status=200
        )