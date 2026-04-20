from django.urls import path
from . import views

urlpatterns = [
    # path('', views.home, name='home'),
    # path('data/', views.data, name='data'),

    path('', views.home, name='home'),
     path('hoem1', views.home1, name='home1'),

    path('base', views.base, name='base'),
    path('about_us', views.about_us, name='about_us'),
    path('our_team', views.our_team, name='our_team'),
    path('team', views.team, name='team'),
    path('services', views.services, name='services'),
    # path('blogs', views.blogs, name='blogs'),
    path('services_detail', views.services_detail, name='services_detail'),
    # path('blog/<int:blog_id>/', views.blog_detail, name='blog_detail'),
    path('legacy', views.legacy, name='legacy'),
    path('contact', views.contact, name='contact'),
    path('demo', views.demo, name='demo'),
    path('gkc', views.gkc, name='gkc'),
    path('gkc_base', views.gkc_base, name='gkc_base'),
    
    path('service_detail', views.service_detail, name='service_detail'),
    path('gkc_contact', views.gkc_contact , name='gkc_contact'),





  

path('main_gkc_base', views.main_gkc_base, name='main_gkc_base'),
path('main_gkc_home_page', views.main_gkc_home_page, name='main_gkc_home_page'),
path('main_gkc_team', views.main_gkc_team , name='main_gkc_team'),
path('main_gck_services', views.main_gck_services, name='main_gck_services'),
path('main_gkc_career', views.main_gkc_career, name='main_gkc_career'),
path('main_gkc_timeline', views.main_gkc_timeline, name='main_gkc_timeline'),
path('main_gkc_contact', views.main_gkc_contact, name='main_gkc_contact'),
path('main_gkc_service_1', views.main_gkc_service_1, name='main_gkc_service_1'),
path('main_gkc_service_2', views.main_gkc_service_2, name='main_gkc_service_2'),
path('main_gkc_service_3', views.main_gkc_service_3, name='main_gkc_service_3'),
path('main_gkc_service_4', views.main_gkc_service_4, name='main_gkc_service_4'),

path('main_gkc_blog_details', views.main_gkc_blog_details, name='main_gkc_blog_details'),
path('main_gkc_people_and_culture', views.main_gkc_people_and_culture, name='main_gkc_people_and_culture'),
path('main_gkc_firm_values' , views.main_gkc_firm_values , name='main_gkc_firm_values')  ,
path('main_gkc_insights', views.main_gkc_insights, name='main_gkc_insights'),
path('main_gkc_blogs', views.main_gkc_blogs, name='main_gkc_blogs'),




    
]
