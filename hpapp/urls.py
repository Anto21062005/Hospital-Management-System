from django.urls import path
from .import views
from rest_framework_simplejwt.views import TokenObtainPairView,TokenRefreshView



urlpatterns=[

    path('dr_details/',views.dr_details,name='dr_details'),
    path('dr_details/',views.dr_details,name='dr_details'),
    path('login/',views.login,name='login'),
    path('index/',views.index,name='index'),
    path('log/',views.log,name='log'),
    
    path('logout/',views.user_logout,name='logout'),
    path('home/',views.home,name='home'),
    path('about/',views.about,name='about'),
    path('doctors/',views.doctors,name='doctors'),
    path('',views.user_register,name='user_register'),
    path('user_log/',views.user_log,name='user_log'),
    path('dashboard/',views.dashboard,name='dashboard'),
    path('appointments/',views.appointments,name='appointments'),
    path('service/',views.service,name='service'),
    path('patient/',views.patient,name='patient'),
    path('success/',views.success,name='success'),
    path('contact/',views.contact,name='contact'),
    path('medicine/',views.medicine,name='medicine'),
    path('billing/',views.billing,name='billing'),
    path('doctor1/',views.doctor1,name='doctor1'),
    path('patient1/',views.patient1,name='patient1'),
    path('appointments1/',views.appointments1,name='appointments1'),
    path('medicine1/',views.medicine1,name='medicine1'),
    path('billing1/',views.billing1,name='billing1'),
    path('medicine_log/',views.medicine_log,name='medicine_log'),
    path('register1/',views.register1,name='register1'),
    path('reg_del/<int:id>/',views.reg_del,name='reg_del'),
    path('bill_del/<int:id>/',views.bill_del,name='bill_del'),
    path('medicine_del/<int:id>/',views.medicine_del,name='medicine_del'),
    path('app_del/<int:id>/',views.app_del,name='app_del'),
    path('ap_edit/<int:id>/',views.ap_edit,name='ap_edit'),
    path('patient_edit/<int:id>/',views.patient_edit,name='patient_edit'),
    path('dr_edit/<int:id>/',views.dr_edit,name='dr_edit'),
    path('patient_del/<int:id>/',views.patient_del,name='patient_del'),
    path('dr_del/<int:id>/',views.dr_del,name='dr_del'),



#api

path('patients/', views.get_patients),
path('patients/<int:id>/', views.get_patients),

path('get_doctor/', views.get_doctors),
path('get_doctor/<int:id>/', views.get_doctors),

path('get_medicine/', views.get_medicines),
path('get_medicine/<int:id>/', views.get_medicines),

path('get_billing/', views.get_billing),
path('get_billing/<int:id>/', views.get_billing),

path('get_users/', views.get_userregister),
path('get_users/<int:id>/', views.get_userregister),

    #token
   path('api/token/',TokenObtainPairView.as_view(),name='token_obtain_view'),
   path('refresh/',TokenRefreshView.as_view(),name='token_refresh')
 ]