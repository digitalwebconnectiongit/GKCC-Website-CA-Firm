from django.shortcuts import render
from django.shortcuts import render, get_object_or_404
from .models import Blog, BlogContent, Category
from django.shortcuts import render
from django.shortcuts import render



def base(request):
    return render(request, 'base.html')


def home(request):
    return render(request, 'home.html')

def home1(request):
    return render(request, 'home1.html')


def about_us(request):
    return render(request, 'about_us.html')


def our_team(request):
    return render(request, 'our_team.html')


def team(request):
    return render(request, 'team.html')

def services(request):
    return render(request, 'services.html')

def services_detail(request):
    return render(request, 'services_detail.html')


# def blogs(request):
#     blogs_list = Blog.objects.all()
#     return render(request, 'blogs.html', {'blogs_list': blogs_list})


# def blog_detail(request, blog_id):
#     blog = Blog.objects.get(id=blog_id)
#     blog.views += 1  # Increment the views count
#     blog.save()  # Save the updated blog object

#     related_blogs = Blog.objects.filter(category=blog.category).exclude(id=blog.id)[:3]
#     trending_blogs = Blog.objects.order_by('-views')[:3]  # Get trending blogs based on views
#     return render(request, 'blog_detail.html', {
#         'blog': blog,
#         'related_blogs': related_blogs,
#         'trending_blogs': trending_blogs,
#     })



def legacy(request):
    return render(request, 'legacy.html')


def contact(request):
    return render(request, 'contact.html')



def demo(request):
    return render(request, 'demo.html')


def gkc(request):
    return render(request, 'gkc.html')














# new GKC........
def gkc_base(request):
    return render(request, 'gkc_base.html')


# def gkc_team(request):
#     return render(request, 'gkc_team.html')


def service_detail(request):
    return render(request, 'service_detail.html')

def gkc_contact(request):
    return render(request, 'gkc_contact.html')











# main section ..

def main_gkc_base(request):
    return render(request, 'main_gkc_base.html')
def main_gkc_home_page(request):
    # Retrieve the latest 3 blogs
    blogs_list = Blog.objects.all()[:3]

    # Check if the popup cookie exists
    show_popup = not request.COOKIES.get('popup_shown', False)

    # Render the response
    response = render(request, 'main_gkc_home_page.html', {
        'blogs_list': blogs_list,
        'show_popup': show_popup,
    })

    # Set the cookie to mark the popup as shown
    if show_popup:
        response.set_cookie('popup_shown', 'true', max_age=60*60*24*7)  # Cookie valid for 1 week

    return response

def main_gkc_team(request):
    return render(request, 'main_gkc_team.html')



def main_gck_services(request):
    return render(request, 'main_gck_services.html')

def main_gkc_career(request):
    return render(request, 'main_gkc_career.html')

def main_gkc_timeline(request):
    return render(request, 'main_gkc_timeline.html')

def main_gkc_contact(request):
    return render(request, 'main_gkc_contact.html')


def main_gkc_service_1(request):
    return render(request, 'main_gkc_service_1.html')



def main_gkc_service_2(request):
    return render(request, 'main_gkc_service_2.html')


def main_gkc_service_3(request):
    return render(request, 'main_gkc_service_3.html')


def main_gkc_service_4(request):
    return render(request, 'main_gkc_service_4.html')

def main_gkc_blog_details(request):
    blogs_list = Blog.objects.all()
    return render(request, 'main_gkc_blog_details.html' , {'blogs_list':blogs_list})


def main_gkc_people_and_culture(request):
    return render(request, 'main_gkc_people_and_culture.html')

def main_gkc_firm_values(request):
    return render(request, 'main_gkc_firm_values.html')


def main_gkc_insights(request):
    return render(request, 'main_gkc_insights.html')


def main_gkc_blogs(request):
    blogs = Blog.objects.all()
    return render(request, 'main_gkc_blogs.html' , {'blogs':blogs})
