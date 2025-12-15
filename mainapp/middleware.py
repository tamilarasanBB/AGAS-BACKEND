import threading

_thread_locals = threading.local()

def get_current_request():
    return getattr(_thread_locals, 'request', None)

class ThreadLocalsMiddleware:
    def __init__(self, get_response):
        self.get_response = get_response
        

    def __call__(self, request):
        _thread_locals.request = request
        response = self.get_response(request)
        return response
 
 
 
#===========================================================================================================


from django.utils.deprecation import MiddlewareMixin
from django.http import JsonResponse
from user_management.models import Branch

class BranchFilterMiddleware(MiddlewareMixin):
    def process_request(self, request):
        branch_id = request.headers.get("Branch-ID")

        if not branch_id:
            request.branch = None
            return

        try:
            branch = Branch.objects.get(id=branch_id)
        except Branch.DoesNotExist:
            return JsonResponse({"error": "Invalid Branch-ID"}, status=400)

        # Attach branch object to request
        request.branch = branch
 