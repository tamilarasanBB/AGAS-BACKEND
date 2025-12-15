from django.urls import path,include
from .api_views import *
urlpatterns = [
    
	path("bloodcomponentsdayschoices/", BloodComponentsDaysChoicesListCreateView.as_view(), name="bloodcomponentsdayschoices-create"),
	path("bloodcomponentsdayschoices/<code>/", BloodComponentsDaysChoicesRetrieveUpdateDestroyView.as_view(), name="bloodcomponentsdayschoices-update"),
 
	path("bloodservicemaster/", BloodServiceMasterListCreateView.as_view(), name="bloodservicemaster-create"),
	path("bloodservicemaster/<code>/", BloodServiceMasterRetrieveUpdateDestroyView.as_view(), name="bloodservicemaster-update"),
 
	path("donortypemaster/", DonorTypeMasterListCreateView.as_view(), name="donortypemaster-create"),
	path("donortypemaster/<code>/", DonorTypeMasterRetrieveUpdateDestroyView.as_view(), name="donortypemaster-update"),
 
	path("bloodcomponent/", BloodComponentListCreateView.as_view(), name="bloodcomponent-create"),
	path("bloodcomponent/<code>/", BloodComponentRetrieveUpdateDestroyView.as_view(), name="bloodcomponent-update"),
 
	path("bloodcomponentsmaster/", BloodComponentsMasterListCreateView.as_view(), name="bloodcomponentsmaster-create"),
	path("bloodcomponentsmaster/<code>/", BloodComponentsMasterRetrieveUpdateDestroyView.as_view(), name="bloodcomponentsmaster-update"),
 
	path("bloodstock/", BloodStockListCreateView.as_view(), name="bloodstock-create"),
	path("bloodstock/<code>/", BloodStockRetrieveUpdateDestroyView.as_view(), name="bloodstock-update"),
 
	path("collectbloodentry/", CollectBloodEntryListCreateView.as_view(), name="collectbloodentry-create"),
	path("collectbloodentry/<code>/", CollectBloodEntryRetrieveUpdateDestroyView.as_view(), name="collectbloodentry-update"),
 
	path("collectplateletentry/", CollectPlateletEntryListCreateView.as_view(), name="collectplateletentry-create"),
	path("collectplateletentry/<code>/", CollectPlateletEntryRetrieveUpdateDestroyView.as_view(), name="collectplateletentry-update"),
 
	path("donorresultdetail/", DonorResultDetailListCreateView.as_view(), name="donorresultdetail-create"),
	path("donorresultdetail/<code>/", DonorResultDetailRetrieveUpdateDestroyView.as_view(), name="donorresultdetail-update"),
 
	path("blooddiscard/", BloodDiscardListCreateView.as_view(), name="blooddiscard-create"),
	path("blooddiscard/<code>/", BloodDiscardRetrieveUpdateDestroyView.as_view(), name="blooddiscard-update"),
 
	path("componentseparationchild/", ComponentSeparationChildListCreateView.as_view(), name="componentseparationchild-create"),
	path("componentseparationchild/<code>/", ComponentSeparationChildRetrieveUpdateDestroyView.as_view(), name="componentseparationchild-update"),
 
	path("componentsstock/", ComponentsStockListCreateView.as_view(), name="componentsstock-create"),
	path("componentsstock/<code>/", ComponentsStockRetrieveUpdateDestroyView.as_view(), name="componentsstock-update"),
 
	path("externalbloodissue/", ExternalBloodIssueListCreateView.as_view(), name="externalbloodissue-create"),
	path("externalbloodissue/<code>/", ExternalBloodIssueRetrieveUpdateDestroyView.as_view(), name="externalbloodissue-update"),
 
	path("bloodissuemain/", BloodIssueMainListCreateView.as_view(), name="bloodissuemain-create"),
	path("bloodissuemain/<code>/", BloodIssueMainRetrieveUpdateDestroyView.as_view(), name="bloodissuemain-update"),
 
	path("internalbloodissue/", InternalBloodIssueListCreateView.as_view(), name="internalbloodissue-create"),
	path("internalbloodissue/<code>/", InternalBloodIssueRetrieveUpdateDestroyView.as_view(), name="internalbloodissue-update"),
 
	path("bloodrequestward/", BloodRequestWardListCreateView.as_view(), name="bloodrequestward-create"),
	path("bloodrequestward/<code>/", BloodRequestWardRetrieveUpdateDestroyView.as_view(), name="bloodrequestward-update"),
 
	path("componentseparationparent/", ComponentSeparationParentListCreateView.as_view(), name="componentseparationparent-create"),
	path("componentseparationparent/<code>/", ComponentSeparationParentRetrieveUpdateDestroyView.as_view(), name="componentseparationparent-update"),
 
	path("externalbloodrequest/", ExternalBloodRequestListCreateView.as_view(), name="externalbloodrequest-create"),
	path("externalbloodrequest/<code>/", ExternalBloodRequestRetrieveUpdateDestroyView.as_view(), name="externalbloodrequest-update"),
 
	path("donorregistrations/", DonorRegistrationsListCreateView.as_view(), name="donorregistrations-create"),
	path("donorregistrations/<code>/", DonorRegistrationsRetrieveUpdateDestroyView.as_view(), name="donorregistrations-update"),
 
	path("donorvisit/", DonorVisitListCreateView.as_view(), name="donorvisit-create"),
	path("donorvisit/<code>/", DonorVisitRetrieveUpdateDestroyView.as_view(), name="donorvisit-update"),
]